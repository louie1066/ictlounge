"""Shared by the scripts that build Access Expert (scripts/make_access_expert_section1.py to section11.py): the helpers of access_igcse_lib.py, the database of Quarry Road Boiler Care,
lab() for the window of js/access-expert.js, short names for its checks, and the diagrams. Each section script has T, REM, lessons() and N, as in Access Advanced."""
import access_igcse_lib as L
from access_igcse_lib import *   # noqa: F401,F403
from make_html_diagrams import GREY, RED   # noqa: F401

L.PC = PC = ROOT / "content" / "access-expert"
L.FILES = FILES = ROOT / "files" / "access-expert"
IMG = ROOT / "images" / "access-expert"
IMG.mkdir(parents=True, exist_ok=True)
BEYOND = "<p class=\"acx-beyond\"><strong>Beyond the exam:</strong> MO-500 does not ask for this. You need it at work.</p>"

# ---------- Quarry Road Boiler Care ----------
CF = [["CustomerID", "text", {"size": 4}], ["First_Name", "text", {"size": 20}], ["Last_Name", "text", {"size": 25}], ["Town", "text", {"size": 20}], ["Phone", "text", {"size": 15}], ["Care_Plan", "yesno"]]
C = [["C101", "Hanna", "Weiss", "Thornby", "555 0141", True], ["C102", "Leo", "Marsh", "Eastmoor", "555 0126", False], ["C103", "Siobhan", "O'Neil", "Millbeck", None, True], ["C104", "Tariq", "Aziz", "Thornby", "555 0177", False], ["C105", "Grace", "Holt", "Carr End", "555 0119", True],
     ["C106", "Pavel", "Dvorak", "Eastmoor", "555 0163", False], ["C107", "Nina", "Costa", "Thornby", "555 0104", True], ["C108", "Owen", "Pryce", "Millbeck", "555 0188", False], ["C109", "Yuki", "Mori", "Carr End", None, False], ["C110", "Ada", "Quinn", "Thornby", "555 0132", True]]
EF = [["EngineerID", "text", {"size": 2}], ["Engineer", "text", {"size": 30}], ["Mobile", "text", {"size": 15}], ["Hour_Rate", "money"]]
E = [["E1", "Ros Kelly", "555 0201", 48], ["E2", "Dan Ferro", "555 0202", 52], ["E3", "Amy Tran", "555 0203", 48], ["E4", "Joel Banks", "555 0204", 45]]
BF = [["BoilerID", "text", {"size": 4}], ["CustomerID", "text", {"size": 4}], ["Maker", "text", {"size": 20}], ["Fuel", "text", {"size": 10}], ["Fitted", "date"]]
B = [["B201", "C101", "Hearthline", "Gas", "2016-10-04"], ["B202", "C102", "Calder", "Oil", "2009-03-18"], ["B203", "C103", "Hearthline", "Gas", "2019-11-22"], ["B204", "C104", "Emberly", "Gas", "2021-05-06"], ["B205", "C105", "Calder", "Oil", "2012-09-14"], ["B206", "C106", "Emberly", "Gas", "2023-01-30"], ["B207", "C107", "Hearthline", "Gas", "2015-06-11"], ["B208", "C108", "Calder", "Gas", "2018-02-27"]]
JF = [["JobID", "auto"], ["CustomerID", "text", {"size": 4}], ["EngineerID", "text", {"size": 2}], ["Job_Date", "date"], ["Kind", "text", {"size": 10}], ["Hours", "number", {"size": "Double"}], ["Cost", "money"], ["Paid", "yesno"]]
J = [[1, "C101", "E1", "2027-01-11", "Service", 1, 85, True], [2, "C102", "E2", "2027-01-12", "Repair", 3, 210, True], [3, "C104", "E1", "2027-01-14", "Repair", 2, 146, False], [4, "C107", "E3", "2027-01-18", "Service", 1, 85, True], [5, "C105", "E2", "2027-01-20", "Repair", 4.5, 320, False],
     [6, "C101", "E3", "2027-01-26", "Repair", 1.5, 118, True], [7, "C103", "E1", "2027-02-02", "Service", 1, 85, True], [8, "C108", "E2", "2027-02-04", "Repair", 2.5, 184, False], [9, "C107", "E1", "2027-02-09", "Repair", 2, 152, True], [10, "C105", "E3", "2027-02-11", "Service", 1, 85, True], [11, "C102", "E1", "2027-02-16", "Repair", 5, 365, False], [12, "C104", "E2", "2027-02-22", "Service", 1, 85, True]]
PF = [["PartUseID", "auto"], ["JobID", "number"], ["Part_Name", "text", {"size": 30}], ["Quantity", "number"], ["Price", "money"]]
P = [[1, 2, "Pump", 1, 74], [2, 3, "Seal", 2, 6], [3, 5, "Control board", 1, 128], [4, 5, "Seal", 3, 6], [5, 6, "Valve", 1, 31], [6, 8, "Fan", 1, 58], [7, 9, "Valve", 2, 31], [8, 11, "Heat exchanger", 1, 160], [9, 11, "Seal", 4, 6]]
LINKS = [["Customers", "CustomerID", "Jobs", "CustomerID", True], ["Customers", "CustomerID", "Boilers", "CustomerID", True], ["Engineers", "EngineerID", "Jobs", "EngineerID", True], ["Jobs", "JobID", "Parts_Used", "JobID", True]]


def customers(**kw): return table("Customers", CF, C, **kw)
def engineers(**kw): return table("Engineers", EF, E, **kw)
def boilers(**kw): return table("Boilers", BF, B, **kw)
def jobs(**kw): return {**table("Jobs", JF, J, **kw), "key": "JobID"}
def parts(**kw): return {**table("Parts_Used", PF, P, **kw), "key": "PartUseID"}


OUTER = ("queries", "forms", "reports", "macros", "modules", "open", "relations")


def lab(*tables, tools=(), file="boiler-care", links=LINKS, **kw):
    """A database for the window of js/access-expert.js. The relationships between the tables that are there come by themselves. Other names go in "lab"."""
    names = [t["name"] for t in tables]
    rel = kw.pop("relations", [x for x in links if x[0] in names and x[2] in names])
    out = {k: kw.pop(k) for k in OUTER if k in kw}
    return {"file": file, "tables": list(tables), **({"relations": rel} if rel else {}), "open": out.pop("open", names[0] if names else ""), **out, "lab": {"tools": list(tools), **kw}}


# ---------- checks ----------
def at(path, is_, label, fail="I found {got}.", **kw):
    return chk("x_at", label, fail, at=path, is_=is_, **kw)


def there(path, label, fail="It is not there yet."):
    return {"type": "x_at", "label": label, "fail": fail, "at": path}


def gone(path, label, fail="It is still there."):
    return {"type": "x_at", "label": label, "fail": fail, "at": path, "gone": True}


def data(sql, is_, label, fail="I found {got}."):
    return chk("x_data", label, fail, sql=sql, is_=is_)


def same(name, sql, label, fail="I found {got}.", **kw):
    return chk("x_same", label, fail, name=name, sql=sql, **kw)


def did(what, is_, label, fail="I found: {got}.", **kw):
    return chk("x_did", label, fail, what=what, is_=is_, **kw)


def words_in(path, label, fail, has=(), no=()):
    return {"type": "x_text", "label": label, "fail": fail, "at": path, **({"has": list(has)} if has else {}), **({"not": list(no)} if no else {})}


def ans(i, is_, label, fail="Your answer is {got}. Look again."):
    return chk("x_ans", label, fail, id=i, is_=is_)


def trying(do, then, label, fail="When I try it: {got}.", **kw):
    return {"type": "x_try", "label": label, "fail": fail, "do": list(do), "then": list(then), **kw}


# ---------- diagrams ----------
def picture(name, alt, parts, w=640, h=480):
    (IMG / f"{name}.svg").write_text(svg(alt, parts, h=h, w=w), encoding="utf-8")
    return {"src": f"access-expert/{name}.svg", "alt": alt, "width": w, "height": h}


def lines(x, y, *rows, size=20, bold=False, anchor="middle", fill=INK, gap=7):
    return [text(x, y + k * (size + gap), t, size, anchor, fill, bold) for k, t in enumerate(rows)]


def card(x, y, w, h, title, *rows, col=(PALE, AC), size=20, head=23):
    """A box with a bold title and lines under it, in the middle."""
    n = len(rows)
    top = y + h / 2 - (n * (size + 7)) / 2 + head * 0.35
    return [box(x, y, w, h, col, 10, 3), text(x + w / 2, top, title, head, bold=True), *lines(x + w / 2, top + size + 9, *rows, size=size)]


def file_(x, y, w, h, title, *rows, col=AC, size=19):
    """A file: a sheet with a folded corner, a coloured band with its name, and lines."""
    return [f'<path d="M{x} {y}H{x + w - 26}L{x + w} {y + 26}V{y + h}H{x}z" fill="#ffffff" stroke="{col}" stroke-width="3" stroke-linejoin="round"/>', f'<path d="M{x + w - 26} {y}V{y + 26}H{x + w}" fill="none" stroke="{col}" stroke-width="3"/>', rect(x, y + 34, w, 36, col, col, 1),
            text(x + w / 2, y + 59, title, size, fill="#ffffff", bold=True), *lines(x + w / 2, y + 98, *rows, size=size)]


def window(x, y, w, h, title, col=AC):
    return [rect(x, y, w, h, "#ffffff", col, 3, 8), f'<path d="M{x} {y + 38}V{y + 8}q0-8 8-8H{x + w - 8}q8 0 8 8V{y + 38}z" fill="{col}"/>', text(x + 14, y + 27, title, 20, "start", "#ffffff", True)]


def button(x, y, w, label, col=AC, h=42, size=20):
    return [rect(x, y, w, h, col, col, 1, 6), text(x + w / 2, y + h / 2 + size * 0.36, label, size, fill="#ffffff", bold=True)]


def code_box(x, y, w, rows, size=20, hot=()):
    """Lines of SQL or VBA in a box. hot: the numbers of the lines with a colour behind them."""
    lh = size + 12
    return [rect(x, y, w, lh * len(rows) + 18, "#f8fafc", "#64748b", 2, 6), *[rect(x + 6, y + 9 + k * lh, w - 12, lh, "#fff1b8", "#fff1b8", 0, 3) for k in hot],
            *[text(x + 16, y + 9 + k * lh + lh * 0.7, r, size, "start", mono=True) for k, r in enumerate(rows)]]


def cross(x, y, s=16):
    return [f'<path d="M{x - s} {y - s}L{x + s} {y + s}M{x + s} {y - s}L{x - s} {y + s}" stroke="#b91c1c" stroke-width="7" stroke-linecap="round"/>']


def tick(x, y, s=16):
    return [f'<path d="M{x - s} {y}L{x - s / 4} {y + s * 0.8}L{x + s} {y - s * 0.8}" fill="none" stroke="#15803d" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>']


def write(n, title, summary, words, les, notes, sources=None, **more):
    for st in (st for x in les for st in x["steps"] if st.get("practice")):
        st["project"] = True   # make_access_expert_practice.py makes the files from these steps
    if not list(FILES.glob(f"section-{n}*")):   # the practice files come after the lessons, so the first build has no links to them
        for x in les:
            for st in x["steps"]:
                st.pop("practice", None)
    L.write(n, title, summary, words, les, notes, sources, **more)
