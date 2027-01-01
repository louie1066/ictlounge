#!/usr/bin/env python3
"""Build a standard branching mind map (centre, curved branches, underlined words) on one A3 page.

    python3 scripts/mind_maps/branch.py OUT_FOLDER [unit numbers]

Reads branch-NN.txt: "# heading | colour | R or L" starts a main branch on the right or left; "-", "--", "---" are
deeper branches. "=== page" starts another page. **bold**, [+] and {icon} work as in build.py. The text is made as large as the
page allows (never under 8 pt); then lesson items and wrapped lines are checked."""
import html
import json
import re
import subprocess
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

from build import COLOURS, inline

HERE = Path(__file__).resolve().parent


def logo():
    """The site's header logo, with its white lettering darkened so that it shows on paper."""
    svg = (HERE.parents[1] / "images/brand/computelounge-logo-header-v6.svg").read_text(encoding="utf-8")
    svg = re.sub("#ffffff|#e0f2fe", "#435a6e", svg[svg.index("<svg"):], flags=re.I)
    return re.sub(r'(<svg[^>]*?) width="[^"]*" height="[^"]*"', r'\1 width="100%"', svg, count=1)


def read(path):
    unit = title = ""
    pages, stack = [[]], []
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("unit:"):
            unit = line[5:].strip()
        elif line.startswith("title:"):
            title = line[6:].strip()
        elif line.startswith("=== page"):
            if pages[-1]:
                pages.append([])
        elif line.startswith("# "):
            name, colour, side = [x.strip() for x in line[2:].split("|")]
            pages[-1].append({"html": inline(name), "colour": COLOURS[colour][0], "side": side, "kids": []})
            stack = [pages[-1][-1]]
        elif m := re.match(r"(-+) (.+)", line):
            node = {"html": inline(m[2]), "kids": []}
            stack = stack[:len(m[1])]
            stack[-1]["kids"].append(node)
            stack.append(node)
    return unit, title, pages


STOP = set("a an the of and or to in on is are it its by for with as be can e g from that this than".split())


def words(s):
    """The words that carry meaning, without HTML tags, plural or verb endings."""
    s = html.unescape(re.sub(r"<svg.*?</svg>|<[^>]+>", " ", s, flags=re.S)).lower().replace("’", "'")
    return {re.sub(r"(?<=\w{3})(ing|ed|es|s)$", "", w) for w in re.findall(r"[a-z0-9]+(?:\.[0-9]+)?", s) if w not in STOP}


def missing_items(unit, pages):
    """Items whose words (from unit-NN.items.txt) are not all inside any one branch of the map."""
    def text(n):
        return " ".join([n["html"], *map(text, n["kids"])])
    blocks = [words(t["html"] + " " + text(k)) for topics in pages for t in topics for k in t["kids"]]
    bad, total = [], 0
    for line in (HERE / f"unit-{unit:02}.items.txt").read_text(encoding="utf-8").splitlines():
        if "::" in line and not line.startswith("%"):
            total += 1
            item, phrases = line.split("::", 1)
            for w in map(words, phrases.split(" + ")):
                gap = min((w - b for b in blocks), key=len)
                if gap:
                    bad.append(f"{item.strip()}: {' '.join(sorted(gap))}")
    return bad, total


def page_html(unit, title, topics, part):
    plus = '<br><span class="plus">+</span> = added from the syllabus' if 'class=\\"plus' in json.dumps(topics) else ""
    return f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Unit {unit} Mind Map: {title}</title>
<style>{(HERE / 'branch.css').read_text()}</style></head><body>
<svg id="lines"></svg><div id="centre"><b>Unit {unit}</b><span>{title}{part}</span></div>
<div id="logo">{logo()}</div>
<p id="foot">IGCSE ICT (0417)<br>computelounge.com{plus}</p>
<script>const TOPICS = {json.dumps(topics)};
{(HERE / 'branch.js').read_text()}</script></body></html>"""


def main():
    out = Path(sys.argv[1])
    out.mkdir(parents=True, exist_ok=True)
    units = sys.argv[2:] or [p.stem[-2:] for p in sorted(HERE.glob("branch-??.txt"))]
    with sync_playwright() as p:
        browser = p.chromium.launch()
        for u in units:
            unit, title, pages = read(HERE / f"branch-{int(u):02d}.txt")
            name = out / f"Unit {int(unit):02d} Branch Mind Map"
            parts = []
            for n, topics in enumerate(pages, 1):
                page = browser.new_page(viewport={"width": 1587, "height": 1122}, device_scale_factor=2)
                page.set_content(page_html(unit, title, topics, f" ({n}&nbsp;of&nbsp;{len(pages)})" if len(pages) > 1 else ""))
                page.evaluate("document.fonts.ready")
                print(f"Unit {unit} page {n}:", page.evaluate("draw()"))
                part = f"{name} p{n}" if len(pages) > 1 else str(name)
                page.pdf(path=f"{part}.pdf", width="1587px", height="1122px", print_background=True)
                page.screenshot(path=f"{part}.png")
                page.close()
                parts.append(f"{part}.pdf")
            if len(parts) > 1:
                subprocess.run(["pdfunite", *parts, f"{name}.pdf"], check=True)
                for f in parts:
                    Path(f).unlink()
            missing, total = missing_items(int(unit), pages)
            print(f"  {total} lesson items; words to check by eye:", *missing, sep="\n  ")
        browser.close()


if __name__ == "__main__":
    main()
