"""Makes the practice and model answer .accdb files of Access Advanced in files/access-advanced/, and reads them back with mdbtools to check them.
Run: python3 scripts/make_access_advanced_practice.py [section numbers]     (left out: all sections)
Needs the same tools as make_access_igcse_practice.py. New here: composite keys, input masks, rules and lists. Give the number of a new section only: a file that is made again is never byte for byte the same."""
import sys

import make_access_igcse_practice as P

P.PC, P.OUT = P.ROOT / "content" / "access-advanced", P.ROOT / "files" / "access-advanced"
task, state = P.task, P.state
EXTRA = {}


def lines_of(st):
    """The text for MakeAccess.java. make() of the other course leaves out rules, lists and masks."""
    out = []
    for t in st["tables"]:
        out.append(f"TABLE\t{t['name']}")
        out += ["\t".join(["FIELD", f["n"], f["t"], str(f["s"]), f["f"], f["d"], "1" if f.get("q") else "", f.get("dv") or "", f.get("vr") or "", f.get("vt") or "", ";".join(f.get("li") or []), "1" if f.get("lo") else "", str(f.get("p", "")), f.get("dc", ""), f.get("im") or ""]) for f in t["fields"]]
        out += [f"KEY\t{t['key']}"] if t["key"] else []
        out += ["ROW\t" + "\t".join(P.cell(v) for v in r) for r in t["rows"]]
    return out + ["LINK\t" + "\t".join(x) for x in st["links"]]


def make(name, st):
    P.make(name, st, lines_of(st))


def join(*states, links):
    return {"tables": [t for s in states for t in s["tables"]], "links": links}


def section(n):
    s = task(n) if n != 10 else None
    if n == 2:   # the board has no records: the tables come from the practice file
        import csv
        rows = list(csv.DictReader((P.OUT / "section-2-practice.csv").open(encoding="utf-8")))
        make("section-2-model-answer", from_list(rows))
    elif n == 3:
        make("section-3-practice", state(s["base"]))
        make("section-3-model-answer", state(s["base"], s["solution"]))
    elif n in (4, 5, 7, 8):
        make(f"section-{n}-practice", state(s["base"]))
    elif n == 6:
        make("section-6-practice", state(s["base"]))
        one = state(s["base"], s["solution"])   # part 2 goes on with the tables of part 1 here
        two = task(6, -1, 1)
        make("section-6-model-answer", state(rebase(two["base"], s["base"], one), two["solution"]))
    elif n == 10:
        a = task(10, "practice-paper-1", 2)
        make("section-10-paper-1-practice", state(a["base"]))
        make("section-10-paper-1-model-answer", state(a["base"], a["solution"]))
        b, c = task(10, "practice-paper-2", 1), task(10, "practice-paper-2", 3)
        full = state(c["base"])
        make("section-10-paper-2-practice", {"tables": [t for t in full["tables"] if t["name"] != "Jobs"], "links": []})
        make("section-10-paper-2-model-answer", state(c["base"], c["solution"]))


def rebase(two, one, st):
    """The base of part 2 with the records of part 1 after its solution."""
    names = {t["name"]: t for t in st["tables"]}
    return {**two, "tables": [{**t, "rows": names[t["name"]]["rows"]} for t in one["tables"]]}


def from_list(rows):
    """3NF by hand for Frostbite Ice Cream Makers, with the records of the practice file."""
    def f(n, t="text", s=""):
        return {"n": n, "t": t, "s": s, "f": "", "d": ""}
    def day(v):
        d, m, y = v.split("/")
        return f"{y}-{m}-{d}"
    def pick(*names):
        seen = []
        for r in rows:
            x = [day(r[n]) if n == "Made_On" else float(r[n]) if n == "Price" else int(r[n]) if n == "Litres" else r[n] for n in names]
            if x not in seen:
                seen.append(x)
        return seen
    T = [("Makers", "MakerID", [f("MakerID", s=3), f("Maker_Name", s=30)]), ("Flavours", "FlavourID", [f("FlavourID", s=3), f("Flavour_Name", s=30), f("Price", "money")]),
         ("Batches", "BatchID", [f("BatchID", s=4), f("Made_On", "date"), f("MakerID", s=3)]), ("Batch_Flavours", "BatchID;FlavourID", [f("BatchID", s=4), f("FlavourID", s=3), f("Litres", "number", "Long Integer")])]
    return {"tables": [{"name": n, "key": k, "fields": fs, "rows": pick(*[x["n"] for x in fs])} for n, k, fs in T],
            "links": [["Makers", "MakerID", "Batches", "MakerID"], ["Batches", "BatchID", "Batch_Flavours", "BatchID"], ["Flavours", "FlavourID", "Batch_Flavours", "FlavourID"]]}


if __name__ == "__main__":
    P.CLASSES = P.tool()
    for k in [int(x) for x in sys.argv[1:]] or (2, 3, 4, 5, 6, 7, 8, 10):
        section(k)
