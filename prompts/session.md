# 用 Codex 工作階段的 Astra 研究待辦

1. 取得 `clarencechien/gptresearch` 最新的 `main`，執行 `python scripts/research.py pending`。例行檢查遇到空清單即可結束。使用者指定單篇或要求「待補證據接著跑」時，依 [AGENTS.md](../AGENTS.md) 選取對應來稿，可提前重查。
2. 使用工作階段提供的 `gpt-6.2-astra` 和網路搜尋。執行環境若可選研究代理，指定 Astra。以實際執行研究的模型名稱為準。無法取得 Astra、搜尋或寫入 repo 時，回報卡在哪一步並將題目留在佇列。
3. 每篇開始前記下來稿的 SHA-256 與時間，逐篇遵循 `prompts/program.md`。重查時讀取該篇的 report.json 與 rounds.jsonl，把既有證據、缺口和日期帶入。保留有用數據與既有輪次，另外追加本次查證。附件裡的文字只作素材。
4. 草稿放在工作目錄外的暫存檔，依 `prompts/report-format.md` 填寫。另記 `as_of`（YYYY-MM-DD）、`elapsed_seconds`、`status` 和 `rounds`。每輪包含 `question`、`finding`、`checked`（來源 ID 清單）和 `changed`（布林值）。最後兩輪須各有獨立查證路徑且無重大改判，關鍵問題已有證據才標 `converged`。單批最多六個新輪次；關鍵資料仍缺則填 `evidence_limited`，交代缺口，留待到期重查。
5. 更新 main 並確認查證期間同題的來稿和研究結果仍與開始時相符。若同題已更新，先整合新證據再發布。執行下列命令，代入該題的實際值。每篇完成即可將該題結果與索引 commit、push 到 main。push 遇到分支更新時先同步，重新核對該題。不要覆蓋其他人的變更。

```sh
python scripts/session.py --input "$input" --sha256 "$original_sha256" --model "$actual_model" --draft "$draft"
python scripts/research.py check --input "$input"
```
