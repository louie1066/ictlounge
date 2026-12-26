"""Makes the practice files and model answers of Word Expert in files/word-expert/. Run: python3 scripts/make_word_expert_practice.py 1
Give the section numbers, so files of older sections are not written again. Needs python-docx, openpyxl and node. No file has a macro in it."""
from pathlib import Path
import json
import sys

import make_word_advanced_practice as V
from make_word_advanced_practice import P, X, element, qn, page_of, words, workbook   # noqa: F401
from docx import Document

OUT = V.OUT = P.OUT = V.ROOT / "files" / "word-expert"
OUT.mkdir(parents=True, exist_ok=True)
V.CONTENT = V.ROOT / "content" / "word-expert"
V.JS = V.JS.replace('require("./js/word-advanced.js");', 'require("./js/word-advanced.js");require("./js/word-expert.js");')
LANG = {"es": "es-ES", "fr": "fr-FR", "de": "de-DE", "it": "it-IT", "ar": "ar-EG", "he": "he-IL"}


COUNT = [0]


def put_open(p, t, look, own):
    """An exception: a part that everyone may change."""
    if "ev" not in words(look) or t == "\ufffc":
        return False
    COUNT[0] += 1
    element("w:permStart", p._p, id=7000 + COUNT[0], edGrp="everyone")
    r = p.add_run(t)
    P.font(r.font, " ".join(w for w in own.split() if w != "ev"))
    element("w:permEnd", p._p, id=7000 + COUNT[0])
    return True


def put_lang(p, t, look, own):
    """The proofing language of words, or no check at all."""
    v = words(look)
    if not any(k in v for k in ("la", "np")) or t == "\ufffc":
        return False
    r = p.add_run(t)
    P.font(r.font, " ".join(w for w in own.split() if not w.startswith("la:") and w != "np"))
    pr = r._r.get_or_add_rPr()
    if "np" in v:
        element("w:noProof", pr)
    if "la" in v:
        element("w:lang", pr, val=LANG[v["la"]], bidi=LANG[v["la"]])
    return True


P.EXTRA_RUNS.insert(0, put_lang)
P.EXTRA_RUNS.insert(0, put_open)


def step(section, lesson, n=-1):
    """A task of a lesson: (its page, its finished page). n: which one"""
    les = next(x for x in json.loads((V.CONTENT / f"section-{section}.json").read_text(encoding="utf-8"))["lessons"] if x["id"] == lesson)
    s = [x for x in les["steps"] if x["type"] == "code"][n]
    return s["doc"], s["finish"]


def section_1():
    d, f = step(1, "section-1-quiz-and-project")
    X.build(page_of(d), "New hours", "compass-notice.docx")
    X.build(page_of(f), "New hours (model answer)", "section-1-model-answer.docx")


def section_2():
    d, f = step(2, "section-2-quiz-and-project")
    for n in ("may", "june"):
        X.build(page_of(d["docs"][f"boat-rules-{n}.docx"]), "Boat rules", f"boat-rules-{n}.docx")
    X.build(page_of(f), "Boat rules (model answer)", "section-2-model-answer.docx", lambda doc, pairs: protect(doc, "readOnly"))


def section_3():
    d, f = step(3, "section-3-quiz-and-project")
    X.build(page_of(d), "Railway list", "railway-list.docx")
    X.build(page_of(f), "Railway list (model answer)", "section-3-model-answer.docx")


def section_4():
    d, f = step(4, "section-4-quiz-and-project")
    X.build(page_of(d), "Our dogs", "rescue-dogs-text.docx")
    X.build(page_of(f), "Our dogs (model answer)", "section-4-model-answer.docx", lambda doc, pairs: layout(doc, pairs, f))


def layout(doc, pairs, f):
    """Hyphens, line numbers, and the settings Style based on and Style for following paragraph."""
    s = doc.settings.element
    if f["jobs"].get("hy", {}).get("m") == "auto":
        s.insert(0, element("w:autoHyphenation"))
        order = [qn("w:" + t) for t in "writeProtection view zoom removePersonalInformation removeDateAndTime doNotDisplayPageBoundaries displayBackgroundShape printPostScriptOverText printFractionalCharacterWidth printFormsData embedTrueTypeFonts embedSystemFonts saveSubsetFonts saveFormsData mirrorMargins alignBordersAndEdges bordersDoNotSurroundHeader bordersDoNotSurroundFooter gutterAtTop hideSpellingErrors hideGrammaticalErrors activeWritingStyle proofState formsDesign attachedTemplate linkStyles stylePaneFormatFilter stylePaneSortMethod documentType mailMerge revisionView trackRevisions doNotTrackMoves doNotTrackFormatting documentProtection autoFormatOverride styleLockTheme styleLockQFSet defaultTabStop autoHyphenation".split()]
        for e in sorted([e for e in s if e.tag in order], key=lambda e: order.index(e.tag), reverse=True):   # the settings have a fixed order in the file
            s.remove(e)
            s.insert(0, e)
    if f["jobs"].get("ln", {}).get("m") == "cont":
        for sec in doc.sections:
            e = element("w:lnNumType", countBy=1, restart="continuous")
            at = sec._sectPr.find(qn("w:cols"))
            at.addprevious(e) if at is not None else sec._sectPr.append(e)
    for w, q in pairs:
        o = words(q.get("f", ""))
        ppr = w._p.get_or_add_pPr()
        for k, tag in (("sl", "w:suppressLineNumbers"), ("dh", "w:suppressAutoHyphens")):
            if k in o:
                element(tag, ppr)
    names = {k: k[2:].replace("_", " ") for k in f.get("styles", {})}
    for k, v in f.get("styles", {}).items():
        if k[:2] in ("x-", "y-") and names[k] in [x.name for x in doc.styles]:
            st = doc.styles[names[k]]
            if v.get("base", "normal") in names:
                st.base_style = doc.styles[names[v["base"]]]
            if v.get("nx") in names:
                st.next_paragraph_style = doc.styles[names[v["nx"]]]


def section_5():
    d, f = step(5, "section-5-quiz-and-project")
    X.build(page_of(d), "Furniture repairs", "furniture-repairs-text.docx", lambda doc, pairs: themed(doc, pairs, d))
    X.build(page_of(f), "Furniture repairs (model answer)", "section-5-model-answer.docx", lambda doc, pairs: themed(doc, pairs, f))


CSETS = {"Office": {"d2": "0E2841", "a1": "156082", "a2": "E97132", "a3": "196B24", "hl": "467886"}}
FNAME = {"aptos": "Aptos", "arial": "Arial", "calibri": "Calibri", "georgia": "Georgia", "impact": "Impact", "times": "Times New Roman", "verdana": "Verdana"}
SLOT = {"d2": ("dk2", "text2"), "a1": ("accent1", "accent1"), "a2": ("accent2", "accent2"), "a3": ("accent3", "accent3"), "hl": ("hlink", "hyperlink")}


def themed(doc, pairs, f, heads=True):
    """The colours and fonts of the page as the real theme of the file, and theme colours and fonts in the styles and words."""
    import re
    j = f["jobs"]
    c = j.get("cset", {}).get(j["th"]["c"]) or CSETS["Office"]
    fo = j.get("fset", {}).get(j["th"]["f"]) or {"h": "aptos", "b": "aptos"}
    part = next(r.target_part for r in doc.part.rels.values() if r.reltype.endswith("/theme"))
    x = part.blob.decode("utf-8")
    for k, (tag, _) in SLOT.items():
        x = re.sub(rf"(<a:{tag}>).*?(</a:{tag}>)", rf'\g<1><a:srgbClr val="{c[k]}"/>\g<2>', x, flags=re.S)
    for tag, k in (("majorFont", "h"), ("minorFont", "b")):
        x = re.sub(rf'(<a:{tag}>\s*<a:latin typeface=")[^"]*', rf"\g<1>{FNAME[fo[k]]}", x)
    x = re.sub(r'(<a:theme [^>]*name=")[^"]*', rf'\g<1>{j["th"]["name"]}', x, count=1)
    part._blob = x.encode("utf-8")

    def look(rpr, l):
        o = words(l)
        if o.get("tf"):
            fonts = rpr.find(qn("w:rFonts"))
            if fonts is not None:
                rpr.remove(fonts)
            t = "majorHAnsi" if o["tf"] == "h" else "minorHAnsi"
            fonts = element("w:rFonts", asciiTheme=t, hAnsiTheme=t)
            at = rpr.find(qn("w:rStyle"))
            at.addnext(fonts) if at is not None else rpr.insert(0, fonts)
        if o.get("tc"):
            old = rpr.find(qn("w:color"))
            new = element("w:color", val=c[o["tc"]], themeColor=SLOT[o["tc"]][1])
            if old is not None:
                old.addprevious(new)
                rpr.remove(old)
            else:
                after = [e for e in rpr if e.tag in [qn("w:" + t) for t in ("spacing", "w", "kern", "position", "sz", "szCs", "highlight", "u")]]
                after[0].addprevious(new) if after else rpr.append(new)

    n = doc.styles["Normal"].element.get_or_add_rPr()
    look(n, "tf:b")
    for k, name in (("title", "Title"), ("h1", "Heading 1"), ("h2", "Heading 2")):
        if f.get("styles", {}).get(k):
            look(doc.styles[name].element.get_or_add_rPr(), f["styles"][k]["l"])
    for w, q in pairs:
        for r in w.runs:
            for _, l in q.get("m", [])[:1]:
                look(r._r.get_or_add_rPr(), " ".join(y for y in l.split() if y[:3] in ("tc:", "tf:")))
    for t in doc.tables if heads else []:
        for cell in t.rows[0].cells:
            pr = cell._tc.get_or_add_tcPr()
            for old in pr.findall(qn("w:shd")):
                pr.remove(old)
            shd = element("w:shd", val="clear", color="auto", fill=c["a1"], themeFill="accent1")
            at = pr.find(qn("w:tcMar"))
            at.addprevious(shd) if at is not None else pr.append(shd)


def section_6():
    d, f = step(6, "section-6-quiz-and-project")
    X.build(page_of(d), "Letter to Mr Sato", "cat-boarding-letter.docx")

    def blocks(doc, pairs):
        doc.add_page_break()
        doc.add_heading("The building blocks in ginger-cat.dotx", 2)
        l = [b for b in f["jobs"]["bb"]]
        t = doc.add_table(rows=1, cols=5)
        t.style = "Table Grid"
        for c, w in zip(t.rows[0].cells, ("Name", "Gallery", "Category", "Options", "Text")):
            c.text = ""
            c.paragraphs[0].add_run(w).bold = True
        for b in l:
            for c, w in zip(t.add_row().cells, (b["n"], b["g"], b["c"], {"here": "Insert content only", "para": "Insert content in its own paragraph"}[b["o"]], "\n".join(q["t"] for q in b["p"]))):
                c.text = w
        doc.add_paragraph("The block x is Vet now. Closing 2020 is deleted.")
    X.build(page_of(f), "Letter to Mr Sato (model answer)", "section-6-model-answer.docx", blocks)


def section_7():
    d, f = step(7, "section-7-quiz-and-project")
    drawn("tree", "boat")
    X.build(page_of(d), "Cave survey", "cave-survey-text.docx")
    X.build(page_of(f), "Cave survey (model answer)", "section-7-model-answer.docx", lambda doc, pairs: fields7(doc, pairs, f))


def drawn(*names):
    """Our drawings (images/word-pics) as PNG files for the Word documents. Needs rsvg-convert."""
    import subprocess
    out = Path(__file__).resolve().parent.parent
    for n in names:
        subprocess.run(["rsvg-convert", "-w", "600", "-o", str(out / "files" / "word-expert" / f"{n}.png"), str(out / "images" / "word-pics" / f"{n}.svg")], check=True)


def field(before, code, text, vanish=False, first=True, last=True):
    """A field with its result, as runs after the element "before". first and last: a field over some paragraphs starts and ends in different ones."""
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn as q

    def run(tag=None, t=None, **kw):
        r = OxmlElement("w:r")
        if vanish:
            pr = OxmlElement("w:rPr")
            pr.append(OxmlElement("w:vanish"))
            r.append(pr)
        if tag:
            e = OxmlElement(tag)
            for k, v in kw.items():
                e.set(q("w:" + k), v)
            if t is not None:
                e.text = t
                e.set("{http://www.w3.org/XML/1998/namespace}space", "preserve")
            r.append(e)
        return r
    out = []
    if first:
        out += [run("w:fldChar", fldCharType="begin"), run("w:instrText", code)] + ([] if vanish else [run("w:fldChar", fldCharType="separate")])
    for i, bit in enumerate(text.split("\t") if text else []):
        out += ([run("w:tab")] if i else []) + ([run("w:t", bit)] if bit else [])
    if last:
        out.append(run("w:fldChar", fldCharType="end"))
    for e in out:
        before.addnext(e)
        before = e
    return before


def fields7(doc, pairs, f):
    """Captions with SEQ, a table of figures with TOC \\c, index entries with XE and an index with INDEX."""
    import re
    from docx.oxml import OxmlElement
    num = f["jobs"].get("num", {})
    groups = {}
    for n, (w, q) in enumerate(pairs):
        o = words(q.get("f", ""))
        t = w.text
        if "cp" in o:
            label = o["cp"].replace("_", " ")
            m = re.match(re.escape(label) + r" ([\d.\-]+)(.*)$", t)
            ppr = w._p.pPr
            for r in list(w.runs):
                r._r.getparent().remove(r._r)
            w.add_run(label + " ")
            at = w.runs[-1]._r
            c = num.get(label)
            if c and c["ch"]:
                a, b = m[1].rsplit(c["sep"], 1)
                at = field(at, " STYLEREF 1 \\s ", a)
                r = OxmlElement("w:r")
                x = OxmlElement("w:t")
                x.text = c["sep"]
                r.append(x)
                at.addnext(r)
                at = field(r, f" SEQ {label} \\* ARABIC \\s 1 ", b)
            else:
                at = field(at, f" SEQ {label} \\* ARABIC ", m[1])
            r = OxmlElement("w:r")
            x = OxmlElement("w:t")
            x.text = m[2]
            x.set("{http://www.w3.org/XML/1998/namespace}space", "preserve")
            r.append(x)
            at.addnext(r)
            assert ppr is None or w._p.pPr is ppr
        elif "{XE" in t:
            runs = "".join(r.text for r in w.runs)
            for r in list(w.runs):
                r._r.getparent().remove(r._r)
            for bit in re.split(r"(\{XE[^}]*\})", runs):
                if bit.startswith("{XE"):
                    if not w.runs:
                        w.add_run("")
                    field(list(w._p)[-1], " " + bit[1:-1] + " ", "", vanish=True)
                elif bit:
                    w.add_run(bit)
        elif "tg" in o or "ix" in o:
            groups.setdefault("tg:" + o["tg"] if "tg" in o else "ix", []).append(w)
    for k, l in groups.items():
        code = f' TOC \\h \\z \\c "{k[3:]}" ' if k != "ix" else f' INDEX \\c "{f["jobs"]["ix"]["cols"]}" '
        for i, w in enumerate(l):
            t = w.text
            for r in list(w.runs):
                r._r.getparent().remove(r._r)
            w.add_run("")
            field(w.runs[0]._r, code, t, first=i == 0, last=i == len(l) - 1)
            if "\t" in t:
                w.paragraph_format.tab_stops.add_tab_stop(doc.sections[0].page_width - doc.sections[0].left_margin - doc.sections[0].right_margin, 2, 1)


def section_8():
    d, f = step(8, "section-8-quiz-and-project")
    d = {**d, "jobs": {**d["jobs"], "refs": {}}}
    X.build(page_of(d), "Peatland briefing", "peatland-briefing-text.docx")
    X.build(page_of(f), "Peatland briefing (model answer)", "section-8-model-answer.docx", lambda doc, pairs: sources8(doc, pairs, f["jobs"]))


def sources8(doc, pairs, j):
    """The Current List as the bibliography part of the file, CITATION fields in the text and a BIBLIOGRAPHY field for the list."""
    import re
    import uuid
    from xml.sax.saxutils import escape
    from docx.opc.packuri import PackURI
    from docx.opc.part import Part
    ns = "http://schemas.openxmlformats.org/officeDocument/2006/bibliography"
    rel = "http://schemas.openxmlformats.org/officeDocument/2006/relationships/"
    kinds = {"book": "Book", "web": "InternetSite", "report": "Report"}
    body = ""
    for n, (tag, s) in enumerate(j["refs"].items(), 1):
        who = f"<b:Corporate>{escape(s['corp'])}</b:Corporate>" if s.get("corp") else "<b:NameList>" + "".join("<b:Person><b:Last>{}</b:Last><b:First>{}</b:First></b:Person>".format(*(escape(x.strip()) for x in a.split(","))) for a in s["au"].split(";")) + "</b:NameList>"
        body += f"<b:Source><b:Tag>{tag}</b:Tag><b:SourceType>{kinds[s['k']]}</b:SourceType><b:Guid>{{{str(uuid.uuid5(uuid.NAMESPACE_URL, tag)).upper()}}}</b:Guid><b:Author><b:Author>{who}</b:Author></b:Author>" + "".join(f"<b:{e}>{escape(s[k])}</b:{e}>" for k, e in (("ti", "Title"), ("y", "Year"), ("city", "City"), ("pub", "Publisher"), ("site", "InternetSiteTitle"), ("url", "URL")) if s.get(k)) + f"<b:RefOrder>{n}</b:RefOrder></b:Source>"
    xml = f'<?xml version="1.0" encoding="UTF-8" standalone="no"?><b:Sources SelectedStyle="\\APASixthEditionOfficeOnline.xsl" StyleName="APA" Version="6" xmlns:b="{ns}" xmlns="{ns}">{body}</b:Sources>'
    props = f'<?xml version="1.0" encoding="UTF-8" standalone="no"?><ds:datastoreItem ds:itemID="{{{str(uuid.uuid5(uuid.NAMESPACE_URL, "peat")).upper()}}}" xmlns:ds="http://schemas.openxmlformats.org/officeDocument/2006/customXml"><ds:schemaRefs><ds:schemaRef ds:uri="{ns}"/></ds:schemaRefs></ds:datastoreItem>'
    pk = doc.part.package
    old = [r.target_part for r in doc.part.rels.values() if r.reltype.endswith("/customXml") and b"bibliography" in r.target_part.blob]
    if old:   # the empty file has such a part already, and there must be only one
        old[0]._blob = xml.encode("utf-8")
    else:
        item = Part(PackURI("/customXml/item9.xml"), "application/xml", xml.encode("utf-8"), pk)
        item.relate_to(Part(PackURI("/customXml/itemProps9.xml"), "application/vnd.openxmlformats-officedocument.customXmlProperties+xml", props.encode("utf-8"), pk), rel + "customXmlProps")
        doc.part.relate_to(item, rel + "customXml")
    bib = []
    for w, q in pairs:
        if "bi" in words(q.get("f", "")):
            bib.append(w)
            continue
        if not any("ct:" in l for _, l in q.get("m", [])):
            continue
        at, bits = 0, []
        for n, l in q["m"]:
            bits.append((q["t"][at:at + n], words(l).get("ct")))
            at += n
        for r in list(w.runs):
            r._r.getparent().remove(r._r)
        for t, ct in bits:
            if not ct:
                w.add_run(t)
                continue
            c = (ct.split("/") + ["", ""])[:3]
            field(list(w._p)[-1], f" CITATION {c[0]}" + (f" \\p {c[1]}" if c[1] else "") + (" \\n" if "a" in c[2] else "") + " \\l 2057 ", t)
    for i, w in enumerate(bib):   # the field starts in the first line and ends in the last one
        first, last = w.runs[0]._r, w.runs[-1]._r
        if i == 0:
            for kind, code in (("begin", ""), ("", " BIBLIOGRAPHY "), ("separate", "")):
                r = element("w:r")
                r.append(element("w:fldChar", fldCharType=kind) if kind else element("w:instrText"))
                if code:
                    r[0].text = code
                    r[0].set("{http://www.w3.org/XML/1998/namespace}space", "preserve")
                first.addprevious(r)
        if i == len(bib) - 1:
            r = element("w:r")
            r.append(element("w:fldChar", fldCharType="end"))
            last.addnext(r)
    assert bib and re


def section_9():
    d, f = step(9, "section-9-quiz-and-project")
    X.build(page_of(strip(d)), "Incident form", "gliding-club-form-text.docx")
    X.build(page_of(strip(f)), "Incident form (model answer)", "section-9-model-answer.docx", lambda doc, pairs: form9(doc, pairs, f))


def strip(d):
    """The page with only its words: no controls, no fields and no header."""
    d = json.loads(json.dumps(d))
    for x in d["paras"]:
        if isinstance(x, dict):
            x["t"] = x["t"].replace("\ufffc", "")
            x["m"] = [[n, l] for n, l in x.get("m", []) if "p:fd" not in l]
            x["f"] = " ".join(w for w in x.get("f", "").split() if not w.startswith("rs:"))
    for k in ("h", "header"):
        d.get("page", {}).pop(k, None)
    d.get("styles", {}).pop("y-Answer", None)
    return d


def form9(doc, pairs, f):
    """Real content controls with titles, prompts and locks, a repeating section, a custom property with its field, and StyleRef in the header."""
    import re
    from urllib.parse import unquote
    from docx.opc.packuri import PackURI
    from docx.opc.part import Part
    from docx.oxml import parse_xml
    from docx.shared import Cm
    from xml.sax.saxutils import quoteattr as qa
    w = 'xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" xmlns:w15="http://schemas.microsoft.com/office/word/2012/wordml"'
    n = [7000]

    def sdt(k, title, more, sets, val):
        n[0] += 1
        o = dict((x.split("=") + [True])[:2] for x in sets.split(";") if x)
        hint = o.get("p") or {"drop": "Choose an item.", "combo": "Choose an item.", "text": "Click or tap here to enter text."}.get(k, "")
        items = '<w:listItem w:value="Choose an item."/>' + "".join(f"<w:listItem w:displayText={qa(x)} w:value={qa(x)}/>" for x in more.split("|") if x)
        kind = {"drop": f"<w:dropDownList>{items}</w:dropDownList>", "combo": f"<w:comboBox>{items}</w:comboBox>", "text": "<w:text/>", "pic": "<w:picture/>"}[k]
        lock = {(True, True): "sdtContentLocked", (True, False): "sdtLocked", (False, True): "contentLocked"}.get((bool(o.get("d")), bool(o.get("e"))))
        run = f"<w:r><w:t>{val}</w:t></w:r>" if val else f'<w:r><w:rPr><w:color w:val="666666"/></w:rPr><w:t>{hint}</w:t></w:r>'
        return parse_xml(f"<w:sdt {w}><w:sdtPr><w:alias w:val={qa(title)}/><w:tag w:val={qa(title)}/><w:id w:val=\"{n[0]}\"/>" + (f'<w:lock w:val="{lock}"/>' if lock else "") + ("" if val else "<w:showingPlcHdr/>") + f"{kind}</w:sdtPr><w:sdtContent>{run}</w:sdtContent></w:sdt>")

    items = {}
    for (p, _), x in zip(pairs, f["paras"]):
        x = x if isinstance(x, dict) else {"t": x}
        for _, l in x.get("m", []):
            m = re.search(r"p:fd;(\S+)", l)
            if not m:
                continue
            bits = m[1].split(";")
            alt, val = unquote(bits[4]), unquote(bits[5])[1:] if len(bits) > 5 else ""
            c = re.match(r'CC (\w+) "([^"]*)"(?: "([^"]*)")?(?: "([^"]*)")?$', alt)
            if c and c[1] == "pic":   # the picture stands in for a photo, as in Word's own empty picture control
                r = p.add_run()
                r.add_picture(str(Path(__file__).resolve().parent.parent / "files" / "word-expert" / "boat.png"), Cm(3))
                e = sdt("pic", c[2], "", c[4] or "", "x")
                box = e.find(qn("w:sdtContent"))
                box.clear()
                box.append(r._r)
                p._p.append(e)
            elif c:
                p._p.append(sdt(c[1], c[2], c[3] or "", c[4] or "", val))
            else:
                p.add_run("")
                field(list(p._p)[-1], " " + alt[5:] + " ", val)
        rs = words(x.get("f", "")).get("rs")
        if rs:
            items.setdefault(rs, []).append(p._p)
    outer = parse_xml(f'<w:sdt {w}><w:sdtPr><w:alias w:val={qa(f["jobs"]["rep"]["t"])}/><w:id w:val="6001"/><w15:repeatingSection/></w:sdtPr><w:sdtContent/></w:sdt>')
    first = items["1"][0]
    first.addprevious(outer)
    for k in sorted(items):
        one = parse_xml(f'<w:sdt {w}><w:sdtPr><w:id w:val="{6001 + int(k)}"/><w15:repeatingSectionItem/></w:sdtPr><w:sdtContent/></w:sdt>')
        for e in items[k]:
            one.find(qn("w:sdtContent")).append(e)
        outer.find(qn("w:sdtContent")).append(one)
    h = doc.sections[0].header.paragraphs[0]
    h.add_run("")
    field(list(h._p)[-1], ' STYLEREF "Heading 1" ', "Incident form")
    custom_property(doc, "FormNo", f["jobs"]["props"]["FormNo"])


def custom_property(doc, name, value):
    """File > Info > Advanced Properties > Custom: one text property."""
    from docx.opc.packuri import PackURI
    from docx.opc.part import Part
    vt = "http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes"
    xml = f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Properties xmlns="http://schemas.openxmlformats.org/officeDocument/2006/custom-properties" xmlns:vt="{vt}"><property fmtid="{{D5CDD505-2E9C-101B-9397-08002B2CF9AE}}" pid="2" name="{name}"><vt:lpwstr>{value}</vt:lpwstr></property></Properties>'
    pk = doc.part.package
    pk.relate_to(Part(PackURI("/docProps/custom.xml"), "application/vnd.openxmlformats-officedocument.custom-properties+xml", xml.encode("utf-8"), pk), "http://schemas.openxmlformats.org/officeDocument/2006/relationships/custom-properties")


def section_10():
    d, f = step(10, "section-10-quiz-and-project")
    P.PAPER.update({"dl": (11, 22), "c5": (16.2, 22.9), "c6": (11.4, 16.2)})
    workbook("puppet-theatre-friends.xlsx", d["lists"]["puppet-theatre-friends.xlsx"], "Friends")
    V.finished_letters(f, "Theatre envelopes (model answer)", "section-10-model-answer.docx")


def section_11():
    d, f = step(11, "section-11-quiz-and-project")
    X.build(page_of(d), "Plant list", "plant-list.docx")
    old, new = (x["jobs"]["mods"]["Normal.dotm"]["NewMacros"] for x in (d, f))
    (Path(__file__).resolve().parent.parent / "files" / "word-expert" / "plant-macros.txt").write_text(old.replace("\n", "\r\n"), encoding="utf-8-sig")
    print("wrote plant-macros.txt")

    def listing(doc, pairs):
        from docx.shared import Pt
        doc.add_page_break()
        doc.add_heading("The finished code", 2)
        doc.add_paragraph("This is only text. No macro is inside this file.")
        for l in new.split("\n"):
            p = doc.add_paragraph()
            p.paragraph_format.space_after = Pt(0)
            r = p.add_run(l)
            r.font.name, r.font.size = "Consolas", Pt(10)
    X.build(page_of(f), "Plant list (model answer)", "section-11-model-answer.docx", listing)


def section_12():
    d, f = step(12, "work-project", 0)[0], step(12, "work-project", 4)[1]   # the messy text and the finished book
    drawn("lighthouse", "bicycle")
    X.build(page_of(d), "Handbook", "residents-handbook-text.docx")
    f = json.loads(json.dumps(f))
    f["page"].pop("h", None)
    line = next(x for x in f["paras"] if x["t"].startswith("Edition: "))
    line["t"], line["m"] = "Edition: ", []

    def book(doc, pairs):
        themed(doc, pairs, f, heads=False)
        fields7(doc, pairs, f)
        sources8(doc, pairs, f["jobs"])
        w = next(w for w, q in pairs if q["t"].startswith("Edition: "))
        field(list(w._p)[-1], " DOCPROPERTY Edition ", f["jobs"]["props"]["Edition"])
        custom_property(doc, "Edition", f["jobs"]["props"]["Edition"])
        h = doc.sections[0].header.paragraphs[0]
        h.add_run("")
        field(list(h._p)[-1], ' STYLEREF "Heading 1" ', "Your flat")
    X.build(page_of(f), "Residents' Handbook (model answer)", "section-12-model-answer.docx", book)


def protect(doc, kind):
    """Restrict Editing with no password."""
    X.protect_forms(doc)
    doc.settings.element.find(qn("w:documentProtection")).set(qn("w:edit"), kind)


if __name__ == "__main__":
    for n in sys.argv[1:]:
        globals()[f"section_{n}"]()
