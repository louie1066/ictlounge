"""Builds content/word-expert/section-8.json and notes-8.json (Word Expert, Section 8 Sources and Bibliography). Run: python3 scripts/make_word_expert_section8.py
All books, reports, people and web pages are made up (web addresses end in .example), and the first lesson says so.
Checked on 26 Dec 2026 (support.microsoft.com, Add citations in a Word document): Insert Citation > Add New Source, Add New Placeholder; Manage Sources with Master List and Current List, Copy, Delete, Edit, New; a tick for a cited source and a question mark for a placeholder;
Edit Citation with Pages and Suppress Author, Year, Title; Style; Bibliography; Update Citations and Bibliography. Word writes APA 6, not APA 7."""
from word_expert_lib import *

T = {
    "Source": "A book, web page or report that your facts come from.",
    "Citation": "A short note in the text that names the source: (Okoro, 2022).",
    "Bibliography": "The list of all sources at the end of a text.",
    "Edit Citation": "Adds a page number, or leaves out the name or the year.",
    "Suppress": "Leave out. Suppress Author gives (2022).",
    "Placeholder": "A name that keeps the place of a source until you know the details.",
    "Corporate Author": "A company or group as the author, not a person.",
    "Source Manager": "The box with your two lists of sources.",
    "Master List": "All the sources that you typed on this computer.",
    "Current List": "The sources of this document. They go into the bibliography.",
    "Citation style": "The rules for citations and the bibliography, such as APA or MLA.",
    "Static text": "Normal text that Word does not update any more.",
}
REM = {
    1: ["Use other people\u2019s facts, but say where you found them.", "Type a source once. Word writes the citation and the list."],
    2: ["The citation stands before the full stop.", "Page numbers belong in Edit Citation. Do not type them."],
    3: ["Last name, first name. A company is a Corporate Author.", "Correct the source, and all its citations are right."],
    4: ["The bibliography shows the Current List, not the Master List.", "Copy brings an old source into a new document."],
    5: ["Ask which style you need before you start.", "Word writes APA 6. For APA 7, correct the list by hand at the very end."],
}
term = cards(T)
SOW = {"path": "References > Insert Citation > Add New Source", "note": "Choose the <strong>Type of Source</strong> first, because the boxes change. On a Mac, the button is <strong>Citations</strong>."}
CIW = {"path": "References > Insert Citation", "note": "To change it, click the citation, then its small arrow, and choose <strong>Edit Citation</strong>. Our page has a button for this."}
PLW = {"path": "References > Insert Citation > Add New Placeholder", "note": "To fill it in, click the citation, then its small arrow, and choose <strong>Edit Source</strong>. The name cannot have a space."}
MSW = {"path": "References > Manage Sources", "note": "The list on the left is in a file on your computer. If you change computers, use the button <strong>Browse</strong> to open that file."}
BIW = {"path": "References > Bibliography", "note": "Choose the <strong>Style</strong> on the same tab. After changes, click the list and then <strong>Update Citations and Bibliography</strong>. Its small menu also has <strong>Convert bibliography to static text</strong>."}
WARM = {"k": "book", "au": "Okoro, Daniel", "ti": "Warm Flats", "y": "2022", "city": "Leeds", "pub": "Lantern House"}
WIN = {"k": "book", "au": "Lind, Sara; Moss, Tom", "ti": "Windows and Heat", "y": "2019", "city": "Oslo", "pub": "Curlew Books"}
SAVEH = {"k": "web", "corp": "Heat Watch", "ti": "Ten Ways to Save Heat", "site": "Heat Watch", "y": "2024", "url": "https://heatwatch.example/ten"}
TAGS = {"Warm Flats": "Oko22", "Windows and Heat": "Lin19", "Ten Ways to Save Heat": "Hea24"}


def d8(*lines, refs=(), master=(), cst=None, js="", tools=("cite",), jobs=None, **more):
    tag = lambda s: s.get("tag") or TAGS[s["ti"]]   # noqa: E731
    clean = lambda s: {k: v for k, v in s.items() if k != "tag"}   # noqa: E731
    j = {"refs": {tag(s): clean(s) for s in refs}, "master": {tag(s): clean(s) for s in [*master, *(s for s in refs if not s.get("ph"))]}, **({"cst": cst} if cst else {}), **(jobs or {})}
    return text_doc(*lines, tools=tools, jobs=j, js=js or "p=p;", **more)


def NEW(s, tag=None):   # a new source goes into both lists
    return "{const s=%s,t=%s;j.refs={...j.refs,[t]:s};j.master={...j.master,[t]:s};}" % (json.dumps(s), json.dumps(tag) if tag else "X.tagOf(s,{...j.master,...j.refs})")


def CITE(line, words, tag):
    return f"go(X.citeAfter(p,{json.dumps(line)},{json.dumps(words)},{json.dumps(tag)},j));"


RE = "go(X.recite(p,j));"
AS = lambda a, b: f"go(X.reciteAs(p,{json.dumps(a)},{json.dumps(b)},j));"   # noqa: E731
BIB = lambda head="", i="p.length-1": f"go(X.bibHere(p,{i},{json.dumps(head)},j));"   # noqa: E731
SRC = lambda title, label=None, **is_: C("source", label or f"The source {title} is right", "Compare every box with the task. Use Edit Source.", title=title, is_=is_)   # noqa: E731
CITED = lambda label, at, title, **kw: C("cited", label, "Look at the place and at Edit Citation.", at=at, title=title, before=".", **kw)   # noqa: E731
BOK = lambda **kw: C("bib_ok", "The bibliography is there and up to date", "Use Bibliography, or Update Citations and Bibliography.", **kw)   # noqa: E731
TABLE = lambda s: table([[k, s[v]] for k, v in (("Type", "kk"), ("Author", "au"), ("Corporate author", "corp"), ("Title", "ti"), ("Web site", "site"), ("Year", "y"), ("City", "city"), ("Publisher", "pub"), ("URL", "url")) if s.get(v)], [5, 8], head=False)   # noqa: E731


def info(s):
    names = {"book": "Book", "web": "Web site", "report": "Report"}
    bits = [("Type", names[s["k"]]), ("Author", s.get("au")), ("Corporate author", s.get("corp")), ("Title", s["ti"]), ("Name of web site", s.get("site")), ("Year", s.get("y")), ("City", s.get("city")), ("Publisher", s.get("pub")), ("URL", s.get("url"))]
    return "<p>" + "<br>".join(f"{a}: <strong>{b}</strong>" for a, b in bits if b) + "</p>"


def lessons():
    out = []
    A = ["# Heating in our flats", "Old windows lose a lot of heat.", "A warm flat needs dry air."]
    a2 = d8(*A)
    a5 = d8(*A, refs=[{**WARM, "k": "web", "site": "", "url": "", "tag": "Oko22"}], js="delete j.refs.Oko22.city;delete j.refs.Oko22.pub;" + CITE("A warm", "dry air", "Oko22"))
    a6 = d8(*A)
    out.append(lesson("why-we-name-sources", "Why We Name Sources; Add a Source", "Say where your facts come from, and let Word remember the details.",
        intro("Who says that?", "<p>Mr Ng writes: \u201cOld windows lose half of the heat.\u201d The owner of the house asks: \u201cWho says that?\u201d If the report names a <strong>source</strong>, everybody can check it. And it is fair: the idea belongs to somebody.</p><p>All books and web pages in this section are made up.</p>", [term("Source"), term("Citation"), term("Bibliography")], "why-we-name-sources", SOW),
        quiz("When do you need a source?", ["When you use a fact or an idea from somebody else", "Only for books", "Only in school", "When you write your own opinion"], "Your own ideas and things that everybody knows do not need one."),
        learn("Add your first source", ol("Click at the end of the second line, <strong>before</strong> the full stop.", "Click <strong>Insert Citation</strong> &gt; <strong>Add New Source</strong>. Type of Source: <strong>Book</strong>.", "Author: <strong>Okoro, Daniel</strong>. Title: <strong>Warm Flats</strong>. Year: <strong>2022</strong>. City: <strong>Leeds</strong>. Publisher: <strong>Lantern House</strong>.", "Click <strong>OK</strong>. The citation is in the text."), doc=a2, cheat=cheat(("Add New Source", "Type the details of a source"), ("Type of Source", "Book, Web site, Report ...")), remember=REM[1]),
        predict("You cite the same book again on page 5. What must you type?", ["Nothing, you choose it from the menu", "All the details again", "Only the title", "Only the year"], "Word keeps the source. It is in the menu Insert Citation."),
        fill("Complete the sentences.", ["The short note in the text is a [[citation]].", "The list at the end is the [[bibliography]].", "The book itself is the [[source]]."], ["caption", "index"], "One source can have many citations."),
        task("Find the mistake: a book that is a web page", "<p>The source <strong>Warm Flats</strong> has the wrong type, and details are missing. Click in the citation and use <strong>Edit Source</strong>. It is a book:</p>" + info(WARM), a5, "Change the Type of Source first. Then you see the boxes City and Publisher.", [SRC("Warm Flats", **WARM), CITED("The citation is still in the text", "A warm", "Warm Flats")],
             Exp(a5).js(f"j.refs={{Oko22:{json.dumps(WARM)}}};j.master={{...j.refs}};" + RE, "Click in the citation. Click Edit Source. Type of Source: Book. City: Leeds. Publisher: Lantern House. Click OK.")),
        task("Your turn: a web page", "<p>The sentence \u201cA warm flat needs dry air\u201d comes from a web page. Add the source, with the citation before the full stop. The author is a group, so use <strong>Corporate author</strong>.</p>" + info(SAVEH), a6, "Type of Source: Web site. Leave the box Author empty.", [SRC("Ten Ways to Save Heat", **SAVEH), CITED("The citation is before the full stop", "A warm", "Ten Ways to Save Heat")],
             Exp(a6).js(NEW(SAVEH) + CITE("A warm", "dry air", "Hea24"), "Click before the full stop of the last line. Click Insert Citation > Add New Source. Type of Source: Web site. Fill in the boxes from the task. Click OK."))))

    B = ["# Heating in our flats", "Old windows lose a lot of heat.", "Lind and Moss say that thick curtains help at night."]
    b2 = d8(*B, refs=[WARM, WIN])
    b5 = d8(*B, refs=[WARM, WIN], js=CITE("Old windows", "of heat.", "Oko22"))
    b6 = d8(*B, "Dry air feels warmer.", refs=[WARM, WIN, SAVEH])
    out.append(lesson("insert-a-citation-with-a-page-number", "Insert a Citation, with a Page Number", "Show the reader the exact page.",
        intro("300 pages, and one sentence", "<p>\u201c(Okoro, 2022)\u201d names the book. But the book has 300 pages. With the page number, the reader finds the sentence in a minute: <strong>(Okoro, 2022, p. 14)</strong>.</p>", [term("Edit Citation"), term("Suppress")], "citation-with-page", CIW),
        quiz("Your sentence is: \u201cLind and Moss say that ...\u201d. What do you leave out in the citation?", ["The author", "The year", "The page", "The brackets"], "The names are in your sentence already: (2019, p. 7)."),
        learn("Cite and edit", ol("Click before the full stop of the second line. Click <strong>Insert Citation</strong> and choose <strong>Okoro</strong>.", "Click in the citation. Click <strong>Edit Citation</strong>. Pages: <strong>14</strong>. Click <strong>OK</strong>.", "Put a citation of <strong>Lind &amp; Moss</strong> at the end of the last line. Then tick <strong>Suppress Author</strong>."), doc=b2, cheat=cheat(("Pages", "14 gives p. 14, and 14-16 gives pp. 14-16"), ("Suppress Author", "(2019)"), ("Suppress Year", "(Lind & Moss)")), remember=REM[2]),
        predict("You type \u201c, p. 14\u201d into a citation by hand. Then you click Update. What happens?", ["Your words are gone", "They stay", "They go into the source", "Word asks you"], "The citation is a field. Word writes it again."),
        fill("Complete the sentences.", ["The citation stands [[before]] the full stop.", "The page number comes from Edit [[Citation]].", "Leave out the name: [[Suppress]] Author"], ["after", "Source"], "Click in the citation first."),
        task("Find the mistake: behind the full stop", "<p>The citation of Okoro is <strong>behind</strong> the full stop, and the page is missing.</p>" + ol("Delete the citation. Put it before the full stop.", "The page is <strong>14</strong>."), b5, "Select the citation and press Delete. Then click between heat and the full stop.", [CITED("Okoro is before the full stop, with page 14", "Old windows", "Warm Flats", pages="14"), READS("There is only one citation in the line", "Delete the old one.", "Old windows lose a lot of heat (Okoro, 2022, p. 14).", free=True)],
             Exp(b5).js("{const i=at('Old windows');p[i].t='Old windows lose a lot of heat.';delete p[i].m;}" + CITE("Old windows", "of heat", "Oko22"), "Select the citation and press Delete. Click before the full stop. Click Insert Citation > Okoro.").js(AS("Oko22", "Oko22/14"), "Click in the citation. Click Edit Citation. Pages: 14. Click OK.")),
        task("Your turn: three citations", ol("Line 2: <strong>Okoro</strong>, page <strong>31</strong>.", "Line 3: <strong>Lind &amp; Moss</strong>, pages <strong>7-9</strong>. The names are in the sentence, so suppress the author.", "Line 4: <strong>Heat Watch</strong>, no page."), b6, "Insert first, then Edit Citation.", [CITED("Line 2 cites Okoro, page 31", "Old windows", "Warm Flats", pages="31"), CITED("Line 3 cites Lind and Moss, pages 7-9, without the names", "Lind and Moss", "Windows and Heat", pages="7-9", flags="a"), CITED("Line 4 cites Heat Watch", "Dry air", "Ten Ways to Save Heat")],
             Exp(b6).js(CITE("Old windows", "of heat", "Oko22/31"), "Click before the full stop of line 2. Click Insert Citation > Okoro. Click Edit Citation. Pages: 31.").js(CITE("Lind and", "at night", "Lin19/7-9/a"), "Click before the full stop of line 3. Click Insert Citation > Lind & Moss. Click Edit Citation. Pages: 7-9. Tick Author. Click OK.").js(CITE("Dry air", "warmer", "Hea24"), "Click before the full stop of line 4. Click Insert Citation > Heat Watch."))))

    PH = {"ti": "Bins23", "ph": True, "tag": "Bins23"}
    BINS = {"k": "report", "corp": "Harbour Council", "ti": "Bins in May", "y": "2023", "city": "Harbour Town", "pub": "Harbour Council"}
    phs = [{"ph": True, "tag": "Bins23"}]
    c2 = d8("# Bins", "People throw away less in May.", "Glass is heavy.", refs=[WARM])
    c5 = d8("# Heat", "Old windows lose a lot of heat.", "Dry air feels warmer.", refs=[{**WARM, "au": "Daniel, Okoro", "tag": "Oko22"}, {"k": "web", "au": "Heat Watch", "ti": SAVEH["ti"], "site": "Heat Watch", "y": "2024", "url": SAVEH["url"], "tag": "Hea24"}], js=CITE("Old windows", "of heat", "Oko22") + CITE("Dry air", "warmer", "Hea24"))
    c6 = d8("# Bins", "People throw away less in May.", "Glass is one third of the rubbish.", refs=phs, js=CITE("People", "in May", "Bins23"))
    del PH
    out.append(lesson("placeholders-and-mistakes-in-a-source", "Placeholders and Mistakes in a Source", "Keep a place for a source, and repair a wrong one.",
        intro("I read it somewhere", "<p>You write, and you remember a report. But the report is at home. Do not stop: put in a <strong>placeholder</strong>. In the evening you fill in the details, and the citation is right.</p>", [term("Placeholder"), term("Corporate Author")], "placeholder", PLW),
        quiz("The author of a report is \u201cHeat Watch\u201d, a group. Where do you type it?", ["In Corporate Author", "In Author", "In Title", "In City"], "In the box Author, Word thinks that Watch is the last name: (Watch, 2024)."),
        learn("Keep a place", ol("Click before the full stop of line 2. Click <strong>Insert Citation</strong> &gt; <strong>Add New Placeholder</strong>. Name: <strong>Bins23</strong>.", "Click in the placeholder. Click <strong>Edit Source</strong>.", "Type of Source: <strong>Report</strong>. Corporate author: <strong>Harbour Council</strong>. Title: <strong>Bins in May</strong>. Year: <strong>2023</strong>. Click <strong>OK</strong>."), doc=c2, cheat=cheat(("Add New Placeholder", "Keep the place of a source"), ("Edit Source", "Fill in or correct the details")), remember=REM[3]),
        predict("A source has the wrong year. You cited it eight times. How many times must you correct the year?", ["Once, in the source", "Eight times", "Nine times", "You must type a new source"], "All citations come from the source."),
        fill("Complete the sentences.", ["The name of a person: Okoro, [[Daniel]]", "A company goes into [[Corporate]] Author.", "To repair a source: Edit [[Source]]"], ["Citation", "City"], "Two authors: put ; between them."),
        task("Find the mistake: (Daniel, 2022) and (Watch, 2024)", "<p>Two names are wrong. Repair the <strong>sources</strong>, not the text.</p>" + ol("The author of Warm Flats is <strong>Daniel Okoro</strong>. Okoro is the last name.", "The author of the web page is the group <strong>Heat Watch</strong>, not a person."), c5, "Click in a citation and then Edit Source. For the group, empty the box Author and use Corporate author.", [SRC("Warm Flats", "The author of Warm Flats is Okoro, Daniel", au="Okoro, Daniel"), SRC("Ten Ways to Save Heat", "Heat Watch is a corporate author", corp="Heat Watch", au=""), CITED("The citation says Okoro", "Old windows", "Warm Flats"), CITED("The citation says Heat Watch", "Dry air", "Ten Ways to Save Heat")],
             Exp(c5).js("j.refs={...j.refs,Oko22:{...j.refs.Oko22,au:'Okoro, Daniel'}};" + RE, "Click in (Daniel, 2022). Click Edit Source. Author: Okoro, Daniel. Click OK.").js("{const {au,...s}=j.refs.Hea24;j.refs={...j.refs,Hea24:{...s,corp:'Heat Watch'}};}" + RE, "Click in (Watch, 2024). Click Edit Source. Delete the author. Corporate author: Heat Watch. Click OK.")),
        task("Your turn: fill in a placeholder", ol("The placeholder <strong>Bins23</strong> is this source:") + info(BINS) + "<p>2. The last line comes from the same report. Cite it there too, page <strong>4</strong>.</p>", c6, "First Edit Source, then Insert Citation in the last line.", [SRC("Bins in May", **BINS), CITED("The first citation has the details", "People", "Bins in May"), CITED("The last line cites page 4", "Glass", "Bins in May", pages="4")],
             Exp(c6).js(f"j.refs={{Bins23:{json.dumps(BINS)}}};j.master={{...j.refs}};" + RE, "Click in (Bins23). Click Edit Source. Type of Source: Report. Fill in the boxes. Click OK.").js(CITE("Glass", "rubbish", "Bins23/4"), "Click before the full stop of the last line. Click Insert Citation > Harbour Council. Click Edit Citation. Pages: 4. Click OK."))))

    OLD = {"k": "book", "au": "Old, Peter", "ti": "Coal Stoves", "y": "1961", "city": "London", "pub": "Grate and Sons", "tag": "Old61"}
    e2 = d8("# Letter about heating", "Old windows lose a lot of heat.", "", refs=[], master=[WARM, WIN, OLD])
    e5 = d8("# Letter about heating", "Old windows lose a lot of heat.", "Bibliography", "", refs=[WARM, OLD], master=[WIN], js=CITE("Old windows", "of heat", "Oko22") + BIB())
    e6 = d8("# Report", "Old windows lose a lot of heat.", "Dry air feels warmer.", refs=[OLD], master=[WARM, WIN, SAVEH])
    MCOPY = lambda t: f"j.refs={{...j.refs,{t}:j.master.{t}}};"   # noqa: E731
    RDEL = lambda t: f"{{const r={{...j.refs}};delete r.{t};j.refs=r;}}"   # noqa: E731
    out.append(lesson("the-source-manager", "The Source Manager: Master List and Current List", "Use an old source again, and keep the list of a document clean.",
        intro("I typed that book last month", "<p>Word remembers all the sources that you typed on this computer. They are in the <strong>Master List</strong>. A new document starts with an empty <strong>Current List</strong>. In the Source Manager you copy a source from the left to the right.</p>", [term("Source Manager"), term("Master List"), term("Current List")], "source-manager", MSW),
        quiz("Which list goes into the bibliography?", ["The Current List", "The Master List", "Both lists", "Only the sources with a page number"], "Every source in the Current List is there, also one that you never cited."),
        learn("Copy an old source", ol("Click <strong>Insert Citation</strong>. The menu has no source.", "Click <strong>Manage Sources</strong>. Choose <strong>Okoro</strong> on the left. Click <strong>Copy -&gt;</strong>. Click <strong>Close</strong>.", "Click before the full stop of line 2 and cite Okoro.", "Open <strong>Manage Sources</strong> again. What do you see before Okoro?"), doc=e2, cheat=cheat(("Copy ->", "From the Master List to this document"), ("\u2713", "This source has a citation"), ("?", "A placeholder without details")), remember=REM[4]),
        predict("You send the document to Lena. She opens it on her computer. Which list has your sources?", ["Her Current List for this document", "Her Master List", "No list", "Her Normal.dotm"], "The Current List is inside the document."),
        fill("Complete the sentences.", ["All sources on this computer: [[Master]] List", "The sources of this document: [[Current]] List", "From left to right: the button [[Copy]]"], ["Print", "Index"], "Delete works in each list alone."),
        task("Find the mistake: a book that nobody used", "<p>The bibliography has the book <strong>Coal Stoves</strong>. The text does not cite it.</p>" + ol("Delete it from the <strong>Current List</strong>.", "Update the bibliography."), e5, "Choose it on the right side of the Source Manager.", [C("source", "Coal Stoves is not in the Current List", "Choose it in the right list and click Delete.", title="Coal Stoves", gone=True), SRC("Warm Flats", "Warm Flats is still there"), BOK(n=1)],
             Exp(e5).js(RDEL("Old61"), "Click Manage Sources. Choose Coal Stoves in the Current List. Click Delete. Click Close.").js(RE, "Click Update Citations and Bibliography.")),
        task("Your turn: sources for a new report", ol("Copy <strong>Warm Flats</strong> and <strong>Ten Ways to Save Heat</strong> into the Current List.", "Delete <strong>Coal Stoves</strong> from the Current List.", "Cite Okoro in line 2 and Heat Watch in line 3."), e6, "Copy one source, then the next one.", [CITED("Line 2 cites Okoro", "Old windows", "Warm Flats"), CITED("Line 3 cites Heat Watch", "Dry air", "Ten Ways to Save Heat"), C("source", "Coal Stoves is not in the Current List", "Choose it in the right list and click Delete.", title="Coal Stoves", gone=True), C("source", "Windows and Heat is only in the Master List", "Delete it from the Current List.", title="Windows and Heat", gone=True)],
             Exp(e6).js(MCOPY("Oko22") + MCOPY("Hea24") + RDEL("Old61"), "Click Manage Sources. Choose Okoro and click Copy ->. Choose Heat Watch and click Copy ->. Choose Coal Stoves on the right and click Delete. Click Close.").js(CITE("Old windows", "of heat", "Oko22"), "Click before the full stop of line 2. Click Insert Citation > Okoro.").js(CITE("Dry air", "warmer", "Hea24"), "Click before the full stop of line 3. Click Insert Citation > Heat Watch."))))

    TXT = ["# Heating in our flats", "Old windows lose a lot of heat.", "Thick curtains help at night.", ""]
    CT = CITE("Old windows", "of heat", "Oko22/14") + CITE("Thick", "at night", "Lin19")
    f2 = d8(*TXT, refs=[WARM, WIN], js=CT)
    f5 = d8(*TXT, refs=[WARM, WIN], js=CT + BIB("References") + NEW(SAVEH, "Hea24") + "j.refs={...j.refs,Oko22:{...j.refs.Oko22,y:'2023'}};" + "{const i=p.findIndex(q=>q.t.indexOf('Old windows')===0);go(X.recite(p.slice(0,3),j).concat(p.slice(3)));}")
    f6 = d8(*TXT, refs=[WARM, WIN, SAVEH], cst="mla", js=CT)
    out.append(lesson("bibliography-and-the-style-problem", "Bibliography, and the Style Problem (APA)", "Make the list of sources in the right style.",
        intro("Three schools, three styles", "<p>One school wants APA, another wants MLA. The rules are different: the order, the commas, the brackets. You choose the <strong>style</strong>, and Word changes everything. But there is a problem: Word writes the <strong>sixth</strong> edition of APA. Many schools want the <strong>seventh</strong>.</p>", [term("Citation style"), term("Static text")], "bibliography-styles", BIW),
        quiz("Which edition of APA can Word write?", ["The sixth", "The seventh", "The fifth", "All of them"], "We checked this in December 2026. Look at the menu Style: it says Sixth Edition."),
        learn("One click for the list", ol("Click in the last, empty line. Click <strong>Bibliography</strong> &gt; <strong>References</strong>.", "Click <strong>Style</strong> &gt; <strong>MLA</strong>. Look at the citations and at the list.", "Go back to <strong>APA</strong>.", "Click <strong>Bibliography</strong> &gt; <strong>Convert Bibliography to Static Text</strong>. Now you can delete <strong>Leeds:</strong> as APA 7 wants it. Word does not change this list any more."), doc=f2, cheat=cheat(("Style", "APA, MLA and others"), ("Bibliography", "The list of the Current List"), ("Update", "Make the list again"), ("Static text", "For corrections by hand, at the very end")), remember=REM[5]),
        predict("You change the list to static text. Then you add a new source. What happens in the list?", ["Nothing, you must type it", "The source comes by itself", "The list is deleted", "The list is MLA"], "So do this only when everything else is finished."),
        fill("Complete the sentences.", ["The rules for the list are the [[style]].", "Word writes APA, [[sixth]] edition.", "Text that Word does not update: [[static]] text"], ["seventh", "bold"], "Always ask your teacher or your company which style they want."),
        task("Find the mistake: an old list", "<p>Tom added a web page to the sources, and he corrected the year of Warm Flats. The list <strong>References</strong> is still old.</p>", f5, "One click is enough. Do not type in the list.", [BOK(n=3, head="References"), CITED("The citation has the new year", "Old windows", "Warm Flats", pages="14")],
             Exp(f5).js(RE, "Click Update Citations and Bibliography.")),
        task("Your turn: from MLA to APA", ol("Change the style to <strong>APA</strong>.", "Put a list with the heading <strong>References</strong> in the last line."), f6, "Bibliography > References writes the heading too.", [ST("cst", "The style is APA", "Use the menu Style.", is_="apa", says={"mla": "MLA"}), BOK(n=3, head="References"), CITED("The citations are in APA", "Old windows", "Warm Flats", pages="14")],
             Exp(f6).set("Click Style > APA (Sixth Edition).", cst="apa").js(RE).js(BIB("References"), "Click in the last line. Click Bibliography > References."))))

    PEAT = {"k": "book", "au": "Varga, Ilona", "ti": "Peat for Beginners", "y": "2021", "city": "Dublin", "pub": "Curlew Books"}
    MOSS = {"k": "web", "corp": "Bog Watch", "ti": "How Moss Grows", "site": "Bog Watch", "y": "2023", "url": "https://bogwatch.example/moss"}
    FIRE = {"k": "report", "au": "Reed, Amina; Holt, Jan", "ti": "Fires on Dry Peat", "y": "2020", "city": "Galway", "pub": "Moor Office"}
    j_ = d8("# Why we make the bog wet again", "Peat keeps carbon in the ground.", "Moss grows one millimetre a year.", "Reed and Holt show that dry peat burns for weeks.", "", refs=[{"ph": True, "tag": "Moss23"}, {**OLD}], master=[{**FIRE, "au": "Amina, Reed; Holt, Jan", "tag": "Ree20"}], cst="mla", js=CITE("Moss grows", "a year", "Moss23"), save=sv("Briefing"))
    sol = Exp(j_).set("Click Style > APA (Sixth Edition).", cst="apa").js(NEW(PEAT) + CITE("Peat keeps", "the ground", "Var21/12") + RE, "Click before the full stop of line 2. Click Insert Citation > Add New Source. Type of Source: Book. Fill in the boxes. Click OK. Click Edit Citation. Pages: 12.").js(f"j.refs={{...j.refs,Moss23:{json.dumps(MOSS)}}};j.master={{...j.master,Moss23:{json.dumps(MOSS)}}};" + RE, "Click in (Moss23). Click Edit Source. Type of Source: Web site. Fill in the boxes. Click OK.") \
        .js(f"j.master={{...j.master,Ree20:{json.dumps(FIRE)}}};" + MCOPY("Ree20") + f"j.refs={{...j.refs,Ree20:{json.dumps(FIRE)}}};" + RDEL("Old61"), "Click Manage Sources. Choose Fires on Dry Peat in the Master List. Click Copy ->. Choose Coal Stoves in the Current List. Click Delete. Click Close.").js(CITE("Reed and", "for weeks", "Ree20/5/a"), "Click before the full stop of the last sentence. Click Insert Citation > Fires on Dry Peat. Click Edit Source and correct the author: Reed, Amina; Holt, Jan. Click Edit Citation. Pages: 5. Tick Author. Click OK.").js(BIB("References"), "Click in the last line. Click Bibliography > References.").save("PEATLAND BRIEFING", folder="Shared")
    out.append(lesson("section-8-quiz-and-project", "Quiz and Project: Peatland Restoration Briefing", "Six quick questions, then you give a short paper its sources.",
        quiz("Where does the citation stand?", ["Before the full stop", "After the full stop", "In the heading", "In the footer"], "It belongs to the sentence."),
        true_false("The bibliography shows every source in the Master List.", False, "It shows the Current List."),
        quiz("The citation says (Watch, 2023), but the author is the group Bog Watch. What is wrong?", ["The group is in the box Author", "The year is wrong", "The style is MLA", "The page is missing"], "Use Corporate Author for a group or company."),
        true_false("Word 365 can write a bibliography in APA 7.", False, "Word writes APA 6. Correct the list by hand at the end."),
        quiz("How do you add the page 12 to a citation?", ["Edit Citation > Pages", "Type it into the citation", "Edit Source > Year", "Insert > Page Number"], "Words that you type into a citation are lost at the next update."),
        quiz("You do not know the details of a source yet. What do you insert?", ["A placeholder", "A caption", "A bookmark", "A footnote"], "Later, Edit Source fills it in."),
        {**task("Project: a briefing about wet and dry peat", "<p><strong>16 marks.</strong> All the sources are made up.</p>" + ol("The style must be <strong>APA</strong>. (1)", "Line 2, page <strong>12</strong>. A new source: (4)") + info(PEAT) + "<p>3. The placeholder <strong>Moss23</strong> is this web page: (4)</p>" + info(MOSS) + "<p>4. The report <strong>Fires on Dry Peat</strong> is in the Master List. Use it in this document. Its first author is wrong: it must be <strong>Reed, Amina; Holt, Jan</strong>. (2)</p><p>5. Cite it at the end of the last sentence, page <strong>5</strong>. The names are in the sentence. (2)</p><p>6. Nobody uses <strong>Coal Stoves</strong>. Delete it from the Current List. (1)</p><p>7. A list with the heading <strong>References</strong> in the last line. Save as <strong>PEATLAND BRIEFING</strong> in <strong>Shared</strong>. (2)</p>",
             j_, "Do the sources first and the list last.", [ST("cst", "The style is APA", "Use the menu Style.", is_="apa", says={"mla": "MLA"}), SRC("Peat for Beginners", **PEAT), CITED("Line 2 cites Varga, page 12", "Peat keeps", "Peat for Beginners", pages="12"), SRC("How Moss Grows", **MOSS), CITED("The placeholder is a real citation now", "Moss grows", "How Moss Grows"), SRC("Fires on Dry Peat", au="Reed, Amina; Holt, Jan"), CITED("The last sentence cites page 5, without the names", "Reed and", "Fires on Dry Peat", pages="5", flags="a"), C("source", "Coal Stoves is not in the Current List", "Choose it in the right list and click Delete.", title="Coal Stoves", gone=True), BOK(n=3, head="References"), SAVED("PEATLAND BRIEFING", folder="Shared")], sol)},
        learn("What you can do now", "<p>You name your sources, add page numbers, use old sources again and make the list in one click.</p><p>Next: fields and forms. You make forms that people cannot fill in wrongly.</p>", word=tip("a source", "Copy the details exactly, letter by letter. A missing comma in the name or a wrong type of source costs the mark. And read which list the task means: Master or Current."))))
    return out


def notes():
    a = d8("# Heat", "Old windows lose a lot of heat.")
    b = d8("# Heat", "Old windows lose a lot of heat.", refs=[WARM])
    c = d8("# Bins", "People throw away less in May.", refs=[{"ph": True, "tag": "Bins23"}], js=CITE("People", "in May", "Bins23"))
    e = d8("# Heat", "Old windows lose a lot of heat.", master=[WARM])
    f = d8("# Heat", "Old windows lose a lot of heat.", "", refs=[WARM], js=CITE("Old windows", "of heat", "Oko22"))
    BI = {"k": "report", "corp": "Harbour Council", "ti": "Bins in May", "y": "2023", "city": "Harbour Town", "pub": "Harbour Council"}
    return [
        note("why-we-name-sources", "Sources", "<p>Say where your facts come from. In these notes, all sources are made up.</p>", [term("Source"), term("Citation"), term("Bibliography")], ["Click before the full stop.", "Click <strong>Insert Citation &gt; Add New Source</strong>.", "Choose the type and fill in the boxes."], SOW, ["why-we-name-sources"], ("A book", info(WARM), a, ["The citation is in the text at once."]), [("A fact without a source", "Nobody can check it.", "Add a source")], ("Add it", "<p>Add the book from the example to the last line.</p>", a, Exp(a).js(NEW(WARM) + CITE("Old windows", "of heat", "Oko22"), "Insert Citation > Add New Source > Book. Fill in the boxes.")), REM[1]),
        note("insert-a-citation-with-a-page-number", "Page numbers", "<p>(Okoro, 2022, p. 14)</p>", [term("Edit Citation"), term("Suppress")], ["Insert the citation.", "Click in it, then <strong>Edit Citation</strong>.", "Type the page."], CIW, ["citation-with-page"], ("Page 14", "<p>Cite Okoro in the last line, page <strong>14</strong>.</p>", b, ["You type only 14."]), [("Typing p. 14 into the citation", "The update deletes it.", "Edit Citation > Pages")], ("Cite the page", "<p>Do the example.</p>", b, Exp(b).js(CITE("Old windows", "of heat", "Oko22/14"), "Insert Citation > Okoro. Edit Citation > 14.")), REM[2]),
        note("placeholders-and-mistakes-in-a-source", "Placeholders", "<p>Keep the place, and fill in the details later.</p>", [term("Placeholder"), term("Corporate Author")], ["<strong>Add New Placeholder</strong>, with a name without spaces.", "Later, click in it and then <strong>Edit Source</strong>."], PLW, ["placeholder"], ("Bins23", info(BI), c, ["The author is a group."]), [("A group in the box Author", "Word cuts the name.", "Use Corporate Author")], ("Fill it in", "<p>Fill in the placeholder with the details of the example.</p>", c, Exp(c).js(f"j.refs={{Bins23:{json.dumps(BI)}}};j.master={{...j.refs}};" + RE, "Click in (Bins23). Edit Source > Report. Fill in the boxes.")), REM[3]),
        note("the-source-manager", "The Source Manager", "<p>Master List: this computer. Current List: this document.</p>", [term("Source Manager"), term("Master List"), term("Current List")], ["Click <strong>Manage Sources</strong>.", "Choose a source on the left.", "Click <strong>Copy</strong>."], MSW, ["source-manager"], ("An old book", "<p>Copy <strong>Warm Flats</strong> and cite it.</p>", e, ["You do not type it again."]), [("Unused sources in the Current List", "They are in the bibliography.", "Delete them on the right side")], ("Copy and cite", "<p>Do the example.</p>", e, Exp(e).js("j.refs={...j.master};" + CITE("Old windows", "of heat", "Oko22"), "Manage Sources > Okoro > Copy. Insert Citation > Okoro.")), REM[4]),
        note("bibliography-and-the-style-problem", "Bibliography", "<p>All sources of the document, in one style.</p>", [term("Citation style"), term("Static text")], ["Choose the <strong>Style</strong>.", "Click <strong>Bibliography &gt; References</strong>.", "After changes, click <strong>Update</strong>."], BIW, ["bibliography-styles"], ("A list", "<p>Put the list <strong>References</strong> in the last line.</p>", f, ["It is sorted by name."]), [("Correcting the list too early", "The update deletes your corrections.", "Static text, at the very end")], ("Make the list", "<p>Do the example.</p>", f, Exp(f).js(BIB("References"), "Click in the last line. Bibliography > References.")), REM[5]),
    ]


if __name__ == "__main__":
    write_section(8, lessons())
    write_notes(8, "Section 8 Notes: Sources and Bibliography", "Notes for Word Expert Section 8: sources, citations with page numbers, placeholders, the Source Manager and the bibliography, with practice tasks.", notes())
