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
         "first": (1524000, 1122363, 9144000, 2387600), "subtitle": (1524000, 3602038, 9144000, 1655762)}
TITLE, CONTENT = 0, 1      # Title Slide, and Title and Content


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


def add(d, layout, title, lines):
    """One slide. An empty box stays a real empty placeholder ("Click to add title")."""
    s = d.slides.add_slide(d.slide_layouts[layout])
    for box, words in ((s.placeholders[0], [title]), (s.placeholders[1], lines)):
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


def save(d, name):
    d.save(OUT / name)
    print("wrote", name)


if __name__ == "__main__":
    for n in sys.argv[1:] or ["1"]:
        globals()[f"section_{n}"]()
