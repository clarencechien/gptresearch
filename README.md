# gptresearch

把一份 Markdown 放進 [inbox/](inbox/)，就建立一個獨立研究題目。Astra 查證來稿的主張、追查反例與台灣資料，每個題目的報告、來源、證據與進度都寫進獨立的 [result/](result/) 子目錄。在 [Actions](https://github.com/clarencechien/gptresearch/actions/workflows/research.yml) 開啟成功的執行，下載 `research-results`，解壓縮後開啟 `index.html` 即可瀏覽全部文章。也可以從 repo 下載單篇 HTML，離線開啟或分享。

## 首批報告

| 來稿 | HTML 原始碼 | 可稽核的資料 |
|---|---|---|
| Neon 與脈絡工程 | [讀取 HTML](result/neon-context-engineering-notes/index.html) | [來源](result/neon-context-engineering-notes/sources.json) · [查證紀錄](result/neon-context-engineering-notes/rounds.jsonl) |
| 智慧、壓縮與關聯 | [讀取 HTML](result/intelligence_compression_session/index.html) | [來源](result/intelligence_compression_session/sources.json) · [查證紀錄](result/intelligence_compression_session/rounds.jsonl) |
| Character.AI 與 C3.ai | [讀取 HTML](result/character-ai-c3-ai-session-summary/index.html) | [來源](result/character-ai-c3-ai-session-summary/sources.json) · [查證紀錄](result/character-ai-c3-ai-session-summary/rounds.jsonl) |

三份首發報告由 Codex 工作階段指定的 `gpt-6.2-astra` 逐篇上網研究。各篇的 `state.json` 記錄來源為工作階段研究。下列 GitHub Actions 流程適用於後續來稿與重查，另存 Responses API 的搜尋憑據及模型識別碼。

## 啟用自動研究

1. 到本 repo 的 **Settings → Secrets and variables → Actions**，將可使用 Astra 和網路搜尋的 API 金鑰存為 `RESEARCH_API_KEY` repository secret。
2. 預設端點為 `https://api.openai.com/v1`，模型為 `gpt-6.2-astra`。若使用自有閘道，可用 repository variables 設定 `ASTRA_BASE_URL` 和對應的 `ASTRA_MODEL`。服務需支援 Responses API、`web_search`、來源清單和回傳實際模型名稱。研究器會檢查回應，模型或搜尋服務失敗時保留進度。
3. 將檔案提交至 `main` 的 `inbox/`（支援子目錄）。新增或修改來稿會觸發 **Research incoming Markdown**。Actions 必須能讀取 repo，發布 job 需要對預設分支的 Contents 寫入權。原稿、來源與報告會保存在本公開 repo。
4. 手動重查可至 **Actions → Research incoming Markdown → Run workflow**。輸入可選的單檔路徑，例如 `inbox/新的題目.md`。勾選 `refresh` 會重新蒐證；留空路徑且勾選會重查全部來稿。

## 怎樣算查到收斂

第一次檢索把來稿拆成三至七個可查證的問題，標出能改變主結論的關鍵問題。每輪保存資料期間、口徑、數值、引文網址、查詢路徑和仍待追查的反例。後續輪次讀取同一題的證據，保留可反駁的問題。附件與網頁內容都是待驗證資料。

API 流程要求連續兩輪各有新的搜尋路徑或來源，關鍵問題有交代，證據沒有造成重大改判，而且各題判斷與數字保持穩定，才標記 `converged`。這表示在記載的範圍與日期內得到穩定答案。每一批最多接受六輪；證據不足時也會發布目前答案，標記 `evidence_limited` 並記下缺口。排程在第一、二、四、八週的退避間隔後重查，往後間隔最多八週。新增證據可直接更新原來的 Markdown 觸發新研究。無須等排程。

每週一台北時間 09:17 檢查佇列，接續到期或中斷的工作。輸入內容以 SHA-256 識別。已收斂且來稿未變的題目會略過模型呼叫。中途失敗保留 `checkpoint.json` 和上一份完成的報告。發布前重新比對目前 main 的來稿內容，避免用舊稿的研究結果覆蓋新稿。Responses API 的搜尋與模型依所用帳號計費。

## 獨立執行與輸出

需要 Python 3.11 以上，執行器只使用標準函式庫。在 repo 根目錄執行。金鑰從環境變數讀取。

```sh
python scripts/research.py pending
python scripts/research.py run --input inbox/intelligence_compression_session.md
python scripts/research.py run
python scripts/research.py render
python scripts/research.py check
python -m unittest discover -s tests -v
```

| 檔案 | 用途 |
|---|---|
| `result/<題目>/index.html` | 完整 HTML 原始碼，內嵌 CSS 與 SVG、可展開的圖表數據、深色模式；開檔即可閱讀 |
| `report.json` | 報告結構、數據、反方、缺口、研究期間與耗時，可重新渲染 |
| `sources.json` | 來源、資料期間、文件性質、網址 |
| `rounds.jsonl` | 每行一輪。工作階段首發版記錄查核問題、證據與發現；API 版另含實際搜尋紀錄與前後判斷 |
| `state.json` | 最近完成狀態、來稿雜湊、模型、時間與下次重查時間 |
| `checkpoint.json` | 僅在研究尚未完成時存在，供下次續跑 |

[研究編輯規則](prompts/program.md) 將原提示詞改寫為適用不同題目的查證準則。[結構化交付格式](prompts/report-format.md) 定義單檔 HTML 所需的資料。流程借用 Karpathy autoresearch 的「固定評估規則、以紀錄決定下一輪」做法，將衡量對象換成研究問題、查證來源、反證與數字變化。[Karpathy 的 autoresearch](https://github.com/karpathy/autoresearch) · [Responses API 網路搜尋](https://developers.openai.com/api/docs/guides/tools-web-search)
