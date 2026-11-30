# gptresearch

**[開啟研究閱覽室](https://clarencechien.github.io/gptresearch/)**　直接閱讀最新報告、查看各篇的查證日期與研究狀態。新的研究成品提交到 main 後，GitHub Pages 會更新目錄。

把一份 Markdown 放進 [inbox/](inbox/)，就建立一個獨立研究題目。Astra 查證來稿的主張、追查反例與台灣資料，每個題目的報告、來源、證據與進度都寫進獨立的 [result/](result/) 子目錄。在 [Actions](https://github.com/clarencechien/gptresearch/actions/workflows/research.yml) 開啟成功的執行，下載 `research-results`，解壓縮後開啟 `index.html` 即可瀏覽全部文章。也可以從 repo 下載單篇 HTML，離線開啟或分享。

## 給下一個 Codex 工作階段

先讀根目錄的 [AGENTS.md](AGENTS.md)。從 repo 根目錄執行 `python scripts/research.py pending` 可列出新稿、改稿及到期題目。若使用者說「待補證據接著跑」，依交接指南列出所有 `evidence_limited` 題目，即使還沒到期也接續查證。每篇最新的缺口和進度都在 Git 裡，新工作階段可以直接接手。

| 執行時要查什麼 | 文件 |
|---|---|
| 如何選題、接手舊稿、提交並確認上線 | [Agent 交接指南](AGENTS.md) |
| 如何用已登入的 Astra 查證、記錄新輪次 | [工作階段研究步驟](prompts/session.md) |
| 如何選來源、寫台灣讀者版、判定收斂 | [研究編輯規則](prompts/program.md) |
| 草稿 JSON 的欄位、圖表和引用格式 | [報告資料格式](prompts/report-format.md) |

## 首批報告

| 來稿 | HTML 原始碼 | 可稽核的資料 |
|---|---|---|
| Neon 與脈絡工程 | [讀取 HTML](result/neon-context-engineering-notes/index.html) | [來源](result/neon-context-engineering-notes/sources.json) · [查證紀錄](result/neon-context-engineering-notes/rounds.jsonl) |
| 智慧、壓縮與關聯 | [讀取 HTML](result/intelligence_compression_session/index.html) | [來源](result/intelligence_compression_session/sources.json) · [查證紀錄](result/intelligence_compression_session/rounds.jsonl) |
| Character.AI 與 C3.ai | [讀取 HTML](result/character-ai-c3-ai-session-summary/index.html) | [來源](result/character-ai-c3-ai-session-summary/sources.json) · [查證紀錄](result/character-ai-c3-ai-session-summary/rounds.jsonl) |

## 用工作階段裡的 Astra 研究

首批三篇與後續研究都可以直接使用已登入 Codex 工作階段的 `gpt-6.2-astra` 與網路搜尋，不需要設定模型 API key。每份來稿獨立進入佇列。將檔案放入 `main` 的 `inbox/` 後，可以在有本 repo 存取權的 Codex 對話說「用 session 裡的 Astra 研究 gptresearch 的待辦」。也可指定要重查的單一檔案。

Codex 排程可以定期打開工作階段、讀取最新 main 並執行同一份[工作階段研究說明](prompts/session.md)。排程屬於 Codex 帳號；複製此 repo 的使用者可在自己的 Codex 建立任務。GitHub 收到 push 時會列出待辦、驗證已出版的 HTML 和資料，再提供下載檔。GitHub runner 自身無法喚醒或繼承你的登入工作階段。

## 怎樣算查到收斂

每題先拆成三至七個可核對的問題，逐輪記下查過的來源、資料期間、反例、台灣資料與仍待釐清的缺口。連續兩輪分別透過不同路徑核對後，只要關鍵問題均有證據，且結論及數字穩定，才標記 `converged`。每次至多做六個新輪次。仍有實質缺口的題目發布目前答案，標記 `evidence_limited`，接下來分別等一、二、四、八週再列入待辦。每週檢查時處理已到期的題目。

佇列用 SHA-256 識別輸入。來稿更新會重新列入待辦。已收斂且原稿未變的題目會略過。先查證、寫暫存草稿並核對原稿，再產生單篇所有檔案、更新索引並寫回 Git。研究進度可從各篇的 Git 歷史追查。

## 執行與輸出

需要 Python 3.11 以上，僅使用標準函式庫。

```sh
python scripts/research.py pending
python scripts/research.py check-published
python -m unittest discover -s tests -v
```

`pending` 列出待查題目，接著由工作階段上網研究。`scripts/session.py` 接收 Astra 完成的研究草稿、核對原稿並產生 HTML。工作階段的實際操作與參數見[研究說明](prompts/session.md)。另保留獨立的 Responses API 入口 `python scripts/research.py api-run`，僅這個選用命令讀取 `RESEARCH_API_KEY`。

| 檔案 | 用途 |
|---|---|
| `result/<題目>/index.html` | 完整 HTML 原始碼，內嵌 CSS 與 SVG、可展開的圖表數據、深色模式；開檔即可閱讀 |
| `report.json` | 報告結構、數據、反方、缺口、研究期間與耗時，可重新渲染 |
| `sources.json` | 來源、資料期間、文件性質、網址 |
| `rounds.jsonl` | 每行一輪。工作階段首發版記錄查核問題、證據與發現；API 版另含實際搜尋紀錄與前後判斷 |
| `state.json` | 最近完成狀態、來稿雜湊、模型、時間與下次重查時間 |
| `checkpoint.json` | 僅在研究尚未完成時存在，供下次續跑 |

[研究編輯規則](prompts/program.md) 將原提示詞改寫為適用不同題目的查證準則。[結構化交付格式](prompts/report-format.md) 定義單檔 HTML 所需的資料。流程借用 Karpathy autoresearch 的「固定評估規則、以紀錄決定下一輪」做法，將衡量對象換成研究問題、查證來源、反證與數字變化。[Karpathy 的 autoresearch](https://github.com/karpathy/autoresearch) · [Responses API 網路搜尋](https://developers.openai.com/api/docs/guides/tools-web-search)
