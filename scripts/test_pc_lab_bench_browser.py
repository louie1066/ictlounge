#!/usr/bin/env python3
"""Browser test of the bench and clean activities on a bare page. Run: python3 scripts/test_pc_lab_bench_browser.py [picture folder]"""
import json, pathlib, sys, tempfile
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else tempfile.mkdtemp(prefix="bench-shots-"))
OUT.mkdir(parents=True, exist_ok=True)
PAGE = OUT / "page.html"
url = lambda f: (ROOT / f).as_uri()
PAGE.write_text(f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<link rel="stylesheet" href="{url('css/styles.css')}"><link rel="stylesheet" href="{url('css/pc-lab-bench.css')}"></head>
<body><main style="padding:12px;max-width:900px;margin:0 auto"><div id="m"></div></main>
<script src="{url('js/win-run.js')}"></script><script>window.WinCourse={{editor:function(){{}}}};</script>
<script src="{url('js/pc-lab.js')}"></script><script src="{url('js/pc-lab-bench.js')}"></script><script src="{url('js/pc-lab-clean.js')}"></script>
<script>window.open_lab=function(cfg,theme){{document.documentElement.setAttribute("data-theme",theme);var m=document.getElementById("m");m.innerHTML="";
window.ed=window.WinCourse.editor(m,{{win:cfg}},{{progress:{{code:{{}}}},saveProgress:function(){{}}}});}};</script></body></html>""", encoding="utf-8")

problems = []
def check(cond, text):
    if not cond:
        problems.append(text)

def layout(page, name):
    check(page.evaluate("document.documentElement.scrollWidth <= window.innerWidth"), name + ": the page scrolls sideways")
    boxes = page.eval_on_selector_all(".lab button", "bs => bs.filter(b => b.offsetParent).map(b => { const r = b.getBoundingClientRect(); return [b.getAttribute('aria-label') || b.textContent, r.x, r.y, r.width, r.height, b.className]; })")
    for n, x, y, w, h, c in boxes:
        check(w >= 39.5 and h >= 39.5, f"{name}: small button {n} {w:.0f}x{h:.0f}")
    over = [b for b in boxes if b[5] in ("bench-hit", "clean-spot")]
    for i, a in enumerate(over):
        for b in over[i + 1:]:
            ox = min(a[1] + a[3], b[1] + b[3]) - max(a[1], b[1]); oy = min(a[2] + a[4], b[2] + b[4]) - max(a[2], b[2])
            check(ox <= 2 or oy <= 2, f"{name}: buttons overlap: {a[0]} / {b[0]} ({ox:.0f}x{oy:.0f})")

def card(page, text):
    page.locator(".bench-card", has_text=text).click()
def hit(page, ident):
    page.locator(f'.bench-hit[data-id="{ident}"]').click()

with sync_playwright() as pw:
    browser = pw.chromium.launch()
    for width, height in ((320, 700), (390, 844), (768, 1000), (1280, 900)):
        page = browser.new_page(viewport={"width": width, "height": height})
        errors = []
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
        page.goto(PAGE.as_uri())
        for theme in ("light", "dark"):
            tag = f"{width}-{theme}"
            shot = lambda n: page.screenshot(path=str(OUT / f"{n}-{tag}.png"), full_page=True)
            # desktop, connected by clicking
            page.evaluate("([c,t]) => open_lab(c,t)", [{"lab": "bench", "pc": "desktop"}, theme])
            layout(page, "empty " + tag); shot("empty")
            card(page, "HDMI"); hit(page, "usb1")
            check("slanted" in page.inner_text(".lab-say"), tag + ": no refusal text")
            hit(page, "hdmi")
            for name, port in (("Keyboard", "usb1"), ("Mouse", "usb2"), ("Speakers", "audio"), ("Network", "network"), ("Monitor power", "wall2"), ("PC power", "pcsocket")):
                card(page, name); hit(page, port)
            for ident in ("wallswitch", "psu", "monitorbutton", "pcbutton"):
                hit(page, ident)
            check(page.evaluate("ed.ui.s.ready && ed.ui.s.sound"), tag + ": desktop not ready after clicking")
            layout(page, "full " + tag); shot("full")
            card(page, "Speakers")
            check(page.evaluate("ed.ui.s.plugged.speakers === null"), tag + ": unplug card")
            # keyboard only
            page.locator(".bench-card", has_text="Speakers").focus(); page.keyboard.press("Enter")
            page.locator('.bench-hit[data-id="audio"]').focus(); page.keyboard.press("Space")
            check(page.evaluate("ed.ui.s.plugged.speakers === 'audio'"), tag + ": keyboard plug")
            for fault in ("video", "input", "frozen", "sound"):
                page.evaluate("([c,t]) => open_lab(c,t)", [{"lab": "bench", "pc": "desktop", "fault": fault}, theme])
                layout(page, fault + " " + tag)
                if theme == "light" or fault == "video":
                    shot("fault-" + fault)
            page.evaluate("([c,t]) => open_lab(c,t)", [{"lab": "bench", "pc": "laptop", "fault": "battery"}, theme])
            layout(page, "laptop-flat " + tag); shot("laptop-flat")
            card(page, "Charger"); hit(page, "chargeport"); page.get_by_role("button", name="Wait a few minutes").click(); hit(page, "pcbutton")
            card(page, "Mouse"); card(page, "Mouse"); hit(page, "usb1"); hit(page, "wallswitch"); hit(page, "wallswitch")
            check(page.evaluate("ed.ui.s.ready"), tag + ": laptop not ready")
            layout(page, "laptop " + tag); shot("laptop")
            for item in ("screen", "keyboard", "vents", "mouse"):
                page.evaluate("([c,t]) => open_lab(c,t)", [{"lab": "clean", "item": item}, theme])
                layout(page, item + " " + tag)
                if theme == "light" or item == "screen":
                    shot("clean-" + item)
                page.get_by_role("button", name="Turn off").click(); page.get_by_role("button", name="Unplug").click()
                tool = "Can of compressed air" if item == "vents" else "Slightly damp cloth"
                page.get_by_role("button", name=tool).click()
                spots = page.locator(".clean-spot")
                for i in range(4):
                    spots.nth(i).click()
                    if i == 1 and theme == "light":
                        shot("half-" + item)
                if item != "vents":
                    page.get_by_role("button", name="Let it dry").click()
                page.get_by_role("button", name="Plug in").click(); page.get_by_role("button", name="Turn on").click()
                check(page.evaluate("ed.ui.s.done"), f"{tag}: {item} not done")
        check(not errors, f"{width}: page errors {errors[:3]}")
        page.close()
    browser.close()
print("pictures in", OUT)
print("\n".join(problems[:40]))
print(f"test_pc_lab_bench_browser: {len(problems)} problems")
sys.exit(1 if problems else 0)
