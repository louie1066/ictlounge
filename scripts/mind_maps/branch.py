#!/usr/bin/env python3
"""Build a standard branching mind map (centre, curved branches, underlined words) on one A3 page.

    python3 scripts/mind_maps/branch.py OUT_FOLDER [unit numbers]

Reads branch-NN.txt: "# heading | colour | R or L" starts a main branch on the right or left; "-", "--", "---" are
deeper branches. **bold**, [+] and {icon} work as in build.py. The text is made as large as the page allows."""
import json
import re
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
    topics, stack = [], []
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("unit:"):
            unit = line[5:].strip()
        elif line.startswith("title:"):
            title = line[6:].strip()
        elif line.startswith("# "):
            name, colour, side = [x.strip() for x in line[2:].split("|")]
            topics.append({"html": inline(name), "colour": COLOURS[colour][0], "side": side, "kids": []})
            stack = [topics[-1]]
        elif m := re.match(r"(-+) (.+)", line):
            node = {"html": inline(m[2]), "kids": []}
            stack = stack[:len(m[1])]
            stack[-1]["kids"].append(node)
            stack.append(node)
    return unit, title, topics


def page_html(unit, title, topics):
    return f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Unit {unit} Mind Map: {title}</title>
<style>{(HERE / 'branch.css').read_text()}</style></head><body>
<svg id="lines"></svg><div id="centre"><b>Unit {unit}</b><span>{title}</span></div>
<div id="logo">{logo()}</div>
<p id="foot">IGCSE ICT (0417)<br>computelounge.com<br><span class="plus">+</span> = added from the syllabus</p>
<script>const TOPICS = {json.dumps(topics)};
{(HERE / 'branch.js').read_text()}</script></body></html>"""


def main():
    out = Path(sys.argv[1])
    out.mkdir(parents=True, exist_ok=True)
    units = sys.argv[2:] or [p.stem[-2:] for p in sorted(HERE.glob("branch-??.txt"))]
    with sync_playwright() as p:
        browser = p.chromium.launch()
        for u in units:
            unit, title, topics = read(HERE / f"branch-{int(u):02d}.txt")
            page = browser.new_page(viewport={"width": 1587, "height": 1122}, device_scale_factor=2)
            page.set_content(page_html(unit, title, topics))
            page.evaluate("document.fonts.ready")
            print(f"Unit {unit}:", page.evaluate("draw()"))
            name = out / f"Unit {int(unit):02d} Branch Mind Map"
            page.pdf(path=f"{name}.pdf", width="1587px", height="1122px", print_background=True)
            page.screenshot(path=f"{name}.png")
        browser.close()


if __name__ == "__main__":
    main()
