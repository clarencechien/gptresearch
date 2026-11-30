import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from test_research import draft, research
import session


class SessionTests(unittest.TestCase):
    def test_publish_without_credentials_and_reject_changed_input(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            inbox = root / "inbox"
            inbox.mkdir()
            source = inbox / "新題.md"
            source.write_text("一個題目")
            with patch.multiple(
                research, ROOT=root, INBOX=inbox, RESULT=root / "result"
            ), patch.dict("os.environ", {}, clear=True):
                report = draft()
                report.update(
                    status="converged",
                    as_of="2026-11-30",
                    elapsed_seconds=300,
                    rounds=[
                        {
                            "question": str(i),
                            "finding": "確認來源",
                            "checked": ["a"],
                            "changed": i == 0,
                        }
                        for i in range(3)
                    ],
                )
                digest = research.hashfile(source)
                args = (source, digest, "gpt-6.2-astra", report)
                session.finish(*args)
                dest = research.destination(source)
                self.assertTrue((dest / "index.html").exists())
                state = (dest / "state.json").read_bytes()
                session.finish(*args)
                self.assertEqual(state, (dest / "state.json").read_bytes())
                source.write_text("更新的來稿")
                with self.assertRaises(ValueError):
                    session.finish(*args)
                self.assertEqual(state, (dest / "state.json").read_bytes())
