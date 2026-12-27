"""Draws the Stage 3a Development lesson's own pictures (our own artwork, no brand names or logos).
Run: python3 scripts/life_cycle_development_diagrams.py"""
from unit_7_drawings import *
save = saver("development")

def payroll():
    b = B(0, 0, 800, 600, "#dbeafe") + window(20, 20, 760, 560, "Payroll system", "#047857")
    for i, t in enumerate(("Home", "Staff", "Leave", "Salary", "Reports")): b += button(36, 96 + i*92, 190, 76, t, "#047857" if t != "Salary" else "#b91c1c", 32)
    b += T(254, 132, "Month", 32) + drop(440, 96, 310, 56, "January", 30) + T(254, 204, "Employee", 32) + drop(440, 168, 310, 56, "Mary Lee", 30)
    b += P("M254 254 H750", s=LINE, sw=4) + "".join(T(254, 308 + i*56, l, 32) + box(500, 272 + i*56, 250, 46, v, 30) for i, (l, v) in enumerate((("Basic pay", "$3,000"), ("Bonus", "$200"), ("Tax", "$300"))))
    b += button(440, 476, 310, 76, "Calculate pay", "#047857", 34)
    save("payroll-program", 800, 600, b)
def staff_table():
    rows = (("ID", "First name", "Last name", "Job", "Pay"), ("2", "Robert", "Nelson", "Sales", "$2,900"), ("4", "Bruce", "Young", "IT", "$3,400"), ("5", "Kim", "Lambert", "IT", "$3,300"), ("8", "Leslie", "Johnson", "Office", "$2,700"), ("9", "Phil", "Forest", "Manager", "$4,100"), ("11", "Terri", "Lee", "Sales", "$2,800"), ("12", "Ann", "Bennet", "Office", "$2,600"))
    b = B(0, 0, 800, 600, "#dbeafe") + window(10, 20, 780, 560, "Staff table") + table(24, 96, (70, 196, 186, 156, 144), rows, 58, 29, marked=tuple((4, c) for c in range(5)))
    save("employee-table", 800, 600, b)
def system_table():   # fields, records, data types and field properties
    heads = ("Patient ID", "Name", "D.o.B", "Gender", "Doctor")
    rows = (heads, ("258", "Rachel", "8-Feb-1987", "Female", "Dr Khan"), ("210", "Frank", "29-Apr-1983", "Male", "Dr Silva"), ("198", "Lisa", "18-Dec-1979", "Female", "Dr Silva"), ("134", "Jeff", "4-Jul-1993", "Male", "Dr Khan"))
    xs, ws = 160, (170, 130, 190, 130, 150)
    b = B(0, 0, 1000, 760, "#ffffff") + T(20, 50, "A system table", 36, INK, True) + table(xs, 120, ws, rows, 48, 26)
    b += R(xs + 300, 116, 190, 248, "none", 4, "#dc2626", 7) + tag(xs + 395, 60, 140, ("Field",), 30, "#fee2e2") + P(f"M{xs + 395} 86 V112", s="#dc2626", sw=6)
    b += R(xs - 4, 216, 778, 48, "none", 4, BLUE_D, 7) + tag(76, 240, 130, ("Record",), 30, "#dbeafe") + P(f"M142 240 H{xs - 4}", s=BLUE_D, sw=6)
    fields = heads
    def panel(x, title, sub, values):
        out = T(x, 424, title, 36, INK, True) + T(x, 462, sub, 26)
        for i, (f, v) in enumerate(zip(fields, values)):
            y = 482 + i*52; out += R(x, y, 170, 52, "#1e3a8a", 0, "#ffffff", 2) + T(x + 12, y + 35, f, 27, "#ffffff", True) + R(x + 170, y, 290, 52, "#dcfce7", 0, INK, 2) + T(x + 182, y + 35, v, 27)
        return out
    b += panel(20, "Data types", "What kind of data?", ("Number", "Text", "Date", "Text", "Text"))
    b += panel(520, "Field properties", "Format, length and so on", ("Whole number", "30 characters", "dd-mmm-yyyy", "6 characters", "30 characters"))
    save("file-structure", 1000, 760, b)
def relations():   # three linked tables: also used by the documentation lesson
    def t(x, y, title, fields, keys):
        return R(x, y, 232, 58 + len(fields)*46 + 10, "#ffffff", 6, INK, 4) + R(x, y, 232, 56, "#475569", 6, INK, 4) + mid(x + 116, y + 39, title, 31, "#ffffff", True) + "".join(T(x + 14, y + 94 + i*46, f, 29, INK, i in keys) for i, f in enumerate(fields))
    b = B(0, 0, 800, 600, "#e5e7eb")
    b += t(16, 30, "Customers", ("CustomerID", "Name", "Address", "City", "Phone"), (0,)) + t(284, 120, "Orders", ("OrderID", "CustomerID", "Date", "Ship name", "Freight"), (0,)) + t(552, 230, "Order details", ("OrderID", "ProductID", "Price", "Quantity"), (0, 1))
    b += P("M248 114 H266 V256 H284 M516 210 H534 V314 H552", s=INK, sw=6) + T(250, 100, "1", 32, INK, True) + T(256, 298, "∞", 40, INK, True) + T(518, 196, "1", 32, INK, True) + T(522, 356, "∞", 40, INK, True)
    save("linked-tables", 800, 600, b)
def rule():
    b = B(0, 0, 800, 600, "#dbeafe") + window(20, 20, 760, 560, "Table design") + table(44, 100, (360, 352), (("Field name", "Data type"), ("First name", "Text"), ("Gender", "Text")), 60, 34)
    b += R(36, 300, 728, 260, "#f8fafc", 8, INK, 4) + T(58, 350, "Field properties", 34, INK, True)
    for i, (l, v) in enumerate((("Field size", "1"), ("Validation rule", '"F" Or "M"'), ("Error message", 'Please enter "F" or "M"'))): b += T(58, 410 + i*62, l, 32) + box(330, 374 + i*62, 416, 52, v, 30)
    b += R(318, 428, 440, 126, "none", 40, "#dc2626", 8)
    save("validation-rule", 800, 600, b)
def rejected():
    b = B(0, 0, 800, 600, "#f8fafc") + table(60, 40, (340, 340), (("First name", "Gender"), ("Sam", "G")), 70, 38, marked=((1, 1),))
    b += window(90, 220, 620, 340, "Student form") + warning(170, 372) + T(250, 366, "Please enter either", 40, INK, True) + T(250, 418, '"F" or "M"', 40, INK, True) + button(300, 464, 200, 68, "OK", size=36)
    save("invalid-entry-rejected", 800, 600, b)
def form():
    b = B(0, 0, 800, 600, "#e2e8f0") + R(80, 16, 640, 568, "#ffffff", 8, INK, 5) + T(110, 70, "Trip request form", 44, INK, True) + T(110, 112, "Fill in the form, then press Send.", 28)
    for i, l in enumerate(("Name", "Email", "Phone")): b += T(110, 172 + i*76, l, 32) + box(260, 138 + i*76, 430, 52)
    b += T(110, 406, "Who is going?", 32, INK, True) + radio(132, 446, True) + T(166, 458, "A school", 30) + radio(392, 446) + T(426, 458, "A club", 30)
    b += button(110, 490, 220, 70, "Send", size=36) + button(360, 490, 220, 70, "Clear", "#64748b", 36)
    save("data-entry-form", 800, 600, b)
def control(name_, question, body):   # one form control, 800 x 300
    save(name_, 800, 300, B(0, 0, 800, 300, "#f8fafc") + R(12, 12, 776, 276, "#ffffff", 10, INK, 4) + T(44, 84, question, 38, "#b91c1c", True) + body)
payroll(); staff_table(); system_table(); relations(); rule(); rejected(); form()
control("control-text-box", "Enter your name in the box below:", box(44, 130, 700, 96, "Entering here|", 46))
control("control-option-buttons", "Choose your gender below:", radio(80, 180, True, 30) + T(130, 196, "Male", 46) + radio(400, 180, False, 30) + T(450, 196, "Female", 46))
control("control-check-boxes", "Choose your work benefits:", check(44, 134, True, 56) + T(118, 176, "Insurance", 40) + check(44, 214, True, 56) + T(118, 256, "Healthcare", 40) + check(420, 134, False, 56) + T(494, 176, "Company car", 40))
save("control-combo-box", 800, 440, B(0, 0, 800, 440, "#f8fafc") + R(12, 12, 776, 416, "#ffffff", 10, INK, 4) + T(44, 84, "Choose your work benefits:", 38, "#b91c1c", True) + drop(44, 116, 600, 72, "Healthcare", 40) + "".join(R(44, 188 + i*70, 600, 70, BLUE_D if i == 1 else "#ffffff", 0, "#64748b", 3) + T(62, 236 + i*70, t, 40, "#ffffff" if i == 1 else INK) for i, t in enumerate(("Insurance", "Healthcare", "Company car"))))
save("control-command-buttons", 800, 240, B(0, 0, 800, 240, "#f8fafc") + button(40, 60, 220, 120, "Save", size=50) + button(290, 60, 220, 120, "Close", size=50) + button(540, 60, 220, 120, "Open", size=50))
def design_report():
    b = B(0, 0, 800, 600, "#dbeafe") + window(20, 16, 760, 568, "Report design")
    def band(y, t): return B(24, y, 752, 42, "#cbd5e1") + T(44, y + 30, t, 27, INK, True)
    b += band(78, "Report header") + T(50, 164, "Employees report", 40, INK, True)
    b += band(186, "Page header") + "".join(box(40 + i*184, 238, 170, 48, t, 27) for i, t in enumerate(("First name", "Last name", "Gender", "Birth date")))
    b += band(298, "Detail") + "".join(box(40 + i*184, 350, 170, 48, t, 27) for i, t in enumerate(("FirstName", "LastName", "Gender", "BirthDate")))
    b += band(410, "Page footer") + box(40, 458, 300, 42, "=Now()", 26) + band(510, "Report footer: count the employees") + T(50, 572, "Total employees:", 26) + box(330, 552, 260, 28, "=Count([ID])", 22)
    save("report-design", 800, 600, b)
def paper_bill():
    b = B(0, 0, 800, 600, "#a8825c") + R(130, 20, 540, 560, "#ffffff", 4, INK, 5) + T(170, 84, "Phone bill", 50, BLUE_D, True) + T(170, 130, "Sky Phones · April", 30) + P("M170 152 H630", s=INK, sw=4)
    b += table(170, 176, (300, 160), (("What you used", "Cost"), ("Monthly plan", "$20.00"), ("Extra calls", "$4.50"), ("Extra data", "$5.00")), 56, 30)
    b += R(170, 424, 460, 78, "#fef08a", 6, INK, 4) + T(190, 476, "Total to pay", 38, INK, True) + T(474, 476, "$29.50", 38, INK, True) + T(170, 548, "Please pay by 30 April", 30)
    save("printed-phone-bill", 800, 600, b)
def online_bill():
    b = B(0, 0, 800, 600, "#e2e8f0") + window(20, 20, 760, 560, "My phone account", "#6d28d9") + T(56, 138, "Welcome back!", 46, INK, True)
    for i, t in enumerate(("My bills", "My plan", "Help")): b += button(56 + i*232, 166, 216, 64, t, "#6d28d9" if i == 0 else "#64748b", 32)
    b += R(56, 260, 330, 290, "#f5f3ff", 10, INK, 3) + T(76, 314, "Latest bill", 34, INK, True) + T(76, 396, "$29.50", 62, "#6d28d9", True) + button(76, 450, 290, 70, "View my bill", "#b91c1c", 34)
    b += R(414, 260, 330, 290, "#f5f3ff", 10, INK, 3) + T(434, 314, "Used so far", 34, INK, True) + "".join(T(434, 374 + i*76, t, 30) + bar(434, 388 + i*76, 290, 24, d, "#6d28d9") for i, (t, d) in enumerate((("Calls", .4), ("Data", .7))))
    save("online-phone-bill", 800, 600, b)
design_report(); paper_bill(); online_bill()
