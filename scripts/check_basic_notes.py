"""Checks the section notes of Python Basic, Logo Basic and 3D Design Basic (content/<course>/notes-N.json).
    python3 scripts/check_basic_notes.py python-course 2 3      (the course folder, then the sections; no numbers = all)
- every field is there and in the right form, and every picture exists
- code lines fit a phone (32 characters)
- every Python example, starter and solution runs, with a stand-in turtle. "inputs" (what is typed, in order) and "out" (text that must be
  printed) beside the code are used for the test only; the page does not show them
- every Logo example and solution runs in js/logo-course.js without a message"""
import builtins
import contextlib
import html
import io
import json
import pathlib
import random
import re
import subprocess
import sys
import types

ROOT = pathlib.Path(__file__).resolve().parent.parent
MAX, bad = 32, []
course = sys.argv[1]
KIND = course.split("-")[0]
sections = [int(a) for a in sys.argv[2:]] or sorted(int(p.stem.split("-")[1]) for p in (ROOT / "content" / course).glob("notes-*.json") if p.stem != "notes-1")


class Turtle:
    """Takes the real turtle commands and records nothing. A wrong name or a wrong number of values is an error."""
    N = {"forward": (1, 1), "fd": (1, 1), "backward": (1, 1), "back": (1, 1), "bk": (1, 1), "left": (1, 1), "lt": (1, 1), "right": (1, 1), "rt": (1, 1), "goto": (1, 2), "setpos": (1, 2),
         "setx": (1, 1), "sety": (1, 1), "setheading": (1, 1), "seth": (1, 1), "home": (0, 0), "circle": (1, 3), "dot": (0, 2), "stamp": (0, 0), "speed": (0, 1), "penup": (0, 0), "pu": (0, 0),
         "pendown": (0, 0), "pd": (0, 0), "pensize": (0, 1), "width": (0, 1), "color": (0, 6), "pencolor": (0, 3), "fillcolor": (0, 3), "begin_fill": (0, 0), "end_fill": (0, 0), "hideturtle": (0, 0),
         "ht": (0, 0), "showturtle": (0, 0), "st": (0, 0), "write": (1, 4), "shape": (0, 1), "clear": (0, 0), "bgcolor": (0, 3), "xcor": (0, 0), "ycor": (0, 0), "heading": (0, 0)}

    def __init__(self):
        self.moves = 0

    def __getattr__(self, name):
        if name not in self.N:
            raise AttributeError(f"the turtle has no command {name}")

        def go(*a, **k):
            lo, hi = self.N[name]
            if not lo <= len(a) + len(k) <= hi:
                raise TypeError(f"{name}() has the wrong number of values")
            if name in ("forward", "left", "right", "backward", "goto", "circle", "setx", "sety", "pensize", "setheading") and any(not isinstance(v, (int, float)) for v in a):
                raise TypeError(f"{name}() needs numbers")
            self.moves += 1
            if self.moves > 60000:
                raise RuntimeError("the turtle never stops")
            return 0
        return go


fake = types.ModuleType("turtle")
fake.Turtle, fake.Screen = Turtle, Turtle
sys.modules["turtle"] = fake


def run_python(where, code, inputs, want, starter=False):
    feed, buf, old, lines = iter(inputs), io.StringIO(), builtins.input, [0]

    def ask(prompt=""):
        try:
            return str(next(feed))
        except StopIteration:
            raise RuntimeError('asks for more input than "inputs" gives') from None

    def count(frame, event, arg):
        if frame.f_code.co_filename == "<notes>":
            lines[0] += 1
            if lines[0] > 300000:
                raise RuntimeError("never stops")
        return count
    builtins.input = ask
    random.seed(4)
    try:
        prog = compile("\n".join(code), "<notes>", "exec")
        sys.settrace(count)
        with contextlib.redirect_stdout(buf):
            exec(prog, {"__name__": "__main__"})
    except Exception as e:   # noqa: BLE001 - every crash is a problem to report
        sys.settrace(None)
        if not starter:
            bad.append(f"{where}: {type(e).__name__}: {e}")
        return
    finally:
        sys.settrace(None)
        builtins.input = old
    got = buf.getvalue()
    bad.extend(f'{where}: "out" {w!r} is not printed. It prints {got!r}' for w in want if w not in got)
    if not starter and next(feed, None) is not None:
        bad.append(f'{where}: "inputs" has values that are never read')


logo = []


def code_block(where, code, block, starter=False):
    if not (isinstance(code, list) and code and all(isinstance(line, str) and "\n" not in line for line in code)):
        bad.append(f"{where}: code is a list of lines")
        return
    bad.extend(f"{where}: {len(line)} characters, {MAX} at most: {line}" for line in code if len(line) > MAX)
    if KIND == "python":
        run_python(where, code, block.get("inputs", []), [] if starter else block.get("out", []), starter)
    elif not starter:
        logo.append([where, "\n".join(code)])


def markup(where, text):
    """Words with HTML in them: tags must close, and only a few tags are used."""
    text = str(text)
    stack = []
    for close, tag in re.findall(r"<(/?)([a-z0-9]+)[^>]*>", text):
        if tag == "br":
            continue
        if tag not in ("p", "ul", "ol", "li", "strong", "em", "code", "a", "table", "thead", "tbody", "tr", "th", "td", "div"):
            bad.append(f"{where}: tag {tag} is not used in notes")
        if not close:
            stack.append(tag)
        elif not stack or stack.pop() != tag:
            bad.append(f"{where}: the tag {tag} is closed in the wrong place: {text[:80]}")
    if stack:
        bad.append(f"{where}: {stack} is not closed: {text[:80]}")
    plain = html.unescape(re.sub(r"<code>.*?</code>|<[^>]+>", " ", text, flags=re.S))
    for s in re.split(r"(?<=[.!?:])\s+", plain):
        if len(s.split()) > 26:
            bad.append(f"{where}: a sentence of {len(s.split())} words. Make two: {s[:90]}")
    if re.search(r"\u2014|\bsimply\b|\bcolor\b(?!\()", plain):
        bad.append(f"{where}: a long dash, 'simply', or 'color' in the words: {plain[:80]}")


total = {"concepts": 0, "practice": 0, "terms": 0}
for n in sections:
    f = ROOT / "content" / course / f"notes-{n}.json"
    sec = json.loads((f.parent / f"section-{n}.json").read_text(encoding="utf-8"))
    ids = {les["id"] for les in sec["lessons"]}
    d = json.loads(f.read_text(encoding="utf-8"))
    if not d["title"].startswith(f"Section {n} Notes: "):
        bad.append(f"notes-{n}: title")
    if not 120 <= len(d["summary"]) <= 260:
        bad.append(f"notes-{n}: the summary has {len(d['summary'])} characters (120 to 260)")
    seen = set()
    for c in d["concepts"]:
        w = f"notes-{n} {c['id']}"
        total["concepts"] += 1
        if c["id"] in seen or not re.fullmatch(r"[a-z0-9-]+", c["id"]):
            bad.append(f"{w}: id")
        seen.add(c["id"])
        if c["lesson"] not in ids:
            bad.append(f"{w}: no lesson {c['lesson']}")
        for key in ("title", "intro", "steps", "images", "example", "mistakes", "practice", "remember"):
            if not c.get(key):
                bad.append(f"{w}: {key} is missing")
        markup(w, c["intro"])
        for t in c.get("terms", []):
            total["terms"] += 1
            markup(f"{w} term", t["say"])
            if t["term"].endswith(":") or not t["say"][0].isupper() and not t["say"].startswith("<") or not t["say"].endswith("."):
                bad.append(f"{w}: term {t['term']!r}: no colon, and a full sentence that starts with a capital")
            if t.get("mark") and t["mark"] not in t.get("eg", ""):
                bad.append(f"{w}: mark is not in eg")
        for s in c.get("steps", []) + c.get("remember", []):
            markup(f"{w} steps/remember", s)
        if len(c.get("remember", [])) > 4:
            bad.append(f"{w}: at most 4 remember points")
        for i in c.get("images", []):
            if not (ROOT / "images" / i["src"]).exists() or not i.get("alt") or not i.get("width") or not i.get("height"):
                bad.append(f"{w}: picture {i.get('src')} (needs src, alt, width, height)")
        ex = c.get("example") or {}
        markup(f"{w} example", ex.get("intro", ""))
        for s in ex.get("explain", []):
            markup(f"{w} example", s)
        if KIND != "cad":
            code_block(f"{w} example", ex.get("code"), ex)
        for m in c.get("mistakes", []):
            markup(f"{w} mistake", m["why"])
            if KIND != "cad":
                bad.extend(f"{w} mistake: {len(line)} characters: {line}" for k in ("wrong", "right") for line in m[k].split("\n") if len(line) > MAX + 2)
        if [t["level"] for t in c.get("practice", [])] not in (["Easy", "Medium", "Challenge"], ["Easy", "Medium"], ["Easy", "Challenge"]):
            bad.append(f"{w}: practice levels")
        for t in c.get("practice", []):
            total["practice"] += 1
            p = f"{w} practice {t['level']}"
            markup(p, t["task"])
            markup(p, t.get("explain", ""))
            if KIND == "cad":
                for s in t["solution"]:
                    markup(p, s)
            else:
                code_block(p + " starter", t["starter"], t, True)
                code_block(p + " solution", t["solution"], t)
                if t["starter"] == t["solution"]:
                    bad.append(f"{p}: the starter is the solution")
if logo:
    js = """const L=require(process.argv[1]);const out=[];for(const [w,c] of JSON.parse(require('fs').readFileSync(0,'utf8'))){try{const r=L.run(c);const e=r.error||(r.errors&&r.errors[0]);
      if(e)out.push(w+': '+(e.html||e.message||JSON.stringify(e)));else if(!(r.events||[]).length)out.push(w+': draws nothing')}catch(e){out.push(w+': '+(e.message||JSON.stringify(e)))}}console.log(JSON.stringify(out))"""
    r = subprocess.run(["node", "-e", js, str(ROOT / "js" / "logo-course.js")], input=json.dumps(logo), capture_output=True, text=True)
    bad += json.loads(r.stdout) if r.returncode == 0 else [r.stderr[-600:]]
print("\n".join(bad) or f"All good: {total}")
sys.exit(bool(bad))
