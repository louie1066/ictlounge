"""Makes the Word Basic practice files and model answers in files/word-course/. Run: python3 scripts/make_word_practice.py 1
Give the section number, so files of older sections are not written again. Needs python-docx.
Every file uses real Word features (the Normal style and its spacing), not empty lines or rows of spaces."""
import datetime
import json
import subprocess
import sys
from pathlib import Path

from docx import Document
from docx.oxml.ns import qn
from docx.enum.text import WD_COLOR_INDEX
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
           "darkblue": "002060", "purple": "7030A0", "lightgrey": "BFBFBF"}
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


def section_3():
    """The club notice from the project (scripts/make_word_section3.py), before and after."""
    from make_word_section3 import lessons
    step = next(s for s in lessons()[-1]["steps"] if s.get("project"))
    for name, title, paras in zip(("section-3-practice.docx", "section-3-model-answer.docx"), ("Club notice (practice)", "Club notice (model answer)"), solved(step)):
        d = new_document(title)
        for p in paras:
            add_formatted(d, p)
        save(d, name)


if __name__ == "__main__":
    for num in sys.argv[1:] or ["1"]:
        globals()[f"section_{num}"]()
