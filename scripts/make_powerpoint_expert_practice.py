"""Makes the practice files and model answers of PowerPoint Expert in files/powerpoint-expert/. Run: python3 scripts/make_powerpoint_expert_practice.py 1
It uses scripts/make_powerpoint_advanced_practice.py: the same way to write slides, plus the features that only this course has. The data come from scripts/dump_powerpoint_expert.js."""
import json
import subprocess
import sys

import make_powerpoint_advanced_practice as P
from pptx.util import Cm

OUT = P.OUT = P.basic.OUT = P.ROOT / "files" / "powerpoint-expert"
OUT.mkdir(parents=True, exist_ok=True)


def brief_notes(d, data, slides):   # the answers of the forms go in the notes of slide 1, because PowerPoint has no such box
    ad, out = data["ad"], []
    for k, form in ad.get("fm", {}).items():
        v = ad.get("fv", {}).get(k, {})
        out += [form["title"] + ":"] + [f"{f[1]} {v[f[0]] if v.get(f[0]) not in (None, True, '') else 'yes' if v.get(f[0]) is True else '...'}" for f in form["f"]]
    if out:
        tf = slides[0].notes_slide.notes_text_frame
        tf.text = "\n".join(([tf.text] if tf.text else []) + out)


P.DECK.append(brief_notes)


def art(slide, p):   # an object that js/powerpoint-expert.js draws: a picture of it
    svg = P.re.search(r"<svg.*</svg>", p["art"], P.re.S)[0].replace("<svg ", '<svg xmlns="http://www.w3.org/2000/svg" ', 1)
    png = subprocess.run(["rsvg-convert", "-w", str(max(400, round(p["w"] * 60))), "-h", str(max(400, round(p["w"] * 60)) * p["h"] / p["w"]), "/dev/stdin"], input=svg.encode(), capture_output=True, check=True).stdout
    return slide.shapes.add_picture(P.io.BytesIO(png), Cm(p["x"]), Cm(p["y"]), Cm(p["w"]), Cm(p["h"]))


import io  # noqa: E402

P.io = io
for key in ("thlogo", "kflogo", "cameo", "inkart", "townmap", "trailmap", "beanphoto", "canphoto", "cupphoto", "bagphoto", "bottlephoto", *(f"ic_{k}" for k in ("cup", "bean", "van", "shop", "clock", "leaf", "paper", "can", "jar"))):
    P.OWN[key] = art


def rings(tree):   # what Merge Shapes made, as polygons (in cm). The leaves have their outline in "l", see scripts/dump_powerpoint_expert.js
    from shapely.affinity import affine_transform
    from shapely.geometry import Polygon
    if tree.get("o") == "scale":
        return affine_transform(rings(tree["a"]), [tree["fx"], 0, 0, tree["fy"], tree["x"], tree["y"]])
    if tree.get("o"):
        a, b = rings(tree["a"]), rings(tree["b"])
        return {"union": a.union, "subtract": a.difference, "intersect": a.intersection, "combine": a.symmetric_difference}[tree["o"]](b)
    return affine_transform(Polygon(tree["l"]).buffer(0), [1, 0, 0, 1, tree["x"], tree["y"]])


def freeform(slide, p):   # a real freeform. With a photo or letters in it: a picture
    ad = p["ad"]
    if ad.get("zp") or "abc" in json.dumps(ad.get("mg", {})):
        return art(slide, p)
    if ad.get("mg"):
        t = ad["mg"]
        poly = rings(t["n"])
        lines = [list(r.coords) for g in getattr(poly, "geoms", [poly]) for r in (g.exterior, *g.interiors)]
        lines = [[(x * p["w"] / t["w"], y * p["h"] / t["h"]) for x, y in r] for r in lines]
    else:
        lines = [p["outline"]]
    E = 360000
    b = slide.shapes.build_freeform(round((p["x"] + lines[0][0][0]) * E), round((p["y"] + lines[0][0][1]) * E), scale=1.0)
    for k, r in enumerate(lines):
        pts = [(round((p["x"] + x) * E), round((p["y"] + y) * E)) for x, y in r]
        if k:
            b.move_to(*pts[0])
        b.add_line_segments(pts[1:], close=True)
    o = b.convert_to_shape()
    o.fill.solid()
    o.fill.fore_color.rgb = P.RGBColor.from_string(p["ink"][1:].upper())
    o.line.fill.background()
    o.shadow.inherit = False
    return o


for key in range(1, 9):
    P.OWN[f"fz{key}"] = freeform


def letters(slide, p):   # a text box with very big letters
    from pptx.util import Pt
    o = slide.shapes.add_textbox(Cm(p["x"]), Cm(p["y"]), Cm(p["w"]), Cm(p["h"]))
    r = o.text_frame.paragraphs[0].add_run()
    o.text_frame.word_wrap = False
    r.text, r.font.size, r.font.name, r.font.bold = p["ad"]["lw"], Pt(round(p["h"] * 28.35 * 0.9)), "Arial Black", True
    r.font.color.rgb = P.RGBColor.from_string(p["ink"][1:].upper())
    return o


P.OWN["letters"] = letters


P.OWN["wfall"] = art   # PowerPoint has this chart only in a newer part of the file (cx:chart), so the model answer shows a picture of it


def slope(slide, p):   # a real line chart with two points for each line
    from pptx.chart.data import CategoryChartData
    from pptx.enum.chart import XL_CHART_TYPE, XL_LABEL_POSITION, XL_LEGEND_POSITION, XL_MARKER_STYLE
    from pptx.util import Pt
    ad, data = p["ad"], CategoryChartData()
    data.categories = ad["sy"]
    for n, a, b in ad["sd"]:
        data.add_series(n, (a, b))
    frame = slide.shapes.add_chart(XL_CHART_TYPE.LINE_MARKERS, Cm(p["x"]), Cm(p["y"]), Cm(p["w"]), Cm(p["h"]), data)
    c = frame.chart
    c.has_title, c.has_legend, c.value_axis.visible, c.value_axis.has_major_gridlines = True, not ad.get("sn"), False, False
    c.chart_title.text_frame.text = ad.get("wtt") or "Chart Title"
    c.font.size = Pt(18)
    if c.has_legend:
        c.legend.position, c.legend.include_in_layout = XL_LEGEND_POSITION.BOTTOM, False
    for k, line in enumerate(c.plots[0].series):
        on = ad.get("hs") == line.name
        col = P.RGBColor.from_string(("C2410C" if on else "94A3B8") if ad.get("hs") else ("156082", "C2410C", "166534", "7E22CE", "A16207", "0369A1")[k % 6])
        line.smooth, line.format.line.width, line.marker.style = False, Pt(5 if on else 2.5), XL_MARKER_STYLE.CIRCLE
        line.format.line.color.rgb = col
        line.marker.format.fill.solid()
        line.marker.format.fill.fore_color.rgb = col
        line.marker.format.line.color.rgb = col
        for i in (0, 1):
            dl = line.points[i].data_label
            tf = dl.text_frame
            v = ad["sd"][k][i + 1]
            tf.text = (f"{line.name} {v}" if i == 0 else f"{v} {line.name}") if ad.get("sn") else str(v)
            tf.paragraphs[0].runs[0].font.size, tf.paragraphs[0].runs[0].font.bold = Pt(16), on
            dl.position = XL_LABEL_POSITION.LEFT if i == 0 else XL_LABEL_POSITION.RIGHT
    return frame


P.OWN["slope"] = slope


def kpi(slide, p):   # a tile: a group of a rectangle, a coloured line and the words
    from pptx.enum.shapes import MSO_SHAPE
    from pptx.util import Pt
    ad, g = p["ad"], slide.shapes.add_group_shape()
    word, sign, col = {"good": ("On target", "\u2713", "166534"), "watch": ("Watch it", "!", "A16207"), "bad": ("Off target", "\u2717", "B91C1C")}.get(ad.get("ks"), ("", "", "475569"))
    x, y, w, h = p["x"], p["y"], p["w"], p["h"]
    for bx, fill in (((x, y, w, h), "F8FAFC"), ((x, y, w, 0.3), col)):
        o = g.shapes.add_shape(MSO_SHAPE.RECTANGLE, *(Cm(v) for v in bx))
        o.fill.solid()
        o.fill.fore_color.rgb, o.line.color.rgb = P.RGBColor.from_string(fill), P.RGBColor.from_string(col)
        o.shadow.inherit = False
    for k, (words, size, bold, ink) in enumerate([(ad.get("kl", ""), 16, False, "1F2937"), (ad.get("kn", ""), 32, True, "1F2937"), (ad.get("kt", ""), 14, False, "1F2937"), (f"{sign} {word}".strip() or "Status?", 14, True, col)]):
        o = g.shapes.add_textbox(Cm(x + 0.2), Cm(y + (0.35, 1.0, 2.6, 3.5)[k]), Cm(w - 0.4), Cm((0.9, 1.6, 0.9, 0.9)[k]))
        r = o.text_frame.paragraphs[0].add_run()
        r.text, r.font.size, r.font.bold, r.font.color.rgb = words, Pt(size), bold, P.RGBColor.from_string(ink)
        o.name = ("Name", "Number", "Target", "Status")[k]
    return g


for key in range(1, 5):
    P.OWN[f"kpi{key}"] = kpi


def numbers(d, data, slides):   # the numbers for a waterfall chart go in the notes of the slide that needs it
    if data["ad"].get("wfd"):
        k = next((i for i, s in enumerate(data["slides"]) if any(p.get("pic") == "wfall" for p in s["pics"])), next((i for i, s in enumerate(data["slides"]) if not s["pics"] and i), 0))
        slides[k].notes_slide.notes_text_frame.text = "Numbers for the waterfall chart: " + ", ".join(f"{n} {v}" for n, v in data["ad"]["wfd"])


P.DECK.append(numbers)


def scale(o, p, slide, d, s):   # Minimum, Maximum and Major unit of the value axis
    if p.get("chart") and p["chart"] != "pie":
        for k, name in (("mn", "minimum_scale"), ("mx", "maximum_scale"), ("mu", "major_unit")):
            if p.get(k) is not None:
                setattr(o.chart.value_axis, name, p[k])


P.OBJECT.append(scale)


def triggers(slide, s, shapes, n, d):   # each button has its own list of steps in the timing of the slide: an interactiveSeq, as PowerPoint writes it
    tg = ((s.get("ex") or {}).get("ad") or {}).get("tg")
    if not tg:
        return
    c, group, seqs, builds = [1], {}, {}, []

    def nid():
        c[0] += 1
        return c[0]
    for e in tg:
        steps = seqs.setdefault(e["o"], [])
        if e["s"] == "click" or not steps:
            steps.append([])
        grp = group[e["w"]] = group.get(e["w"], -1) + 1
        steps[-1].append((e, grp))
        builds.append(f'<p:bldP spid="{shapes[e["w"]].shape_id}" grpId="{grp}" animBg="1"/>')
    out = ""
    for o, steps in seqs.items():
        cond = f'<p:cond evt="onClick" delay="0"><p:tgtEl><p:spTgt spid="{shapes[o].shape_id}"/></p:tgtEl></p:cond>'
        a, body = nid(), ""
        for step in steps:
            x, y = nid(), nid()
            fx = "".join(P.one_effect(nid, {"t": e["t"], "u": {"appear": 0, "gone": 0, "spin": 2, "grow": 2}.get(e["t"], 0.5), "d": 0}, shapes[e["w"]].shape_id, None, "click" if not k else "with", grp) for k, (e, grp) in enumerate(step))
            body += (f'<p:par><p:cTn id="{x}" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst><p:par><p:cTn id="{y}" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst>{fx}</p:childTnLst></p:cTn></p:par></p:childTnLst></p:cTn></p:par>')
        out += (f'<p:seq concurrent="1" nextAc="seek"><p:cTn id="{a}" restart="whenNotActive" fill="hold" evtFilter="cancelBubble" nodeType="interactiveSeq"><p:stCondLst>{cond}</p:stCondLst><p:endSync evt="end" delay="0"><p:rtn val="all"/></p:endSync>'
                f'<p:childTnLst>{body}</p:childTnLst></p:cTn><p:nextCondLst>{cond}</p:nextCondLst></p:seq>')
    slide._element.append(P.etree.fromstring(f'<p:timing {P.PNS}><p:tnLst><p:par><p:cTn id="1" dur="indefinite" restart="never" nodeType="tmRoot"><p:childTnLst>{out}</p:childTnLst></p:cTn></p:par></p:tnLst><p:bldLst>{"".join(builds)}</p:bldLst></p:timing>'))


P.SLIDE.append(triggers)


def show_type(d, data, slides):   # Set Up Slide Show: Browsed at a kiosk
    if ((data.get("did") or {}).get("su") or {}).get("t") == "kiosk":
        part = next(r.target_part for r in d.part.rels.values() if r.reltype.endswith("/presProps"))
        root = P.etree.fromstring(part.blob)
        for x in root.findall(P.qn("p:showPr")):
            root.remove(x)
        root.insert(0, P.etree.fromstring(f'<p:showPr {P.PNS} loop="1" showNarration="1"><p:kiosk/><p:sldAll/></p:showPr>'))
        part._blob = P.etree.tostring(root, xml_declaration=True, encoding="UTF-8", standalone=True)


P.DECK.append(show_type)


P.SHAPES["abhome"] = "ACTION_BUTTON_HOME"


def object_links(d, data, slides):   # links on shapes: to a slide of this presentation, or to the first slide
    for one, s in zip(slides, data["slides"]):
        named = {o.name: o for o in one.shapes}
        for p, nm in zip(s["pics"], s["names"]):
            to = (p.get("ln") or "").split("~")[0]
            if P.re.fullmatch(r"s\d+", to):
                named[nm].click_action.target_slide = slides[int(to[1:]) - 1]
            elif to in ("first", "last", "next", "prev"):
                c = named[nm]._element.find(".//" + P.qn("p:cNvPr"))
                el = P.etree.SubElement(c, P.qn("a:hlinkClick"), action="ppaction://hlinkshowjump?jump=" + {"first": "firstslide", "last": "lastslide", "next": "nextslide", "prev": "previousslide"}[to])
                el.set(P.qn("r:id"), "")


P.DECK.append(object_links)


def team_notes(d, data, slides):   # what PowerPoint keeps on OneDrive and not in the file: changes, conflicts and versions, in the notes of slide 1
    ad, done = data["ad"], (data.get("did") or {}).get("ad", {})
    out = [f"Conflict on slide {c['slide']}: you wrote \u201c{c['mine']}\u201d, {c['by']} wrote \u201c{c['theirs']}\u201d." for c in ad.get("cf", []) if not done.get("cx")]
    out += [f"Change on slide {i + 1}: {r['t']}." for i, s in enumerate(data["slides"]) for r in ((s.get("ex") or {}).get("ad") or {}).get("rv", [])]
    out += [ad["fct"]["t"], *ad["fct"]["l"]] if ad.get("fct") else []
    if out:
        tf = slides[0].notes_slide.notes_text_frame
        tf.text = "\n".join(([tf.text] if tf.text else []) + out)


P.DECK.append(team_notes)


def lock(o, p, slide, d, s):   # Lock in the Selection Pane sets all the locks of the object
    if not (p.get("ad") or {}).get("lk"):
        return
    kind, el = next((k, e) for k in ("picLocks", "spLocks") for e in [o._element.find(".//" + P.qn("p:cNvPicPr" if k == "picLocks" else "p:cNvSpPr"))] if e is not None)
    for x in el.findall(P.qn("a:" + kind)):
        el.remove(x)
    el.insert(0, P.etree.Element(P.qn("a:" + kind), {k: "1" for k in ("noGrp", "noRot", "noMove", "noResize", "noEditPoints", "noAdjustHandles", "noChangeArrowheads", "noChangeShapeType")}))


P.OBJECT.append(lock)


def brand(d, data, slides):   # the colours and the fonts of the brand, and the prompts of the layouts
    ad = data["ad"]

    def change(t):
        for key, tag in (("bt", "dk2"), ("bs", "accent1")):
            if ad.get(key):
                el = t.find(f".//{P.qn('a:clrScheme')}/{P.qn('a:' + tag)}")
                for x in list(el):
                    el.remove(x)
                P.etree.SubElement(el, P.qn("a:srgbClr"), val=ad[key][1:].upper())
        fo = data["slides"][0]["skin"].get("fo")
        if fo in ("georgia", "arial"):
            for tag, font in (("majorFont", "Georgia" if fo == "georgia" else "Arial"), ("minorFont", "Arial")):
                t.find(f".//{P.qn('a:' + tag)}/{P.qn('a:latin')}").set("typeface", font)
    P.theme_xml(d.slide_master, change)
    if ad.get("bt"):
        rpr = d.slide_master._element.find(P.qn("p:txStyles")).find(P.qn("p:titleStyle")).find(P.qn("a:lvl1pPr")).find(P.qn("a:defRPr"))
        for f in rpr.findall(P.qn("a:solidFill")):
            rpr.remove(f)
        fill = P.etree.Element(P.qn("a:solidFill"))
        P.etree.SubElement(fill, P.qn("a:schemeClr"), val="tx2")
        rpr.insert(0, fill)
    if ad.get("bs"):
        from pptx.enum.dml import MSO_THEME_COLOR
        for one, s in zip(slides, data["slides"]):
            named = {o.name: o for o in one.shapes}
            for p, nm in zip(s["pics"], s["names"]):
                if p.get("shape") and p.get("fill") == "teal" and nm in named:
                    named[nm].fill.fore_color.theme_color = MSO_THEME_COLOR.ACCENT_1
    for one in d.slide_layouts:
        for ph in one.placeholders:
            words = (ad.get("pr") or {}).get(one.name, {}).get("Title" if ph.placeholder_format.idx == 0 else "Text")
            if words and (ph.placeholder_format.idx == 0 or "Text" in ph.name or "Content" in ph.name):
                ph.text_frame.text = words


P.DECK.append(brand)


P.OWN["greenbus"] = art


def main(n):
    for k in range(2 if n == 11 else 1):
        data = json.loads(subprocess.run(["node", "scripts/dump_powerpoint_expert.js", str(n), str(k)], capture_output=True, text=True, check=True, cwd=P.ROOT).stdout)
        title, more = data["title"].replace("Project: ", ""), "-2" if k else ""
        P.NOW.clear()
        P.NOW.update(data["start"]["ad"])
        P.build(data["start"], f"{title} (practice)", f"section-{n}-practice{more}.pptx")
        P.build(data["end"], f"{title} (model answer)", f"section-{n}-model-answer{more}.pptx")


if __name__ == "__main__":
    for a in sys.argv[1:]:
        main(int(a))
