"""Makes the PowerPoint Basic practice files and model answers in files/powerpoint-course/. Run: python3 scripts/make_powerpoint_practice.py 1
Give the section number, so files of older sections are not written again. Needs python-pptx.
Every file uses real PowerPoint features (layouts and their placeholders). python-pptx starts from a 4:3 file, so new_deck() makes it widescreen and gives the
master and the layouts the places, sizes and Aptos fonts of PowerPoint's usual blank presentation."""
import datetime
import sys
from pathlib import Path

from lxml import etree
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN
from pptx.oxml.ns import qn
from pptx.util import Cm, Emu, Pt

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
        lvl = body.find(qn(f"a:lvl{n}pPr"))   # a dot at every level, and the usual indents
        lvl.attrib.update({"marL": str(228600 + 457200 * (n - 1)), "indent": "-228600"})
        lvl.find(qn("a:buChar")).set("char", "\u2022")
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
    for box, words in ((s.placeholders[0], [title]),) + (((s.placeholders[1], lines),) if layout != ONLY else ()) + (((s.placeholders[2], right),) if layout == TWO else ()):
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


def section_3():
    """A talk about baking bread, before and after (the last step of scripts/make_powerpoint_section3.py lists the jobs). The formats are real ones, set on the text."""
    pale, dark = RGBColor(0xBF, 0xBF, 0xBF), RGBColor(0x00, 0x20, 0x60)
    wall = ("To bake a loaf of bread you first have to mix some flour, water, salt and yeast in a big bowl, and after that you need to press and fold the dough "
            "with your hands for ten minutes, and then it is important that you leave it in a warm place for an hour.")
    for name, title, done in (("section-3-practice.pptx", "Bake your own bread (practice)", False), ("section-3-model-answer.pptx", "Bake your own bread (model answer)", True)):
        d = new_deck(title)
        add(d, TITLE, "Bake Your Own Bread", ["By Marta"])
        add(d, CONTENT, "How to make the dough", ["Mix flour, water, salt and yeast", "Press and fold it for ten minutes", "Leave it warm for an hour"] if done else [wall])
        s = add(d, CONTENT, "What you need", ["For the dough", "Flour, water, salt and yeast", "For the kitchen", "A big bowl and a baking tray"])
        for k in (1, 3) if done else ():
            s.placeholders[1].text_frame.paragraphs[k].level = 1
        s = add(d, CONTENT, "In the oven", ["Heat the oven first", "Put the dough on a tray", "Bake it until it is brown", "Let it cool"])
        for p in s.placeholders[1].text_frame.paragraphs:
            if done:
                p.line_spacing = 1.5
            else:
                p.alignment = PP_ALIGN.CENTER
        s = add(d, CONTENT, "Remember", ["Always wear oven gloves" if done else "Allways wear oven gloves", f"Eat it warm, straight {'from' if done else 'form'} the oven", "Share it with a friend"])   # form: a wrong word with no red line
        for p in s.placeholders[1].text_frame.paragraphs:
            for r in p.runs:
                r.font.size, r.font.color.rgb = (Pt(28), dark) if done else (Pt(12), pale)
        save(d, name)


def harbour(d):
    """Gives a new deck our own theme Harbour, variant 2 (THEMES in js/powerpoint-course.js), as a real theme: colours, fonts, background and a blue edge on the master."""
    colours = {"dk1": "12263A", "lt1": "DCEEFB", "dk2": "0B3B66", "lt2": "FFFFFF", "accent1": "1D6FA5", "accent2": "5BB5E8", "accent3": "B7791F", "accent4": "1F6B35", "accent5": "9A3412", "accent6": "6B4EA0", "hlink": "0B4A7A", "folHlink": "6B4EA0"}
    m = d.slide_master
    for part in m.part.rels.values():
        if part.reltype.endswith("/theme"):
            x = etree.fromstring(part.target_part.blob)
            x.set("name", "Harbour")
            for tag, c in colours.items():
                box = x.find(f".//{qn('a:clrScheme')}/{qn('a:' + tag)}")
                for old in list(box):
                    box.remove(old)
                etree.SubElement(box, qn("a:srgbClr"), val=c)
            for tag, font in (("majorFont", "Georgia"), ("minorFont", "Arial")):
                x.find(f".//{qn('a:' + tag)}/{qn('a:latin')}").set("typeface", font)
            part.target_part._blob = etree.tostring(x, xml_declaration=True, encoding="UTF-8", standalone=True)
    m._element.find(qn("p:txStyles")).find(qn("p:titleStyle")).find(qn("a:lvl1pPr")).find(qn("a:defRPr")).find(qn("a:solidFill")).find(qn("a:schemeClr")).set("val", "tx2")
    tree = m.shapes._spTree   # the edge goes behind the boxes. The master has no add_shape(), so it is written as XML
    edge = etree.fromstring(f'<p:sp xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main" xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"><p:nvSpPr><p:cNvPr id="99" name="Edge"/><p:cNvSpPr/><p:nvPr userDrawn="1"/></p:nvSpPr>'
                            f'<p:spPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="{round(W * 0.024)}" cy="{H}"/></a:xfrm><a:prstGeom prst="rect"><a:avLst/></a:prstGeom><a:solidFill><a:schemeClr val="accent1"/></a:solidFill><a:ln><a:noFill/></a:ln></p:spPr>'
                            '<p:txBody><a:bodyPr/><a:lstStyle/><a:p><a:endParaRPr lang="en-GB"/></a:p></p:txBody></p:sp>')
    tree.insert(2, edge)


def section_4():
    """A talk about looking after a bike, before and after (the last step of scripts/make_powerpoint_section4.py lists the jobs)."""
    talk = [(TITLE, "Look After Your Bike", ["By Stefan"]), (CONTENT, "Every week", ["Check the air in the tyres", "Try both brakes", "Look at the lights"]), (CONTENT, "Every month", ["Wash the frame", "Put oil on the chain"]),
            (CONTENT, "Before a long ride", ["Take a pump and some water", "Tell somebody where you are going"]), (CONTENT, "Ask for help", ["We fix bikes on Fridays", "Bring yours to the yard"])]
    d = new_deck("Look after your bike (practice)")
    slides = [add(d, *s) for s in talk]
    looks = {1: (("Comic Sans MS", 40, "FF0000"), ("Times New Roman", 20, "00B050")), 3: (("Impact", 54, "FFC000"), ("Verdana", 16, "BFBFBF"))}   # slides 2 and 4: fonts, sizes and colours set by hand
    for i, boxes in looks.items():
        for shape, (font, size, colour) in zip((slides[i].placeholders[0], slides[i].placeholders[1]), boxes):
            for p in shape.text_frame.paragraphs:
                for r in p.runs:
                    r.font.name, r.font.size, r.font.color.rgb = font, Pt(size), RGBColor.from_string(colour)
    fill = slides[2].background.fill   # slide 3: a background of its own
    fill.solid()
    fill.fore_color.rgb = RGBColor(0xFF, 0xFF, 0x00)
    save(d, "section-4-practice.pptx")
    d = new_deck("Look after your bike (model answer)")
    harbour(d)
    for s in talk:
        add(d, *s)
    save(d, "section-4-model-answer.pptx")


def drawing(name, back=(255, 255, 255)):
    """One of our drawings as a PNG picture, with 300 dots per inch so that PowerPoint knows its size in cm. Needs rsvg-convert and Pillow."""
    import io
    import subprocess
    from PIL import Image
    images = Path(__file__).resolve().parent.parent / "images"
    svg = next(f for f in (images / "word-pics" / f"{name}.svg", images / "powerpoint-pics" / f"{name}.svg") if f.exists())
    wide = round(float(svg.read_text(encoding="utf-8").split('width="')[1].split('"')[0]) / 50 / 2.54 * 300)
    im = Image.open(io.BytesIO(subprocess.run(["rsvg-convert", "-w", str(wide), str(svg)], capture_output=True, check=True).stdout)).convert("RGBA")
    flat = Image.new("RGB", im.size, back)
    flat.paste(im, mask=im)
    out = io.BytesIO()
    flat.save(out, "PNG", dpi=(300, 300))
    out.seek(0)
    return out


def picture(s, name, x, y, w, h=None, crop=0, alt="", box=None):
    """A picture on a slide, in cm. crop: percent hidden at the left. box: the number of the empty content box that it fills, as when you use Insert > Pictures."""
    p = s.shapes.add_picture(drawing(name), Cm(x), Cm(y))
    p.crop_left = crop / 100
    ratio = p.width * (1 - crop / 100) / p.height
    p.width, p.height = Cm(w), Cm(h or w / ratio)
    c = p._element.nvPicPr.cNvPr
    c.set("name", f"Picture {c.get('id')}")
    c.set("descr", alt)
    if box is not None:
        old = next(q for q in s.placeholders if q.placeholder_format.idx == box)._element
        old.getparent().remove(old)
        p._element.nvPicPr.find(qn("p:nvPr")).insert(0, etree.fromstring(f'<p:ph xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main" sz="half" idx="{box}"/>'))


def section_5():
    """A talk about a walk around a lake, before and after (the last step of scripts/make_powerpoint_section5.py lists the jobs), and the boat as a picture file."""
    for name, title, done in (("section-5-practice.pptx", "A walk around the lake (practice)", False), ("section-5-model-answer.pptx", "A walk around the lake (model answer)", True)):
        d = new_deck(title)
        add(d, TITLE, "A Walk Around the Lake", ["By Elif"])
        s = add(d, TWO, "On the water", ["Boats go out at ten", "Children sail for free"])
        if done:
            picture(s, "sailboat", 17.14, 6.32, 14.39, alt="A small boat with a white sail and an orange sail on the lake", box=2)
        s = add(d, TWO, "In the reeds", ["Look for frogs", "Walk slowly and be quiet"])
        picture(s, "frog", *((18.3, 6.6, 12) if done else (17.6, 9, 14, 4)), alt="A green frog sits on a leaf in the water" if done else "", box=2)
        s = add(d, TWO, "On the path", ["Keep your dog close", "Take your rubbish home"])
        picture(s, "dog", *((18.1, 5.6, 12.4, None, 40) if done else (17.14, 7, 14.39)), alt="A brown dog with a blue collar stands on the path" if done else "", box=2)
        s = add(d, CONTENT, "When it gets dark", ["Listen for the owls", "Bring a torch"])
        picture(s, "owl", *((18.5, 6.4, 13) if done else (3, 5.4, 13)), alt="A brown owl sits on a branch at night" if done else "")
        save(d, name)
    (OUT / "boat-picture.png").write_bytes(drawing("sailboat").read())
    print("wrote boat-picture.png")


def drawn(s, kind, x, y, w, h, words="", fill="156082", line="0A3041", ink="FFFFFF", size=18):
    """A real shape or text box, with the places in cm and the colours of the practice slides (PPT_PAINTS in generate.py). fill or line "": none."""
    o = s.shapes.add_textbox(Cm(x), Cm(y), Cm(w), Cm(h)) if kind == "text" else s.shapes.add_shape({"rect": MSO_SHAPE.RECTANGLE, "round": MSO_SHAPE.ROUNDED_RECTANGLE, "right": MSO_SHAPE.RIGHT_ARROW}[kind], Cm(x), Cm(y), Cm(w), Cm(h))
    if kind != "text":
        if fill:
            o.fill.solid()
            o.fill.fore_color.rgb = RGBColor.from_string(fill)
        else:
            o.fill.background()
        if line:
            o.line.color.rgb, o.line.width = RGBColor.from_string(line), Pt(1.5)
        else:
            o.line.fill.background()
        o._element.find(qn("p:style")).find(qn("a:effectRef")).set("idx", "0")   # no shadow
    else:
        o.text_frame.word_wrap = True
    if words:
        o.text_frame.text = words
        o.text_frame.paragraphs[0].alignment = PP_ALIGN.LEFT if kind == "text" else PP_ALIGN.CENTER
        for r in o.text_frame.paragraphs[0].runs:
            r._r.get_or_add_rPr().set("lang", "en-GB")
            r.font.size = Pt(size)
            if ink:
                r.font.color.rgb = RGBColor.from_string(ink)
    return o


def section_6():
    """A talk about a class library, before and after (the last step of scripts/make_powerpoint_section6.py lists the jobs)."""
    for name, title, done in (("section-6-practice.pptx", "Our class library (practice)", False), ("section-6-model-answer.pptx", "Our class library (model answer)", True)):
        d = new_deck(title)
        add(d, TITLE, "Borrow a Good Book", ["By Class 6"])
        s = add(d, CONTENT, "Our class library" if done else "", ["Eighty books to choose from", "Open every lunch break", "Free for everyone"])
        if not done:
            drawn(s, "text", 2.6, 1.8, 16, 1.7, "Our class library", ink="", size=36)
        s = add(d, ONLY, "Where to find us", [])
        drawn(s, "round", 8, 7, 18, 6, "Room 9, next to the stairs", fill="FFFF00", ink="000000" if done else "FFFFFF", size=32)
        s = add(d, ONLY, "Book of the month", [])
        cover = dict(fill="DBEAFE", line="")
        if done:
            drawn(s, "rect", 7.5, 5.2, 19, 12.4, **cover)
        picture(s, "owl", 10.5, 5.9, 13, alt="A brown owl sits on a branch at night")
        drawn(s, "text", 10.5, 15.4, 13, 1.4, "Owls of the Forest", ink="000000", size=28)
        if not done:
            drawn(s, "rect", 7.5, 5.2, 19, 12.4, **cover)
        s = add(d, ONLY, "How to borrow a book", [])
        blue, orange = dict(fill="002060"), dict(fill="FFC000", line="")
        steps = ["Choose a book", "Write down your name", "Read it", "Bring it back"][:4 if done else 3]
        parts, gap = [], (30.27 - 4 * 5.8 - 3 * 1.8) / 6
        for k, words in enumerate(steps):
            x = 1.8 + k * (7.6 + 2 * gap) if done else (1.8, 10.6, 18.4)[k]
            parts.append(drawn(s, "round", x, 8 if done else (7, 9, 7.6)[k], 5.8, 3.8, words, **{**blue, **({"fill": "14532D"} if k == 3 else {})}))
            if k < len(steps) - 1:
                parts.append(drawn(s, "right", x + 5.8 + gap, 9.15 if done else (9.6, 8.2)[k], 1.8, 1.5, **orange))
        if done:
            s.shapes.add_group_shape(parts)
        save(d, name)


def fill_box(s, idx, frame):
    """A table or chart goes into the empty content box number idx, as when you use the picture in the box: the box itself is gone, and the new object is its placeholder."""
    old = next(q for q in s.placeholders if q.placeholder_format.idx == idx)._element
    old.getparent().remove(old)
    frame._element.find(qn("p:nvGraphicFramePr")).find(qn("p:nvPr")).insert(0, etree.fromstring(f'<p:ph xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main" idx="{idx}"/>'))
    return frame


def grid7(s, rows, size, head=True, right=(), x=2.33, w=29.21, h=1.3):
    """A real table (Medium Style 2 - Accent 1). right: the columns, from 0, with their words on the right."""
    f = s.shapes.add_table(len(rows), len(rows[0]), Cm(x), Cm(5.07), Cm(w), Cm(h * len(rows)))
    f.table.first_row = head
    for r, row in enumerate(rows):
        for c, words in enumerate(row):
            p = f.table.cell(r, c).text_frame.paragraphs[0]
            p.text = words
            p.alignment = PP_ALIGN.RIGHT if c in right else PP_ALIGN.LEFT
            for run in p.runs:
                run._r.get_or_add_rPr().set("lang", "en-GB")
                run.font.size = Pt(size)
    return f


def chart7(s, kind, rows, title=None, percent=False, alt="", legend=True):
    """A real chart with its own small workbook. rows: the first one has "" and the names of the series. No title: PowerPoint shows its own (the name of one series, or Chart Title)."""
    from pptx.chart.data import CategoryChartData
    from pptx.enum.chart import XL_CHART_TYPE, XL_LABEL_POSITION, XL_LEGEND_POSITION
    data = CategoryChartData()
    data.categories = [r[0] for r in rows[1:]]
    for k, name in enumerate(rows[0][1:], 1):
        data.add_series(name, [r[k] for r in rows[1:]])
    f = s.shapes.add_chart(XL_CHART_TYPE.PIE if kind == "pie" else XL_CHART_TYPE.COLUMN_CLUSTERED, Cm(2.33), Cm(5.07), Cm(29.21), Cm(12.09), data)
    c = f.chart
    c.font.size = Pt(18)
    c.has_legend = legend
    if legend:
        c.legend.position, c.legend.include_in_layout = XL_LEGEND_POSITION.BOTTOM, False
    c.has_title = True
    if title:
        c.chart_title.text_frame.text = title
        c.chart_title.text_frame.paragraphs[0].runs[0].font.size = Pt(24)
    if percent:
        p = c.plots[0]
        p.has_data_labels = True
        p.data_labels.show_percentage, p.data_labels.show_value, p.data_labels.number_format, p.data_labels.number_format_is_linked, p.data_labels.position = True, False, "0%", False, XL_LABEL_POSITION.OUTSIDE_END
    if kind != "pie":
        c.value_axis.minimum_scale = 0
    f._element.find(qn("p:nvGraphicFramePr")).find(qn("p:cNvPr")).set("descr", alt)
    return f


def section_7():
    """A talk about a recycling week, before and after (the last step of scripts/make_powerpoint_section7.py lists the jobs). The numbers are made up."""
    for name, title, done in (("section-7-practice.pptx", "Recycling week (practice)", False), ("section-7-model-answer.pptx", "Recycling week (model answer)", True)):
        d = new_deck(title)
        add(d, TITLE, "Our Recycling Week", ["By the Green Team"])
        if done:
            s = add(d, CONTENT, "What to bring", [])
            fill_box(s, 1, grid7(s, [("Day", "What to bring", "Where"), ("Monday", "Paper", "Main hall"), ("Wednesday", "Glass jars", "Kitchen door"), ("Friday", "Old batteries", "Room 5")], 20))
        else:
            add(d, CONTENT, "What to bring", ["On Monday bring paper to the main hall", "On Wednesday bring glass jars to the kitchen door", "On Friday bring old batteries to Room 5"])
        s = add(d, ONLY, "Things made from waste", [])
        grid7(s, [("Thing", "Price"), ("Notebook", "$2"), ("Bird feeder", "$6"), ("Patchwork blanket", "$25")], 20 if done else 11, done, (1,) if done else (), h=1.3 if done else 0.8)
        s = add(d, ONLY, "Who collected the most paper?", [])
        rows = [("", "Bags"), ("Class 5", 12), ("Class 6", 19), ("Class 7", 15)]
        if done:
            chart7(s, "column", rows, "Bags of paper from each class", alt="Column chart: Class 6 collected the most bags of paper", legend=False)
        else:
            chart7(s, "column", [r + x for r, x in zip(rows, (("Series 2", "Series 3"), (2.4, 2), (4.4, 2), (1.8, 3)))] + [("Category 4", 4.5, 2.8, 5)])
        s = add(d, ONLY, "Look in the bin", [])
        rows = [("", "Kilograms"), ("Food", 25), ("Paper", 15), ("Plastic", 10)]
        if done:
            chart7(s, "pie", rows, "What was in our bins?", True, "Pie chart: half of the waste was food")
        else:
            chart7(s, "column", rows)
        save(d, name)


P14 = "http://schemas.microsoft.com/office/powerpoint/2010/main"
NSP = 'xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main" xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"'


def transition(s, kind, seconds, to=""):
    """The transition of a slide, as PowerPoint writes it: with p14:dur for its exact Duration, and a plain one for older programs."""
    side = {"left": "r", "right": "l", "top": "d", "bottom": "u"}.get(to, "")   # the file says where the movement goes to. PowerPoint's button says where it comes from
    move = {"fade": "<p:fade/>", "push": f'<p:push dir="{side}"/>', "wipe": f'<p:wipe dir="{side}"/>', "checker": '<p:checker dir="horz"/>'}[kind]
    speed = "fast" if seconds <= 0.5 else "med" if seconds <= 0.75 else "slow"
    x = (f'<mc:AlternateContent xmlns:mc="http://schemas.openxmlformats.org/markup-compatibility/2006" {NSP}><mc:Choice xmlns:p14="{P14}" Requires="p14"><p:transition spd="{speed}" p14:dur="{round(seconds * 1000)}">{move}</p:transition></mc:Choice>'
         f'<mc:Fallback><p:transition spd="{speed}">{move}</p:transition></mc:Fallback></mc:AlternateContent>')
    el = s._element
    after = el.find(qn("p:clrMapOvr"))
    (after if after is not None else el.find(qn("p:cSld"))).addnext(etree.fromstring(x))


def animate(s, *moves):
    """The animations of a slide, all On Click, in order. Each one: (shape, "appear", "fade" or "fly", by). by: True for By Paragraph. Fly In comes from the bottom."""
    ids, clicks, builds = [2], [], []

    def nid():
        ids[0] += 1
        return ids[0]

    for shape, kind, by in moves:
        sid, paras = shape.shape_id, range(len(shape.text_frame.paragraphs)) if by else [None]
        for n in paras:
            what = f'<p:tgtEl><p:spTgt spid="{sid}">' + ("" if n is None else f'<p:txEl><p:pRg st="{n}" end="{n}"/></p:txEl>') + "</p:spTgt></p:tgtEl>"
            a, b, c, d = nid(), nid(), nid(), nid()
            inside = f'<p:set><p:cBhvr><p:cTn id="{d}" dur="1" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst></p:cTn>{what}<p:attrNameLst><p:attrName>style.visibility</p:attrName></p:attrNameLst></p:cBhvr><p:to><p:strVal val="visible"/></p:to></p:set>'
            if kind == "fade":
                inside += f'<p:animEffect transition="in" filter="fade"><p:cBhvr><p:cTn id="{nid()}" dur="500"/>{what}</p:cBhvr></p:animEffect>'
            if kind == "fly":
                for attr, frm, to in (("ppt_x", "#ppt_x", "#ppt_x"), ("ppt_y", "1+#ppt_h/2", "#ppt_y")):
                    inside += (f'<p:anim calcmode="lin" valueType="num"><p:cBhvr additive="base"><p:cTn id="{nid()}" dur="500" fill="hold"/>{what}<p:attrNameLst><p:attrName>{attr}</p:attrName></p:attrNameLst></p:cBhvr>'
                               f'<p:tavLst><p:tav tm="0"><p:val><p:strVal val="{frm}"/></p:val></p:tav><p:tav tm="100000"><p:val><p:strVal val="{to}"/></p:val></p:tav></p:tavLst></p:anim>')
            preset, sub = {"appear": (1, 0), "fade": (10, 0), "fly": (2, 4)}[kind]
            clicks.append(f'<p:par><p:cTn id="{a}" fill="hold"><p:stCondLst><p:cond delay="indefinite"/></p:stCondLst><p:childTnLst><p:par><p:cTn id="{b}" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst>'
                          f'<p:par><p:cTn id="{c}" presetID="{preset}" presetClass="entr" presetSubtype="{sub}" fill="hold" {"grpId='0' " if shape.has_text_frame else ""}nodeType="clickEffect"><p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst>{inside}</p:childTnLst></p:cTn></p:par>'
                          '</p:childTnLst></p:cTn></p:par></p:childTnLst></p:cTn></p:par>')
        builds.append(f'<p:bldP spid="{sid}" grpId="0"{" build='p'" if by else ""}/>')
    x = (f'<p:timing {NSP}><p:tnLst><p:par><p:cTn id="1" dur="indefinite" restart="never" nodeType="tmRoot"><p:childTnLst><p:seq concurrent="1" nextAc="seek"><p:cTn id="2" dur="indefinite" nodeType="mainSeq"><p:childTnLst>{"".join(clicks)}</p:childTnLst></p:cTn>'
         '<p:prevCondLst><p:cond evt="onPrev" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:prevCondLst><p:nextCondLst><p:cond evt="onNext" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:nextCondLst></p:seq></p:childTnLst></p:cTn></p:par></p:tnLst>'
         f'<p:bldLst>{"".join(builds)}</p:bldLst></p:timing>')
    s._element.append(etree.fromstring(x))   # p:timing comes after the transition


def section_8():
    """A quiz night in a library, before and after (the last step of scripts/make_powerpoint_section8.py lists the jobs). Real transitions and animations."""
    for name, title, done in (("section-8-practice.pptx", "Library quiz night (practice)", False), ("section-8-model-answer.pptx", "Library quiz night (model answer)", True)):
        d = new_deck(title)

        def answer(s, words):   # a text box, as from Insert > Text Box
            b = s.shapes.add_textbox(Cm(2.33), Cm(13.5), Cm(24), Cm(1.8))
            b.text_frame.text = "Answer: " + words
            r = b.text_frame.paragraphs[0].runs[0]
            r.font.size, r.font.bold = Pt(32), True
            r._r.get_or_add_rPr().set("lang", "en-GB")
            return b

        s1 = add(d, TITLE, "Library Quiz Night", ["Books, words and numbers"])
        s2 = add(d, CONTENT, "How many days are in a leap year?", ["364", "365", "366"])
        a2 = answer(s2, "366")
        s3 = add(d, CONTENT, "How many legs does a spider have?", ["Six", "Eight", "Ten"])
        a3 = answer(s3, "eight")
        s4 = add(d, CONTENT, "The rules", ["Work in teams of four", "Write your answers on paper", "No phones, please"])
        for s, busy in ((s1, ("wipe", 1, "right")), (s2, ("checker", 2.5)), (s3, ("push", 5, "left")), (s4, ("fade", 3))):
            transition(s, *(("fade", 0.7) if done else busy))
        box = lambda s: s.placeholders[1]
        if done:
            animate(s2, (a2, "fade", False))
            animate(s3, (box(s3), "fade", False), (a3, "fade", False))
            animate(s4, (box(s4), "fade", True))
        else:
            animate(s3, (a3, "fade", False), (box(s3), "fade", False))
            animate(s4, (s4.shapes.title, "fly", False), (box(s4), "fade", False))
        save(d, name)


def foot9(s, words=""):
    """The footer and the slide number of a slide, as Insert > Header & Footer makes them: copies of the boxes of the layout. The number is a real field, so PowerPoint changes it when the slide moves."""
    for ph in s.slide_layout.placeholders:
        kind = ph._element.find(".//" + qn("p:ph")).get("type")
        if kind not in ("sldNum", "ftr") or kind == "ftr" and not words:
            continue
        n = max(x.shape_id for x in s.shapes) + 1
        inside = (f'<a:fld id="{{B6F15528-21DE-4FAA-801E-634DDDAF4B2B}}" type="slidenum"><a:rPr lang="en-GB"/><a:t>{s.part.package.presentation_part.presentation.slides.index(s) + 1}</a:t></a:fld>' if kind == "sldNum"
                  else f'<a:r><a:rPr lang="en-GB"/><a:t>{words}</a:t></a:r>')
        s.shapes._spTree.append(etree.fromstring(
            f'<p:sp {NSP}><p:nvSpPr><p:cNvPr id="{n}" name="{"Slide Number" if kind == "sldNum" else "Footer"} Placeholder {n - 1}"/><p:cNvSpPr><a:spLocks noGrp="1"/></p:cNvSpPr><p:nvPr><p:ph type="{kind}" sz="quarter" idx="{ph.placeholder_format.idx}"/></p:nvPr></p:nvSpPr>'
            f'<p:spPr/><p:txBody><a:bodyPr/><a:lstStyle/><a:p>{inside}</a:p></p:txBody></p:sp>'))


def section_9():
    """An open day at a lighthouse, before and after (the last step of scripts/make_powerpoint_section9.py lists the jobs). Real notes, slide numbers and footers."""
    for name, title, done in (("section-9-practice.pptx", "Lighthouse Open Day (practice)", False), ("section-9-model-answer.pptx", "Lighthouse Open Day (model answer)", True)):
        d = new_deck(title)

        def say(s, *cues):   # speaker notes
            s.notes_slide.notes_text_frame.text = "\n".join(cues)

        s1 = add(d, TITLE, "Lighthouse Open Day", ["Come and see the light"])
        s2 = add(d, CONTENT, "When to come", ["Saturday, ten to four", "Bring a warm coat"])
        s3 = add(d, CONTENT, "What you can see" if done else "", ["The big lamp", "The keeper\u2019s old room"])
        label = lambda: drawn(s3, "text", 21.6, 15.2, 9, 1.3, "Our lighthouse", ink="", size=24)
        if not done:
            label()   # it is read before the picture
        picture(s3, "lighthouse", 22, 5.6, 7, alt="A white lighthouse with red stripes on a rock by the sea" if done else "")
        if done:
            label()
        s4 = add(d, CONTENT, "Climb to the top", ["There are ninety steps", "Wear " + ("comfortable" if done else "confortable") + " shoes"])
        s5 = add(d, CONTENT, "Come and help", ["We need ten helpers", "Write your name on the list"])
        say(s5, "Hold up the list.", "Thank them. Ask for questions.")
        if done:
            say(s2, "Say the day two times.", "It is windy up there!")
            say(s3, "Ask: who has been inside a lighthouse?")
            say(s4, "Story: my first climb", "Say it slowly: ninety steps")
            for s in (s2, s3, s4, s5):
                foot9(s, "Lighthouse Open Day")
        save(d, name)


def meadow(d):
    """Gives a new deck our own theme Meadow, variant 2, in the same way as harbour(): colours, fonts, background and a green edge, here at the top of the master, because the footer is at the bottom."""
    colours = {"dk1": "1B2E1B", "lt1": "E6F4E1", "dk2": "1C5A2C", "lt2": "FFFFFF", "accent1": "1F6B35", "accent2": "439E50", "accent3": "B7791F", "accent4": "0B4A7A", "accent5": "9A3412", "accent6": "6B4EA0", "hlink": "0B4A7A", "folHlink": "6B4EA0"}
    m = d.slide_master
    for part in m.part.rels.values():
        if part.reltype.endswith("/theme"):
            x = etree.fromstring(part.target_part.blob)
            x.set("name", "Meadow")
            for tag, c in colours.items():
                box = x.find(f".//{qn('a:clrScheme')}/{qn('a:' + tag)}")
                for old in list(box):
                    box.remove(old)
                etree.SubElement(box, qn("a:srgbClr"), val=c)
            for tag, font in (("majorFont", "Verdana"), ("minorFont", "Calibri")):
                x.find(f".//{qn('a:' + tag)}/{qn('a:latin')}").set("typeface", font)
            part.target_part._blob = etree.tostring(x, xml_declaration=True, encoding="UTF-8", standalone=True)
    m._element.find(qn("p:txStyles")).find(qn("p:titleStyle")).find(qn("a:lvl1pPr")).find(qn("a:defRPr")).find(qn("a:solidFill")).find(qn("a:schemeClr")).set("val", "tx2")
    m.shapes._spTree.insert(2, etree.fromstring(f'<p:sp {NSP}><p:nvSpPr><p:cNvPr id="99" name="Edge"/><p:cNvSpPr/><p:nvPr userDrawn="1"/></p:nvSpPr>'
                                                f'<p:spPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="{W}" cy="{round(H * 0.04)}"/></a:xfrm><a:prstGeom prst="rect"><a:avLst/></a:prstGeom><a:solidFill><a:schemeClr val="accent2"/></a:solidFill><a:ln><a:noFill/></a:ln></p:spPr>'
                                                '<p:txBody><a:bodyPr/><a:lstStyle/><a:p><a:endParaRPr lang="en-GB"/></a:p></p:txBody></p:sp>'))


def section_10():
    """A dog walking group, before and after (the step Now try it in PowerPoint of scripts/make_powerpoint_section10.py lists the jobs), and the dog as a picture file. The group and its numbers are made up."""
    rows = [("", "Dogs"), ("Monday", 6), ("Wednesday", 9), ("Saturday", 14)]
    for name, title, done in (("section-10-practice.pptx", "Join our dog walking group (practice)", False), ("section-10-model-answer.pptx", "Join our dog walking group (model answer)", True)):
        d = new_deck(title)
        if done:
            meadow(d)
        s1 = add(d, TITLE, "Join Our Dog Walking Group", ["Hill Street"])
        s2 = add(d, TWO, "Who are we?", ["Neighbours who like dogs", "Every dog is welcome"])
        if done:
            picture(s2, "dog", 18.1, 5.6, 12.4, None, 40, alt="A brown dog with a blue collar stands on a path", box=2)
        s3 = add(d, ONLY, "What do we do?", [])
        words, parts = ["Meet", "Walk", "Play", "Go home"][:4 if done else 3], []
        for k, w in enumerate(words):   # as in section_6(): the finished row is straight, with equal gaps
            parts.append(drawn(s3, "round", 1.8 + k * 8.26 if done else (1.8, 10.6, 18.4)[k], 8 if done else (7, 9, 7.6)[k], 5.8, 3.8, w, fill="14532D", size=24))
            if k < len(words) - 1:
                parts.append(drawn(s3, "right", 7.93 + k * 8.26 if done else (8.2, 16.5)[k], 9.15 if done else (9.6, 8.2)[k], 1.8, 1.5, fill="FFC000", line=""))
        if done:
            s3.shapes.add_group_shape(parts)
        s4 = add(d, CONTENT, "How many dogs come?", [])
        if done:
            fill_box(s4, 1, chart7(s4, "column", rows, "Dogs on each walk", alt="Column chart: most dogs come on Saturday", legend=False))
        else:
            fill_box(s4, 1, grid7(s4, [("Day", "Dogs"), *[(a, str(b)) for a, b in rows[1:]]], 24, right=(1,)))
        s5 = add(d, CONTENT, "When do we walk?", ["Monday and Wednesday at five", "Saturday at ten"])
        s6 = add(d, CONTENT, "Come on Saturday!", ["Meet us at the " + ("bridge" if done else "brigde"), "Bring your dog and a lead"])
        if done:
            for s, cues in ((s2, ["Ask: who has a dog?", "Tell them: you can come without a dog too"]), (s3, ["Story: the day of the big puddle"]), (s4, ["Source: our own count, last week", "Most dogs come on Saturday"]), (s5, ["Say the days slowly"]), (s6, ["Hold up a lead", "Thank them. Ask for questions."])):
                s.notes_slide.notes_text_frame.text = "\n".join(cues)
                foot9(s, "Dog Walking Group")
            for s in (s1, s2, s3, s4, s5, s6):
                transition(s, "fade", 0.7)
        save(d, name)
    (OUT / "dog-picture.png").write_bytes(drawing("dog").read())
    print("wrote dog-picture.png")


def save(d, name):
    d.save(OUT / name)
    print("wrote", name)


if __name__ == "__main__":
    for n in sys.argv[1:] or ["1"]:
        globals()[f"section_{n}"]()
