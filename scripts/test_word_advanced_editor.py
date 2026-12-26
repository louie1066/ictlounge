"""Word for A-Level IT: tasks done by hand in Chrome, with the buttons and boxes of js/word-advanced.js, at 1280 px and on a phone. Needs playwright.
Run: python3 generate.py, python3 -m http.server 8765 in build/, then python3 scripts/test_word_advanced_editor.py [section numbers] [=lesson]
The actions are those of scripts/test_word_igcse_editor.py, and "cell:r,c=words" fills a cell of the list ("h,2" is a field name), "tb:words" clicks a document tab, "code:words" types a field code."""
import asyncio, sys
from playwright.async_api import async_playwright
argv = sys.argv; sys.argv = argv[:1]
import test_word_advanced_pages as T
import test_word_igcse_editor as E
CUR = T.CUR
async def run(pg, acts, ph):
    for a in acts:
        k, _, v = a.partition(":")
        if k == "cell": at, _, x = v.partition("="); await pg.fill(CUR + f'[data-cell="{at}"]', x)
        elif k == "tb": await pg.locator(CUR + ".wd-doctab").filter(has_text=v).first.click()
        elif k == "code": await pg.fill(CUR + ".wd-codein", v)
        elif k == "nx": await pg.locator(CUR + ".wd-merge-nav .wd-key").nth(1).click()
        else: await E.run(pg, [a], ph)
def ins(word, name): return [f"sel:{word}", "c:insfield", f"B:{name}"]
def link(f): return ["c:recips", f"b:Use an Existing List: {f}"]
def save(name): return ["c:saveas", f"f:name={name}", "f:folder=Paper 4", "B:Save"]
def look(n): return ["c:preview", *["nx:"] * (n - 1), "c:preview"]
MERGE = ["c:finish", "b:Edit Individual", "B:OK"]
EDIT = ["c:edlist", "B:Edit..."]
JOBS = {1: [("what-mail-merge-is", 5, ins("Ana", "First_Name")), ("what-mail-merge-is", 6, ["sel:Sunday", "t:Saturday", *ins("COURSE", "Course"), *look(6)]),
            ("the-data-source", 5, [*EDIT, "cell:h,2=Town", "B:OK"]), ("the-data-source", 6, [*EDIT, "cell:h,0=Full_Name", "cell:h,1=Town", "cell:2,1=Westhaven", "B:OK"]),
            ("link-the-letter-to-its-list", 5, link("members")), ("link-the-letter-to-its-list", 6, [*link("helpers"), *ins("JOB", "Job"), *save("HELPERS")]),
            ("insert-merge-fields", 5, ["s:0", "k:End", "k:Backspace", "c:insfield", "B:Last_Name", "t:,", "s:2", "k:End", "k:ArrowLeft", "t: "]), ("insert-merge-fields", 6, [*ins("TITLE", "Title"), *ins("LASTNAME", "Last_Name"), *ins("COURSE", "Course"), *ins("FEE", "Fee")]),
            ("preview-the-letters", 6, [*EDIT, "cell:2,0=Mrs", "cell:3,3=Otter Bay", "B:OK", "sel:,@1", "k:ArrowRight", "t: ", *look(4)]),
            ("finish-the-merge", 5, ["sel:nine", "t:ten", *MERGE]), ("finish-the-merge", 6, [*save("PARTY MASTER"), *MERGE, *save("PARTY LETTERS"), "tb:PARTY MASTER"]),
            ("section-1-quiz-and-exam-task", 6, [*link("stargazers"), *EDIT, "cell:h,4=Town", "B:OK", *[x for a, b in (("TITLE", "Title"), ("FIRSTNAME", "First_Name"), ("LASTNAME", "Last_Name"), ("ADDRESS", "Address"), ("TOWN", "Town"), ("POSTCODE", "Postcode"), ("FIRSTNAME", "First_Name"), ("TELESCOPE", "Telescope")) for x in ins(a, b)], *look(8), *save("STARS MASTER"), *MERGE, *save("STARS LETTERS")])]}
def code(n, c): return [f"pic:{n}", "c:edfield", f"code:{c}", "B:OK"]
JOBS[2] = [("make-or-repair-a-list", 6, [*EDIT, "B:Add a Column", "cell:h,0=First_Name", "cell:h,1=Last_Name", "cell:0,0=Gia", "cell:0,1=Moss", "cell:1,0=Hans", "cell:1,1=Reuter", "B:New Entry", "cell:2,0=Ines", "cell:2,1=Costa", "B:OK"]),
           ("the-code-of-a-merge-field", 5, code(1, "MERGEFIELD Address")),
           ("the-code-of-a-merge-field", 6, [*code(0, "MERGEFIELD Title"), *code(1, "MERGEFIELD Last_Name"), *code(2, "{ MERGEFIELD Postcode }")]),
           ("dates-that-look-right", 5, code(1, 'MERGEFIELD Start_Date \\@ "dd/MM/yyyy"')), ("dates-that-look-right", 6, [*code(1, 'MERGEFIELD Start_Date \\@ "dddd d MMMM yyyy"'), *code(2, "MERGEFIELD Start_Date \\@ \u201cd-MMM-yy\u201d")]),
           ("money-and-numbers", 5, ["sel:Please pay", "k:ArrowRight", "k:ArrowRight", "k:ArrowRight", "k:Backspace"]), ("money-and-numbers", 6, [*code(1, 'MERGEFIELD Price \\# "\u00a3#,##0.00"'), *code(3, 'MERGEFIELD Points \\# "#,##0"')]),
           ("today-and-document-properties", 5, ["row:0,0", "c:today", "f:f=dd/MM/yyyy", "x:a", "B:OK"]), ("today-and-document-properties", 6, ["sel:DATE", "c:today", "f:f=d-MMM-yy", "x:a", "B:OK", "sel:NAME", "c:docprop", "b:Author", "sel:SCHOOL", "c:docprop", "b:Company"]),
           ("section-2-quiz-and-exam-task", 6, [*link("archers"), "sel:DATE", "c:today", "f:f=dd/MM/yyyy", "x:a", "B:OK", *[x for a, b in (("TITLE", "Title"), ("FIRSTNAME", "First_Name"), ("LASTNAME", "Last_Name"), ("ADDRESS", "Address"), ("TOWN", "Town"), ("POSTCODE", "Postcode"), ("TITLE", "Title"), ("LASTNAME", "Last_Name"), ("BOW", "Bow"), ("LESSON", "Lesson_Date")) for x in ins(a, b)],
             "c:edfield", 'code:MERGEFIELD Lesson_Date \\@ "dddd d MMMM yyyy"', "B:OK", *ins("PRICE", "Price"), "c:edfield", 'code:MERGEFIELD Price \\# "\u00a30.00"', "B:OK", *ins("POINTS", "Points"), "c:edfield", 'code:MERGEFIELD Points \\# "#,##0"', "B:OK", *save("ARCHERS MASTER"), *MERGE, *save("ARCHERS LETTERS")])]
ONLY = next((x[1:] for x in argv if x.startswith("=")), "")
async def main():
    bad = n = 0
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        for s in [int(x) for x in argv[1:] if x.isdigit()] or JOBS:
            for les, step, acts in [j for j in JOBS[s] if not ONLY or j[0][:len(ONLY)] == ONLY]:
                for w in (1280, 390):
                    n += 1; c, pg = await T.page_(b, w, les, step); await run(pg, acts, w == 390)
                    if not await T.submit(pg): bad += 1; print("FAIL", les, step + 1, w, await pg.locator(CUR + ".pc-check-msg").all_inner_texts()); await pg.screenshot(path=f"/tmp/fail-{les[:20]}-{step}-{w}.png")
                    if pg.errs: bad += 1; print("ERR", les, w, pg.errs[:2])
                    await c.close()
        await b.close()
    print(n, "tasks by hand,", bad, "problems"); return bad
if __name__ == "__main__": sys.exit(1 if asyncio.run(main()) else 0)
