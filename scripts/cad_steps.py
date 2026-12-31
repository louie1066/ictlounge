"""3D Design Intermediate and Advanced: one description of a build gives the written steps, the model answer and the test.
Used by make_cad_course2.py and make_cad_course3.py. scripts/test_cad_courses.py does the same moves with real clicks in the real tool,
so the words in the lesson, the marking and the screenshots cannot say different things.

    b = Build("penblock")
    b.add("Box", (96, 56, 40), at=(0, 0, 0), round=3, colour="Blue")       at: Left / right, Front / back, Above base
    b.add("Cylinder", (12, 12, 50), at=(-33, -12, 5), hole=True)
    b.copy(at=(-11, -12, 5))          Duplicate, then type the new place (and turn)
    b.again(2)                        Duplicate again: the same move is repeated
    b.pick(1, 2, 3, 4); b.group()     select shapes by their number in the list (0 is the first one), or b.pick() for all
    task(title, intro, b.stage(), ...)"""
import copy
import re

COLOURS = {"Red": "#e03131", "Orange": "#f08c00", "Yellow": "#f5c211", "Green": "#2f9e44", "Teal": "#0c8599", "Blue": "#1c7ed6", "Navy": "#1e3a8a", "Purple": "#7048e8", "Pink": "#d6336c", "Brown": "#8d5524", "White": "#f1f3f5", "Black": "#2b2f36"}
TYPE = {"Box": "box", "Cylinder": "cylinder", "Sphere": "sphere", "Cone": "cone", "Pyramid": "pyramid", "Roof": "roof", "Wedge": "wedge", "Half ball": "dome", "Ring": "torus", "Tube": "tube", "Hexagon": "polygon", "Star": "star", "Heart": "heart", "Text": "text"}
PARAM = {"round": "Rounded edges", "top": "Width of the top", "sides": "Sides", "wall": "Wall thickness", "thick": "Ring thickness", "points": "Points", "inner": "Inner size"}
UNIT = {"top": "%", "inner": "%"}
AXES, FLIPS, FONTS = ("X", "Y", "Z"), ("Left / right", "Front / back", "Up / down"), {"sans": "Plain", "stencil": "Stencil", "rounded": "Rounded"}
KEY = "<p><strong>Size</strong> means Width, Depth, Height. <strong>Position</strong> means Left / right, Front / back, Above base.</p>"


def num(v):
    return f"{v:g}".replace("-", "\u2212\u2060")     # a word joiner keeps the minus sign on the same line as its number


def nums(v):
    return "<strong>" + ", ".join(num(x) for x in v) + "</strong>"


def words(items):
    items = [f"<strong>{i}</strong>" for i in items]
    return items[0] if len(items) == 1 else ", ".join(items[:-1]) + " and " + items[-1]


class Build:
    def __init__(self, run=None):
        self.run, self.shapes, self.chosen, self.n = run, [], [], 0
        self.begin()

    def begin(self):
        self.steps, self.ops, self.rows, self.start = [], [], [], copy.deepcopy(self.shapes)
        self.chosen = []             # a task opens with nothing selected, so its first step must select or add something

    def say(self, html, *ops):
        self.steps.append(html)
        self.ops.append(list(ops))

    # ---- moves ----
    def add(self, label, size=None, at=None, turn=None, flip=None, hole=False, colour=None, text=None, letter=None, high=None, font="sans", bold=True, why="", part="", **params):
        kind, ops = TYPE[label], [["add", label]]
        same = sum(s["name"].startswith(label) for s in self.shapes)
        spec = {"t": kind, "name": label + (f" {same + 1}" if same else "")}
        say = [f"Press <strong>{label}</strong>."]
        if kind == "text":
            spec.update(letter=letter, thick=high, params={"text": text, "font": font, "bold": bold})
            say = [f"Press <strong>Text</strong>. Type <strong>{text}</strong> in <strong>Your words</strong>."]
            ops.append(["text", text])
            if font != "sans":
                say.append(f"Font: <strong>{FONTS[font]}</strong>.")
                ops.append(["font", font])
            if not bold:
                say.append("Press <strong>Bold</strong> to turn it off.")
                ops.append(["bold"])
            say.append(f"Letter height: <strong>{num(letter)}</strong>. Thickness: <strong>{num(high)}</strong>.")
            ops += [["field", "Letter height (mm)", letter], ["field", "Thickness", high]]
        else:
            spec["size"] = list(size)
            if params:
                spec["params"] = dict(params)
            settings = [f"<strong>{PARAM[k]}</strong>: <strong>{num(v)}</strong>." for k, v in params.items()]
            do = [["field", PARAM[k], v] for k, v in params.items()]
            sizes = [["field", ("Width", "Depth", "Height")[i], v] for i, v in enumerate(size)]
            if kind in ("star", "polygon"):     # their outline changes with the settings, so the size comes last
                say += settings + [f"Size: {nums(size)}."]
                ops += do + sizes
            else:
                say += [f"Size: {nums(size)}."] + settings
                ops += sizes + do
        self.shapes.append(spec)
        self.chosen = [len(self.shapes) - 1]
        self._place(spec, say, ops, at, turn, flip)
        if colour:
            spec["color"] = COLOURS[colour]
            say.append(f"Pick <strong>{colour}</strong>.")
            ops.append(["colour", colour])
        if hole:
            spec["hole"] = True
            say.append("Press <strong>Make hole</strong>.")
            ops.append(["do", "hole"])
        self.rows.append((spec, part, size if size else None, at, turn))
        self.say(" ".join(say) + (" " + why if why else ""), *ops)
        return self

    def _place(self, spec, say, ops, at, turn, flip):
        if turn:
            for i, v in enumerate(turn):
                if v != (spec.get("turn") or [0, 0, 0])[i]:
                    say.append(f"Turn <strong>{AXES[i]}</strong>: <strong>{num(v)}</strong>.")
                    ops.append(["turn", i, v])
            spec["turn"] = list(turn)
        if flip is not None:
            say.append(f"Open <strong>Flip and centre</strong> and press <strong>{FLIPS[flip]}</strong>.")
            ops.append(["flip", flip])
            f = spec.get("flip", [1, 1, 1])
            spec["flip"] = [-v if i == flip else v for i, v in enumerate(f)]
        if at:
            say.append(f"Position: {nums(at)}.")
            ops += [["pos", i, v] for i, v in enumerate(at)]
            spec["at"], spec["above"] = [at[0], at[1]], at[2]

    def pick(self, *which, by="", then=""):
        """Selects shapes by number; none = all of them. by: other words for the shapes, when names are the same."""
        which = [w if w >= 0 else len(self.shapes) + w for w in which] or list(range(len(self.shapes)))
        self.chosen = which
        if len(which) == len(self.shapes) and len(which) > 1:
            self._pick = ("Press <strong>Select several</strong>, then <strong>All</strong>", ["all"])
        elif len(which) == 1:
            self._pick = (f"In <strong>Shapes in your design</strong>, press {by or words(self.names(which))}", ["one", which[0]])
        else:
            self._pick = (f"Press <strong>Select several</strong>, then <strong>None</strong>. In <strong>Shapes in your design</strong>, press {by or words(self.names(which))}", ["pick", which])
        return self

    def names(self, which):
        return [self.shapes[w]["name"] + (" (hole)" if self.shapes[w].get("hole") else "") for w in which]

    def _taken(self):                # the words and the move of a waiting pick
        got = getattr(self, "_pick", None)
        self._pick = None
        return got

    def group(self, why="", hole=False):
        got = self._taken()
        kids = [self.shapes[i] for i in self.chosen]
        g = {"group": kids, "name": "Group"}
        if all(k.get("hole") for k in kids):
            g["hole"] = True
        self.shapes = [s for i, s in enumerate(self.shapes) if i not in self.chosen] + [g]
        self.chosen = [len(self.shapes) - 1]
        text, ops = (got[0] + ". Press <strong>Group</strong>." if got else "Press <strong>Group</strong>."), ([got[1]] if got else []) + [["do", "group"]]
        if hole:
            g["hole"] = True
            text += " Then press <strong>Make hole</strong>."
            ops.append(["do", "hole"])
        self.say(text + (" " + why if why else ""), *ops)
        return self

    def ungroup(self, why=""):
        got, g = self._taken(), self.shapes[self.chosen[0]]
        self.shapes = [s for s in self.shapes if s is not g] + g["group"]
        self.chosen = list(range(len(self.shapes) - len(g["group"]), len(self.shapes)))
        self.say((got[0] + ". " if got else "") + "Press <strong>Ungroup</strong>." + (" " + why if why else ""), *([got[1]] if got else []), ["do", "ungroup"])
        return self

    def copy(self, at=None, turn=None, flip=None, colour=None, why=""):
        got = self._taken()
        old = self.shapes[self.chosen[0]]
        new = copy.deepcopy(old)
        self.shapes.append(new)
        self.chosen = [len(self.shapes) - 1]
        self.move = [at[i] - (list(old["at"]) + [old["above"]])[i] for i in range(3)] if "at" in old and at else None
        say, ops = [(got[0] + ". " if got else "") + "Press <strong>Duplicate</strong>."], ([got[1]] if got else []) + [["do", "copy"]]
        self._place(new, say, ops, at, turn, flip)
        if colour:
            new["color"] = COLOURS[colour]
            say.append(f"Pick <strong>{colour}</strong>.")
            ops.append(["colour", colour])
        self.say(" ".join(say) + (" " + why if why else ""), *ops)
        return self

    def again(self, times, why=""):
        for _ in range(times):
            new = copy.deepcopy(self.shapes[self.chosen[0]])
            new["at"] = [new["at"][0] + self.move[0], new["at"][1] + self.move[1]]
            new["above"] += self.move[2]
            self.shapes.append(new)
            self.chosen = [len(self.shapes) - 1]
        often = {1: "once more", 2: "two more times", 3: "three more times"}[times]
        self.say(f"Press <strong>Duplicate</strong> {often}." + (" " + why if why else ""), *[["do", "copy"]] * times)
        return self

    def set(self, at=None, turn=None, flip=None, colour=None, why="", **fields):
        """Changes the selected shape. fields: Width=73.4 and so on."""
        got, spec = self._taken(), self.shapes[self.chosen[0]]
        say, ops = [got[0] + "."] if got else [], [got[1]] if got else []
        for k, v in fields.items():
            spec["size"][("Width", "Depth", "Height").index(k)] = v
            say.append(f"{k}: <strong>{num(v)}</strong>.")
            ops.append(["field", k, v])
        self._place(spec, say, ops, at, turn, flip)
        if colour:
            spec["color"] = COLOURS[colour]
            say.append(f"Pick <strong>{colour}</strong>.")
            ops.append(["colour", colour])
        self.say(" ".join(say) + (" " + why if why else ""), *ops)
        return self

    def line_up(self, *rows, at=None):
        """rows: (axis 0 to 2, 0 low side, 1 middle or 2 high side). at: the new place of the last chosen shape, for the model answer."""
        got, names = self._taken(), (("Left", "Middle", "Right"), ("Front", "Middle", "Back"), ("Bottom", "Middle", "Top"))
        press = " and ".join(f"<strong>{names[a][i]}</strong> in the {('first', 'second', 'third')[a]} row" for a, i in rows)
        spec = self.shapes[self.chosen[-1]]
        spec["at"], spec["above"] = [at[0], at[1]], at[2]
        self.say(f"{got[0]}. Under <strong>Line up</strong>, press {press}. Then press <strong>Done</strong>.", got[1], *[["align", a, i] for a, i in rows], ["done"])
        return self

    def tell(self, html):            # a step with no change to the design, such as turning the view
        self.say(html)
        return self

    # ---- a finished stage ----
    def stage(self, table=False):
        """What one task needs. table: the parts are in a table and the list only says what to do with them (Advanced)."""
        self.n += 1
        steps = self._table() if table else "<ol>" + "".join(f"<li>{s}</li>" for s in self.steps) + "</ol>" + KEY
        plain = [re.sub(r"<[^>]+>", "", s) for s in self.steps]
        cad = {"name": self.run or "design", "answer": copy.deepcopy(self.shapes)}
        if self.run:
            cad.update(run=self.run, stand=self.n)
        if self.start:
            cad["start"] = self.start
        got = {"html": steps, "solution": plain, "cad": cad, "ops": self.ops}
        self.begin()
        return got

    def _table(self):
        rows, out, waiting, k = [], [], [], 0

        def flush():
            if waiting:
                out.append(f"Add {'part' if len(waiting) == 1 else 'parts'} {words(waiting)} from the table.")
                waiting.clear()
        for text, ops in zip(self.steps, self.ops):
            if ops and ops[0][0] == "add" and ops[0][1] != "Text":
                spec, part, size, at, turn = self.rows[k]
                k += 1
                letter = "ABCDEFGHIJ"[len(rows)]
                more = [f"{PARAM[a]} {num(v)}{UNIT.get(a, '')}" for a, v in (spec.get("params") or {}).items()]
                first, more = (more, []) if spec["t"] in ("star", "polygon") else ([], more)     # the settings of a star change its size
                more += [f"Turn {AXES[i]} {num(v)}" for i, v in enumerate(turn or []) if v]
                more += [f"Flip {FLIPS[i].lower()}" for i, v in enumerate(spec.get("flip") or []) if v < 0]
                more += [next(c for c, h in COLOURS.items() if h == spec["color"])] if spec.get("color") else []
                more += ["<strong>Make hole</strong>"] if ["do", "hole"] in ops else []
                rows.append([f"<strong>{letter}</strong> {part or spec['name']}<br>{ops[0][1]}", "<br>".join(first + ["Size " + ", ".join(num(v) for v in size)] + more), ", ".join(num(v) for v in at)])
                waiting.append(letter)
            else:
                if ops and ops[0][0] == "add":
                    k += 1
                flush()
                out.append(text)
        flush()
        head = ("Part and shape", "Size and settings", "Position")     # in the order of work: a turn or a flip after the position would move the shape
        t = ('<div class="table-wrap"><table class="lesson-table"><thead><tr>' + "".join(f'<th scope="col">{h}</th>' for h in head) + "</tr></thead><tbody>"
             + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows) + "</tbody></table></div>") if rows else ""
        return t + "<ol>" + "".join(f"<li>{s}</li>" for s in out) + "</ol>" + KEY + ("<p>Work from left to right along each row of the table.</p>" if rows else "")


def make_task(folder, stage, checks, title, intro, name, alt, hint, done):
    """The lesson step for one stage. name: its screenshot in images/<folder>/, taken by test_cad_courses.py --shots."""
    from make_cad_course import task
    return task(title, intro + stage["html"], stage["cad"], checks, stage["solution"], hint, done, **({"project": True} if stage["cad"].get("run") else {}),
                image={"src": f"{folder}/{name}.webp", "alt": alt, "width": 800, "height": 600})
