import copy
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import research
from report import render

U = "https://example.org/primary"


def draft():
    row = {
        "label": "範例",
        "value": 42,
        "unit": "點",
        "period": "2026",
        "source": "a",
        "note": "示範",
    }
    return {
        "title": "測試 <img onerror=bad>",
        "thesis": "資料能回答問題",
        "lead": "檢查",
        "answer": ["答", "說明"],
        "cards": [dict(row) for _ in range(3)],
        "sources": [
            {"id": "a", "url": U, "title": "原文", "period": "2026", "kind": "一手"}
        ],
        "sections": [
            {
                "heading": "得到結果",
                "paragraphs": ["可重現"],
                "takeaway": "小結",
                "sources": ["a"],
            }
        ],
        "claims": [
            {"claim": "說法", "verdict": "部分", "reason": "定義", "sources": ["a"]}
        ],
        "sides": {
            k: [{"text": "依據", "sources": ["a"]}] for k in ("counter", "support")
        },
        "gaps": [
            {
                "question": "台灣可比嗎",
                "searched": "主計總處目錄",
                "answer": "期間不同",
                "sources": ["a"],
            }
        ],
        "figures": [
            {"title": "圖" + str(i), "unit": "點", "note": "測試", "rows": [row]}
            for i in range(6)
        ],
        "data": [row],
    }


def review():
    qs = [
        {"id": str(i), "question": "問題" + str(i), "critical": True} for i in range(3)
    ]
    fs = [
        {
            "id": q["id"],
            "verdict": "qualified",
            "answer": "有條件",
            "urls": [U],
            "numbers": [],
        }
        for q in qs
    ]
    return {
        "questions": qs,
        "findings": fs,
        "question": "查核",
        "finding": "跨來源比較",
        "material_change": False,
        "critical_gaps": [],
        "counter_evidence": "反證",
        "counter_urls": [U],
        "taiwan_urls": [U],
        "taiwan": "台灣查核結果",
        "next_queries": ["反向查證"],
    }


class ResearchTests(unittest.TestCase):
    def test_annual_line_uses_the_observations_in_the_table(self):
        report = draft()
        figure = report["figures"][0]
        base = figure["rows"][0]
        figure.update(chart="line", rows=[
            dict(base, label="甲", period=str(year), value=value)
            for year, value in [(2004, 1), (2000, 1), (2001, 2)]
        ])
        output = render(report)
        self.assertRegex(output, r'<path [^>]*d="M[\d.,]+ L[\d.,]+ M[\d.,]+"/>')
        self.assertIn('<td>2004</td>', output)
        figure["rows"].append(figure["rows"][0])
        with self.assertRaisesRegex(ValueError, "Duplicate year"):
            render(report)

    def test_receipts_cannot_be_forged_by_model_text(self):
        o = {
            "status": "completed",
            "model": research.MODEL,
            "output": [
                {"type": "message", "content": [{"type": "output_text", "text": "{}"}]}
            ],
        }
        with self.assertRaises(ValueError):
            research.parse_response(o, True)
        o["output"].append(
            {
                "type": "web_search_call",
                "status": "completed",
                "action": {"query": "Q", "sources": [{"url": U}]},
            }
        )
        r, receipt = research.parse_response(o, True)
        self.assertIn(U, receipt["urls"])
        bad = review()
        bad["findings"][0]["urls"] = ["https://example.org/invented"]
        with self.assertRaises(ValueError):
            research.check_round(bad, receipt, [])

    def test_budget_and_independent_confirmation(self):
        a = review()
        prev = [
            {"record": a, "receipt": {"urls": [U], "routes": ["same"]}, "stable": False}
        ]
        self.assertFalse(research.stable(a, prev[0]["receipt"], prev))
        receipt = {"urls": [U], "routes": ["new angle"]}
        self.assertTrue(research.stable(a, receipt, prev))
        changed = copy.deepcopy(a)
        changed["findings"][0]["verdict"] = "refuted"
        self.assertFalse(research.stable(changed, receipt, prev))
        changed = copy.deepcopy(a)
        changed["critical_gaps"] = ["no filing"]
        self.assertFalse(research.stable(changed, receipt, prev))

    def test_resume_isolation_and_standalone_html(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            inbox = root / "inbox"
            inbox.mkdir()
            result = root / "result"
            p = inbox / "理論.md"
            p.write_text("主題 A")
            other = inbox / "財報.md"
            other.write_text("主題 B")
            calls = []
            interrupt = [True]

            def mock(instruction, payload, search):
                calls.append((payload, search))
                if search and len(calls) == 2 and interrupt[0]:
                    raise RuntimeError("temporary failure")
                receipt = {
                    "urls": [U],
                    "routes": ["query " + str(len(calls))],
                    "model": research.MODEL,
                    "response_id": "test",
                }
                return (review() if search else draft()), receipt

            with patch.multiple(
                research, ROOT=root, INBOX=inbox, RESULT=result
            ), patch.object(research, "provider", mock):
                with self.assertRaises(RuntimeError):
                    research.run(p)
                d = research.destination(p)
                self.assertEqual(len(research.read(d / "checkpoint.json")["ledger"]), 1)
                self.assertFalse((d / "state.json").exists())
                interrupt[0] = False
                research.run(p)
                state = research.read(d / "state.json")
                self.assertEqual(state["status"], "converged")
                self.assertEqual(len(state["ledger"]), 3)
                report = (d / "index.html").read_text()
                self.assertEqual(report.count("<svg "), 6)
                self.assertNotIn("<img", report)
                self.assertNotIn("<script", report)
                self.assertFalse((d / "checkpoint.json").exists())
                self.assertTrue((d / "rounds.jsonl").exists())
                before = len(calls)
                research.run(p)
                self.assertEqual(len(calls), before)
                research.run(other)
                research.index()
                self.assertTrue((result / "財報/index.html").exists())
                self.assertTrue(
                    all(
                        "主題 A" not in json.dumps(x, ensure_ascii=False)
                        for x, _ in calls[before:]
                    )
                )
                self.assertEqual(report, (d / "index.html").read_text())

    def test_budget_limited_report_reopens_when_due(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            inbox = root / "inbox"
            inbox.mkdir()
            p = inbox / "followup.md"
            p.write_text("time-sensitive question")
            result = root / "result"
            routes = []
            resolved = False

            def provider(instruction, payload, search):
                routes.append(str(len(routes)))
                receipt = {"urls": [U], "routes": routes[-1:], "response_id": "test"}
                if not search:
                    return draft(), receipt
                record = review()
                if not resolved:
                    record["critical_gaps"] = ["Await filing"]
                return record, receipt

            with patch.multiple(
                research, ROOT=root, INBOX=inbox, RESULT=result, MAX_ROUNDS=3
            ), patch.object(research, "provider", provider):
                research.run(p)
                state_path = research.destination(p) / "state.json"
                state = research.read(state_path)
                self.assertEqual(state["status"], "evidence_limited")
                self.assertFalse(research.revisit_due(state))
                self.assertEqual(len(routes), 4)
                research.run(p)
                self.assertEqual(len(routes), 4)
                state["next_review_at"] = "2000-01-01T00:00:00+00:00"
                research.write(state_path, research.encode(state))
                resolved = True
                research.run(p)
                state = research.read(state_path)
                self.assertEqual(state["batch"], 2)
                self.assertEqual(state["status"], "converged")
                self.assertIsNone(state["next_review_at"])
                self.assertEqual(len(state["ledger"]), 5)

    def test_dangerous_source_is_rejected(self):
        r = draft()
        r["sources"][0]["url"] = "javascript:alert(1)"
        with self.assertRaises(ValueError):
            render(r)


if __name__ == "__main__":
    unittest.main()
