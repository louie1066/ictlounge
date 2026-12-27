"""Draws the Stage 3b Testing lesson's own pictures (our own artwork, no brand names or logos).
Run: python3 scripts/life_cycle_testing_diagrams.py"""
from unit_7_drawings import *
save = saver("testing")

def rejected():
    b = B(0, 0, 800, 600, "#f8fafc") + table(60, 40, (340, 340), (("Name", "Age"), ("Sam", "200")), 70, 38, marked=((1, 1),))
    b += window(90, 220, 620, 340, "Student form") + warning(170, 372) + T(250, 366, "Age must be from", 40, INK, True) + T(250, 418, "11 to 18", 40, INK, True) + button(300, 464, 200, 68, "OK", size=36)
    save("rule-rejects-data", 800, 600, b)
save("database-error", 800, 600, message("System error", ("System error 307", "The database", "file does not", "exist"), ("OK",), error, 40, "#334155"))
def structure():
    b = B(0, 0, 800, 600, "#dbeafe") + window(20, 20, 760, 560, "Table design")
    b += table(44, 100, (360, 352), (("Field name", "Data type"), ("ID", "AutoNumber"), ("Name", "Short text"), ("Gender", "Short text"), ("Age", "Number"), ("DOB", "Date/Time"), ("Salary", "Currency")), 64, 34, marked=((5, 0), (5, 1)))
    save("file-structure-test", 800, 600, b)
def input_test():
    b = B(0, 0, 800, 600, "#f8fafc") + table(30, 60, (150, 240, 210, 140), (("Name", "Gender", "DOB", "Pay"), ("Sam", "", "05-May-09", "$100"), ("", "", "", "$0")), 84, 34, marked=((1, 1),))
    b += drop(180, 144, 240, 84, "", 34) + "".join(R(180, 228 + i*76, 240, 76, BLUE_D if i == 1 else "#ffffff", 0, INK, 3) + T(198, 278 + i*76, t, 40, "#ffffff" if i == 1 else INK) for i, t in enumerate(("Male", "Female"))) + name(400, 500, "Does the drop-down list", "show the right choices?", size=40)
    save("drop-down-test", 800, 600, b)
def sales_report():
    b = B(0, 0, 800, 600, "#e2e8f0") + R(60, 16, 680, 568, "#ffffff", 4, INK, 4) + mid(400, 80, "Wolf Electronics", 48, "#166534", True) + mid(400, 122, "Sales by customer", 30)
    b += table(96, 146, (420, 188), (("Customer", "Sales"), ("7 A Inc.", "$100.00"), ("A Company", "$250.00"), ("ABC Medical", "$3,900.00"), ("Abe Lincoln", "$300.00"), ("Bright School", "$560.00"), ("Total", "$5,110.00")), 58, 32, marked=((6, 0), (6, 1)))
    save("sales-report", 800, 600, b)
def booking():
    b = B(0, 0, 800, 600, "#dbeafe") + window(20, 20, 760, 560, "Hotel booking")
    for i, (l, v) in enumerate((("Arrival date", "12-02"), ("Nights", "1"), ("Adults", "2"), ("Children", "0"), ("Room", "07"))): b += T(48, 140 + i*76, l, 32) + box(260, 104 + i*76, 190, 56, v, 30)
    b += T(484, 128, "Paid by", 32, INK, True) + "".join(radio(500, 176 + i*60, i == 1, 17) + T(532, 186 + i*60, t, 30) for i, t in enumerate(("Cash", "Card", "Deposit", "Agent"))) + button(484, 420, 250, 62, "Save", size=34) + button(484, 496, 250, 62, "Exit", "#64748b", 34)
    save("data-entry-module", 800, 600, b)
def payslip():
    b = B(0, 0, 800, 600, "#e2e8f0") + R(30, 30, 740, 540, "#ffffff", 8, INK, 4) + R(30, 30, 740, 80, "#1e3a8a", 8, INK, 4) + T(56, 84, "Pay slip", 46, "#ffffff", True) + T(560, 82, "April", 34, "#ffffff")
    b += T(56, 164, "Name: Mary Lee", 34) + T(480, 164, "Staff no: 0834", 34)
    b += table(56, 194, (210, 130), (("Payments", ""), ("Pay", "$3,000"), ("Bonus", "$200")), 62, 30) + table(404, 194, (210, 130), (("Taken off", ""), ("Tax", "$300"), ("Pension", "$150")), 62, 30)
    b += R(56, 420, 688, 100, "#dcfce7", 8, INK, 4) + T(80, 484, "Net pay (3,200 - 450)", 34, INK, True) + T(580, 486, "$2,750", 44, INK, True)
    save("payslip-output", 800, 600, b)
def plan():
    b = B(0, 0, 800, 600, "#a8825c") + R(20, 40, 760, 540, "#fef9c3", 6, INK, 5) + R(300, 14, 200, 56, "#94a3b8", 10, INK, 4) + mid(400, 122, "Test plan: hours worked", 42, INK, True)
    b += table(40, 148, (130, 190, 400), (("Data", "Type", "Expected result"), ("-1", "Abnormal", "Error message"), ("0", "Extreme", "Accepted"), ("40", "Normal", "Accepted"), ("65", "Extreme", "Accepted"), ("140", "Abnormal", "Error message"), ("Ten", "Abnormal", "Error message")), 58, 30)
    save("test-plan", 800, 600, b)
rejected(); structure(); input_test(); sales_report(); booking(); payslip(); plan()
