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
           ("your-own-color-set", 5, ["c:thcolors", "b:Edit GR", "f:a1=#1F4E79", "B:Save"]), ("your-own-color-set", 6, ["c:thcolors", "b:Customize", "f:d2=#1B365D", "f:a1=1f4e79", "f:a2=#B45309", "f:a3=#2E7D32", "f:name=GR Colors", "B:Save"]),
           ("your-own-font-set", 5, ["c:thfonts", "b:Edit GR", "f:h=georgia", "f:b=verdana", "B:OK"]), ("your-own-font-set", 6, ["c:thfonts", "b:Customize", "f:h=arial", "f:b=calibri", "f:name=GR Notice", "B:OK"]),
           ("save-a-theme", 5, [*thm("fonts", "GR Fonts"), "c:themes", "b:Save Current", "f:name=GR Theme", "B:OK"]), ("save-a-theme", 6, ["c:themes", "b:Browse", "B:Open", *thm("fonts", "Arial"), "c:themes", "b:Save Current", "f:name=GR Summer", "B:OK"]),
           ("style-sets", 5, ["p:3", *sty("Heading 1"), "c:ssets", "B:Basic (Simple)"]), ("style-sets", 6, [*thm("colors", "GR Colors"), "c:ssets", "B:Shaded", "c:ssets", "b:Save as a New", "f:name=GR Report", "B:OK"]),
           ("attach-the-company-template", 5, ["c:attach", "x:auto", "B:OK"]), ("attach-the-company-template", 6, ["c:attach", "f:file=company.dotx", "x:auto", "B:OK", "c:themes", "b:Browse", "B:Open"]),
           ("section-5-quiz-and-project", 6, ["c:thcolors", "b:Customize", "f:d2=#3B2A1E", "f:a1=#7A3E1D", "f:a2=#4A6B3A", "f:a3=#8A4B14", "f:name=Ironbark Colors", "B:Save", "c:thfonts", "b:Customize", "f:h=times", "f:b=calibri", "f:name=Ironbark Fonts", "B:OK", "c:themes", "b:Save Current", "f:name=Ironbark", "B:OK", *SW("sel:Prices"), "c:ssets", "B:Basic (Simple)", *save("IRONBARK LOOK")])]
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
