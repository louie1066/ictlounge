"""Makes the practice files and model answers of Word Expert in files/word-expert/. Run: python3 scripts/make_word_expert_practice.py 1
Give the section numbers, so files of older sections are not written again. Needs python-docx, openpyxl and node. No file has a macro in it."""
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


def protect(doc, kind):
    """Restrict Editing with no password."""
    X.protect_forms(doc)
    doc.settings.element.find(qn("w:documentProtection")).set(qn("w:edit"), kind)


if __name__ == "__main__":
    for n in sys.argv[1:]:
        globals()[f"section_{n}"]()
