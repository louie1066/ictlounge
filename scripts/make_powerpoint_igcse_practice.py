"""Makes the PowerPoint for IGCSE ICT practice files, files to import and model answers in files/powerpoint-igcse/. Run: python3 scripts/make_powerpoint_igcse_practice.py 1
Give the section number, so files of older sections are not written again. Needs python-pptx. The blank presentation and its layouts come from scripts/make_powerpoint_practice.py."""
import sys
from pathlib import Path

import make_powerpoint_practice as basic
from lxml import etree
from make_powerpoint_practice import CONTENT, TITLE, add, new_deck
from pptx.dml.color import RGBColor
from pptx.opc import serialized
from pptx.oxml.ns import qn
from pptx.util import Cm, Emu

OUT = Path(__file__).resolve().parent.parent / "files" / "powerpoint-igcse"
OUT.mkdir(parents=True, exist_ok=True)
basic.OUT = OUT   # save() writes there


def rtf(name, paras):
    """A real .rtf file: [(style: 1, 2 or 3 for Heading 1 to 3, or 0 for Normal, words)]. The heading styles have the look that Word gives them (dark blue, Aptos Display)."""
    esc = lambda t: "".join(c if ord(c) < 128 and c not in "\\{}" else "\\" + c if c in "\\{}" else f"\\u{ord(c)}?" for c in t)   # noqa: E731
    looks = {0: r"\pard\plain\s0\sa160\f0\fs24", 1: r"\pard\plain\s1\keepn\sb360\sa80\outlinelevel0\f1\fs40\cf1", 2: r"\pard\plain\s2\keepn\sb160\sa80\outlinelevel1\f1\fs32\cf1", 3: r"\pard\plain\s3\keepn\sb160\sa80\outlinelevel2\f0\fs28\cf1"}
    sheet = "".join("{" + looks[k].replace(r"\pard\plain", "") + (r"\sbasedon0\snext0 " if k else r"\snext0 ") + n + ";}" for k, n in enumerate(("Normal", "heading 1", "heading 2", "heading 3")))
    out = (r"{\rtf1\ansi\ansicpg1252\deff0{\fonttbl{\f0\fswiss Aptos;}{\f1\fswiss Aptos Display;}}{\colortbl;\red15\green71\blue97;}{\stylesheet" + sheet + "}\n"
           + "\n".join(f"{looks[k]} {esc(t)}\\par" for k, t in paras) + "\n}\n")
    (OUT / name).write_text(out, encoding="ascii", newline="\r\n")


def txt(f):   # f: a file from a section script. Windows line ends, as in Notepad, and no empty line at the end
    (OUT / f["name"]).write_text(f["text"], encoding="ascii", newline="\r\n")


def sub(s, *rows):   # these lines (from 0) are sub-bullets
    for r in rows:
        s.placeholders[1].text_frame.paragraphs[r].level = 1


TOYS = [("What is a toy swap?", ["You bring toys you do not play with", "You choose others to take home", "Nobody pays"]),
        ("What to bring", ["Up to five toys", "Wash them first", "A bag for your new toys"]),
        ("On the day", ["Doors open at 10", "Put your toys on the long table", "Swapping starts at 11"]),
        ("Two simple rules", ["Take only as many toys as you brought", "Toys must not be broken"])]
END = ("How to find us", ["The old boat house, River Street", "Bus 14 stops outside", "Look for the red door"])


def section_1():
    """A toy swap: the first and last slide are there, toy-swap.rtf has the four in the middle. Also the source file of the exam task in the lesson."""
    from make_powerpoint_igcse_section1 import CLUB
    txt(CLUB)
    rtf("toy-swap.rtf", [x for t, points in TOYS for x in [(1, t)] + [(2, p) for p in points]])
    for name, title, done in (("section-1-practice.pptx", "Toy swap (practice)", False), ("section-1-model-answer.pptx", "Toy swap (model answer)", True)):
        d = new_deck(title)
        add(d, TITLE, "Riverside Toy Swap", ["Old toys, new friends"])
        for t, points in TOYS if done else []:
            s = add(d, CONTENT, t, points)
            if t == "What to bring":
                sub(s, 1)
        s = add(d, CONTENT, *END)
        if done:
            sub(s, 1)
        basic.save(d, name)


def svg_png(svg, w, h, scale=2):
    """A drawing as a .png file in a temporary folder. Drawn by Chrome (needs playwright)."""
    import tempfile
    from playwright.sync_api import sync_playwright
    out = Path(tempfile.mkdtemp()) / "drawing.png"
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg = b.new_page(viewport={"width": w, "height": h}, device_scale_factor=scale)
        pg.set_content(f'<body style="margin:0;background:transparent">{svg}</body>')
        pg.screenshot(path=str(out), omit_background=True)
        b.close()
    return out


def logo_png(name):
    """images/word-pics/lighthouse.svg as a picture file, because some versions of PowerPoint do not show .svg. Drawn by Chrome (needs playwright)."""
    from playwright.sync_api import sync_playwright
    svg = (OUT.parent.parent / "images" / "word-pics" / "lighthouse.svg").read_text(encoding="utf-8")
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg = b.new_page(viewport={"width": 300, "height": 400}, device_scale_factor=2)
        pg.set_content(f'<body style="margin:0">{svg}</body>')
        pg.screenshot(path=str(OUT / name))
        b.close()


FOOTERS = {"dt": (838200, 2743200), "ftr": (4038600, 4114800), "sldNum": (8610600, 2743200)}   # left and width of the three boxes in PowerPoint's usual widescreen file (EMU)


def footer_places(d, number_top=None):
    for s in d.slide_master.placeholders:
        kind = s._element.find(".//" + qn("p:ph")).get("type")
        if kind in FOOTERS:
            s.left, s.width = (Emu(v) for v in FOOTERS[kind])
            s.top = Cm(number_top) if kind == "sldNum" and number_top is not None else Emu(6356350)
            s.height = Emu(365125)
            r = s._element.find(".//" + qn("a:lstStyle")).find(qn("a:lvl1pPr")).find(qn("a:defRPr"))   # 12 pt, in the font and the colour of the text, so that it is easy to read
            for c in list(r):
                r.remove(c)
            etree.SubElement(etree.SubElement(r, qn("a:solidFill")), qn("a:schemeClr"), val="tx1")
            etree.SubElement(r, qn("a:latin"), typeface="+mn-lt")


def master_look(d):
    """Every look of the exam task, on the slide master: the text styles, the background, the line and the logo."""
    m = d.slide_master
    styles = m._element.find(qn("p:txStyles"))

    def look(level, font, size, colour=None, **kw):
        r = level.find(qn("a:defRPr"))
        r.attrib.update({"sz": str(size * 100), **kw})
        for tag in ("latin", "cs"):
            r.find(qn("a:" + tag)).set("typeface", font)
        if colour:
            fill = r.find(qn("a:solidFill"))
            for c in list(fill):
                fill.remove(c)
            etree.SubElement(fill, qn("a:srgbClr"), val=colour)
    look(styles.find(qn("p:titleStyle")).find(qn("a:lvl1pPr")), "Times New Roman", 40, "002060", b="1")
    body = styles.find(qn("p:bodyStyle"))
    for n, size, mark, kw in ((1, 28, "\u25aa", {}), (2, 24, "\u2013", {"i": "1"})):
        lvl = body.find(qn(f"a:lvl{n}pPr"))
        look(lvl, "Arial", size, **kw)
        lvl.find(qn("a:buChar")).set("char", mark)
    back = m.background.fill
    back.solid()
    back.fore_color.rgb = RGBColor(0xFF, 0xF6, 0xCC)
    tree, ns = m.shapes._spTree, 'xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main" xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"'
    _, rid = m.part.get_or_add_image_part(str(OUT / "lighthouse-logo.png"))
    spot = lambda x, y, w, h: f'<a:xfrm><a:off x="{Cm(x)}" y="{Cm(y)}"/><a:ext cx="{Cm(w)}" cy="{Cm(h) if h else 0}"/></a:xfrm>'   # noqa: E731
    first = max(s.shape_id for s in m.shapes) + 1
    tree.append(etree.fromstring(f'<p:pic {ns}><p:nvPicPr><p:cNvPr id="{first}" name="Logo" descr="Lighthouse logo"/><p:cNvPicPr><a:picLocks noChangeAspect="1"/></p:cNvPicPr><p:nvPr userDrawn="1"/></p:nvPicPr><p:blipFill><a:blip r:embed="{rid}"/><a:stretch><a:fillRect/></a:stretch></p:blipFill>'
                                 f'<p:spPr>{spot(0.5, 16.9, 1.5, 2)}<a:prstGeom prst="rect"><a:avLst/></a:prstGeom></p:spPr></p:pic>'))
    tree.append(etree.fromstring(f'<p:cxnSp {ns}><p:nvCxnSpPr><p:cNvPr id="{first + 1}" name="Line"/><p:cNvCxnSpPr/><p:nvPr userDrawn="1"/></p:nvCxnSpPr><p:spPr>{spot(2.33, 17.4, 29.21, 0)}<a:prstGeom prst="line"><a:avLst/></a:prstGeom>'
                                 '<a:ln w="38100"><a:solidFill><a:srgbClr val="002060"/></a:solidFill></a:ln></p:spPr></p:cxnSp>'))


def section_2():
    """The exam task Gull Point Lighthouse Open Day: the six slides, and the same slides with everything on the slide master. No slide of the model answer has a look of its own."""
    from make_powerpoint_igcse_section2 import GULL, SAM, bare
    logo_png("lighthouse-logo.png")
    for name, title, done in (("section-2-practice.pptx", "Gull Point Lighthouse (practice)", False), ("section-2-model-answer.pptx", "Gull Point Lighthouse (model answer)", True)):
        d = new_deck(title)
        footer_places(d, 0 if done else None)
        if done:
            master_look(d)
        for n, g in enumerate(GULL, 1):
            points = [g["subtitle"]] if n == 1 else g["body"]
            s = add(d, TITLE if n == 1 else CONTENT, g["title"], [bare(p) for p in points])
            sub(s, *[k for k, p in enumerate(points) if isinstance(p, dict)])
            if n == 4 and not done:   # the direct formatting that the learner takes away
                s.shapes.title.text_frame.paragraphs[0].runs[0].font.color.rgb = RGBColor(0xFF, 0, 0)
            if done:
                basic.foot9(s, SAM)
        basic.save(d, name)


NSP = 'xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main" xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"'


def straight(s, name, x, y, w, colour, pt, head=False, flip=False):
    """A real line or arrow, as Insert > Shapes > Lines makes it. head: an arrowhead at its end. flip: it goes from right to left."""
    n = max(q.shape_id for q in s.shapes) + 1
    s.shapes._spTree.append(etree.fromstring(
        f'<p:cxnSp {NSP}><p:nvCxnSpPr><p:cNvPr id="{n}" name="{name} {n}"/><p:cNvCxnSpPr/><p:nvPr/></p:nvCxnSpPr><p:spPr><a:xfrm{' flipH="1"' if flip else ""}><a:off x="{Cm(x)}" y="{Cm(y)}"/><a:ext cx="{Cm(w)}" cy="0"/></a:xfrm>'
        f'<a:prstGeom prst="{"straightConnector1" if head else "line"}"><a:avLst/></a:prstGeom><a:ln w="{round(pt * 12700)}"><a:solidFill><a:srgbClr val="{colour}"/></a:solidFill>{'<a:tailEnd type="triangle"/>' if head else ""}</a:ln></p:spPr></p:cxnSp>'))


def section_3():
    """The exam task Shell Bay Rock Pool Day: the five slides, and the same slides with every object in its place."""
    from make_powerpoint_igcse_section3 import SHELL, SHELL_DONE, TIDE
    from pptx.enum.shapes import MSO_SHAPE
    from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
    from pptx.util import Pt
    for name, title, done in (("section-3-practice.pptx", "Shell Bay Rock Pool Day (practice)", False), ("section-3-model-answer.pptx", "Shell Bay Rock Pool Day (model answer)", True)):
        d = new_deck(title)
        for n, g in enumerate(SHELL_DONE if done else SHELL, 1):
            s = add(d, TITLE if n == 1 else basic.ONLY if n == 3 else CONTENT, g["title"], [g["subtitle"]] if n == 1 else g.get("body", []))
            if n == 2 and done:
                f = basic.fill_box(s, 1, basic.grid7(s, TIDE, 18, w=20, h=1.03))
                f.left, f.top = Cm(7), Cm(6)
                for r in f.table.rows:
                    for c in list(r.cells)[1:]:
                        c.text_frame.paragraphs[0].alignment = PP_ALIGN.CENTER
            if n == 3:
                basic.picture(s, "octopus", *((3, 6, 11.25, 9) if done else (12, 5.5, 17, 6)), alt="An orange octopus with eight arms" if done else "")
            if n == 3 and done:
                o = s.shapes.add_shape(MSO_SHAPE.RECTANGULAR_CALLOUT, Cm(18), Cm(5.5), Cm(12), Cm(3.5))
                o.adjustments[0], o.adjustments[1] = (10 - 18) / 12 - 0.5, (8 - 5.5) / 3.5 - 0.5   # the tip: 10 cm from the left and 8 cm from the top, on the head
                o.fill.solid()
                o.fill.fore_color.rgb = RGBColor(0xFF, 0xF6, 0xCC)
                o.line.color.rgb, o.line.width = RGBColor(0x0A, 0x30, 0x41), Pt(1.5)
                o._element.find(qn("p:style")).find(qn("a:effectRef")).set("idx", "0")
                o.text_frame.text, o.text_frame.vertical_anchor = "I have eight arms and no bones", MSO_ANCHOR.MIDDLE
                o.text_frame.paragraphs[0].alignment = PP_ALIGN.CENTER
                r = o.text_frame.paragraphs[0].runs[0]
                r._r.get_or_add_rPr().set("lang", "en-GB")
                r.font.size, r.font.color.rgb = Pt(18), RGBColor(0, 0, 0)
                basic.drawn(s, "text", 19.6, 12.24, 3, 1.03, "Arm", ink="")
                straight(s, "Straight Arrow Connector", 13.5, 12.75, 6, "7F1D1D", 3, True, True)
            if n == 4 and done:
                straight(s, "Straight Connector", 2.33, 4.85, 29.21, "0070C0", 3)
            if n == 5:
                basic.picture(s, "sun", *((25, 11, 5) if done else (31, 11, 5)), alt="A yellow sun" if done else "")
        basic.save(d, name)


def exam_chart(s, idx, x, kind, rows, title, **kw):
    """A real chart in the empty box number idx of a Two Content slide, with everything that the exam task asks for. The settings are the ones that PowerPoint itself writes."""
    from pptx.enum.chart import XL_LABEL_POSITION
    from pptx.util import Pt
    f = basic.fill_box(s, idx, basic.chart7(s, kind, [[("" if not r and not c else float(v) if r and c else v) for c, v in enumerate(row)] for r, row in enumerate(rows)], title, alt=kw["alt"], legend=kw.get("legend", False)))
    f.left, f.top, f.width, f.height = Cm(x), Cm(5.07), Cm(14.39), Cm(12.09)
    c, p = f.chart, f.chart.plots[0]
    r = c.chart_title.text_frame.paragraphs[0].runs[0].font   # 20 pt, so that the longer title fits on one line
    r.size, r.bold = Pt(20), False
    p.has_data_labels = True
    d = p.data_labels
    d.position = XL_LABEL_POSITION.OUTSIDE_END
    if kind == "pie":
        d.show_category_name, d.show_percentage, d.show_value, d.show_legend_key = True, True, False, False
        d.number_format, d.number_format_is_linked = "0%", False
        lab = d._element
        sep = etree.SubElement(lab, qn("c:separator"))   # name and percentage on two lines
        sep.text = "\n"
        lab.remove(sep)
        lab.find(qn("c:showBubbleSize")).addnext(sep)
        dpt = p.series[0].points[kw["out"]].format   # makes the c:dPt of this sector
        dpt.fill.solid()
        dpt.fill.fore_color.theme_color = kw["colour"]
        e = etree.Element(qn("c:explosion"), val="15")
        q = p.series[0]._element.find(qn("c:dPt"))
        (q.find(qn("c:bubble3D")) if q.find(qn("c:bubble3D")) is not None else q.find(qn("c:idx"))).addnext(e)
        area = c._chartSpace.find(".//" + qn("c:plotArea"))   # the pie gets a place of its own, big enough that the labels of the two small sectors do not touch
        for old in area.findall(qn("c:layout")):
            area.remove(old)
        lay = etree.Element(qn("c:layout"))
        box = etree.SubElement(lay, qn("c:manualLayout"))
        for tag, v in (("layoutTarget", "inner"), ("xMode", "edge"), ("yMode", "edge"), ("x", "0.26"), ("y", "0.31"), ("w", "0.46"), ("h", "0.55")):
            etree.SubElement(box, qn("c:" + tag), val=v)
        area.insert(0, lay)
        return
    d.show_value = True
    v = c.value_axis
    v.minimum_scale, v.maximum_scale, v.major_unit = kw["scale"]
    for axis, words in ((v, kw["vt"]), (c.category_axis, kw["ct"])):
        axis.has_title = True
        axis.axis_title.text_frame.text = words
        r = axis.axis_title.text_frame.paragraphs[0].runs[0].font
        r.size, r.bold = Pt(18), False


def section_4():
    """The exam task Cloud Nine Balloon Festival: the two data files, the five slides, and the same slides with both charts."""
    from make_powerpoint_igcse_section4 import CLOUD, FILES, FLY, WAY
    from pptx.enum.dml import MSO_THEME_COLOR
    for f in FILES:
        (OUT / f["name"]).write_text("".join(",".join(r) + "\n" for r in f["rows"]), encoding="ascii", newline="\r\n")
    for name, title, done in (("section-4-practice.pptx", "Cloud Nine Balloon Festival (practice)", False), ("section-4-model-answer.pptx", "Cloud Nine Balloon Festival (model answer)", True)):
        d = new_deck(title)
        for n, g in enumerate(CLOUD, 1):
            s = add(d, {"title": TITLE, "content": CONTENT, "two": basic.TWO}[g["layout"]], g["title"], [g["subtitle"]] if n == 1 else g.get("body", []), g.get("body2", ()))
            if n == 2 and done:
                exam_chart(s, 1, 2.33, "column", FLY, "Balloon flights each day", legend=True, scale=(0, 48, 8), ct="Day", vt="Number of Flights", alt="Column chart: most flights are on Saturday, and there are more flights in the morning than in the evening")
            if n == 3 and done:
                exam_chart(s, 2, 17.14, "pie", WAY, "How visitors came on Saturday", out=0, colour=MSO_THEME_COLOR.ACCENT_1, alt="Pie chart: 40% of the visitors came by car, and this sector is pulled out")
        basic.save(d, name)


def clip(s, file, x, y, w, h, start, alt, poster, box=None):
    """A real video or sound on a slide, as Insert > Video and Insert > Audio make it. start: "auto" (Automatically) or "click" (When Clicked On). box: the number of the empty content box that it takes the place of.
    A click on the clip always plays and pauses it (the interactive sequence). With "auto", its turn in the main sequence starts it too. The shapes of the timing are the ones that PowerPoint writes."""
    sound = file.endswith(".mp3")
    m = s.shapes.add_movie(str(OUT / file), Cm(x), Cm(y), Cm(w), Cm(h), str(poster), "audio/mpeg" if sound else "video/mp4")
    m.name = file.rsplit(".", 1)[0]
    m._element.nvPicPr.cNvPr.set("descr", alt)
    if sound:   # python-pptx writes every clip as a video
        v = m._element.find(".//" + qn("a:videoFile"))
        v.tag = qn("a:audioFile")
        part = s.part.rels[v.get(qn("r:link"))].target_part
        s.part.rels.pop(v.get(qn("r:link")))
        v.set(qn("r:link"), s.part.relate_to(part, "http://schemas.openxmlformats.org/officeDocument/2006/relationships/audio"))
        serialized.default_content_types += (("mp3", "audio/mpeg"),)
    if box is not None:
        old = next(q for q in s.placeholders if q.placeholder_format.idx == box)._element
        old.getparent().remove(old)
    old = s._element.find(qn("p:timing"))   # the simple timing of python-pptx
    if old is not None:
        s._element.remove(old)
    sid, length = m.shape_id, 2000 if sound else 6000
    par = lambda inside, attrs='fill="hold"', when='<p:cond delay="0"/>': f'<p:par><p:cTn id="@" {attrs}><p:stCondLst>{when}</p:stCondLst><p:childTnLst>{inside}</p:childTnLst></p:cTn></p:par>'   # noqa: E731
    target = f'<p:tgtEl><p:spTgt spid="{sid}"/></p:tgtEl>'
    call = lambda cmd, dur: f'<p:cmd type="call" cmd="{cmd}"><p:cBhvr><p:cTn id="@" dur="{dur}" fill="hold"/>{target}</p:cBhvr></p:cmd>'   # noqa: E731
    main = ""
    if start == "auto":
        main = ('<p:seq concurrent="1" nextAc="seek"><p:cTn id="@" dur="indefinite" nodeType="mainSeq"><p:childTnLst>'
                + par(par(par(call("playFrom(0.0)", length), 'presetID="1" presetClass="mediacall" presetSubtype="0" fill="hold" nodeType="afterEffect"')), when='<p:cond delay="indefinite"/><p:cond evt="onBegin" delay="0"><p:tn val="2"/></p:cond>')
                + '</p:childTnLst></p:cTn><p:prevCondLst><p:cond evt="onPrev" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:prevCondLst><p:nextCondLst><p:cond evt="onNext" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:nextCondLst></p:seq>')
    media = "audio" if sound else "video"
    stop = '<p:endCondLst><p:cond evt="onStopAudio" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:endCondLst>' if sound else ""
    node = f'<p:{media}><p:cMediaNode vol="80000"><p:cTn id="@" fill="hold" display="0"><p:stCondLst><p:cond delay="indefinite"/></p:stCondLst>{stop}</p:cTn>{target}</p:cMediaNode></p:{media}>'
    touch = (f'<p:seq concurrent="1" nextAc="seek"><p:cTn id="@" restart="whenNotActive" fill="hold" evtFilter="cancelBubble" nodeType="interactiveSeq"><p:stCondLst><p:cond evt="onClick" delay="0">{target}</p:cond></p:stCondLst><p:endSync evt="end" delay="0"><p:rtn val="all"/></p:endSync><p:childTnLst>'
             + par(par(par(call("togglePause", 1), 'presetID="2" presetClass="mediacall" presetSubtype="0" fill="hold" nodeType="clickEffect"'))) + f'</p:childTnLst></p:cTn><p:nextCondLst><p:cond evt="onClick" delay="0">{target}</p:cond></p:nextCondLst></p:seq>')
    x = f'<p:timing {NSP}><p:tnLst><p:par><p:cTn id="@" dur="indefinite" restart="never" nodeType="tmRoot"><p:childTnLst>{main}{touch}{node}</p:childTnLst></p:cTn></p:par></p:tnLst></p:timing>'
    k = 0
    while 'id="@"' in x:   # the numbers go up in the order of the file
        k += 1
        x = x.replace('id="@"', f'id="{k}"', 1)
    s._element.append(etree.fromstring(x))
    return m


def section_5():
    """The exam task Clatter Lane Marble Run Museum: the six slides, and the same slides with real video, sound, transitions and animations. The three media files come from scripts/make_powerpoint_igcse_media.py."""
    from make_powerpoint_igcse_media import SPEAKER, marble_run
    from make_powerpoint_igcse_section5 import MARBLE
    icon, poster = svg_png(SPEAKER, 100, 100), svg_png(marble_run(0), 640, 360, 1)
    for name, title, done in (("section-5-practice.pptx", "Clatter Lane Marble Run Museum (practice)", False), ("section-5-model-answer.pptx", "Clatter Lane Marble Run Museum (model answer)", True)):
        d = new_deck(title)
        for n, g in enumerate(MARBLE, 1):
            s = add(d, {"title": TITLE, "content": CONTENT, "two": basic.TWO}[g["layout"]], g["title"], [g["subtitle"]] if n == 1 else g.get("body", []))
            if not done:
                continue
            if n == 5:
                s._element.set("show", "0")   # hidden
            basic.transition(s, "fade", 1)
            if n == 2:
                clip(s, "marble-run.mp4", 17.14, 7.07, 14.39, 8.09, "auto", "A marble rolls down three ramps into a cup", poster, 2)
            if n == 3:
                clip(s, "finish-bell.mp3", 30.5, 15.8, 2.2, 2.2, "click", "The sound of the finish bell", icon)
            if n == 6:
                old = next(q for q in s.placeholders if q.placeholder_format.idx == 2)._element
                old.getparent().remove(old)
                p = s.shapes.add_picture(str(OUT / "spinning-wheel.gif"), Cm(22.25), Cm(8.6), height=Cm(5))
                p._element.nvPicPr.cNvPr.set("descr", "A wheel with marbles spinning")
            if n in (4, 6):
                basic.animate(s, (s.placeholders[1], "appear", True))
        basic.save(d, name)


REL = "http://schemas.openxmlformats.org/officeDocument/2006/relationships/"


def go_to(part, where, tip=""):
    """What a link needs: (r:id, action). where: a slide, "first" or an address (a file name, mailto: ...)."""
    x = {} if not tip else {"tooltip": tip}
    if where == "first":
        return {"rid": "", "action": "ppaction://hlinkshowjump?jump=firstslide", **x}
    if isinstance(where, str):
        return {"rid": part.relate_to(where, REL + "hyperlink", is_external=True), **x}
    return {"rid": part.relate_to(where.part, REL + "slide"), "action": "ppaction://hlinksldjump", **x}


def hlink(el, g):
    h = etree.SubElement(el, qn("a:hlinkClick"))
    h.set(qn("r:id"), g["rid"])
    for k in ("action", "tooltip"):
        if k in g:
            h.set(k, g[k])


def link_words(s, words, where):
    """These words of the slide become a link, as Insert > Link makes it: they get a run of their own."""
    for p in (p for q in s.placeholders for p in q.text_frame.paragraphs):
        if words not in "".join(r.text for r in p.runs):
            continue
        r = p.runs[0]
        before, after = r.text.split(words, 1)
        for t in (before, words, after):
            if not t:
                continue
            n = p.add_run()
            n.text = t
            n._r.get_or_add_rPr().set("lang", "en-GB")
            if t == words:
                hlink(n._r.get_or_add_rPr(), go_to(s.part, where))
        r._r.getparent().remove(r._r)
        return
    raise SystemExit("these words are not on the slide: " + words)


def price_list():
    """price-list.pdf: one page with made-up prices, printed by Chrome (needs playwright)."""
    from playwright.sync_api import sync_playwright
    rows = "".join(f"<tr><td>{a}<td>{b}<td>{c}" for a, b, c in (("Bread course", "4 evenings", "48.00"), ("Soups and stews", "2 evenings", "26.00"), ("Cakes", "1 evening", "15.00"), ("Groups of six or more", "any course", "10% less")))
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg = b.new_page()
        pg.set_content('<html lang="en"><title>Copper Kettle Cooking School: price list</title><style>body{font:16pt Arial,sans-serif;margin:2cm}h1{font-size:26pt;color:#7c2d12}td,th{padding:10px 24px 10px 0;border-bottom:1px solid #999;text-align:left}</style>'
                       f'<h1>Copper Kettle Cooking School</h1><h2>Full price list</h2><table><tr><th>Course<th>How long<th>Price{rows}</table><p>This is a made-up price list for a practice task.</p>')
        pg.pdf(path=str(OUT / "price-list.pdf"), format="A4", tagged=True)
        b.close()


def section_6():
    """The exam task Copper Kettle Cooking School: the six slides, and the same slides with real links and a sun that is an action button."""
    from make_powerpoint_igcse_section6 import APPLE, KETTLE
    from pptx.enum.shapes import MSO_SHAPE
    price_list()
    for name, title, done in (("section-6-practice.pptx", "Copper Kettle Cooking School (practice)", False), ("section-6-model-answer.pptx", "Copper Kettle Cooking School (model answer)", True)):
        d = new_deck(title)
        l = [add(d, TITLE if n == 0 else CONTENT, g["title"], [g["subtitle"]] if n == 0 else g["body"]) for n, g in enumerate(KETTLE)]
        basic.picture(l[0], "apple", APPLE["x"], APPLE["y"], APPLE["w"], alt=APPLE["alt"])
        if done:
            link_words(l[1], "bread course", l[2])
            link_words(l[3], "full price list", "price-list.pdf")
            link_words(l[4], "Email the school", "mailto:hello@copperkettle.example?subject=Course%20question")
            hlink(l[0].shapes[-1]._element.nvPicPr.cNvPr, go_to(l[0].part, l[1], "See our courses"))
            o = l[5].shapes.add_shape(MSO_SHAPE.SUN, Cm(28.5), Cm(14), Cm(4), Cm(4))
            o._element.find(qn("p:style")).find(qn("a:effectRef")).set("idx", "0")
            hlink(o._element.nvSpPr.cNvPr, go_to(l[5].part, "first"))
        basic.save(d, name)


def loop(d):
    """Set Up Slide Show with Loop continuously until 'Esc', as PowerPoint writes it in presProps.xml."""
    from pptx.opc.package import Part
    part = next(r.target_part for r in d.part.rels.values() if r.reltype.endswith("/presProps"))
    x = etree.fromstring(part.blob)
    P = "http://schemas.openxmlformats.org/presentationml/2006/main"
    for old in x.findall(f"{{{P}}}showPr"):
        x.remove(old)
    show = etree.Element(f"{{{P}}}showPr", loop="1", showNarration="1", useTimings="1")
    etree.SubElement(show, f"{{{P}}}present")
    x.insert(0, show)
    assert isinstance(part, Part)
    part._blob = etree.tostring(x, xml_declaration=True, encoding="UTF-8", standalone=True)


def section_7():
    """The exam task Blue Door Pottery Studio: the seven slides, and the same slides with a hidden slide, notes, timings and a loop."""
    from make_powerpoint_igcse_section7 import POTTERY, SAY
    for name, title, done in (("section-7-practice.pptx", "Blue Door Pottery Studio (practice)", False), ("section-7-model-answer.pptx", "Blue Door Pottery Studio (model answer)", True)):
        d = new_deck(title)
        l = [add(d, TITLE if n == 0 else CONTENT, g["title"], [g["subtitle"]] if n == 0 else g["body"]) for n, g in enumerate(POTTERY)]
        if done:
            l[4]._element.set("show", "0")   # hidden
            l[3].notes_slide.notes_text_frame.text = SAY
            for s in l:
                s._element.append(etree.fromstring('<p:transition xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main" advClick="0" advTm="8000"/>'))   # After 00:08, not On Mouse Click
            loop(d)
        basic.save(d, name)


def master_line(d, x, y, w, colour, pt):
    """A straight line on the slide master, behind the words of every layout."""
    n = max(s.shape_id for s in d.slide_master.shapes) + 1
    d.slide_master.shapes._spTree.append(etree.fromstring(
        f'<p:cxnSp {NSP}><p:nvCxnSpPr><p:cNvPr id="{n}" name="Line"/><p:cNvCxnSpPr/><p:nvPr userDrawn="1"/></p:nvCxnSpPr><p:spPr><a:xfrm><a:off x="{Cm(x)}" y="{Cm(y)}"/><a:ext cx="{Cm(w)}" cy="0"/></a:xfrm><a:prstGeom prst="line"><a:avLst/></a:prstGeom>'
        f'<a:ln w="{round(pt * 12700)}"><a:solidFill><a:srgbClr val="{colour}"/></a:solidFill></a:ln></p:spPr></p:cxnSp>'))


def section_8():
    """The empty start of both practice papers, their text and data files, and the two finished presentations."""
    from make_powerpoint_igcse_section1 import bare
    from make_powerpoint_igcse_section8 import CAR, CAVE, COLD, HILL, ICE, KIDS, RIDE, RIDES, VISITS
    from pptx.enum.dml import MSO_THEME_COLOR
    from pptx.enum.shapes import MSO_SHAPE
    txt(ICE)
    rtf(HILL["name"], [(int(p[0][-1]), p[1]) for p in HILL["paras"]])
    for name, data in (("ice-visitors.csv", VISITS), ("cable-rides.csv", RIDES)):
        (OUT / name).write_text("".join(",".join(r) + "\n" for r in data), encoding="ascii", newline="\r\n")
    d = new_deck("Practice papers (start)")
    d.slides.add_slide(d.slide_layouts[TITLE])
    basic.save(d, "section-8-practice.pptx")

    def start(title, slides):
        d = new_deck(title)
        footer_places(d)
        out = []
        for n, g in enumerate(slides):
            points = [g["subtitle"]] if n == 0 else g["body"]
            s = add(d, {"title": TITLE, "content": CONTENT, "two": basic.TWO}[g["layout"]], bare(g["title"][0]) if isinstance(g["title"], list) else g["title"], [bare(p) for p in points])
            sub(s, *[k for k, p in enumerate(points) if isinstance(p, dict) and p.get("f")])
            out.append(s)
        return d, out
    d, s = start("Frost Hollow Ice Cave (model answer)", CAVE)
    master_line(d, 2.33, 17.4, 29.21, "002060", 3)
    exam_chart(s[2], 2, 17.14, "pie", KIDS, "Children in the cave", out=0, colour=MSO_THEME_COLOR.ACCENT_1, alt="Pie chart: 55% of the children come in winter, and this sector is pulled out")
    s[1].notes_slide.notes_text_frame.text = COLD
    s[4]._element.set("show", "0")   # hidden
    link_words(s[5], "safety rules", s[3])
    for x in s:
        basic.foot9(x, "Sam Lee ZZ999 9999")
    basic.save(d, "section-8-model-answer.pptx")
    d, s = start("Kite Hill Cable Car (model answer)", CAR)
    r = d.slide_master._element.find(qn("p:txStyles")).find(qn("p:titleStyle")).find(qn("a:lvl1pPr")).find(qn("a:defRPr")).find(qn("a:solidFill"))
    for c in list(r):
        r.remove(c)
    etree.SubElement(r, qn("a:srgbClr"), val="002060")
    exam_chart(s[2], 2, 17.14, "column", RIDE, "Passengers at the weekend", legend=True, scale=(0, 350, 50), ct="Day", vt="Number of Passengers", alt="Column chart: most passengers ride on Saturday, and on each day more people go up than down")
    o = s[5].shapes.add_shape(MSO_SHAPE.STAR_5_POINT, Cm(29), Cm(14), Cm(3), Cm(3))
    o._element.find(qn("p:style")).find(qn("a:effectRef")).set("idx", "0")
    hlink(o._element.nvSpPr.cNvPr, go_to(s[5].part, s[4]))
    for x in s:
        basic.foot9(x)
    basic.save(d, "section-8-model-answer-2.pptx")


if __name__ == "__main__":
    for n in sys.argv[1:]:
        globals()[f"section_{n}"]()
