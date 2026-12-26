"""Word for A-Level IT: tasks done by hand in Chrome, with the buttons and boxes of js/word-advanced.js, at 1280 px and on a phone. Needs playwright.
Run: python3 generate.py, python3 -m http.server 8765 in build/, then python3 scripts/test_word_advanced_editor.py [section numbers] [=lesson]
The actions are those of scripts/test_word_igcse_editor.py, and "cell:r,c=words" fills a cell of the list ("h,2" is a field name), "tb:words" clicks a document tab, "code:words" types a field code, "nx:" goes to the next letter and "bk:" is Backspace (the button on a phone)."""
import asyncio, json, sys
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
        elif k == "end":   # on a phone, a tap behind the field brings the keyboard back
            if ph: r = await pg.evaluate("(q)=>{const g=document.querySelector(q),e=[...g.children].find(x=>x.querySelector('[data-pic]')||x.textContent.trim())||g.firstChild;e.scrollIntoView({block:'center'});const f=e.getBoundingClientRect(),l=[...e.querySelectorAll('[data-pic]')].pop().getBoundingClientRect();return[f.right-4,l.top+l.height/2]}", CUR + ".wd-page[contenteditable]"); await pg.touchscreen.tap(*r); await pg.wait_for_timeout(120)
        elif k == "bk": await (pg.locator(CUR + ".wd-keys .wd-key").filter(has_text="Backspace").tap() if ph else pg.keyboard.press("Backspace"))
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
def flt(*r): return ["c:edlist", "B:Filter...", *[x for n, (f, c, v, *j) in enumerate(r) for x in ([f"f:j{n}={j[0]}"] if n else []) + [f"f:f{n}={f}", f"f:c{n}={c}", f"f:v{n}={v}"]], "B:OK", "B:OK"]
def srt(a, x, b="", y=0): return ["c:edlist", "B:Sort...", f"f:a={a}", f"f:x={x}", f"f:b={b}", f"f:y={y}", "B:OK", "B:OK"]
def rule(name, f, c, v, *more): return ["c:rules", f"b:{name}", f"f:f={f}", f"f:c={c}", f"f:v={v}", *more, "B:OK"]
OFF = 'document.querySelectorAll(".pc-step.is-current .wd-grid input[type=checkbox]")'
JOBS[3] = [("untick-people", 6, ["c:edlist", f"js:for(const k of [5,6,9]){OFF}[k].click()", "B:OK", *MERGE]), ("sort-the-letters", 6, srt("Owed", 1, "Last_Name")), ("filter-with-one-rule", 6, [*flt(("Owed", ">", 0)), *ins("AMOUNT", "Owed"), "c:edfield", 'code:MERGEFIELD Owed \\# "\u00a30.00"', "B:OK", *MERGE]),
           ("filter-with-and-or", 5, flt(("Level", "=", "Beginner"), ("Level", "=", "Expert", "or"))), ("filter-with-and-or", 6, [*flt(("Age", ">=", 12), ("Age", "<=", 17, "and"), ("Town", "=", "Otter Bay", "and")), *srt("First_Name", 0)]),
           ("skip-record-if", 5, code(0, 'SKIPIF { MERGEFIELD Level } <> "Beginner"')), ("skip-record-if", 6, ["s:0", *rule("Skip", "Age", "<", 18), *MERGE]), ("filter-or-skip-record-if", 5, ["pic:0", "bk:"]),
           ("section-3-quiz-and-exam-task", 6, [*link("volunteers"), "s:0", *rule("Skip", "Telescope", "=", "No"), *ins("TITLE", "Title"), *ins("LASTNAME", "Last_Name"), *ins("YEARS", "Years"), *ins("COUNTDAY", "Count_Day"), "c:edfield", 'code:MERGEFIELD Count_Day \\@ "d MMMM yyyy"', "B:OK", *flt(("Area", "=", "Marsh"), ("Years", ">=", 2, "and")), *srt("Last_Name", 0), *save("BIRDS MASTER"), *MERGE, *save("BIRDS LETTERS")])]
def iff(f, c, v, y, n): return rule("If", f, c, v, f"f:y={y}", f"f:n={n}")
def ans(t): return [f"f:t={t}", "B:OK"]
JOBS[4] = [("if-then-else", 5, code(1, 'IF { MERGEFIELD Town } = "Otter Bay" "Walk to the harbour." "Take the free bus."')), ("if-then-else", 6, ["sel:LESSON", *iff("Level", "=", "Beginner", "Your teacher sails with you.", "You sail alone.")]),
           ("text-or-nothing", 5, ["s:1", "k:End", "k:Delete", *code(1, 'IF { MERGEFIELD Dog } <> "" " Your dog can come too." ""')]), ("text-or-nothing", 6, ["s:1", "k:End", *iff("Course", "=", "Windsurfing", " Bring a wetsuit.", "")]),
           ("numbers-text-and-blank-fields", 5, code(1, 'IF { MERGEFIELD Age } >= 18 "You can hire a boat alone." "You can hire a boat with an adult."')), ("numbers-text-and-blank-fields", 6, ["sel:SEATS", *iff("Seats", "=", "1", "one seat", "some seats"), "sel:DOG", *iff("Dog", "blank", "", "Dogs must stay at home.", "Your dog is welcome.")]),
           ("a-field-inside-the-text", 5, code(0, 'IF { MERGEFIELD Title } = "" "{ MERGEFIELD First_Name }" "{ MERGEFIELD Title }"')), ("a-field-inside-the-text", 6, ["sel:MONEY", *iff("Owed", ">", "0", "Please pay X.", "You have paid. Thank you!"), "c:edfield", 'code:IF { MERGEFIELD Owed } > "0" "Please pay { MERGEFIELD Owed \\# "\u00a30.00" }." "You have paid. Thank you!"', "B:OK"]),
           ("three-or-more-texts", 5, code(1, 'IF { MERGEFIELD Age } < 13 "a child ticket" "{ IF { MERGEFIELD Age } < 18 "a youth ticket" "an adult ticket" }"')), ("three-or-more-texts", 6, ["sel:GROUP", *iff("Level", "=", "Beginner", "the blue group", ""), "c:edfield", 'js:{const t=document.querySelector(".pc-step.is-current .wd-codein"),i=t.value.lastIndexOf(\'""\')+1;t.focus();t.setSelectionRange(i,i)}', "b:IF", 'js:{const t=document.querySelector(".pc-step.is-current .wd-codein");t.value=t.value.replace(\'{ MERGEFIELD } = "" "" ""\',\'{ MERGEFIELD Level } = "Improver" "the green group" "the red group"\')}', "B:OK"]),
           ("fill-in-questions", 5, [*code(1, 'FILLIN "What time does the race start?" \\o'), *MERGE, *ans("14:30")]), ("fill-in-questions", 6, ["sel:WEATHER", "c:rules", "b:Fill-in", "f:p=What is the weather on race day?", "f:d=dry and windy", "x:o", "B:OK", *MERGE, *ans("warm and sunny")]),
           ("ask-and-ref", 5, [*code(3, "REF Boat"), *MERGE, *ans("Petrel")]), ("ask-and-ref", 6, ["s:0", "k:Home", "c:rules", "b:Ask", "f:b=RaceDay", "f:p=On which day is the race?", "x:o", "B:OK", *[x for _ in "12" for x in ("sel:DAY", "c:newfield", "code:REF RaceDay", "B:OK")], *MERGE, *ans("Sunday")]),
           ("section-4-quiz-and-exam-task", 6, [*link("repairs"), "sel:GREETING", *iff("Title", "blank", "", "Dear Customer,", "Dear X Y,"), "c:edfield", 'code:IF { MERGEFIELD Title } = "" "Dear Customer," "Dear { MERGEFIELD Title } { MERGEFIELD Last_Name },"', "B:OK", *ins("SHOES", "Shoes"), "sel:LATE", *iff("Days_Late", "=", "0", "They are ready on time.", "X"), "c:edfield",
             'code:IF { MERGEFIELD Days_Late } = 0 "They are ready on time." "{ IF { MERGEFIELD Days_Late } <= 5 "Sorry that we are late." "Sorry that we are so late. The next repair is free." }"', "B:OK", "sel:HOURS", "c:rules", "b:Fill-in", "f:p=When is the shop open?", "x:o", "B:OK", "sel:MONEY", *iff("Deposit", "<", "20", " Please bring the rest of the money.", ""), *save("SHOES MASTER"), *MERGE, *ans("9 to 5"), *save("SHOES LETTERS")])]
def newlab(n, h, w, a, d): return ["c:startmm", "b:Labels", "B:New Label...", f"f:n={n}", f"f:h={h}", f"f:w={w}", f"f:a={a}", f"f:d={d}", "B:OK"]
def fld(name): return ["c:insfield", f"B:{name}", "end:"]
def form(word, c): return [f"sel:{word}", "c:newfield", f"code:{c}", "B:OK"]
def three(name, f, c, v): return ["c:rules", f"b:{name}", f"f:f={f}", f"f:c={c}", f"f:v={v}", "B:OK"]
UP = ["c:uplabels"]
POUND = ' \\# "\u00a30.00"'
JOBS[5] = [("calculate-in-a-letter", 5, code(1, "= ({ MERGEFIELD Price } + 4) * { MERGEFIELD Shirts }" + POUND)), ("calculate-in-a-letter", 6, [*form("DEPOSIT", "= { MERGEFIELD Fee } / 4" + POUND), *form("REST", "= { MERGEFIELD Fee } - { MERGEFIELD Paid }" + POUND)]),
           ("labels", 5, UP), ("labels", 6, ["c:startmm", "b:Labels", "f:p=CL-34", "B:OK", *fld("First_Name"), "k:Enter", *fld("Course"), *UP]),
           ("custom-labels", 5, [*newlab("Jar", 4, 6, 3, 4), *fld("First_Name"), *UP]), ("custom-labels", 6, [*newlab("Boat Tag", 3, 10, 2, 8), *fld("Last_Name"), "t:, ", *fld("First_Name"), "k:Enter", "t:Level: ", *fld("Level"), *UP]),
           ("a-directory", 5, ["sel:Our members", "k:Delete", "k:Delete"]), ("a-directory", 6, ["c:startmm", "b:Directory", "s:0", *fld("Last_Name"), "t:, ", *fld("First_Name"), "t: (", *fld("Age"), "t:)", "k:Enter", *srt("Last_Name", 0)]),
           ("next-record", 5, ["pic:0", "bk:", "sel:Ticket@1", "js:0", "k:ArrowLeft", "c:rules", "b:Next Record"]), ("next-record", 6, ["sel:Dear", "k:ArrowLeft", *three("Next Record If", "Comes", "=", "No")]),
           ("tables-and-charts-from-excel", 5, ["pic:1", "bk:", "c:xlpaste", "b:Link Data"]), ("tables-and-charts-from-excel", 6, ["s:2", "c:xlpaste", "b:Embed"]),
           ("check-the-finished-merge", 5, ["sel:,", "k:ArrowLeft", "k:Backspace", *code(2, 'MERGEFIELD Start_Date \\@ "d MMMM yyyy"'), *code(3, "MERGEFIELD Owed" + POUND), "sel:pay", "k:ArrowRight", "k:ArrowRight", "k:Delete", *flt(("Owed", ">", 0)), *srt("Last_Name", 0)]), ("check-the-finished-merge", 6, [*flt(("Level", "<>", "Expert")), *save("START MASTER"), *MERGE, *save("START LETTERS")]),
           ("section-5-quiz-and-exam-task", 6, [*link("swappers"), *newlab("Seed Label", 4.5, 6, 3, 6), *fld("First_Name"), "t: ", *fld("Last_Name"), "k:Enter", *fld("Address"), "k:Enter", *fld("Town"), *UP, *save("SEEDS MASTER"), *MERGE, *save("SEEDS LABELS")]),
           ("section-5-quiz-and-exam-task", 7, ["c:startmm", "b:Directory", *ins("LAST", "Last_Name"), *ins("FIRST", "First_Name"), *ins("NUMBER", "Packets"), *form("MONEY", "= { MERGEFIELD Packets } * { MERGEFIELD Price }" + POUND), *srt("Last_Name", 0), *MERGE, *save("SEEDS LIST")])]
def sty(word, n): return [f"sel:{word}", "c:stylelist", f"B:Heading {n}"]
MULTI = ["c:multi", "b:1 Heading 1"]
def xref(word, how, name, t="head"): return [f"sel:{word}", "c:xref", f"f:t={t}", f"f:h={how}", f'js:{{const s=document.querySelector(".pc-step.is-current .wd-toolbox [data-k=i]");s.value=[...s.options].find(o=>o.textContent.includes({json.dumps(name)})).value}}', "B:Insert"]
def note(after, kind, t): return [f"sel:{after}", "k:ArrowRight", f"c:note{kind}", f"f:t={t}", "B:OK"]
def custom(n, l): return ["c:tocm", "b:Custom", f"f:l={l}", f"f:n={n}", "B:OK"]
def numf(f, start=None): return ["c:num", "b:Format Page", f"f:f={f}", *([] if start is None else ["f:w=at", f"f:n={start}"]), "B:OK"]
NEXTB = ["c:breaks", "b:Section Breaks: Next"]
JOBS[6] = [("plan-with-headings", 5, [*sty("Weather", 2), *sty("Signals", 2)]), ("plan-with-headings", 6, [x for w, n in (("On the land", 1), ("What to wear", 2), ("Moving the boats", 2), ("With a trolley", 3), ("By hand", 3), ("On the water", 1)) for x in sty(w, n)]),
           ("numbered-headings", 5, [*[x for w in ("1 Welcome", "2 On", "2.1 What", "2.3 The") for x in (f"sel:{w.split()[0]} {w.split()[1]}", "k:ArrowLeft", *["k:Delete"] * (len(w.split()[0]) + 1))], *MULTI]), ("numbered-headings", 6, [*MULTI, "sel:first lesson.", "k:ArrowRight", "k:Enter", "t:Parking", "c:stylelist", "B:Heading 1", "k:End", "k:Enter", "t:Leave your car behind the club house."]),
           ("cross-references", 5, ["c:refall", "pic:1", "bk:", *xref("read ", "num", "Weather")[1:]]), ("cross-references", 6, [*xref("NUMBER", "num", "Signals"), *xref("TITLE", "text", "Signals"), *xref("PLACE", "page", "Signals")]),
           ("footnotes-and-endnotes", 5, ["sel:(1)", "k:Delete", "sel:(1) Force 5 is a fresh breeze: small trees begin to move.", "k:Delete", *note("force 5.", "foot", "Force 5 is a fresh breeze: small trees begin to move.")]), ("footnotes-and-endnotes", 6, [*note("jetty.", "foot", "A jetty is a long platform where boats stop."), *note("four boats.", "end", "The first club house was an old fishing hut.")]),
           ("contents-list-your-way", 5, ["c:tocup2", "f:w=all", "B:OK", *custom(2, "d")]), ("contents-list-your-way", 6, ["s:1", *custom(1, "n")]),
           ("first-odd-and-even-pages", 5, ["c:hfh", "b:Edit", "c:dfirst", "c:shut"]), ("first-odd-and-even-pages", 6, ["c:hff", "b:Edit", "c:doddeven", "at:2", "c:num", "b:Current Position: Plain", "c:nexthf", "at:0", "c:num", "b:Current Position: Plain", "c:shut"]),
           ("page-numbers-in-parts", 5, ["sel:On the land", "c:hff", "b:Edit", *numf("1", 1), "c:shut"]), ("page-numbers-in-parts", 6, ["sel:On the land", "k:ArrowLeft", *NEXTB, "sel:Before you start", "c:hff", "b:Edit", *numf("i"), "c:shut", "sel:On the land", "c:hff", "b:Edit", *numf("1", 1), "c:shut"]),
           ("section-6-quiz-and-project", 6, [*[x for w, n in (("Introduction", 1), ("The paths", 1), ("The Mill Path", 2), ("The Ridge Path", 2), ("What to do next", 1), ("The gates", 2), ("The signs@1", 2)) for x in sty(w, n)], *MULTI, *xref("REFERENCE", "num", "The gates"), *note("is missing.", "foot", "A stile is a step that helps people over a fence."), "sel:Introduction", "k:ArrowLeft", *NEXTB,
             "sel:By the Rowan", "c:hff", "b:Edit", *numf("i"), "c:shut", "sel:Introduction", "c:hff", "b:Edit", *numf("1", 1), "c:shut", "s:2", *custom(2, "d"), "c:refall", "c:saveas", "f:name=FOOTPATHS", "f:folder=Reports", "B:Save"])]
def cmt(words, t): return [f"sel:{words}", "c:newcm", f"f:t={t}", "B:Post"]
def under(n, name): return [f"js:document.querySelectorAll('.pc-step.is-current .wd-cmt')[{n}].querySelectorAll('.wd-cmt-row button').forEach(b=>{{if(b.textContent==='{name}')b.click()}})"]
def rpl(n, t): return [*under(n, "Reply"), f"f:t={t}", "B:Post"]
EVERY = ["c:track", "b:For Everyone"]
def vw(name): return ["c:view", f"B:{name}"]
def dec(*l): return ["s:0", "c:nextch", *[x for a in l for x in (f"c:{a}", f"b:{a.capitalize()} and Move")]]
def lockt(pw): return ["c:track", "b:Lock", f"f:p={pw}", f"f:r={pw}", "B:OK"]
def sv(name, folder="Shared"): return ["c:saveas", f"f:name={name}", f"f:folder={folder}", "B:Save"]
JOBS[7] = [("ask-with-a-comment", 5, ["sel:(is this not too early???) ", "k:Delete", *cmt("9:00", "Is this too early?")]), ("ask-with-a-comment", 6, [*rpl(0, "The one near the club house."), *rpl(1, "Yes, of course."), *cmt("a sandwich", "Can they buy food there?")]),
           ("resolve-or-delete-a-comment", 5, [*under(0, "Delete thread"), *under(0, "Delete thread")]), ("resolve-or-delete-a-comment", 6, [*under(0, "Resolve thread"), *under(1, "Delete thread"), *rpl(1, "I will count them.")]),
           ("track-changes", 5, [*EVERY, "sel:9:30", "t:10:00"]), ("track-changes", 6, [*EVERY, "sel:really ", "bk:", "sel:three", "t:two", "sel:jacket.", "k:ArrowRight", "t: Bring a towel."]),
           ("four-views-of-changes", 5, [*vw("Original"), "sel:boat was", "k:ArrowRight", "t: 9:00", *vw("All Markup")]), ("four-views-of-changes", 6, [*vw("No Markup"), *vw("Original"), *vw("Simple Markup"), "sel:a change:", "k:ArrowRight", "t: 3"]),
           ("accept-or-reject-changes", 5, dec("reject", "reject", "accept", "accept")), ("accept-or-reject-changes", 6, dec("accept", "reject", "reject", "reject", "accept", "accept")),
           ("lock-tracking-and-a-clean-copy", 5, ["c:accept", "b:Accept All Changes and Stop", *under(0, "Delete thread"), *sv("CAMP FINAL")]), ("lock-tracking-and-a-clean-copy", 6, [*lockt("tent"), "sel:5", "t:6", *cmt("9 July", "Is the boat free on this day?")]),
           ("section-7-quiz-and-project", 6, [*dec("accept", "accept", "accept", "accept", "reject"), *rpl(0, "The neighbours asked for this."), *under(0, "Resolve thread"), *under(1, "Delete thread"), *EVERY, "sel:chairs", "k:ArrowLeft", "t:tables and ", *cmt("\u00a320", "Is this still enough?"), *sv("HALL RULES")])]
TPLF = "Custom Office Templates"
def rp(old, new): return [f"sel:{old}", f"t:{new}"]
def svt(name): return ["c:saveas", f"f:name={name}", "f:type=dotx", "B:Save"]
def ctl(line, kind, title, *more): return [f"sel:{line}", "k:End", f"c:cc{kind}", "c:ccprop", f"f:t={title}", *more, "B:OK"]
def items(*l): return [f"f:i{k}={x}" for k, x in enumerate(l)]
def prot(k, pw=""): return ["c:protect", f"f:k={k}", *([f"f:p={pw}", f"f:r={pw}"] if pw else []), "b:Yes, Start"]
JOBS[8] = [("what-a-template-is", 5, rp("Ms Silva", "Mr Cole")), ("what-a-template-is", 6, [*rp("3 May 2027", "[DATE]"), *rp("Ms Silva", "[NAME]"), *rp("Dinghy Sailing", "[COURSE]")]),
           ("save-your-own-template", 5, [*rp("5 June", "[DATE]"), *svt("NOTICE")]), ("save-your-own-template", 6, [*rp("Windsurfing", "[COURSE]"), *svt("BOOKING LETTER")]),
           ("use-and-change-a-template", 5, ["c:opentpl", "b:Custom", *rp("strong wind", "[REASON]"), "c:save"]), ("use-and-change-a-template", 6, ["c:newtpl", "b:Personal", *rp("[DATE]", "14 June 2027"), *rp("[NAME]", "Mr Falk"), *rp("[COURSE]", "Night Sailing"), "c:saveas", "f:name=FALK", "B:Save"]),
           ("text-boxes-and-dates", 5, ["sel:____________________", "bk:", "c:cctext", "c:ccprop", "f:t=Name", "B:OK"]), ("text-boxes-and-dates", 6, [*ctl("Your name:", "text", "Name"), *ctl("What did", "text", "Thing"), *ctl("When?", "date", "Date", "f:d=d MMMM yyyy")]),
           ("lists-and-tick-boxes", 5, ["pic:0", "c:ccprop", "f:t=Level", "f:i2=Expert", "B:OK"]), ("lists-and-tick-boxes", 6, [*ctl("Course:", "drop", "Course", *items("Dinghy Sailing", "Windsurfing", "Night Sailing")), *ctl("I can swim.", "check", "Swim"), *ctl("I need", "check", "Jacket")]),
           ("protect-a-form", 5, ["c:protect", *prot("forms")]), ("protect-a-form", 6, [*prot("forms", "gull"), "sel:Boat Hire", "k:Delete", "pic:0", "f:v=Ana Silva", "B:OK", "pic:1", "f:v=Kayak", "B:OK", "pic:2", "f:v=2027-06-05", "B:OK", "pic:3"]),
           ("section-8-quiz-and-project", 6, [*ctl("Name:", "text", "Name"), *ctl("Day of", "date", "Day", "f:d=d MMMM yyyy"), *ctl("Landing place:", "drop", "Place", *items("North Beach", "Old Pier", "Seal Bay")), *ctl("I stay", "check", "Path"), *ctl("I bring", "check", "Dog"), *prot("forms"), *svt("PUFFIN PERMIT")])]
def cd(c): return ["c:edfield", f"code:{c}", "B:OK"]
PIF = 'IF { MERGEFIELD Visits } >= 20 "You play for free." "Please pay { MERGEFIELD Fee \\# "\u00a30.00" } at the door."'
SIF = 'IF { MERGEFIELD Courses_Before } = 0 "This is your first course with us. Welcome!" "{ IF { MERGEFIELD Courses_Before } <= 5 "It is good to see you again." "You are one of our regulars, so tea is free." }"'
WHO9 = [x for a, b in (("TITLE", "Title"), ("FIRSTNAME", "First_Name"), ("LASTNAME", "Last_Name"), ("ADDRESS", "Address"), ("TOWN", "Town")) for x in ins(a, b)]
JOBS[9] = [("plan-your-time-and-your-files", 5, [*save("FERRY MASTER"), "c:fcodes", "c:snip"]), ("plan-your-time-and-your-files", 6, [*rp("MINUTES-A", "75"), *rp("MINUTES-B", "50"), *rp("MINUTES-C", "25")]),
           ("practice-paper-1-pinball-palace", 1, [*link("players"), *EDIT, "cell:h,3=Address", "B:OK", *WHO9, *ins("POSTCODE", "Postcode"), *ins("TITLE", "Title"), *ins("LASTNAME", "Last_Name"), *ins("PLAYDATE", "Play_Date"), *cd('MERGEFIELD Play_Date \\@ "dddd d MMMM yyyy"'), *ins("SCORE", "Best_Score"), *cd('MERGEFIELD Best_Score \\# "#,##0"'),
             "sel:MONEY", *iff("Visits", ">=", "20", "You play for free.", "Please pay X at the door."), *cd(PIF), *flt(("Best_Score", ">=", 500000), ("Age", ">=", 16, "and")), *srt("Last_Name", 0), *save("PINBALL MASTER"), *MERGE, *save("PINBALL LETTERS")]),
           ("practice-paper-2-button-lane", 1, [*link("sewers"), *WHO9, *ins("TITLE", "Title"), *ins("LASTNAME", "Last_Name"), *ins("COURSE", "Course"), *ins("STARTDATE", "Start_Date"), *cd('MERGEFIELD Start_Date \\@ "d MMMM yyyy"'), *form("TOTAL", "= { MERGEFIELD Hours } * { MERGEFIELD Price }" + POUND), "sel:WELCOME", *iff("Courses_Before", "=", "0", "A", "B"), *cd(SIF),
             *flt(("Member", "=", "Yes")), *save("SEWING MASTER"), *MERGE, *save("MEMBER LETTERS")]),
           ("practice-paper-2-button-lane", 2, ["p:5", "k:End", "k:Enter", "t:Become a member and save \u00a31.50 an hour.", *flt(("Member", "=", "No")), *save("SEWING GUEST MASTER"), *MERGE, *save("GUEST LETTERS")]),
           ("practice-paper-2-button-lane", 3, [*link("sewers"), *srt("Last_Name", 0), *newlab("Course Label", 4, 9, 2, 6), *fld("First_Name"), "t: ", *fld("Last_Name"), "k:Enter", *fld("Course"), *UP, *save("SEWING LABEL MASTER"), *MERGE, *save("SEWING LABELS")]),
           ("long-document-project-night-bus-guide", 1, [*[x for w, n in (("How to use", 1), ("The buses", 1), ("Line N1", 2), ("Line N2", 2), ("Good to know", 1), ("Tickets", 2), ("Safety", 2)) for x in sty(w, n)], *MULTI, *xref("REFERENCE", "num", "Tickets"), *note("ring road.", "foot", "The ring road goes all the way around the town."), "sel:How to use", "k:ArrowLeft", *NEXTB,
             "sel:For the town", "c:hff", "b:Edit", "c:dfirst", "c:shut", "sel:How to use", "c:hff", "b:Edit", *numf("1", 1), "c:shut", "s:2", *custom(2, "d"), "c:refall", *sv("NIGHT BUS GUIDE", "Reports")]),
           ("long-document-project-night-bus-guide", 2, [*dec("accept", "accept", "reject", "reject", "accept"), *EVERY, *under(0, "Delete thread"), *sv("NIGHT BUS NOTICE", "Reports")])]
ONLY = next((x[1:] for x in argv if x.startswith("=")), "")
async def main():
    bad = n = 0
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        for s in [int(x) for x in argv[1:] if x.isdigit()] or JOBS:
            for les, step, acts in [j for j in JOBS[s] if not ONLY or j[0][:len(ONLY)] == ONLY]:
                for w in (1280, 390):
                    n += 1; c, pg = await T.page_(b, w, les, step); pg.set_default_timeout(4000); await run(pg, acts, w == 390)
                    if not await T.submit(pg): bad += 1; print("FAIL", les, step + 1, w, await pg.locator(CUR + ".pc-check-msg").all_inner_texts()); await pg.screenshot(path=f"/tmp/fail-{les[:20]}-{step}-{w}.png")
                    if pg.errs: bad += 1; print("ERR", les, w, pg.errs[:2])
                    await c.close()
        await b.close()
    print(n, "tasks by hand,", bad, "problems"); return bad
if __name__ == "__main__": sys.exit(1 if asyncio.run(main()) else 0)
