#!/usr/bin/env python3
"""Build the IGCSE ICT mind maps from the text files in this folder.

    python3 scripts/mind_maps/build.py OUT_FOLDER [unit numbers]      (needs Playwright with Chrome, Fira Sans and pdftotext)

unit-01.txt .. unit-10.txt hold the words of each map; art.json holds the icons and diagrams; README.md explains the format.
For each unit this writes "Unit 01 Mind Map.pdf" and a PNG of every page, then reports any overlap, overflow or missing lesson item
(unit-01.items.txt lists what the lessons teach, and the words that cover it on the map)."""
import html
import json
import re
import subprocess
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
ART = json.loads((HERE / "art.json").read_text(encoding="utf-8"))
COLOURS = {"blue": ("#1b4b8a", "#eaf1fa"), "green": ("#0b6152", "#e8f5f1"), "purple": ("#5b2a86", "#f3ecf9"),
           "orange": ("#96380a", "#fcf0e8"), "crimson": ("#9b1240", "#fcebf0"), "slate": ("#37474f", "#edf1f3"),
           "teal": ("#0b5a73", "#e6f3f7"), "olive": ("#4b5a0e", "#f3f6e3"), "brown": ("#6b3e1d", "#f7efe8"),
           "plum": ("#7a1f6e", "#f8eaf5"), "navy": ("#2a2f7a", "#ececf8")}


def svg(name, cls):
    w, h, body = ART[name]
    return f'<svg class="{cls}" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{body}</svg>'


def inline(s):
    """**bold**, //italic//, [+] (added from the syllabus), {icon} and ";;" between the bullets of a table cell."""
    if ":::" in s:                       # "Name ::: one ;; two": a plain first line, then bullets
        name, rest = s.split(":::", 1)
        return f"<p>{inline(name)}</p>" + inline(rest + (" ;;" if ";;" not in rest else "")).replace('<p class="bullet"></p>', "")
    if ";;" in s:
        return "".join(f'<p class="bullet">{inline(x)}</p>' for x in s.split(";;"))
    s = html.escape(s.strip(), quote=False)
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
    s = re.sub(r"(?<!:)//(.+?)(?<!:)//", r"<i>\1</i>", s)
    s = s.replace("[+]", '<span class="plus">+</span>')
    return re.sub(r"\{([a-z0-9-]+)\}\s*", lambda m: svg(m[1], "icon"), s)


def table(rows):
    head, *body = rows
    plain = head.startswith("|=")        # "|=" : no heading column
    cells = lambda r: [inline(c) for c in re.split(r"(?<!\\)\|", r.lstrip("|").lstrip("=").strip().rstrip("|"))]
    cols = len(cells(head))
    out = "<tr>" + "".join(f"<th{' style=width:35%' if c == 'What and uses' else ''}>{c}</th>" for c in cells(head)) + "</tr>"
    for r in body:
        cs = cells(r)
        if len(cs) != cols:
            sys.exit(f"Table row has {len(cs)} cells, not {cols}: {r}")
        if r.startswith("|="):           # a second heading row inside the table; the rows under it have no heading column
            plain = True
            out += "<tr>" + "".join(f"<th>{c}</th>" for c in cs) + "</tr>"
            continue
        out += "<tr>" + "".join(f'<td{"" if plain or n else " class=first"}>{c}</td>' for n, c in enumerate(cs)) + "</tr>"
    return f"<table>{out}</table>"


def card(title, lines):
    out, i = [f"<h3>{inline(title)}</h3>"], 0
    while i < len(lines):
        s = lines[i]
        if s.startswith("|"):
            j = i
            while j < len(lines) and lines[j].startswith("|"):
                j += 1
            out.append(table(lines[i:j]))
            i = j
            continue
        if s.startswith("!"):
            out.append('<div class="art">' + "".join(svg(n, "diagram") for n in s[1:].split()) + "</div>")
        elif s.startswith("-- "):
            out.append(f'<p class="sub">{inline(s[3:])}</p>')
        elif s.startswith("- "):
            out.append(f'<p class="bullet">{inline(s[2:])}</p>')
        else:
            out.append(f"<p>{inline(s)}</p>")
        i += 1
    return f'<div class="card">{"".join(out)}</div>'


def parse(path):
    """-> settings, [page: {"layout", "sections": [{"label", "colour", "rows"}]}]"""
    meta, pages, section, cards = {}, [], None, None
    for raw in path.read_text(encoding="utf-8").splitlines():
        s = raw.strip()
        if not s or s.startswith("%"):
            continue
        if re.match(r"(unit|title|size): ", s):
            k, v = s.split(": ", 1)
            meta[k] = v
        elif s.startswith("=== page"):
            pages.append({"layout": s[8:].strip(), "sections": []})
        elif s.startswith("# "):
            label, colour = (x.strip() for x in s[2:].rsplit("|", 1))
            section = {"label": label, "colour": colour, "cards": []}
            pages[-1]["sections"].append(section)
        elif s.startswith("## "):
            side = s[3] if s[3] in "<>" else ""
            cards = []
            section["cards"].append((side, s[3:].lstrip("<> "), cards))
        else:
            cards.append(s)
    return meta, pages


def section_html(sec, n):
    rows, pair = [], None
    for side, title, lines in sec["cards"]:
        c = card(title, lines)
        if side:
            if pair is None or (side == "<" and pair[1]):     # a new "<" after a ">" starts a new pair
                pair = [[], []]
                rows.append(pair)
            pair[side == ">"].append(c)
        else:
            pair = None
            rows.append(c)
    out = "".join(f'<div class="row">{r}</div>' if isinstance(r, str) else
                  f'<div class="row pair"><div>{"".join(r[0])}</div><div>{"".join(r[1])}</div></div>' for r in rows)
    dark, light = COLOURS[sec["colour"]]
    return f'<section data-n="{n}" style="--c:{dark};--t:{light}"><div class="pill">{inline(sec["label"])}</div>{out}</section>'


def page_html(meta, pages, n):
    page = pages[n]
    title = meta["title"] + (f" ({n + 1} of {len(pages)})" if len(pages) > 1 else "")
    body = "".join(section_html(s, i) for i, s in enumerate(page["sections"]))
    plus = '<span class="plus">+</span> = added from the syllabus • ' if 'class="plus"' in body else ""
    return (f'<div class="page {meta.get("size", "A3")}" data-layout="{html.escape(page["layout"])}"><svg class="lines"></svg>{body}'
            f'<div class="hub"><span class="badge">Unit {meta["unit"]}</span><h1>{html.escape(title)}</h1><small>ComputeLounge</small></div>'
            f'<div class="foot">{plus}Cambridge IGCSE ICT 0417, 2026–2028, v3</div></div>')


def flat(s):
    s = re.sub(r"[‘’]", "'", s.replace("\u00a0", " "))
    s = re.sub(r"[“”]", '"', s)
    return re.sub(r"\s+", " ", re.sub(r"([-/])\s+", r"\1", s)).lower().strip()


def check_items(unit, pdf):
    """Every line "lesson item :: words on the map" must be found in the finished PDF (several phrases can be split by " + ")."""
    path = HERE / f"unit-{unit:02}.items.txt"
    if not path.exists():
        return [f"no {path.name}"], 0
    text = flat(subprocess.run(["pdftotext", "-raw", str(pdf), "-"], capture_output=True, text=True, check=True).stdout)
    bad, total = [], 0
    for line in path.read_text(encoding="utf-8").splitlines():
        if "::" in line and not line.startswith("%"):
            total += 1
            item, words = line.split("::", 1)
            bad += [f"NOT ON MAP: {item.strip()} -> {w.strip()!r}" for w in words.split(" + ") if flat(w) not in text]
    return bad, total


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    out = Path(sys.argv[1])
    out.mkdir(parents=True, exist_ok=True)
    units = [int(x) for x in sys.argv[2:]] or range(1, 11)
    css, js = ((HERE / f).read_text(encoding="utf-8") for f in ("map.css", "layout.js"))
    failed = False
    with sync_playwright() as p:
        browser = p.chromium.launch()
        for unit in units:
            meta, pages = parse(HERE / f"unit-{unit:02}.txt")
            size = meta.get("size", "A3")
            doc = (f'<!DOCTYPE html><html lang="en"><meta charset="utf-8"><title>Unit {unit} Mind Map: {html.escape(meta["title"])}</title>'
                   f'<style>@page{{size:{size} landscape;margin:0}}{css}</style>' + "".join(page_html(meta, pages, n) for n in range(len(pages))))
            tab = browser.new_page(viewport={"width": 1600, "height": 1130})
            tab.set_content(doc)
            tab.evaluate("document.fonts.ready")
            report = tab.evaluate(js)
            pdf = out / f"Unit {unit:02} Mind Map.pdf"
            tab.pdf(path=str(pdf), prefer_css_page_size=True, print_background=True)
            for n, el in enumerate(tab.query_selector_all(".page")):
                el.screenshot(path=str(out / f"u{unit:02}-{n + 1}.png"))
            tab.close()
            count = int(re.search(r"Pages:\s+(\d+)", subprocess.run(["pdfinfo", str(pdf)], capture_output=True, text=True).stdout)[1])
            problems = [x for r in report for x in r["problems"]]
            if count != len(pages):
                problems.append(f"PDF has {count} pages, not {len(pages)}")
            missing, total = check_items(unit, pdf)
            for n, r in enumerate(report, 1):
                print(f"Unit {unit} page {n}: {r['info']}")
            print(f"  {total - len(missing)} of {total} lesson items found; {len(problems)} layout problems")
            for x in problems + missing:
                print("  ", x)
            failed = failed or bool(problems or missing)
        browser.close()
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
