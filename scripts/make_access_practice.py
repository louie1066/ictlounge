"""Makes the practice and model answer .accdb files of Access Basic in files/access-course/, and reads them back with mdbtools to check them.
Run: python3 scripts/make_access_practice.py [section numbers]     (left out: all built sections)
Needs git, a Java JDK and mdbtools (apt install mdbtools). The first run gets Jackcess from GitHub and builds it in ~/.cache/jackcess-5.3.0; it is not part of the website.
Give the section number of a new section only: a file that is made again is never byte for byte the same."""
import csv
import io
import subprocess
import sys
import tempfile
from pathlib import Path

from make_access_section1 import PROJECT, PROJECT_ROWS, animals
from make_access_section2 import FRIENDS, FRIENDS_DONE, GAMES
from make_access_section3 import MEMBERS, MEMBERS_CSV, MEMBERS_DONE
from make_access_section4 import ANSWERS, ANSWERS_DONE, PLANTS, PLANTS_DONE
from make_access_section5 import BIKES
from make_access_section6 import VOLUNTEERS
from make_access_section7 import BOOKINGS
from make_access_section8 import SALES
from make_access_section9 import BOOKED, BOOKED_DONE, BOOKED_LINK, COTTAGES
from make_access_section10 import LOANS_DONE, LOANS_PLAIN, TOY_LINK, TOYS_DONE, TOYS_PLAIN

OUT = Path(__file__).resolve().parent.parent / "files" / "access-course"
LIB = Path.home() / ".cache" / "jackcess-5.3.0"


def tool():
    """Jackcess as a folder of classes, with MakeAccess in it."""
    done = LIB / "classes"
    if not (done / "io").exists():
        LIB.mkdir(parents=True, exist_ok=True)
        if not (LIB / "src").exists():
            subprocess.run(["git", "clone", "-q", "--depth", "1", "-b", "jackcess-5.3.0", "https://github.com/spannm/jackcess", str(LIB / "src")], check=True)
        src = LIB / "src" / "src" / "main"
        # CompoundOleUtil needs another library that we do not use
        files = [str(p) for p in (src / "java").rglob("*.java") if p.name not in ("CompoundOleUtil.java", "module-info.java")]
        (LIB / "files.txt").write_text("\n".join(files))
        subprocess.run(["javac", "-nowarn", "-d", str(done), f"@{LIB / 'files.txt'}"], check=True, stderr=subprocess.DEVNULL)
        subprocess.run(["cp", "-r", f"{src / 'resources'}/.", str(done)], check=True)
    subprocess.run(["javac", "-cp", str(done), "-d", str(done), str(Path(__file__).with_name("MakeAccess.java"))], check=True, stderr=subprocess.DEVNULL)
    return done


def cell(v):
    return "\\N" if v is None else ("1" if v else "0") if isinstance(v, bool) else str(v)


def make(name, *tables, link=None):   # link: [table, primary key, table, foreign key]
    lines = []
    for t in tables:
        lines += [f"TABLE\t{t['name']}"]
        for n, kind, *more in t["fields"]:
            x = more[0] if more else {}
            lines.append("\t".join(["FIELD", n, kind, str(x.get("size", "")), x.get("format", ""), x.get("desc", ""), "1" if x.get("required") else "", x.get("default", ""), x.get("rule", ""), x.get("message", ""), ";".join(x.get("list", [])), "1" if x.get("only") else ""]))
        key = t["key"] if "key" in t else next((f[0] for f in t["fields"] if f[1] == "auto"), None)   # "" for no primary key
        lines += [f"KEY\t{key}"] if key else []
        lines += ["ROW\t" + "\t".join(cell(v) for v in r) for r in t["rows"]]
    lines += ["LINK\t" + "\t".join(link[:4])] if link else []
    path = OUT / f"{name}.accdb"
    with tempfile.NamedTemporaryFile("w", suffix=".txt", encoding="utf-8") as f:
        f.write("\n".join(lines))
        f.flush()
        subprocess.run(["java", "-cp", str(CLASSES), "MakeAccess", f.name, str(path)], check=True, stderr=subprocess.DEVNULL)
    for t in tables:   # read it back
        got = list(csv.reader(io.StringIO(subprocess.run(["mdb-export", "-D", "%Y-%m-%d", "-T", "%Y-%m-%d", str(path), t["name"]], check=True, capture_output=True, text=True).stdout)))
        want = [[f[0] for f in t["fields"]]] + [["" if v is None else f"{v:.4f}" if f[1] == "money" else cell(v) for f, v in zip(t["fields"], r)] for r in t["rows"]]
        if got != want:
            sys.exit(f"{path.name}: {t['name']} is not what was written\n{got}\n{want}")
    if link:   # the relationship is in a hidden table of Access. 0 in grbit: referential integrity, with no cascade
        got = list(csv.DictReader(io.StringIO(subprocess.run(["mdb-export", str(path), "MSysRelationships"], check=True, capture_output=True, text=True).stdout)))
        if [(r["szReferencedObject"], r["szReferencedColumn"], r["szObject"], r["szColumn"], r["grbit"]) for r in got] != [(*link[:4], "0")]:
            sys.exit(f"{path.name}: the relationship is not what was written: {got}")
    print("made", path.name, f"({path.stat().st_size // 1024} KB):", ", ".join(f'{t["name"]}, {len(t["rows"])} records' for t in tables))


def section_1():   # the project of Lesson 7
    make("section-1-practice", animals(PROJECT_ROWS))
    done = [list(r) for r in PROJECT_ROWS[:8]] + [[10, "Poppy", "Goat", 2, False], [11, "Fern", "Cat", 1, False]]
    done[5][3], done[3][4] = 9, True
    make("section-1-model-answer", animals(done))
    return PROJECT


def section_2():   # Friends has two design mistakes: no primary key, and phone numbers stored as numbers
    make("section-2-practice", FRIENDS)
    make("section-2-model-answer", FRIENDS_DONE, GAMES)


def section_3():   # Members with no rules and one wrong age, a text file to import, and the table with its rules and the new records
    make("section-3-practice", MEMBERS)
    make("section-3-model-answer", MEMBERS_DONE)
    (OUT / MEMBERS_CSV["name"]).write_bytes(MEMBERS_CSV["text"].replace("\n", "\r\n").encode("ascii"))
    print("made", MEMBERS_CSV["name"])


def section_4():   # a sort or a filter leaves nothing to compare, so the answers go in a table of their own
    make("section-4-practice", PLANTS, ANSWERS)
    make("section-4-model-answer", PLANTS_DONE, ANSWERS_DONE)


def section_5():   # queries cannot be put in the file, so the model answer is a PDF: scripts/make_access_answer_pdf.py
    make("section-5-practice", BIKES)


def section_6():   # the model answer is a PDF, as in Section 5
    make("section-6-practice", VOLUNTEERS)


def section_7():   # forms cannot be put in the file either
    make("section-7-practice", BOOKINGS)


def section_8():   # nor reports
    make("section-8-practice", SALES)


def section_9():   # the model answer has the relationship. Its query is in a PDF
    make("section-9-practice", COTTAGES, BOOKED)
    make("section-9-model-answer", COTTAGES, BOOKED_DONE, link=BOOKED_LINK)


def section_10():   # both tables with their records, but no keys, no rules, no relationship, and one wrong age. The queries, the form and the report are in a PDF
    make("section-10-practice", TOYS_PLAIN, LOANS_PLAIN)
    make("section-10-model-answer", TOYS_DONE, LOANS_DONE, link=TOY_LINK)


SECTIONS = {1: section_1, 2: section_2, 3: section_3, 4: section_4, 5: section_5, 6: section_6, 7: section_7, 8: section_8, 9: section_9, 10: section_10}
if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    CLASSES = tool()
    for n in [int(x) for x in sys.argv[1:]] or SECTIONS:
        SECTIONS[n]()
