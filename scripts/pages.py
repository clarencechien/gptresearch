"""Build a GitHub Pages reading copy from published report bundles."""
import argparse
import posixpath
from pathlib import Path
from urllib.parse import quote

import research
from report import esc


def build(output):
    output.mkdir(parents=True, exist_ok=True)
    if any(output.iterdir()):
        raise ValueError("Choose an empty site output directory")
    reports = []
    for source in research.inputs():
        bundle = research.destination(source)
        if not (bundle / "state.json").is_file():
            continue
        state = research.read(bundle / "state.json")
        if state.get("status") not in research.STATUSES:
            continue
        report = research.read(bundle / "report.json")
        relative = bundle.relative_to(research.RESULT) / "index.html"
        article = output / relative
        article.parent.mkdir(parents=True, exist_ok=True)
        back = posixpath.relpath("index.html", relative.parent.as_posix())
        nav = f'<nav aria-label="研究報告導覽"><a href="{back}">← 研究閱覽室</a></nav>'
        html = (bundle / "index.html").read_text(encoding="utf-8")
        article.write_text(html.replace("<body>", "<body>" + nav, 1), encoding="utf-8")
        status = "已收斂" if state["status"] == "converged" else "待補證據"
        date = esc(report["as_of"])
        reports.append((report["as_of"], relative.as_posix(), (
            f'<article><div class="meta"><time datetime="{date}">{date}</time>'
            f'<span class="status">{status}</span> <small>{len(report["sources"])} 筆來源</small></div><div><h2>'
            f'<a href="{quote(relative.as_posix())}">{esc(report["title"])}</a></h2>'
            f'<p>{esc(report["thesis"])}</p></div></article>'
        )))
    reports.sort(key=lambda x: x[1])
    reports.sort(key=lambda x: x[0], reverse=True)
    template = (research.ROOT / "templates/library.html").read_text(encoding="utf-8")
    library = template.replace("@@COUNT@@", str(len(reports))).replace(
        "@@REPORTS@@", "\n".join(row[2] for row in reports)
    )
    (output / "index.html").write_text(library, encoding="utf-8")
    (output / ".nojekyll").touch()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    build(parser.parse_args().output)
