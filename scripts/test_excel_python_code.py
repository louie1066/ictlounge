"""Runs the Python in Excel code of Excel Expert, Section 12 (both .txt files) with real pandas, and compares the results with the numbers in the lessons.
xl() is a small stand-in that reads the tables of the practice files. Python in Excel itself cannot run here. Run: python3 scripts/test_excel_python_code.py   (pip install pandas openpyxl matplotlib)"""
import sys
from pathlib import Path

import matplotlib
import openpyxl
import pandas as pd

matplotlib.use("Agg")
sys.path.insert(0, str(Path(__file__).resolve().parent))
import make_excel_expert_section12 as S  # noqa: E402

F = Path(__file__).resolve().parent.parent / "files" / "excel-expert"


def cells(name):
    """{cell name: [lines]} from the PYTHON part of a code file."""
    out, at = {}, None
    for line in (F / name).read_text(encoding="ascii").split("PYTHON", 1)[1].splitlines()[2:]:
        if line.startswith("Cell "):
            at = line
            out[at] = []
        elif line and at:
            out[at].append(line)
    return out


def go(code, book, extra=()):
    wb = openpyxl.load_workbook(F / book)

    def xl(ref, headers=False):
        name = ref.replace("[#All]", "")
        data = [[c.value for c in r] for ws in wb for t in ws.tables.values() if t.displayName == name for r in ws[t.ref]]
        assert headers and data, ref
        return pd.DataFrame(data[1:] + [list(r) for r in extra], columns=data[0])

    env, res = {"xl": xl}, {}
    for cell, lines in cells(code).items():
        exec("\n".join(lines[:-1]), env)
        res[cell] = eval(lines[-1], env)
    return list(res.values())


df, one, group, chart = go("section-12-lesson-code.txt", "JuniperSoap.xlsx")
assert len(df) == 12 and one == S.PACKS and dict(group.values.tolist()) == S.SHOP_PACKS and list(group.columns) == ["Shop", "Packs"] and len(chart.patches) == 3
df, one, group = go("section-12-project-code.txt", "ThistledownFerries.xlsx", S.NEW_BOOKINGS)
assert len(df) == 18 and one == 111 and dict(group.values.tolist()) == S.CLUB_SEATS and S.CLUB_SEATS["Drum Circle"] == 30
print("Python code: all results as in the lessons")
