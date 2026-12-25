"""Word for IGCSE ICT: tasks done by hand in Chrome, with the buttons and boxes of js/word-igcse.js, at 1280 px and on a phone. Needs playwright.
Run: python3 generate.py, python3 -m http.server 8765 in build/, then python3 scripts/test_word_igcse_editor.py [section numbers]
An action: "c:name" clicks the button .wd-rb-name, "b:words" a button in the open box, "f:key=value" fills a field of a box, "x:key" ticks one, "p:n" and "s:n" click the end or start of paragraph n (from 0),
"sel:words" selects words, "t:words" types, "k:keys" presses, "hf:n=words" fills place n of a header or footer, "at:n" goes to that place, "pic:n" clicks picture n, "row:i,j" selects from paragraph i to j."""
import asyncio, sys
from playwright.async_api import async_playwright
argv = sys.argv; sys.argv = argv[:1]
import test_word_igcse_pages as T
CUR = T.CUR
SEL = """([w,n])=>{const g=document.querySelector('.pc-step.is-current .wd-page[contenteditable]');g.focus({preventScroll:true});let k=0;for(const p of g.children){const wk=document.createTreeWalker(p,4),ns=[];let t='';while(wk.nextNode()){ns.push([wk.currentNode,t.length]);t+=wk.currentNode.data}
let i=t.indexOf(w);while(i>=0){if(k++===n){const f=x=>{for(let j=ns.length-1;j>=0;j--)if(ns[j][1]<=x&&x<=ns[j][1]+ns[j][0].data.length)return[ns[j][0],x-ns[j][1]]};const f1=x=>{for(let j=0;j<ns.length;j++)if(x<ns[j][1]+ns[j][0].data.length)return[ns[j][0],x-ns[j][1]];return f(x)};const a=f1(i),b=f(i+w.length);getSelection().setBaseAndExtent(a[0],a[1],b[0],b[1]);p.scrollIntoView({block:'center'});return true}i=t.indexOf(w,i+1)}}return false}"""
ROW = "([i,j])=>{const g=document.querySelector('.pc-step.is-current .wd-page[contenteditable]');g.focus({preventScroll:true});const e=g.children[j];getSelection().setBaseAndExtent(g.children[i],0,e,e.childNodes.length)}"
async def run(pg, acts, ph=False):
    async def hit(l):
        await l.scroll_into_view_if_needed(); await (l.tap() if ph else l.click()); await pg.wait_for_timeout(90)
    box = CUR + ".wd-toolbox "
    for a in acts:
        k, _, v = a.partition(":")
        try:
            if k == "c": await hit(pg.locator(CUR + ".wd-rb-" + v).first)
            elif k == "b": await hit(pg.locator(box).get_by_role("button", name=v).first)
            elif k == "B": await hit(pg.locator(box).get_by_role("button", name=v, exact=True).first)
            elif k == "f":
                n, _, x = v.partition("="); e = pg.locator(box + f"[data-k={n}]")
                if await e.evaluate("e=>e.tagName") == "SELECT": await e.select_option(x)
                else: await e.fill(x)
            elif k == "x": await pg.locator(box + f"[data-k={v}]").click()
            elif k in "ps": l = pg.locator(CUR + ".wd-page[contenteditable] > p").nth(int(v)); await l.scroll_into_view_if_needed(); at = {"x": 3, "y": 6} if k == "s" else None; await (l.tap(position=at) if ph else l.click(position=at)); await pg.wait_for_timeout(90); await pg.keyboard.press("End" if k == "p" else "Home")
            elif k == "sel":
                w, _, n = v.partition("@")
                if not await pg.evaluate(SEL, [w, int(n or 0)]): raise Exception("not on the page")
                await pg.wait_for_timeout(90)
            elif k == "row": i, j = v.split(","); await pg.evaluate(ROW, [int(i), int(j)]); await pg.wait_for_timeout(90)
            elif k == "t": await pg.keyboard.type(v)
            elif k == "k": await pg.keyboard.press(v)
            elif k == "hf": n, _, x = v.partition("="); await pg.locator(CUR + ".wd-hf-input").nth(int(n)).fill(x)
            elif k == "at": e = pg.locator(CUR + ".wd-hf-input").nth(int(v)); await e.focus()
            elif k == "pic": await hit(pg.locator(CUR + ".wd-page[contenteditable] [data-pic]").nth(int(v)))
            elif k == "find": await pg.fill(box + ".wd-find-what", v)
            elif k == "put": await pg.fill(box + ".wd-find-put", v)
            elif k == "tick": await pg.locator(box).get_by_label(v).click()
            elif k == "js": await pg.evaluate(v)
        except Exception as e:
            print("   cannot do", a, str(e).split("\n")[0][:160]); return
        await pg.wait_for_timeout(60)
SHUT = ["c:shut"]
def save(name, kind="docx", folder="Paper 2"): return ["c:saveas", f"f:name={name}", f"f:type={kind}", f"f:folder={folder}", "B:Save"]
def rep(a, b): return ["c:find", f"find:{a}", f"put:{b}", "b:Replace All"]
def margins(*m): return ["c:margins", "b:Custom", *[f"f:m{k}={v}" for k, v in enumerate(m)], "B:OK"]
FOOT = ["at:0", "c:info", "b:File Name", "at:1", "c:num", "b:Current Position: Page X", "at:2", "c:date", "x:auto", "B:OK"]
JOBS = {1: [("the-document-task", 6, ["sel:The small room", "c:bold", *rep("clock", "watch"), "c:snip", "b:Close", *save("WATCHES")]),
            ("quick-recap-in-exam-words", 6, ["sel:Museum Garden", "c:font", "b:Georgia", "c:size", "B:20", "sel:free", "c:bold", "c:underline", "sel:2", "c:sup", *rep("guest", "visitor"), *margins(2, 2, 3, 3)]),
            ("open-an-rtf-file", 6, ["c:open", "b:workshop", *save("WORKSHOP PLAN")]),
            ("headers-and-footers-in-three-places", 6, ["c:hfh", "b:Edit", "hf:0=Sam Reed", "hf:1=ZZ999", "hf:2=0001", "c:go", "hf:1=Clock Museum", *SHUT]),
            ("automatic-file-name-date-and-time", 6, ["c:hfh", "b:Edit", "at:0", "c:info", "b:File Name", "at:2", "c:date", "f:f=TIME", "x:auto", "B:OK", "c:go", "at:1", "c:date", "x:auto", "B:OK", "c:codes", "c:snip"]),
            ("page-x-of-y", 6, ["c:hff", "b:Edit", *FOOT, *SHUT]),
            ("section-1-quiz-and-exam-task", 9, ["c:open", "b:cave", *save("CAVE GUIDE"), *margins(2, 2, 2.5, 2.5), *rep("leader", "guide"), "b:Close", "sel:o@16", "js:0", "sel:oC", "k:Shift+ArrowLeft", "c:sup", "c:hfh", "b:Edit", "hf:0=Sam Reed", "hf:1=ZZ999", "hf:2=0001", "c:go", *FOOT, *SHUT, "c:save"])]}
def new(name, **v): return ["c:newstyle", f"f:name={name}", "f:base=normal", *[f"f:{k}={x}" for k, x in v.items()]]
def style(name): return ["c:stylelist", f"B:{name}"]
def mod(name, *a): return ["c:modstyle", f"B:{name}", *a]
JOBS[2] = [("what-a-house-style-is", 6, ["p:0", *style("LC-Title"), "p:1", *style("LC-Subhead"), "p:3", *style("LC-Subhead"), "p:2", *style("LC-Body"), "p:4", *style("LC-Body")]),
           ("create-a-style", 6, ["p:0", *new("TR-Head", font="times", size=18), "x:b", "B:OK", "p:1", *new("TR-Text", font="calibri", size=11), "B:OK"]),
           ("modify-a-style", 6, [*mod("LC-Title", "f:font=georgia", "x:b", "x:i", "f:al=center", "f:ls=1", "B:OK"), *mod("LC-Body", "f:size=11", "x:i", "f:al=justify", "f:ls=1.25", "B:OK")]),
           ("show-your-styles", 6, ["p:1", *new("LC-Table", font="calibri", size=10, ls=1, sb=0, sa=0), "B:OK", *mod("LC-Table", "c:snip", "B:Cancel"), "c:stylelist", "c:snip"]),
           ("section-2-quiz-and-exam-task", 9, ["p:0", *new("TH-Title", font="times", size=26, al="center", ls=1, sa=18), "x:b", "B:OK", "p:1", *new("TH-Text", font="calibri", size=11, al="justify", ls=1.2, sa=7), "B:OK", *[x for k in (3, 5, 7) for x in (f"p:{k}", *style("TH-Text"))],
             *mod("TH-Head", "f:font=arial", "f:size=15", "x:b", "x:i", "x:u", "f:c=auto", "f:al=left", "f:ls=1", "f:sb=10", "f:sa=4", "B:OK"), "p:6", *style("TH-Head"), *mod("TH-Text", "c:snip", "B:Cancel"), *save("TREEHOUSE")])]
def brk(at, kind): return [f"s:{at}", "c:breaks", f"b:{kind}"]
def more(n, gap, *a): return ["c:cols", "b:More", f"f:n={n}", *a, f"f:gap={gap}"]
JOBS[3] = [("which-break-and-why", 6, [*brk(2, "Section Breaks: Continuous"), *brk(5, "Page"), *brk(8, "Section Breaks: Next Page")]),
           ("a-continuous-section-break", 6, [*brk(2, "Section Breaks: Continuous"), *brk(9, "Section Breaks: Continuous"), "p:4", "c:cols", "b:Two"]),
           ("two-columns-with-exact-spacing", 6, ["row:2,9", *more(2, 2), "B:OK"]),
           ("three-columns-and-column-breaks", 5, ["s:11", *["k:Backspace"] * 6, "c:breaks", "b:Column"]),
           ("three-columns-and-column-breaks", 6, ["p:3", *more(3, 0.8), "x:ln", "B:OK", *brk(5, "Column"), *brk(8, "Column")]),
           ("one-landscape-page", 6, [*brk(2, "Section Breaks: Next Page"), *brk(5, "Section Breaks: Next Page"), "p:4", "c:orient", "b:Landscape"]),
           ("custom-margins-and-the-gutter", 6, ["c:paper", "b:A5", *margins(1.8, 1.8, 1.5, 1.5)[:-1], "f:gut=0.7", "B:OK"]),
           ("section-3-quiz-and-exam-task", 9, [*margins(2, 2, 2, 2)[:-1], "f:gut=0", "B:OK", *brk(2, "Section Breaks: Continuous"), *brk(11, "Section Breaks: Next Page"), "p:3", *more(2, 1.5, "f:to=sec"), "B:OK", *brk(7, "Column"), "p:14", "c:orient", "b:Landscape", *save("BEES3")])]
async def main():
    bad = n = 0
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        for s in [int(x) for x in argv[1:]] or JOBS:
            for les, step, acts in JOBS[s]:
                for w in (1280, 390):
                    n += 1; c, pg = await T.page_(b, w, les, step); await run(pg, acts, w == 390)
                    if not await T.submit(pg): bad += 1; print("FAIL", les, step + 1, w, await pg.locator(CUR + ".pc-check-msg").all_inner_texts()); await pg.screenshot(path=f"/tmp/fail-{les[:20]}-{w}.png")
                    if pg.errs: bad += 1; print("ERR", les, w, pg.errs[:2])
                    await c.close()
        await b.close()
    print(n, "tasks by hand,", bad, "problems"); return bad
if __name__ == "__main__": sys.exit(1 if asyncio.run(main()) else 0)
