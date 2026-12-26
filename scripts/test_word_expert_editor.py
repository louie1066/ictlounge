"""Word Expert: tasks done by hand in Chrome, with the buttons and boxes of js/word-expert.js, at 1280 px and on a phone. Needs playwright.
Run: python3 generate.py, python3 -m http.server 8765 in build/, then python3 scripts/test_word_expert_editor.py [section numbers] [=lesson]
The actions are those of scripts/test_word_advanced_editor.py and scripts/test_word_igcse_editor.py."""
import asyncio, sys
from playwright.async_api import async_playwright
argv = sys.argv; sys.argv = argv[:1]
import test_word_expert_pages as T
import test_word_advanced_editor as E
E.CUR = E.E.CUR = CUR = T.CUR
E.T = E.E.T = T
def save(name): return ["c:saveas", f"f:name={name}", "f:folder=Shared", "B:Save"]
def lang(w, l, *a): return [f"sel:{w}", "c:proof", f"f:l={l}", *a, "B:OK"]
def more(cmd, frm="Commands Not in the Ribbon"): return ["c:qatm", "b:More Commands", f"f:from={frm}", f"f:cmd={cmd}", "b:Add"]
def font(f, s): return ["c:fontbox", f"f:f={f}", f"f:s={s}", "B:Set As Default", "f:to=all", "B:OK"]
JOBS = {1: [("the-expert-level-and-the-exam", 6, ["p:3", "c:st-h1", "sel:9:00", "t:8:30"]),
            ("your-own-quick-access-toolbar", 5, ["c:qatm", "b:More Commands", *[x for c in ("Email", "New", "Open", "Format Painter") for x in (f"f:mine={c}", "b:<< Remove")], "B:OK"]),
            ("your-own-quick-access-toolbar", 6, ["c:qatm", "B:Quick Print", *more("Speak"), "f:mine=Redo", "b:<< Remove", "B:OK"]),
            ("show-hidden-tabs", 5, ["c:opttabs", "x:t5", "x:t7", "B:OK"]), ("show-hidden-tabs", 6, ["c:opttabs", "x:t9", "x:t2", "B:OK"]),
            ("the-normal-template-and-your-default-font", 5, [*font("georgia", 14), "c:newblank"]), ("the-normal-template-and-your-default-font", 6, [*font("calibri", 11), "c:newblank", "p:0", "t:Notice for all residents"]),
            ("three-language-settings", 5, [*lang("The water is off today.", "en"), *lang("El agua no funciona hoy.", "es")]), ("three-language-settings", 6, ["c:langopt", "x:aes", "x:afr", "B:OK", *lang("Bienvenidos, vecinos!", "es"), *lang("Bonjour \u00e0 tous!", "fr")]),
            ("language-tools", 5, [x for w in ("GR-204", "B7X", "Kestrelhaus") for x in lang(w, "en", "x:n")]), ("language-tools", 6, ["sel:Please call us before you visit.@1", "c:translate", "B:Insert", *lang("Por favor, ll\u00e1menos antes de su visita.", "es"), "p:3", "c:rtl"]),
            ("section-1-quiz-and-project", 6, ["c:qatm", "B:Spelling & Grammar", *more("Speak"), "B:OK", "c:opttabs", "x:t9", "B:OK", *font("calibri", 12), "row:4,6", "c:proof", "f:l=es", "B:OK", *lang("CP-77", "en", "x:n"), *lang("CP-78", "en", "x:n"), "sel:abierto", "t:cerrado", *save("NEW HOURS")])]}
# next section
ONLY = next((x[1:] for x in argv if x.startswith("=")), "")
async def main():
    bad = n = 0
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        for s in [int(x) for x in argv[1:] if x.isdigit()] or JOBS:
            for les, step, acts in [j for j in JOBS[s] if not ONLY or j[0][:len(ONLY)] == ONLY]:
                for w in (1280, 390):
                    n += 1; c, pg = await T.page_(b, w, les, step); pg.set_default_timeout(4000); await E.run(pg, acts, w == 390)
                    if not await T.submit(pg): bad += 1; print("FAIL", les, step + 1, w, await pg.locator(CUR + ".pc-check-msg").all_inner_texts()); await pg.screenshot(path=f"/tmp/fail-{les[:20]}-{step}-{w}.png")
                    if pg.errs: bad += 1; print("ERR", les, w, pg.errs[:2])
                    await c.close()
        await b.close()
    print(n, "tasks by hand,", bad, "problems"); return bad
if __name__ == "__main__": sys.exit(1 if asyncio.run(main()) else 0)
