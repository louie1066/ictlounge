"""Access Expert in Chrome. 1: does every solution with real clicks and typing, at 1280 and 390 px, and submits it. 2: opens every step at 390, 768, 1024 and 1280, light and dark, and looks for parts that are too wide, and for errors.
Build the site first. Run: python3 scripts/test_access_expert_browser.py [folder for pictures, or -] [section numbers]. ACC_PART=hand or look runs one half. ACC_LESSON=id runs one lesson."""
import asyncio, functools, http.server, json, os, re, sys, threading
from pathlib import Path
from playwright.async_api import async_playwright

ROOT = Path(__file__).resolve().parent.parent
class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Quiet, directory=str(ROOT / "build")))
threading.Thread(target=srv.serve_forever, daemon=True).start()
B, KEY, CUR = f"http://127.0.0.1:{srv.server_port}/", "computelounge-accesscourse4-v1", ".pc-step.is-current "
SHOTS, PART, LES = Path(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1] != "-" else None, os.environ.get("ACC_PART", ""), os.environ.get("ACC_LESSON", "")
C = ROOT / "content" / "access-expert"
course, ONLY = json.loads((C / "course.json").read_text(encoding="utf-8")), [int(x) for x in sys.argv[2:]]
SECS = [s for s in course["sections"] if s.get("file") and (not ONLY or s["number"] in ONLY)]
LESSONS = [les for s in SECS for les in json.loads((C / s["file"]).read_text(encoding="utf-8"))["lessons"] if not LES or les["id"] == LES]
bad = n = 0
def ok(good, label, extra=""):
    global bad, n
    n += 1
    if not good: bad += 1; print("FAIL", label, extra, flush=True)
q = lambda s: s.replace("\\", "\\\\").replace('"', '\\"')

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        async def page(w, theme, les, step, h=900):
            ph = w < 768
            c = await b.new_context(viewport={"width": w, "height": h}, has_touch=ph, is_mobile=ph)
            pr = json.dumps({"done": {}, "reached": {les: step}, "code": {}, "last": "", "help": {}})
            await c.add_init_script(f"try{{localStorage.setItem('fixwise-theme','{theme}');if(!sessionStorage.s){{sessionStorage.s=1;localStorage.setItem('{KEY}',{json.dumps(pr)})}}}}catch(e){{}}")
            pg = await c.new_page(); pg.errs = []; pg.on("pageerror", lambda e: pg.errs.append(str(e))); pg.on("console", lambda m: pg.errs.append(m.text) if m.type == "error" and "ERR_" not in m.text and "Failed to load" not in m.text else None)
            await pg.goto(f"{B}access-expert/{les}.html"); await pg.wait_for_timeout(200)
            return pg
        async def pane(pg):
            if await pg.locator(CUR + ".acc-app.is-shut").count(): await pg.click(CUR + ".acc-sidehead")
        async def fill(pg, sel, v):
            e = pg.locator(sel).first; tag = await e.evaluate("x=>x.tagName+(x.type||'')")
            if tag.startswith("SELECT"): await e.select_option(value=v) if await e.locator(f'option[value="{q(v)}"]').count() else await e.select_option(label=v)
            elif tag.endswith("checkbox"):
                if (await e.is_checked()) != (v == "Yes"): await e.click()
            else: await e.fill(v); await e.press("Enter") if tag.startswith("INPUT") and "data-set" in sel else None
        async def order(pg, sel, want):
            for i, w in enumerate(want):
                while (await pg.locator(sel + " li").evaluate_all("l=>l.map(x=>x.dataset.v)")).index(w) > i: await pg.click(f'{sel} li[data-v="{q(w)}"] [data-up]')
        def pairs(s): return [(x.split(" = ", 1) + [""])[:2] if " = " in x else [re.sub(r" =$", "", x), ""] for x in s.split("; ")]
        async def by_hand(pg, st):   # each line of the solution, the way a person does it
            rows, text = [], None
            for l in "\n".join(st["solution"]).split("\n"):
                m = re.match(r"^(SQL|Code)(?: of (.+))?:$", l.strip())
                if text is not None and not l.strip().startswith("["): text[1].append(l); continue
                text = None
                if m: text = [m[1], [], m[2]]; rows.append(text)
                elif l.strip(): rows.append(l.strip())
            for l in rows:
                reply = None
                if isinstance(l, str) and "] and answer: " in l: l, reply = l.split(" and answer: ", 1)
                if isinstance(l, list):
                    if l[2]: await pg.click(CUR + f'[data-do="[Open {q(l[2])}]"]')
                    await pg.fill(CUR + f'[data-text="{l[0]}"]', "\n".join(l[1]).rstrip()); continue
                m = re.match(r"^\[([^:\]]+?)(?:: (.*))?\]$", l, re.S)
                direct = pg.locator(CUR + f'.acc-app [data-do="{q(l)}"]')
                if l.startswith("[Open "): await pane(pg)
                if await direct.count():
                    await direct.first.click(); await pg.wait_for_timeout(20)
                    if reply: await pg.click(CUR + f'.acc-dialog [data-a="{q(reply)}"]')
                elif m:
                    btn = pg.locator(CUR + ".wd-ribbon [data-cmd], " + CUR + ".acc-sheet [data-cmd]")
                    want = await btn.evaluate_all("(l,t)=>l.findIndex(x=>window.AccessLab.CMD[x.dataset.cmd].label===t)", m[1])
                    if want < 0: raise Exception("no button for " + l)
                    await btn.nth(want).click()
                    box = CUR + ".acc-dialog .acc-card"
                    for k, v in pairs(m[2]) if m[2] else []:
                        f = f'{box} [data-k="{q(k)}"]'; cls = await pg.get_attribute(f, "class") or ""
                        if "acc-ticks" in cls:
                            for e in await pg.locator(f + " input").all():
                                if (await e.is_checked()) != (await e.get_attribute("value") in v.split(", ")): await e.click()
                        elif "acx-order" in cls: await order(pg, f, v.split(", "))
                        else: await fill(pg, f, v)
                    if await pg.locator(box + " [data-ok]").count(): await pg.click(box + " [data-ok]")
                    if await pg.locator(box + " [data-yes]").count(): await pg.click(box + " [data-yes]")
                    if await pg.locator(box).count(): raise Exception(l + ": " + await pg.inner_text(box + " .acx-cardno"))
                else:
                    who, rest = re.match(r"^([A-Z][^:]*): (.+)$", l, re.S).groups()
                    for k, v in pairs(rest):
                        s = CUR + f'[data-set="{q(who + ": " + k)}"]'
                        if not await pg.locator(s).count(): await pg.select_option(CUR + "[data-pickwho]", label=who)
                        await fill(pg, s, v)
                a = pg.locator(CUR + ".acc-alert")
                if await a.is_visible(): raise Exception(l + ": " + await a.inner_text())
        if PART in ("", "hand", "exam"):   # a practice exam: start, 19 right tasks by hand, one wrong task, finish, and the marks
            for les in [x for x in LESSONS if x.get("exam")]:
                for w in (1280, 390):
                    pg = await page(w, "light", les["id"], 0)
                    try:
                        await pg.get_by_role("button", name="Start the exam").click(); await pg.wait_for_timeout(150)
                        for i, st in enumerate(les["steps"][1:-1], 1):
                            if i != 5:   # task 5 (2.1) stays wrong
                                try: await by_hand(pg, st)
                                except Exception as e: ok(False, f"{w} {les['id']} {i}: by hand", str(e)[:300])
                            await pg.click(CUR + ".pc-submit"); await pg.wait_for_timeout(60)
                            ok(not await pg.locator(CUR + ".pc-result.is-pass, " + CUR + ".pc-result.is-fail").count(), f"{w} {les['id']} {i}: no marks during the exam")
                            if SHOTS: await pg.locator(CUR + ".acx").first.screenshot(path=str(SHOTS / f"exam-{les['id']}-{i}-{w}.png"))
                            await pg.locator(".pc-continue").first.click(); await pg.wait_for_timeout(60)
                        await pg.get_by_role("button", name="Finish the exam").click(); await pg.wait_for_timeout(600)
                        t = await pg.locator(CUR + "[data-exam-result]").inner_text(); ok("19 of 20" in t, f"{w} {les['id']}: 19 of 20 marks", t[:900])
                        if SHOTS: await pg.screenshot(path=str(SHOTS / f"exam-{les['id']}-result-{w}.png"), full_page=True)
                    except Exception as e: ok(False, f"{w} {les['id']}: the exam", str(e)[:500])
                    ok(not pg.errs, f"{w} {les['id']}: script errors", pg.errs[:2]); await pg.context.close()
        if PART not in ("look", "exam"):
            for w in (1280, 390):
                for les in LESSONS:
                    for i, st in enumerate(les["steps"]):
                        if st["type"] != "code" or les.get("exam"): continue
                        pg = await page(w, "light", les["id"], i)
                        try:
                            await by_hand(pg, st)
                            if SHOTS: await pg.locator(CUR + ".acx, " + CUR + ".acc").first.screenshot(path=str(SHOTS / f"{les['id']}-{i + 1}-{w}.png"))
                            if True:
                                await pg.click(CUR + ".pc-submit"); await pg.wait_for_timeout(120)
                                ok(await pg.locator(CUR + ".pc-result.is-pass").count() == 1, f"{w} {les['id']} {i + 1}: by hand", await pg.locator(CUR + ".pc-check-msg").all_inner_texts())
                                await pg.reload(); await pg.wait_for_timeout(150); await pg.evaluate("i=>{document.querySelectorAll('.pc-step').forEach((s,k)=>{s.classList.toggle('is-current',k===i);s.hidden=k!==i})}", i); await pg.click(CUR + ".pc-submit"); await pg.wait_for_timeout(120)
                                ok(await pg.locator(CUR + ".pc-result.is-pass").count() == 1, f"{w} {les['id']} {i + 1}: saved work comes back")
                        except Exception as e: ok(False, f"{w} {les['id']} {i + 1}", str(e)[:500])
                        ok(not pg.errs, f"{w} {les['id']} {i + 1}: script errors", pg.errs[:2])
                        await pg.context.close()
        if PART not in ("hand", "exam"):
            wide = """()=>{const W=document.documentElement.clientWidth,out=[];if(document.documentElement.scrollWidth>W+1)out.push('page '+document.documentElement.scrollWidth);
              document.querySelectorAll('.pc-step.is-current *').forEach(e=>{const r=e.getBoundingClientRect();if(r.width&&r.right>W+1&&!e.closest('.acc-scroll,.acc-staticbox,.acx-wide,.acx-code,pre,.table-wrap,svg'))out.push(e.tagName+'.'+e.className+' '+Math.round(r.right))});return out.slice(0,4)}"""
            for w in (390, 768, 1024, 1280):
                for theme in ("light", "dark"):
                    for les in LESSONS:
                        pg = await page(w, theme, les["id"], len(les["steps"]) - 1)
                        for i, st in enumerate(les["steps"]):
                            await pg.evaluate("i=>{document.querySelectorAll('.pc-step').forEach((s,k)=>{s.classList.toggle('is-current',k===i);s.hidden=k!==i})}", i); await pg.wait_for_timeout(40)
                            x = await pg.evaluate(wide); ok(not x, f"{w} {theme} {les['id']} {i + 1}: too wide", x)
                            if SHOTS and (w, theme) in ((390, "light"), (1280, "light"), (1280, "dark")): await pg.screenshot(path=str(SHOTS / f"look-{les['id']}-{i + 1}-{w}-{theme}.png"), full_page=False)
                        ok(not pg.errs, f"{w} {theme} {les['id']}: errors", pg.errs[:2]); await pg.context.close()
                    for x in [f"section-{s['number']}-notes" for s in SECS] + ["index"]:
                        if LES: continue
                        pg = await page(w, theme, x, 0); v = await pg.evaluate("()=>document.documentElement.scrollWidth-document.documentElement.clientWidth"); ok(v <= 1, f"{w} {theme} {x}: {v}px too wide"); ok(not pg.errs, f"{x}: errors", pg.errs[:2])
                        if SHOTS and theme == "light" and w in (390, 1280): await pg.screenshot(path=str(SHOTS / f"look-{x}-{w}.png"), full_page=True)
                        await pg.context.close()
        await b.close()
    print(n - bad, "of", n, "passed"); sys.exit(1 if bad else 0)
asyncio.run(main())
