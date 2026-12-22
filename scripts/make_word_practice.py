"""Makes the Word Basic practice files and model answers in files/word-course/. Run: python3 scripts/make_word_practice.py 1
Give the section number, so files of older sections are not written again. Needs python-docx.
Every file uses real Word features (the Normal style and its spacing), not empty lines or rows of spaces."""
import datetime
import sys
from pathlib import Path

from docx import Document
from docx.oxml.ns import qn
from docx.shared import Cm, Pt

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


if __name__ == "__main__":
    for num in sys.argv[1:] or ["1"]:
        globals()[f"section_{num}"]()
