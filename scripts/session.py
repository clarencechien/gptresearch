"""Publish one report actually researched by Astra inside a Codex session."""

import argparse
from datetime import date
from pathlib import Path

import research


def finish(p, digest, model, report):
    if p not in research.inputs() or research.hashfile(p) != digest:
        raise ValueError("Input changed or is outside inbox; recheck the source")
    if model != "gpt-6.2-astra":
        raise ValueError("Supply the actual Astra model from this session")
    rounds = report["rounds"]
    status = report["status"]
    if status not in research.STATUSES or not rounds:
        raise ValueError("Document the research rounds and their outcome")
    for row in rounds:
        if not (
            row["question"].strip()
            and row["finding"].strip()
            and row["checked"]
            and type(row["changed"]) is bool
        ):
            raise ValueError(
                "Each round needs a question, finding, citations and change verdict"
            )
    if status == "converged" and (
        len(rounds) < 3
        or any(r["changed"] for r in rounds[-2:])
        or rounds[-1]["question"] == rounds[-2]["question"]
    ):
        raise ValueError("Convergence needs two distinct, stable verification rounds")
    date.fromisoformat(report["as_of"])
    if type(report["elapsed_seconds"]) is not int or report["elapsed_seconds"] <= 0:
        raise ValueError("Record the time actually spent researching this input")
    dest = research.destination(p)
    statefile = dest / "state.json"
    prior = research.read(statefile) if statefile.exists() else {}
    if prior.get("input_sha256") == digest and (dest / "report.json").exists():
        if report == research.read(dest / "report.json"):
            research.deliver(p, report, prior)
            research.index()
            return
    batch = prior.get("batch", 1) + 1 if prior.get("input_sha256") == digest else 1
    state = {
        "input": p.relative_to(research.INBOX).as_posix(),
        "input_sha256": digest,
        "model": model,
        "execution": "Codex 工作階段 · Astra 網路研究",
        "status": status,
        "finished_at": research.now(),
        "active_seconds": report["elapsed_seconds"],
        "batch": batch,
        "next_review_at": (
            research.next_review(batch) if status == "evidence_limited" else None
        ),
    }
    research.deliver(p, report, state)
    research.index()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True, type=Path)
    parser.add_argument("--sha256", required=True)
    parser.add_argument("--model", required=True)
    parser.add_argument("--draft", required=True, type=Path)
    args = parser.parse_args()
    finish(args.input.resolve(), args.sha256, args.model, research.read(args.draft))
