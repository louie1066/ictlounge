"""More real Word parts for the practice files of Word for A-Level IT, Sections 6 to 9 (used by make_word_advanced_practice.py): numbered headings, cross-references, a contents list, footnotes and endnotes, first and even page
headers, page number formats. build() writes the file with make_word_igcse_practice.py, then opens it again and adds these parts."""
import copy
import re
from urllib.parse import unquote

import make_word_igcse_practice as P
from docx import Document
from docx.enum.style import WD_STYLE_TYPE
from docx.opc.constants import RELATIONSHIP_TYPE as RT
from docx.opc.packuri import PackURI
from docx.opc.part import Part
from docx.oxml import parse_xml
from docx.oxml.ns import qn
from docx.shared import Cm
from make_word_igcse_practice import element, font, shape, tw, words

W = 'xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"'
NOTES = {"foot": [], "end": []}
HEAD = {"h1": ("Heading 1", "s:20 c:teal", "sb:18 sa:4"), "h2": ("Heading 2", "s:16 c:teal", "sb:8 sa:4"), "h3": ("Heading 3", "s:14 c:teal", "sb:8 sa:4")}


def esc(t):
    return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def field_parts(look):   # (code, result or None) of a field
    v = next(w for w in look.split() if w.startswith("p:fd;")).split(";")
    return unquote(v[5]), unquote(v[6])[1:] if len(v) > 6 else None


def runs_of_field(p, code, result, own=""):
    out = []
    for kind in ("begin", "code", "separate", "result", "end"):
        r = p.add_run(result if kind == "result" else "")
        if kind == "code":
            i = element("w:instrText", r._r)
            i.set(qn("xml:space"), "preserve")
            i.text = f" {code} "
        elif kind != "result":
            element("w:fldChar", r._r, fldCharType=kind)
        font(r.font, own)
        out.append(r)
    return out


def put_long(p, t, look, own):
    """Cross-references and notes. The other fields go to put_field in make_word_advanced_practice.py"""
    if "p:fd;" not in look:
        return False
    code, result = field_parts(look)
    own = " ".join(w for w in own.split() if not w.startswith("p:"))
    m = re.match(r'NOTE (foot|end) \d+ "(.*)"$', code, re.S)
    if m:
        NOTES[m[1]].append(m[2])
        r = p.add_run()
        r.font.superscript = True
        element(f"w:{m[1]}noteReference", r._r, id=len(NOTES[m[1]]))
        return True
    if re.match(r"(REF|PAGEREF) _Ref", code):
        runs_of_field(p, code, result, own)
        return True
    return False


def add_part(d, name, kind, xml, ctype):
    part = Part(PackURI(f"/word/{name}.xml"), ctype, ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>' + xml).encode("utf-8"), d.part.package)
    d.part.relate_to(part, "http://schemas.openxmlformats.org/officeDocument/2006/relationships/" + kind)


def notes_part(d, kind):
    l, tag = NOTES[kind], f"{kind}note"
    if not l:
        return
    sep = "".join(f'<w:{tag} w:type="{t}" w:id="{i}"><w:p><w:pPr><w:spacing w:after="0" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:{x}/></w:r></w:p></w:{tag}>' for i, t, x in ((-1, "separator", "separator"), (0, "continuationSeparator", "continuationSeparator")))
    body = "".join(f'<w:{tag} w:id="{n}"><w:p><w:pPr><w:spacing w:after="0" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:rPr><w:vertAlign w:val="superscript"/></w:rPr><w:{tag}Ref/></w:r><w:r><w:rPr><w:sz w:val="20"/></w:rPr><w:t xml:space="preserve"> {esc(t)}</w:t></w:r></w:p></w:{tag}>' for n, t in enumerate(l, 1))
    add_part(d, tag + "s", tag + "s", f"<w:{tag}s {W}>{sep}{body}</w:{tag}s>", f"application/vnd.openxmlformats-officedocument.wordprocessingml.{tag}s+xml")
    s = d.settings.element
    pr = element(f"w:{tag}Pr")
    for i in (-1, 0):
        element(f"w:{tag}", pr, id=i)
    before = s.find(qn("w:compat"))
    before.addprevious(pr) if before is not None else s.append(pr)


def head_style(d, key, look, f):
    name = HEAD[key][0]
    st = d.styles[name]
    st.font.bold = st.font.italic = None
    font(st.font, look)
    shape(st.element.get_or_add_pPr(), f)
    rf = st.element.rPr.find(qn("w:rFonts")) if st.element.rPr is not None else None
    if rf is not None and "f:" not in look:
        st.element.rPr.remove(rf)
    return st


def number_headings(d):
    root = d.part.numbering_part.element
    n = max([int(x.get(qn("w:numId"))) for x in root.findall(qn("w:num"))] + [int(x.get(qn("w:abstractNumId"))) for x in root.findall(qn("w:abstractNum"))] + [0]) + 1
    a = element("w:abstractNum", abstractNumId=n)
    element("w:multiLevelType", a, val="multilevel")
    for k in range(3):
        l = element("w:lvl", a, ilvl=k)
        element("w:start", l, val=1)
        element("w:numFmt", l, val="decimal")
        element("w:pStyle", l, val=d.styles[f"Heading {k + 1}"].style_id)
        element("w:lvlText", l, val=".".join(f"%{x + 1}" for x in range(k + 1)))
        element("w:lvlJc", l, val="left")
        element("w:ind", element("w:pPr", l), left=tw(0.76 + k * 0.25), hanging=tw(0.76 + k * 0.25))
    nums = root.findall(qn("w:num"))
    nums[0].addprevious(a) if nums else root.append(a)
    element("w:abstractNumId", element("w:num", root, numId=n), val=n)
    for k in range(3):
        ppr = d.styles[f"Heading {k + 1}"].element.get_or_add_pPr()
        pr = element("w:numPr")
        element("w:ilvl", pr, val=k)
        element("w:numId", pr, val=n)
        at = next((e for e in ppr if e.tag in (qn("w:spacing"), qn("w:ind"), qn("w:outlineLvl"))), None)
        at.addprevious(pr) if at is not None else ppr.append(pr)
    ppr = d.styles["TOC Heading"].element.get_or_add_pPr()   # it is based on Heading 1, but it has no number
    pr = element("w:numPr")
    element("w:numId", pr, val=0)
    ppr.insert(0, pr)


def toc_style(d, k):
    name = f"toc {k}"
    try:
        return d.styles[name]
    except KeyError:
        st = d.styles.add_style(name, WD_STYLE_TYPE.PARAGRAPH)
        st.base_style = d.styles["Normal"]
        st.element.set(qn("w:styleId"), f"TOC{k}")
        st.paragraph_format.space_after = 76200
        if k > 1:
            st.paragraph_format.left_indent = Cm(0.42 * (k - 1))
        return st


def hf(section, slot, t, name):
    P.put_hf(getattr(section, slot), t, name)


def build(page, title, name, after=None):
    """page: a finished page. after(document, [(paragraph of Word, paragraph of the page)]): more changes"""
    NOTES["foot"], NOTES["end"] = [], []
    page = copy.deepcopy(page)
    g = page.get("page") or {}
    if "h" in g:
        g["header"], g["footer"] = g["h"][0], g["f"][0]
    src = P.read(page)
    P.build(page, title, name)
    d = Document(P.OUT / name)
    flat = [q for q in src["paras"] if q["t"] not in ("\f", "\u2000", "\u1680", "\u205f") and not q.get("c")]
    pairs = list(zip(d.paragraphs, flat)) if len(d.paragraphs) >= len(flat) else []
    assert pairs or not flat, (name, len(d.paragraphs), len(flat))
    for k in HEAD:
        s = src["styles"].get(k, {"l": HEAD[k][1], "f": HEAD[k][2]})
        head_style(d, k, s["l"], " ".join(w for w in s["f"].split() if w != "hn"))
    toc = []
    for w, q in pairs:
        o = words(q.get("f", ""))
        st = o.get("st")
        if st in ("h3", "toct", "toc1", "toc2", "toc3"):
            w.style = d.styles["Heading 3"] if st == "h3" else d.styles["TOC Heading"] if st == "toct" else toc_style(d, int(st[3]))
            for r in w.runs:
                if r._r.rPr is not None and st != "toct":
                    r._r.remove(r._r.rPr)
            if w._p.pPr is not None:
                for e in [e for e in w._p.pPr if e.tag not in (qn("w:pStyle"), qn("w:sectPr"))]:
                    w._p.pPr.remove(e)
        if st == "toct":
            toc.append(o.get("tl", "3d"))
        elif st and st.startswith("toc"):
            toc.append(w)
        if o.get("rf"):
            first, n = w._p.pPr, str(900 + int(o["rf"]))
            a, b = element("w:bookmarkStart", id=n, name=f"_Ref{o['rf']}"), element("w:bookmarkEnd", id=n)
            first.addnext(a) if first is not None else w._p.insert(0, a)
            w._p.append(b)
    if any(" hn" in " " + s["f"] for s in src["styles"].values() if isinstance(s, dict) and "f" in s and isinstance(s["f"], str)):
        number_headings(d)
    if toc:
        tl, lines = toc[0], toc[1:]
        s0 = d.sections[0]
        wide = s0.page_width - s0.left_margin - s0.right_margin
        for w in lines:
            ppr = w._p.get_or_add_pPr()
            tabs = element("w:tabs")
            element("w:tab", tabs, val="right", leader={"d": "dot", "l": "underscore", "n": "none"}[tl[1]], pos=round(wide / 635))
            ppr.find(qn("w:pStyle")).addnext(tabs)
        code = f'TOC \\o "1-{tl[0]}" \\h \\z \\u' + (' \\p " "' if tl[1] == "n" else "")
        tmp = runs_of_field(lines[0], code, "x")
        at = lines[0]._p.pPr
        for r in reversed(tmp[:3]):
            at.addnext(r._r)
        tmp[3]._r.getparent().remove(tmp[3]._r)
        lines[-1]._p.append(tmp[4]._r)
    notes_part(d, "foot")
    notes_part(d, "end")
    if g.get("df"):
        d.sections[0].different_first_page_header_footer = True
        hf(d.sections[0], "first_page_header", g["h1"][0], name)
        hf(d.sections[0], "first_page_footer", g["f1"][0], name)
    if g.get("oe"):
        d.settings.odd_and_even_pages_header_footer = True
        hf(d.sections[0], "even_page_header", g["h2"][0], name)
        hf(d.sections[0], "even_page_footer", g["f2"][0], name)
    pns = [words(src["paras"][s["to"]].get("f", "")).get("pn") if s["end"] else g.get("pn") for s in src["secs"]]
    for sec, pn in zip(d.sections, pns):
        if pn:
            f, start = pn.split("_")
            e = element("w:pgNumType", fmt={"1": "decimal", "i": "lowerRoman", "I": "upperRoman", "a": "lowerLetter"}[f], **({"start": start} if start else {}))
            at = sec._sectPr.find(qn("w:cols"))
            at.addprevious(e) if at is not None else sec._sectPr.append(e)
    if after:
        after(d, pairs)
    d.save(P.OUT / name)
    return d
