"""Projects as short lists of parts (used by projects3.py). Bench keeps the same list of shapes as the 3D CAD Designer, so every step
names shapes exactly as the tool does ("Box 2 (hole)", "the second Group"). One step = one action, or one routine shape with its settings.
part: shape, colour, size, settings, turn, flip, position, hole      again: Duplicate, then new settings      fuse: Group      place: pick one and move it"""
NTH = ["first", "second", "third", "fourth", "fifth", "sixth", "seventh", "eighth"]
AXES = {"X": "X (red)", "Y": "Y (green)", "Z": "Z (blue)"}


def listed(items):
    return items[0] if len(items) == 1 else ", ".join(items[:-1]) + " and " + items[-1]


class Bench:
    def __init__(self):
        self.shapes, self.steps, self.rows, self.now = [], [], [], None      # shapes: {"key", "name", "hole"}; now: the key of the selected shape

    def step(self, do, note="", **more):
        self.steps.append({"do": do, "note": note, **more})

    def head(self, title, text=""):
        self.section = title.split(":")[0]
        self.step("head", title=title, text=text)

    def find(self, key):
        return next(s for s in self.shapes if s["key"] == key)

    def label(self, s):
        return s["name"] + (" (hole)" if s["hole"] else "")

    def where(self, key):
        """(name in the list, its place among the shapes with that name or None)"""
        s = self.find(key)
        same = [o for o in self.shapes if self.label(o) == self.label(s)]
        return self.label(s), (same.index(s) if len(same) > 1 else None)

    def part(self, key, shape, size, at=None, colour=None, turn=None, sets=None, flip=None, hole=False, note="", what=""):
        n = sum(o["name"].startswith(shape) for o in self.shapes)
        self.shapes.append({"key": key, "name": shape + (f" {n + 1}" if n else ""), "hole": hole})
        self.now = key
        self.step("part", note, shape=shape, size=size, at=at, colour=colour, turn=turn or {}, sets=sets or {}, flip=flip or [], hole=hole)
        self.rows.append([what or key, shape, size, at, colour, turn or {}, sets or {}, flip or [], hole, self.section])

    def again(self, key, at=None, size=None, turn=None, flip=None, colour=None, hole=None, note="", what="", times=1, sets=None):
        """Duplicate the selected shape. times > 1: pressed again and again, for equal gaps."""
        old = self.find(self.now)
        for k in range(times):
            new = {"key": key if times == 1 else f"{key}{k + 1}", "name": old["name"], "hole": old["hole"] if hole is None else hole}
            self.shapes.append(new)
        self.now = new["key"]
        self.step("again", note, at=at, size=size, turn=turn or {}, flip=flip or [], colour=colour, times=times, hole=bool(hole) and not old["hole"], sets=sets or {})
        self.rows.append([what or key, "Copy" if times == 1 else f"{times} copies", size, at, colour, turn or {}, sets or {}, flip or [], self.find(self.now)["hole"], self.section])

    def fuse(self, key, keys=None, note="", hole=False):
        """keys None: Select several, All, Group."""
        everything = keys is None or set(keys) == {s["key"] for s in self.shapes}
        keys = [s["key"] for s in self.shapes] if everything else keys
        still = self.now in keys and not everything
        if not everything and self.now is not None and not still:
            raise ValueError(f"{self.now} is selected, but it is not part of {key}: use clear() first")
        names = [self.where(k) for k in keys if not (still and k == self.now)]
        kept = self.where(self.now) if still else None
        rest = [] if everything else [self.where(s["key"]) for s in self.shapes if s["key"] not in keys]
        if not 0 < len(rest) < len(names):      # fewer presses: take all, then take the others out again
            rest = []
        whole_hole = all(self.find(k)["hole"] for k in keys)
        self.step("fuse", note, all=everything, names=names, kept=kept, rest=rest, hole=hole)
        self.shapes = [s for s in self.shapes if s["key"] not in keys] + [{"key": key, "name": "Group", "hole": whole_hole or hole}]
        self.now = key

    def place(self, key, at=None, turn=None, size=None, note="", view=None, zoom=None):
        """Pick one shape (if it is not selected) and give it new settings."""
        picked = None if self.now == key else self.where(key)
        self.now = key
        self.step("place", note, picked=picked, at=at, turn=turn or {}, size=size, **({"zoom": zoom} if zoom else {}))

    def view(self, way, note="", zoom=1.12, focus=None):
        """Look from another side with nothing selected, then go back to Corner. focus: the camera goes near this shape."""
        self.step("peek", note, way=way, zoom=zoom, focus=focus and self.shapes.index(self.find(focus)))
        self.now = None

    def look(self, note=""):
        self.step("look", note)
        self.now = None


def typed(size=None, at=None, turn=None, sets=None):
    """The parts of a sentence that say what to type."""
    out = []
    if sets:
        out.append("In **Shape**, type " + listed([f"{k} `{v:g}`" for k, v in sets.items()]) + ".")
    if size:
        out.append("In **Size (mm)**, type Width `{:g}`, Depth `{:g}` and Height `{:g}`.".format(*size))
    if turn:
        out.append("In **Turn (degrees)**, type " + listed([f"`{v:g}` in the **{AXES[a]}** box" for a, v in turn.items()]) + ".")
    return out, ["In **Position (mm)**, type Left / right `{:g}`, Front / back `{:g}` and Above base `{:g}`.".format(*at)] if at else []


def words(s):
    k = s["do"]
    named = lambda n: (f"the {NTH[n[1]]} " if n[1] is not None else "") + f"**{n[0]}**"
    if k == "part":
        first, last = typed(s["size"], s["at"], s["turn"], s["sets"])
        out = [f"Press **{s['shape']}**." + (f" Under **Colour**, press **{s['colour']}**." if s["colour"] else "")] + first
        if s["flip"]:
            out.append("Open **Flip and centre** and press " + listed([f"**{f}**" for f in s["flip"]]) + ".")
        return " ".join(out + last + (["Press **Make hole**."] if s["hole"] else []))
    if k == "again":
        if s["times"] > 1:
            return "Press **Duplicate** " + {2: "two", 3: "three", 4: "four"}[s["times"]] + " more times."
        first, last = typed(s["size"], s["at"], s["turn"], s["sets"])
        out = ["Press **Duplicate**." + (f" Under **Colour**, press **{s['colour']}**." if s["colour"] else "")] + first
        if s["flip"]:
            out.append("Under **Flip**, press " + listed([f"**{f}**" for f in s["flip"]]) + ".")
        return " ".join(out + last + (["Press **Make hole**."] if s["hole"] else []))
    if k == "fuse":
        end = " Then press **Make hole**." if s["hole"] else ""
        if s["all"]:
            return "Press **Select several**, then **All**, then **Group**." + end
        if s["rest"]:
            return "Press **Select several**, then **All**. In **Shapes in your design**, press " + listed([named(n) for n in s["rest"]]) + (" to take it" if len(s["rest"]) == 1 else " to take them") + " out of the selection. Then press **Group**." + end
        return ((f"{named(s['kept'])[0].upper()}{named(s['kept'])[1:]} is still selected. " if s["kept"] else "")
                + "Press **Select several**. In **Shapes in your design**, press " + listed([named(n) for n in s["names"]]) + ". Then press **Group**." + end)
    if k == "place":
        first, last = typed(s["size"], s["at"], s["turn"])
        return " ".join(([f"In **Shapes in your design**, press {named(s['picked'])}."] if s["picked"] else []) + first + last)
    if k == "peek":
        return f"Click an empty part of the view. In the **View** list, choose **{s['way']}**. Have a look, then choose **Corner** again."
    if k == "look":
        return "Click an empty part of the view. Then press **Fit to the view**, in the corner of the view."
    raise ValueError(k)
