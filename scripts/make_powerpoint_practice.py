"""Makes the PowerPoint Basic practice files and model answers in files/powerpoint-course/. Run: python3 scripts/make_powerpoint_practice.py 1
Give the section number, so files of older sections are not written again. Needs python-pptx.
Every file uses real PowerPoint features (layouts and their placeholders). python-pptx starts from a 4:3 file, so new_deck() makes it widescreen and gives the
master and the layouts the places, sizes and Aptos fonts of PowerPoint's usual blank presentation."""
import datetime
import sys
from pathlib import Path

from lxml import etree
from pptx import Presentation
from pptx.oxml.ns import qn
from pptx.util import Emu, Pt

OUT = Path(__file__).resolve().parent.parent / "files" / "powerpoint-course"
OUT.mkdir(parents=True, exist_ok=True)
W, H = 12192000, 6858000   # 13.333 x 7.5 in
# The places of the boxes in the usual blank presentation, in EMU: left, top, width, height
PLACE = {"title": (838200, 365125, 10515600, 1325563), "body": (838200, 1825625, 10515600, 4351338),
         "left": (838200, 1825625, 5181600, 4351338), "right": (6172200, 1825625, 5181600, 4351338),
         "header": (831850, 1709738, 10515600, 2852737), "under": (831850, 4589463, 10515600, 1500187),
         "first": (1524000, 1122363, 9144000, 2387600), "subtitle": (1524000, 3602038, 9144000, 1655762)}
TITLE, CONTENT, SECTION, TWO, ONLY = 0, 1, 2, 3, 5      # Title Slide, Title and Content, Section Header, Two Content, Title Only


def put(shape, name):
    shape.left, shape.top, shape.width, shape.height = (Emu(v) for v in PLACE[name])


def anchor(shape, where):
    shape.text_frame._txBody.find(qn("a:bodyPr")).set("anchor", where)


def new_deck(title):
    d = Presentation()
    old = d.slide_width
    d.slide_width, d.slide_height = Emu(W), Emu(H)
    m = d.slide_master
    for shapes in [m.shapes] + [x.shapes for x in d.slide_layouts]:   # everything moves with the wider page, then the main boxes get their usual places
        for s in shapes:
            if s._element.find(".//" + qn("a:xfrm")) is not None:
                s.left, s.width = Emu(round(s.left * W / old)), Emu(round(s.width * W / old))
    for s in m.placeholders:
        if s.placeholder_format.type is not None and s.placeholder_format.idx in (0, 1):
            put(s, "title" if s.placeholder_format.idx == 0 else "body")
            anchor(s, "ctr" if s.placeholder_format.idx == 0 else "t")
    for s in d.slide_layouts[TITLE].placeholders:
        if s.placeholder_format.idx in (0, 1):
            put(s, "first" if s.placeholder_format.idx == 0 else "subtitle")
            anchor(s, "b" if s.placeholder_format.idx == 0 else "t")
            lst = s.text_frame._txBody.find(qn("a:lstStyle"))
            size, black = ("6000", False) if s.placeholder_format.idx == 0 else ("2400", True)
            for c in list(lst):
                lst.remove(c)
            p = etree.SubElement(lst, qn("a:lvl1pPr"), algn="ctr", **({"marL": "0", "indent": "0"} if black else {}))
            if black:
                etree.SubElement(p, qn("a:buNone"))
            etree.SubElement(p, qn("a:defRPr"), sz=size)
    for n, places in ((SECTION, {0: "header", 1: "under"}), (TWO, {0: "title", 1: "left", 2: "right"}), (ONLY, {0: "title"})):   # used from Section 2 on
        for s in d.slide_layouts[n].placeholders:
            if s.placeholder_format.idx in places:
                put(s, places[s.placeholder_format.idx])
                if n == SECTION:
                    anchor(s, "b" if s.placeholder_format.idx == 0 else "t")
                    p = s.text_frame._txBody.find(qn("a:lstStyle")).find(qn("a:lvl1pPr"))
                    p.find(qn("a:defRPr")).attrib.update({"sz": "6000", "b": "0", "cap": "none"} if s.placeholder_format.idx == 0 else {"sz": "2400"})
                    if s.placeholder_format.idx == 0:
                        p.set("algn", "l")
                elif s.placeholder_format.idx:   # the usual sizes of the text, from the master
                    lst = s.text_frame._txBody.find(qn("a:lstStyle"))
                    for c in list(lst):
                        lst.remove(c)
    styles = m._element.find(qn("p:txStyles"))
    t = styles.find(qn("p:titleStyle")).find(qn("a:lvl1pPr"))
    t.set("algn", "l")
    t.find(qn("a:defRPr")).set("sz", "4400")
    body = styles.find(qn("p:bodyStyle"))
    for n, size in enumerate(("2800", "2400", "2000", "1800", "1800"), 1):
        body.find(qn(f"a:lvl{n}pPr")).find(qn("a:defRPr")).set("sz", size)
    for part in m.part.rels.values():   # the theme's fonts
        if part.reltype.endswith("/theme"):
            x = etree.fromstring(part.target_part.blob)
            for tag, font in (("majorFont", "Aptos Display"), ("minorFont", "Aptos")):
                x.find(f".//{qn('a:' + tag)}/{qn('a:latin')}").set("typeface", font)
            part.target_part._blob = etree.tostring(x, xml_declaration=True, encoding="UTF-8", standalone=True)
    p = d.core_properties
    p.title, p.author, p.last_modified_by, p.comments, p.language = title, "Compute Lounge", "Compute Lounge", "", "en-GB"
    p.created = p.modified = datetime.datetime(2026, 12, 22)
    return d


def add(d, layout, title, lines, right=()):
    """One slide. An empty box stays a real empty placeholder ("Click to add title")."""
    s = d.slides.add_slide(d.slide_layouts[layout])
    for box, words in ((s.placeholders[0], [title]), (s.placeholders[1], lines)) + (((s.placeholders[2], right),) if layout == TWO else ()):
        if any(words):
            box.text_frame.text = "\n".join(words)
            for para in box.text_frame.paragraphs:
                for r in para.runs:
                    r._r.get_or_add_rPr().set("lang", "en-GB")
    return s


def section_1():
    """The hobby talk from the project (scripts/make_powerpoint_section1.py), before and after."""
    from make_powerpoint_section1 import lessons
    step = next(s for s in lessons()[-1]["steps"] if s.get("project"))
    start = step["deck"]["slides"][0]
    d = new_deck("My hobby (practice)")
    add(d, TITLE, start["title"], [start["subtitle"]])
    save(d, "section-1-practice.pptx")
    d = new_deck("My favourite hobby (model answer)")
    now = []
    for line in step["solution"]:
        if line.startswith("Slide "):
            now.append({"title": "", "lines": [], "first": False})
        elif line.startswith("Title: "):
            now[-1]["title"] = line[7:]
        elif line.startswith("Subtitle: "):
            now[-1]["lines"], now[-1]["first"] = [line[10:]], True
        elif line.startswith("- "):
            now[-1]["lines"].append(line[2:])
    for s in now:
        add(d, TITLE if s["first"] else CONTENT, s["title"], s["lines"])
    save(d, "section-1-model-answer.pptx")


def section_2():
    """A mixed-up talk about starting a book club, before and after (the last step of scripts/make_powerpoint_section2.py lists the jobs)."""
    first = (TITLE, "Start a Book Club", ["By Priya"])
    about = (CONTENT, "What this talk is about", ["Why we want a book club", "How to join"])
    why = (CONTENT, "Why read together?", ["You find new books", "You can talk about the story"])
    kinds = (CONTENT, "Paper books or e-books?", ["Paper books need no battery", "You can lend them to a friend"])
    meet = (CONTENT, "Our first meeting", ["Thursday at four", "In the library"])
    end = (CONTENT, "Remember", ["Bring one book you love", "Everyone can join"])
    for name, title, slides in (("section-2-practice.pptx", "Start a book club (practice)", (why, first, end, meet, about, why, kinds)),
                                ("section-2-model-answer.pptx", "Start a book club (model answer)", (first, about, why, (TWO, *kinds[1:], ["You can carry a hundred at once", "You can make the text bigger"]), meet, end))):
        d = new_deck(title)
        for s in slides:
            add(d, *s)
        save(d, name)


def save(d, name):
    d.save(OUT / name)
    print("wrote", name)


if __name__ == "__main__":
    for n in sys.argv[1:] or ["1"]:
        globals()[f"section_{n}"]()
