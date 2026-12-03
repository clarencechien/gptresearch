"""Standalone, script-free Traditional Chinese report renderer."""

import html
import math
import textwrap
from urllib.parse import urlsplit


def esc(value):
    return html.escape(str(value), quote=True)


def url(value):
    u = urlsplit(value)
    if u.scheme not in ("https", "http") or not u.hostname or u.username or u.password:
        raise ValueError(f"Invalid source URL: {value}")
    return esc(value)


def validate(r):
    for key in ("title", "thesis", "lead"):
        if not isinstance(r.get(key), str) or not r[key].strip():
            raise ValueError("Missing " + key)
    sources = {s["id"]: s for s in r["sources"]}
    if len(sources) != len(r["sources"]) or not sources:
        raise ValueError("Source IDs must be unique")
    for s in sources.values():
        url(s["url"])
        if not all(s.get(k) for k in ("title", "period", "kind")):
            raise ValueError("Incomplete source")

    def refs(ids):
        if not ids or any(i not in sources for i in ids):
            raise ValueError("Unknown/missing source " + str(ids))

    if len(r["figures"]) < 6 or len(r["cards"]) != 3 or not r["answer"]:
        raise ValueError("Need six figures, three cards and an answer")
    if not all(r.get(k) for k in ("sections", "claims", "gaps", "data")) or not all(
        r["sides"].get(k) for k in ("counter", "support")
    ):
        raise ValueError("Missing research section")
    for row in [*r["cards"], *r["data"], *(p for f in r["figures"] for p in f["rows"])]:
        refs([row["source"]])
        if not row["label"] or not row["period"] or row["value"] in (None, ""):
            raise ValueError("Incomplete observation")
    for k in ("lead_sources", "answer_sources"):
        if k in r:
            refs(r[k])
    for f in r["figures"]:
        if "section" in f and (
            type(f["section"]) != int or not 0 <= f["section"] < len(r["sections"])
        ):
            raise ValueError("Invalid figure section")
        if not f["rows"] or not f["title"] or not f["unit"] or not f["note"]:
            raise ValueError("Incomplete figure")
    for x in [
        *r["sections"],
        *r["claims"],
        *r["sides"]["counter"],
        *r["sides"]["support"],
    ]:
        refs(x["sources"])
    for x in r["gaps"]:
        if x.get("sources"):
            refs(x["sources"])
        if not x["searched"] or not x["answer"]:
            raise ValueError("Undocumented gap")
    return sources


STYLE = """
:root{color-scheme:light dark;--bg:#f7f9f8;--paper:#fff;--ink:#142b2b;--muted:#405d5b;--line:#aac2ba;--accent:#126c52;--tint:#e4f1ea;--alt:#97501e}
@media(prefers-color-scheme:dark){:root{--bg:#122020;--paper:#182928;--ink:#ecf5ee;--muted:#c0d2c9;--line:#48645b;--accent:#86d9ae;--tint:#243e35;--alt:#edab78}}
*{box-sizing:border-box}html{background:var(--bg);color:var(--ink);font:17px/1.75 system-ui,sans-serif}body{max-width:59rem;margin:0 auto;padding:1.8rem clamp(1rem,4vw,3.2rem) 5rem;overflow-wrap:anywhere}h1,h2,h3{line-height:1.3;text-wrap:balance}h1{font:700 clamp(2.1rem,5vw,3.9rem)/1.18 Georgia,serif;margin:.48em 0}h2{margin:2.1em 0 .65em}h3{margin:1.65em 0 .6em}a{color:var(--accent);text-underline-offset:.2em}header{border-bottom:2px solid var(--accent);padding-bottom:1rem}header small{color:var(--muted)}.lead{font-size:1.16rem}.cards{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:.7rem}.card,figure{background:var(--paper);border:1px solid var(--line);border-radius:.65rem;padding:1rem}.card strong{font-size:1.55rem;display:block;color:var(--accent)}blockquote{border-left:4px solid var(--accent);margin:1.2em 0;background:var(--tint);padding:.7em 1em;font-weight:650}
figure{margin:1.1rem 0}figure h3{margin:.2em 0 .6em}figure svg{display:block;width:100%;max-width:38rem;height:auto;margin:auto}svg text{font:15px system-ui,sans-serif;fill:var(--ink)}.bar{fill:var(--accent)}.neg{fill:var(--alt)}.wire{stroke:var(--line);stroke-width:2}.box{fill:var(--tint);stroke:var(--line)}.legend,figcaption,small,.refs{font-size:.88rem;color:var(--muted)}.legend:before{content:'■ ';color:var(--accent)}summary{cursor:pointer;color:var(--accent);font-weight:600}details{margin-top:.7rem}.scroll{overflow:auto;max-width:100%}table{width:100%;border-collapse:collapse;font-size:.91rem}th,td{text-align:left;vertical-align:top;padding:.5rem;border-bottom:1px solid var(--line)}th{background:var(--tint)}dt{font-weight:700}dd{margin:.3em 0 1em}.take{font-weight:650}li{margin:.4rem 0}@media(max-width:600px){.cards{grid-template-columns:1fr}.card{padding:.7rem 1rem}body{padding:1rem}figure{padding:.65rem}td,th{padding:.35rem}.lead{font-size:1.03rem}}"""


def page(title, body, thesis=""):
    comment = (
        "<!-- 主軸：" + esc(thesis).replace("--", "—") + " -->\n" if thesis else ""
    )
    return (
        comment
        + '<!doctype html><html lang="zh-Hant-TW"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>'
        + esc(title)
        + "</title><style>"
        + STYLE
        + "</style></head><body>"
        + body
        + "</body></html>\n"
    )


def graph(rows):
    # A narrow viewBox keeps chart type legible on a phone. Long labels wrap.
    def lines(text, w):
        return textwrap.wrap(
            str(text), w, break_long_words=True, break_on_hyphens=False
        ) or [""]

    def label(x, y, text, tail=""):
        return f'<text x="{x}" y="{y}" {tail}>{esc(text)}</text>'

    vals = [r["value"] for r in rows]
    numeric = all(
        isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v)
        for v in vals
    )
    lo = min([0, *vals]) if numeric else 0
    hi = max([0, *vals]) if numeric else 0
    xpos = lambda v: 12 + 270 * (v - lo) / (hi - lo or 1)
    y = 16
    parts = []
    for r in rows:
        for line in lines(r["label"], 22):
            parts.append(label(12, y, line))
            y += 18
        if numeric:
            a, b = xpos(0), xpos(r["value"])
            parts.append(
                f'<rect class="{"neg" if b<a else "bar"}" x="{min(a,b):.2f}" y="{y-10}" width="{abs(a-b):.2f}" height="10" rx="2"/>'
            )
            parts.append(label(345, y, str(r["value"]), 'text-anchor="end"'))
            y += 27
        else:
            wrapped = lines(r["value"], 22)
            parts.append(
                f'<rect class="box" x="12" y="{y-12}" width="333" height="{len(wrapped)*19+9}" rx="5"/>'
            )
            for line in wrapped:
                parts.append(label(22, y + 3, line))
                y += 19
            y += 23
    return (
        '<svg role="img" aria-label="圖形資料，詳細值見下方表格" viewBox="0 0 360 '
        + str(y)
        + '">'
        + "".join(parts)
        + "</svg>",
        numeric,
    )


def annual_lines(rows):
    series = {}
    for row in rows:
        year, value = str(row["period"]), row["value"]
        if len(year) != 4 or not year.isascii() or not year.isdigit():
            raise ValueError("Line charts need four-digit years")
        if type(value) not in (int, float) or not math.isfinite(value):
            raise ValueError("Line charts need finite numeric observations")
        points = series.setdefault(row["label"], {})
        if int(year) in points:
            raise ValueError("Duplicate year in a line chart series")
        points[int(year)] = value

    first = min(min(points) for points in series.values())
    last = max(max(points) for points in series.values())
    low = min(0, min(min(points.values()) for points in series.values()))
    high = max(0, max(max(points.values()) for points in series.values()))
    step_size = (high - low or 1) / 4
    magnitude = 10 ** math.floor(math.log10(step_size))
    step = next(n * magnitude for n in (1, 2, 5, 10) if n * magnitude >= step_size)
    bottom = math.floor(low / step)
    top = max(bottom + 1, math.ceil(high / step))
    def xpos(year):
        return 68 + 269 * (year - first) / (last - first or 1)

    def ypos(value):
        return 169 - 154 * (value / step - bottom) / (top - bottom)

    parts = [f'<svg role="img" aria-label="年度趨勢，詳細值見下方表格" viewBox="0 0 360 {201 + 22 * len(series)}">']
    for tick in range(bottom, top + 1):
        value = tick * step
        y = ypos(value)
        parts.append(f'<line class="wire" x1="68" x2="337" y1="{y:.1f}" y2="{y:.1f}"/>')
        parts.append(f'<text text-anchor="end" x="64" y="{y+5:.1f}">{value:g}</text>')
    years = {first, last}
    if last - first >= 4:
        years.add((first + last) // 2)
    for year in sorted(years):
        parts.append(f'<text text-anchor="middle" x="{xpos(year):.1f}" y="189">{year}</text>')

    styles = (("accent", "none"), ("alt", "7 3"), ("ink", "2 3"))
    for index, (name, points) in enumerate(series.items()):
        color, dash = styles[index % len(styles)]
        stroke = f'stroke="var(--{color})" stroke-width="2.5" stroke-dasharray="{dash}"'
        path = []
        for year, value in sorted(points.items()):
            x, y = xpos(year), ypos(value)
            command = "L" if year - 1 in points else "M"
            path.append(f"{command}{x:.1f},{y:.1f}")
            if year - 1 not in points and year + 1 not in points:
                parts.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2" fill="var(--{color})"/>')
        parts.append(f'<path fill="none" {stroke} d="{" ".join(path)}"/>')
        y = 205 + 22 * index
        parts.append(f'<line {stroke} x1="68" x2="102" y1="{y}" y2="{y}"/>')
        parts.append(f'<text x="109" y="{y + 5}">{esc(name)}</text>')
    return "".join(parts) + "</svg>"


def render(r):
    sources = validate(r)

    def link(i):
        s = sources[i]
        return '<a href="' + url(s["url"]) + '">' + esc(s["title"]) + "</a>"

    def refs(ids):
        return (
            ' <span class="refs">'
            + " · ".join(link(i) for i in dict.fromkeys(ids))
            + "</span>"
            if ids
            else ""
        )

    def table(rows):
        out = (
            '<div class="scroll"><table><thead><tr>'
            + "".join(
                "<th>" + x + "</th>"
                for x in ["項目", "值", "單位／口徑", "期間", "出處"]
            )
            + "</tr></thead><tbody>"
        )
        for x in rows:
            out += (
                "<tr><td>"
                + esc(x["label"])
                + "</td><td>"
                + esc(x["value"])
                + "</td><td>"
                + esc(" ".join(str(x[k]) for k in ("unit", "note") if x.get(k)))
                + "</td><td>"
                + esc(x["period"])
                + "</td><td>"
                + link(x["source"])
                + "</td></tr>"
            )
        return out + "</tbody></table></div>"

    def para(s):
        return "<p>" + esc(s) + "</p>"

    card_ids = [c["source"] for c in r["cards"]]
    body = (
        "<header><small>研究報告 · "
        + esc(r.get("as_of", ""))
        + "</small><h1>"
        + esc(r["title"])
        + '</h1><p class="lead">'
        + esc(r["lead"])
        + refs(r.get("lead_sources", card_ids))
        + '</p></header><main><h2>答案先講</h2><div class="cards">'
    )
    for x in r["cards"]:
        body += (
            '<div class="card"><strong>'
            + esc(x["value"])
            + "</strong>"
            + esc(x["label"])
            + "<br><small>"
            + esc(x["period"])
            + " · "
            + link(x["source"])
            + "</small></div>"
        )
    body += (
        "</div><blockquote>"
        + esc(r["thesis"])
        + "</blockquote>"
        + "".join(para(s) for s in r["answer"])
        + refs(r.get("answer_sources", card_ids))
    )
    figures = [[] for _ in r["sections"]]
    allrows = list(r["data"])
    for idx, f in enumerate(r["figures"]):
        section = f.get(
            "section", min(len(figures) - 1, idx * len(figures) // len(r["figures"]))
        )
        if type(section) != int or not 0 <= section < len(figures):
            raise ValueError("Invalid figure section")
        if f.get("chart") == "line":
            plot = annual_lines(f["rows"])
            description = "各線按年比較，單位："
        else:
            plot, numeric = graph(f["rows"])
            description = "條長對應數值，單位：" if numeric else "方框列出各項對應關係，口徑："
        rows = [dict(x, unit=f["unit"]) for x in f["rows"]]
        allrows += rows
        figures[section].append(
            "<figure><h3>"
            + esc(f["title"])
            + '</h3><div class="legend">'
            + esc(description + f["unit"])
            + "</div>"
            + plot
            + "<figcaption>"
            + esc(f["note"])
            + " "
            + refs([x["source"] for x in rows])
            + "</figcaption><details><summary>圖的數字</summary>"
            + table(rows)
            + "</details></figure>"
        )
    for i, s in enumerate(r["sections"]):
        body += (
            "<section><h2>"
            + esc(s["heading"])
            + "</h2>"
            + "".join(para(t) for t in s["paragraphs"])
            + refs(s["sources"])
        )
        body += (
            "".join(figures[i])
            + '<p class="take">'
            + esc(s["takeaway"])
            + "</p></section>"
        )
    body += "<h2>流行說法逐句對帳</h2><dl>"
    for x in r["claims"]:
        body += (
            "<dt>"
            + esc(x["claim"])
            + "</dt><dd><strong>"
            + esc(x["verdict"])
            + "</strong>　"
            + esc(x["reason"])
            + refs(x["sources"])
            + "</dd>"
        )
    body += "</dl><h2>兩邊的證據</h2>"
    for key, title in [("support", "支持這個判斷"), ("counter", "反方與適用邊界")]:
        body += (
            "<h3>"
            + title
            + "</h3><ul>"
            + "".join(
                "<li>" + esc(x["text"]) + refs(x["sources"]) + "</li>"
                for x in r["sides"][key]
            )
            + "</ul>"
        )
    body += "<h2>查不到的地方，和目前的說法</h2><dl>"
    for x in r["gaps"]:
        body += (
            "<dt>"
            + esc(x["question"])
            + "</dt><dd>"
            + esc(x["answer"])
            + "<br><small>查核範圍　"
            + esc(x["searched"])
            + "</small>"
            + refs(x.get("sources", []))
            + "</dd>"
        )
    allrows += r["cards"]
    seen = set()
    unique = []
    for x in allrows:
        key = tuple(
            str(x.get(k, ""))
            for k in ("label", "value", "unit", "period", "source", "note")
        )
        if key not in seen:
            unique.append(x)
            seen.add(key)
    status = {
        "converged": "在已查範圍內收斂",
        "evidence_limited": "現有證據仍有限",
    }.get(r.get("status"), "待核對")
    body += (
        "</dl><h2>附錄 · 完整數據</h2>" + table(unique) + "<h3>來源與研究紀錄</h3><ol>"
    )
    for s in sources.values():
        body += (
            "<li>"
            + link(s["id"])
            + " · "
            + esc(s["kind"])
            + " · "
            + esc(s["period"])
            + "</li>"
        )
    body += (
        "</ol>"
        + para(
            status
            + "。研究耗時約 "
            + str(round(r.get("elapsed_seconds", 0) / 60, 1))
            + " 分鐘。"
            + str(r.get("timing_note", ""))
        )
        + "<details><summary>查看逐輪查證</summary><ol>"
    )
    for row in r.get("rounds", []):
        body += (
            "<li><strong>"
            + esc(row["question"])
            + "</strong>　"
            + esc(row["finding"])
            + refs(row.get("checked", []))
            + "</li>"
        )
    return page(r["title"], body + "</ol></details></main>", r["thesis"])
