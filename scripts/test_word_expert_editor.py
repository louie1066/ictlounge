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
def cmp_(o, r, by): return ["c:compare", "b:Compare...", f"f:o={o}.docx", f"f:r={r}.docx", f"f:by={by}", "B:OK"]
def comb(o, r): return ["c:compare", "b:Combine...", f"f:o={o}.docx", f"f:r={r}.docx", "B:OK"]
def dec(*l): return [x for y in l for x in (f"c:{y}", f"b:{y.capitalize()} and Move")]   # one decision after the other, from the first change
def every(on): return [f"c:{on}", f"b:{on.capitalize()} All Changes"]
def open_(w): return [f"sel:{w}", "c:except"]
RO = ["c:protect", "f:k=read", "B:Yes, Start Enforcing Protection"]
def opts(o="", m=""): return ["c:protectdoc", "b:Save As", f"f:o={o}", f"f:m={m}", "B:OK"]
JOBS[2] = [("version-history", 5, ["c:versions", "b:Yesterday", "js:[...document.querySelectorAll('.pc-step.is-current .wd-merge button')].find(b=>b.textContent==='Restore').click()"]), ("version-history", 6, ["c:versions", "b:Monday", "js:[...document.querySelectorAll('.pc-step.is-current .wd-merge button')].find(b=>b.textContent==='Close').click()", "p:2", "t: 23:00"]),
           ("compare-two-versions", 5, cmp_("prices-may", "prices-june", "Mina")), ("compare-two-versions", 6, [*cmp_("keys-old", "keys-new", "Ana"), "c:nextch", *dec("accept", "accept"), *every("reject"), *save("KEY RULES")]),
           ("combine-changes-from-two-people", 5, comb("rules-ana", "rules-mina")), ("combine-changes-from-two-people", 6, [*comb("rules-theo", "rules-ana"), "sel:Tuesday", *dec("reject"), "sel:Monday", *dec("reject"), *every("accept"), *save("HOUSE RULES")]),
           ("text-from-another-document", 5, ["c:uplink"]), ("text-from-another-document", 6, ["p:1", "c:textfile", "f:l=1", "B:OK", "c:opensrc", "b:contact.docx", "f:l1=Phone: 555 0177", "B:Save and close", "c:uplink"]),
           ("protect-all-but-one-part", 5, ["c:protect", *open_("Please use the stairs. Thank you!"), *open_("write the date here"), *RO]), ("protect-all-but-one-part", 6, [*open_("write here"), *open_("write here@1"), *RO, "sel:write here", "t:Haddad", "sel:write here", "t:12"]),
           ("passwords-to-open-and-to-change", 5, opts("river-stone-88")), ("passwords-to-open-and-to-change", 6, [*opts("", "copper-kite-31"), "c:reopen", "f:p=copper-kite-31", "B:OK"]),
           ("before-you-send-it", 5, ["c:inspect", "b:Remove All comments", "b:Remove All properties", "b:Remove All hidden text", "B:Close"]), ("before-you-send-it", 6, ["c:a11y", "b:Add a description", "f:a=A sailing boat", "B:OK", "b:Use first row", "b:Change the font", "B:Close"]),
           ("section-2-quiz-and-project", 6, [*cmp_("boat-rules-may", "boat-rules-june", "Ana"), "sel:18:00", *dec("reject", "reject"), *every("accept"), *open_("write a name here"), *RO, *opts("", "rope-and-oar-5"), *save("BOAT RULES")])]
def fx(f, r="", w=False, ff="", rf=""): return ["c:findx", f"f:f={f}", f"f:r={r}", *([f"f:ff={ff}"] if ff else []), *([f"f:rf={rf}"] if rf else []), f"js:{{const t=document.querySelector('.pc-step.is-current .wd-toolbox [data-k=w]');if(t.checked!=={'true' if w else 'false'})t.click()}}", "B:Replace All", "B:Close"]
NM = "(<[A-Za-z]@>), (<[A-Za-z]@>)"
JOBS[3] = [("special-characters", 5, fx("^l", " ")), ("special-characters", 6, [*fx("^p^p", "^p"), *fx("^t", ": ")]), ("wildcards", 5, fx("<rent>", "price", True)), ("wildcards", 6, [*fx(" \\[*\\]", "", True), *fx("e?mail", "email", True)]),
           ("sets-and-counts", 5, fx("page [0-9]{1,}", "", True, rf="b")), ("sets-and-counts", 6, [*fx(" {2,}", " ", True), *fx("^13{2,}", "^p", True), *fx("[A-C][0-9]{1,}", "", True, rf="b")]),
           ("swap-the-parts", 5, fx(NM, "\\2 \\1", True)), ("swap-the-parts", 6, [*fx("([0-9]{2})/([0-9]{2})/([0-9]{4})", "\\3-\\2-\\1", True), *fx("([0-9]{1,})-([A-C])", "\\2\\1", True)]),
           ("replace-formatting-and-styles", 5, fx("", "", ff="b", rf="st:h2")), ("replace-formatting-and-styles", 6, [*fx("", ff="st:h1", rf="st:h2"), *fx("", ff="u", rf="b"), *fx("", ff="u", rf="nu")]),
           ("paste-options", 5, ["js:[...document.querySelectorAll('.pc-step.is-current .wd-rb-undo')].pop().click()", "p:4", "c:pastem", "b:Merge"]), ("paste-options", 6, ["p:4", "c:pastem", "b:Use Destination", "c:pastedef", "f:docs=merge", "B:OK"]),
           ("section-3-quiz-and-project", 6, [*fx("^13{2,}", "^p", True), *fx(" {2,}", " ", True), *fx(" \\(*\\)", "", True), *fx(NM, "\\2 \\1", True), *fx("([0-9]{2})/([0-9]{2})/([0-9]{4})", "\\3-\\2-\\1", True), *fx("^t", ", since "), *fx("", ff="c:red", rf="st:h1"), *save("MEMBERS")])]
def new(name, *a, ty="para", **f): return ["c:xnew", f"f:name={name}", f"f:ty={ty}", *[f"f:{k}={v}" for k, v in f.items()], *a, "B:OK"]
def sty(name): return ["c:xstyle", f"b:{name}"]
def mod(name, *a): return ["c:xmod", f"B:{name}", *a, "B:OK"]
def lno(n, w): return [f"p:{n}", "c:linenos", f"b:{w}"]
JOBS[4] = [("paragraph-character-and-linked-styles", 5, ["p:1", *sty("Normal"), "p:2", *sty("Normal"), "sel:A7", *new("Flat Number", "x:b", ty="char", c="darkblue"), "sel:B12", *sty("Flat Number")]), ("paragraph-character-and-linked-styles", 6, ["sel:22:00", *new("Clock", "x:b", ty="char", c="darkred"), "sel:7:00", *sty("Clock"), "sel:23:00", *sty("Clock")]),
           ("style-families", 5, [*mod("GR Note", "f:base=x-GR_Base", "f:font=calibri"), *mod("GR Base", "f:font=georgia")]), ("style-families", 6, ["p:1", *new("GR Body", base="x-GR_Base", font="calibri", size=11), "p:0", *new("GR Heading", "x:b", base="x-GR_Base", nx="x-GR_Body", font="calibri", size=16)]),
           ("make-your-own-table-style", 5, ["c:tstyles", "b:Modify GR", "f:head=darkblue", "x:bold", "B:OK", "sel:Monday", "c:tstyles", "B:GR Table"]), ("make-your-own-table-style", 6, ["c:tstyles", "b:New Table", "f:name=GR Green", "f:head=green", "f:band=none", "f:line=rows", "B:OK", "sel:Monday", "c:tstyles", "B:GR Green", "sel:Rooms", "c:tstyles", "B:GR Green"]),
           ("copy-styles-to-another-document", 5, ["c:organizer", "js:document.querySelectorAll('.pc-step.is-current [data-k=st] option').forEach((o,i)=>o.selected=i<3)", "b:Copy", "B:Close"]), ("copy-styles-to-another-document", 6, ["c:organizer", "js:document.querySelectorAll('.pc-step.is-current [data-k=st] option').forEach((o,i)=>o.selected=i<3)", "b:Copy", "B:Close", "p:0", *sty("GR Heading"), "p:1", *sty("GR Body")]),
           ("hyphenation", 5, ["p:0", "c:dhyph"]), ("hyphenation", 6, ["c:hyph", "b:Hyphenation Options", "x:a", "f:limit=2", "B:OK", "p:0", "c:dhyph", "p:2", "c:dhyph"]),
           ("line-numbers", 5, [*lno(1, "Suppress"), *lno(0, "Suppress"), *lno(3, "Suppress")]), ("line-numbers", 6, ["c:linenos", "b:Restart Each Page", *lno(0, "Suppress"), *lno(3, "Suppress")]),
           ("page-rules-inside-a-style", 5, ["sel:The bicycle room", "k:Home", *["k:Backspace"] * 12, *mod("GR Chapter", "x:pb")]), ("page-rules-inside-a-style", 6, [*mod("GR Chapter", "x:kn"), *mod("GR Rule", "x:kl")]),
           ("section-4-quiz-and-project", 6, ["sel:We look", *new("RD Text", base="x-RD_Base", font="georgia", size=11), "sel:Children come", *sty("RD Text"), "p:0", *new("RD Heading", "x:b", "x:kn", base="x-RD_Base", nx="x-RD_Text", font="georgia", size=18, c="darkred"), "sel:Rules for", *sty("RD Heading"), "sel:Pepper@1", *new("Dog Name", "x:b", ty="char", c="darkred"),
             "c:tstyles", "b:New Table", "f:name=RD Table", "f:head=darkblue", "f:band=lightyellow", "f:line=all", "B:OK", "sel:Bramble", "c:tstyles", "B:RD Table", "c:hyph", "b:Automatic", "c:linenos", "b:Continuous", "sel:Signature", "c:linenos", "b:Suppress", *save("RESCUE DOGS")])]
def thm(m, w): return [f"c:th{m}", f"B:{w}"]
SW = lambda w: [w, "c:tcolor", "b:Accent 1", "c:tfont", "b:(Headings)"]
JOBS[5] = [("what-a-theme-is", 5, SW("sel:The lift")), ("what-a-theme-is", 6, [*thm("emes", "Office 2013 - 2022"), *thm("colors", "Green"), *SW("sel:Where")]),
           ("your-own-color-set", 5, ["c:thcolors", "b:Edit GR", "f:a1=#1F4E79", "B:Save"]), ("your-own-color-set", 6, ["c:thcolors", "b:Customise", "f:d2=#1B365D", "f:a1=1f4e79", "f:a2=#B45309", "f:a3=#2E7D32", "f:name=GR Colours", "B:Save"]),
           ("your-own-font-set", 5, ["c:thfonts", "b:Edit GR", "f:h=georgia", "f:b=verdana", "B:OK"]), ("your-own-font-set", 6, ["c:thfonts", "b:Customise", "f:h=arial", "f:b=calibri", "f:name=GR Notice", "B:OK"]),
           ("save-a-theme", 5, [*thm("fonts", "GR Fonts"), "c:themes", "b:Save Current", "f:name=GR Theme", "B:OK"]), ("save-a-theme", 6, ["c:themes", "b:Browse", "B:Open", *thm("fonts", "Arial"), "c:themes", "b:Save Current", "f:name=GR Summer", "B:OK"]),
           ("style-sets", 5, ["p:3", *sty("Heading 1"), "c:ssets", "B:Basic (Simple)"]), ("style-sets", 6, [*thm("colors", "GR Colours"), "c:ssets", "B:Shaded", "c:ssets", "b:Save as a New", "f:name=GR Report", "B:OK"]),
           ("attach-the-company-template", 5, ["c:attach", "x:auto", "B:OK"]), ("attach-the-company-template", 6, ["c:attach", "f:file=company.dotx", "x:auto", "B:OK", "c:themes", "b:Browse", "B:Open"]),
           ("section-5-quiz-and-project", 6, ["c:thcolors", "b:Customise", "f:d2=#3B2A1E", "f:a1=#7A3E1D", "f:a2=#4A6B3A", "f:a3=#8A4B14", "f:name=Ironbark Colours", "B:Save", "c:thfonts", "b:Customise", "f:h=times", "f:b=calibri", "f:name=Ironbark Fonts", "B:OK", "c:themes", "b:Save Current", "f:name=Ironbark", "B:OK", *SW("sel:Prices"), "c:ssets", "B:Basic (Simple)", *save("IRONBARK LOOK")])]
def bbk(rows, name, m="qparts", w="Save Selection to Quick", **f): return [f"row:{rows}", f"c:{m}", f"b:{w}", f"f:n={name}", *[f"f:{k}={v}" for k, v in f.items()], "B:OK"]
def f3_(n, t): return [f"p:{n}", "k:Control+End" if n == "last" else "k:End", f"t:{t}", "c:f3"]
def orgz(i, *a): return ["c:qparts", "b:Building Blocks Organiser", f"js:(()=>{{const s=document.querySelector('.pc-step.is-current [data-k=bb]');s.value=[...s.options].find(o=>o.text.startsWith({i!r}+' ')).value;s.dispatchEvent(new Event('change'))}})()", *a]
def edt(i, **f): return orgz(i, "b:Edit Prop", *[f"f:{k}={v}" for k, v in f.items()], "B:OK")
def dele(i): return orgz(i, "B:Delete", "B:Delete", "B:Close")
def putq(n, w): return [f"p:{n}", "k:End", "c:qparts", f"b:{w} ("]
AT = "Save Selection to AutoText"
JOBS[6] = [("autotext-type-less", 5, ["sel:9 Station Street", "t:3 Harbour Road", *bbk("1,1", "gra", w=AT), *f3_(3, "gra")]), ("autotext-type-less", 6, [*bbk("0,0", "gra", w=AT), *bbk("1,1", "grh", w=AT), *f3_(3, "gra"), "p:4", "k:End", "t:grh", "k:F3"]),
           ("make-a-quick-part", 5, [*bbk("0,2", "Closing", c="Letters"), *putq(4, "Closing")]), ("make-a-quick-part", 6, [*bbk("0,1", "Quiet hours", c="Agreements", d="Heading and rule", o="para"), *putq(2, "Quiet hours")]),
           ("the-building-blocks-organizer", 5, [*edt("aa", n="Pet rule", c="Agreements"), *dele("Closing 2019"), *putq(2, "Pet rule")]), ("the-building-blocks-organizer", 6, [*edt("gra", g="AutoText"), *edt("Closing", c="Letters"), *dele("Test"), *putq(1, "Closing")]),
           ("headers-covers-watermarks", 5, [*edt("GR Header", g="Headers"), "p:0", "c:bbhead", "b:GR Header", "c:bbmark", "b:Remove"]), ("headers-covers-watermarks", 6, [*bbk("0,0", "GR Header", "bbhead", "Save Selection", c="Gannet Row"), *bbk("1,1", "GR Sample", "bbmark", "Save Selection", c="Gannet Row"), "row:0,1", "k:Delete", "k:Delete", "c:bbhead", "b:GR Header", "c:bbmark", "b:GR Sample"]),
           ("share-quick-parts-in-a-template", 5, edt("Closing", s="company.dotx")), ("share-quick-parts-in-a-template", 6, ["c:attach", "f:file=company.dotx", "B:OK", *bbk("0,1", "Rent day", c="Agreements", s="company.dotx"), *putq(2, "Pet rule")]),
           ("section-6-quiz-and-project", 6, [*bbk("0,0", "gca", w=AT, s="ginger-cat.dotx"), *bbk("1,1", "Food", c="Care", s="ginger-cat.dotx", o="para"), *bbk("3,4", "Goodbye", c="Letters", s="ginger-cat.dotx"), *edt("x", n="Vet", c="Care", s="ginger-cat.dotx"), *dele("Closing 2020"), *putq(8, "Goodbye"), *putq(7, "Food"), *save("LETTER TO MR SATO")])]
def cap7(at, l, t, pos="below"): return [at, "c:cap7", f"f:l={l}", f"f:t={t}", f"f:pos={pos}", "B:OK"]
def cut(w): return [f"js:(()=>{{const q=[...document.querySelectorAll('.pc-step.is-current .wd-page[contenteditable] > p')].filter(p=>p.textContent.startsWith({w!r}))[0];const r=document.createRange();r.selectNodeContents(q);const s=getSelection();s.removeAllRanges();s.addRange(r);q.closest('[contenteditable]').focus();s.removeAllRanges();s.addRange(r)}})()", "k:Delete", "k:Delete"]
def xe(at, m="", s="", o="", v="", b="B:Mark"): return [at, "c:xe", *([f"f:m={m}"] if m else []), *([f"f:s={s}"] if s else []), *([f"f:o={o}", f"f:{'see' if o == 'see' else 'bm'}={v}"] if o else []), b]
ALLX = "b:Mark All"
JOBS[7] = [("caption-labels", 5, [*cut("Figure 2 Rents"), *cap7("sel:Flat", "Table", "Rents in May", "above"), *cut("Figure 2 The garden"), *cap7("pic:1", "Figure", "The garden")]), ("caption-labels", 6, ["pic:0", "c:cap7", "b:New Label", "f:n=Photo", "B:OK", *cap7("pic:0", "Photo", "Our harbour"), *cap7("pic:1", "Photo", "The bicycle room"), *cap7("sel:Day", "Table", "Bin days", "above")]),
           ("chapter-numbers-in-captions", 5, ["c:multi", "b:1 Heading 1", "c:upd7"]), ("chapter-numbers-in-captions", 6, ["p:0", "c:cap7", "f:l=Table", "b:Numbering", "x:ch", "f:sep=.", "B:OK", *cap7("pic:0", "Figure", "Bicycle room")]),
           ("a-table-of-figures", 5, [*cut("Figure 3 The bic"), *cap7("pic:2", "Figure", "The bicycle room"), "c:utof", "b:Update entire"]), ("a-table-of-figures", 6, ["sel:List of tables", "k:ArrowDown", "k:End", "c:tof", "f:l=Table", "B:OK"]),
           ("change-it-and-update-it", 5, ["c:utof", "b:Update entire"]), ("change-it-and-update-it", 6, [*cut("Figure 1 House A"), "sel:The bicycle room", "t:The new bicycle room", "c:upd7", "c:utof", "b:Update entire"]),
           ("mark-index-entries", 5, [*xe("sel:lift@1", b=ALLX), "sel:rnet", "t:rent"]), ("mark-index-entries", 6, [*xe("sel:cat", b=ALLX), *xe("sel:keys"), *xe("sel:chip", "chip for cats")]),
           ("subentries-see-and-page-ranges", 5, ['sel:{XE "dog"}', "k:Delete", *xe("sel:dog", "pets", "dogs")]), ("subentries-see-and-page-ranges", 6, [*xe("sel:Cars", "parking", "cars"), *xe("sel:Bicycles", "bicycles", o="see", v="See parking"), *xe("sel:Rubbish", "rubbish", o="range", v="RubbishPages")]),
           ("make-the-index-and-update-it", 5, ["sel:retn", "t:rent", "c:uix"]), ("make-the-index-and-update-it", 6, [*xe("sel:dog", "pets", "dogs", b=ALLX), "sel:Index", "k:ArrowDown", "k:End", "c:index", "x:right", "f:cols=1", "B:OK"]),
           ("section-7-quiz-and-project", 6, ["pic:0", "c:cap7", "b:Numbering", "x:ch", "B:OK", *cap7("pic:0", "Figure", "The entrance"), *cap7("pic:1", "Figure", "Our boat"), *cap7("sel:Long Hall@1", "Table", "Bats in May", "above"), *xe("sel:bats", b=ALLX), *xe("sel:lake", "water", "lake"), "sel:hall", *xe("", "hall", o="see", v="See Long Hall")[1:],
             "sel:Figures", "k:ArrowDown", "k:End", "c:tof", "B:OK", "sel:Index", "k:ArrowDown", "k:End", "c:index", "f:cols=2", "B:OK", *save("CAVE SURVEY")])]
def srcf(k, **f): return [f"f:k={k}", *[f"f:{a}={b}" for a, b in f.items()], "B:OK"]
def before(line, back=1): return [f"sel:{line}", "k:End", *["k:ArrowLeft"] * back]
def ci(line, w, pg="", sup=""): return [*before(line), "c:cite", f"b:{w}", *(["k:ArrowLeft", "c:ecite", *([f"f:pg={pg}"] if pg else []), *([f"x:{sup}"] if sup else []), "B:OK"] if pg or sup else [])]
def msl(box, w): return f"js:(()=>{{const s=document.querySelector('.pc-step.is-current [data-k={box}]');s.value=[...s.options].find(o=>o.text.includes({w!r})).value;s.dispatchEvent(new Event('change'))}})()"
WM = dict(ti="Warm Flats", au="Okoro, Daniel", y="2022", city="Leeds", pub="Lantern House")
HW = dict(corp="Heat Watch", ti="Ten Ways to Save Heat", site="Heat Watch", y="2024", url="https://heatwatch.example/ten")
BM = dict(corp="Harbour Council", ti="Bins in May", y="2023", city="Harbour Town", pub="Harbour Council")
JOBS[8] = [("why-we-name-sources", 5, ["sel:(Okoro", "c:esrc", *srcf("book", city="Leeds", pub="Lantern House")]), ("why-we-name-sources", 6, [*before("A warm flat"), "c:cite", "b:Add New Source", *srcf("web", **HW)]),
           ("insert-a-citation-with-a-page-number", 5, ["sel:Old windows", "k:End", *["k:Backspace"] * 14, *ci("Old windows", "Okoro", "14")]), ("insert-a-citation-with-a-page-number", 6, [*ci("Old windows", "Okoro", "31"), *ci("Lind and Moss", "Lind", "7-9", "a"), *ci("Dry air", "Heat Watch")]),
           ("placeholders-and-mistakes-in-a-source", 5, ["sel:(Daniel", "c:esrc", "f:au=Okoro, Daniel", "B:OK", "sel:(Watch", "c:esrc", "f:au=", "f:corp=Heat Watch", "B:OK"]), ("placeholders-and-mistakes-in-a-source", 6, ["sel:(Bins23", "c:esrc", *srcf("report", **BM), *ci("Glass is", "Harbour", "4")]),
           ("the-source-manager", 5, ["c:msrc", msl("cu", "Coal"), "B:Delete", "B:Close", "c:ubib"]), ("the-source-manager", 6, ["c:msrc", msl("ma", "Okoro"), "b:Copy", msl("ma", "Heat Watch"), "b:Copy", msl("cu", "Coal"), "B:Delete", "B:Close", *ci("Old windows", "Okoro"), *ci("Dry air", "Heat Watch")]),
           ("bibliography-and-the-style-problem", 5, ["c:ubib"]), ("bibliography-and-the-style-problem", 6, ["c:cstyle", "b:APA", "sel:Thick", "k:ArrowDown", "c:bib", "B:References"]),
           ("section-8-quiz-and-project", 6, ["c:cstyle", "b:APA", *before("Peat keeps"), "c:cite", "b:Add New Source", *srcf("book", au="Varga, Ilona", ti="Peat for Beginners", y="2021", city="Dublin", pub="Curlew Books"), "k:ArrowLeft", "c:ecite", "f:pg=12", "B:OK", "sel:(Moss23", "c:esrc", *srcf("web", corp="Bog Watch", ti="How Moss Grows", site="Bog Watch", y="2023", url="https://bogwatch.example/moss"),
             "c:msrc", msl("ma", "Fires"), "b:Copy", msl("cu", "Coal"), "B:Delete", msl("cu", "Fires"), "b:Edit", "f:au=Reed, Amina; Holt, Jan", "B:OK", *ci("Reed and Holt", "Reed", "5", "a"), "sel:Reed and Holt", "k:End", "k:ArrowDown", "c:bib", "B:References", *save("PEATLAND BRIEFING")])]
def aft(line): return [f"sel:{line}", "k:End"]
def fld(line, name, arg="", fmt=""): return [*aft(line), "c:field9", f"f:name={name}", *([f"f:arg={arg}"] if arg else []), *([f"f:fmt={fmt}"] if fmt else []), "B:OK"]
def prp(n, v): return ["c:cprops", f"f:n={n}", f"f:v={v}", "b:Add", "B:OK"]
def ctp(*a): return ["c:ctprop", *a, "B:OK"]
def ctl(line, k, t, *a): return [*aft(line), f"c:ct{k}", *ctp(f"f:t={t}", *a)]
def its(*l): return [f"f:i{n}={x}" for n, x in enumerate(l)]
def ans(n, *a): return [f"pic:{n}", *a, "B:OK"]
JOBS[9] = [("the-field-box", 5, [*aft("Written by"), "k:Backspace", *fld("Written by", "AUTHOR"), *aft("Number of"), "k:Backspace", *fld("Number of", "NUMWORDS"), "c:fup"]), ("the-field-box", 6, [*fld("File:", "FILENAME", fmt="Upper"), *fld("Author:", "AUTHOR"), *fld("Words:", "NUMWORDS"), "c:fup"]),
           ("styleref-and-custom-properties", 5, [*prp("Contract", "GR-311"), "sel:GR-204", "k:Delete", *fld("Signature", "DOCPROPERTY", "Contract"), "c:fup"]), ("styleref-and-custom-properties", 6, ["c:hf9", "B:OK", *prp("Handbook", "HB-7"), *fld("Handbook number", "DOCPROPERTY", "Handbook")]),
           ("update-lock-and-unlink", 5, [*aft("Price"), "c:funlock", "c:fup", *aft("Price"), "c:flock"]), ("update-lock-and-unlink", 6, [*aft("Price"), "c:flock", *aft("Deposit"), "c:funlink"]),
           ("more-controls", 5, [*aft("Room"), "k:Backspace", *ctl("Room", "combo", "Room", *its("Kitchen", "Bathroom", "Bedroom")), *aft("Photo"), "k:Backspace", *ctl("Photo", "pic", "Photo")]), ("more-controls", 6, [*ctl("Thing", "combo", "Thing", *its("Key", "Bag", "Phone")), *ctl("Photo", "pic", "Photo"), *ctl("What happens", "bbg", "Next step"), *ans(2, "f:v=One month")]),
           ("a-section-that-repeats", 5, ["c:repdel", *ans(3, "f:v=Cellar")]), ("a-section-that-repeats", 6, ["row:1,2", "c:rep9", "f:t=Key", "B:OK", *ans(0, "f:v=Ms Ito"), *ans(1, "f:v=Front door"), "c:repadd", *ans(2, "f:v=Mr Ng"), *ans(3, "f:v=Cellar")]),
           ("control-settings", 5, [*aft("Phone"), *ctp("x:d", "x:e"), *aft("Our rule"), *ctp("x:d", "x:e")]), ("control-settings", 6, ["c:design9", *ans(0, "f:v=For example 31 May"), "c:design9", *aft("New address"), *ctp("f:s=y-Answer", "x:d"), *aft("Our rule"), *ctp("x:e")]),
           ("section-9-quiz-and-project", 6, ["c:hf9", "B:OK", *prp("FormNo", "TG-12"), *fld("Form number", "DOCPROPERTY", "FormNo"), *ctl("Glider", "drop", "Glider", "x:d", *its("Red Kite", "Swift", "Heron")), *ctl("Place", "combo", "Place", *its("Runway", "Hangar")), *ctl("Photo", "pic", "Photo"), "c:design9", *ans(2, "f:v=Choose or type a place"), "c:design9",
             "row:5,6", "c:rep9", "f:t=Witness", "B:OK", "c:repadd", *aft("Rule"), *ctp("x:d", "x:e"), *save("INCIDENT FORM")])]
def cel(r, c, v): return ["c:edlist", "b:Edit...", f"js:(()=>{{const i=document.querySelector('.pc-step.is-current [data-cell=\"{r},{c}\"]');i.value={v!r}}})()", "B:OK"]
def env10(size, ret, *a): return ["c:envel", f"f:size={size}", *a, "js:document.querySelector('.pc-step.is-current [data-k=ret]').value=" + repr(ret).replace("\\n", "\\n"), "B:OK"]
GRH = "Gannet Row Homes\n3 Harbour Road\nHarbour Town"
FIN = lambda n: ["c:finish", "b:Edit Individual", "B:OK", "c:saveas", f"f:name={n}", "f:folder=Shared", "B:Save"]
def eml(sub): return ["c:mmmail", "f:to=Email", f"f:sub={sub}", "f:fmt=html", "B:OK"]
def chk10(f): return ["c:mmchk", "B:OK", f"f:to={f}", "B:OK", "c:mmchk", "B:OK"]
JOBS[10] = [("envelopes", 5, env10("dl", GRH, "x:omit")), ("envelopes", 6, ["c:recips", "b:Use an Existing", *env10("c5", GRH), "c:adblock", *FIN("ENVELOPES")]),
            ("long-lists-duplicates-and-find", 5, ["c:dups", "x:r4", "x:r3", "B:OK"]), ("long-lists-duplicates-and-find", 6, ["c:dups", "x:r4", "B:OK", "c:findr", "f:t=Lind", "B:Find Next", "B:Close", *cel(5, 3, "Flat D5, 5 Harbour Road")]),
            ("check-for-errors", 5, chk10("Last_Name")), ("check-for-errors", 6, [*chk10("Address"), *cel(3, 5, "HT2 9SS")]),
            ("merge-to-email", 7, eml("No water on Monday")), ("merge-to-email", 8, [*cel(1, 6, "d.ng@mail.example"), *eml("Water"), "B:Close"]),
            ("section-10-quiz-and-project", 6, [*chk10("First_Name"), *cel(4, 5, "WH2 1QS"), "c:dups", "x:r3", "B:OK", *env10("dl", "Old Mill Puppet Theatre\n1 Mill Lane\nLittle Marrow"), "sel:Dear", "k:Control+End", *["k:Backspace"] * 9, "c:adblock", *FIN("THEATRE ENVELOPES")])]
import json as _json
S11 = _json.load(open("content/word-expert/section-11.json"))
def src11(les, step):   # the code of the solution, as a learner types it
    st = next(l for l in S11["lessons"] if l["id"] == les)["steps"][step]; m = st["finish"]["jobs"]["mods"]; return next(iter(next(iter(m.values())).values()))
def recm(name, *do, **f): return ["c:recm", f"f:n={name}", *[f"f:{k}={v}" for k, v in f.items()], "B:OK", *do, "c:recm"]
def viewm(name, *a): return ["c:viewm", f"js:(()=>{{const s=document.querySelector('.pc-step.is-current [data-k=mac]');s.value=[...s.options].find(o=>o.text.startsWith({name!r}+' ')).value}})()", *a]
RUNM, DELM = ["b:Run"], ["B:Delete", "B:Cancel"]
def key11(w): return ["c:rk", f"b:{w}"]
def typ(t): return ["c:rt", f"f:t={t}", "B:OK"]
def ide(les, step, *subs): return ["c:vbe", "f:code=" + src11(les, step), *[x for s in subs for x in (f"js:(()=>{{const t=document.querySelector('.pc-step.is-current [data-k=code]'),i=t.value.indexOf('Sub {s}(');t.setSelectionRange(i,i)}})()", "b:Run (F5)")], "B:Close"]
def orgm(f, *a, to="", m="", second=""): return ["c:macorg", f"f:fa={f}", *([f"f:fz={to}"] if to else []), *([f"f:la={m}"] if m else []), *a]
JOBS[11] = [("what-a-macro-is", 5, ["c:trust", "f:f0=yes", "f:f1=no", "f:f2=no", "B:OK"]), ("what-a-macro-is", 6, ["c:trust", "f:f0=yes", "f:f1=no", "f:f2=no", "f:f3=ask", "B:OK"]),
            ("record-your-first-macro", 7, [*viewm("Sign", *DELM), "p:0", *recm("Sign", "js:document.querySelector('.pc-step.is-current .wd-page[contenteditable]').focus()", "k:Control+End", "k:Enter", "t:Lena Berg, Gannet Row Homes")]), ("record-your-first-macro", 8, recm("BigTitle", *key11("Ctrl + Home"), *key11("Shift + End"), "c:rb", "c:rs", "B:18")),
            ("name-shortcut-button-place", 7, [*viewm("Head", *DELM), *recm("Head", *key11("Ctrl + Home"), "c:rst", "B:Heading 1", a="key", k="Ctrl+Alt+H")]), ("name-shortcut-button-place", 8, [*recm("Footer1", *key11("Ctrl + End"), *key11("Enter"), *typ("Gannet Row Homes, 3 Harbour Road"), a="btn", s="company.dotm", d="Adds the address"), "js:document.querySelector('.pc-step.is-current .wd-macb').click()"]),
            ("read-the-code", 5, [*viewm("M3", *DELM), *viewm("M1", *RUNM)]), ("read-the-code", 6, [*viewm("Alpha", *RUNM), *viewm("Beta", *RUNM)]),
            ("edit-a-macro", 7, ide("edit-a-macro", 7, "Thanks")), ("edit-a-macro", 8, ide("edit-a-macro", 8, "Title")),
            ("copy-a-macro", 7, [*orgm("Normal.dotm", "b:Rename", "f:n=LetterMacros", "B:OK", m="NewMacros"), *orgm("Normal.dotm", "b:Copy", "B:Close", to="company.dotm", m="LetterMacros")]), ("copy-a-macro", 8, [*orgm("Document1.docm", "B:Delete", "f:la=NewMacros", "b:Rename", "f:n=Letters", "B:OK", m="OldTests"), *orgm("Document1.docm", "b:Copy", "B:Close", to="Normal.dotm", m="Letters")]),
            ("beyond-recording", 5, ide("beyond-recording", 5, "SecondBold")), ("beyond-recording", 6, ide("beyond-recording", 6, "Finish")[:-1] + ["B:OK"]), ("for-each-and-if", 5, ide("for-each-and-if", 5, "Heads")), ("for-each-and-if", 6, ide("for-each-and-if", 6, "Money")[:-1] + ["B:OK"]),
            ("section-11-quiz-and-project", 6, [*ide("section-11-quiz-and-project", 6, "ListLook", "SoldOut"), "sel:Fern", "k:End", "k:Delete", "sel:Ivy", "k:End", "k:Delete", "sel:Old apple", "k:End", "k:Delete", "c:recm", "f:n=Bye", "f:a=key", "f:k=Ctrl+Alt+B", "B:OK", *key11("Ctrl + End"), *key11("Enter"), *typ("Fern Hollow, open every day"), "c:recm", *save("SPRING LIST")])]
def src12(les, k): return _json.load(open("content/word-expert/section-12.json"))["lessons"][les]["steps"][k]["finish"]["jobs"]["mods"]["Normal.dotm"]["NewMacros"]
RAD = "Nightjar Community Radio\n1 Lighthouse Road\nOwlford"
ORG2 = "js:document.querySelectorAll('.pc-step.is-current [data-k=st] option').forEach((o,i)=>o.selected=i<2)"
JOBS[12] = [("how-the-exam-works", 5, ["sel:Phone:", "c:bold"]), ("work-project", 2, [*fx(" {2,}", " ", True), *fx("^13{2,}", "^p", True), *fx("^t", ": "), *fx("", ff="st:h3", rf="st:h1")]),
            ("work-project", 3, [*thm("colors", "GR Colours"), *thm("fonts", "GR Fonts"), "c:themes", "b:Save Current", "f:name=GR Book", "B:OK", "sel:Quiet hours", *new("House Rule", "x:i", "x:kl"), "sel:One cat", *sty("House Rule")]),
            ("work-project", 4, [*cap7("pic:0", "Figure", "House A"), *cap7("pic:1", "Figure", "The bicycle room"), *cap7("sel:Problem", "Table", "Who to call", "above"), *xe("sel:Quiet hours", "noise"), *xe("sel:small dog", "pets", "dogs"), *xe("sel:smoke alarm")]),
            ("work-project", 5, ["c:cstyle", "b:APA", "sel:stay dry", "k:ArrowRight", "c:cite", "b:Add New Source", *srcf("web", corp="Damp Watch", ti="Dry Air, Healthy Rooms", site="Damp Watch", y="2025", url="https://dampwatch.example/dry"), *aft("Where our facts"), "c:bib", "b:Insert Bibliography"]),
            ("work-project", 6, [*prp("Edition", "Spring 2027"), *fld("Edition", "DOCPROPERTY", "Edition"), "c:hf9", "B:OK", *aft("Pictures in this"), "c:tof", "B:OK", *aft("Index"), "c:index", "f:cols=2", "B:OK", *opts("", "gannet-page-31"), *save("RESIDENTS HANDBOOK")])]
EXAMS = {"practice-exam-a": [["c:qatm", "B:Quick Print", "c:qatm", "B:Email", "c:qatm", "B:Redo"], [*font("verdana", 12), "c:newblank", "p:0", "t:Night news"], lang("Por favor, toque el timbre.", "es"), opts("", "owl-tower-68"),
    [*cmp_("studio-rules-old", "studio-rules-new", "Milo"), *every("accept")], [*fx("^13{2,}", "^p", True), *fx("^t", ", ")], fx("([0-9]{1,}).([0-9]{2})", "\\1:\\2", True), [*fx("", ff="u", rf="i"), *fx("", ff="u", rf="nu")],
    ["p:0", *new("Show Title", "x:b", "x:kn", nx="normal", font="georgia", size=16, c="darkblue"), "p:2", *sty("Show Title")], ["c:linenos", "b:Continuous", *lno(0, "Suppress")], ["c:thcolors", "b:Customise", "f:d2=#2A2A4A", "f:a1=#3B3B98", "f:a2=#9A3412", "f:a3=#166534", "f:name=Nightjar", "B:Save"], [*bbk("0,1", "Call us", c="Letters", o="para"), *putq(3, "Call us")],
    [*cap7("pic:0", "Figure", "Our mast"), *cap7("pic:1", "Figure", "Our tree")], [*xe("sel:jingle", b=ALLX), "sel:Index", "k:ArrowDown", "k:End", "c:index", "f:cols=1", "B:OK"], [*prp("Licence", "NR-58"), *fld("Licence number", "DOCPROPERTY", "Licence")], [*aft("Price for"), "c:flock", *aft("Offer number"), "c:funlink"],
    ctl("Evening", "drop", "Evening", "x:d", *its("Friday", "Saturday", "Sunday")), [*env10("dl", RAD), "c:adblock"], ["c:dups", "x:r3", "B:OK"], ["c:vbe", "f:code=" + src12(1, 20), "b:Run (F5)", "B:Close"]],
  "practice-exam-b": [["c:opttabs", "x:t9", "x:t5", "B:OK"], ["p:1", "c:textfile", "f:l=1", "B:OK", "c:opensrc", "b:shop-hours.docx", "f:l1=Saturday: 9:00 to 15:00", "B:Save and close", "c:uplink"], [*open_("write here"), *RO], opts("spoke-and-chain-12"),
    [*comb("prices-carla", "prices-joe"), "sel:\u00a328", *dec("reject", "reject"), *every("accept")], fx(" \\(*\\)", "", True), fx("QB-[0-9]{1,}", "", True, rf="b"), ["p:2", "c:pastem", "b:Use Destination"],
    ["c:organizer", ORG2, "b:Copy", "B:Close", "p:0", *sty("QB Heading"), "p:1", *sty("QB Text")], ["c:hyph", "b:Hyphenation Options", "x:a", "f:limit=2", "B:OK", "p:0", "c:dhyph"], [*thm("colors", "Quayside"), *thm("fonts", "Quayside"), "c:themes", "b:Save Current", "f:name=Quayside", "B:OK"], [*dele("Goodbye 2020"), *edt("Goodbye", c="Letters"), *putq(1, "Goodbye")],
    ["sel:The stand", "t:The repair stand", "sel:Pictures", "k:ArrowDown", "k:End", "c:tof", "f:l=Figure", "B:OK"], [*xe("sel:Disc brakes", "brakes", "disc"), *xe("sel:puncture", o="see", v="See Tyres")], [*fld("File:", "FILENAME", fmt="Upper"), "c:hf9", "B:OK"], [*ctl("Kind of", "combo", "Kind", *its("City", "Racing", "Cargo")), "c:design9", *ans(1, "f:v=Choose or type a kind"), "c:design9"],
    ["row:1,2", "c:rep9", "f:t=Part", "B:OK", *ans(0, "f:v=Chain"), *ans(1, "f:v=2"), "c:repadd", *ans(2, "f:v=Light"), *ans(3, "f:v=5")], [*chk10("First_Name"), *cel(1, 5, "QP2 2RW")], recm("Ready", *key11("Ctrl + End"), *key11("Enter"), *typ("Your bike is ready."), a="key", k="Ctrl+Alt+R"), orgm("Document1.docm", "b:Copy", "B:Close", to="Normal.dotm", m="Bills")]}
async def exams(b):   # start, 19 tasks by hand, task 5 stays wrong, a reload in the middle, finish, and the marks
    bad = 0
    for les, tasks in EXAMS.items():
        for w in (1280, 390):
            c, pg = await T.page_(b, w, les, 0); pg.set_default_timeout(4000)
            async def at(): return await pg.evaluate("()=>[...document.querySelectorAll('.pc-step')].findIndex(s=>s.classList.contains('is-current'))")
            await pg.get_by_role("button", name="Start the exam").click(); await pg.wait_for_timeout(150)
            for i, acts in enumerate(tasks, 1):
                if await at() != i: bad += 1; print("FAIL the exam is not at task", i, les, w, await at()); break
                try:
                    if i != 5: await E.run(pg, acts, w == 390)
                except Exception as e: bad += 1; print("FAIL by hand", les, i, w, str(e)[:300]); await pg.screenshot(path=f"/tmp/fail-{les}-{i}-{w}.png")
                await pg.click(CUR + ".pc-submit"); await pg.wait_for_timeout(80)
                if await pg.locator(CUR + ".pc-result.is-pass, " + CUR + ".pc-result.is-fail").count() or not await pg.locator(CUR + ".ex-saved").count(): bad += 1; print("FAIL marks during the exam", les, i, w)
                if i in (3, 13): await pg.screenshot(path=f"/tmp/w/exam-{les[-1]}-{i}-{w}.png")
                if i == 10:
                    await pg.wait_for_timeout(900); await pg.reload(); await pg.wait_for_timeout(400)
                await pg.locator(".pc-continue").first.click(); await pg.wait_for_timeout(80)
            await pg.get_by_role("button", name="Finish the exam").click(); await pg.wait_for_timeout(500)
            t = await pg.locator(CUR + "[data-exam-result]").inner_text()
            if "19 of 20" not in t: bad += 1; print("FAIL the marks", les, w, t[:1200])
            if await pg.evaluate(T.WIDE) > 1: bad += 1; print("FAIL too wide", les, w)
            if pg.errs: bad += 1; print("ERR", les, w, pg.errs[:2])
            await pg.screenshot(path=f"/tmp/w/exam-{les[-1]}-result-{w}.png", full_page=True); await c.close()
    print(len(EXAMS) * 2, "whole exams by hand,", bad, "problems"); return bad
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
        if 12 in [int(x) for x in argv[1:] if x.isdigit()] and not ONLY or ONLY == 'exam': bad += await exams(b)
        await b.close()
    print(n, "tasks by hand,", bad, "problems"); return bad
if __name__ == "__main__": sys.exit(1 if asyncio.run(main()) else 0)
