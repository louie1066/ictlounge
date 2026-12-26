"""Makes the practice and model answer .accdb files of Access for IGCSE ICT in files/access-igcse/, and reads them back with mdbtools to check them.
The practice file is the start of the exam task of the section, and the model answer is that task after its solution, so the files and the lesson cannot be different.
Run: python3 scripts/make_access_igcse_practice.py [section numbers]     (left out: all sections)
Needs git, Node, a Java JDK and mdbtools (apt install mdbtools). tool() is the one of make_access_practice.py, which cannot be imported here: it draws the pictures of Access Basic again.
Give the section number of a new section only: a file that is made again is never byte for byte the same."""
import csv
import io
import json
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PC, OUT = ROOT / "content" / "access-igcse", ROOT / "files" / "access-igcse"
LIB = Path.home() / ".cache" / "jackcess-5.3.0"
JS = """const A=require('./js/access-course.js'),[b,s]=JSON.parse(require('fs').readFileSync(0,'utf8')),st=s?A.parseSolution(s.join('\\n'),b):A.startState(b);
console.log(JSON.stringify({tables:st.tabs.map(t=>({name:t.name,key:t.key,fields:t.fields,rows:t.rows.map(r=>r.v)})),links:st.rel.map(r=>[r.a,r.af,r.b,r.bf])}))"""


def tool():
    """Jackcess as a folder of classes, with MakeAccess in it."""
    done = LIB / "classes"
    if not (done / "io").exists():
        LIB.mkdir(parents=True, exist_ok=True)
        if not (LIB / "src").exists():
            subprocess.run(["git", "clone", "-q", "--depth", "1", "-b", "jackcess-5.3.0", "https://github.com/spannm/jackcess", str(LIB / "src")], check=True)
        src = LIB / "src" / "src" / "main"
        files = [str(p) for p in (src / "java").rglob("*.java") if p.name not in ("CompoundOleUtil.java", "module-info.java")]
        (LIB / "files.txt").write_text("\n".join(files))
        subprocess.run(["javac", "-nowarn", "-d", str(done), f"@{LIB / 'files.txt'}"], check=True, stderr=subprocess.DEVNULL)
        subprocess.run(["cp", "-r", f"{src / 'resources'}/.", str(done)], check=True)
    subprocess.run(["javac", "-cp", str(done), "-d", str(done), str(Path(__file__).with_name("MakeAccess.java"))], check=True, stderr=subprocess.DEVNULL)
    return done


def task(n, lesson=-1, step=0):
    """The code step of a lesson: the exam task is the only one of the last lesson."""
    les = json.loads((PC / f"section-{n}.json").read_text(encoding="utf-8"))["lessons"]
    les = les[lesson] if isinstance(lesson, int) else next(x for x in les if x["id"] == lesson)
    return [s for s in les["steps"] if s["type"] == "code"][step]


def state(base, steps=None):
    return json.loads(subprocess.run(["node", "-e", JS], input=json.dumps([base, steps]), check=True, capture_output=True, text=True, cwd=ROOT).stdout)


def cell(v):
    return "\\N" if v is None or v == "" else ("1" if v else "0") if isinstance(v, bool) else str(v)


def make(name, st, ready=None):   # ready: the lines of make_access_advanced_practice.py
    lines = []
    for t in st["tables"]:
        lines.append(f"TABLE\t{t['name']}")
        lines += ["\t".join(["FIELD", f["n"], f["t"], str(f["s"]), f["f"], f["d"], "", "", "", "", "", "", str(f.get("p", "")), f.get("dc", "")]) for f in t["fields"]]
        lines += [f"KEY\t{t['key']}"] if t["key"] else []
        lines += ["ROW\t" + "\t".join(cell(v) for v in r) for r in t["rows"]]
    lines += ["LINK\t" + "\t".join(x) for x in st["links"]]
    lines = ready or lines
    path = OUT / f"{name}.accdb"
    with tempfile.TemporaryDirectory() as d:
        src = Path(d) / "a.txt"
        src.write_text("\n".join(lines), encoding="utf-8")
        subprocess.run(["java", "-cp", str(CLASSES), "MakeAccess", str(src), str(path)], check=True, stderr=subprocess.DEVNULL)
    for t in st["tables"]:   # read it back
        got = list(csv.reader(io.StringIO(subprocess.run(["mdb-export", "-D", "%Y-%m-%d", "-T", "%Y-%m-%d %H:%M:%S", str(path), t["name"]], check=True, capture_output=True, text=True).stdout)))
        assert got[0] == [f["n"] for f in t["fields"]] and len(got) == len(t["rows"]) + 1, (path.name, t["name"], got[0])
        for g, r in zip(got[1:], t["rows"]):
            for f, a, b in zip(t["fields"], g, r):
                b = cell(b).replace("\\N", "")
                same = a == b or (f["t"] in ("number", "money") and a and b and float(a) == float(b)) or (f["t"] == "date" and b in a and b)
                assert same, (path.name, t["name"], f["n"], a, b)
    got = [(r["szReferencedObject"], r["szReferencedColumn"], r["szObject"], r["szColumn"], r["grbit"]) for r in csv.DictReader(io.StringIO(subprocess.run(["mdb-export", str(path), "MSysRelationships"], check=True, capture_output=True, text=True).stdout))]
    assert sorted(got) == sorted((*x, "0") for x in st["links"]), (path.name, got)   # 0: referential integrity, with no cascade
    print("made", path.name, f"({path.stat().st_size // 1024} KB):", ", ".join(f'{t["name"]}, {len(t["rows"])} records' for t in st["tables"]), "| links:", len(st["links"]))


def section(n):
    if n == 1:   # the practice file is a text file, made by make_access_igcse_section1.py
        s = task(1)
        make("section-1-model-answer", state(s["base"], s["solution"]))
    elif n < 9:
        s = task(n)
        make(f"section-{n}-practice", state(s["base"]))
        if n < 4:   # the later ones have queries, reports or forms: make_access_igcse_answers.py
            make(f"section-{n}-model-answer", state(s["base"], s["solution"]))
    else:   # two papers. The start of Part 1, and the tables at the end of the last part that changes them
        one, two = task(9, "practice-paper-1"), task(9, "practice-paper-2")
        make("section-9-paper-1-practice", state(one["base"]))
        (OUT / "section-9-workshops.csv").write_text(one["base"]["import"][0]["text"].rstrip("\n") + "\n", encoding="utf-8")
        s = task(9, "practice-paper-1", 1)
        make("section-9-paper-1-model-answer", state(s["base"], s["solution"]))
        make("section-9-paper-2-practice", state(two["base"]))
        make("section-9-paper-2-model-answer", state(two["base"], two["solution"]))


if __name__ == "__main__":
    CLASSES = tool()
    for k in [int(x) for x in sys.argv[1:]] or range(1, 10):
        section(k)
