# Q05：AI 會亂講，這一年有變少嗎？

> 來自 DebugAfterDark 自動研究題庫（Q05），Clarence 2026-11-30 分流到 gptresearch 做初稿。研究截止日以實際調查日為準。

## 為什麼半年後還值得問

每代模型都說幻覺變少，可以量

## 一手來源起點

各家 system card、Vectara 幻覺排行、法院引用 AI 假判例資料庫（Charlotin）

## 台灣這一格

台灣法院或律師引用 AI 假資料的案例

## 一年後對帳什麼

假判例案件數、排行榜數字

## 與其他題的區隔

EP31 講「做完怎麼驗」，這題講錯誤率本身

---

## 附：我們手上的舊稿（Q05-ai-hallucination-trend.md，未核，只當待查證材料）

# Q05 · AI 會亂講，這一年有變少嗎？

- 題庫編號：Q05　類別：AI／信任與安全
- 研究日期：2026-11-22（下文「查詢日」皆為此日）
- 驗證標記：**【原文】** 已開原始頁面核對；**【轉述】** 只看到二手整理，精煉成報告前要再開原文
- 結論：**建議做成報告**。答案不是「有」或「沒有」，而是「看你怎麼量」，這本身就是好鉤子；有廠商自己的系統卡承認「更準但也更會亂講」，很少見。最弱的一環是台灣只有法官提醒，沒有正式案例數。

---

## 要回答的一個問題

**每次新模型出來都說「幻覺變少了」，那這一年 AI 亂講到底有沒有變少？**

副問題：
1. 「亂講」要怎麼量？為什麼不同排行榜給的答案差很多？
2. 為什麼模型會亂講？（不知道也要猜）
3. 模型變強了，現實世界的錯誤有變少嗎？（法院假判例）
4. 一般人用的時候，要看哪個數字？

## 一段話答案

看你量的是什麼。**答對的比例**一直在升，最新最強的模型在一份 41 個領域的閉卷測驗答對近八成。但**不知道的時候會不會硬答**，沒有跟著變好：Anthropic 自己的 Opus 5 系統卡寫，它比上一代準 11%，亂講的比例也高 6%。OpenAI 的研究說原因在考法：大部分評測只算答對，猜錯不扣分，模型就學會了猜。現實世界這邊，法院發現當事人引用 AI 假資料的裁判，一年從約 700 件累積到 2,300 件以上；這主要反映用的人變多，不能直接說模型變差，但也說明錯誤沒有消失。

## 數據

### A. 怎麼量

| 事實／數字 | 資料期間 | 來源 | 驗證 |
|---|---|---|---|
| AA-Omniscience：41 個領域、閉卷問答，答對 +1、答錯 −1、不答 0。「幻覺率」= 答錯 ÷（答錯＋部分對＋不答），也就是**不會的題目裡，有多少硬答** | 2025-11 推出，v1.1 於 2026 | [Artificial Analysis 介紹文](https://artificialanalysis.ai/articles/aa-omniscience-knowledge-hallucination-benchmark)、[評測頁](https://artificialanalysis.ai/evaluations/omniscience) | 【原文】 |
| 推出時（2025-11）：「all but three models are more likely to hallucinate than give a correct answer when given a difficult question」；最低幻覺率是 Claude 4.5 Haiku（文中一處寫 26%、一處寫 28%） | 2025-11-16 | 同上介紹文 | 【原文】（頁面自相矛盾，兩個數字都列） |
| 查詢日排行：答對率最高 Claude Fable 5.2 約 79%；幻覺率最低是 Gemini 4 Carbon／Argon 約 4% | 2026（頁面未標日期） | 同上評測頁 | 【原文】 |
| Vectara 摘要幻覺榜：給一份文件請模型摘要，看加了多少文件裡沒有的東西。最低 1.8%（螞蟻 finix_s1_32b），最高 24.2%；Claude Opus 5.5 9.9%、GPT-6 Sol 6.5%、GPT-6 Astra 8.7% | 2026-10-22 更新 | [Vectara GitHub](https://raw.githubusercontent.com/vectara/hallucination-leaderboard/main/README.md) | 【原文】 |

讀法：兩個榜量的是不同的事。Vectara 是「有原文可以對照時會不會加料」，AA-Omniscience 是「沒有原文時，不知道會不會硬答」。同一個模型在兩邊的名次可以差很遠。

### B. 為什麼會亂講

| 事實／數字 | 資料期間 | 來源 | 驗證 |
|---|---|---|---|
| OpenAI 論文主張：「standard training and evaluation procedures reward guessing over acknowledging uncertainty」 | 2025-09-05 | [OpenAI](https://openai.com/index/why-language-models-hallucinate/) | 【原文】 |
| SimpleQA：gpt-5-thinking-mini 不答 52%、答對 22%、答錯 26%；o4-mini 不答 1%、答對 24%、答錯 75%。舊模型「準確率」略高，但錯誤率是三倍 | 2025（GPT-5 系統卡） | 同上 | 【原文】 |

### C. 新模型實際怎樣

| 事實／數字 | 資料期間 | 來源 | 驗證 |
|---|---|---|---|
| Claude Opus 5 系統卡：「accuracy is 11% higher than Opus 4.8, but its rate of hallucinations is also 6% higher」；摘要寫「We found a surprising number of cases in which Opus 5 confidently stated an answer about which it was in fact unsure」 | 2026-07-24 | [Claude Opus 5 System Card](https://www-cdn.anthropic.com/b514064af1408018e64b1ad24e7d5e75850b4ffd/Claude+Opus+5+System+Card.pdf) 第 106–107 頁、第 2 頁 | 【原文】 |
| 有評論文把同一件事寫成「幻覺率升 14 點到 50%」 | 2026 | [eesel.ai](https://www.eesel.ai/blog/claude-opus-5-review) | 【轉述】（跟系統卡的 6% 量法不同，未對齊，報告不要用） |

### D. 現實世界：法院

| 事實／數字 | 資料期間 | 來源 | 驗證 |
|---|---|---|---|
| Charlotin 資料庫（HEC Paris）：法院**明確認定或暗示**當事人用了 AI 幻覺內容的裁判，累計 2,313 件，最後更新 2026-11-20 | 到 2026-11-17 | [AI Hallucination Cases](https://www.damiencharlotin.com/hallucinations/) | 【原文】 |
| 2025 年底約 712 件，九成是 2025 年的裁判 | 2025 年底 | [Bloomberg Law](https://news.bloomberglaw.com/litigation/ai-faked-cases-become-core-issue-irritating-overworked-judges) | 【轉述】 |
| 2026-04 超過 1,300 件，美國約 800 件 | 2026-04 | heise 引 NPR | 【轉述】 |
| 資料庫的國家篩選裡沒有台灣 | 查詢日 | 同上資料庫（只看了第一頁和篩選清單） | 【原文】（不能完全排除後面頁數有） |

讀法：件數一年漲三倍多，但分母（用 AI 寫書狀的人）也在暴增，這個數字**不能**拿來說模型變差。它能說的是：錯誤沒有消失，而且開始有代價（罰款、移送懲戒）。

### 台灣這一格

| 事實 | 時間 | 來源 | 驗證 |
|---|---|---|---|
| 桃園地院一件土地糾紛判決中，法官在判決書裡提醒當事人不要用 AI 寫上訴狀 | 2026-07 底 | [今周刊](https://www.businesstoday.com.tw/article/category/183027/post/202607310018/) | 【轉述】（判決書原文未查） |
| 律師專文：素人用生成式 AI 寫書狀常有漏洞，可能涉及誣告、誹謗 | 2026 | 動區、LINE TODAY 轉載 | 【轉述】 |

沒找到台灣法院正式認定「引用 AI 虛構判決」並處分的案例。

## 大家怎麼說（溫度計）

1. **「新模型幻覺大幅降低」**：每次發表會都這樣說。對照：通常講的是答對率或某一個榜。Opus 5 系統卡同時寫了「更準」和「更會亂講」，兩件事可以同時成立。
2. **「AI 幻覺已經解決了，只是你不會用」**：對照：OpenAI 自己說幻覺「remain a fundamental challenge for all large language models」。
3. **「AI 根本不能信」**：對照：在有原文可以對照的摘要任務，最好的模型加料率已經低於 2%，最差的也低於 25%。有原文和沒原文是兩回事。

## 反方

- **「幻覺率」被不答拉低**：一個模型如果大部分題目都說不知道，幻覺率會很漂亮，但沒用。AA 的 Omniscience Index（答對減答錯）比單看幻覺率公平。報告要兩個一起講。
- **法院件數是用量問題**：反方會說件數上升只代表更多人在用，不代表模型更差。這個反方是對的，報告要直接承認。
- **廠商說的「6% 更高」是相對值**還是百分點，系統卡沒寫清楚。報告要寫「略高」，不要誇大。

## 一年後可以對帳的點

| 要對的東西 | 現在的值 | 來源 | 對帳日 |
|---|---|---|---|
| Charlotin 資料庫累計件數 | 2,313（2026-11-20） | 資料庫首頁 | 2027-11-20 |
| AA-Omniscience 最高答對率／最低幻覺率 | 約 79%／約 4% | Artificial Analysis | 2027-11 |
| Vectara 榜最低／最高 | 1.8%／24.2%（2026-10-22） | Vectara GitHub | 2027-10 |
| 下一代旗艦系統卡是否還寫「更準但更會亂講」 | Opus 5：是 | 系統卡 | 下一次 Anthropic／OpenAI 旗艦發表 |

## 鉤子和標題方向

1. **流行說法對上資料**：「變準了」和「變少亂講」是兩件事。一家公司在自己的報告裡承認兩件事同時發生。
2. **一個具體畫面（考試比喻）**：選擇題不倒扣，空白就是零分，那當然要猜。AI 被考了幾百次這種試。
3. **一年後對帳**：去年底法院裡約 700 件，現在 2,313 件。
4. **聽眾自己的處境（收尾）**：要不要信，先問一件事：它手上有沒有原文？有原文、要它摘要，錯率是個位數；沒有原文、問它冷門事實，它不會的題目裡大部分會硬答。
5. 標題方向：「AI 變準了，但沒有比較老實」／「不倒扣的考試，教出會猜的 AI」

## 跟已做內容怎麼區隔

| 相近內容 | 重疊在哪 | 這篇怎麼分開 |
|---|---|---|
| EP31〈AI 幫你做完了，你知道它做對了嗎？〉 | 怎麼確認 AI 的輸出 | EP31 講驗收方法；這篇講錯誤率本身和怎麼量 |
| EP42–44 不讀程式碼系列 | 檢查 AI 產出 | 那是程式碼；這篇是事實陳述 |
| 重製候選 `illusion-of-thinking`（次選） | 推理模型的極限 | 那是推理能力；這篇是事實錯誤。若兩篇都做，不要放同一週 |
| EP21〈分不出 AI 寫的詩〉 | 對 AI 的信任 | 主題不同 |

已查（2026-11-22）：episodes/ 底下 script.json 的「幻覺」只出現在 EP13（「零利率的幻覺」，無關）；report-candidates.md 沒有以幻覺為主題的報告。

## 還沒查到的

1. **「6% 更高」是相對值還是百分點**：系統卡圖表的讀數沒取出（圖在 PDF 裡），要看圖 6.5.1.B。
2. **GPT-6 系列的系統卡**：OpenAI 最新系統卡的事實性章節沒查。
3. **AA-Omniscience 查詢日排行的具體日期**：頁面沒標，要截圖存證。
4. **台灣判決書原文**：桃園地院那件要在司法院裁判書系統找出字號。
5. **台灣律師公會是否有 AI 使用指引**：未查。
6. **Charlotin 資料庫逐年件數**：首頁只有累計，逐年要下載資料自己算。

## 自我檢查

- [x] 一個 A 級可核對數字（系統卡 11%／6%；Charlotin 2,313；OpenAI SimpleQA 表）
- [x] 一個有份量的反方（不答拉低幻覺率；法院件數是用量問題）
- [x] 台灣／聽眾連結（桃園地院提醒，【轉述】；聽眾使用建議）
- [x] 一年後對帳點
- [x] 三個數字重新核對過：Opus 5 11%／6%（系統卡 p.107 原文）、2,313（資料庫首頁）、SimpleQA 52/22/26 vs 1/24/75（OpenAI 頁）
- [x] 禁用詞檢查過
- [x] C 級來源只出現在「大家怎麼說」
