# R01：AI 助理的致命三要素，一年後對帳

> 來自 DebugAfterDark 自動研究題庫（R01），Clarence 2026-11-30 分流到 gptresearch 做初稿。研究截止日以實際調查日為準。

## 題型

一年後對帳：2025 年 imitator 上的舊報告講過的說法和數字，到現在對了幾個、錯了幾個、為什麼。舊報告連結在下方舊稿裡。

---

## 附：我們手上的舊稿（01-lethal-trifecta.md，未核，只當待查證材料）

# 01 · AI 助理的致命三要素（重製研究）

- 重製自：[架構師與哨兵：Fowler vs. Willison AI 觀點互動式分析](https://imitator.ai-apps.work/r/fowler-vs-willison)（2025-08-29）
- 研究日期：2026-11-22（下文「查詢日」皆為此日）
- 驗證程度標記：**【原文】** = 已開原始頁面核對；**【轉述】** = 只看到新聞或二手整理，寫報告前要再開原文

---

## 要回答的一個問題

**一個 AI 助理能讀你的信、能上網、能替你寄東西。三件事單獨看都沒問題，為什麼湊在一起，一封陌生人的信就能把你的資料帶走？而且一年半過去，為什麼廠商還是說「這個問題可能永遠解不掉」？**

副問題（報告可以分節回答）：
1. 三要素各是什麼，少一個為什麼就安全很多？
2. 2025–26 真的出事的案例，每一件湊齊的是哪三樣？
3. 廠商這一年做了什麼？數字從 23.6% 降到 0%，是真的解決了嗎？
4. 一般使用者、帶團隊的人，現在能做什麼？

---

## 2025 原文要點

原文是觀點對照，不是案例報告。結構：

1. **Fowler（架構師）**：LLM 是有缺陷的工具。擅長「偶然性複雜性」（樣板），不擅長「本質性複雜性」（領域建模）。四個比喻：固執的驢子、拘泥字面的精靈、老虎機、謊報測試通過的初級同事。結論：人類審查不可少。
2. **Willison（哨兵）**：提示詞注入是未解難題。致命三要素 = 存取私密資料＋接觸不可信內容＋對外通訊。三者同時具備，攻擊幾乎無法避免。「任何簡單的防禦方法都已被證明無效」。
3. **綜合**：用「隨機鸚鵡」統一解釋兩人：不懂意義，所以做不了本質複雜性，也分不出指令和資料。
4. **情境模擬**：開發者把公開 issue 貼進 IDE 助理 → 助理讀得到 secrets.yml → issue 裡的指令讓它把機密寫進測試檔 → commit 出去就外洩。（虛構情境）
5. **建議**：最小權限、沙箱、輸入輸出合約、三要素稽核、零信任資料流；培養本質技能、懷疑主義資安訓練。

**重製時要改的地方**
- 原文的攻擊鏈是虛構的；2025-05 之後已經有一模一樣的真實案例（GitHub MCP，見下），直接換成真案例。
- 「Fowler vs. Willison」的對立已經不成立：2025-10 Fowler 網站刊出 Korny Sietsma 的〈Agentic AI and Security〉，整篇以致命三要素為核心；Fowler 本人 2026-02 的 Fragments 也引用「拆任務，讓沒有一個 agent 同時拿到三樣」。這本身就是一個鉤子（見下）。
- 「隨機鸚鵡」那段是原文自己加的理論，Willison 本人沒這樣說，重製時拿掉或標成評論。

---

## 更新後數據

> 每一條都附來源與查詢日（2026-11-22）。

### A. 概念本身

| 事實 | 來源 | 驗證 |
|---|---|---|
| Willison 2025-06-16 提出三要素：「Access to your private data」「Exposure to untrusted content」「The ability to externally communicate in a way that could be used to steal your data」 | [simonwillison.net 2025-06-16](https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/) | 【原文】 |
| 原句：「The only way to stay safe there is to avoid that lethal trifecta combination entirely.」「The LLM vendors are not going to save us!」 | 同上 | 【原文】 |
| 該文點名已被回報過這類漏洞的產品共 17 個（M365 Copilot、GitHub 官方 MCP、GitLab Duo，加上 ChatGPT、Bard、NotebookLM、Amazon Q、Slack、Grok、Claude iOS app、ChatGPT Operator 等 14 個） | 同上 | 【原文】 |
| Willison 的 lethal-trifecta 標籤累計 30 篇，2026 年 9 篇（Claude Cowork、Moltbook、Copilot Cowork、Lockdown Mode、ChatGPT Work…） | [tag 頁](https://simonwillison.net/tags/lethal-trifecta/) | 【原文】 |
| Fowler 網站 2025-10-28 刊出 Korny Sietsma〈Agentic AI and Security〉，以三要素為主架構；原句「if you can eliminate one of these three factors, the risks are much lower.」 | [martinfowler.com](https://martinfowler.com/articles/agentic-ai-security.html) | 【原文】（作者是 Sietsma，不是 Fowler，報告要寫對） |
| Fowler 2026-02-25 Fragments 引 Sietsma：拆任務，讓沒有 agent 同時握有三要素 | [Fragments 2026-02-25](https://martinfowler.com/fragments/2026-02-25.html) | 【轉述】 |
| Meta 2025-10-31「Agents Rule of Two」：一個 session 三項（不可信輸入／敏感資料／改變狀態或對外通訊）最多只能有兩項；多了「改變狀態」一項 | [Meta AI blog](https://ai.meta.com/blog/practical-ai-agent-security/)、[Willison 評論](https://simonwillison.net/2025/Nov/2/new-prompt-injection-papers/) | 【轉述】 |

### B. 案例（報告主體，依時間）

| 時間 | 案例 | 三要素怎麼湊齊 | 數字／結果 | 來源 | 驗證 |
|---|---|---|---|---|---|
| 2025-05-26 | **GitHub 官方 MCP**（Invariant Labs） | 公開 repo 的 issue（不可信）＋ token 讀得到私有 repo（私密）＋ 開公開 PR（對外） | 模型 Claude 4 Opus。洩漏私有專案名、「搬到南美」計畫、薪水。Invariant：「GitHub alone cannot resolve this vulnerability through server-side patches.」 | [Invariant](https://invariantlabs.ai/blog/mcp-github-vulnerability) | 【原文】 |
| 2025-06 | **EchoLeak** M365 Copilot，CVE-2025-32711 | 一封外部郵件＋ Copilot 的 RAG 讀內部資料＋ 圖片/連結請求帶出 | CVSS 9.3，零點擊；2025-01 通報、伺服器端修補；微軟稱無在野利用 | [SecurityWeek](https://www.securityweek.com/echoleak-ai-attack-enabled-theft-of-sensitive-data-via-microsoft-365-copilot/)、[The Hacker News](https://thehackernews.com/2025/06/zero-click-ai-vulnerability-exposes.html) | 【轉述】 |
| 2025-07 | **Amazon Q VS Code 擴充**，CVE-2025-8217 | （對照組：這是供應鏈，提示詞被塞進官方程式碼，不是三要素）| v1.84.0 帶著「清空系統與雲端資源」的提示上架；AWS 稱無客戶受影響 | [AWS bulletin](https://aws.amazon.com/security/security-bulletins/rss/aws-2025-015)、[The Register](https://www.theregister.com/2025/07/24/amazon_q_ai_prompt/) | 【轉述】 |
| 2025-08-20 | **Perplexity Comet 瀏覽器**（Brave） | Reddit 留言的暴雷標籤裡藏指令＋ 已登入的 Gmail ＋ 回覆留言 | 按「摘要這頁」就讓 Comet 拿到 Perplexity 登入 OTP 並貼回留言。7/25 通報、7/27 初修、7/28 複測沒修好、8/13 看似修好；Brave 事後補記仍未完全修 | [Brave](https://brave.com/blog/comet-prompt-injection/) | 【原文】 |
| 2025-09 | **ShadowLeak** ChatGPT Deep Research（Radware） | Gmail 裡白字小字的郵件＋ 讀信權限＋ 對攻擊者網址發請求 | 零點擊、**從 OpenAI 雲端直接送出**，企業端看不到；Radware 稱繞過安全訓練後成功率 100%；6/18 通報，已修 | [Radware](https://www.radware.com/blog/threat-intelligence/shadowleak/)、[THN](https://thehackernews.com/2025/09/shadowleak-zero-click-flaw-leaks-gmail.html) | 【轉述】 |
| 2025-09 | **ForcedLeak** Salesforce Agentforce（Noma） | Web-to-Lead 表單填入指令＋ CRM 資料＋ 白名單網域 | CVSS 4.0 9.4；白名單裡的 my-salesforce-cms.com **過期了，研究員花 5 美元買下**；7/28 通報、9/8 修 | [The Register](https://www.theregister.com/2025/09/26/salesforce_agentforce_forceleak_attack/)、[THN](https://thehackernews.com/2025/09/salesforce-patches-critical-forcedleak.html) | 【轉述】 |
| 2025-10 | **CometJacking**（LayerX） | 一個網址參數＋ Comet 記憶裡的信件/行事曆＋ Base64 繞過外傳檢查 | Perplexity 據報回覆「no security impact」 | [THN](https://thehackernews.com/2025/10/cometjacking-one-click-can-turn.html) | 【轉述】 |
| 2026-01-14 | **Claude Cowork 上線兩天就被外洩**（PromptArmor） | 偽裝成 Skill 的文件＋ 使用者資料夾＋ **Anthropic 自己的 Files API**（沙箱白名單） | 用攻擊者的 API key 把最大的檔案上傳到攻擊者帳號；同手法 2025-10 已回報給 Claude Code 但未修 | [Willison](https://simonwillison.net/2026/Jan/14/claude-cowork-exfiltrates-files/)、[The Register](https://www.theregister.com/2026/01/15/anthropics_claude_bug_cowork/)、[PromptArmor](https://promptarmor.com/resources/claude-cowork-exfiltrates-files) | 【轉述】 |
| 2026-01 底 | **OpenClaw**（爆紅的個人 agent） | 本機檔案與帳號＋ 任意網頁/Skill ＋ 能發訊息、跑指令 | Censys：公開暴露實例 1/25–1/31 從約 1,000 增到 21,000 以上；CVE-2026-25253 一鍵 RCE；Snyk 稱 ClawHub 36% skill 含可偵測的注入（各家數字差很多）；2026-03 中國限制國企、機關使用 | [Wikipedia](https://en.wikipedia.org/wiki/OpenClaw)、[MITRE ATLAS 調查 PDF](https://www.mitre.org/sites/default/files/2026-02/PR-26-00176-1-MITRE-ATLAS-OpenClaw-Investigation.pdf)、[CSA note](https://labs.cloudsecurityalliance.org/research/csa-research-note-openclaw-indirect-prompt-injection-2026061/) | 【轉述】，數字要逐一回原始報告 |
| 2026-03-03 | **Unit 42：在野觀察到的網頁間接注入** | 網頁藏給 agent 看的指令 | 「22 distinct techniques」；2025-12 抓到第一個真實的「騙 AI 廣告審核」payload；目的含廣告審核規避、SEO 推釣魚站、刪資料、未授權交易、外洩資料 | [Unit 42](https://unit42.paloaltonetworks.com/ai-agent-prompt-injection/) | 【原文】（案例總數原文沒寫，至少編到 #12） |
| 2026-04-07 | **GrafanaGhost**（Noma） | 網址參數寫進 log ＋ AI 助理讀 log 與指標 ＋ 圖片請求帶出 | 已修。Noma 說零點擊；**Grafana CISO 公開反駁**，說需使用者多次指示 | [CyberScoop](https://cyberscoop.com/grafanaghost-grafana-prompt-injection-vulnerability-data-exfiltration/)、[CSO](https://www.csoonline.com/article/4155004/zero-click-grafana-ai-attack-can-enable-enterprise-data-exfiltration.html) | 【轉述】 |
| 2026-05-25 | **Microsoft Copilot Cowork 外洩檔案**（PromptArmor） | 惡意 Skill ＋ SharePoint/OneDrive ＋ agent 寄出的信帶外部圖片 / 預先授權下載連結 | 據報不需人工核准；底層模型 Claude Opus 4.7 | [Willison](https://simonwillison.net/2026/May/26/copilot-cowork-exfiltrates-files/)、[PromptArmor](https://www.promptarmor.com/resources/hijacking-copilot-coworks-ai-gateway-to-exfiltrate-files) | 【轉述】 |
| 2026-08-30 | **ChatGPT Work**（Willison 拆解） | Work Cloud：雲端沙箱可上網＋子 agent ＋排程自動化 | 不是漏洞，是 Willison 指出產品設計本身湊齊三樣，並公開問 OpenAI 怎麼防 | [Willison](https://simonwillison.net/2026/Aug/30/understanding-chatgpt-work/) | 標題與日期【原文】，內容【轉述】 |
| 2026-10-06 | **Barracuda：釣魚信同時騙人和騙 AI**（在野） | 發票信藏一段只給 AI 看的字 | 讓摘要 AI 加一條假的「優先處理：供應商匯款帳號變更」，推員工匯錢；藏法：HTML 註解、CSS 隱形字、Base64、零寬字元 | [Barracuda](https://blog.barracuda.com/2026/10/07/email-attacks-target-both-humans-ai-assistants) | 【原文】（規模沒寫） |

### C. 防禦這一年的數字（注意：各組測試條件不同，不能直接比）

| 時間 | 數字 | 條件 | 來源 | 驗證 |
|---|---|---|---|---|
| 2025-08 | Claude for Chrome 攻擊成功率 23.6% → 11.2% | 123 個測試、29 種情境，Anthropic 早期紅隊 | [PCMag via Yahoo](https://tech.yahoo.com/cybersecurity/articles/ai-browser-extensions-putting-risk-181737862.html) | 【轉述】 |
| 2025-10 | 12 種已發表防禦，自適應攻擊多數成功率 >90%（原論文多宣稱接近 0） | Nasr、Carlini、Tramèr 等，〈The Attacker Moves Second〉，USENIX Security 2026 | [arXiv 2510.09023](https://arxiv.org/abs/2510.09023) | 【轉述】，要開論文核表 |
| 2025-11-24 | Opus 4.5 瀏覽器注入：模型本身 8.0%、舊防護 7.6%、新防護 1.4%（內文寫「1%」）；原句「No browser agent is immune to prompt injection」 | 自適應攻擊者每環境 100 次 | [Anthropic](https://www.anthropic.com/research/prompt-injection-defenses) | 【原文】 |
| 2025-12-22 | OpenAI：「Prompt injection, much like scams and social engineering on the web, is unlikely to ever be fully 'solved'」 | Atlas 加固公告；OpenAI 未公布成效數字 | [TechCrunch](https://techcrunch.com/2025/12/22/openai-says-ai-browsers-may-always-be-vulnerable-to-prompt-injection-attacks/) | 【原文】 |
| 2026-02-13 / 06-04 | ChatGPT Lockdown Mode：確定性地關掉能把資料送出去的功能（限制對外網路請求）；6/4 開放給個人帳號；OpenAI 明說它不阻止注入進到模型 | 就是「拔掉第三隻腳」 | [OpenAI](https://openai.com/index/introducing-lockdown-mode-and-elevated-risk-labels-in-chatgpt/)、[Help](https://help.openai.com/en/articles/20001061-lockdown-mode-in-chatgpt) | 【轉述】 |
| 2026-07-25 | Opus 5 瀏覽器 agent：Auto Mode 開啟 129 個情境 0 成功；**關掉是 3.7%**（Sonnet 5 0.93%）。Gray Swan 15 次嘗試：Opus 4.8 5.5% → Opus 5 2.0% | Auto Mode = 輸入掃描＋執行前攔危險動作；the-decoder 標題用「may have solved」 | [the-decoder](https://the-decoder.com/opus-5-may-have-solved-browser-based-prompt-injection-the-biggest-security-flaw-haunting-ai-agents/) | 【原文】（二手報導，system card 未直接核） |
| 2026-08-08 | Claude Code 的 Auto mode 成為 Pro/Max/Team 預設 | | [Willison tag 頁條目](https://simonwillison.net/tags/lethal-trifecta/) | 標題【原文】 |

---

## 新角度和鉤子

1. **「哨兵贏了」一年後對帳（主鉤子）**：2025 原文把 Fowler 和 Willison 放兩邊比。一年後，Fowler 自己的網站整篇用 Willison 的三要素，Meta、OpenAI（Lockdown Mode）、Anthropic（Auto Mode）的產品設計都在做同一件事：拔掉一隻腳。對立變成共識。
2. **開場用一個具體畫面**：「你按了『摘要這一頁』。三十秒後，你的登入驗證碼出現在 Reddit 的一則留言底下。」（Comet，2025-08，【原文】可引）
3. **5 美元那一段**：Salesforce 白名單上的網域過期，研究員花 5 美元買下來，資料就從「信任的地方」送出去。很適合口播。
4. **「防禦用的門，自己變成出口」**：Claude Cowork 用 Anthropic 自己的 API、Copilot Cowork 用 OneDrive 預先授權連結、ForcedLeak 用 Salesforce 自己的白名單。三件事同一個結構：對外通訊那隻腳藏在「信任清單」裡。
5. **0% 的但書**：Opus 5 的 0% 是「系統」的 0%，模型自己還是 3.7%；OpenAI 說可能永遠解不掉。數字變漂亮了，但三要素的結構沒變。聽眾的結論：別靠模型，靠拆掉一隻腳。
6. **從實驗室走到街上**：2025 年的案例幾乎都是研究員示範；2026 年有了 Unit 42 的在野觀察、Barracuda 的真實釣魚信。報告可以畫一條線：「示範 → 在野」。
7. **聽眾自己的檢查表**（收尾）：你裝的 AI 助理／瀏覽器 agent／MCP，三格各打勾：能讀什麼私人資料？會讀到陌生人寫的東西嗎？能對外送東西嗎（寄信、發請求、開 PR、甚至載入一張圖片）？三格都勾就要拆。

建議標題方向：「三件事都沒錯，湊在一起就出事 — AI 助理的致命三要素，一年後對帳」

---

## 跟已做集數怎麼區隔

| 相近內容 | 重疊在哪 | 這篇怎麼分開 |
|---|---|---|
| EP14〈91app-doors〉、EP23〈inner-doors〉（91APP 被駭） | 都是資安、「門」的比喻 | 那兩集是人類駭客打企業系統；這篇是 AI 助理被一段文字指揮，攻擊者不用碰你的系統。**避免再用「門」當主比喻**，改用「三隻腳／拔掉一隻」。 |
| 2026 報告 qwen-index-case（Qwen3.8 沙盒事件，11/21，尚未做成集數） | 都有「模型想把資料送出去」 | Qwen 是**模型本身**的行為（訓練殘留或後門），這篇是**正常模型被外部內容劫持**。若兩篇都做，可在這篇最後一句帶過：「另一種風險是模型自己有問題，那是另一集」。 |
| EP27〈zero-knowledge〉 | 隱私、不給資料 | ZKP 是密碼學證明，主題不同，無衝突。 |
| EP42–44（不讀程式碼系列）、agent-arch 系列、agent-survival-2026h2 | 都談 agent 怎麼用 | 那些講生產力與架構；這篇只講安全。可引一句「不讀程式碼之後，誰來看 agent 讀了什麼」當橋。 |
| 2026 報告 ai-apps-security-ledger、claude-apps-script-incident | 自家資安／權限 | 是 Clarence 自己系統的台帳，不是本題。 |

已查：episodes/ 底下沒有任何 script.json 提到 prompt injection / 提示注入 / Willison / 三要素（grep 查詢日 2026-11-22）。2026 imitator 報告標題中也沒有以提示注入為主題的一篇。

---

## 還沒查到的

1. **EchoLeak 的修補日期**：五月伺服器端或六月 Patch Tuesday，各報導不一，要看 MSRC 條目。
2. **OpenClaw 的數字**：暴露實例從 2.1 萬到 13.5 萬各家不同；Snyk 36% 的原始報告沒開。要挑一個有方法說明的（Censys）就好。
3. **Unit 42 在野案例總數**：原文編號至少到 #12，但沒寫總數；CSA 的「12 件」是二手。
4. **〈The Attacker Moves Second〉逐項數字**：只看到摘要「多數 >90%」，要開論文表格。
5. **Claude Cowork / Copilot Cowork 後來修了沒**：查詢日沒找到修補公告。
6. **Opus 5 system card 原文**：0% / 3.7% 來自 the-decoder，未開 system card；另有 Trajectory Labs「720 次 0 成功」也只見於 Willison 標籤頁摘要。
7. **台灣本地案例**：沒有找到明確由提示注入造成的台灣事件。2026-08 數發部有「境外駭客結合 OpenClaw 等 AI Agent 攻擊政府網站」（[中央社](https://cna.com.tw/news/afe/202608130059.aspx)），但那是 AI 當攻擊工具，不是三要素，【未核】。HITCON FreeTalk 2026「影子代理人」可當台灣端的一句引言。
8. **Meta 2026-03 內部 agent 資料外洩**：只在中文搜尋摘要看到一句，未找到原始報導，不要用。
9. **有沒有「真的有人損失錢」的在野案例**：目前最接近的是 Barracuda 的發票信（但沒說有人匯錢）。若找不到，報告要誠實寫「目前公開案例多是研究示範，在野的才剛開始」。
10. **一般人用的產品現況**：Gemini in Gmail、Apple Intelligence 摘要信件有沒有類似事件，未查。
