"""Draws the SVG diagrams for SQL Advanced into images/sql-course-3/. Run: python3 scripts/make_sql3_diagrams.py
Same look and helpers as SQL Intermediate (scripts/make_sql2_diagrams.py): 640 x 480, text 17px or larger, new file names only.
The <title> of each picture is its alt text (ALT1 in make_sql3_section1.py). Add a function for each new section."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_sql_diagrams import (LINE, BLUE, PURPLE, AMBER, RED, svg, text, box, arrow,  # noqa: E402
                               grid, panel, code_lines, KW, NAME, STR, NUM, PUN, GRN2)
from make_sql3_section1 import ALT1  # noqa: E402

OUT = Path(__file__).resolve().parent.parent / "images" / "sql-course-3"
OUT.mkdir(parents=True, exist_ok=True)


def write(name, alt, parts):
    (OUT / name).write_text(svg(alt, parts), encoding="utf-8")
    print("wrote", name)


def note(words):
    """The yellow line at the bottom of a picture"""
    return [box(16, 412, 608, 54, AMBER, rx=10), text(320, 446, words, size=21, bold=True)]


def section_1():
    """Section 1 Queries in Steps. Numbers are real values from the shop files (FACTS in make_sql3_section1.py)."""
    # 1. a named step
    write("sql3-named-step.svg", ALT1["named"], [
        text(320, 38, "Name a step, then use it", size=26, bold=True),
        box(16, 58, 608, 150, AMBER, rx=12), text(34, 88, "Named step", size=20, bold=True, anchor="start", fill=AMBER[1]),
        panel(34, 100, 380, 94), *code_lines(50, 127, [[("WITH ", KW), ("dear ", STR), ("AS ", KW), ("(", PUN)], [("  SELECT ", KW), ("title, genre", NAME)], [("  ... ", PUN), ("WHERE ", KW), ("price > ", NAME), ("40", NUM), (")", PUN)]], size=19, lh=28),
        box(446, 112, 160, 70, ("#ffffff", AMBER[1]), rx=10), text(526, 142, "dear", size=23, bold=True, mono=True, fill=AMBER[1]), text(526, 170, "8 rows", size=19),
        box(16, 226, 608, 166, BLUE, rx=12), text(34, 256, "Main query", size=20, bold=True, anchor="start", fill=BLUE[1]),
        panel(34, 268, 380, 108), *code_lines(50, 300, [[("SELECT ", KW), ("genre, ", NAME), ("COUNT", KW), ("(*)", PUN)], [("FROM ", KW), ("dear", STR)], [("GROUP BY ", KW), ("genre", NAME), (";", PUN)]], size=20, lh=31),
        arrow("M526 186V288"),
        text(520, 318, "reads the step", size=19, bold=True), text(520, 344, "like a table", size=19, bold=True),
        *note("First find the games. Then count them.")])

    # 2. two steps
    parts = [text(320, 38, "Each step uses the one above", size=26, bold=True)]
    for k, (name, what, n, col) in enumerate((("order_items", "the table", "150 rows", ("#f1f5f9", LINE)), ("totals", "money for each order", "60 rows", AMBER), ("big", "only orders over 200", "7 rows", PURPLE), ("SELECT COUNT(*)", "the main query", "7", GRN2))):
        y = 58 + k * 88
        parts += [box(30, y, 580, 62, col, rx=10), text(48, y + 39, name, size=21, bold=True, mono=True, anchor="start"), text(256, y + 39, what, size=20, anchor="start"), text(592, y + 39, n, size=21, bold=True, anchor="end")]
        if k < 3:
            parts.append(arrow(f"M320 {y + 64}V{y + 84}"))
    write("sql3-two-steps.svg", ALT1["two"], parts + note("WITH once. A comma between the steps."))

    # 3. one step, two jobs
    write("sql3-use-twice.svg", ALT1["twice"], [
        text(320, 38, "Write it once, use it twice", size=26, bold=True),
        box(180, 58, 280, 84, AMBER, rx=12), text(320, 92, "counts", size=24, bold=True, mono=True, fill=AMBER[1]), text(320, 124, "18,147 rows, one per buyer", size=19),
        arrow("M250 146L170 184"), arrow("M390 146L470 184"),
        box(16, 190, 294, 96, BLUE, rx=12), text(163, 222, "Use 1: test each buyer", size=20, bold=True, fill=BLUE[1]), text(163, 260, "total > ...", size=22, mono=True),
        box(330, 190, 294, 96, PURPLE, rx=12), text(477, 222, "Use 2: the average", size=20, bold=True, fill=PURPLE[1]), text(477, 260, "5.51 orders", size=22, bold=True),
        arrow("M163 290L250 330"), arrow("M477 290L390 330"),
        box(150, 336, 340, 54, GRN2, rx=10), text(320, 371, "8,742 are above it", size=22, bold=True),
        *note("A change is made in one place only.")])

    # 4. how a recursive query counts
    parts = [text(320, 38, "Each row makes the next one", size=26, bold=True),
             panel(16, 60, 348, 186), *code_lines(32, 92, [[("WITH RECURSIVE", KW)], [("  count_up ", STR), ("AS ", KW), ("(", PUN)], [("SELECT ", KW), ("1 ", NUM), ("AS ", KW), ("n", NAME)], [("UNION ALL", KW)], [("SELECT ", KW), ("n + ", NAME), ("1 ", NUM), ("FROM ", KW), ("count_up", STR)], [("WHERE ", KW), ("n < ", NAME), ("5", NUM), (")", PUN)]], size=19, lh=28)]
    for k in range(5):
        y = 60 + k * 66
        parts += [box(420, y, 80, 46, AMBER if k == 0 else GRN2, rx=10), text(460, y + 32, str(k + 1), size=24, bold=True)]
        if k < 4:
            parts += [arrow(f"M460 {y + 48}V{y + 64}"), text(516, y + 62, "+ 1", size=19, bold=True, anchor="start")]
    parts += [text(512, 90, "starting row", size=18, bold=True, anchor="start", fill=AMBER[1]),
              box(16, 262, 348, 134, BLUE, rx=12), text(34, 292, "Row before is 4: 4 < 5, yes.", size=20, anchor="start"), text(34, 318, "Make 5.", size=20, bold=True, anchor="start"),
              text(34, 352, "Row before is 5: 5 < 5, no.", size=20, anchor="start"), text(34, 378, "Stop.", size=20, bold=True, anchor="start"),
              *note("UNION ALL puts all the rows in one list.")]
    write("sql3-recursive.svg", ALT1["recursive"], parts)

    # 5. the stopping rule
    parts = [text(320, 38, "Tell it when to stop", size=26, bold=True)]
    for x, head, sub, nums, last, col in ((16, "WHERE n < 5", "a stopping rule", "12345", "stops at 5", GRN2), (330, "no WHERE", "nothing to stop it", "1234567", "never ends", RED)):
        parts += [box(x, 58, 294, 336, col, rx=12), text(x + 147, 94, head, size=23, bold=True, mono=True, fill=col[1]), text(x + 147, 124, sub, size=20)]
        for k, n in enumerate(nums):
            cx, cy = x + 26 + (k % 4) * 62, 146 + (k // 4) * 64
            parts += [box(cx, cy, 52, 48, ("#ffffff", col[1]), rx=8), text(cx + 26, cy + 33, n, size=23, bold=True)]
        if last == "never ends":
            parts.append(text(x + 26 + 3 * 62 + 26, 146 + 64 + 33, "...", size=28, bold=True))
        parts.append(text(x + 147, 330, last, size=24, bold=True, fill=col[1]))
    parts += [text(163, 364, "5 rows, and the query is done", size=19), text(477, 364, "stopped by the time limit", size=19)]
    write("sql3-stopping-rule.svg", ALT1["stop"], parts + note("The rule must become false in the end."))

    # 6. the calendar
    write("sql3-calendar.svg", ALT1["gap"], [
        text(320, 38, "Find the missing month", size=26, bold=True),
        text(150, 78, "GROUP BY only", size=21, bold=True, fill=RED[1]),
        *grid(30, 92, ["month", "total"], [["2025-10", "2"], ["2025-11", "1"], ["2026-01", "3"]], [140, 100], size=21, rh=50),
        text(150, 330, "Where is December?", size=20, bold=True),
        arrow("M290 200H352"),
        text(486, 78, "Calendar + LEFT JOIN", size=21, bold=True, fill=GRN2[1]),
        *grid(366, 92, ["month", "total"], [["2025-10", "2"], ["2025-11", "1"], ["2025-12", "0"], ["2026-01", "3"]], [140, 100], size=21, rh=50, hl={(2, 0): AMBER, (2, 1): AMBER}),
        text(486, 376, "the zero row", size=20, bold=True, fill=AMBER[1]),
        *note("Start from the calendar, and keep every month.")])

    # 7. which tool
    parts = [text(320, 38, "Three tools for long queries", size=26, bold=True)]
    for k, (need, tool, col) in enumerate((("Name a step", [[("WITH ", KW), ("totals ", STR), ("AS ", KW), ("( ... )", PUN)]], AMBER), ("Add another step", [[("...", PUN), ("), ", PUN), ("big ", STR), ("AS ", KW), ("( ... )", PUN)]], BLUE),
                                           ("Make new rows", [[("WITH RECURSIVE ", KW), ("days ", STR), ("AS ", KW), ("(", PUN)], [("  start ", NAME), ("UNION ALL ", KW), ("next", NAME)], [("  WHERE ", KW), ("not finished yet )", NAME)]], GRN2))):
        y, h = 60 + k * 90, 74 if k < 2 else 150
        parts += [box(16, y, 608, h, col, rx=10), text(32, y + 45, need, size=20, bold=True, anchor="start", fill=col[1]), panel(226, y + 12, 384, h - 24), *code_lines(242, y + 44, tool, size=19, lh=32)]
    write("sql3-which-tool.svg", ALT1["tools"], parts + note("Build one step, test it, then add the next."))


if __name__ == "__main__":
    section_1()
