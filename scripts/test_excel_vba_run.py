"""Runs the macros of Excel Expert Section 9 for real, in LibreOffice (its Basic can run most Excel VBA), and checks the numbers and cells that the lessons, the project and the notes promise.
Run: python3 scripts/test_excel_vba_run.py   (needs LibreOffice with python3-uno). It is not Excel: Mark still tries the steps in Excel for Windows.
MsgBox would wait for a click, so it is changed into a line that keeps the message."""
import shutil
import socket
import subprocess
import sys
import tempfile
import time
from pathlib import Path

import uno
from com.sun.star.beans import PropertyValue

sys.path.insert(0, str(Path(__file__).resolve().parent))
import make_excel_expert_section9 as S  # noqa: E402

ROOT, PORT = Path(__file__).resolve().parent.parent, 2061
FILES = ROOT / "files" / "excel-expert"
bad = n = 0


def ok(name, got, want):
    global bad, n
    n += 1
    if got != want:
        bad += 1
        print("FAIL", name, "got", got, "want", want)


def pv(k, v):
    p = PropertyValue()
    p.Name, p.Value = k, v
    return p


tmp = tempfile.mkdtemp()
for x in FILES.glob("*.xlsx"):   # copies, so that no lock files stay in the site
    shutil.copy(x, tmp)
FILES = Path(tmp)
office = subprocess.Popen(["soffice", f"-env:UserInstallation=file://{tmp}/profile", "--headless", "--norestore", "--nologo", f"--accept=socket,host=127.0.0.1,port={PORT};urp;"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
try:
    for _ in range(60):
        try:
            socket.create_connection(("127.0.0.1", PORT), 1).close()
            break
        except OSError:
            time.sleep(1)
    ctx = uno.getComponentContext()
    ctx = ctx.ServiceManager.createInstanceWithContext("com.sun.star.bridge.UnoUrlResolver", ctx).resolve(f"uno:socket,host=127.0.0.1,port={PORT};urp;StarOffice.ComponentContext")
    desk = ctx.ServiceManager.createInstanceWithContext("com.sun.star.frame.Desktop", ctx)
    count = [0]

    class Book:
        def __init__(self, name):
            self.doc = desk.loadComponentFromURL((FILES / name).as_uri(), "_blank", 0, (pv("MacroExecutionMode", 4),))
            self.doc.BasicLibraries.VBACompatibilityMode = True
            if not self.doc.BasicLibraries.hasByName("Standard"):
                self.doc.BasicLibraries.createLibrary("Standard")

        def run(self, sheet, code, at="A1"):
            """Runs a macro with the cell "at" selected, and returns its message."""
            count[0] += 1
            mod = f"T{count[0]}"
            name = code[0].split()[1].rstrip("()")
            code = [x.replace("MsgBox ", "Said = ") for x in code]
            src = "\n".join(["Option VBASupport 1", "Dim Said", *code, "Function Go()", f'Sheets("{sheet}").Select', f'Range("{at}").Select', "Said = \"\"", name, "Go = Said", "End Function"])
            self.doc.BasicLibraries.getByName("Standard").insertByName(mod, src)
            return self.doc.ScriptProvider.getScript(f"vnd.sun.star.script:Standard.{mod}.Go?language=Basic&location=document").invoke((), (), ())[0]

        def cell(self, sheet, a):
            return self.doc.Sheets.getByName(sheet).getCellRangeByName(a)

        def text(self, sheet, a):
            return self.cell(sheet, a).String

    k = Book("CopperKettle.xlsx")
    ok("Coffee is in A9 on Sunday", k.text("Sunday", "A9"), "Coffee")
    for name, code, fill in (("recorded", S.TIDY, 0xFFFF00), ("short", S.SHORT, 0xFFFF00), ("blue", S.BLUE, 0x0070C0), ("with a message", S.BLUE_MSG, 0x0070C0)):
        said = k.run("Sunday", code)
        ok(f"TidyHeadings {name}: bold and fill", (k.cell("Sunday", "D1").CharWeight, k.cell("Sunday", "A1").CellBackColor, k.cell("Sunday", "A2").CharWeight), (150.0, fill, 100.0))
    ok("the message", said, "The headings are ready")
    ok("white text", k.cell("Sunday", "A1").CharColor, 0xFFFFFF)
    k.run("Sunday", S.NOTE_FIXED, "D4")
    ok("NoteFixed writes over Coffee", k.text("Sunday", "A9"), "Counted by")
    k.run("Sunday", S.NOTE_HERE, "A11")
    ok("NoteHere from A11", (k.text("Sunday", "A11"), k.text("Sunday", "A12")), ("Counted by", "Sam"))
    k.run("Sunday", S.SIGN, "C20")
    ok("the short NoteHere from C20", (k.text("Sunday", "C20"), k.text("Sunday", "C21")), ("Counted by", "Sam"))
    ok("MarkLowStock 10", k.run("Stock", S.low_stock(10)), "4 to order")
    ok("the notes", [k.text("Stock", f"C{r}") for r in range(2, 12)], ["Order" if v < 10 else "OK" for _, v in S.STOCK])
    ok("MarkLowStock 12", k.run("Stock", S.low_stock(12)), "6 to order")
    k.run("Saturday", S.READY)
    ok("GetReady", (k.text("Saturday", "A6"), k.text("Saturday", "C6"), k.cell("Saturday", "C1").CharWeight, k.cell("Saturday", "D1").CharWeight), ("Total", "120", 150.0, 100.0))
    r = Book("RiverShop.xlsx")
    ok("river shop 12 and 10", (r.run("Stock", S.low_stock(12)), r.run("Stock", S.low_stock(10))), ("5 to order", "4 to order"))
    d = Book("Deliveries.xlsx")
    d.run("Tuesday", S.FORMAT)
    ok("FormatReport on Tuesday", (d.cell("Tuesday", "F1").CharWeight, d.cell("Tuesday", "F1").CellBackColor, d.text("Tuesday", "D16")), (150.0, 0xFFFF00, "4.50"))
    d.run("Tuesday", S.EDITED[:S.EDITED.index("")])
    ok("the edited colour", d.cell("Tuesday", "A1").CellBackColor, 0xA9D08E)
    d.run("Tuesday", S.SIGN_OFF, "B18")
    ok("AddSignOff from B18", (d.text("Tuesday", "B18"), d.text("Tuesday", "B19")), ("Checked by", "Depot manager"))
    d.run("Monday", S.EDITED[S.EDITED.index("") + 1:], "B15")
    ok("the edited sign-off", (d.text("Monday", "B15"), d.text("Monday", "B16")), ("Checked by", "Night manager"))
    ok("late jobs, 45 (with the sign-off under the list)", (d.run("Monday", S.late_jobs(45)), d.run("Tuesday", S.late_jobs(45))), ("3 late jobs", "5 late jobs"))
    ok("the status", [d.text("Monday", f"F{r}") for r in range(2, 15)], ["Late" if j[3] > 45 else "On time" for j in S.DAYS["Monday"]] + [""])
    ok("late jobs, 40", (d.run("Monday", S.late_jobs(40)), d.run("Tuesday", S.late_jobs(40))), ("6 late jobs", "8 late jobs"))
    w = Book("Wednesday.xlsx")
    ok("Wednesday, 40 and 45", (w.run("Wednesday", S.late_jobs(40)), w.run("Wednesday", S.late_jobs(45))), ("5 late jobs", "3 late jobs"))
    # the code in the quizzes
    t = Book("CopperKettle.xlsx")
    loop = next(st["vbacode"] for les in [S.project()] for st in les["steps"] if st.get("ask", "").startswith("B2:B4"))
    ok("quiz: count the 8s", t.run("Stock", ["Sub Quiz()", 'Range("B2").Value = 5', 'Range("B3").Value = 8', 'Range("B4").Value = 8', *loop, "End Sub"]), 2)
    ok("quiz: 10 is not less than 10", (t.run("Stock", ["Sub Quiz()", 'Range("B3").Value = 10', 'If Range("B3").Value < 10 Then', 'Range("C3").Value = "Order"', "Else", 'Range("C3").Value = "OK"', "End If", "End Sub"]), t.text("Stock", "C3"))[1], "OK")
    gaps = next(st["code"] for st in S.lesson6()["steps"] if st["type"] == "fill")
    code = "\n".join(gaps).replace("[[", "").replace("]]", "").replace("=\n", "= ").split("\n")
    t.run("Saturday", ["Sub Big()", "lastRow = 7", *code, "End Sub"])
    ok("fill: big sales in colour", [t.cell("Saturday", f"B{r}").CellBackColor == 0xFFC000 for r in range(2, 8)], [s[1] > 25 for s in S.SATURDAY])
    try:
        import make_excel_expert_notes9 as N
        N.run_checks(Book, ok)
    except ImportError:
        print("no notes yet")
finally:
    office.kill()
    subprocess.run(["pkill", "-f", f"port={PORT}"])
print(n, "checks,", bad, "failed")
sys.exit(1 if bad else 0)
