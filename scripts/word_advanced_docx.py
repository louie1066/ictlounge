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
COUNT = [100]   # the numbers of changes and controls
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
    m = re.match(r'CC (text|date|drop|check) "([^"]*)"(?: "([^"]*)")?$', code)
    if m:
        control(p, m[1], m[2], m[3] or "", result or "")
        return True
    if re.match(r"(REF|PAGEREF) _Ref", code):
        runs_of_field(p, code, result, own)
        return True
    return False


HINT = {"text": "Click or tap here to enter text.", "date": "Click or tap to enter a date.", "drop": "Choose an item."}


def control(p, kind, title, more, val):
    """A content control (w:sdt) in the line, with its placeholder or its answer."""
    COUNT[0] += 1
    w14 = 'xmlns:w14="http://schemas.microsoft.com/office/word/2010/wordml"'
    kinds = {"text": "<w:text/>", "date": f'<w:date><w:dateFormat w:val="{more or "dd/MM/yyyy"}"/><w:lid w:val="en-GB"/><w:storeMappedDataAs w:val="dateTime"/><w:calendar w:val="gregorian"/></w:date>',
             "drop": "<w:dropDownList>" + '<w:listItem w:value="Choose an item."/>' + "".join(f'<w:listItem w:displayText="{esc(x)}" w:value="{esc(x)}"/>' for x in more.split("|") if x) + "</w:dropDownList>",
             "check": f'<w14:checkbox><w14:checked w14:val="{int(bool(val))}"/><w14:checkedState w14:val="2612" w14:font="MS Gothic"/><w14:uncheckedState w14:val="2610" w14:font="MS Gothic"/></w14:checkbox>'}
    if kind == "check":
        run = f'<w:r><w:rPr><w:rFonts w:ascii="MS Gothic" w:eastAsia="MS Gothic" w:hAnsi="MS Gothic" w:hint="eastAsia"/></w:rPr><w:t>{chr(0x2612 if val else 0x2610)}</w:t></w:r>'
    else:
        run = f'<w:r><w:t>{esc(val)}</w:t></w:r>' if val else f'<w:r><w:rPr><w:color w:val="666666"/></w:rPr><w:t>{HINT[kind]}</w:t></w:r>'
    p._p.append(parse_xml(f'<w:sdt {W} {w14}><w:sdtPr><w:alias w:val="{esc(title)}"/><w:tag w:val="{esc(title)}"/><w:id w:val="{4000 + COUNT[0]}"/>' + ("<w:showingPlcHdr/>" if not val and kind != "check" else "") + f"{kinds[kind]}</w:sdtPr><w:sdtContent>{run}</w:sdtContent></w:sdt>"))


def protect_forms(d):
    """Restrict Editing: Filling in forms, with no password."""
    s = d.settings.element
    e = element("w:documentProtection", edit="forms", enforcement=1)
    at = next((x for x in s if x.tag in (qn("w:defaultTabStop"), qn("w:characterSpacingControl"), qn("w:compat"))), None)
    at.addprevious(e) if at is not None else s.append(e)


def as_template(name, new):
    """A copy of a .docx file as a .dotx template."""
    import zipfile
    a = "application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"
    with zipfile.ZipFile(P.OUT / name) as z, zipfile.ZipFile(P.OUT / new, "w", zipfile.ZIP_DEFLATED) as o:
        for i in z.namelist():
            b = z.read(i)
            o.writestr(i, b.replace(a.encode(), a.replace("document.main", "template.main").encode()) if i == "[Content_Types].xml" else b)
    print("wrote", new)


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


PEOPLE = {"You": ("Alex Reed", "AR"), "Mina": ("Mina Okoro", "MO"), "Theo": ("Theo Lind", "TL"), "Ana": ("Ana Silva", "AS")}
DATE = "2026-12-26T09:00:00Z"


def put_review(p, t, look, own):
    """Tracked changes (w:ins, w:del) and the places of comments."""
    v = words(look)
    if not any(k in v for k in ("ti", "td", "cm")) or t == "\ufffc":
        return False
    r = p.add_run(t)
    font(r.font, " ".join(w for w in own.split() if not w.startswith(("ti:", "td:", "cm:"))))
    e = r._r
    for k, tag in (("td", "w:del"), ("ti", "w:ins")):
        if k in v:
            COUNT[0] += 1
            x = element(tag, id=COUNT[0], author=PEOPLE[v[k]][0], date=DATE)
            e.addprevious(x)
            x.append(e)
            e = x
            if k == "td":
                for w in r._r.findall(qn("w:t")):
                    w.tag = qn("w:delText")
                    w.set(qn("xml:space"), "preserve")
    if "cm" in v:
        e.addprevious(element("w:commentRangeStart", id=v["cm"]))
        e.addnext(element("w:commentRangeEnd", id=v["cm"]))
    return True


def comments(d, cms, track=False):
    """The comments with their replies, and which ones are resolved. cms: jobs.cm of the page"""
    body, xs, xe, n = d.element.body, "", "", 0
    ids = {}
    for e in list(body.iter(qn("w:commentRangeStart"))):   # one start and one end for each comment
        i = e.get(qn("w:id"))
        if i in ids:
            e.getparent().remove(e)
        ids.setdefault(i, None)
    for e in reversed(list(body.iter(qn("w:commentRangeEnd")))):
        i = e.get(qn("w:id"))
        if ids.get(i) is not None:
            e.getparent().remove(e)
        else:
            ids[i] = e
    esc_ = lambda t: esc(t).replace("&quot;", '"')   # noqa: E731
    for i in ids:
        c = cms[i]
        first = f"{0x3A000000 + 16 * int(i):08X}"
        start = next(e for e in body.iter(qn("w:commentRangeStart")) if e.get(qn("w:id")) == i)
        for k, x in enumerate([c, *c.get("re", [])]):
            wid, pid = (i if not k else str(200 + n)), (first if not k else f"{0x3B000000 + n:08X}")
            n += 1
            who, short = PEOPLE[x["by"]]
            xs += f'<w:comment w:id="{wid}" w:author="{who}" w:date="{DATE}" w:initials="{short}"><w:p w14:paraId="{pid}"><w:r><w:t xml:space="preserve">{esc_(x["t"])}</w:t></w:r></w:p></w:comment>'
            xe += f'<w15:commentEx w15:paraId="{pid}"' + (f' w15:paraIdParent="{first}"' if k else "") + f' w15:done="{int(bool(c.get("done")))}"/>'
            if k:
                start.addnext(element("w:commentRangeStart", id=wid))
                ids[i].addnext(element("w:commentRangeEnd", id=wid))
            r = element("w:r")
            element("w:commentReference", r, id=wid)
            last = ids[i]
            while last.getnext() is not None and (last.getnext().tag == qn("w:commentRangeEnd") or last.getnext().find(qn("w:commentReference")) is not None):
                last = last.getnext()
            last.addnext(r)
    if xs:
        n14 = 'xmlns:w14="http://schemas.microsoft.com/office/word/2010/wordml" xmlns:mc="http://schemas.openxmlformats.org/markup-compatibility/2006" mc:Ignorable="w14"'
        add_part(d, "comments", "comments", f"<w:comments {W} {n14}>{xs}</w:comments>", "application/vnd.openxmlformats-officedocument.wordprocessingml.comments+xml")
        part = Part(PackURI("/word/commentsExtended.xml"), "application/vnd.openxmlformats-officedocument.wordprocessingml.commentsExtended+xml", f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><w15:commentsEx xmlns:w15="http://schemas.microsoft.com/office/word/2012/wordml">{xe}</w15:commentsEx>'.encode(), d.part.package)
        d.part.relate_to(part, "http://schemas.microsoft.com/office/2011/relationships/commentsExtended")
    if track:
        s = d.settings.element
        e = element("w:trackRevisions")
        at = next((x for x in s if x.tag in (qn("w:defaultTabStop"), qn("w:characterSpacingControl"), qn("w:compat"))), None)
        at.addprevious(e) if at is not None else s.append(e)


ORDER = ("pStyle keepNext keepLines pageBreakBefore framePr widowControl numPr suppressLineNumbers pBdr shd tabs suppressAutoHyphens kinsoku wordWrap overflowPunct topLinePunct autoSpaceDE autoSpaceDN bidi adjustRightInd snapToGrid "
         "spacing ind contextualSpacing mirrorIndents suppressOverlap jc textDirection textAlignment textboxTightWrap outlineLvl divId cnfStyle rPr sectPr pPrChange").split()


def tidy_order(root):
    """The settings of a paragraph have a fixed order in the file format."""
    for ppr in root.iter(qn("w:pPr")):
        kids = sorted(ppr, key=lambda e: ORDER.index(e.tag.split("}")[1]))
        if list(ppr) != kids:
            for e in kids:
                ppr.append(e)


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
    tidy_order(d.styles.element)
    tidy_order(d.element)
    d.save(P.OUT / name)
    return d
