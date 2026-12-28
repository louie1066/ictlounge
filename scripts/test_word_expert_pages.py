"""Word Expert in Chrome: every step at 390, 768, 1024 and 1280 px, light and dark (nothing too wide, no errors); every task: the start fails, the copied solution passes, and the work is
there after a reload. Needs playwright. Run: python3 generate.py, python3 -m http.server 8765 in build/, then python3 scripts/test_word_expert_pages.py [section numbers]"""
import asyncio, json, os, sys
from pathlib import Path
from playwright.async_api import async_playwright
KEY = "computelounge-wordcourse4-v1"; B = f"http://localhost:{os.environ.get('WD_PORT', 8765)}/word-expert/"; CUR = ".pc-step.is-current "
N = [int(x) for x in sys.argv[1:]] or [n for n in range(1, 13) if Path(f"content/word-expert/section-{n}.json").exists()]
D = {n: json.load(open(f"content/word-expert/section-{n}.json"))["lessons"] for n in N}
bad = seen = 0
def fail(*a):
    global bad; bad += 1; print("FAIL", *a)
async def page_(b, w, les, step=0, theme="light", code=None):
    c = await b.new_context(viewport={"width": w, "height": 900}, has_touch=w < 1000, is_mobile=w < 768)
    pr = {"done": {}, "reached": {les: step}, "code": code or {}, "last": "", "help": {}}
    await c.add_init_script(f"try{{localStorage.setItem('fixwise-theme','{theme}');if(!sessionStorage.s){{sessionStorage.s=1;localStorage.setItem('{KEY}',{json.dumps(json.dumps(pr))})}}}}catch(e){{}}")
    pg = await c.new_page(); pg.errs = []; pg.on("pageerror", lambda e: pg.errs.append((e.stack or str(e))[:400])); pg.on("response", lambda r: pg.errs.append(f"{r.status} {r.url}") if r.status >= 400 and "localhost" in r.url and "/api/" not in r.url else None)
    r = await pg.goto(B + les + ".html"); await pg.wait_for_timeout(250)
    if r.status != 200: fail(les, r.status)
    return c, pg
GO = "k=>document.querySelectorAll('.pc-step').forEach((s,i)=>s.classList.toggle('is-current',i===k))"
WIDE = "()=>document.documentElement.scrollWidth-innerWidth"
async def submit(pg):
    await pg.click(CUR + ".pc-submit"); await pg.wait_for_timeout(120)
    return await pg.evaluate("()=>!!document.querySelector('.pc-step.is-current .pc-result.is-pass')")
async def main():
    global seen
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        for theme, w in (("light", 1280), ("dark", 390), ("dark", 1024), ("light", 768), ("light", 390)):
            for les in [l["id"] for n in N for l in D[n]] + [f"section-{n}-notes" for n in N if Path(f"content/word-expert/notes-{n}.json").exists()] + ["index"]:
                c, pg = await page_(b, w, les, 20, theme); steps = await pg.locator(".pc-step").count()
                for k in range(max(1, steps)):
                    if steps: await pg.evaluate(GO, k); await pg.wait_for_timeout(60)
                    seen += 1; over = await pg.evaluate(WIDE)
                    if over > 1: fail("too wide", theme, w, les, k + 1, over)
                if pg.errs: fail("errors", les, w, pg.errs[:2])
                await c.close()
        for n in N:
            for l in D[n]:
                for k, s in enumerate(l["steps"]):
                    if s["type"] != "code": continue
                    seen += 1; c, pg = await page_(b, 1280, l["id"], k)
                    if l.get("exam"): await pg.evaluate(GO, k); await pg.wait_for_timeout(100)   # before the start, an exam shows only its first step
                    if await submit(pg): fail("the start passes", l["id"], k + 1)
                    await pg.evaluate("s=>{let b;while((b=document.querySelector(s)))b.click()}", CUR + "[data-help=next]"); await pg.click(CUR + "[data-help=copy]"); await pg.wait_for_timeout(200)
                    if not await submit(pg): fail("the copied solution fails", l["id"], k + 1, await pg.locator(CUR + ".pc-check-msg").all_inner_texts())
                    await pg.wait_for_timeout(900); await pg.reload(); await pg.wait_for_timeout(250); await pg.evaluate(GO, k); await pg.wait_for_timeout(150)
                    if not await submit(pg): fail("fails after a reload", l["id"], k + 1, await pg.locator(CUR + ".pc-check-msg").all_inner_texts())
                    if pg.errs: fail("errors", l["id"], k + 1, pg.errs[:2])
                    await c.close()
        await b.close()
    print(seen, "pages and tasks,", bad, "problems")
    return bad
if __name__ == "__main__":
    sys.exit(1 if asyncio.run(main()) else 0)
