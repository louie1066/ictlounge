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
SHAPES = {"rect": "RECTANGLE", "round": "ROUNDED_RECTANGLE", "oval": "OVAL", "tri": "ISOSCELES_TRIANGLE", "right": "RIGHT_ARROW", "down": "DOWN_ARROW", "star": "STAR_5_POINT", "bubble": "ROUNDED_RECTANGULAR_CALLOUT", "crect": "RECTANGULAR_CALLOUT", "cround": "ROUNDED_RECTANGULAR_CALLOUT", "coval": "OVAL_CALLOUT", "sunny": "SUN"}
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


def main(n):
    data = json.loads(subprocess.run(["node", "scripts/dump_powerpoint_advanced.js", str(n)], capture_output=True, text=True, check=True, cwd=ROOT).stdout)
    title = data["title"].replace("Project: ", "")
    build(data["start"], f"{title} (practice)", f"section-{n}-practice.pptx")
    build(data["end"], f"{title} (model answer)", f"section-{n}-model-answer.pptx")


if __name__ == "__main__":
    for a in sys.argv[1:]:
        main(int(a))
