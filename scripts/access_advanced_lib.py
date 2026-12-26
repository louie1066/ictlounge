"""Shared by the scripts that build Access Advanced (scripts/make_access_advanced_section1.py to section10.py): the helpers of access_igcse_lib.py, the database of Marsh Lane Maker Space,
short names for checks and steps of js/access-advanced.js and js/access-design.js, and the diagrams. Each section script has T, REM, lessons() and N, as in Access Intermediate."""
import access_igcse_lib as L
from access_igcse_lib import *   # noqa: F401,F403

L.PC = PC = ROOT / "content" / "access-advanced"
L.FILES = FILES = ROOT / "files" / "access-advanced"
IMG = ROOT / "images" / "access-advanced"

# ---------- Marsh Lane Maker Space ----------
MF = [["MemberID", "text", {"size": 5}], ["First_Name", "text", {"size": 20}], ["Last_Name", "text", {"size": 25}], ["Town", "text", {"size": 20}], ["Joined", "date"], ["Born", "date"], ["Full_Member", "yesno"]]
M = [["M101", "Asha", "Bell", "Fenwick", "2025-03-14", "1988-06-02", True], ["M102", "Tom", "Reyes", "Ottery", "2026-01-20", "2009-11-15", False], ["M103", "Mei", "Lin", "Fenwick", "2024-09-05", "1975-02-27", True], ["M104", "Omar", "Said", "Marshgate", "2026-02-11", "1999-08-19", True],
     ["M105", "Ruth", "Cole", "Ottery", "2025-07-01", "1962-12-08", False], ["M106", "Jan", "Novak", "Fenwick", "2026-03-30", "2010-04-21", False], ["M107", "Lena", "Ortiz", "Marshgate", "2024-11-18", "1991-10-03", True], ["M108", "Sam", "Hart", "Ottery", "2026-05-06", "2001-01-12", False]]
WF = [["WorkshopID", "text", {"size": 4}], ["Workshop_Name", "text", {"size": 30}], ["Category", "text", {"size": 15}], ["Fee", "money"], ["Places", "number"]]
WS = [["WK1", "Make a stool", "Wood", 24, 6], ["WK2", "Spoon carving", "Wood", 12, 8], ["WK3", "Metal badges", "Metal", 15, 8], ["WK4", "First robot", "Electronics", 30, 5], ["WK5", "Light box", "Electronics", 18, 6], ["WK6", "Tote bag", "Textiles", 10, 10]]
SF = [["SessionID", "text", {"size": 4}], ["WorkshopID", "text", {"size": 4}], ["Session_Date", "date"], ["Start_Time", "date"], ["Room", "text", {"size": 10}]]
S = [["S201", "WK1", "2027-01-09", "10:00:00", "Bench"], ["S202", "WK6", "2027-01-16", "13:30:00", "Loft"], ["S203", "WK4", "2027-01-23", "10:00:00", "Lab"], ["S204", "WK2", "2027-02-06", "10:00:00", "Bench"], ["S205", "WK3", "2027-02-13", "14:00:00", "Forge"], ["S206", "WK4", "2027-02-20", "10:00:00", "Lab"], ["S207", "WK5", "2027-03-06", "13:30:00", "Lab"], ["S208", "WK1", "2027-03-13", "10:00:00", "Bench"]]
BF = [["MemberID", "text", {"size": 5}], ["SessionID", "text", {"size": 4}], ["Booked_On", "date"], ["People", "number"], ["Paid", "yesno"]]
BK = [["M101", "S201", "2026-12-20", 1, True], ["M103", "S201", "2026-12-21", 2, True], ["M105", "S202", "2027-01-04", 1, False], ["M101", "S203", "2027-01-05", 1, True], ["M104", "S203", "2027-01-08", 2, True], ["M106", "S203", "2027-01-11", 1, False], ["M103", "S204", "2027-01-19", 1, True], ["M107", "S204", "2027-01-22", 3, True], ["M102", "S205", "2027-01-30", 1, False],
      ["M104", "S205", "2027-02-01", 1, True], ["M101", "S206", "2027-02-03", 2, True], ["M108", "S206", "2027-02-08", 1, False], ["M103", "S207", "2027-02-15", 1, True], ["M107", "S207", "2027-02-17", 1, False], ["M106", "S208", "2027-02-24", 2, False], ["M104", "S208", "2027-02-26", 1, True]]
LF = [["MemberID", "text", {"size": 5}], ["Locker_No", "number"], ["Locker_Size", "text", {"size": 6}]]
LK = [["M101", 4, "Large"], ["M103", 7, "Small"], ["M104", 2, "Small"], ["M107", 9, "Large"]]
LINKS = [["Members", "MemberID", "Bookings", "MemberID", True], ["Sessions", "SessionID", "Bookings", "SessionID", True], ["Workshops", "WorkshopID", "Sessions", "WorkshopID", True], ["Members", "MemberID", "Lockers", "MemberID", True]]


def members(**kw): return table("Members", MF, M, **kw)
def workshops(**kw): return table("Workshops", WF, WS, **kw)
def sessions(**kw): return table("Sessions", SF, S, **kw)
def bookings(**kw): return {**table("Bookings", BF, BK, **kw), "key": ["MemberID", "SessionID"]}
def lockers(**kw): return table("Lockers", LF, LK, **kw)


def adv(*tables, file="maker-space", links=LINKS, **kw):
    """A database with the extra parts of this course. The relationships between the tables that are there come by themselves."""
    names = [t["name"] for t in tables]
    rel = [x for x in links if x[0] in names and x[2] in names]
    return {"file": file, "adv": True, "tables": list(tables), **({"relations": rel} if rel else {}), "open": "", **kw}


def qb(*tables, **kw):
    """A database for queries."""
    return adv(*tables, **{"query": True, "calc": True, "relate": True, **kw})


def board(mode, **kw):
    return {"tables": [], "board": {"mode": mode, **kw}}


# ---------- checks ----------
def saved(n, what="query"):
    return chk(f"{what}_saved", f"The {what} is saved as {n}", f"The {what} is {{got}}. Save it with the name in the task.", name=n)


def same(q, label, as_, **kw):
    return chk("query_same", label, "I found {got}. " + kw.pop("tip", "Check the fields, the criteria and the calculations."), name=q, as_=as_, **kw)


def tables_are(*names):
    return chk("design_tables", "The board has " + ", ".join([n if isinstance(n, str) else n[0] for n in names]) + ", and nothing else", "The board has {got}.", is_=list(names))


def fields_of(t, *names):
    return chk("design_fields", f"{t} has the right fields, and no others", f"In {t} I found {{got}}.", table=t, is_=list(names))


def link(a, kind, b):
    w = {"1:1": "one to one", "1:M": "one to many", "M:M": "many to many"}[kind]
    return chk("design_link", f"{a} to {b} is {w}", "I found {got}." + (f" The one belongs at {a}." if kind == "1:M" else ""), a=a, b=b, is_=kind)


def keys(t, primary, foreign=()):
    return chk("design_key", f"The keys of {t} are right", f"In {t}, {{got}}.", table=t, primary=list(primary), foreign=list(foreign))


# ---------- diagrams ----------
def picture(name, alt, parts, w=640, h=480):
    IMG.mkdir(parents=True, exist_ok=True)
    (IMG / f"{name}.svg").write_text(svg(alt, parts, h=h, w=w), encoding="utf-8")
    return {"src": f"access-advanced/{name}.svg", "alt": alt, "width": w, "height": h}


def ent(x, y, w, title, rows=(), round_=True, size=18, rh=30, head=AC, marks=None):
    """An entity or table: a box with a coloured name and one line for each attribute. marks: {row: "PK" or "FK"}."""
    marks, h = marks or {}, 38 + rh * len(rows) + (10 if rows else 0)
    r = 14 if round_ else 3
    out = [f'<path d="M{x} {y + 38}V{y + r}q0 -{r} {r} -{r}H{x + w - r}q{r} 0 {r} {r}V{y + 38}z" fill="{head}"/>' if rows else rect(x, y, w, 38, head, head, 2, r), text(x + w / 2, y + 26, title, size + 1, fill="#ffffff", bold=True)]
    if rows:
        out = [rect(x, y, w, h, "#ffffff", head, 3, r)] + out
    for k, n in enumerate(rows):
        out.append(text(x + 12, y + 62 + k * rh, n, size, "start", bold=k in marks))
        if k in marks:
            out.append(text(x + w - 10, y + 62 + k * rh, marks[k], size - 2, "end", AC, True))
    return out


def foot(x1, y1, x2, y2, a, b, col=INK):
    """A straight line between two boxes with an end for each: "1" (a bar) or "M" (a crow's foot)."""
    dx, dy = (0 if x1 == x2 else 1 if x2 > x1 else -1), (0 if y1 == y2 else 1 if y2 > y1 else -1)
    out = [f'<path d="M{x1} {y1}L{x2} {y2}" stroke="{col}" stroke-width="3.5" fill="none"/>']
    for x, y, sx, sy, k in ((x1, y1, dx, dy, a), (x2, y2, -dx, -dy, b)):
        px, py = sy, sx
        d = f"M{x + px * 12} {y + py * 12}L{x + sx * 20} {y + sy * 20}L{x - px * 12} {y - py * 12}" if k == "M" else f"M{x + sx * 13 + px * 11} {y + sy * 13 + py * 11}L{x + sx * 13 - px * 11} {y + sy * 13 - py * 11}"
        out.append(f'<path d="{d}" stroke="{col}" stroke-width="3.5" fill="none" stroke-linejoin="round" stroke-linecap="round"/>')
    return out


def note(x, y, *lines, size=20, bold=False, anchor="middle", fill=INK):
    return [text(x, y + k * (size + 7), t, size, anchor, fill, bold) for k, t in enumerate(lines)]


def write(n, title, summary, words, les, notes, sources=None, **more):
    if not list(FILES.glob(f"section-{n}*model-answer*")):   # the practice files come after the lessons, so the first build has no links to them
        for x in les:
            for st in x["steps"]:
                st.pop("practice", None)
    L.write(n, title, summary, words, les, notes, sources, **more)
