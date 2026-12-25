"""Makes the model answer .accdb files of Access Intermediate in files/access-igcse/ (tool() is that of make_access_practice.py: git, a JDK).
Run: python3 scripts/make_access_igcse_practice.py"""
import subprocess
import tempfile
from pathlib import Path

from make_access_practice import LIB, tool
from make_access_igcse_section1 import FILES, VHEAD, VROWS

TYPES = ["text", "text", "text", "number", "number", "money", "date", "yesno"]
SIZE = {3: "Long Integer", 4: "Double"}


def value(kind, v):
    if kind == "date":
        d, m, y = v.split("/")
        return f"{y}-{m}-{d}"
    if kind == "yesno":
        return "true" if v == "Yes" else "false"
    return v


tool()
lines = ["TABLE\tEntries"]
for i, (n, t) in enumerate(zip(VHEAD, TYPES)):
    fmt = "Currency" if t == "money" else ""
    lines.append("\t".join(["FIELD", n, t, SIZE.get(i, "255" if t == "text" else ""), fmt, "", "", "", "", "", "", ""]))
lines.append("KEY\tEntryID")
lines += ["\t".join(["ROW"] + [value(t, v) for t, v in zip(TYPES, r)]) for r in VROWS]
with tempfile.TemporaryDirectory() as d:
    src = Path(d) / "a.txt"
    src.write_text("\n".join(lines) + "\n", encoding="utf-8")
    subprocess.run(["java", "-cp", str(LIB / "classes"), "MakeAccess", str(src), str(FILES / "section-1-model-answer.accdb")], check=True)
print("made section-1-model-answer.accdb")
