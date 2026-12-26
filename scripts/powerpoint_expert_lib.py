"""What the section scripts of PowerPoint Expert share (scripts/make_powerpoint_expert_sectionN.py). It is scripts/powerpoint_advanced_lib.py with other folders and names, a shorter way to write the notes, and the checks of
js/powerpoint-expert.js. Plan: claude/powerpoint-expert-course-plan.md in the project."""
import powerpoint_advanced_lib as lib
from powerpoint_advanced_lib import ROOT, adv, box, chk, deck, fill, first, learn, only, pic, practice, q, same, shape, slide, sol, table, task, two, words  # noqa: F401

PC = lib.PC = ROOT / "content" / "powerpoint-expert"
SAVE_IN = {"folders": ["Documents", "Work"], "name": "Presentation1"}
ALLS = ["new", "delete", "move", "duplicate", "show"]
ALT = {}


def img(name):
    if not ALT:
        from make_powerpoint_expert_diagrams import ALT as words_
        ALT.update(words_)
    return {"src": f"powerpoint-expert/{name}.svg", "alt": ALT[name], "width": 640, "height": 480}


lib.img = img


def tip(title, note):   # a "Work tip" box
    return {"exam": True, "title": "Work tip: " + title, "note": note}


def saved(name):
    return chk("saved", f"It is saved as {name} in the Work folder", f"Save the presentation as {name} in the Work folder. Now the file " + "{got}.", name=name, folder="Work")


def save_line(name):
    return f"[Save as {name} in Work]"


def ex(name, label, **kw):   # a check of js/powerpoint-expert.js: its message says everything
    return chk(name, label, "{got}.", **kw)


def form(label, of, **kw):
    return ex("form", label, of=of, **kw)


def order(label, *titles):
    return chk("order", label, "The titles of the slides are not the ones the task asks for. Look at the list again.", is_=list(titles))


def text(label, slide_, box_, words_, line=None):
    return chk("text", label, "Now it is {got}.", slide=slide_, box=box_, is_=words_, **({"line": line} if line else {}))


def says(label, slide_, has, min=1, line=None, box="body", **kw):   # these words are in the box or in one line of it, with at least "min" words
    return ex("says", label, slide=slide_, box=box, has=has, min=min, **({"line": line} if line else {}), **kw)


def titles_of(slides):
    return [s["title"] for s in slides]


def note(intro, steps, box_, img_, example, wrong, practices, tip_=None):   # the notes topic of a lesson, see Section.lesson()
    return {"intro": f"<p>{intro}</p>", "steps": steps, "box": box_, "img": img_, "example": example, "wrong": wrong, "practice": practices, **({"tip": tip_} if tip_ else {})}


def real(html, see):   # an optional step in the real program: every click, and what the learner should see
    return learn("Optional: try it in PowerPoint", html, after=f"<p><strong>What you should see:</strong> {see}</p>")


def code(html):   # VBA for a deck or a solution line: a list of lines or a text
    return "\n".join(html) if isinstance(html, (list, tuple)) else html


def run_line(name, src, answers=()):   # a solution line that writes the code and runs it
    return f"[Run {name}" + (" with answers " + " / ".join(answers) if answers else "") + ": " + code(src).replace("    ", "\u2003").replace("\n", " \u00a6 ") + "]"


def code_line(src):   # a solution line that only writes the code
    return "[Code: " + code(src).replace("    ", "\u2003").replace("\n", " \u00a6 ") + "]"


class Section(lib.Section):   # "vba": lines of code that a learn step shows
    def step(self, s, rem):
        out = super().step(s, rem)
        if s.get("vba"):
            out["vbacode"] = s["vba"]
        return out
