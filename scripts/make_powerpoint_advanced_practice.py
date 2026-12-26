"""Makes the practice files and model answers of PowerPoint Advanced in files/powerpoint-advanced/. Run: python3 scripts/make_powerpoint_advanced_practice.py 1
The practice file is the start of the section's project and the model answer is its solution: scripts/dump_powerpoint_advanced.js gives both as data, and this script writes them with real PowerPoint
features. A feature that python-pptx does not have is written as XML in one of the functions under "Features". Needs python-pptx, lxml and rsvg-convert."""
import json
import re
import subprocess
import sys
from pathlib import Path

import make_powerpoint_practice as basic
from lxml import etree
from make_powerpoint_practice import CONTENT, ONLY, SECTION, TITLE, TWO, add, new_deck, picture, transition
from pptx.chart.data import CategoryChartData
from pptx.dml.color import RGBColor
from pptx.enum.chart import XL_CHART_TYPE, XL_LABEL_POSITION, XL_LEGEND_POSITION
from pptx.enum.shapes import MSO_CONNECTOR, MSO_SHAPE
from pptx.enum.text import PP_ALIGN
from pptx.oxml.ns import qn
from pptx.util import Cm, Pt

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "files" / "powerpoint-advanced"
OUT.mkdir(parents=True, exist_ok=True)
basic.OUT = OUT
PNS = 'xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main" xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"'
LAYS = {"title": TITLE, "content": CONTENT, "section": SECTION, "two": TWO, "only": ONLY}
INKS = {"white": "FFFFFF", "darkred": "C00000", "red": "FF0000", "orange": "FFC000", "yellow": "FFFF00", "lightgreen": "92D050", "green": "00B050", "lightblue": "00B0F0", "blue": "0070C0", "darkblue": "002060", "purple": "7030A0", "lightgrey": "BFBFBF"}
PAINTS = {"teal": "156082", "deep": "0A3041", "white": "FFFFFF", "paleyellow": "FFF6CC", "paleblue": "DBEAFE", "palegreen": "DCFCE7", "grey": "A6A6A6", "yellow": "FFFF00", "red": "FF0000", "darkred": "7F1D1D", "darkgreen": "14532D", "darkblue": "002060", "purple": "7030A0", "black": "000000", "orange": "FFC000", "blue": "0070C0", "green": "00B050"}
SHAPES = {"rect": "RECTANGLE", "round": "ROUNDED_RECTANGLE", "oval": "OVAL", "tri": "ISOSCELES_TRIANGLE", "right": "RIGHT_ARROW", "down": "DOWN_ARROW", "star": "STAR_5_POINT", "bubble": "ROUNDED_RECTANGULAR_CALLOUT", "crect": "RECTANGULAR_CALLOUT", "cround": "ROUNDED_RECTANGULAR_CALLOUT", "coval": "OVAL_CALLOUT", "sunny": "SUN", "diamond": "FLOWCHART_DECISION", "term": "FLOWCHART_TERMINATOR"}
OBJECT, SLIDE, DECK, OWN = [], [], [], {}   # features: f(shape, p, slide, d, all) for an object, f(slide, s, n, d) for a slide, f(d, data) for the file. OWN[pic name]: f(slide, p) -> shape


def ink(run, look):
    for w in look.split():
        k, _, v = w.partition(":")
        if k in "biu":
            setattr(run.font, {"b": "bold", "i": "italic", "u": "underline"}[k], True)
        elif k == "s":
            run.font.size = Pt(int(v))
        elif k == "c" and v in INKS:
            run.font.color.rgb = RGBColor.from_string(INKS[v])
        elif k == "f":
            run.font.name = {"comic": "Comic Sans MS", "times": "Times New Roman"}.get(v, v.capitalize())


def write(box, rows):
    box.text_frame.text = "\n".join(r["t"] for r in rows)
    for para, r in zip(box.text_frame.paragraphs, rows):
        m = re.search(r"lv:(\d)", r["f"])
        if m:
            para.level = int(m[1])
        parts, at = [x for x in r["m"] if x[1]] and r["m"] or [], 0
        if parts:
            for x in list(para.runs):
                x._r.getparent().remove(x._r)
            for size, look in parts:
                run = para.add_run()
                run.text = r["t"][at:at + size]
                at += size
                ink(run, look)
        for run in para.runs:
            run._r.get_or_add_rPr().set("lang", "en-GB")


def name_it(shape, name, alt=""):
    c = shape._element.xpath(".//p:cNvPr")[0]
    c.set("name", name)
    if alt:
        c.set("descr", alt)


def draw(s, p):
    if p.get("pic") in OWN:
        return OWN[p["pic"]](s, p)
    if p.get("pic"):
        left, top, right, bottom = p["crop"]
        picture(s, p["pic"], p["x"], p["y"], p["w"], p["h"], left, p["alt"])
        o = s.shapes[-1]
        o.crop_top, o.crop_right, o.crop_bottom = top / 100, right / 100, bottom / 100
        return o
    if p.get("table"):
        f = s.shapes.add_table(len(p["table"]), len(p["table"][0]), Cm(p["x"]), Cm(p["y"]), Cm(p["w"]), Cm(p["h"]))
        f.table.first_row = p["hr"]
        for r, row in enumerate(p["table"]):
            for c, words in enumerate(row):
                cell = f.table.cell(r, c)
                para = cell.text_frame.paragraphs[0]
                para.text = words
                para.alignment = {"r": PP_ALIGN.RIGHT, "c": PP_ALIGN.CENTER}.get(p["al"][c], PP_ALIGN.LEFT)
                for run in para.runs:
                    run.font.size = Pt(p["ts"])
                if p.get("sh") and p["sh"][r][c]:
                    cell.fill.solid()
                    cell.fill.fore_color.rgb = RGBColor.from_string(PAINTS[p["sh"][r][c]])
        return f
    if p.get("chart"):
        rows, data = p["data"], CategoryChartData()
        data.categories = [r[0] for r in rows[1:]]
        for k, name in enumerate(rows[0][1:], 1):
            data.add_series(name, [float(r[k] or 0) for r in rows[1:]])
        kind = {"column": "COLUMN_CLUSTERED", "bar": "BAR_CLUSTERED", "stack": "COLUMN_STACKED", "sbar": "BAR_STACKED", "pie": "PIE"}[p["chart"]]
        f = s.shapes.add_chart(XL_CHART_TYPE[kind], Cm(p["x"]), Cm(p["y"]), Cm(p["w"]), Cm(p["h"]), data)
        c = f.chart
        c.font.size = Pt(18)
        c.has_legend = p["leg"]
        if p["leg"]:
            c.legend.position, c.legend.include_in_layout = XL_LEGEND_POSITION.BOTTOM, False
        c.has_title = p.get("title") != ""
        if p.get("title"):
            c.chart_title.text_frame.text = p["title"]
        if p["lab"]:
            c.plots[0].has_data_labels = True
            c.plots[0].data_labels.show_value = p["lab"] == "value"
            c.plots[0].data_labels.show_percentage = p["lab"] == "percent"
            if p["chart"] in ("column", "bar"):
                c.plots[0].data_labels.position = XL_LABEL_POSITION.OUTSIDE_END
        for key, axis in (("ct", "category_axis"), ("vt", "value_axis")):
            if p.get(key):
                getattr(c, axis).axis_title.text_frame.text = p[key]
        return f
    if p["shape"] in ("line", "arrow"):
        x0, x1 = (p["x"] + p["w"], p["x"]) if p.get("fx") else (p["x"], p["x"] + p["w"])
        y0, y1 = (p["y"] + p["h"], p["y"]) if p.get("fy") else (p["y"], p["y"] + p["h"])
        o = s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Cm(x0), Cm(y0), Cm(x1), Cm(y1))
        o.line.color.rgb, o.line.width = RGBColor.from_string(PAINTS[p["line"] or "deep"]), Pt(p["wt"])
        if p["shape"] == "arrow":
            etree.SubElement(o.line._get_or_add_ln(), qn("a:tailEnd"), type="triangle")
        return o
    o = s.shapes.add_textbox(Cm(p["x"]), Cm(p["y"]), Cm(p["w"]), Cm(p["h"])) if p["shape"] == "text" else s.shapes.add_shape(MSO_SHAPE[SHAPES[p["shape"]]], Cm(p["x"]), Cm(p["y"]), Cm(p["w"]), Cm(p["h"]))
    if p["shape"] != "text":
        o._element.find(qn("p:style")).find(qn("a:effectRef")).set("idx", "0")
    if p["fill"]:
        o.fill.solid()
        o.fill.fore_color.rgb = RGBColor.from_string(PAINTS[p["fill"]])
    else:
        o.fill.background()
    if p["line"]:
        o.line.color.rgb, o.line.width = RGBColor.from_string(PAINTS[p["line"]]), Pt(p["wt"])
    elif p["shape"] != "text":
        o.line.fill.background()
    o.text_frame.word_wrap = True
    o.text_frame.text = p["text"]
    for para in o.text_frame.paragraphs:
        para.alignment = PP_ALIGN.LEFT if p["shape"] == "text" else PP_ALIGN.CENTER
        for run in para.runs:
            run.font.size, run.font.bold = Pt(p["ts"]), p["b"] or None
            run.font.color.rgb = RGBColor.from_string(PAINTS[p["tc"]] if p["tc"] else "000000" if p["shape"] == "text" else "FFFFFF")
            run._r.get_or_add_rPr().set("lang", "en-GB")
    return o


def build(data, title, name):
    d = new_deck(title)
    slides = []
    for s in data["slides"]:
        held = {p.get("box") for p in s["pics"]}
        t = s["looks"]
        one = add(d, LAYS[s["lay"]], "", [], [])
        for ph, key in zip(list(one.placeholders), ["title", *(["subtitle"] if s["lay"] == "title" else ["body", "body2"])]):
            if key in t and any(r["t"] for r in t[key]):
                write(ph, t[key])
            elif key in held:
                ph._element.getparent().remove(ph._element)
        slides.append(one)
    for n, (one, s) in enumerate(zip(slides, data["slides"])):
        shapes = {}
        for p, nm in zip(s["pics"], s["names"]):
            o = draw(one, p)
            if o is not None:
                name_it(o, nm, p.get("alt", ""))
                shapes[nm] = o
                for f in OBJECT:
                    f(o, p, one, d, s)
        if s["ex"].get("no"):
            one.notes_slide.notes_text_frame.text = s["ex"]["no"]
        if s["ex"].get("hd"):
            one._element.set("show", "0")
        if s["mov"].get("tr") in ("fade", "push", "wipe", "checker"):
            transition(one, s["mov"]["tr"], s["mov"]["du"], s["mov"].get("to", ""))
        for f in SLIDE:
            f(one, s, shapes, n, d)
    for f in DECK:
        f(d, data, slides)
    if name.endswith(".pptx"):
        basic.save(d, name)
    return d


# ---------- Features ----------

def sections(d, data, slides):   # p14:sectionLst in presentation.xml, as PowerPoint writes it
    starts = [(n, s["ex"].get("ad", {}).get("sec")) for n, s in enumerate(data["slides"])]
    starts = [x for x in starts if x[1]]
    if not starts:
        return
    if starts[0][0]:
        starts.insert(0, (0, "Default Section"))
    ids = [x.get("id") for x in d.part._element.find(qn("p:sldIdLst"))]
    ends = [x[0] for x in starts[1:]] + [len(ids)]
    lst = "".join(f'<p14:section name="{name}" id="{{0F5C2A10-0000-4000-8000-{k:012X}}}"><p14:sldIdLst>' + "".join(f'<p14:sldId id="{i}"/>' for i in ids[at:end]) + "</p14:sldIdLst></p14:section>" for k, ((at, name), end) in enumerate(zip(starts, ends), 1))
    extension(d.part._element, "{521415D9-36F7-43E2-AB2F-B90AF26B5E84}", f'<p14:sectionLst xmlns:p14="http://schemas.microsoft.com/office/powerpoint/2010/main">{lst}</p14:sectionLst>')


def extension(el, uri, xml):
    lst = el.find(qn("p:extLst"))
    if lst is None:
        lst = etree.SubElement(el, qn("p:extLst"))
    etree.SubElement(lst, qn("p:ext"), uri=uri).append(etree.fromstring(xml))


DECK.append(sections)

# Section 2: themes, own layouts, a second slide master, theme colours, the handout footer
SKINS = {"harbour": ("0B4A7A", "Georgia", "Arial", (0, 0, 0.024, 1)), "meadow": ("1F6B35", "Verdana", "Calibri", (0, 0.954, 1, 0.046)), "sunset": ("9A3412", "Impact", "Arial", (0, 0, 1, 0.036))}
BAR = {"harbour": "0B4A7A", "meadow": "3F9B4F", "sunset": "EA7A2F"}
ACCENT = {"red": "7F1D1D", "orange": "C2410C", "green": "166534", "purple": "6B21A8", "blue": "1D4ED8", "pink": "9D174D"}


def theme_xml(master, change):
    for rel in master.part.rels.values():
        if rel.reltype.endswith("/theme"):
            x = etree.fromstring(rel.target_part.blob)
            change(x)
            rel.target_part._blob = etree.tostring(x, xml_declaration=True, encoding="UTF-8", standalone=True)


def dress_master(m, th, name=""):   # the colours, the fonts and the line of one of our themes
    head, big, small, (x, y, w, h) = SKINS[th]

    def change(t):
        if name:
            t.set("name", name)
        for tag, font in (("majorFont", big), ("minorFont", small)):
            t.find(f".//{qn('a:' + tag)}/{qn('a:latin')}").set("typeface", font)
        for tag, col in (("dk2", head), ("accent1", BAR[th])):
            el = t.find(f".//{qn('a:clrScheme')}/{qn('a:' + tag)}")
            for c in list(el):
                el.remove(c)
            etree.SubElement(el, qn("a:srgbClr"), val=col)
    theme_xml(m, change)
    rpr = m._element.find(qn("p:txStyles")).find(qn("p:titleStyle")).find(qn("a:lvl1pPr")).find(qn("a:defRPr"))
    for f in rpr.findall(qn("a:solidFill")):
        rpr.remove(f)
    fill = etree.Element(qn("a:solidFill"))
    etree.SubElement(fill, qn("a:schemeClr"), val="tx2")
    rpr.insert(0, fill)
    W, H = 12192000, 6858000
    sp = etree.fromstring(f'<p:sp {PNS}><p:nvSpPr><p:cNvPr id="90" name="Theme line"/><p:cNvSpPr/><p:nvPr userDrawn="1"/></p:nvSpPr><p:spPr><a:xfrm><a:off x="{round(x * W)}" y="{round(y * H)}"/><a:ext cx="{round(w * W)}" cy="{round(h * H)}"/></a:xfrm>'
                          '<a:prstGeom prst="rect"><a:avLst/></a:prstGeom><a:solidFill><a:schemeClr val="accent1"/></a:solidFill><a:ln><a:noFill/></a:ln></p:spPr><p:txBody><a:bodyPr/><a:lstStyle/><a:p><a:endParaRPr lang="en-GB"/></a:p></p:txBody></p:sp>')
    m.shapes._spTree.insert(2, sp)


def copy_part(package, part, name, swap):   # a copy of a layout, a master or a theme. swap: {old part: new part} for its relationships
    from pptx.opc.packuri import PackURI
    from pptx.opc.package import Part, XmlPart
    blob = part.blob
    new = type(part).load(PackURI(name), part.content_type, package, blob) if isinstance(part, XmlPart) else Part(PackURI(name), part.content_type, package, blob)
    old_ids = {}
    for rid, rel in part.rels.items():
        if not rel.is_external:
            old_ids[rid] = (swap.get(rel.target_part, rel.target_part), rel.reltype)
    return new, old_ids


def second_master(d, th, name):
    """A second slide master with its own theme and copies of all the layouts, as Insert Slide Master makes it."""
    m = d.slide_master.part
    package = m.package
    theme = next(r.target_part for r in m.rels.values() if r.reltype.endswith("/theme"))
    layouts = [x.part for x in d.slide_layouts]
    new_theme, _ = copy_part(package, theme, "/ppt/theme/theme8.xml", {})
    new_master, ids = copy_part(package, m, "/ppt/slideMasters/slideMaster2.xml", {})
    swap = {theme: new_theme}
    fresh = []
    for k, one in enumerate(layouts):
        n, lids = copy_part(package, one, f"/ppt/slideLayouts/slideLayout{len(layouts) + k + 40}.xml", {})
        for rid, (target, kind) in lids.items():
            n.rels._rels[rid] = _rel(n, rid, kind, new_master if target is m else target)
        swap[one] = n
        fresh.append(n)
    for rid, (target, kind) in ids.items():
        new_master.rels._rels[rid] = _rel(new_master, rid, kind, swap.get(target, target))
    rid = d.part.relate_to(new_master, "http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideMaster")
    lst = d.part._element.find(qn("p:sldMasterIdLst"))
    top = 2147483648 + 500
    el = etree.SubElement(lst, qn("p:sldMasterId"), id=str(top))
    el.set(qn("r:id"), rid)
    for k, x in enumerate(new_master._element.find(qn("p:sldLayoutIdLst"))):
        x.set("id", str(top + 1 + k))
    new_master._element.set("preserve", "1")
    dress_master(new_master.slide_master, th, name)
    return dict(zip(layouts, fresh))


def _rel(part, rid, kind, target):
    from pptx.opc.constants import RELATIONSHIP_TARGET_MODE as MODE
    from pptx.opc.package import _Relationship
    return _Relationship(part.partname.baseURI, rid, kind, MODE.INTERNAL, target)


def own_layout(d, n, lay):
    """An own layout takes the place of one of the layouts that python-pptx brings and nobody uses."""
    one = d.slide_layouts[8 - n]
    one._element.find(qn("p:cSld")).set("name", lay["n"])
    one._element.attrib.pop("type", None)
    one._element.set("userDrawn", "1")
    one._element.set("preserve", "1")
    if lay.get("hb"):
        one._element.set("showMasterSp", "0")
    for sp in list(one.placeholders):
        if sp.placeholder_format.idx not in (0, 10, 11, 12):
            sp._element.getparent().remove(sp._element)
    t = next(sp for sp in one.placeholders if sp.placeholder_format.idx == 0)
    t.left, t.top, t.width, t.height = Cm(2.33), Cm(1.01), Cm(29.21), Cm(3.68)
    for x in list(t.text_frame._txBody.find(qn("a:lstStyle"))):   # the size and the place of the title come from the master
        x.getparent().remove(x)
    t.text_frame._txBody.find(qn("a:bodyPr")).attrib.pop("anchor", None)
    for k, (kind, place) in enumerate(lay["ph"]):
        x, y, w, h = {"Left": (2.33, 5.07, 14.39, 12.09), "Right": (17.15, 5.07, 14.39, 12.09), "Top": (2.33, 5.07, 29.21, 5.8), "Bottom": (2.33, 11.4, 29.21, 5.8), "Full": (2.33, 5.07, 29.21, 12.09)}[place]
        typ = {"Text": ' type="body"', "Picture": ' type="pic"', "Chart": ' type="chart"', "Table": ' type="tbl"', "Content": ""}[kind]
        sp = etree.fromstring(f'<p:sp {PNS}><p:nvSpPr><p:cNvPr id="{60 + k}" name="{kind} Placeholder {60 + k}"/><p:cNvSpPr><a:spLocks noGrp="1"/></p:cNvSpPr><p:nvPr><p:ph{typ} sz="half" idx="{20 + k}"/></p:nvPr></p:nvSpPr><p:spPr><a:xfrm><a:off x="{Cm(x)}" y="{Cm(y)}"/>'
                              f'<a:ext cx="{Cm(w)}" cy="{Cm(h)}"/></a:xfrm></p:spPr><p:txBody><a:bodyPr/><a:lstStyle/><a:p><a:pPr lvl="0"/><a:r><a:rPr lang="en-GB"/><a:t>{"Click to add text" if kind == "Text" else "Click the icon to add a " + kind.lower() if kind != "Content" else "Click to add content"}</a:t></a:r></a:p></p:txBody></p:sp>')
        one.shapes._spTree.append(sp)
    return one


def to_layout(slide, target):   # the slide follows this layout part
    for rel in slide.part.rels.values():
        if rel.reltype.endswith("/slideLayout"):
            rel._target = target


def looks(d, data, slides):
    ad = data["ad"]
    if ad.get("lays"):
        for k, lay in enumerate(ad["lays"]):
            one = own_layout(d, k, lay)
            for s, n in zip(data["slides"], slides):
                if (s["ex"].get("ad") or {}).get("lay") == lay["n"]:
                    to_layout(n, one.part)
                    body = next((p for p in n.placeholders if p.placeholder_format.idx == 1), None)
                    words = next((k2 for k2, (kind, _) in enumerate(lay["ph"]) if kind in ("Text", "Content")), None)
                    if body is not None and words is not None:
                        ph = body._element.find(".//" + qn("p:ph"))
                        ph.set("idx", str(20 + words))
                        if lay["ph"][words][0] == "Text":
                            ph.set("type", "body")
                    for k2, (kind, _) in enumerate(lay["ph"]):
                        if kind == "Picture" and not s["pics"]:
                            n.shapes._spTree.append(etree.fromstring(f'<p:sp {PNS}><p:nvSpPr><p:cNvPr id="{70 + k2}" name="Picture Placeholder {70 + k2}"/><p:cNvSpPr><a:spLocks noGrp="1"/></p:cNvSpPr><p:nvPr><p:ph type="pic" sz="half" idx="{20 + k2}"/></p:nvPr></p:nvSpPr><p:spPr/></p:sp>'))
    skins = [s["skin"].get("th", "plain") for s in data["slides"]]
    maps = {name: second_master(d, th, name) for name, th in ad.get("ms", [])}
    base = next((t for t, s in zip(skins, data["slides"]) if not (s["ex"].get("ad") or {}).get("mst")), "plain")
    if base in SKINS:
        dress_master(d.slide_master, base)
    for s, n in zip(data["slides"], slides):
        a = s["ex"].get("ad") or {}
        if a.get("mst") in maps:
            to_layout(n, maps[a["mst"]][n.slide_layout.part])
        if a.get("hb") and not a.get("lay"):
            n._element.set("showMasterSp", "0")
    if ad.get("acc1") or ad.get("txt2") or ad.get("tcn"):
        def change(t):
            c = t.find(f".//{qn('a:clrScheme')}")
            if ad.get("tcn"):
                c.set("name", ad["tcn"])
            for key, tag in (("acc1", "accent1"), ("txt2", "dk2")):
                if ad.get(key):
                    el = c.find(qn("a:" + tag))
                    for x in list(el):
                        el.remove(x)
                    etree.SubElement(el, qn("a:srgbClr"), val=ACCENT[ad[key]])
        theme_xml(d.slide_master, change)


DECK.append(looks)


# Section 3: fills, effects, picture colours, and the fish drawing
def png(svg, wide=900):
    import io
    return io.BytesIO(subprocess.run(["rsvg-convert", "-w", str(wide)], input=svg.encode(), capture_output=True, check=True).stdout)


def fish_svg(body="#f59e0b", fins="#f59e0b"):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 90 60" width="900" height="600"><path d="M60 30L86 12V48Z" fill="{fins}" stroke="#1f2937" stroke-width="2"/><path d="M30 14Q40 0 52 14Z" fill="{fins}" stroke="#1f2937" stroke-width="2"/>'
            f'<ellipse cx="36" cy="31" rx="32" ry="19" fill="{body}" stroke="#1f2937" stroke-width="2"/><circle cx="18" cy="27" r="3.5" fill="#1f2937"/></svg>')


FISH = {"orange": "#f59e0b", "red": "#dc2626", "blue": "#2563eb", "green": "#16a34a", "purple": "#7e22ce", "yellow": "#fde047", "grey": "#94a3b8"}


def fish(s, p):
    a = p.get("ad", {})
    x, y, w, h = p["x"], p["y"], p["w"], p["h"]
    body, fins = FISH[a.get("p1", "orange")], FISH[a.get("p2", "orange")]
    if not a.get("cv"):   # a real .svg picture, with a .png for older programs
        from pptx.opc.package import Part
        from pptx.opc.packuri import PackURI
        o = s.shapes.add_picture(png(fish_svg()), Cm(x), Cm(y), Cm(w), Cm(h))
        n = len(list(s.part.package.iter_parts()))
        part = Part(PackURI(f"/ppt/media/drawing{n}.svg"), "image/svg+xml", s.part.package, fish_svg().encode())
        rid = s.part.relate_to(part, "http://schemas.openxmlformats.org/officeDocument/2006/relationships/image")
        blip = o._element.find(".//" + qn("a:blip"))
        blip.append(etree.fromstring('<a:extLst xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"><a:ext uri="{96DAC541-7B7A-43D3-8B79-37D633B846F1}"><asvg:svgBlip xmlns:asvg="http://schemas.microsoft.com/office/drawing/2016/SVG/main" '
                                     f'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" r:embed="{rid}"/></a:ext></a:extLst>'))
        return o
    g = s.shapes.add_group_shape()
    u = lambda v, k: Cm((x if k == "x" else y) + v / (90 if k == "x" else 60) * (w if k == "x" else h))   # noqa: E731
    for pts, col, nm in (([(60, 30), (86, 12), (86, 48)], fins, "Tail"), ([(30, 14), (41, 5), (52, 14)], fins, "Fin")):
        b = g.shapes.build_freeform(u(pts[0][0], "x"), u(pts[0][1], "y"), scale=1.0)
        b.add_line_segments([(u(a1, "x"), u(b1, "y")) for a1, b1 in pts[1:]], close=True)
        f = b.convert_to_shape()
        f.name = nm
        f.fill.solid()
        f.fill.fore_color.rgb = RGBColor.from_string(col[1:].upper())
    for cx, cy, rx, ry, col, nm in ((36, 31, 32, 19, body, "Body"), (18, 27, 3.5, 3.5, "#1f2937", "Eye")):
        f = g.shapes.add_shape(MSO_SHAPE.OVAL, u(cx - rx, "x"), u(cy - ry, "y"), Cm(2 * rx / 90 * w), Cm(2 * ry / 60 * h))
        f.name = nm
        f.fill.solid()
        f.fill.fore_color.rgb = RGBColor.from_string(col[1:].upper())
    return g


OWN["fishsvg"] = fish
WOOD = '<svg xmlns="http://www.w3.org/2000/svg" width="120" height="32" viewBox="0 0 60 16"><rect width="60" height="16" fill="#8a5a2b"/><path d="M0 4C20 0 40 8 60 4M0 12C20 8 40 16 60 12" fill="none" stroke="#5c3a17" stroke-width="2"/></svg>'
CANVAS = '<svg xmlns="http://www.w3.org/2000/svg" width="32" height="32" viewBox="0 0 4 4"><rect width="4" height="4" fill="#57534e"/><path d="M0 0H4M0 0V4" stroke="#78716c" stroke-width="1.2"/></svg>'
WAVES = '<svg xmlns="http://www.w3.org/2000/svg" width="480" height="240" viewBox="0 0 48 24"><rect width="48" height="24" fill="#0369a1"/><path d="M0 4Q4 0 8 4T16 4T24 4T32 4T40 4T48 4M0 12Q4 8 8 12T16 12T24 12T32 12T40 12T48 12M0 20Q4 16 8 20T16 20T24 20T32 20T40 20T48 20" fill="none" stroke="#bae6fd" stroke-width="1.2"/></svg>'


def effects(o, p, s, d, all_):
    a = p.get("ad") or {}
    if not a or p.get("chart") or p.get("table"):
        return
    pr = o._element.find(qn("p:spPr"))
    if pr is None:
        return
    fill = PAINTS.get(p.get("fill") or "teal")
    kids = {k: pr.find(qn("a:" + k)) for k in ("solidFill", "noFill", "ln")}

    def new_fill(xml):
        for k in ("solidFill", "noFill"):
            if kids[k] is not None:
                pr.remove(kids[k])
        el = etree.fromstring(xml)
        (kids["ln"].addprevious(el) if kids["ln"] is not None else pr.append(el))
        return el
    alpha = f'<a:alpha val="{round(1000 * (100 - a["tr"]))}"/>' if a.get("tr") else ""
    if a.get("fk") == "grad":
        new_fill(f'<a:gradFill {PNS} rotWithShape="1"><a:gsLst><a:gs pos="0"><a:srgbClr val="{fill}"><a:lumMod val="40000"/><a:lumOff val="60000"/>{alpha}</a:srgbClr></a:gs><a:gs pos="100000"><a:srgbClr val="{fill}">{alpha}</a:srgbClr></a:gs></a:gsLst><a:lin ang="5400000" scaled="0"/></a:gradFill>')
    elif a.get("fk") in ("wood", "canvas", "waves"):
        _, rid = s.part.get_or_add_image_part(png({"wood": WOOD, "canvas": CANVAS, "waves": WAVES}[a["fk"]], 480 if a["fk"] == "waves" else 120))
        how = "<a:stretch><a:fillRect/></a:stretch>" if a["fk"] == "waves" else '<a:tile tx="0" ty="0" sx="100000" sy="100000" flip="none" algn="tl"/>'
        new_fill(f'<a:blipFill {PNS} dpi="0" rotWithShape="1"><a:blip r:embed="{rid}"/><a:srcRect/>{how}</a:blipFill>')
    elif alpha:
        new_fill(f'<a:solidFill {PNS}><a:srgbClr val="{fill}">{alpha}</a:srgbClr></a:solidFill>')
    shadow = {"outer": '<a:outerShdw blurRad="50800" dist="38100" dir="2700000" algn="tl" rotWithShape="0"><a:prstClr val="black"><a:alpha val="40000"/></a:prstClr></a:outerShdw>', "inner": '<a:innerShdw blurRad="63500" dist="50800" dir="2700000"><a:prstClr val="black"><a:alpha val="50000"/></a:prstClr></a:innerShdw>',
              "persp": '<a:outerShdw blurRad="76200" dir="13500000" sy="23000" kx="1200000" algn="br" rotWithShape="0"><a:prstClr val="black"><a:alpha val="20000"/></a:prstClr></a:outerShdw>'}.get(a.get("sh"))
    if shadow:
        pr.append(etree.fromstring(f"<a:effectLst {PNS}>{shadow}</a:effectLst>"))
    if a.get("d3") == "bevel":
        pr.append(etree.fromstring(f'<a:sp3d {PNS}><a:bevelT w="139700" h="139700"/></a:sp3d>'))
    elif a.get("d3") in ("depth", "rot"):
        cam = "perspectiveContrastingRightFacing" if a["d3"] == "rot" else "isometricOffAxis1Right"
        pr.append(etree.fromstring(f'<a:scene3d {PNS}><a:camera prst="{cam}"/><a:lightRig rig="threePt" dir="t"/></a:scene3d>'))
        if a["d3"] == "depth":
            pr.append(etree.fromstring(f'<a:sp3d {PNS} extrusionH="254000"/>'))
    blip = o._element.find(".//" + qn("a:blip")) if p.get("pic") else None
    if blip is not None and p["pic"] not in OWN:
        x = {"gray": "<a:grayscl/>", "bw": '<a:biLevel thresh="50000"/>', "wash": '<a:lum bright="70000" contrast="-70000"/>', "sepia": '<a:duotone><a:prstClr val="black"/><a:srgbClr val="D9C3A5"><a:tint val="50000"/><a:satMod val="180000"/></a:srgbClr></a:duotone>'}.get(a.get("rc"), "")
        if (a.get("br") or a.get("ct")) and a.get("rc") != "wash":
            x += f'<a:lum bright="{round(a.get("br", 0) * 1000)}" contrast="{round(a.get("ct", 0) * 1000)}"/>'
        for el in etree.fromstring(f"<x {PNS}>{x}</x>"):
            blip.append(el)


OBJECT.append(effects)


# Section 4: a SmartArt diagram is drawn as a group of normal shapes (what Convert to Shapes makes), and connectors are joined to their shapes
def smart(s, p):
    a, st = p["lay"], p.get("ad", {}).get("ss", "simple")
    g = s.shapes.add_group_shape()
    at = lambda x, y: (Cm(p["x"] + x), Cm(p["y"] + y))   # noqa: E731
    for x0, y0, x1, y1, head_ in a["l"]:
        o = g.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, *at(x0, y0), *at(x1, y1))
        o.line.color.rgb, o.line.width = RGBColor.from_string("64748B"), Pt(4 if head_ else 2)
        if head_:
            etree.SubElement(o.line._get_or_add_ln(), qn("a:tailEnd"), type="triangle")
    for b in a["b"]:
        x, y = at(b["x"], b["y"])
        if b.get("cut"):
            pts = [(b["x"] + b["w"] * c, b["y"] + (0 if k < 2 else b["h"])) for k, c in enumerate(b["cut"])]
            if pts[0] == pts[1]:
                pts = pts[1:]
            f = g.shapes.build_freeform(*at(*pts[0]), scale=1.0)
            f.add_line_segments([at(*q) for q in pts[1:]], close=True)
            o = f.convert_to_shape()
        else:
            o = g.shapes.add_shape(MSO_SHAPE.RECTANGLE if b.get("pale") else MSO_SHAPE.ROUNDED_RECTANGLE, x, y, Cm(b["w"]), Cm(b["h"]))
            if not b.get("pale"):
                o.adjustments[0] = 0.08
        o._element.find(qn("p:style")).find(qn("a:effectRef")).set("idx", "0")
        o.fill.solid()
        o.fill.fore_color.rgb = RGBColor.from_string("E2E8F0" if b.get("pale") else b["col"][1:].upper())
        if st == "white" or b.get("cut"):
            o.line.color.rgb, o.line.width = RGBColor.from_string("FFFFFF"), Pt(2)
        else:
            o.line.fill.background()
        if st == "three" and not b.get("pale"):
            o._element.find(qn("p:spPr")).append(etree.fromstring(f'<a:sp3d {PNS}><a:bevelT w="101600" h="63500"/></a:sp3d>'))
        o.text_frame.word_wrap = not b.get("cut")
        o.text_frame.text = "\n".join([b["t"]] * bool(b["t"]) + ["\u2022 " + k["t"] for k in b.get("kids") or []])
        for k, para in enumerate(o.text_frame.paragraphs):
            para.alignment = PP_ALIGN.LEFT if b.get("pale") or k else PP_ALIGN.CENTER
            for run in para.runs:
                run.font.size, run.font.color.rgb = Pt(a["size"]), RGBColor.from_string("1F2937" if b.get("pale") else "FFFFFF")
                run._r.get_or_add_rPr().set("lang", "en-GB")
    return g


OWN["smart"] = smart
SITE = {"t": 0, "l": 1, "b": 2, "r": 3}   # the connection points of our shapes, in the order of PowerPoint


def connectors(slide, s, shapes, n, d):
    by_id = {p.get("id"): shapes.get(nm) for p, nm in zip(s["pics"], s["names"]) if p.get("shape") and p["shape"] not in ("line", "arrow", "text")}
    for p, nm in zip(s["pics"], s["names"]):
        c = (p.get("ad") or {}).get("cn")
        if not c:
            continue
        el = shapes[nm]._element
        cp = el.find(".//" + qn("p:cNvCxnSpPr"))
        for k, tag in (("a", "stCxn"), ("b", "endCxn")):
            if c.get(k):
                etree.SubElement(cp, qn("a:" + tag), id=str(by_id[c[k][0]].shape_id), idx=str(SITE[c[k][1]]))
        if p.get("route"):
            bend(el, [(q["x"], q["y"]) for q in p["route"]], p["ad"]["cs"], c)


def bend(el, r, kind, c):   # the geometry of an elbow or a curved connector, as PowerPoint writes it
    (x0, y0), (x1, y1) = r[0], r[-1]
    name = ("bent" if kind == "elbow" else "curved") + f"Connector{len(r) - 1}"   # 2: one corner, 3: two corners
    flat = abs(r[1][1] - y0) < 0.01
    w, h, cx, cy = abs(x1 - x0), abs(y1 - y0), (x0 + x1) / 2, (y0 + y1) / 2
    x = el.find(".//" + qn("a:xfrm"))
    for k in ("rot", "flipH", "flipV"):
        x.attrib.pop(k, None)
    if flat:
        if x1 < x0:
            x.set("flipH", "1")
        if y1 < y0:
            x.set("flipV", "1")
        bw, bh = w, h
        adj = (r[1][0] - x0) / (x1 - x0) if abs(x1 - x0) > 0.01 else (r[1][0] - x0) / 0.0353
    else:   # the box lies on its side
        right, down = x1 >= x0, y1 >= y0
        x.set("rot", "16200000" if right else "5400000")
        if right == down:
            x.set("flipH", "1")
        bw, bh = h, w
        adj = (r[1][1] - y0) / (y1 - y0) if abs(y1 - y0) > 0.01 else (r[1][1] - y0) / 0.0353
    bw = max(bw, 0.0353)
    x.find(qn("a:off")).set("x", str(Cm(cx - bw / 2))), x.find(qn("a:off")).set("y", str(Cm(cy - bh / 2)))
    x.find(qn("a:ext")).set("cx", str(Cm(bw))), x.find(qn("a:ext")).set("cy", str(Cm(bh)))
    g = el.find(".//" + qn("a:prstGeom"))
    g.set("prst", name)
    av = g.find(qn("a:avLst"))
    if av is None:
        av = etree.SubElement(g, qn("a:avLst"))
    if len(r) == 4:
        etree.SubElement(av, qn("a:gd"), name="adj1", fmla=f"val {round(adj * 100000)}")


SLIDE.append(connectors)


# Section 5: combo charts, the secondary axis, gap width, pictures in columns, the plot area and the chart area
AREA = {"pyellow": "FFF6CC", "pblue": "DBEAFE", "pgreen": "DCFCE7", "pgrey": "E5E7EB"}
CNS = 'xmlns:c="http://schemas.openxmlformats.org/drawingml/2006/chart" xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"'
ART = {"berry": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><circle cx="50" cy="58" r="38" fill="#ea580c"/><path d="M50 22L30 8L46 10L50 0L56 10L72 8Z" fill="#166534"/><circle cx="36" cy="48" r="7" fill="#fdba74"/></svg>',
       "drop": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><path d="M50 4C70 40 86 56 86 78A36 36 0 0 1 14 78C14 56 30 40 50 4Z" fill="#0369a1" transform="scale(1 0.86)"/></svg>',
       "fishy": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 60" preserveAspectRatio="none"><g transform="scale(1 0.6)"><path d="M4 50C24 6 66 6 78 44L98 14V86L78 56C66 94 24 94 4 50Z" fill="#c2570c"/><circle cx="24" cy="40" r="5" fill="#ffffff"/></g></svg>'}


def chart_looks(o, p, s, d, all_):
    a = p.get("ad") or {}
    if not p.get("chart") or not a:
        return
    ch = o.chart
    space = ch._chartSpace
    plot = space.find(".//" + qn("c:plotArea"))
    bars = plot.find(qn("c:barChart"))
    x = lambda xml: etree.fromstring(xml.replace("CNS", CNS))   # noqa: E731
    ser = bars.findall(qn("c:ser"))

    def look(se, xml, after=("c:tx",)):   # spPr of a series
        old = se.find(qn("c:spPr"))
        if old is not None:
            se.remove(old)
        se.find(qn("c:tx")).addnext(x(f"<c:spPr CNS>{xml}</c:spPr>"))
    if "gw" in a or "ov" in a:
        ch.plots[0].gap_width = int(a.get("gw", 219))
        ch.plots[0].overlap = int(a.get("ov", -27))
    if a.get("gr") == "off":
        ch.value_axis.has_major_gridlines = False
    if a.get("hl"):
        look(ser[0], '<a:solidFill><a:srgbClr val="94A3B8"/></a:solidFill>')
        spot = ser[0].find(qn("c:invertIfNegative"))
        (spot if spot is not None else ser[0].find(qn("c:spPr"))).addnext(x(f'<c:dPt CNS><c:idx val="{int(a["hl"]) - 1}"/><c:invertIfNegative val="0"/><c:bubble3D val="0"/><c:spPr><a:solidFill><a:srgbClr val="C2410C"/></a:solidFill></c:spPr></c:dPt>'))
    if a.get("pf"):
        _, rid = ch.part.get_or_add_image_part(png(ART[a["pf"]], 300)) if hasattr(ch.part, "get_or_add_image_part") else (None, image_of(ch.part, png(ART[a["pf"]], 300)))
        look(ser[0], f'<a:blipFill><a:blip r:embed="{rid}"/><a:stretch><a:fillRect/></a:stretch></a:blipFill>')
        spot = ser[0].find(qn("c:invertIfNegative"))
        (spot if spot is not None else ser[0].find(qn("c:spPr"))).addnext(x(f'<c:pictureOptions CNS><c:pictureFormat val="{"stackScale" if a.get("pm") == "scale" else a.get("pm", "stretch")}"/>{"<c:pictureStackUnit val='1'/>" if a.get("pm") == "scale" else ""}</c:pictureOptions>'))
    second = a.get("a2") == "s"
    if a.get("s2") == "line" or second:
        two = ser[1]
        bars.remove(two)
        inv = two.find(qn("c:invertIfNegative"))
        line = a.get("s2") == "line"
        ids = ["50010", "50020"] if second else [e.get("val") for e in bars.findall(qn("c:axId"))]
        ax = "".join(f'<c:axId val="{i}"/>' for i in ids)
        if line:
            if inv is not None:
                two.remove(inv)
            look(two, '<a:ln w="34925" cap="rnd"><a:solidFill><a:srgbClr val="C2570C"/></a:solidFill><a:round/></a:ln>')
            two.find(qn("c:spPr")).addnext(x('<c:marker CNS><c:symbol val="circle"/><c:size val="8"/><c:spPr><a:solidFill><a:srgbClr val="C2570C"/></a:solidFill></c:spPr></c:marker>'))
            two.append(x('<c:smooth CNS val="0"/>'))
            g = x(f'<c:lineChart CNS><c:grouping val="standard"/><c:varyColors val="0"/><c:marker val="1"/>{ax}</c:lineChart>')
        else:
            g = x(f'<c:barChart CNS><c:barDir val="col"/><c:grouping val="clustered"/><c:varyColors val="0"/><c:gapWidth val="{int(a.get("gw", 219))}"/>{ax}</c:barChart>')
        g.find(qn("c:varyColors")).addnext(two)
        bars.addnext(g)
        if second:
            title = f'<c:title><c:tx><c:rich><a:bodyPr rot="-5400000" vert="horz"/><a:lstStyle/><a:p><a:pPr><a:defRPr/></a:pPr><a:r><a:rPr lang="en-GB"/><a:t>{a["x2"]}</a:t></a:r></a:p></c:rich></c:tx><c:overlay val="0"/></c:title>' if a.get("x2") else ""
            last = plot.findall(qn("c:valAx"))[-1]
            v = x(f'<c:valAx CNS><c:axId val="50020"/><c:scaling><c:orientation val="minMax"/><c:min val="0"/></c:scaling><c:delete val="0"/><c:axPos val="r"/>{title}<c:numFmt formatCode="General" sourceLinked="0"/><c:majorTickMark val="out"/><c:minorTickMark val="none"/><c:tickLblPos val="nextTo"/><c:crossAx val="50010"/><c:crosses val="max"/><c:crossBetween val="between"/></c:valAx>')
            c = x('<c:catAx CNS><c:axId val="50010"/><c:scaling><c:orientation val="minMax"/></c:scaling><c:delete val="1"/><c:axPos val="b"/><c:majorTickMark val="out"/><c:minorTickMark val="none"/><c:tickLblPos val="nextTo"/><c:crossAx val="50020"/><c:crosses val="autoZero"/><c:auto val="1"/><c:lblAlgn val="ctr"/><c:lblOffset val="100"/><c:noMultiLvlLbl val="0"/></c:catAx>')
            last.addnext(v)
            v.addnext(c)
    fill = lambda col: f'<c:spPr CNS><a:solidFill><a:srgbClr val="{col}"/></a:solidFill></c:spPr>'   # noqa: E731
    if a.get("pb"):
        plot.append(x(fill(AREA[a["pb"]])))
    if a.get("cb"):
        space.find(qn("c:chart")).addnext(x(fill(AREA[a["cb"]])))


def image_of(part, blob):
    from pptx.parts.image import Image, ImagePart
    ip = ImagePart.new(part.package, Image.from_file(blob))
    return part.relate_to(ip, "http://schemas.openxmlformats.org/officeDocument/2006/relationships/image")


OBJECT.append(chart_looks)


# Section 6: embedded and linked Excel files, a file as an icon, and the files that a learner needs for the practice
def workbook(cells):
    import io
    from openpyxl import Workbook
    from openpyxl.styles import Font, PatternFill
    wb = Workbook()
    ws = wb.active
    for r, row in enumerate(cells, 1):
        for c, v in enumerate(row, 1):
            x = ws.cell(r, c, float(v) if re.fullmatch(r"\d+\.\d+", v) else int(v) if v.isdigit() else v)
            if r == 1:
                x.font, x.fill = Font(bold=True, color="FFFFFF"), PatternFill("solid", fgColor="14532D")
            ws.column_dimensions[x.column_letter].width = 18
    b = io.BytesIO()
    wb.save(b)
    return b.getvalue()


def outline_doc(rows):
    import io
    from docx import Document
    d = Document()
    d.core_properties.author = "ComputeLounge"
    for words, lv in rows:
        d.add_paragraph(words, style=f"Heading {lv}" if lv else "Normal")
    b = io.BytesIO()
    d.save(b)
    return b.getvalue()


def cells_svg(cells, w, h):   # what the slide shows of a worksheet
    n, cw, ch = len(cells[0]), w * 40 / len(cells[0]), h * 40 / len(cells)
    esc = lambda s: s.replace("&", "&amp;").replace("<", "&lt;")   # noqa: E731
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w * 40:g} {h * 40:g}" font-family="Arial">']
    for r, row in enumerate(cells):
        for c, v in enumerate(row[:n]):
            num = r and re.fullmatch(r"[\d.,% ]+", v)
            out.append(f'<rect x="{c * cw:g}" y="{r * ch:g}" width="{cw:g}" height="{ch:g}" fill="{"#ffffff" if r else "#14532d"}" stroke="#94a3b8" stroke-width="2"/><text x="{(c + 1) * cw - 14 if num else c * cw + 14:g}" y="{r * ch + ch * 0.66:g}" font-size="{ch * 0.42:g}" text-anchor="{"end" if num else "start"}" '
                       f'fill="{"#1f2937" if r else "#ffffff"}"{"" if r else " font-weight=\'700\'"}>{esc(v)}</text>')
    return "".join(out) + "</svg>"


def icon_svg(name):
    word = name.endswith(".docx")
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" font-family="Arial"><path d="M26 6H62L78 22V70H26Z" fill="#ffffff" stroke="#475569" stroke-width="3"/><path d="M62 6V22H78" fill="none" stroke="#475569" stroke-width="3"/><rect x="16" y="32" width="38" height="28" fill="{"#1d4ed8" if word else "#15803d"}"/>'
            f'<text x="35" y="53" font-size="21" font-weight="700" text-anchor="middle" fill="#ffffff">{"W" if word else "X"}</text><text x="50" y="90" font-size="{min(15, 165 / len(name)):g}" text-anchor="middle" fill="#1f2937">{name}</text></svg>')


NOW = {}   # the project that is being written: its ad


def sheet(s, p):
    import io
    from pptx.enum.shapes import PROG_ID
    a = p["ad"]
    name, icon = a["xf"], a.get("xi") or not a.get("xd")
    word = name.endswith(".docx")
    look = png(icon_svg(name) if icon else cells_svg(a["xd"], p["w"], p["h"]), 600 if icon else 1200)
    place = [Cm(p[k]) for k in "xywh"]
    if a.get("xm") == "pic":
        return s.shapes.add_picture(look, *place)
    data = outline_doc(NOW.get("wo", {}).get(name) or [(name.rsplit(".", 1)[0].capitalize(), 1), ("Wear a helmet.", 0), ("Bring the bike back before six.", 0)]) if word else workbook(a["xd"])
    o = s.shapes.add_ole_object(io.BytesIO(data), PROG_ID.DOCX if word else PROG_ID.XLSX, *place, icon_file=look)
    ole = o._element.find(".//" + qn("p:oleObj"))
    if not icon:
        ole.attrib.pop("showAsIcon", None)
    if a.get("xm") == "link":
        ole.remove(ole.find(qn("p:embed")))
        old = ole.get(qn("r:id"))
        rid = s.part.relate_to("file:///" + name, "http://schemas.openxmlformats.org/officeDocument/2006/relationships/oleObject", is_external=True)
        ole.set(qn("r:id"), rid)
        ole.insert(0, etree.fromstring(f'<p:link {PNS}' + ('' if a.get("xu") == "man" else ' updateAutomatic="1"') + "/>"))
        s.part.drop_rel(old) if old != rid else None
    return o


OWN["sheet"] = sheet


def learner_files(n, ad):   # section-6-tickets.xlsx and so on: the files that the project uses
    for name, cells in (ad.get("fl") or {}).items():
        (OUT / f"section-{n}-{name}").write_bytes(workbook(cells))
    for name in ad.get("wf") or []:
        (OUT / f"section-{n}-{name}").write_bytes(outline_doc([(name.rsplit(".", 1)[0].capitalize(), 1), ("Wear a helmet.", 0), ("Bring the bike back before six.", 0)]))
    for name, rows in (ad.get("wo") or {}).items():
        (OUT / f"section-{n}-{name}").write_bytes(outline_doc(rows))
    for name, slides in (ad.get("op") or {}).items():
        d = new_deck(name.rsplit(".", 1)[0].replace("-", " ").capitalize())
        for x in slides:
            add(d, LAYS[x["layout"]], x["title"], x.get("body") or ([x["subtitle"]] if x.get("subtitle") else []), [])
        basic.save(d, f"section-{n}-{name}")


# Section 7: the Animation Pane as p:timing, and Morph
FX = {"appear": ("entr", 1, 0), "fade": ("entr", 10, 0), "fly": ("entr", 2, 4), "wipe": ("entr", 22, 8), "zoom": ("entr", 23, 16), "pulse": ("emph", 26, 0), "spin": ("emph", 8, 0), "grow": ("emph", 6, 0), "color": ("emph", 1, 2), "gone": ("exit", 1, 0), "out": ("exit", 10, 0), "flyout": ("exit", 2, 4)}


def path_of(e):   # as pathOf() in js/powerpoint-advanced.js, in parts of the slide
    import math
    x, y = e["x"] / 33.87, e["x"] / 19.05
    one = {"right": (x, 0), "left": (-x, 0), "up": (0, -y), "down": (0, y)}.get(e["t"])
    if one:
        return f"M 0 0 L {one[0]:.5f} {one[1]:.5f} E"
    pts = [i / 24 * math.pi * (2 if e["t"] == "loop" else 1) for i in range(1, 25)]
    pts = [(x / 2 * math.sin(a), y / 2 * (1 - math.cos(a))) if e["t"] == "loop" else (x / 2 * (1 - math.cos(a)), -y / 3 * math.sin(a)) for a in pts]
    return "M 0 0 " + " ".join(f"L {a:.5f} {b:.5f}" for a, b in pts) + " E"


def timeline(slide, s, shapes, n, d):
    ad = (s.get("ex") or {}).get("ad") or {}
    if ad.get("mo"):
        for nm, o in shapes.items():
            name_it(o, "!!" + nm)
        op = {"word": "byWord", "chr": "byChar"}.get(ad.get("me"), "byObject")
        ms = round(ad.get("md", 2) * 1000)
        slide._element.append(etree.fromstring(f'<mc:AlternateContent xmlns:mc="http://schemas.openxmlformats.org/markup-compatibility/2006" {PNS}><mc:Choice xmlns:p159="http://schemas.microsoft.com/office/powerpoint/2015/09/main" Requires="p159"><p:transition spd="slow" xmlns:p14="http://schemas.microsoft.com/office/powerpoint/2010/main" p14:dur="{ms}">'
                                               f'<p159:morph option="{op}"/></p:transition></mc:Choice><mc:Fallback><p:transition spd="slow"><p:fade/></p:transition></mc:Fallback></mc:AlternateContent>'))
    if not ad.get("tl"):
        return
    c = [2]

    def nid():
        c[0] += 1
        return c[0]
    clicks, builds, group = [], [], {}
    for e in ad["tl"]:
        obj = slide.placeholders[1] if e["w"] == "Content" else slide.placeholders[0] if e["w"] == "Title" else shapes[e["w"]]
        pic = dict(zip(s["names"], s["pics"])).get(e["w"], {})
        text = e["w"] in ("Content", "Title") or pic.get("shape") and pic["shape"] not in ("line", "arrow")
        grp = group[e["w"]] = group.get(e["w"], -1) + 1
        parts = [None]
        if e.get("g") == "para":
            parts = [f'<p:txEl><p:pRg st="{k}" end="{k}"/></p:txEl>' for k in range(len(obj.text_frame.paragraphs))]
        elif pic.get("chart") and e.get("g"):
            size = len(pic["data"][0]) - 1 if e["g"] == "series" else len(pic["data"]) - 1
            parts = [f'<p:graphicEl><a:chart seriesIdx="{k if e["g"] == "series" else -3}" categoryIdx="{-3 if e["g"] == "series" else k}" bldStep="{"series" if e["g"] == "series" else "category"}"/></p:graphicEl>' for k in range(size)]
        if text:
            builds.append(f'<p:bldP spid="{obj.shape_id}" grpId="{grp}"' + (" build='p'" if e.get("g") == "para" else "" if e["w"] in ("Content", "Title") else ' animBg="1"') + "/>")
        elif pic.get("chart"):
            builds.append(f'<p:bldGraphic spid="{obj.shape_id}" grpId="{grp}">' + (f'<p:bldSub><a:bldChart bld="{"series" if e["g"] == "series" else "category"}" animBg="0"/></p:bldSub>' if e.get("g") else "<p:bldAsOne/>") + "</p:bldGraphic>")
        for k, part in enumerate(parts):
            how = "click" if k and e["s"] == "with" else e["s"]
            if how == "click" or not clicks:
                clicks.append({"auto": how != "click", "groups": [[0, []]], "at": 0, "end": 0})
            q = clicks[-1]
            if how == "after" and q["groups"][-1][1]:
                q["at"] = q["end"]
                q["groups"].append([q["at"], []])
            q["groups"][-1][1].append((e, obj.shape_id, part, how, grp if text or pic.get("chart") else None))
            q["end"] = max(q["end"], q["at"] + round((e["d"] + e["u"]) * 1000))
    out = []
    for q in clicks:
        a = nid()
        begin = '<p:cond delay="indefinite"/>' + ('<p:cond evt="onBegin" delay="0"><p:tn val="2"/></p:cond>' if q["auto"] else "")
        body = ""
        for at, effects_ in q["groups"]:
            b = nid()
            body += f'<p:par><p:cTn id="{b}" fill="hold"><p:stCondLst><p:cond delay="{at}"/></p:stCondLst><p:childTnLst>' + "".join(one_effect(nid, *x) for x in effects_) + "</p:childTnLst></p:cTn></p:par>"
        out.append(f'<p:par><p:cTn id="{a}" fill="hold"><p:stCondLst>{begin}</p:stCondLst><p:childTnLst>{body}</p:childTnLst></p:cTn></p:par>')
    slide._element.append(etree.fromstring(f'<p:timing {PNS}><p:tnLst><p:par><p:cTn id="1" dur="indefinite" restart="never" nodeType="tmRoot"><p:childTnLst><p:seq concurrent="1" nextAc="seek"><p:cTn id="2" dur="indefinite" nodeType="mainSeq"><p:childTnLst>{"".join(out)}</p:childTnLst></p:cTn>'
                                           '<p:prevCondLst><p:cond evt="onPrev" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:prevCondLst><p:nextCondLst><p:cond evt="onNext" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:nextCondLst></p:seq></p:childTnLst></p:cTn></p:par></p:tnLst>'
                                           + (f'<p:bldLst>{"".join(builds)}</p:bldLst>' if builds else "") + "</p:timing>"))


def one_effect(nid, e, spid, part, how, grp):
    c, ms = nid(), max(1, round(e["u"] * 1000))
    what = f'<p:tgtEl><p:spTgt spid="{spid}">{part or ""}</p:spTgt></p:tgtEl>' if part else f'<p:tgtEl><p:spTgt spid="{spid}"/></p:tgtEl>'
    attr = lambda *a: "<p:attrNameLst>" + "".join(f"<p:attrName>{x}</p:attrName>" for x in a) + "</p:attrNameLst>"   # noqa: E731
    show = lambda v, at=0: f'<p:set><p:cBhvr><p:cTn id="{nid()}" dur="1" fill="hold"><p:stCondLst><p:cond delay="{at}"/></p:stCondLst></p:cTn>{what}{attr("style.visibility")}</p:cBhvr><p:to><p:strVal val="{v}"/></p:to></p:set>'   # noqa: E731
    move = lambda name, a, b: (f'<p:anim calcmode="lin" valueType="num"><p:cBhvr additive="base"><p:cTn id="{nid()}" dur="{ms}" fill="hold"/>{what}{attr(name)}</p:cBhvr><p:tavLst><p:tav tm="0"><p:val><p:strVal val="{a}"/></p:val></p:tav><p:tav tm="100000"><p:val><p:strVal val="{b}"/></p:val></p:tav></p:tavLst></p:anim>')   # noqa: E731
    t = e["t"]
    kind, preset, sub = FX.get(t, ("path", 0, 0))
    x = show("visible") if kind == "entr" else ""
    if t == "fade":
        x += f'<p:animEffect transition="in" filter="fade"><p:cBhvr><p:cTn id="{nid()}" dur="{ms}"/>{what}</p:cBhvr></p:animEffect>'
    elif t == "wipe":
        x += f'<p:animEffect transition="in" filter="wipe(left)"><p:cBhvr><p:cTn id="{nid()}" dur="{ms}"/>{what}</p:cBhvr></p:animEffect>'
    elif t == "fly":
        x += move("ppt_x", "#ppt_x", "#ppt_x") + move("ppt_y", "1+#ppt_h/2", "#ppt_y")
    elif t == "zoom":
        x += move("ppt_w", "0", "#ppt_w") + move("ppt_h", "0", "#ppt_h")
    elif t == "pulse":
        x = (f'<p:animEffect transition="out" filter="fade"><p:cBhvr><p:cTn id="{nid()}" dur="{ms}" tmFilter="0, 0; .2, .5; .8, .5; 1, 0"/>{what}</p:cBhvr></p:animEffect><p:animScale><p:cBhvr><p:cTn id="{nid()}" dur="{ms // 2 or 1}" autoRev="1" fill="hold"/>{what}</p:cBhvr><p:by x="105000" y="105000"/></p:animScale>')
    elif t == "spin":
        x = f'<p:animRot by="21600000"><p:cBhvr><p:cTn id="{nid()}" dur="{ms}" fill="hold"/>{what}{attr("r")}</p:cBhvr></p:animRot>'
    elif t == "grow":
        x = f'<p:animScale><p:cBhvr><p:cTn id="{nid()}" dur="{ms}" fill="hold"/>{what}</p:cBhvr><p:by x="150000" y="150000"/></p:animScale>'
    elif t == "color":
        x = (f'<p:animClr clrSpc="rgb" dir="cw"><p:cBhvr><p:cTn id="{nid()}" dur="{ms}" fill="hold"/>{what}{attr("fillcolor")}</p:cBhvr><p:to><a:schemeClr val="accent2"/></p:to></p:animClr>'
             f'<p:set><p:cBhvr><p:cTn id="{nid()}" dur="{ms}" fill="hold"/>{what}{attr("fill.type")}</p:cBhvr><p:to><p:strVal val="solid"/></p:to></p:set><p:set><p:cBhvr><p:cTn id="{nid()}" dur="{ms}" fill="hold"/>{what}{attr("fill.on")}</p:cBhvr><p:to><p:strVal val="true"/></p:to></p:set>')
    elif t == "out":
        x = f'<p:animEffect transition="out" filter="fade"><p:cBhvr><p:cTn id="{nid()}" dur="{ms}"/>{what}</p:cBhvr></p:animEffect>' + show("hidden", ms - 1)
    elif t == "flyout":
        x = move("ppt_x", "ppt_x", "ppt_x") + move("ppt_y", "ppt_y", "1+ppt_h/2") + show("hidden", ms - 1)
    elif t == "gone":
        x = show("hidden")
    elif kind == "path":
        x = f'<p:animMotion origin="layout" path="{path_of(e)}" pathEditMode="relative" ptsTypes=""><p:cBhvr><p:cTn id="{nid()}" dur="{ms}" fill="hold"/>{what}{attr("ppt_x", "ppt_y")}</p:cBhvr></p:animMotion>'
    after = ""
    if e.get("a") == "dim":
        after = f'<p:subTnLst><p:animClr clrSpc="rgb" dir="cw"><p:cBhvr override="childStyle"><p:cTn dur="1" fill="hold" display="0" masterRel="nextClick" afterEffect="1"/>{what}{attr("ppt_c")}</p:cBhvr><p:to><a:srgbClr val="A6A6A6"/></p:to></p:animClr></p:subTnLst>'
    elif e.get("a") in ("hide", "next"):
        when = f'<p:stCondLst><p:cond evt="end" delay="0"><p:tn val="{c}"/></p:cond></p:stCondLst>' if e["a"] == "hide" else ""
        after = f'<p:subTnLst><p:set><p:cBhvr override="childStyle"><p:cTn dur="1" fill="hold" display="0" masterRel="{"sameClick" if when else "nextClick"}" afterEffect="1">{when}</p:cTn>{what}{attr("style.visibility")}</p:cBhvr><p:to><p:strVal val="hidden"/></p:to></p:set></p:subTnLst>'
    return (f'<p:par><p:cTn id="{c}" presetID="{preset}" presetClass="{kind}" presetSubtype="{sub}" fill="hold" {"" if grp is None else f"grpId=\'{grp}\' "}nodeType="{how}Effect"><p:stCondLst><p:cond delay="{round(e["d"] * 1000)}"/></p:stCondLst><p:childTnLst>{x}</p:childTnLst>{after}</p:cTn></p:par>')


SLIDE.append(timeline)


# Section 8: clips with Trim, Fade and Play Across Slides. A 3D model, an online video and a screen recording are pictures: the page says so
MEDIA = {"marblerun": "marble-run.mp4", "windturbine": "wind-turbine.mp4", "puppetshow": "puppet-show.mp4", "finishbell": "finish-bell.mp3", "trainwhistle": "train-whistle.mp3", "drumbeat": "drum-beat.mp3"}
LEN = {"marblerun": 6000, "puppetshow": 5000, "windturbine": 5000}


def media(s, p):
    import make_powerpoint_igcse_practice as igcse
    basic.OUT = OUT   # the import above changed it
    igcse.OUT = ROOT / "images" / "powerpoint-media"
    file, a = MEDIA[p["pic"]], p.get("ad") or {}
    sound = file.endswith(".mp3")
    poster = png((ROOT / "images/powerpoint-media" / ("speaker.svg" if sound else file.replace(".mp4", ".svg"))).read_text(encoding="utf-8"), 100 if sound else 960)
    look = Path("/tmp/ppa-poster.png")
    look.write_bytes(poster.getvalue())
    m = igcse.clip(s, file, p["x"], p["y"], p["w"], p["h"], "auto" if p.get("st") == "auto" or a.get("ac") else "click", p.get("alt", ""), look)
    t = s._element.find(qn("p:timing"))
    node = t.find(".//" + qn("p:cMediaNode"))
    node.set("vol", {"low": "25000", "mid": "50000", "mute": "0"}.get(a.get("vo"), "80000"))
    if a.get("vo") == "mute":
        node.set("mute", "1")
    if a.get("ac"):
        node.set("numSld", str(int(a.get("sa", 999))))
    if a.get("lo"):
        node.find(qn("p:cTn")).set("repeatCount", "indefinite")
    if a.get("t1") or a.get("t2") or a.get("f1") or a.get("f2"):
        el = m._element.find(".//{http://schemas.microsoft.com/office/powerpoint/2010/main}media")
        P14 = 'xmlns:p14="http://schemas.microsoft.com/office/powerpoint/2010/main"'
        if a.get("t1") or a.get("t2"):
            end = LEN[p["pic"]] - round((a.get("t2") or LEN[p["pic"]] / 1000) * 1000)
            el.append(etree.fromstring(f'<p14:trim {P14} st="{round(a.get("t1", 0) * 1000)}" end="{end}"/>'))
        if a.get("f1") or a.get("f2"):
            el.append(etree.fromstring(f'<p14:fade {P14} in="{round(a.get("f1", 0) * 1000)}" out="{round(a.get("f2", 0) * 1000)}"/>'))
    return m


OWN.update({k: media for k in MEDIA})
OWN.update({k: lambda s, p: s.shapes.add_picture(png(p["art"].replace("<svg ", '<svg xmlns="http://www.w3.org/2000/svg" font-family="Arial" ', 1), 1000), *[Cm(p[k]) for k in "xywh"]) for k in ("web", "screenrec", "bottle3", "boat3")})


# Section 9: custom shows, links to them, and Zoom (a picture with a link, as PowerPoint writes it for older versions)
def zoom(s, p):
    a = p["ad"]
    label = a["zn"].replace("&", "&amp;")
    size = min(34, 560 / max(1, len(a["zn"])))
    o = s.shapes.add_picture(png(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 180" font-family="Arial"><rect x="2" y="2" width="316" height="176" fill="#ffffff" stroke="#475569" stroke-width="4"/><text x="160" y="100" font-size="{size:g}" text-anchor="middle" fill="#1f2937">{label}</text></svg>', 800), *[Cm(p[k]) for k in "xywh"])
    ZOOMS.append((o, a))
    return o


OWN["zoom"] = zoom
ZOOMS = []


def shows(d, data, slides):
    titles = [next((r["t"] for r in s["looks"].get("title", [])), "") for s in data["slides"]]
    starts = {(s["ex"].get("ad") or {}).get("sec"): n for n, s in enumerate(data["slides"])}
    for o, a in ZOOMS:
        n = starts.get(a["zn"]) if a.get("zt") == "section" else titles.index(a["zn"])
        o.click_action.target_slide = slides[n]
    ZOOMS.clear()
    cs = data["ad"].get("cw") or []
    if cs:
        ids = {x.get("id"): x.get(qn("r:id")) for x in d.part._element.find(qn("p:sldIdLst"))}
        rid = {s.slide_id: ids[str(s.slide_id)] for s in slides}
        lst = "".join(f'<p:custShow name="{c["n"]}" id="{k}"><p:sldLst>' + "".join(f'<p:sld r:id="{rid[slides[titles.index(t)].slide_id]}"/>' for t in c["s"]) + "</p:sldLst></p:custShow>" for k, c in enumerate(cs))
        d.part._element.find(qn("p:notesSz")).addnext(etree.fromstring(f"<p:custShowLst {PNS}>{lst}</p:custShowLst>"))
    for one, s in zip(slides, data["slides"]):
        for p, nm in zip(s["pics"], s["names"]):
            a = p.get("ad") or {}
            if a.get("cl"):
                k = [c["n"] for c in cs].index(a["cl"])
                o = next(x for x in one.shapes if x.name == nm)
                c = o._element.xpath(".//p:cNvPr")[0]
                c.insert(0, etree.fromstring(f'<a:hlinkClick {PNS} r:id="" action="ppaction://customshow?id={k}{"&amp;return=true" if a.get("cr") else ""}"/>'))


DECK.append(shows)


# Section 10: comments (the classic kind, which every version opens), properties, Mark as Final
def share(d, data, slides):
    from pptx.opc.package import Part
    from pptx.opc.packuri import PackURI
    ad = data["ad"]
    c = d.core_properties
    for key, name in (("pt", "title"), ("pa", "author"), ("pk", "keywords")):
        if key in ad:
            setattr(c, name, ad[key] or "")
    if "pa" in ad and not ad["pa"]:
        c.last_modified_by = ""
    P = d.part.package
    NS = 'xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main" xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"'
    REL = "http://schemas.openxmlformats.org/officeDocument/2006/relationships/"
    who, k = {}, 0
    esc = lambda t: t.replace("&", "&amp;").replace("<", "&lt;")   # noqa: E731
    for n, (one, s) in enumerate(zip(slides, data["slides"]), 1):
        cm = (s["ex"].get("ad") or {}).get("cm") or []
        out = []
        for q, x in enumerate(cm):
            for y in [x, *x.get("r", [])]:
                w = who.setdefault(y["a"], [len(who), 0])
                w[1] += 1
                k += 1
                out.append(f'<p:cm authorId="{w[0]}" dt="2026-03-0{1 + k % 8}T10:0{k % 10}:00.000" idx="{w[1]}"><p:pos x="{10 + q * 40}" y="10"/><p:text>{esc(y["t"])}</p:text></p:cm>')
        if out:
            part = Part(PackURI(f"/ppt/comments/comment{n}.xml"), "application/vnd.openxmlformats-officedocument.presentationml.comments+xml", P, f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><p:cmLst {NS}>{"".join(out)}</p:cmLst>'.encode())
            one.part.relate_to(part, REL + "comments")
    if who:
        lst = "".join(f'<p:cmAuthor id="{i}" name="{esc(a)}" initials="{a[:1]}" lastIdx="{last}" clrIdx="{i}"/>' for a, (i, last) in who.items())
        d.part.relate_to(Part(PackURI("/ppt/commentAuthors.xml"), "application/vnd.openxmlformats-officedocument.presentationml.commentAuthors+xml", P, f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><p:cmAuthorLst {NS}>{lst}</p:cmAuthorLst>'.encode()), REL + "commentAuthors")
    if ad.get("mf"):
        c.content_status = "Final"
        x = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Properties xmlns="http://schemas.openxmlformats.org/officeDocument/2006/custom-properties" xmlns:vt="http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes">'
             '<property fmtid="{D5CDD505-2E9C-101B-9397-08002B2CF9AE}" pid="2" name="_MarkAsFinal"><vt:bool>true</vt:bool></property></Properties>')
        P.relate_to(Part(PackURI("/docProps/custom.xml"), "application/vnd.openxmlformats-officedocument.custom-properties+xml", P, x.encode()), REL + "custom-properties")


DECK.append(share)


def main(n):
    for k in range(2 if n == 11 else 1):   # Section 11 has two practice tests
        data = json.loads(subprocess.run(["node", "scripts/dump_powerpoint_advanced.js", str(n), str(k)], capture_output=True, text=True, check=True, cwd=ROOT).stdout)
        title, more = data["title"].replace("Project: ", ""), "-2" if k else ""
        NOW.clear()
        NOW.update(data["start"]["ad"])
        learner_files(n, data["start"]["ad"])
        build(data["start"], f"{title} (practice)", f"section-{n}-practice{more}.pptx")
        build(data["end"], f"{title} (model answer)", f"section-{n}-model-answer{more}.pptx")


if __name__ == "__main__":
    for a in sys.argv[1:]:
        main(int(a))
