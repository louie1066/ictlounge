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
            elif k == "w": e = pg.locator(CUR + ".wd-tabbars input[type=number]").first; await e.fill(v); await e.press("Enter")
            elif k == "altt": await pg.fill(box + "textarea", v)
            elif k == "js": await pg.evaluate(v)
        except Exception as e:
            print("   cannot do", a, str(e).split("\n")[0][:160]); return
        await pg.wait_for_timeout(60)
SHUT = ["c:shut"]
def save(name, kind="docx", folder="Paper 2"): return ["c:saveas", f"f:name={name}", f"f:type={kind}", f"f:folder={folder}", "B:Save"]
def rep(a, b): return ["c:find", f"find:{a}", f"put:{b}", "b:Replace All"]
def margins(*m): return ["c:margins", "b:Custom", *[f"f:m{k}={v}" for k, v in enumerate(m)], "B:OK"]
FOOT = ["at:0", "c:info", "b:File Name", "at:1", "c:num", "b:Current Position: Page X", "at:2", "c:date", "x:auto", "B:OK"]
ONLY = next((x[1:] for x in argv if x.startswith("=")), "")   # "=one-lesson" tests only that lesson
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
def pbox(**v): return ["c:para", *[f"f:{k}={x}" for k, x in v.items()], "B:OK"]
def tabs(*t): return ["c:tabs", *[x for a in t for x in (f"f:pos={a[1:]}", f"f:al={a[0]}", "B:Set")], "B:Close"]
def adj(bp, tp): return ["c:adjust", f"f:bp={bp}", f"f:tp={tp}", "B:OK"]
JOBS[4] = [("exact-spacing", 6, ["p:0", *pbox(al="center", sa=18), "p:1", *pbox(al="justify", ls=1.4, sa=10), "p:2", *pbox(al="justify", ls=1.4, sb=22)]),
           ("indented-and-hanging-paragraphs", 6, ["p:1", *pbox(il=1.5, ir=1.5), "p:0", *pbox(sp="first", by=0.8), "row:2,3", *pbox(sp="hang", by=2.5)]),
           ("left-center-and-right-tab-stops", 6, [*["sel:, ", "k:Tab"] * 6, "row:0,2", *tabs("l3", "r15")]),
           ("decimal-tab-stops", 5, ["row:0,3", "c:tabs", "B:Clear All", "B:Close", *tabs("d8")]),
           ("decimal-tab-stops", 6, ["row:0,3", *tabs("c6.5", "d12"), *pbox(sa=3)]),
           ("bullets-with-exact-indents", 6, ["row:1,5", "c:bul", "b:➢", *adj(1.5, 2.2), *pbox(sa=0), "p:5", *pbox(sa=12)]),
           ("numbered-lists-abc-and-roman", 6, ["row:0,5", "c:num2", "B:I, II, III", "row:1,2", "c:indent", "c:num2", "B:i, ii, iii", "row:4,5", "c:indent", "c:num2", "B:i, ii, iii"]),
           ("sort-a-list-and-add-a-drop-cap", 6, ["row:3,7", "c:sort", "f:type=num", "f:dir=down", "B:OK", "p:1", "c:dropcap", "b:Dropped, 2 lines"]),
           ("section-4-quiz-and-exam-task", 9, ["sel:Paper Boat Race", "c:font", "b:Georgia", "c:size", "B:26", "sel:very serious", "c:bold", "c:italic", "p:1", "c:dropcap", "b:Dropped, 3 lines", "row:3,6", "c:sort", "B:OK", "c:bul", "b:▪", *adj(1, 1.8), "row:8,10", *tabs("d9"), "row:12,17", "c:num2", "b:1, 2, 3 with a full", "row:13,14", "c:indent", "c:num2", "B:a, b, c", "row:16,17", "c:indent", "c:num2", "B:a, b, c", "p:18", *pbox(sp="hang", by=2.5, sb=12), *save("BOATRACE")])]
def lines(o, i, to="table"): return ["c:lines", f"f:to={to}", f"f:out={o}", f"f:inn={i}", "B:OK"]
def pick(x): return ["c:tselect", f"b:Select {x}"]
def cell(w, n=0): return [f"sel:{w}@{n}", "k:ArrowLeft"]
def tsort(*k): return ["c:sort", *[x for n, (c, t, d) in enumerate(k) for x in (f"f:{('c1', 'c2')[n]}={c}", f"f:{('type', 'type2')[n]}={t}", f"f:{('dir', 'dir2')[n]}={d}")], "B:OK"]
def typed(*w): return [x for n, a in enumerate(w) for x in ((["k:Tab"] if n else []) + [f"t:{a}"])]
JOBS[5] = [("a-table-from-a-csv-file", 5, ["sel: 8.75", "t:,8.75", "c:all", "c:totable", "B:OK"]), ("a-table-from-a-csv-file", 6, ["p:1", "c:insfile", "b:clocks", "c:totable", "B:OK"]),
           ("sort-a-table-and-keep-rows-together", 6, [*cell("Tower"), *tsort((1, "text", "down"), (2, "num", "down"))]),
           ("add-delete-and-split-in-the-right-place", 5, [*cell("Night tour"), "c:below", *typed("Student", "4.00", "60"), *cell("Student", 1), "c:tdelete", "b:Delete Rows", *cell("Family"), "k:ArrowDown", "c:tdelete", "b:Delete Rows"]),
           ("add-delete-and-split-in-the-right-place", 6, [*cell("Places"), "c:tdelete", "b:Delete Columns", *cell("School"), "c:above", *typed("Clock keeper", "0.00"), *cell("12.00"), "c:splitcells", "B:OK", "k:Tab", "t:with cocoa"]),
           ("borders-thick-thin-and-hidden", 6, [*cell("Day"), *lines(1.5, 0), *pick("Row"), "c:shading", "b:Light Grey"]),
           ("row-height-alignment-and-turned-text", 5, [*cell("Day"), *pick("Row"), "c:rowh", "f:h=1.2", "B:OK", "c:valign", "b:Center"]),
           ("row-height-alignment-and-turned-text", 6, [*cell("Week"), "c:rowh", "f:to=all", "f:h=1.5", "B:OK", "c:textdir", "b:Rotate all text 270", *pick("Table"), "c:valign", "b:Center"]),
           ("make-the-table-fit-its-column", 5, [*cell("Friday"), "c:fit", "b:AutoFit Window"]), ("make-the-table-fit-its-column", 6, [x for w, v in (("Night", 3), ("Guide", 2.6), ("Places", 1.9)) for x in (*cell(w, 1 if w == "Night" else 0), f"w:{v}")]),
           ("table-style-and-space-below", 5, [*cell("Day ticket"), *pick("Table"), *style("LC-Table"), "s:18", "k:ArrowUp", "k:Delete", "sel:Children", "k:ArrowLeft", *pbox(sb=12)]),
           ("table-style-and-space-below", 6, [*cell("Day"), *pick("Table"), *style("LC-Table"), *cell("Day"), *pick("Row"), "c:shading", "b:Light Blue", "c:bold", "sel:Children", "k:ArrowLeft", *pbox(sb=15)]),
           ("section-5-quiz-and-exam-task", 9, ["p:4", "c:insfile", "b:kites", "c:totable", "B:OK", *cell("Box kites"), "c:below", *typed("Knots", "14:00", "20"), *tsort((2, "num", "up")), *cell("Knots"), *pick("Table"), *style("KF-Table"), *cell("Knots"), *lines(2.25, 0.5), *cell("Time"), *pick("Row"), "c:shading", "b:Light Grey", *cell("Knots"), "c:fit", "b:AutoFit Window",
             "sel:All the", "k:ArrowLeft", *pbox(sb=12), "sel:2 of old", *["k:Shift+ArrowLeft"] * 7, "c:sup", "c:find", "find:workshop", "put:lesson", "tick:Match case", "b:Replace All", "b:Close", *save("KITES")])]
def pics(n): return ["c:pic", f"b:{n}"]
def size(lock=True, **v): return ["c:picsize", *([] if lock else ["x:lock"]), *[y for k, x in v.items() for y in (f"f:{k}={x}", "k:Tab")][:-1], "B:OK"]
def wrap(k): return ["c:picwrap", f"b:{k}"]
def place(**v): return ["c:position", *[f"f:{k}={x}" for k, x in v.items()], "B:OK"]
def corr(b, k): return ["c:corrections", f"f:br={b}", f"f:ct={k}", "B:OK"]
def alt(t): return ["c:alt", f"altt:{t}", "b:Done"]
def turn(k): return ["c:rotate", f"b:{k}"]
def panel(what, *on): return ["c:pane", *[f"tick:{o}" for o in on], f"b:{what}", "b:Close"]
JOBS[6] = [("insert-and-resize-a-picture", 5, ["pic:0", *size(False, w=6, h=4)]), ("insert-and-resize-a-picture", 6, ["p:1", *pics("tower"), *size(h=5), *alt("A tall clock tower"), "p:4", *pics("tram"), *size(False, w=6, h=3), *alt("A red river tram")]),
           ("rotate-and-flip-a-picture", 5, ["pic:0", *turn("Rotate Right"), *turn("Rotate Right"), *turn("Flip Hor")]), ("rotate-and-flip-a-picture", 6, ["pic:0", *size(w=5, r=10), *turn("Flip Hor")]),
           ("wrap-text-around-a-picture", 5, ["pic:0", *wrap("Square"), *size(w=3.5)]), ("wrap-text-around-a-picture", 6, ["pic:0", *size(w=3), *wrap("Tight"), "pic:1", *size(w=6), *wrap("Top")]),
           ("line-up-a-picture", 5, ["pic:0", *wrap("Square"), *place(ha="right", hr="margin", vp=0)]), ("line-up-a-picture", 6, ["pic:0", *size(w=3.2), *wrap("Tight"), *place(ha="left", hr="column", vp=0)]),
           ("brightness-and-contrast", 6, ["pic:0", *corr(40, 20), *size(h=4), "pic:1", *corr(-20, 0), *size(h=4)]),
           ("shapes-text-boxes-and-groups", 5, [*panel("Bring to Front", "Text Box"), *panel("Group", "Text Box", "Oval")]),
           ("shapes-text-boxes-and-groups", 6, ["sel:This", "k:ArrowLeft", "c:shapes", "b:Star", "c:fill", "b:Yellow", "c:words", "f:t=New", "B:OK", *place(ha="abs", hp=11, vp=0.5), "sel:This", "k:ArrowLeft", "c:textbox", "f:t=Moon clock", "B:OK", *place(ha="abs", hp=11, vp=4), *panel("Group", "Star", "Text Box")]),
           ("charts-extracts-and-screenshots", 5, ["pic:0", *size(False, w=9, h=5.4), *wrap("Top"), *place(ha="center")]), ("charts-extracts-and-screenshots", 6, ["p:2", "c:excel", "b:The chart", *size(w=7), "p:4", "c:excel", "b:The cells", "p:11", "c:shot", "b:Screenshot", *size(w=8)]),
           ("section-6-quiz-and-exam-task", 9, [*margins(2, 2, 2, 2), "sel:Our red", "k:ArrowLeft", *pics("balloon"), *size(w=4.5, r=5), *turn("Flip Hor"), *wrap("Square"), *place(ha="right", hr="margin", vp=0), *corr(20, 20), *alt("A red and yellow balloon"), "sel:Saturday evening", "c:bold", "c:underline", *save("BALLOON")])]
def mark(n): return ["c:bookmark", f"f:name={n}", "b:Add"]
def link(to, at): return ["c:link", f"f:to={to}", f"f:{to}={at}", "B:OK"]
W7, M7 = "https://larkmere-clocks.example/", "info@larkmere-clocks.example"
JOBS[7] = [("replace-and-show-how-many", 6, ["c:find", "find:train", "put:tram", "tick:Match case", "tick:Find whole words only", "b:Replace All", "c:snip"]),
           ("add-bookmarks", 5, ["sel:Prices", *mark("Prices")]), ("add-bookmarks", 6, ["sel:Opening times", *mark("Times"), "sel:Prices", *mark("Prices"), "sel:Clock Cafe", *mark("Cafe")]),
           ("add-links", 5, ["sel:web page", "c:unlink", "sel:web page", *link("w", W7 + "tickets")]), ("add-links", 6, ["sel:the opening times", *link("b", "Times"), "sel:the cafe", *link("b", "Cafe"), "sel:our map", *link("f", "map.docx"), "sel:the museum", *link("m", M7)]),
           ("test-edit-and-remove-links", 5, ["sel:the prices", *link("b", "Prices")]), ("test-edit-and-remove-links", 6, ["sel:web page", *link("w", W7 + "shop"), "sel:the museum", "c:unlink", "sel:the cafe", *link("b", "Cafe"), "c:openlink"]),
           ("widows-and-orphans", 5, ["s:3", "k:Delete", "k:Delete", "c:all", "c:para", "x:wo", "B:OK"]), ("widows-and-orphans", 6, ["row:1,3", "c:para", "f:sa=8", "x:wo", "B:OK"]),
           ("keep-things-together", 5, ["sel:The five", "c:para", "x:kn", "B:OK", "row:5,16", "c:para", "x:kn", "B:OK"]),
           ("keep-things-together", 6, ["s:4", "k:Backspace", "s:4", "k:Delete", "k:Delete", "sel:Next month", "c:para", "x:kn", "B:OK"]),
           ("section-7-quiz-and-exam-task", 9, ["sel:hole", "t:whole", "sel:visiters", "t:visitors", "sel:form April", "t:from April", "c:find", "find:frog", "put:toad", "b:Replace All", "c:snip", "b:Close", "sel:2 of", *["k:Shift+ArrowLeft"] * 3, "c:sup", "sel:Garden Rules", *mark("Rules"), "sel:wooden steps", *link("b", "Rules"),
             "sel:write to us", *link("m", "garden@fern-hall.example"), "sel:web page", *link("w", "https://fern-hall.example/moss"), "row:4,7", "c:para", "x:kn", "B:OK", *save("MOSS")])]
JOBS[8] = [("plan-your-time-and-collect-evidence", 5, [*mod("CN-Head", "c:snip", "B:Cancel"), *save("NEWS1")]), ("plan-your-time-and-collect-evidence", 6, ["c:find", "find:clock", "put:watch", "tick:Match case", "b:Replace All", "c:snip", "b:Close", *margins(3, 3, 3, 3), *save("NEWS2")]),
           ("practice-paper-1-lantern-walk", 1, ["c:open", "b:lantern", *save("LANTERN WALK"), *margins(2, 2, 2, 2)[:-1], "f:gut=0.5", "B:OK", "c:hfh", "b:Edit", "hf:0=Sam Reed", "hf:2=ZZ999", "c:go", "at:0", "c:info", "b:File Name", "at:2", "c:num", "b:Current Position: Page X", *SHUT,
             "c:find", "find:torch", "put:lantern", "b:Replace All", "c:snip", "b:Close", "p:0", *new("LW-Head", font="georgia", size=26, al="center", ls=1, sb=0, sa=6), "x:b", "B:OK", "p:2", *new("LW-Sub", font="arial", size=14, ls=1, sb=12, sa=4), "x:b", "x:i", "B:OK", *[x for k in (4, 9, 13) for x in (f"p:{k}", *style("LW-Sub"))],
             *brk(2, "Section Breaks: Continuous"), *brk(16, "Section Breaks: Continuous"), "sel:Every year", *more(2, 1, "f:to=sec"), "B:OK", "row:6,9", "c:bul", "b:▪", *adj(0.5, 1.2), "sel:they sell:", "k:ArrowRight", "k:ArrowRight", "c:insfile", "b:stalls", "c:totable", "B:OK", *cell("Red tent"), *lines(1.5, 0.5), *cell("Sells"), *pick("Row"), "c:shading", "b:Light Grey", *cell("Red tent"), "c:fit", "b:AutoFit Window",
             "sel:The money", "k:ArrowLeft", *pbox(sb=12), "sel:Every year", "k:ArrowLeft", *pics("lantern"), *size(w=3), *wrap("Square"), *place(ha="right", hr="column", vp=0), *corr(20, 0), *alt("An orange paper lantern"), "sel:2 of garden", *["k:Shift+ArrowLeft"] * 10, "c:sup", "sel:Ashby Wood, last Saturday in October", "c:italic", "sel:web page", *link("w", "https://ashby-owls.example/walk"), "c:save"]),
           ("practice-paper-2-snail-race-day", 1, ["c:open", "b:snails", *save("RACEDAY"), *margins(2.5, 2.5, 2.5, 2.5), "c:hff", "b:Edit", "at:0", "c:date", "x:auto", "B:OK", "at:2", "c:info", "b:File Name", *SHUT, "sel:there", "t:their", "sel:wich", "t:which", *rep("competitor", "racer"), "b:Close",
             *mod("SD-Sub", "f:font=arial", "f:size=15", "x:b", "f:al=left", "f:ls=1", "f:sb=12", "f:sa=4", "c:snip", "B:OK"), "sel:Snail Race Day at Little Dene", "c:font", "b:Georgia", "c:size", "B:26", "c:italic", "sel:2O", "k:ArrowRight", "k:ArrowLeft", "sel:2O", "k:Shift+ArrowLeft", "c:sub",
             *cell("Turbo"), "c:below", *typed("Pickle", "Lucas", "10.75"), *tsort((2, "num", "up")), "row:22,24", *tabs("d7"), "row:26,29", "c:num2", "B:a, b, c", "sel:Timetable", "k:ArrowLeft", "c:breaks", "b:Section Breaks: Next Page", "sel:Timetable", "k:ArrowLeft", "c:orient", "b:Landscape", *cell("Lawn"), "c:fit", "b:AutoFit Window",
             "sel:Little Dene has", "k:ArrowLeft", *pics("snail"), *size(w=5, r=10), *turn("Flip Hor"), *wrap("Tight"), *place(ha="left", hr="column", vp=0), *alt("A yellow snail with a number"), "sel:Rules", *mark("Rules"), "sel:the rules", *link("b", "Rules"), "c:save"])]
async def main():
    bad = n = 0
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        for s in [int(x) for x in argv[1:] if x.isdigit()] or JOBS:
            for les, step, acts in [j for j in JOBS[s] if not ONLY or j[0][:len(ONLY)] == ONLY]:
                for w in (1280, 390):
                    n += 1; print("  ", les, w, flush=True) if "-v" in argv else None; c, pg = await T.page_(b, w, les, step); await run(pg, acts, w == 390)
                    if not await T.submit(pg): bad += 1; print("FAIL", les, step + 1, w, await pg.locator(CUR + ".pc-check-msg").all_inner_texts()); await pg.screenshot(path=f"/tmp/fail-{les[:20]}-{w}.png")
                    if pg.errs: bad += 1; print("ERR", les, w, pg.errs[:2])
                    await c.close()
        await b.close()
    print(n, "tasks by hand,", bad, "problems"); return bad
if __name__ == "__main__": sys.exit(1 if asyncio.run(main()) else 0)
