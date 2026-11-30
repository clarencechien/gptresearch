"""Merge only bundles computed for the current inbox contents into a fresh checkout."""

import shutil
import sys
from pathlib import Path
import research


def merge(artifact):
    for p in research.inputs():
        dest = research.destination(p)
        src = artifact / dest.relative_to(research.RESULT)
        dest.mkdir(parents=True, exist_ok=True)
        checkpoint = src / "checkpoint.json"
        if checkpoint.exists() and research.read(checkpoint).get(
            "input_sha256"
        ) == research.hashfile(p):
            shutil.copyfile(checkpoint, dest / "checkpoint.json")
            continue
        if not (src / "state.json").exists():
            continue
        state = research.read(src / "state.json")
        if state.get("input_sha256") != research.hashfile(p):
            continue
        complete = state.get("status") in research.STATUSES
        if complete:
            report = research.read(src / "report.json")
            if (src / "index.html").read_text(encoding="utf-8") != research.render(
                report
            ):
                raise ValueError("Invalid rendered artifact")
        if complete:
            (dest / "checkpoint.json").unlink(missing_ok=True)
        for name in (
            ["report.json", "index.html", "sources.json", "rounds.jsonl"]
            if complete
            else []
        ) + ["state.json"]:
            shutil.copyfile(src / name, dest / name)
    research.index()


if __name__ == "__main__":
    merge(Path(sys.argv[1]).resolve())
