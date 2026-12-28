"""Helpers for the lessons of Code with Clackety (scripts/clackety_course_s1.py to _s4.py, written out by make_clackety_course.py).

Every step of a task is made by a method of Steps. It writes the sentence that the learner reads AND the action that the browser test does with the
real mouse and keyboard (scripts/test_clackety_course.py), so the words and the tested steps cannot drift apart.
Block names come from Clackety itself (block_labels), so they are always the names on the screen."""
import json
import pathlib
import re
import subprocess
from html import escape

ROOT = pathlib.Path(__file__).resolve().parent.parent
PICS = ROOT / "images" / "clackety-course"
_JS = """const C=require('./scripts/clackety_node.js')(process.cwd()+'/clackety');const o={cats:C.Blocks.categories,blocks:{}};
C.Blocks.all().forEach(s=>{o.blocks[s.type]={cat:s.cat,rows:s.rows,args:s.args,shape:s.shape,tip:s.tip}});
console.log(JSON.stringify(o))"""
TOOL = json.loads(subprocess.run(["node", "-e", _JS], cwd=ROOT, capture_output=True, text=True, check=True).stdout)
CATS = {c["id"]: c["name"] for c in TOOL["cats"]}
BLOCKS = TOOL["blocks"]
MINE = {}          # the learner's own blocks: name in "my_call:name" -> label
POS = [2, 0, 3, 1]
_count = {"quiz": 0}
SHOWN = []         # every block that has a picture in a "New blocks" table (make_clackety_shots.py takes them)


# ---------- Block names ----------
def label(kind, **shown):
    """The words on a block as they are in the palette. Gaps for numbers and words are shown as "…". shown: other values, such as KEY="up arrow"."""
    kind, _, name = kind.partition(":")
    if kind == "my_call":
        return MINE.get(name, name)
    if kind in ("my_arg", "va_get", "li_get"):
        return name
    if kind == "my_define":
        return "define " + name
    spec = BLOCKS[kind]

    def word(m):
        arg = spec["args"][m.group(1)]
        if m.group(1) in shown:
            return str(shown[m.group(1)])
        if name and arg["kind"] in ("var", "list", "message"):
            return name
        if arg["kind"] == "drop":
            return next(o[0] for o in arg["options"] if o[1] == arg["value"])
        return {"stack": "", "var": "…", "bool": "◇", "colour": "■"}.get(arg["kind"], "…")
    text = re.sub(r"\{(\w+)\}", word, " ".join(spec["rows"]))
    return re.sub(r"\s+", " ", text).replace(" °", "°").strip()


def cat_of(kind):
    base = kind.partition(":")[0]
    return BLOCKS[base]["cat"]


def B(kind, **shown):
    """A block's name as a chip in the colour of its category."""
    return f'<span class="clk-b clk-b--{cat_of(kind)}">{escape(label(kind, **shown))}</span>'


def cat(key):
    return f"<strong>{CATS[key]}</strong>"


def typed(v):
    return f"<code>{escape(str(v))}</code>"


# ---------- Lesson parts ----------
def term(word, say, eg=""):
    return {"word": word, "say": say, "eg": eg} if eg else {"word": word, "say": say}


def cheat(*pairs):
    return [{"code": label(a) if a.partition(":")[0] in BLOCKS else a, "say": b} for a, b in pairs]


def size(name):
    file = PICS / name
    if not file.exists():
        return 640, 480
    from PIL import Image
    with Image.open(file) as im:
        return im.size


def pic(name, alt):
    w, h = size(name)
    return {"src": f"clackety-course/{name}", "alt": alt, "width": w, "height": h}


def shot(name, alt, caption=""):
    """A picture inside the text."""
    w, h = size(name)
    cap = f"<figcaption>{caption}</figcaption>" if caption else ""
    return f'<figure class="lesson-figure pc-figure"><img src="../images/clackety-course/{name}" alt="{escape(alt)}" width="{w}" height="{h}" loading="lazy">{cap}</figure>'


def listbox(name, alt, caption):
    """A whole block list in a box that scrolls. The picture has two pixels for each point on the screen."""
    w, h = size(name)
    return (f'<figure class="clk-list"><div class="clk-list-box" tabindex="0" role="region" aria-label="{escape(caption)} blocks, scroll to see all">'
            f'<img src="../images/clackety-course/{name}" alt="{escape(alt)}" width="{w // 2}" height="{h // 2}" loading="lazy"></div><figcaption>{caption}</figcaption></figure>')


def shots(*figures):
    return '<div class="clk-shots">' + "".join(figures) + "</div>"


def goal(text):
    return f'<p class="clk-goal"><strong>Goal:</strong> {text}</p>'


def bullets(*items):
    return "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def numbers(*items):
    return "<ol>" + "".join(f"<li>{i}</li>" for i in items) + "</ol>"


def table(head, *rows):
    return ('<div class="table-wrap"><table class="lesson-table"><thead><tr>' + "".join(f'<th scope="col">{h}</th>' for h in head) + "</tr></thead><tbody>"
            + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows) + "</tbody></table></div>")


def new_blocks(*rows):
    """The blocks a lesson teaches: a real picture of each one, and what it does. rows: (type, words)."""
    out = []
    for kind, say in rows:
        name = f"block-{kind.replace(':', '-').replace(' ', '-')}.webp"
        SHOWN.append((kind, name))
        w, h = size(name)
        out.append((f'<img class="clk-blocks" src="../images/clackety-course/{name}" alt="{escape(label(kind))}" width="{round(w / 2)}" height="{round(h / 2)}" loading="lazy">', say))
    return table(["Block", "What it does"], *out)


def mistakes(*rows, remember=None):
    step = {"type": "learn", "title": "Common mistakes and fixes", "html": table(["What goes wrong", "How to fix it"], *rows)}
    if remember:
        step["remember"] = remember
    return step


def learn(title, html, **more):
    return {"type": "learn", "title": title, "html": html, **more}


def quiz(ask, options, explain, **more):
    """The right answer is the first option."""
    _count["quiz"] += 1
    return {"type": "quiz", "ask": ask, "options": options, "answer": 0, "explain": explain, "pos": POS[_count["quiz"] % 4], **more}


def fill(ask, lines, extra, explain, title="Fill in the blanks"):
    return {"type": "fill", "title": title, "ask": ask, "code": lines, "extra": extra, "explain": explain}


def check(what, text, fail, **more):
    return {"type": what, "label": text, "fail": fail, **more}


def run(*checks, seconds=5, **more):
    return {"seconds": seconds, "checks": list(checks), **more}


def task(title, intro, steps, start, answer, checks, hint, done, sprite="", allowed=None, solution=None, **more):
    clack = {"start": start, "answer": answer}
    if sprite:
        clack["sprite"] = sprite
    if allowed:
        clack["allowed"] = allowed
    return {"type": "code", "title": title, "html": intro + steps.html(), "clack": clack, "checks": checks, "hint": hint, "done": done,
            "solution": solution or steps.plain(), "_actions": steps.actions, **more}


def lesson(ident, title, summary, *steps, **more):
    return {"id": ident, "title": title, "summary": summary, "steps": list(steps), **more}


# ---------- Steps ----------
class Steps:
    """The numbered steps of a task. ref: a name given to a block with "name", or "type" / "type#2" for a block that is already there (#2: the second one)."""

    def __init__(self):
        self.items, self.actions, self.kinds = [], [], {}

    def add(self, text, *actions, see=""):
        self.items.append(f"{text} {see}".strip())
        self.actions.append([list(a) for a in actions])
        for a in actions:      # a duplicate, or a block dragged by a step in our own words, can be named in later steps
            if a[0] == "menu" and len(a) > 3:
                self.kinds[a[3]] = self.kinds.get(a[1], re.split("[#@]", a[1])[0])
            elif a[0] == "drag":
                self.kinds[a[5]] = a[1]
        return self

    def html(self):
        return '<ol class="clk-steps">' + "".join(f"<li>{i}</li>" for i in self.items) + "</ol>"

    def plain(self):
        from html import unescape
        return [unescape(re.sub(r"<[^>]+>", "", i)) for i in self.items]

    def chip(self, ref):
        kind = self.kinds.get(ref, re.split("[#@]", ref)[0])
        return B(kind)

    # ----- the usual steps -----
    def sprite(self, name, see="Its blocks are now on the right."):
        return self.add(f"Click <strong>{name}</strong> in the list of sprites.", ("tile", name), see=see)

    def tab(self, key, see=""):
        return self.add(f"Press {cat(key)}.", ("tab", key), see=see or f"The {CATS[key]} blocks appear.")

    def drag(self, kind, where, ref=None, name=None, slot=None, at=None, see=None):
        """From its category, drag a block. where: "new", "under", "in" (inside a loop or an if, slot DO or ELSE) or "slot" (a gap)."""
        name = name or kind
        self.kinds[name] = kind
        target = self.chip(ref) if ref else ""
        words = {"new": "to an empty place on the right", "beside": "to an empty place beside the long script", "under": f"under {target}", "in": f"inside {target}", "slot": f"into the gap in {target}"}[where]
        seen = {"new": "It starts a new script.", "beside": "It starts a new script.", "under": "It snaps on.", "in": f"The block opens up to hold it.", "slot": "It fits in the box." if at and "box" in at else "It fits in the gap."}[where] if see is None else see
        return self.add(f"From {cat(cat_of(kind))}, drag {B(kind)} {at or words}.", ("drag", kind, where, ref, slot, name), see=seen)

    def type(self, ref, values, text=None, see=""):
        """values: {"SECS": 2}. text: the sentence, when "Type 2 in the box" is not clear enough."""
        if text is None:
            text = "Type " + " and ".join(typed(v) for v in values.values()) + (" in the white box" if len(values) == 1 else " in the white boxes") + f" of {self.chip(ref)}."
        return self.add(text, *[("fill", ref, k, str(v)) for k, v in values.items()], see=see)

    def choose(self, ref, field, option, see="", chip=None):
        return self.add(f"In {chip or self.chip(ref)}, open the list and choose <strong>{option}</strong>.", ("choose", ref, field, option), see=see)

    def go(self, see, secs=2):
        return self.add("Press <strong>Go</strong>.", ("press", "btn-go"), ("wait", secs), see=see)

    def stop(self, see="The program ends."):
        return self.add("Press <strong>Stop</strong>.", ("press", "btn-stop"), see=see)

    def submit(self, where="under the tool"):
        return self.add(f"Press <strong>Submit</strong>, {where}.", see="It checks your work and tells you if anything is missing.")

    def make(self, kind, name, only=None, see=""):
        cats = {"variable": "data", "list": "data", "message": "events"}
        self.add(f"Open {cat(cats[kind])} and press <strong>Make a {kind}</strong>.", ("tab", cats[kind]), ("button", f"Make a {kind}"), see="A small window opens.")
        self.add(f"Type {typed(name)} as the name.", ("input", "#nm-name", name))
        if only:
            self.add(f"Choose <strong>This sprite only ({only})</strong>.", ("text", f"This sprite only ({only})"))
        return self.add("Press <strong>OK</strong>.", ("text", "OK"), see=see or f"The {kind} is ready to use.")
