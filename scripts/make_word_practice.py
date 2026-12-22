"""Makes the Word Basic practice files and model answers in files/word-course/. Run: python3 scripts/make_word_practice.py 1
Give the section number, so files of older sections are not written again. Needs python-docx.
Every file uses real Word features (the Normal style and its spacing), not empty lines or rows of spaces."""
import datetime
import io
import json
import subprocess
import sys
from pathlib import Path
from urllib.parse import unquote

from docx import Document
from docx.oxml.ns import qn
from docx.enum.style import WD_STYLE_TYPE
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK, WD_COLOR_INDEX, WD_TAB_ALIGNMENT, WD_TAB_LEADER
from docx.oxml import OxmlElement, parse_xml
from docx.shared import Cm, Pt, RGBColor

OUT = Path(__file__).resolve().parent.parent / "files" / "word-course"
OUT.mkdir(parents=True, exist_ok=True)


def new_document(title):
    """A blank A4 page with Word's usual look: Aptos 12 pt, a small gap after each paragraph."""
    d = Document()
    n = d.styles["Normal"]
    n.font.name, n.font.size = "Aptos", Pt(12)
    fonts = n.element.get_or_add_rPr().get_or_add_rFonts()
    for a in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
        fonts.set(qn(a), "Aptos")
    n.paragraph_format.space_after, n.paragraph_format.line_spacing = Pt(8), 1.15
    s = d.sections[0]
    s.page_width, s.page_height = Cm(21), Cm(29.7)
    s.left_margin = s.right_margin = s.top_margin = s.bottom_margin = Cm(2.54)
    p = d.core_properties
    p.title, p.author, p.last_modified_by, p.comments, p.language = title, "Compute Lounge", "Compute Lounge", "", "en-GB"
    p.created = p.modified = datetime.datetime(2026, 12, 22)
    return d


def save(d, name):
    d.save(OUT / name)
    print("wrote", name)


def section_1():
    """The thank you note from the project (scripts/make_word_section1.py), before and after."""
    from make_word_section1 import lessons
    step = next(s for s in lessons()[-1]["steps"] if s.get("project"))
    for name, title, paras in (("section-1-practice.docx", "Thank you note (practice)", step["doc"]["paras"]),
                               ("section-1-model-answer.docx", "Thank you note (model answer)", [l for l in step["solution"] if not l.startswith("[")])):
        d = new_document(title)
        for t in paras:
            d.add_paragraph(t)
        save(d, name)


def section_2():
    """The trip letter from the project (scripts/make_word_section2.py), before and after."""
    from make_word_section2 import lessons
    step = next(s for s in lessons()[-1]["steps"] if s.get("project"))
    for name, title, paras in (("section-2-practice.docx", "Trip letter (practice)", step["doc"]["paras"]),
                               ("section-2-model-answer.docx", "Trip letter (model answer)", step["solution"])):
        d = new_document(title)
        for t in paras:
            d.add_paragraph(t)
        save(d, name)


def solved(step):
    """The finished page of a task, with its formats: [{"t", "m"}]. js/word-course.js reads the solution lines, so Word and the page always agree."""
    js = 'const W=require("./js/word-course.js"),s=JSON.parse(require("fs").readFileSync(0));console.log(JSON.stringify([s.doc.paras,W.parseSolution(s.solution,W.startParas(s.doc)).paras].map(l=>W.startParas({paras:l}))))'
    return json.loads(subprocess.run(["node", "-e", js], input=json.dumps(step), text=True, capture_output=True, check=True, cwd=OUT.parent.parent).stdout)


FONTS = {"arial": "Arial", "calibri": "Calibri", "comic": "Comic Sans MS", "georgia": "Georgia", "impact": "Impact", "times": "Times New Roman", "verdana": "Verdana"}
COLOURS = {"darkred": "C00000", "red": "FF0000", "orange": "FFC000", "yellow": "FFFF00", "lightgreen": "92D050", "green": "00B050", "lightblue": "00B0F0", "blue": "0070C0",
           "darkblue": "002060", "purple": "7030A0", "lightgrey": "BFBFBF", "white": "FFFFFF", "teal": "0F4761"}
HIGHLIGHTS = {"yellow": WD_COLOR_INDEX.YELLOW, "brightgreen": WD_COLOR_INDEX.BRIGHT_GREEN, "turquoise": WD_COLOR_INDEX.TURQUOISE, "pink": WD_COLOR_INDEX.PINK}


def add_formatted(d, para):
    """One paragraph with real Word formats, from the looks in js/word-course.js ("b s:16 c:darkblue")."""
    p, at = d.add_paragraph(), 0
    for n, look in para.get("m") or [[len(para["t"]), ""]]:
        r = p.add_run(para["t"][at:at + n])
        at += n
        for w in look.split():
            k, _, v = w.partition(":")
            if k in ("b", "i", "u"):
                setattr(r, {"b": "bold", "i": "italic", "u": "underline"}[k], True)
            elif k == "f":
                r.font.name = FONTS[v]
            elif k == "s":
                r.font.size = Pt(int(v))
            elif k == "c":
                r.font.color.rgb = RGBColor.from_string(COLOURS[v])
            elif k == "h":
                r.font.highlight_color = HIGHLIGHTS[v]
            elif k in ("sup", "sub"):
                setattr(r.font, "superscript" if k == "sup" else "subscript", True)
            else:
                raise ValueError(w)
    return p


def element(tag, parent=None, **attrs):
    e = OxmlElement(tag)
    for k, v in attrs.items():
        e.set(qn("w:" + k), str(v))
    if parent is not None:
        parent.append(e)
    return e


def new_list(d, kind):
    """A real Word list with three levels (bullets, or 1. a. i. as Word's Numbering button makes them). Returns its number for numPr."""
    root = d.part.numbering_part.element
    n = max([int(x.get(qn("w:numId"))) for x in root.findall(qn("w:num"))] + [int(x.get(qn("w:abstractNumId"))) for x in root.findall(qn("w:abstractNum"))]) + 1
    a = element("w:abstractNum", abstractNumId=n)
    element("w:multiLevelType", a, val="hybridMultilevel")
    for k in range(3):
        lvl = element("w:lvl", a, ilvl=k)
        element("w:start", lvl, val=1)
        element("w:numFmt", lvl, val="bullet" if kind == "bullet" else ("decimal", "lowerLetter", "lowerRoman")[k])
        element("w:lvlText", lvl, val="\u2022\u25e6\u25aa"[k] if kind == "bullet" else f"%{k + 1}.")
        element("w:lvlJc", lvl, val="left")
        element("w:ind", element("w:pPr", lvl), left=720 * (k + 1), hanging=360)
    nums = root.findall(qn("w:num"))
    nums[0].addprevious(a) if nums else root.append(a)
    element("w:abstractNumId", element("w:num", root, numId=n), val=n)
    return n


def format_paragraph(d, p, f, num):
    """Real Word paragraph formats, from "f" in js/word-course.js ("al:center sa:12 li:number lv:1"). num: the list this paragraph is in."""
    pf, level = p.paragraph_format, 0
    for w in f.split():
        k, _, v = w.partition(":")
        if k == "al":
            pf.alignment = {"center": WD_ALIGN_PARAGRAPH.CENTER, "right": WD_ALIGN_PARAGRAPH.RIGHT, "justify": WD_ALIGN_PARAGRAPH.JUSTIFY}[v]
        elif k == "ls":
            pf.line_spacing = float(v)
        elif k in ("sb", "sa"):
            setattr(pf, "space_before" if k == "sb" else "space_after", Pt(int(v)))
        elif k == "in":
            pf.left_indent = Cm(1.27 * int(v))
        elif k == "first":
            pf.first_line_indent = Cm(1.27)
        elif k == "ts":
            pf.tab_stops.add_tab_stop(Cm(int(v)))
        elif k == "lv":
            level = int(v)
        elif k != "li":
            raise ValueError(w)
    if num:
        p.style = d.styles["List Paragraph"]   # no gap between items: this style has "Don't add space between paragraphs of the same style"
        np = p._p.get_or_add_pPr().get_or_add_numPr()
        np.get_or_add_ilvl().val, np.get_or_add_numId().val = level, num


def section_3():
    """The club notice from the project (scripts/make_word_section3.py), before and after."""
    from make_word_section3 import lessons
    step = next(s for s in lessons()[-1]["steps"] if s.get("project"))
    for name, title, paras in zip(("section-3-practice.docx", "section-3-model-answer.docx"), ("Club notice (practice)", "Club notice (model answer)"), solved(step)):
        d = new_document(title)
        for p in paras:
            add_formatted(d, p)
        save(d, name)


def section_4():
    """The recipe card from the project (scripts/make_word_section4.py), before and after."""
    from make_word_section4 import lessons
    step = next(s for s in lessons()[-1]["steps"] if s.get("project"))
    for name, title, paras in zip(("section-4-practice.docx", "section-4-model-answer.docx"), ("Recipe card (practice)", "Recipe card (model answer)"), solved(step)):
        d, num, was = new_document(title), 0, ""
        for p in paras:
            f = p.get("f", "")
            kind = next((w[3:] for w in f.split() if w.startswith("li:")), "")
            num = (num if kind == was else new_list(d, kind)) if kind else 0
            was = kind
            format_paragraph(d, add_formatted(d, p), f, num)
        save(d, name)


def set_style(d, name, look, f):
    """Makes one of Word's own styles (Title, Heading 1, Heading 2) look as it does in a new Microsoft 365 document, or as a learner changed it."""
    s = d.styles[name]
    rpr, ppr = s.element.get_or_add_rPr(), s.element.get_or_add_pPr()
    for e in list(rpr):
        rpr.remove(e)
    for tag in ("w:pBdr", "w:spacing", "w:contextualSpacing"):
        for e in ppr.findall(qn(tag)):
            ppr.remove(e)
    fonts = rpr.get_or_add_rFonts()
    for a in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
        fonts.set(qn(a), "Aptos Display")
    for w in look.split():
        k, _, v = w.partition(":")
        if k == "b":
            s.font.bold = True
        elif k == "i":
            s.font.italic = True
        elif k == "s":
            s.font.size = Pt(int(v))
        elif k == "c":
            s.font.color.rgb = RGBColor.from_string(COLOURS[v])
        else:
            raise ValueError(w)
    for w in f.split():
        k, _, v = w.partition(":")
        if k in ("sb", "sa"):
            setattr(s.paragraph_format, "space_before" if k == "sb" else "space_after", Pt(int(v)))
        elif k == "ls":
            s.paragraph_format.line_spacing = float(v)
        else:
            raise ValueError(w)
    s.quick_style, s.hidden, s.unhide_when_used = True, False, False   # shows in the Styles gallery


def section_5():
    """The juggling fact sheet from the project (scripts/make_word_section5.py), before and after, with Word's own Title and Heading styles."""
    from make_word_section5 import lessons
    step = next(s for s in lessons()[-1]["steps"] if s.get("project"))
    js = ('const W=require("./js/word-course.js"),s=JSON.parse(require("fs").readFileSync(0)),a=W.startParas(s.doc),b=W.parseSolution(s.solution,a).paras;'
          'console.log(JSON.stringify([a,b].map(l=>({paras:l.map(p=>({...p,style:W.STYLES[W.styleOf(p)].name})),styles:{...W.STYLES,...Object.fromEntries(Object.entries(l.styles||{}).map(([k,v])=>[k,{...v,name:W.STYLES[k].name}]))}}))))')
    pages = json.loads(subprocess.run(["node", "-e", js], input=json.dumps(step), text=True, capture_output=True, check=True, cwd=OUT.parent.parent).stdout)
    for name, title, pg in zip(("section-5-practice.docx", "section-5-model-answer.docx"), ("Juggling fact sheet (practice)", "Juggling fact sheet (model answer)"), pages):
        d = new_document(title)
        looks = {s["name"]: s["l"] for s in pg["styles"].values()}
        for s in pg["styles"].values():
            if s["name"] != "Normal":
                set_style(d, s["name"], s["l"], s["f"])
        for p in pg["paras"]:
            if p["style"] == "Normal":
                add_formatted(d, p)
            else:
                assert [look for _, look in p["m"]] == [looks[p["style"]]], p   # the look comes from the style only, with nothing added by hand
                d.add_paragraph(p["t"], style=p["style"])
        save(d, name)


def picture_file(name):
    """One of our pictures (scripts/make_word_pics.py) as a PNG, 100 pixels for each cm. Needs rsvg-convert."""
    from make_word_pics import OUT as PICS, SIZES
    return subprocess.run(["rsvg-convert", "-w", str(SIZES[name][0] * 100), str(PICS / f"{name}.svg")], capture_output=True, check=True).stdout


def add_picture(d, p, look, number):
    """A real Word picture from its look in js/word-course.js ("p:kite;4;5.3;right;0,0,0,0;alt"): size, crop, alt text and Wrap Text."""
    name, w, h, wrap, crop, alt = look[2:].split(";")
    w, h, sides = Cm(float(w)), Cm(float(h)), [float(x) for x in crop.split(",")]
    shape = p.add_run().add_picture(io.BytesIO(picture_file(name)), w, h)
    line = shape._inline
    for side in "TBLR":
        line.set("dist" + side, "0")
    line.docPr.set("name", f"Picture {number}")
    line.docPr.set("id", str(number))
    if alt:
        line.docPr.set("descr", unquote(alt))
    if any(sides):
        fill = line.find(".//" + qn("pic:blipFill"))
        src = OxmlElement("a:srcRect")
        for k, v in zip("ltrb", sides):
            if v:
                src.set(k, str(round(v * 1000)))
        fill.find(qn("a:blip")).addnext(src)
    if wrap != "line":   # python-docx makes only pictures In Line with Text, so the same picture goes in an anchor
        ns = ' xmlns:wp="http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing"'
        gap = 0 if wrap == "top" else 114300
        a = parse_xml(f'<wp:anchor{ns} distT="0" distB="0" distL="{gap}" distR="{gap}" simplePos="0" relativeHeight="251658240" behindDoc="0" locked="0" layoutInCell="1" allowOverlap="1"><wp:simplePos x="0" y="0"/>'
                      f'<wp:positionH relativeFrom="margin"><wp:align>{"right" if wrap == "right" else "left"}</wp:align></wp:positionH><wp:positionV relativeFrom="paragraph"><wp:posOffset>0</wp:posOffset></wp:positionV>'
                      f'<wp:extent cx="{w}" cy="{h}"/><wp:effectExtent l="0" t="0" r="0" b="0"/>' + ("<wp:wrapTopAndBottom/>" if wrap == "top" else '<wp:wrapSquare wrapText="bothSides"/>') + "</wp:anchor>")
        for tag in ("wp:docPr", "wp:cNvGraphicFramePr", "a:graphic"):
            a.append(line.find(qn(tag)))
        line.getparent().replace(line, a)


def section_6():
    """The kite story from the project (scripts/make_word_section6.py), before and after, with real pictures and a real caption."""
    from make_word_section6 import lessons
    step = next(s for s in lessons()[-1]["steps"] if s.get("project"))
    for name, title, paras in zip(("section-6-practice.docx", "section-6-model-answer.docx"), ("Kite day story (practice)", "Kite day story (model answer)"), solved(step)):
        d, number = new_document(title), 0
        set_style(d, "Heading 1", "s:20 c:teal", "sb:18 sa:4")
        set_style(d, "Caption", "i s:9 c:darkblue", "ls:1 sa:10")
        for para in paras:
            style = next((w[3:] for w in para.get("f", "").split() if w.startswith("st:")), "")
            p, at = d.add_paragraph(style={"": "Normal", "h1": "Heading 1", "caption": "Caption"}[style]), 0
            for n, look in para.get("m") or [[len(para["t"]), ""]]:
                bit = para["t"][at:at + n]
                at += n
                if look.startswith("p:"):
                    number += 1
                    add_picture(d, p, look, number)
                elif style == "caption":   # the number is a field, so Word can count again
                    word, num, rest = bit.split(" ", 2)
                    p.add_run(word + " ")
                    f = element("w:fldSimple", p._p, instr=" SEQ Figure \\* ARABIC ")
                    element("w:t", element("w:r", f)).text = num
                    p.add_run(" " + rest)
                else:
                    assert style or not look, para
                    p.add_run(bit)
        save(d, name)
    (OUT / "kite-picture.png").write_bytes(picture_file("kite"))
    print("wrote kite-picture.png")


SHADES = {"lightgrey": "D9D9D9", "lightblue": "D6E6F5", "lightgreen": "E2F0D9", "lightyellow": "FFF2CC", "lightorange": "FBE4D5", "green": "00B050", "blue": "0070C0", "darkblue": "002060", "black": "000000"}


def add_table(d, cells):
    """A real Word table (style Table Grid) from its cells in js/word-course.js ("c": see readCell there): widths, Header Row, shading and merged cells."""
    place = [[int(x) for x in p["c"].split(";")[0].split(",")] for p in cells]
    head, widths = cells[0]["c"].split(";")[3:]
    widths = [float(w) for w in widths.split(",")]
    t = d.add_table(rows=max(r + rs for r, c, rs, cs in place), cols=len(widths))
    t.style, t.autofit = "Table Grid", False
    pr = t._tbl.tblPr
    look = pr.find(qn("w:tblLook"))
    if look is not None:
        pr.remove(look)
    element("w:tblLook", pr, val="04A0" if head == "1" else "0480", firstRow=head, lastRow=0, firstColumn=1, lastColumn=0, noHBand=0, noVBand=1)
    for c, w in enumerate(widths):
        t.columns[c].width = Cm(w)
        for cell in t.columns[c].cells:
            cell.width = Cm(w)
    if head == "1":   # Repeat Header Rows too, so a screen reader finds the header in every version of Word
        element("w:tblHeader", t.rows[0]._tr.get_or_add_trPr())
    for p, (r, c, rs, cs) in zip(cells, place):
        cell = t.cell(r, c)
        if rs > 1 or cs > 1:
            cell = cell.merge(t.cell(r + rs - 1, c + cs - 1))
        shade = p["c"].split(";")[1]
        if shade != "none":
            element("w:shd", cell._tc.get_or_add_tcPr(), val="clear", color="auto", fill=SHADES[shade])
        q = add_formatted(d, p)          # made at the end of the document, then moved into the cell in place of its empty paragraph
        format_paragraph(d, q, p.get("f", ""), 0)
        cell._tc.replace(cell.paragraphs[0]._p, q._p)
    return t


def section_7():
    """Amira's timetable from the project (scripts/make_word_section7.py), before and after, with a real table."""
    from itertools import groupby

    from make_word_section7 import lessons
    step = next(s for s in lessons()[-1]["steps"] if s.get("project"))
    for name, title, paras in zip(("section-7-practice.docx", "section-7-model-answer.docx"), ("Weekly timetable (practice)", "Weekly timetable (model answer)"), solved(step)):
        d = new_document(title)
        set_style(d, "Heading 1", "s:20 c:teal", "sb:18 sa:4")
        for is_table, group in groupby(paras, key=lambda p: bool(p.get("c"))):
            if is_table:
                add_table(d, list(group))
                continue
            for p in group:
                if "st:h1" in p.get("f", ""):
                    d.add_paragraph(p["t"], style="Heading 1")
                else:
                    add_formatted(d, p)
        d.paragraphs[-1].paragraph_format.space_before = Pt(8)   # a small gap under the table
        save(d, name)


def field(p, code, shown):
    """A Word field in paragraph p, such as PAGE: Word works it out again when the file is opened or printed."""
    for kind in ("begin", None, "separate", "text", "end"):
        r = p.add_run()
        if kind is None:
            element("w:instrText", r._r).text = f" {code} "
        elif kind == "text":
            r.text = shown
        else:
            element("w:fldChar", r._r, fldCharType=kind)


def section_8():
    """The Walking Club handbook from the project (scripts/make_word_section8.py), before and after: real paper settings, page breaks, header, page number and contents list."""
    from make_word_section8 import lessons
    step = next(s for s in lessons()[-1]["steps"] if s.get("project"))
    write_pages(zip(("section-8-practice.docx", "section-8-model-answer.docx"), ("Walking Club Handbook (practice)", "Walking Club Handbook (model answer)"), start_and_end(step)))


def start_and_end(step):
    """The page of a task before and after, with its paper settings ("g": see setupOf in js/word-course.js)."""
    js = 'const W=require("./js/word-course.js"),s=JSON.parse(require("fs").readFileSync(0)),a=W.startParas(s.doc);console.log(JSON.stringify([a,W.parseSolution(s.solution,a).paras].map(l=>({paras:l,g:W.setupOf(l)}))))'
    return json.loads(subprocess.run(["node", "-e", js], input=json.dumps(step), text=True, capture_output=True, check=True, cwd=OUT.parent.parent).stdout)


def section_9():
    """The Gull Point guide from the project (scripts/make_word_section9.py): the plain text of part 1, and the finished guide of part 2 with pictures, a caption, a table and pages."""
    from make_word_section9 import lessons
    one, two = [s for s in lessons()[-1]["steps"] if s.get("project")]
    write_pages([("section-9-practice.docx", "Gull Point guide (practice)", start_and_end(one)[0]), ("section-9-model-answer.docx", "Gull Point guide (model answer)", start_and_end(two)[1])])
    for name in ("lighthouse", "boat"):
        (OUT / f"{name}-picture.png").write_bytes(picture_file(name))


def write_pages(files):
    """Word files with real paper settings, page breaks, header, page number, contents list, lists, pictures, captions and tables. files: (file name, title, page from start_and_end)."""
    for name, title, pg in files:
        d, g = new_document(title), pg["g"]
        s = d.sections[0]
        w, h = {"a4": (21, 29.7), "a5": (14.8, 21), "letter": (21.59, 27.94)}[g["size"]]
        s.page_width, s.page_height = Cm(w), Cm(h)
        s.top_margin, s.bottom_margin, s.left_margin, s.right_margin = (Cm(m) for m in g["m"])
        set_style(d, "Title", "s:28", "ls:1 sa:4")
        set_style(d, "Heading 1", "s:20 c:teal", "sb:18 sa:4")
        set_style(d, "Heading 2", "s:16 c:teal", "sb:8 sa:4")
        styles = {"": "Normal", "title": "Title", "h1": "Heading 1", "h2": "Heading 2", "caption": "Caption"}
        if any("st:caption" in p.get("f", "") for p in pg["paras"]):
            set_style(d, "Caption", "i s:9 c:darkblue", "ls:1 sa:10")
        table, pics = [], 0
        wide = Cm(w - g["m"][2] - g["m"][3])
        heads = [p["t"] for p in pg["paras"] if "st:h1" in p.get("f", "") or "st:h2" in p.get("f", "")]
        marks, was, num, toc = 0, "", 0, [p for p in pg["paras"] if "st:toc" in p.get("f", "")]
        for k, p in enumerate(pg["paras"]):
            f = dict(x.partition(":")[::2] for x in p.get("f", "").split())
            st = f.get("st", "")
            if p.get("c"):   # all the cells of a table come one after the other
                table.append(p)
                if not (pg["paras"] + [{}])[k + 1].get("c"):
                    add_table(d, table)
                    table = []
                continue
            if "\ufffc" in p["t"] or st == "caption":   # a picture with its text, or a caption with a number that Word counts
                q, at = d.add_paragraph(style=styles[st]), 0
                for n, look in p["m"]:
                    bit, at = p["t"][at:at + n], at + n
                    if look.startswith("p:"):
                        pics += 1
                        add_picture(d, q, look, pics)
                    elif st == "caption":
                        word, num_, rest = bit.split(" ", 2)
                        q.add_run(word + " ")
                        element("w:t", element("w:r", element("w:fldSimple", q._p, instr=" SEQ Figure \\* ARABIC "))).text = num_
                        q.add_run(" " + rest)
                    else:
                        q.add_run(bit)
                continue
            if st.startswith("toc"):
                if st == "toct":   # the heading of the list has its own style, so it is not in the list. The list itself is a TOC field, with links to the headings
                    body = contents_control(d)
                    q = d.add_paragraph("Contents", style=toc_style(d, "TOC Heading", wide))
                    body.append(q._p)
                    continue
                line, (words, n) = toc.index(p), p["t"].rsplit("\t", 1)
                q = d.add_paragraph(style=toc_style(d, "toc 1" if st == "toc1" else "toc 2", wide))
                if line == 1:
                    for kind in ("begin", None, "separate"):
                        r = q.add_run()
                        if kind:
                            element("w:fldChar", r._r, fldCharType=kind)
                        else:
                            element("w:instrText", r._r).text = ' TOC \\o "1-3" \\h \\z \\u '
                link = element("w:hyperlink", q._p, anchor=f"_Toc{1000 + heads.index(words)}", history=1)
                for part in (words, "\t"):
                    r = q.add_run(part)
                    link.append(r._r)
                at = len(q._p)
                field(q, f"PAGEREF _Toc{1000 + heads.index(words)} \\h", n)
                for r in list(q._p)[at:]:
                    link.append(r)
                if p is toc[-1]:
                    element("w:fldChar", q.add_run()._r, fldCharType="end")
                body.append(q._p)
                continue
            if p["t"] == "\f":
                d.add_paragraph().add_run().add_break(WD_BREAK.PAGE)
                continue
            if f.get("li") and f["li"] != was:
                num = new_list(d, f["li"])
            was = f.get("li", "")
            q = d.add_paragraph(p["t"], style=styles[st])
            if was:
                format_paragraph(d, q, p["f"], num)
            if st in ("h1", "h2") and toc:   # the place each line of the list links to
                marks += 1
                a = element("w:bookmarkStart", None, id=marks, name=f"_Toc{1000 + heads.index(p['t'])}")
                q._p.pPr.addnext(a)
                element("w:bookmarkEnd", q._p, id=marks)
        if g["h"][0]:
            s.header.paragraphs[0].text = g["h"][0]
            s.header.paragraphs[0].alignment = {"left": WD_ALIGN_PARAGRAPH.LEFT, "center": WD_ALIGN_PARAGRAPH.CENTER, "right": WD_ALIGN_PARAGRAPH.RIGHT}[g["h"][1]]
        if g["n"]:
            q = (s.header if g["n"].startswith("top") else s.footer).paragraphs[0]
            q.alignment = {"left": WD_ALIGN_PARAGRAPH.LEFT, "center": WD_ALIGN_PARAGRAPH.CENTER, "right": WD_ALIGN_PARAGRAPH.RIGHT}[g["n"].split()[1]]
            field(q, "PAGE", "1")
        save(d, name)


def contents_control(d):
    """The frame Word puts around an automatic contents list, so that Update Table shows when you click in it. Returns the part the paragraphs go in."""
    sdt = element("w:sdt")
    gal = element("w:docPartObj", element("w:sdtPr", sdt))
    element("w:docPartGallery", gal, val="Table of Contents")
    element("w:docPartUnique", gal)
    d.element.body.insert(len(d.element.body) - 1, sdt)
    return element("w:sdtContent", sdt)


def toc_style(d, name, wide):
    """Word's own styles for a contents list. python-docx has none of them in its blank document."""
    if name in [s.name for s in d.styles]:
        return d.styles[name]
    s = d.styles.add_style(name, WD_STYLE_TYPE.PARAGRAPH, builtin=True)
    s.base_style = d.styles["Normal"]
    if name == "TOC Heading":
        s.font.size, s.font.color.rgb = Pt(20), RGBColor.from_string(COLOURS["teal"])
        s.paragraph_format.space_before, s.paragraph_format.space_after = Pt(12), Pt(4)
    else:
        s.paragraph_format.space_after = Pt(5)
        s.paragraph_format.left_indent = Cm(0.42 if name == "toc 2" else 0)
        s.paragraph_format.tab_stops.add_tab_stop(wide, WD_TAB_ALIGNMENT.RIGHT, WD_TAB_LEADER.DOTS)
    return s


if __name__ == "__main__":
    for num in sys.argv[1:] or ["1"]:
        globals()[f"section_{num}"]()
