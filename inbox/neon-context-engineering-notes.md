# Neon、Context 工程與「還要不要人帶」— 對話整理

日期：2026-11-29 ～ 2026-11-30

---

## 1. 用 Claude 優化、再用 Gemini Neon /teamwork 加強，有「用 Claude fine-tune 別的模型」的疑慮嗎？

**結論：沒有。這篇從頭到尾沒有任何模型被訓練。**

- 貼文做的是用兩家 AI coding agent 改自己 app 的工程結構：Claude Opus 5.5 先做 prompt caching 優化與 Loop Engineering，再用 Gemini 4 Neon（Antigravity 的 `/teamwork` 多 agent 協作）跑一輪。
- 產出是程式碼，模型權重沒動。指標寫的是「Live Claude API 快取命中率」，代表被優化的 app 本來就在呼叫 Claude，等於用兩家 agent 一起幫自己省 Claude 帳單。

**真正會踩線的界線**

| 做法 | 是否違反條款 |
|---|---|
| 用 Claude 寫 code、做 review、優化 prompt，再交給 Gemini 接手（或反過來） | ✅ 沒問題 |
| 把 Claude 的對話紀錄、agent trace 收成資料集，拿去 fine-tune 自家或開源模型（蒸餾） | ⚠️ 違反 Anthropic 商業條款（禁止用服務訓練競爭的 AI 模型） |

- Google 那邊大概也有類似的反蒸餾條款，雙向都要注意（沒有另外查證 Google 的條文）。

**貼文本身值得挑的地方**

1. **順序有混淆**：Neon 是在 Claude 優化完才上場，分不清哪些是 Neon 的功勞、哪些只是多跑一輪 loop 的邊際效果。要說 Neon 比較強，至少得把順序反過來再跑一次對照。
2. **「處理的範圍比我給的還大」不一定是好事**：agent 越界改東西，要驗收的範圍跟著變大。
3. **品質從 100% 到 100%，有天花板效應**：rubric 原本就是滿分，退化可能只是測不出來。
4. **絕對金額很小**（$1.333 → $0.269），樣本規模也沒交代。

---

## 2. 「Context Compaction：50 步維持固定視窗」那張圖，跟上面的貼文有關嗎？

**有關，但關係在成本和 context 工程，跟 fine-tuning 無關。**

圖上說的六個部分：(a) 狀態寫到磁碟、(b) 固定大小的視窗、(c) checkpoint 加重置、(d) 用小模型寫摘要、(e) replay log、(f) skills。

**Prompt caching 和 compaction 會互相打架**

- Caching 需要前綴穩定，越長越好重用；compaction 每重置一次就重寫摘要，摘要之後的 cache 全部作廢。compaction 做得越頻繁，cache 命中率越難衝高。
- 反過來說，cache 命中率夠高時，就算 context 長到 180k，大部分也是用比較便宜的 cache 讀取價計費，實際花費的差距沒有 180k 對 5k 看起來那麼大。
- Compaction 真正的價值在品質，也就是減少 context rot：context 一長，就算資訊都還在，準確度也會下降。

**這張圖本身的疑點**

1. **出處可疑**：查不到 Anthropic 發過這篇。官方 API 的 compaction 觸發門檻至少要 50,000 tokens，跟「固定在 5,000」對不上。比較像有人把 Claude Code 公開的做法（大型工具結果寫到磁碟、auto-compact、session memory）包裝成「Anthropic 論文」。
2. **數字口徑不一致**：摘要說 naive 做法會到 180,000，圖 (b) 卻寫 naive 13,887。
3. **只報了視窗大小，沒報品質**：寫了 same task、same model，卻沒有任務成功率。
4. **20 行 prompt 做不到 (b)(c)**：模型沒辦法靠一句指令丟掉自己的歷史，重置要在 harness 層處理（auto-compact、`/compact` 或外層腳本）。(d) 也得另外設定 subagent。
5. 附的中文是機翻（「代理紙」、「文脈縮縮」）。

> 補充：cron + `claude -p` + md + git 的做法，每次都開新的 context、狀態寫進檔案，本來就是 (a)(c)(e) 的平民版。

---

## 3. 不是 Claude Code、不是 Claude 模型，這些方法也適用嗎？

**大部分適用。這六招是 harness 的設計模式，不是 Claude 獨有的功能。**

**不依賴特定模型，直接搬就能用**

- **(a) 狀態寫磁碟、(e) replay log、(f) skills**：純工程，有檔案系統和工具呼叫就能做。
- **(b)(c) 固定視窗、定期重置**：本質上是一個外層迴圈：每 N 步做一次摘要、清掉 messages、把摘要塞回去。Anthropic API 有內建 compaction，其他家就自己寫，大約幾十行。
- **(d) 用小模型寫摘要**：可以跨廠牌混用。
- **Prompt caching**：各家概念相通，機制不同（有的要自己標斷點，有的自動抓前綴），計價和 TTL 也不一樣，要查各家文件。共通原則：靜態內容放前面，前綴裡不要放時間戳或其他動態值。

**會因模型而有差別**

1. **指令遵循的穩定度**：比較弱的模型常忘了寫檔、漏步驟、格式寫錯。對策是用程式強制寫 state 和 log，不要指望模型自己記得。
2. **摘要品質就是天花板**：小模型的摘要容易漏掉關鍵決策。改用固定 schema（目標／已完成／決策／待辦／檔案路徑），會比自由文字穩定。
3. **地端小模型反而更需要這套**：視窗小、長 context 退化得快，固定視窗帶來的效益更大。Qwen、Gemma 這類地端部署最值得套 (a)(b)(c)。

**通用原則：能用程式保證的，就不要寫在 prompt 裡。**那張圖把全部規則寫成 20 行 prompt，正是它最弱的地方；換成指令遵循比較差的模型，問題只會更明顯。

---

## 4. Neon 那麼強，還需要人帶嗎？（「退掉 Claude 跟 GPT 改訂 Google AI Ultra」那篇貼文）

**還是要，而且貼文自己就寫出了人的角色：「你要跟他許願」、「至少要開 High」、「系統留給他的路」，都是人先鋪好的。**

### 白話翻譯

- 作者退掉 Claude 和 GPT，改訂 200 美元的 Google 方案。一開始 Neon 在他的工作流考試裡輸給另外兩家，只拿來做小事。後來其他家額度用完，只好讓它 review PR，發現它快到像在偷懶，但測試都過了。
- 他故意不給工具，丟小孩的塗鴉加上臉書連結，看它能不能自己找到路去看影片。結果它 20 分鐘就自己做完了。
- 「他可以真正了解大型專案裡面的原則跟目標…」這段的白話是：**它看得懂專案為什麼這樣設計，敢刪掉看起來重要、其實多餘的檢查，三四輪就重構完，交付品質和原本一樣。**
- 三家比較（翻譯工作流，產出 120 頁說明書）：

| | 開發／優化時間 | 品質 | 實跑時間 | 弱點 |
|---|---|---|---|---|
| GPT 5.6–6.2 | 約 3 個月 | 92 分 | 約 6 小時 | 重複內容看多了會被「催眠」，搞不清楚哪條原則是誰定的 |
| Fable 5.2 | 3 個多工作天 | 95 分 | 約 3 小時 | 懂架構但太慢；context 一大，會被 GPT 留下的垃圾帶偏 |
| Neon xHigh | 預估 3～4 小時重構 | — | — | 要你開口要求；開口之後能直接追到 bug 的源頭與影響，連以前錯的補丁都翻出來 |

- 結尾：「降智前趕快上，降智後趕快跑」。強的是 Antigravity 這套 harness，不是 Gemini 這個模型本身。

### 要打折的地方

1. **「偷懶但測試都過」是警訊，不是優點**：測試過了，可能只是測試沒蓋到。「敢切掉重要的驗證」也一樣：切對是洞察，切錯就是埋雷，判斷切得對不對正是人的工作。
2. **第三棒效應**：Neon 接手的是 Fable 已經去重過的版本。GPT 的三個月是從零開發，Neon 是在整理好的基礎上重構，兩者不能直接比。
3. **3～4 小時只是預估**，92、95 分是作者自己的評分，而且只有一個專案的樣本。
4. **問模型「你底層有什麼不同」，答得再像樣也不能當真**：模型對自己的架構沒有可靠的自知，那比較像說得通的猜測。

### 結論

人帶的方式變了，但沒有消失：從「教它怎麼做」，變成**定目標與原則、選推理強度、鋪好路、驗收它砍掉的東西**。token 再多，瓶頸還是驗收。

---

## 參考來源

- [Anthropic Commercial Terms of Service](https://www.anthropic.com/legal/commercial-terms)（D.4 使用限制：禁止用服務訓練競爭的 AI 模型）
- [Antigravity Docs — Teamwork agent teams (/teamwork)](https://antigravity.google/docs/teamwork)
- [Claude Platform Docs — Compaction](https://platform.claude.com/docs/en/build-with-claude/compaction)（觸發門檻至少 50,000 tokens）
- [Context Compaction in Claude Code: A Five-Layer Cascade](https://finisky.github.io/en/claude-code-context-compaction)（大型工具結果寫磁碟，只留預覽）
- [Compaction: How Long-Running Agents Beat the Context Rot Problem](https://medium.com/@pankaj_pandey/compaction-how-long-running-agents-beat-the-context-rot-problem-fc12d4cdeb7b)
