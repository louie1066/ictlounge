"""What the section scripts of PowerPoint Advanced share (scripts/make_powerpoint_advanced_sectionN.py). A section script has T (key word cards), REM (Remember boxes), its decks and build(N, ...) with
one lesson() for each lesson. lesson() also makes the topic of the notes page, so the words and the example are written once. Plan: claude/powerpoint-advanced-course-plan.md in the project."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_powerpoint_igcse_section1 import lines as plain_lines  # noqa: E402
from make_powerpoint_igcse_section2 import same  # noqa: E402, F401
from make_powerpoint_igcse_section3 import pic, shape, table, words  # noqa: E402, F401
from make_powerpoint_section1 import chk, deck, first, slide  # noqa: E402, F401

ROOT = Path(__file__).resolve().parent.parent
PC = ROOT / "content" / "powerpoint-advanced"
SAVE_IN = {"folders": ["Documents", "Level 3"], "name": "Presentation1"}
POS = [2, 0, 3, 1, 1, 3, 0, 2]   # where the right answer goes in the questions with four options
ALT = {}


def img(name):
    if not ALT:
        from make_powerpoint_advanced_diagrams import ALT as words_
        ALT.update(words_)
    return {"src": f"powerpoint-advanced/{name}.svg", "alt": ALT[name], "width": 640, "height": 480}


def two(title, left, right, **kw):
    return {"layout": "two", "title": title, "body": left, "body2": right, **kw}


def only(title, *pics, **kw):
    return {"layout": "only", "title": title, **({"pics": list(pics)} if pics else {}), **kw}


def box(path=None, note="", **kw):   # an "In PowerPoint" box
    return {**({"path": path} if path else {}), **({"note": note} if note else {}), **kw}


def tip(title, note):   # a "Test tip" box
    return {"exam": True, "title": "Test tip: " + title, "note": note}


def saved(name):
    return chk("saved", f"It is saved as {name} in the Level 3 folder", f"Save the presentation as {name} in the Level 3 folder. Now the file " + "{got}.", name=name, folder="Level 3")


def adv(label, **kw):   # adv("...", slide=2, of={"kind": "rect"}, want={"tr": 40})
    return chk("adv", label, "{got}.", **kw)


def sol(slides, *done):
    return plain_lines(slides, *done)


def learn(title, html, **kw):   # terms: words, img: a diagram, box, cheat: [(code, say)], deck, after, rem: True
    return {"kind": "learn", "title": title, "html": html, **kw}


def q(ask, options, why, title=None, **kw):   # the right answer comes first. True or False: options = True or False
    return {"kind": "quiz", "ask": ask, "options": options, "why": why, **({"title": title} if title else {}), **kw}


def fill(ask, code, extra, why):
    return {"type": "fill", "ask": ask, "code": code, "extra": extra, "explain": why}


def task(title, html, d, checks, solution, hint, **kw):   # tip= a Test tip box, project= True
    return {"kind": "code", "title": title, "html": html, "deck": d, "checks": checks, "solution": solution, "hint": hint, **kw}


def practice(level, title, html, starter, solution, why):
    return {"level": level, "title": title, "task": html, "starter": starter, "solution": solution, "explain": why}


class Section:
    def __init__(self, n, title, summary, T, REM):
        self.n, self.title, self.summary, self.T, self.REM = n, title, summary, T, REM
        self.lessons, self.concepts, self.k = [], [], 0

    def card(self, w):
        return {"word": w, "say": self.T[w]}

    def step(self, s, rem):
        if s.get("type") == "fill":
            return s
        kind = s["kind"]
        out = {"type": kind}
        if kind == "learn":
            terms = s.get("terms", [])
            out.update(title=s["title"], html=s["html"] + "<!--term-->" * len(terms))
            if terms:
                out["terms"] = [self.card(w) for w in terms]
            if s.get("img"):
                out["image"] = img(s["img"])
            if s.get("box"):
                out["powerpoint"] = s["box"]
            if s.get("cheat"):
                out["cheat"] = [{"code": a, "say": b} for a, b in s["cheat"]]
            for k in ("deck", "after", "practice"):
                if k in s:
                    out[k] = s[k]
            if s.get("rem"):
                out["remember"] = rem
        elif kind == "quiz":
            if s.get("title"):
                out["title"] = s["title"]
            out["ask"] = s["ask"]
            for k in ("deck", "image"):
                if k in s:
                    out[k] = s[k] if k == "deck" else img(s[k])
            if isinstance(s["options"], bool):
                out.update(options=["True", "False"], answer=0 if s["options"] else 1, explain=("True. " if s["options"] else "False. ") + s["why"])
            else:
                out.update(options=list(s["options"]), answer=0, explain=s["why"], pos=POS[self.k % 8])
                self.k += 1
        else:
            out.update({k: s[k] for k in ("title", "html", "deck", "hint", "checks", "solution")})
            if s.get("tip"):
                out["powerpoint"] = s["tip"]
            if s.get("project"):
                out["project"] = True
        return out

    def lesson(self, id_, title, summary, steps, note=None):
        """note: {"intro", "steps", "box", "tip", "img", "example": (title, intro, deck, [points]), "wrong": (wrong, why, right), "practice": [..]}. The terms and the Remember box come from the lesson."""
        rem = self.REM.get(len(self.lessons) + 1, [])
        self.lessons.append({"id": id_, "title": title, "summary": summary, "steps": [self.step(s, rem) for s in steps]})
        if note:
            words_ = [w for s in steps for w in s.get("terms", [])]
            ex = note["example"]
            self.concepts.append({"id": "n-" + id_, "lesson": id_, "title": note.get("title", title), "intro": note["intro"], "terms": [{"term": w, "say": self.T[w]} for w in words_], "steps": note["steps"],
                                  "powerpoint": note["box"], **({"excel": note["tip"]} if note.get("tip") else {}), "images": [img(note["img"])],
                                  "example": {"title": ex[0], "intro": ex[1], "deck": ex[2], "explain": ex[3]},
                                  "mistakes": [{"wrong": note["wrong"][0], "why": note["wrong"][1], "right": note["wrong"][2]}], "practice": note["practice"], "remember": rem})

    def write(self):
        PC.mkdir(parents=True, exist_ok=True)
        (PC / f"section-{self.n}.json").write_text(json.dumps({"lessons": self.lessons}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
        used = {w["word"] for les in self.lessons for s in les["steps"] for w in s.get("terms", [])}
        assert used == set(self.T), f"cards not used: {set(self.T) - used}"
        (PC / f"notes-{self.n}.json").write_text(json.dumps({"title": f"Section {self.n} Notes: {self.title}", "summary": self.summary, "concepts": self.concepts}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
        steps = [s for les in self.lessons for s in les["steps"]]
        print(f"section {self.n}: {len(self.lessons)} lessons, {len(steps)} steps, {sum(s['type'] == 'code' for s in steps)} tasks, {len(self.concepts)} notes topics")
