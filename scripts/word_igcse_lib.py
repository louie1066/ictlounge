"""Helpers for the sections of Word for IGCSE ICT (scripts/make_word_igcse_section*.py): pages, steps, checks and finished pages.

A page ("doc") is as in js/word-course.js and js/word-igcse.js. A finished page is made with Sol: every method changes a copy of the page and writes the step in words, so
the solution that a learner reads and the page that "Copy it into my editor" gives always agree. scripts/test_word_igcse_tasks.js checks each one."""
import copy
import json
from pathlib import Path
from urllib.parse import quote

from make_word_igcse_diagrams import ALT

ROOT = Path(__file__).resolve().parent.parent
WC = ROOT / "content" / "word-igcse"
WC.mkdir(parents=True, exist_ok=True)
FLOW = {"flow": True}
FOLDERS = ["Documents", "Paper 2"]
CONT, NEXT, COLB, PAGEB = "\u1680", "\u205f", "\u2000", "\f"   # the breaks: see BREAKS in js/word-igcse.js


BREAK_NAMES = {CONT: "Section Breaks: Continuous", NEXT: "Section Breaks: Next Page", COLB: "Column", PAGEB: "Page"}
MARGIN_SETS = {"normal": [2.54] * 4, "narrow": [1.27] * 4, "moderate": [2.54, 2.54, 1.91, 1.91], "wide": [2.54, 2.54, 5.08, 5.08]}


def sx(cols=1, gap=1.25, w=(), line_=0, land=0, m=(2.54,) * 4, gut=0):
    """The settings of a section, as writeSec() in js/word-igcse.js."""
    g = lambda v: f"{v:g}"   # noqa: E731
    return f"{cols},{g(gap)},{'/'.join(g(x) for x in w)},{int(line_)};{int(land)};{','.join(g(x) for x in m)};{g(gut)}"


def cut(kind, **kw):
    """A section break. The settings are those of the section above it."""
    return {"t": kind, "f": "sx:" + sx(**kw)}


# ---------- pages
def doc(*paras, **kw):
    return {"paras": list(paras), **kw}


def paper(*paras, page=None, **kw):
    """A page with paper, sections, header and footer."""
    return {"paras": list(paras), "page": {**FLOW, **(page or {})}, **kw}


def p(t, f="", look=""):
    return {"t": t, **({"look": look} if look else {}), **({"f": f} if f else {})}


def words_of(q):
    return q if isinstance(q, str) else q["t"]


def looks(q):
    """The look of each letter of a paragraph, as a list."""
    if isinstance(q, str):
        return [""] * len(q)
    if q.get("look"):
        return [q["look"]] * len(q["t"])
    out = [l for n, l in q.get("m", []) for _ in range(n)]
    return out + [""] * (len(q["t"]) - len(out))


def pack(t, ls, f="", **more):
    m = []
    for l in ls:
        if m and m[-1][1] == l:
            m[-1][0] += 1
        else:
            m.append([1, l])
    return {"t": t, **({"m": m} if any(l for _, l in m) else {}), **({"f": f} if f else {}), **more}


def fmt(f, **kw):
    """Changes words of a paragraph format: fmt("al:center sa:8", sa="6")  (None takes one away)."""
    d = {}
    for w in f.split():
        k, _, v = w.partition(":")
        d[k] = v
    for k, v in kw.items():
        if v is None:
            d.pop(k, None)
        else:
            d[k] = str(v)
    return " ".join(k if v in ("", "True") else f"{k}:{v}" for k, v in d.items())


def look_add(l, new):
    """Adds formats to a look: look_add("s:12 b", "s:14") gives "b s:14"."""
    d = {}
    for w in (l + " " + new).split():
        d[w.partition(":")[0]] = w
    return " ".join(d.values())


def styled(t, style, **defs):
    """A paragraph with a style. style: (name, look, format)."""
    name, l, f = style
    key = "x-" + name.replace(" ", "_")
    return p(t, (f"st:{key} " + f).strip(), l)


def style_defs(*styles):
    return {"x-" + n.replace(" ", "_"): {"l": l, "f": f} for n, l, f in styles}


def table(rows, w, head=True, look="", f="ls:1 sa:0", sh="none", bd="tlbr", merge=(), lines=None):
    """The cells of a table, as paragraphs. look, f and sh: the same for every cell, or fn(row, column). merge: [(row, column, rows, columns)], from 0. lines: (outside, inside) in points, 0 for no line."""
    n, m, out, get = len(rows), len(w), [], lambda v, r, c: v(r, c) if callable(v) else v
    hidden = {(r, c) for a, b, rs, cs in merge for r in range(a, a + rs) for c in range(b, b + cs) if (r, c) != (a, b)}
    for r in range(n):
        for c in range(m):
            if (r, c) in hidden:
                continue
            rs, cs = next(((x, y) for a, b, x, y in merge if (a, b) == (r, c)), (1, 1))
            ff, sides = get(f, r, c), get(bd, r, c)
            if lines:
                ws = [lines[0] if e else lines[1] for e in (r == 0, c == 0, r + rs == n, c + cs == m)]
                sides = "".join(s for s, v in zip("tlbr", ws) if v)
                if any(v not in (0, 0.5) for v in ws):
                    ff = fmt(ff, bw=",".join(f"{v or 0.5:g}" for v in ws))
            place = f"{r},{c},{rs},{cs};{get(sh, r, c)};{sides}" + ("" if out else f";{int(head)};{','.join(f'{x:g}' for x in w)}")
            out.append({**p(rows[r][c], ff, get(look, r, c)), "c": place})
    return out


def picture(name, w, h, wrap="line", alt="", crop=(0, 0, 0, 0), **x):
    """The look of a picture. wrap: line, left, right or top. x: the other settings, see readX in js/word-igcse.js: k, r, fh, fv, br, ct, ha, hr, hp, vp, g, z, fill, tx."""
    more = "~".join(k if v is True else f"{k}:{quote(v, safe='') if k == 'tx' else v if isinstance(v, str) else f'{v:g}'}" for k, v in sorted(x.items()) if v not in ("", 0, None, False))
    return f"p:{name};{w:g};{h:g};{wrap};{','.join(f'{c:g}' for c in crop)};{quote(alt, safe='')}" + (f";{more}" if more else "")


def with_pics(q, *pics):
    """Paragraph q with pictures at its start."""
    return pack("\ufffc" * len(pics) + words_of(q), [*pics, *looks(q)], "" if isinstance(q, str) else q.get("f", ""))


# ---------- finished pages
class Sol:
    def __init__(self, d):
        self.d = copy.deepcopy(d)
        self.lines = []
        self.jobs = {}
        self.saved = None

    def say(self, *t):
        self.lines += t
        return self

    def at(self, start):   # the number of the paragraph that starts with these words
        for k, q in enumerate(self.d["paras"]):
            if words_of(q).startswith(start):
                return k
        raise KeyError(start)

    def setp(self, k, **kw):
        q = self.d["paras"][k]
        q = {"t": q} if isinstance(q, str) else dict(q)
        q.update(kw)
        self.d["paras"][k] = {a: b for a, b in q.items() if b not in ("", None)}

    def open(self, name):
        f = next(x for x in self.d["files"] if x["name"] == name)
        self.d["paras"] = copy.deepcopy(f["paras"])
        if f.get("page"):
            self.d["page"] = copy.deepcopy(f["page"])
        if f.get("styles"):
            self.d["styles"] = copy.deepcopy(f["styles"])
        self.jobs["opened"] = name
        return self.say(f"Click Open and choose {name}.")

    def save(self, name, kind="docx", folder="Paper 2", again=False):
        self.saved = {"name": name, "folder": folder, "type": kind}
        kinds = {"docx": "Word Document (*.docx)", "rtf": "Rich Text Format (*.rtf)", "pdf": "PDF (*.pdf)"}
        if kind == "pdf":
            self.saved = None if not again else again
            self.jobs["pdf"] = {"name": name, "folder": folder}
        return self.say(f"Click Save As. File name: {name}. Save as type: {kinds[kind]}. Folder: {folder}. Click Save.")

    def snip(self, box, line=""):
        self.jobs["snips"] = self.jobs.get("snips", []) + [box]
        return self.say(line or f"Open the box {box} and click Screenshot.")

    def replace(self, a, b, note=""):
        n = 0
        for k, q in enumerate(self.d["paras"]):
            t = words_of(q)
            while a in t:
                i = t.index(a)
                ls = looks(q)
                t = t[:i] + b + t[i + len(a):]
                ls = ls[:i] + [ls[i]] * len(b) + ls[i + len(a):]
                q = pack(t, ls, "" if isinstance(q, str) else q.get("f", ""), **({"c": q["c"]} if isinstance(q, dict) and q.get("c") else {}))
                self.d["paras"][k] = q
                n += 1
        assert n, a
        return self.say(f"Click Replace. Find what: {a}. Replace with: {b}. {note}Click Replace All.")

    def look(self, words, new, line, part=None, every=False, inside=None):
        """Gives the first place of the words (or every place) a format. part: a piece of them."""
        done = 0
        for k, q in enumerate(self.d["paras"]):
            t, i = words_of(q), 0
            if inside and not t.startswith(inside):
                continue
            while (i := t.find(words, i)) >= 0:
                ls = looks(q)
                a = i + (words.index(part) if part else 0)
                for x in range(a, a + len(part or words)):
                    ls[x] = look_add(ls[x], new)
                q = pack(t, ls, "" if isinstance(q, str) else q.get("f", ""), **({"c": q["c"]} if isinstance(q, dict) and q.get("c") else {}))
                self.d["paras"][k] = q
                done += 1
                i += len(words)
                if not every:
                    return self.say(line)
        assert done, words
        return self.say(line)

    def form(self, starts, line, **kw):
        """Changes the paragraph format of the paragraphs that start with these words ("*": all that have words)."""
        for k, q in enumerate(self.d["paras"]):
            if starts == "*" and words_of(q).strip() or starts != "*" and any(words_of(q).startswith(s) for s in ([starts] if isinstance(starts, str) else starts)):
                self.setp(k, f=fmt("" if isinstance(q, str) else q.get("f", ""), **kw))
        return self.say(line)

    def style(self, starts, style, line=""):
        """Gives paragraphs a style: (name, look, format)."""
        name, l, f = style
        key = "x-" + name.replace(" ", "_")
        for s in [starts] if isinstance(starts, str) else starts:
            k = self.at(s)
            q = self.d["paras"][k]
            self.d["paras"][k] = {**p(words_of(q), (f"st:{key} " + f).strip(), l), **({"c": q["c"]} if isinstance(q, dict) and q.get("c") else {})}
        self.d.setdefault("styles", {})[key] = {"l": l, "f": f}
        return self.say(line) if line else self

    def page(self, line, **kw):
        self.d["page"] = {**FLOW, **self.d.get("page", {}), **kw}
        return self.say(line)

    def margins(self, t, b, l, r, gutter=None):
        self.page(f"Click Margins, then Custom Margins. Top {t}, Bottom {b}, Left {l}, Right {r}" + (f", Gutter {gutter}" if gutter is not None else "") + ". Click OK.", margins=[t, b, l, r], **({"gutter": gutter} if gutter is not None else {}))
        return self

    def hf(self, on, left="", center="", right="", line=""):
        return self.page(line or f"{on.capitalize()}: left {left or 'empty'}, center {center or 'empty'}, right {right or 'empty'}.", **{on: "\t".join((left, center, right)).rstrip("\t")})

    def brk(self, before, kind, line=""):   # a break above the paragraph that starts with these words
        k = self.at(before)
        self.d["paras"].insert(k, kind if kind in (COLB, PAGEB) else {"t": kind, "f": "sx:" + self.sec_of(k)})
        return self.say(line or f"Click at the start of \u201c{before}\u201d. Click Breaks, then {BREAK_NAMES[kind]}.")

    def sec_of(self, k):   # the settings of the section with paragraph k
        for q in self.d["paras"][k:]:
            if words_of(q) in (CONT, NEXT):
                return q["f"][3:]
        g = self.d.get("page", {})
        if g.get("sx"):
            return g["sx"]
        m = g.get("margins", [2.54] * 4)
        return sx(g.get("cols", 1), g.get("gap", 1.25), g.get("widths", ()), 0, int(g.get("orient") == "landscape"), MARGIN_SETS.get(m, m) if isinstance(m, str) else m, g.get("gutter", 0))

    def sec(self, holds, line, **kw):
        """Changes the section with the paragraph that starts with these words: cols, gap, w, line_, land, m, gut."""
        k = self.at(holds)
        c, land, m, gut = self.sec_of(k).split(";")
        cols, gap, w, ln = c.split(",")
        o = {"cols": int(cols), "gap": float(gap), "w": tuple(float(x) for x in w.split("/") if x), "line_": int(ln), "land": int(land), "m": [float(x) for x in m.split(",")], "gut": float(gut), **kw}
        new = sx(**o)
        for i in range(k, len(self.d["paras"])):
            if words_of(self.d["paras"][i]) in (CONT, NEXT):
                self.d["paras"][i] = {"t": words_of(self.d["paras"][i]), "f": "sx:" + new}
                return self.say(line)
        self.d["page"] = {**FLOW, **{a: b for a, b in self.d.get("page", {}).items() if a not in ("cols", "gap", "widths", "gutter")}, "sx": new, "margins": o["m"], "orient": "landscape" if o["land"] else "portrait"}
        return self.say(line)

    def insert(self, before, *paras, line=""):
        k = self.at(before)
        self.d["paras"][k:k] = list(paras)
        return self.say(line)

    def after(self, start, *paras, line=""):
        k = self.at(start) + 1
        self.d["paras"][k:k] = list(paras)
        return self.say(line)

    def drop(self, *starts, line=""):
        for s in starts:
            del self.d["paras"][self.at(s)]
        return self.say(line)

    def pic(self, start, *pics, lines=(), drop=None):
        """Puts pictures at the start of the paragraph that starts with these words ("" for an empty one). drop: how many pictures there go first."""
        ps = self.d["paras"]
        for k, q in enumerate(ps):
            t = words_of(q).replace("\ufffc", "")
            if (t.startswith(start) if start else not t) and not (isinstance(q, dict) and q.get("c")):
                n = words_of(q).count("\ufffc") if drop is None else drop
                ls = [l for c, l in zip(words_of(q), looks(q)) if c != "\ufffc"]
                assert drop is None or n == drop
                self.d["paras"][k] = with_pics(pack(t, ls, "" if isinstance(q, str) else q.get("f", "")), *pics)
                return self.say(*lines)
        raise KeyError(start)

    def table(self, cells, *lines, n=1):   # puts these cells in the place of table n
        ps = self.d["paras"]
        starts = [k for k, q in enumerate(ps) if isinstance(q, dict) and q.get("c") and q["c"].count(";") > 2]
        a = b = starts[n - 1]
        while b < len(ps) and isinstance(ps[b], dict) and ps[b].get("c") and (b == a or b not in starts):
            b += 1
        ps[a:b] = cells
        return self.say(*lines)

    def finish(self):
        out = {k: self.d[k] for k in ("paras", "page", "styles") if k in self.d}
        if self.saved:
            out["saved"] = self.saved
        if self.jobs:
            out["jobs"] = self.jobs
        return out


# ---------- steps
def img(name):
    return {"src": f"word-igcse/{name}.svg", "alt": ALT[name], "width": 640, "height": 480}


def chk(kind, label, fail, **kw):
    return {"type": kind, "label": label, "fail": fail, **{k.rstrip("_"): v for k, v in kw.items()}}


def cheat(*pairs):
    return [{"code": a, "say": b} for a, b in pairs]


def learn(title, html, **kw):
    return {"type": "learn", "title": title, "html": html, **kw}


def quiz(ask, options, explain, **kw):
    return {"type": "quiz", "ask": ask, "options": options, "answer": 0, "explain": explain, **kw}


def true_false(ask, right, explain, **kw):
    return {"type": "quiz", "ask": ask, "options": ["True", "False"], "answer": 0 if right else 1, "explain": explain, **kw}


def predict(ask, options, explain, view=None, **kw):
    return {"type": "quiz", "title": "Predict the result", "ask": ask, "options": options, "answer": 0, "explain": explain, **({"view": view} if view else {}), **kw}


def fill(ask, code, extra, explain):
    return {"type": "fill", "ask": ask, "code": code, "extra": extra, "explain": explain}


def task(title, html, d, hint, checks, sol, **kw):
    return {"type": "code", "title": title, "html": html, "doc": d, "hint": hint, "checks": checks, "solution": sol.lines, "finish": sol.finish(), **kw}


def lesson(lid, title, summary, *steps):
    return {"id": lid, "title": title, "summary": summary, "steps": list(steps)}


def cards(T):
    def term(w):
        return {"word": w.replace("&amp;", "&"), "say": T[w].replace("&lt;", "<")}
    return term


def tip(title, note):
    return {"exam": True, "title": f"Exam tip: {title}", "note": note}


# ---------- checks that many sections use
def SAVED(name, kind="docx", folder="Paper 2"):
    return chk("file", f"The file is saved as {name}.{kind} in {folder}", f"Your file {{got}}. Click Save As, type {name} exactly and choose the right type. If you change the page after saving, click Save again.", name=name, file_type=kind, folder=folder)


def HAS(words, label, fail, **kw):
    return chk("text", label, fail, has=words, **kw)


def LACKS(words, label, fail, **kw):
    return chk("text", label, fail, lacks=words, **kw)


def HF(on, label, fail, **is_):
    exact = is_.pop("exact", False)
    return chk("header_part", label, f"Your document {{got}}. {fail}", on=on, is_=is_, **({"exact": True} if exact else {}))


def SNIP(box, label=None):
    return chk("evidence", label or f"A screenshot shows the box {box}", "Your evidence {got}. Open the box, then click Screenshot before you click OK.", has=box)


FONT_NAMES = {"aptos": "Aptos", "arial": "Arial", "calibri": "Calibri", "comic": "Comic Sans MS", "georgia": "Georgia", "impact": "Impact", "times": "Times New Roman", "verdana": "Verdana"}


def style_is(style):
    """The settings of a style (name, look, format), as in a style_def check."""
    l, f = ({w.partition(":")[0]: w.partition(":")[2] for w in x.split()} for x in style[1:3])
    return {"font": FONT_NAMES[l.get("f", "aptos")], "size": float(l.get("s", 12)) if "." in l.get("s", "") else int(l.get("s", 12)), "bold": "b" in l, "italic": "i" in l, "underline": "u" in l, "caps": "ac" in l, "align": f.get("al", "left"),
            "line": float(f.get("ls", 1.15)), "before": float(f.get("sb", 0)), "after": float(f.get("sa", 8))}


def style_steps(style):
    """The same settings, in words."""
    v = style_is(style)
    on = [w for w, k in (("Bold", "bold"), ("Italic", "italic"), ("Underline", "underline"), ("All caps", "caps")) if v[k]]
    return f"{v['font']}, {v['size']} pt, {' and '.join(on) if on else 'no enhancement'}, {v['align'] if v['align'] != 'justify' else 'justified'}, line spacing {v['line']:g}, {v['before']:g} pt before, {v['after']:g} pt after"


def DEF(style, **more):
    return chk("style_def", f"The style {style[0]} matches the table", f"The style {style[0]} {{got}}. Use Modify Style and compare every setting with the table.", style=style[0], is_=style_is(style), **more)


def USED(style, label, *on, **more):
    return chk("style_used", label, "{got}. Click the paragraph and choose the right style.", style=style[0], on=list(on), **more)


def style_table(*styles, serif=None):
    """A style table as in an exam task, as HTML."""
    fonts = {"georgia": "serif (Georgia)", "times": "serif (Times New Roman)"}
    rows = ""
    for s in styles:
        v, key = style_is(s), next((w[2:] for w in s[1].split() if w.startswith("f:")), "aptos")
        on = [w for w, k in (("bold", "bold"), ("italic", "italic"), ("underline", "underline"), ("all caps", "caps")) if v[k]]
        cells = [s[0], fonts.get(key, f"sans serif ({v['font']})"), f"{v['size']} pt", {"justify": "justified", "center": "centered"}.get(v["align"], v["align"]), ", ".join(on) or "none", f"{v['line']:g}", f"{v['before']:g} pt", f"{v['after']:g} pt"]
        rows += "<tr>" + "".join(f"<th scope=\"row\">{c}</th>" if k == 0 else f"<td>{c}</td>" for k, c in enumerate(cells)) + "</tr>"
    head = "".join(f'<th scope="col">{c}</th>' for c in ("Style name", "Font", "Size", "Alignment", "Enhancement", "Line spacing", "Space before", "Space after"))
    return f'<div class="table-wrap"><table class="lesson-table"><thead><tr>{head}</tr></thead><tbody>{rows}</tbody></table></div>'


def SEC(holds, label, fail, **is_):
    return chk("section", label, f"The part with \u201c{holds}\u201d {{got}}. {fail}", with_=holds, is_={k.rstrip("_"): v for k, v in is_.items()})


def PARA(label, fail, *on, **is_):   # see MORE.checks.para in js/word-igcse.js
    return chk("para", label, f"{{got}}. {fail}", on=list(on), is_={k.rstrip("_"): v for k, v in is_.items()})


def ORDER(label, fail, *words):
    return chk("order", label, f"{{got}}. {fail}", is_=list(words))


def TAB(label, fail, n=1, **is_):   # the checks of tables in js/word-course.js: rows, cols, cells, merged, head_shaded ...
    return chk("table", label, f"Your table {{got}}. {fail}", is_=is_, **({"n": n} if n > 1 else {}))


def TIS(label, fail, n=1, **is_):   # see MORE.checks.table_is in js/word-igcse.js
    return chk("table_is", label, f"Your table {{got}}. {fail}", is_={k.rstrip("_"): v for k, v in is_.items()}, **({"n": n} if n > 1 else {}))


def PIC(name, label, fail, **is_):   # see MORE.checks.pic_is in js/word-igcse.js
    says = is_.pop("says", None)
    what = {"stext": "text box", "sstar": "star", "soval": "oval", "sarrow": "arrow", "visitors": "chart", "stalls": "chart", "tickets": "screenshot"}.get(name, "picture")
    return chk("pic_is", label, f"The {what} {{got}}. {fail}", name=name, is_={k.rstrip("_"): v for k, v in is_.items()}, **({"says": says} if says else {}))


def link(to, at):
    """The look of a link. to: b (bookmark), f (file), w (web page) or m (e-mail)."""
    return f"lk:{to},{quote(at, safe='')}"


def LINK(words, to, at, label=None, **kw):
    kinds = {"b": f"the bookmark {at}", "f": f"the file {at}", "w": at, "m": at}
    return chk("link", label or f"\u201c{words}\u201d links to {kinds[to]}", f"\u201c{words}\u201d {{got}}. Click in the words, or select exactly these words, and use Link.", words=words, is_={"to": to, "at": at}, **kw)


def MARK(name, on):
    return chk("bookmark", f"The bookmark {name} is at \u201c{on}\u201d", f"The bookmark {{got}}. Select the words, click Bookmark, type {name} and click Add.", name=name, on=on)


def FLOWS(label, fail, **is_):   # see MORE.checks.flows in js/word-igcse.js
    return chk("flows", label, f"Your document {{got}}. {fail}", is_={k.rstrip("_"): v for k, v in is_.items()})


def ABOVE(holds, kind, fail=""):
    names = {"cont": "continuous section break", "next": "next page section break", "col": "column break", "page": "page break"}
    return chk("break_before", f"There is a {names[kind]} above \u201c{holds}\u201d", f"\u201c{holds}\u201d {{got}}. " + (fail or "Click at the start of it, then use Breaks."), with_=holds, brk=kind)


def COUNT(kind, n, label, fail):
    return chk("breaks", label, fail, brk=kind, is_=n)


NO_BLANK = chk("no_blank_lines", "There are no empty lines between the paragraphs", "Your page has {got} empty line(s). Click on the empty line and press Backspace.")


def write_section(n, lessons, **more):
    (WC / f"section-{n}.json").write_text(json.dumps({**more, "lessons": lessons}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"wrote section-{n}.json:", len(lessons), "lessons,", sum(len(x["steps"]) for x in lessons), "steps")


def write_notes(n, title, summary, concepts):
    (WC / f"notes-{n}.json").write_text(json.dumps({"title": title, "summary": summary, "concepts": concepts}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"wrote notes-{n}.json:", len(concepts), "concepts,", sum(len(c["practice"]) for c in concepts), "practice tasks")


def concept(cid, title, intro, terms, steps, word, images, example, mistakes, practice, remember):
    """One part of a notes page. example: (title, intro, doc, explain list). mistakes: (wrong, why, right). practice: (level, title, task, start doc, Sol, explain)."""
    return {"id": cid, "lesson": cid, "title": title, "intro": intro, "terms": [{"term": w["word"].replace("&", "&amp;"), "say": w["say"]} for w in terms], "steps": steps, "word": word,
            "images": [img(i) for i in images], "example": {"title": example[0], "intro": example[1], "doc": example[2], "explain": example[3]},
            "mistakes": [{"wrong": a, "why": b, "right": c} for a, b, c in mistakes],
            "practice": [{"level": lv, "title": t, "task": h, "starter": d, "solution": s.finish(), "explain": "<ol>" + "".join(f"<li>{x}</li>" for x in s.lines) + "</ol>" + e} for lv, t, h, d, s, e in practice], "remember": remember}
