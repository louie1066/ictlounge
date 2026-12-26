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
for key in ("thlogo", "kflogo", "beanphoto", "canphoto", "cupphoto", "bagphoto", "bottlephoto", *(f"ic_{k}" for k in ("cup", "bean", "van", "shop", "clock", "leaf", "paper", "can", "jar"))):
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
