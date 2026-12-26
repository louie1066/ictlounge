"""Makes the practice files and model answers of Word for IGCSE ICT in files/word-igcse/. Run: python3 scripts/make_word_igcse_practice.py 1
Give the section numbers, so files of older sections are not written again. Needs python-docx and node.
A model answer is made from the finished page ("finish") of the exam task, so the page and the file always agree. Every file uses real Word features: named styles, fields, alignment tabs,
section breaks, tab stops and lists, never look-alikes."""
import datetime
import json
import re
import subprocess
import sys
from pathlib import Path

from docx import Document
from docx.enum.section import WD_ORIENT, WD_SECTION
from docx.enum.style import WD_STYLE_TYPE
from docx.enum.text import WD_BREAK, WD_COLOR_INDEX
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "files" / "word-igcse"
OUT.mkdir(parents=True, exist_ok=True)
FONTS = {"aptos": "Aptos", "arial": "Arial", "calibri": "Calibri", "comic": "Comic Sans MS", "georgia": "Georgia", "impact": "Impact", "times": "Times New Roman", "verdana": "Verdana"}
COLOURS = {"darkred": "C00000", "red": "FF0000", "orange": "FFC000", "yellow": "FFFF00", "lightgreen": "92D050", "green": "00B050", "lightblue": "00B0F0", "blue": "0070C0", "darkblue": "002060", "purple": "7030A0", "lightgrey": "BFBFBF",
           "white": "FFFFFF", "teal": "0F4761"}
SHADES = {"lightgrey": "D9D9D9", "lightblue": "D6E6F5", "lightgreen": "E2F0D9", "lightyellow": "FFF2CC", "lightorange": "FBE4D5", "green": "00B050", "blue": "0070C0", "darkblue": "002060", "black": "000000"}
PAPER = {"a4": (21, 29.7), "a5": (14.8, 21), "letter": (21.6, 27.9)}
MARGINS = {"normal": [2.54] * 4, "narrow": [1.27] * 4, "moderate": [2.54, 2.54, 1.91, 1.91], "wide": [2.54, 2.54, 5.08, 5.08]}
BULLETS = {"disc": "\u2022", "circle": "\u25e6", "square": "\u25aa", "arrow": "\u27a2", "tick": "\u2713", "diamond": "\u2756"}


def element(tag, parent=None, **attrs):
    e = OxmlElement(tag)
    for k, v in attrs.items():
        e.set(qn("w:" + k), str(v))
    if parent is not None:
        parent.append(e)
    return e


def tw(cm):   # cm -> twentieths of a point
    return round(float(cm) / 2.54 * 1440)


def words(s):
    d = {}
    for w in s.split():
        k, _, v = w.partition(":")
        d[k] = v or True
    return d


def new_document(title):
    d = Document()
    n = d.styles["Normal"]
    n.font.name, n.font.size = "Aptos", Pt(12)
    fonts = n.element.get_or_add_rPr().get_or_add_rFonts()
    for a in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
        fonts.set(qn(a), "Aptos")
    n.paragraph_format.space_after, n.paragraph_format.line_spacing = Pt(8), 1.15
    st = d.settings.element   # a file of today's Word, so it does not open in Compatibility Mode
    for x in st.iter(qn("w:compatSetting")):
        if x.get(qn("w:name")) == "compatibilityMode":
            x.set(qn("w:val"), "15")
    c = d.core_properties
    c.title, c.author, c.last_modified_by, c.comments, c.language = title, "Compute Lounge", "Compute Lounge", "", "en-GB"
    c.created = c.modified = datetime.datetime(2026, 12, 26)
    return d


def font(f, look):   # the formats of a look on a font (of a run or a style)
    for k, v in words(look).items():
        if k in ("b", "i", "u"):
            setattr(f, {"b": "bold", "i": "italic", "u": "underline"}[k], True)
        elif k == "ac":
            f.all_caps = True
        elif k == "f":
            f.name = FONTS[v]
            r = f._element.get_or_add_rPr().get_or_add_rFonts() if hasattr(f._element, "get_or_add_rPr") else None
            if r is not None:
                for a in ("w:ascii", "w:hAnsi", "w:cs"):
                    r.set(qn(a), FONTS[v])
        elif k == "s":
            f.size = Pt(float(v))
        elif k == "c" and v != "auto":
            f.color.rgb = RGBColor.from_string(COLOURS[v])
        elif k == "h" and v != "none":
            f.highlight_color = {"yellow": WD_COLOR_INDEX.YELLOW, "brightgreen": WD_COLOR_INDEX.BRIGHT_GREEN, "turquoise": WD_COLOR_INDEX.TURQUOISE, "pink": WD_COLOR_INDEX.PINK}[v]
        elif k in ("sup", "sub"):
            setattr(f, "superscript" if k == "sup" else "subscript", True)


def shape(ppr, f, numbering=None):
    """Paragraph formats on a w:pPr (of a paragraph or a style). numbering(f) gives the number of a list."""
    o = words(f)
    sp, ind = {}, {}
    if "sb" in o:
        sp["before"] = round(float(o["sb"]) * 20)
    if "sa" in o:
        sp["after"] = round(float(o["sa"]) * 20)
    if "ls" in o:
        sp["line"], sp["lineRule"] = round(float(o["ls"]) * 240), "auto"
    if "il" in o or "in" in o:
        ind["left"] = tw(float(o.get("il", 0)) + 1.27 * float(o.get("in", 0)))
    if "ir" in o:
        ind["right"] = tw(o["ir"])
    if "hg" in o:
        ind["left"], ind["hanging"] = ind.get("left", 0) + tw(o["hg"]), tw(o["hg"])
    if "fi" in o or "first" in o:
        ind["firstLine"] = tw(o.get("fi", 1.27))
    parts = []   # in the order that the file format needs
    for k, tag in (("kn", "w:keepNext"), ("kl", "w:keepLines")):
        if k in o:
            parts.append(element(tag))
    if "nw" in o:
        parts.append(element("w:widowControl", val=0))
    if "li" in o and numbering:
        num = element("w:numPr")
        element("w:ilvl", num, val=o.get("lv", 0))
        element("w:numId", num, val=numbering(o))
        parts.append(num)
    if "tb" in o or "ts" in o:
        tabs = element("w:tabs")
        for t in (o["tb"].split("|") if "tb" in o else ["l" + o["ts"]]):
            element("w:tab", tabs, val={"l": "left", "c": "center", "r": "right", "d": "decimal"}[t[0]], pos=tw(t[1:]))
        parts.append(tabs)
    if sp:
        parts.append(element("w:spacing", **sp))
    if ind:
        parts.append(element("w:ind", **ind))
    if "li" in o:
        parts.append(element("w:contextualSpacing"))
        if "sa" in o:
            parts.pop()
    if "al" in o:
        parts.append(element("w:jc", val={"justify": "both"}.get(o["al"], o["al"])))
    for e in parts:
        old = ppr.find(e.tag)
        if old is not None:
            ppr.remove(old)
        ppr.append(e)


def field(p, code, result, look=""):
    for kind in ("begin", "code", "separate", "result", "end"):
        r = p.add_run(result if kind == "result" else "")
        if kind == "code":
            i = element("w:instrText", r._r)
            i.set(qn("xml:space"), "preserve")
            i.text = f" {code} "
        elif kind != "result":
            element("w:fldChar", r._r, fldCharType=kind)
        font(r.font, look)


FIELD = {"FILENAME": "FILENAME \\* MERGEFORMAT", "FILENAME \\p": "FILENAME \\p \\* MERGEFORMAT", "DATE": 'DATE \\@ "dd/MM/yyyy"', "TIME": 'TIME \\@ "HH:mm"', "PAGE": "PAGE", "NUMPAGES": "NUMPAGES"}


def put_hf(hf, t, name):   # the three parts of a header or footer, with alignment tabs between them
    hf.is_linked_to_previous = False
    p = hf.paragraphs[0]
    for n, part in enumerate(t.split("\t")):
        if n:
            r = p.add_run()
            element("w:ptab", r._r, relativeTo="margin", alignment=("center", "right")[n - 1], leader="none")
        for bit in re.split(r"(\{[A-Z]+(?: \\p)?\})", part):
            if bit.startswith("{"):
                code = bit[1:-1]
                field(p, FIELD[code], {"FILENAME": name, "PAGE": "1", "NUMPAGES": "1", "DATE": "26/12/2026", "TIME": "09:00"}.get(code, name))
            elif bit:
                p.add_run(bit)


def lists(d):
    """Gives a function that makes a real list for the list format o, and the same number again for the next items."""
    root, made, state = d.part.numbering_part.element, {}, {"key": None}

    def numbering(o):
        if o is None:
            state["key"] = None
            return None
        key = (o["li"], o.get("bu"), o.get("nu"), o.get("bp"), o.get("tp"))
        if state["key"] == key or state["key"] and o["li"] == state["key"][0] and int(o.get("lv", 0)):
            return made["now"]
        state["key"] = key
        n = max([int(x.get(qn("w:numId"))) for x in root.findall(qn("w:num"))] + [int(x.get(qn("w:abstractNumId"))) for x in root.findall(qn("w:abstractNum"))]) + 1
        a = element("w:abstractNum", abstractNumId=n)
        element("w:multiLevelType", a, val="hybridMultilevel")
        style = o.get("nu", "123")
        for k in range(3):
            lvl = element("w:lvl", a, ilvl=k)
            element("w:start", lvl, val=1)
            fmt = {"123": "decimal", "abc": "lowerLetter", "ABC": "upperLetter", "iii": "lowerRoman", "III": "upperRoman"}[style.rstrip("p")] if k == int(o.get("lv", 0)) else ("decimal", "lowerLetter", "lowerRoman")[k]
            element("w:numFmt", lvl, val="bullet" if o["li"] == "bullet" else fmt)
            element("w:lvlText", lvl, val=BULLETS.get(o.get("bu"), "\u2022\u25e6\u25aa"[k]) if o["li"] == "bullet" else f"%{k + 1}" + (")" if style.endswith("p") else "."))
            element("w:lvlJc", lvl, val="left")
            b = float(o.get("bp", 0.63)) + 1.27 * (k - int(o.get("lv", 0)))
            t = float(o["tp"]) + 1.27 * (k - int(o.get("lv", 0))) if "tp" in o else b + 0.63
            element("w:ind", element("w:pPr", lvl), left=tw(t), hanging=tw(t - b))
        nums = root.findall(qn("w:num"))
        nums[0].addprevious(a) if nums else root.append(a)
        element("w:abstractNumId", element("w:num", root, numId=n), val=n)
        made["now"] = n
        return n
    return numbering


def read(page):   # a page through js/word-course.js: every paragraph as {"t", "m", "f", "c"}
    js = ('const M=require("./js/word-igcse.js"),W=require("./js/word-course.js"),d=JSON.parse(require("fs").readFileSync(0));const p=W.startParas(d);'
          'console.log(JSON.stringify({paras:p,styles:p.styles||{},secs:WordMore.sections(p).map(s=>({to:s.to,end:s.end,set:s.set}))}))')
    return json.loads(subprocess.run(["node", "-e", js], input=json.dumps(page), text=True, capture_output=True, check=True, cwd=ROOT).stdout)


def runs(p, q, base=""):   # the words of a paragraph with their looks. base: the look of the paragraph's style
    at, skip = 0, words(base)
    for n, look in q.get("m") or [[len(q["t"]), ""]]:
        t, at, l = q["t"][at:at + n], at + n, words(look)
        own = " ".join(k if v is True else f"{k}:{v}" for k, v in l.items() if skip.get(k) != v)
        for x in EXTRA_RUNS:
            if x(p, t, look, own):
                break
        else:
            r = p.add_run(t.replace("\u000b", "\n"))
            font(r.font, own)
            for k in ("b", "i", "u", "ac"):
                if k in skip and k not in l:
                    setattr(r.font, {"b": "bold", "i": "italic", "u": "underline", "ac": "all_caps"}[k], False)


EXTRA_RUNS = []   # fn(paragraph, text, look, own look): pictures and links
EMU = 360000   # in a cm


def put_picture(p, t, look, own):
    """A picture (files/word-igcse/NAME.png) as Word makes it: in line, or in an anchor with its text wrap, place, angle, mirror, brightness and contrast."""
    if t != "\ufffc":
        return False
    from urllib.parse import unquote
    v = next(w[2:] for w in look.split() if w.startswith("p:")).split(";")
    x = {}
    for w in (v[6] if len(v) > 6 else "").split("~"):
        k, _, a = w.partition(":")
        x[k] = a or True
    r = p.add_run()
    inline = r.add_picture(str(OUT / f"{v[0]}.png"), Cm(float(v[1])), Cm(float(v[2])))._inline
    pr = inline.find(qn("wp:docPr"))
    pr.set("name", v[0] + ".png")
    pr.set("descr", unquote(v[5]))
    pic = next(e for e in inline.iter() if e.tag.endswith("}pic"))
    xfrm = next(e for e in pic.iter() if e.tag.endswith("}xfrm"))
    if x.get("r"):
        xfrm.set("rot", str(int(float(x["r"]) * 60000)))
    for k, name in (("fh", "flipH"), ("fv", "flipV")):
        if x.get(k):
            xfrm.set(name, "1")
    if x.get("br") or x.get("ct"):
        blip = next(e for e in pic.iter() if e.tag.endswith("}blip"))
        lum = OxmlElement("a:lum")
        for k, name in (("br", "bright"), ("ct", "contrast")):
            if x.get(k):
                lum.set(name, str(int(float(x[k]) * 1000)))
        blip.insert(0, lum)
    wrap = x.get("k") or ("square" if v[3] in ("left", "right") else v[3])
    if wrap == "line":
        return True
    side = x.get("ha") or (v[3] if v[3] in ("left", "right") else None)
    a = OxmlElement("wp:anchor")
    for k, z in dict(distT=0 if wrap != "top" else 45720, distB=0 if wrap != "top" else 45720, distL=114300, distR=114300, simplePos=0, relativeHeight=251658240 + int(float(x.get("z", 0) or 0)) * 1024, behindDoc=int(wrap == "behind"), locked=0, layoutInCell=1, allowOverlap=1).items():
        a.set(k, str(z))
    sp = OxmlElement("wp:simplePos")
    sp.set("x", "0")
    sp.set("y", "0")
    a.append(sp)
    for tag, rel, at in (("wp:positionH", x.get("hr", "column"), side), ("wp:positionV", "paragraph", None)):
        e = OxmlElement(tag)
        e.set("relativeFrom", rel)
        q = OxmlElement("wp:align" if at else "wp:posOffset")
        q.text = at or str(int(float(x.get("hp" if tag.endswith("H") else "vp", 0) or 0) * EMU))
        e.append(q)
        a.append(e)
    kids = {e.tag.split("}")[1]: e for e in inline}
    a.append(kids["extent"])
    w = OxmlElement({"square": "wp:wrapSquare", "tight": "wp:wrapTight", "top": "wp:wrapTopAndBottom"}.get(wrap, "wp:wrapNone"))
    if wrap in ("square", "tight"):
        w.set("wrapText", "bothSides")
    if wrap == "tight":   # the edge of the picture, in 21600ths
        poly = OxmlElement("wp:wrapPolygon")
        poly.set("edited", "0")
        for k, (h, y) in enumerate(((0, 0), (0, 21600), (21600, 21600), (21600, 0), (0, 0))):
            pt = OxmlElement("wp:start" if not k else "wp:lineTo")
            pt.set("x", str(h))
            pt.set("y", str(y))
            poly.append(pt)
        w.append(poly)
    a.append(w)
    for k in ("docPr", "cNvGraphicFramePr", "graphic"):
        if k in kids:
            a.append(kids[k])
    inline.getparent().replace(inline, a)
    return True


EXTRA_RUNS.append(put_picture)


def put_link(p, t, look, own):
    """A link as a real w:hyperlink, and a bookmark as w:bookmarkStart and w:bookmarkEnd around its words."""
    from urllib.parse import unquote
    v = words(look)
    if "bm" in v:
        n = str(1 + len(list(p.part.document.element.iter(qn("w:bookmarkStart")))))
        element("w:bookmarkStart", p._p, id=n, name=v["bm"])
        r = p.add_run(t)
        font(r.font, " ".join(w for w in own.split() if not w.startswith("bm:")))
        element("w:bookmarkEnd", p._p, id=n)
        return True
    if "lk" not in v:
        return False
    to, _, at = v["lk"].partition(",")
    at = unquote(at)
    h = OxmlElement("w:hyperlink")
    if to == "b":
        h.set(qn("w:anchor"), at)
    else:
        h.set(qn("r:id"), p.part.relate_to(("mailto:" if to == "m" else "") + at, "http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink", is_external=True))
    r = p.add_run(t)
    font(r.font, " ".join(w for w in own.split() if not w.startswith("lk:")))
    r.font.color.rgb, r.font.underline = RGBColor.from_string("0563C1"), True
    p._p.append(h)
    h.append(r._r)
    return True


EXTRA_RUNS.append(put_link)


def build(page, title, name):
    """A finished page as a real Word document."""
    d, x = new_document(title), read(page)
    numbering, keys, setup = lists(d), {}, page.get("page", {})
    for key, s in x["styles"].items():
        if key == "page":
            continue
        own = key.startswith("x-")
        label = key[2:].replace("_", " ") if own else {"h1": "Heading 1", "h2": "Heading 2", "title": "Title", "normal": "Normal", "caption": "Caption"}.get(key)
        if not label:
            continue
        st = d.styles.add_style(label, WD_STYLE_TYPE.PARAGRAPH) if own else d.styles[label]
        if own:
            st.base_style, st.quick_style = d.styles["Normal"], True
        font(st.font, s["l"])
        shape(st.element.get_or_add_pPr(), s["f"], None)
        keys[key] = (label, s["l"], s["f"])
    keys.setdefault("h1", ("Heading 1", "s:20 c:teal", "sb:18 sa:4"))
    keys.setdefault("h2", ("Heading 2", "s:16 c:teal", "sb:8 sa:4"))
    for k in ("h1", "h2"):
        st = d.styles[keys[k][0]]
        st.font.bold = None
        font(st.font, keys[k][1])
        shape(st.element.get_or_add_pPr(), keys[k][2])
        rf = st.element.rPr.find(qn("w:rFonts"))
        if rf is not None and "f:" not in keys[k][1]:
            st.element.rPr.remove(rf)
    ends = {s["to"]: n for n, s in enumerate(x["secs"]) if s["end"]}
    paras, i, newpage, breakcol = x["paras"], 0, False, False
    while i < len(paras):
        q = paras[i]
        if i in ends:
            sec = d.add_section(WD_SECTION.CONTINUOUS if x["secs"][ends[i]]["end"] == "cont" else WD_SECTION.NEW_PAGE)
            del sec
            holder = d.paragraphs[-1]._p   # the empty paragraph with the settings: they go to the paragraph above it, as Word does
            prev = holder.getprevious()
            if prev is not None and prev.tag == qn("w:p") and (prev.pPr is None or prev.pPr.find(qn("w:sectPr")) is None):
                prev.get_or_add_pPr().append(holder.pPr.find(qn("w:sectPr")))
                holder.getparent().remove(holder)
            i += 1
            continue
        if q["t"] in ("\f", "\u2000"):
            newpage, breakcol = q["t"] == "\f", q["t"] == "\u2000"
            i += 1
            continue
        if q.get("c"):
            i = TABLE(d, paras, i, numbering, keys)
            continue
        f = q.get("f", "")
        o = words(f)
        if "li" not in o:
            numbering(None)
        if "dc" in o:   # a drop cap is a paragraph of its own, in a frame, as Word makes it
            size, n = float(words(keys.get(o.get("st"), ("", "", ""))[1]).get("s", 12)), int(o["dc"])
            c = d.add_paragraph()
            ppr = c._p.get_or_add_pPr()
            element("w:keepNext", ppr)
            element("w:framePr", ppr, dropCap="drop", lines=n, wrap="around", vAnchor="text", hAnchor="text")
            element("w:spacing", ppr, before=0, after=0, line=round(size * 1.4 * n * 20), lineRule="exact")
            c.add_run(q["t"][0]).font.size = Pt(round(size * 1.4 * n * 1.02))
            q = {**q, "t": q["t"][1:], "m": [[k - (j == 0), l] for j, (k, l) in enumerate(q.get("m") or [[len(q["t"]), ""]])]}
        p = d.add_paragraph()
        if newpage or breakcol:
            p.add_run().add_break(WD_BREAK.PAGE if newpage else WD_BREAK.COLUMN)
            newpage = breakcol = False
        base = keys.get(o.pop("st", None), ("Normal", "", ""))
        p.style = d.styles[base[0]]
        have = words(base[2])
        shape(p._p.get_or_add_pPr(), " ".join(k if v is True else f"{k}:{v}" for k, v in o.items() if have.get(k) != v), numbering)
        nxt = paras[i + 1] if i + 1 < len(paras) else {}
        near = p._p.pPr.find(qn("w:contextualSpacing"))
        if near is not None and "li" not in words(nxt.get("f", "")):   # the space after a list stays
            p._p.pPr.remove(near)
        if not len(p._p.pPr):
            p._p.remove(p._p.pPr)
        runs(p, q, base[1])
        i += 1
    for n, sec in enumerate(d.sections):
        s = x["secs"][n]["set"]
        w, h = PAPER[setup.get("size", "a4")]
        if s["land"]:
            w, h, sec.orientation = h, w, WD_ORIENT.LANDSCAPE
        sec.page_width, sec.page_height = Cm(w), Cm(h)
        sec.top_margin, sec.bottom_margin, sec.left_margin, sec.right_margin = (Cm(v) for v in s["m"])
        sec.gutter = Cm(s["gut"])
        sec.header_distance = sec.footer_distance = Cm(min(1.25, max(0.6, min(s["m"][:2]) / 2)))
        cols = sec._sectPr.find(qn("w:cols"))
        if cols is None:
            cols = element("w:cols", sec._sectPr)
        cols.set(qn("w:space"), str(tw(s["gap"])))
        if s["cols"] > 1:
            cols.set(qn("w:num"), str(s["cols"]))
            if s["line"]:
                cols.set(qn("w:sep"), "1")
            if s["w"]:
                cols.set(qn("w:equalWidth"), "0")
                for c in s["w"]:
                    element("w:col", cols, w=tw(c), space=tw(s["gap"]) if c is not s["w"][-1] else 0)
    for on in ("header", "footer"):
        if setup.get(on):
            put_hf(getattr(d.sections[0], on), setup[on], name)
    d.save(OUT / name)
    print("wrote", name)


def TABLE(d, paras, i, numbering, keys):
    """The table that starts at paragraph i, as a real Word table. Returns the number of the paragraph after it."""
    cells, w = [], [float(x) for x in paras[i]["c"].split(";")[4].split(",")]
    head = paras[i]["c"].split(";")[3] == "1"
    while i < len(paras) and paras[i].get("c") and (not cells or paras[i]["c"].count(";") < 4):
        place, sh, bd = paras[i]["c"].split(";")[:3]
        cells.append((*[int(x) for x in place.split(",")], sh, bd, paras[i]))
        i += 1
    n = max(r + rs for r, _, rs, *_ in cells)
    t = d.add_table(rows=n, cols=len(w))
    t.autofit = False
    pr = t._tbl.tblPr
    look = pr.find(qn("w:tblLook"))
    if look is not None:
        pr.remove(look)
    tw_ = pr.find(qn("w:tblW"))
    tw_.set(qn("w:type"), "dxa")
    tw_.set(qn("w:w"), str(tw(sum(w))))
    ind = element("w:tblInd", w=0, type="dxa")
    lay = pr.find(qn("w:tblLayout"))
    if lay is not None:
        lay.addprevious(ind)
    else:
        tw_.addnext(ind)
    for k, c in enumerate(t.columns):
        c.width = Cm(w[k])
    for r, c, rs, cs, sh, bd, q in cells:
        cell = t.cell(r, c)
        if rs > 1 or cs > 1:
            cell = cell.merge(t.cell(r + rs - 1, c + cs - 1))
        cell.width = Cm(sum(w[c:c + cs]))
        o = words(q.get("f", ""))
        ws = [float(x) for x in o["bw"].split(",")] if "bw" in o else [0.5] * 4
        for x in range(r, r + rs):   # every part of a merged cell has the lines
            tc = t.rows[x]._tr.tc_at_grid_offset(c)
            pr_ = tc.get_or_add_tcPr()
            b = element("w:tcBorders")
            for s, side in ((0, "top"), (1, "left"), (2, "bottom"), (3, "right")):
                on = "tlbr"[s] in bd
                element("w:" + side, b, val="single" if on else "nil", **({"sz": round(ws[s] * 8), "space": 0, "color": "000000"} if on else {}))
            pr_.append(b)
            if sh != "none":
                element("w:shd", pr_, val="clear", color="auto", fill=SHADES[sh])
            if "td" in o:
                element("w:textDirection", pr_, val="btLr" if o["td"] == "up" else "tbRl")
            if "va" in o:
                element("w:vAlign", pr_, val="center" if o["va"] == "m" else "bottom")
        if "rh" in o:
            t.rows[r].height = Cm(float(o["rh"]))
        p = cell.paragraphs[0]
        for extra in cell.paragraphs[1:]:
            extra._p.getparent().remove(extra._p)
        base = keys.get(o.pop("st", None), ("Normal", "", ""))
        p.style = d.styles[base[0]]
        for k in ("bw", "td", "va", "rh"):
            o.pop(k, None)
        have = words(base[2])
        shape(p._p.get_or_add_pPr(), " ".join(k if v is True else f"{k}:{v}" for k, v in o.items() if have.get(k) != v), numbering)
        runs(p, q, base[1])
    if head:
        element("w:tblHeader", t.rows[0]._tr.get_or_add_trPr())
    return i


def rtf(name, paras, looks=False):
    """A plain .rtf source file: Normal text only (or bold and size from the looks), one paragraph for each line."""
    esc = lambda t: "".join("\\" + c if c in "\\{}" else c if ord(c) < 128 else f"\\u{ord(c)}?" for c in t).replace("\t", "\\tab ")   # noqa: E731
    body = []
    for q in paras:
        t = q if isinstance(q, str) else q["t"]
        l = words("" if isinstance(q, str) else q.get("look", ""))
        body.append(r"\pard\plain\s0\sa160\sl276\slmult1\f0\fs" + str(round(float(l.get("s", 12)) * 2)) + (r"\b" if "b" in l else "") + " " + esc(t) + r"\par")
    out = r"{\rtf1\ansi\ansicpg1252\deff0{\fonttbl{\f0\fswiss Aptos;}}{\stylesheet{\s0\sa160\sl276\slmult1\f0\fs24\snext0 Normal;}}" + "\n" + "\n".join(body) + "\n}\n"
    (OUT / name).write_text(out, encoding="ascii", newline="\r\n")
    print("wrote", name)


def exam(n):   # the exam task of section n
    import importlib
    return next(s for s in importlib.import_module(f"make_word_igcse_section{n}").lessons()[-1]["steps"] if s.get("project"))


def section_1():
    """The Echo Cave guide: its source file, and the finished document."""
    step = exam(1)
    rtf("cave.rtf", step["doc"]["files"][0]["paras"])
    build(step["finish"], "Echo Cave Visitor Guide (model answer)", "section-1-model-answer.docx")


def section_2():
    """Pinewood Treehouses, before and after."""
    step = exam(2)
    build(step["doc"], "Pinewood Treehouses (practice)", "section-2-practice.docx")
    build(step["finish"], "Pinewood Treehouses (model answer)", "section-2-model-answer.docx")


def section_3():
    """Rooftop Bees, before and after."""
    step = exam(3)
    build(step["doc"], "Rooftop Bees (practice)", "section-3-practice.docx")
    build(step["finish"], "Rooftop Bees (model answer)", "section-3-model-answer.docx")


def section_4():
    """Paper Boat Race, before and after."""
    step = exam(4)
    build(step["doc"], "Paper Boat Race (practice)", "section-4-practice.docx")
    build(step["finish"], "Paper Boat Race (model answer)", "section-4-model-answer.docx")


def section_5():
    """Hill Top Kite Festival: the document before and after, and the data."""
    step = exam(5)
    build(step["doc"], "Hill Top Kite Festival (practice)", "section-5-practice.docx")
    (OUT / "kites.csv").write_text("\n".join(step["doc"]["files"][0]["paras"]) + "\n", encoding="utf-8", newline="\r\n")
    build(step["finish"], "Hill Top Kite Festival (model answer)", "section-5-model-answer.docx")


def section_6():
    """Windmill Hill Balloon Club, before and after. The picture comes from scripts/make_word_igcse_pics.py."""
    step = exam(6)
    build(step["doc"], "Windmill Hill Balloon Club (practice)", "section-6-practice.docx")
    build(step["finish"], "Windmill Hill Balloon Club (model answer)", "section-6-model-answer.docx")


def section_7():
    """Fern Hall Moss Garden, before and after."""
    step = exam(7)
    build(step["doc"], "Fern Hall Moss Garden (practice)", "section-7-practice.docx")
    build(step["finish"], "Fern Hall Moss Garden (model answer)", "section-7-model-answer.docx")


def section_8():
    """The two practice papers: source files and model answers."""
    import make_word_igcse_section8 as p
    one, two = p.paper_1(), p.paper_2()
    rtf("lantern.rtf", one["doc"]["files"][0]["paras"])
    (OUT / "stalls.csv").write_text("\n".join(one["doc"]["files"][1]["paras"]) + "\n", encoding="utf-8", newline="\r\n")
    build(one["finish"], "Moonlit Lantern Walk (model answer)", "section-8-model-answer.docx")
    build(two["doc"]["files"][0], "Snail Race Day (practice)", "snails.docx")
    build(two["finish"], "Snail Race Day (model answer)", "section-8-model-answer-2.docx")


if __name__ == "__main__":
    for n in sys.argv[1:]:
        globals()[f"section_{n}"]()
