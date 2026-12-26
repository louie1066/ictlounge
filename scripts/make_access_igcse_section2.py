"""Access Intermediate, Section 2 Numbers, Dates and Yes/No. Run: python3 scripts/make_access_igcse_section2.py
Checked on 26 Dec 2026 against Microsoft support and Microsoft Learn: Format a number or currency field, DecimalPlaces property (no effect when Format is empty or General Number;
it changes what you see, not what is stored), Format a date and time field, Format a Yes/No data type (formats do nothing on a check box)."""
from access_igcse_lib import *

T = {
    "Field Size": "The property that decides which numbers a Number field can store. Long Integer stores whole numbers. Double stores decimals too.",
    "Rounding": "Changing a number to a shorter one that is close to it. 3.2 becomes 3 in a Long Integer field.",
    "Format property": "The setting that decides how a value looks. It does not change the value that is stored.",
    "Decimal Places": "The setting for how many digits you see after the point.",
    "Currency symbol": "The sign for a kind of money, such as $, \u00a3 or \u20ac.",
    "Percent format": "A format that shows 0.15 as 15%.",
    "Custom format": "A format that you type yourself, such as dd-mmm-yy.",
    "Display Control": "The setting that shows a Yes/No field as a check box or as words in a text box.",
}
REM = [
    "Use Long Integer for whole numbers and Double for numbers with decimals.",
    "Set the Format first, then Decimal Places. With no Format, Decimal Places does nothing.",
    "A percentage needs the Field Size Double. Type 15% or 0.15.",
    "Use d, m and y for dates, and h, n and s for times. In a format, n means minutes.",
    "True/False shows only in a text box. A check box shows a tick.",
]
W = Words(T, REM)
PLAIN = {"Daily_Price": {"format": ""}}
FMT = {"path": "Design View > Field Properties > General", "note": "Click the field name first. Its properties are under the list of fields. Save with <kbd>Ctrl</kbd> + <kbd>S</kbd>."}


def b(*tables, **kw):
    return base(*tables, design=True, formats=True, **kw)


def fmt(t, name, value, is_, label, **kw):
    return chk("format", label, f"{name} looks like this now: {{got}}. Change it in Design View, save the table, and look again.", table=t, name=name, value=value, is_=is_, **kw)


def same(t="Instruments"):
    return chk("unchanged", "The values in the table did not change", "The record {got} has a different value now. Click Reset database and change only the format.", table=t)


P_SIZE = picture("integer-or-double", "The weight 3.2 goes into two fields. In a Long Integer field it becomes 3, and the .2 is lost. In a Double field it stays 3.2", [
    text(320, 46, "One weight, two field sizes", 28, bold=True), rect(255, 72, 130, 60, PALE, AC, 3, 10), text(320, 112, "3.2", 30, bold=True), arrow("M285 138L175 196"), arrow("M355 138L465 196"),
    rect(40, 210, 260, 170, "#fee2e2", "#b91c1c", 3, 10), text(170, 248, "Long Integer", 25, bold=True), text(170, 312, "3", 46, bold=True), text(170, 358, "the .2 is lost", 22),
    rect(340, 210, 260, 170, "#dcfce7", "#15803d", 3, 10), text(470, 248, "Double", 25, bold=True), text(470, 312, "3.2", 46, bold=True), text(470, 358, "nothing is lost", 22),
    text(320, 432, "The Field Size decides what is stored.", 24)])
P_FORMAT = picture("stored-and-shown", "The table stores the number 9. With the format Fixed you see 9.00, with Currency you see $9.00, and with a custom format you see \u00a39.00. The stored number is still 9", [
    text(320, 44, "What is stored, and what you see", 27, bold=True), rect(40, 190, 150, 90, PALE, AC, 3, 10), text(115, 228, "Stored", 21), text(115, 264, "9", 32, bold=True),
    *[x for k, (n, v) in enumerate([("Fixed", "9.00"), ("Currency", "$9.00"), ("\u00a3#,##0.00", "\u00a39.00")]) for x in (arrow(f"M196 {235}L292 {120 + k * 115}"), rect(300, 80 + k * 115, 300, 80, "#ffffff", LINE, 3, 10), text(320, 127 + k * 115, n, 22, anchor="start"), text(580, 129 + k * 115, v, 28, anchor="end", bold=True))],
    text(320, 446, "A format changes the look, not the number.", 24)])

# ---------- exam task: Mountain Weather Station ----------
XF = [["ReadingID", "text"], ["Reading_Date", "date"], ["Reading_Time", "date"], ["Temperature", "number", {"size": "Double"}], ["Humidity", "number", {"size": "Double"}], ["Visitors", "number"], ["Takings", "money", {"format": "Currency"}], ["Snow", "yesno"]]
X = [[f"MW{11 + k}", f"2027-01-{4 + k * 2:02d}", t, c, u, v, m, s] for k, (t, c, u, v, m, s) in enumerate([("08:15:00", -3.25, 0.82, 14, 63, True), ("12:30:00", 1.5, 0.64, 41, 184.5, False), ("08:10:00", -6, 0.905, 9, 40.5, True), ("16:45:00", -1.75, 0.77, 22, 99, True), ("09:05:00", 2.4, 0.58, 35, 157.5, False),
     ("13:20:00", 3, 0.51, 57, 256.5, False), ("08:00:00", -4.6, 0.88, 12, 54, True), ("15:55:00", 0.25, 0.7, 28, 126, False), ("10:40:00", -2, 0.795, 19, 85.5, True), ("11:25:00", 4.75, 0.46, 63, 283.5, False)])]
GBP = ["\u00a363.00"]


def lessons():
    return [
        lesson("whole-numbers-and-decimals", "Whole Numbers and Decimals", "Choose the field size that keeps your numbers as they are.",
               W.learn("Two sizes of number", "<p>A Number field has a <strong>Field Size</strong>. It decides what the field can store.</p><!--term--><p>A weight of 3.2 kg does not fit in a Long Integer field. Access keeps 3 and loses the rest.</p><!--term-->", ("Field Size", "Rounding"), image=P_SIZE, access=FMT, rem=1),
               quiz("A field must store 0.75. Which Field Size do you choose?", ["Double", "Long Integer", "Short Text", "AutoNumber"], "Double keeps the part after the point. Long Integer would round it.", 2),
               quiz("Predict: you type 6.8 in a Long Integer field. What does Access store?", ["7", "6", "6.8", "68"], "Access rounds to the nearest whole number.", 0),
               code("Find the mistake: the weights", "<p>Open <strong>Instruments</strong> in Design View. Somebody chose the wrong Field Size for <strong>Weight_kg</strong>, so 3.2 kg became 3.</p>" + ol("Change the Field Size of <strong>Weight_kg</strong> to <strong>Double</strong> and save.", "Go to Datasheet View and type the right weights: <strong>0.5</strong> for HL101, <strong>3.2</strong> for HL102 and <strong>0.4</strong> for HL103."),
                    b(table("Instruments", IF, [[*r[:3], round(r[3]), *r[4:]] for r in I[:3]], change={"Weight_kg": {"size": "Long Integer"}})), "Click the row Weight_kg in Design View. The Field Size is under the list. Save before you type the weights.",
                    [chk("field", "Weight_kg has the Field Size Double", "Weight_kg is not right yet: {got}.", table="Instruments", name="Weight_kg", is_={"type": "number", "size": "Double"})]
                    + [chk("record", f"{i} weighs {w} kg", f"The weight of {i} should be {w}. Now it is: {{got}}.", table="Instruments", find={"InstrumentID": i}, is_={"Weight_kg": w}) for i, w in (("HL101", 0.5), ("HL102", 3.2), ("HL103", 0.4))],
                    ["[Open Instruments in Design View]", "Field Weight_kg: Field Size = Double", "[Save Instruments]", "[Go to Datasheet View]", "Record 1: Weight_kg = 0.5", "Record 2: Weight_kg = 3.2", "Record 3: Weight_kg = 0.4"])),
        lesson("decimal-places-and-currency", "Decimal Places and Currency Symbols", "Show the right number of decimals and the right money sign.",
               W.learn("How a number looks", "<p>The exam may ask for \u201c2 decimal places\u201d or \u201cthe \u00a3 symbol\u201d. You set this in the field properties.</p><!--term--><!--term--><p>For another money sign, type your own format, such as <code>\u00a3#,##0.00</code>.</p><!--term-->",
                       ("Format property", "Decimal Places", "Currency symbol"), image=P_FORMAT, rem=2,
                       after=look(("Format", "1234.5 looks like"), ("General Number", "1234.5"), ("Fixed", "1234.50"), ("Standard", "1,234.50"), ("Currency", "$1,234.50"), ("Euro", "\u20ac1,234.50")),
                       access={"path": "Design View > Field Properties > Format, then Decimal Places", "note": "The format Currency uses the money sign of your computer. On a UK computer it is \u00a3."}),
               quiz("You set Decimal Places to 1, but nothing changes. Why?", ["The Format is empty", "The table has no key", "The field is Currency", "The numbers are too big"], "Decimal Places works only when a Format such as Fixed is chosen.", 3),
               quiz("Which format shows 7.5 as \u20ac7.50?", ["Euro", "Fixed", "Standard", "General Number"], "Euro always uses the \u20ac sign.", 1),
               code("Weights and prices", "<p>Harbour Lane wants every weight with <strong>1 decimal place</strong> and every price in <strong>pounds</strong>.</p>" + ul("<strong>Weight_kg</strong>: Format <strong>Fixed</strong>, Decimal Places <strong>1</strong>.", "<strong>Daily_Price</strong>: type the Format <strong>\u00a3#,##0.00</strong>.", "Save the table."),
                    b(instruments(change=PLAIN)), "No \u00a3 key? Copy the format from the task. Set both properties of Weight_kg.",
                    [fmt("Instruments", "Weight_kg", 3, "3.0", "Weight_kg shows 1 decimal place"), fmt("Instruments", "Daily_Price", 9, "\u00a39.00", "Daily_Price shows the \u00a3 sign and 2 decimal places"), same()],
                    ["[Open Instruments in Design View]", "Field Weight_kg: Format = Fixed, Decimal Places = 1", "Field Daily_Price: Format = \u00a3#,##0.00", "[Save Instruments]"])),
        lesson("percentages", "Percentages", "Store and show percentages, such as a discount of 15%.",
               W.learn("15% is 0.15", "<p>A percentage is a part of 1. Access stores 15% as <strong>0.15</strong>, so the field must hold decimals.</p><!--term--><p>With the Percent format you can type <strong>15%</strong> and Access stores 0.15.</p>", ("Percent format",), rem=3,
                       access={"path": "Design View > Field Properties > Format > Percent", "note": "Set the Field Size to <strong>Double</strong> first. Percent shows 2 decimal places until you change it."}),
               quiz("Find the mistake: a Percent field shows 0% for every record, whatever you type. What is wrong?", ["The Field Size is Long Integer", "The Format is Percent", "The field has no description", "The table has too many records"], "Long Integer rounds 0.15 to 0, so you see 0%.", 1),
               quiz("Which number does Access store for 5%?", ["0.05", "0.5", "5", "500"], "5% is 5 out of 100, which is 0.05.", 2),
               code("Discounts for customers", ul("In <strong>Customers</strong>, set the Format of <strong>Discount</strong> to <strong>Percent</strong> with <strong>0</strong> decimal places. Save.", "In Datasheet View, give Tom Reyes (C02) a discount of <strong>5%</strong>."),
                    b(customers()), "Type 5% with the % sign, or 0.05. If you type 5, Access reads it as 500%.",
                    [fmt("Customers", "Discount", 0.15, "15%", "Discount is a percentage with no decimals"), chk("record", "Tom Reyes has a discount of 5%", "Tom should have 5%. Now he has: {got}.", table="Customers", find={"CustomerID": "C02"}, is_={"Discount": 0.05}),
                     chk("unchanged", "The other customers did not change", "The record of {got} has a different value now.", table="Customers", except_=[{"CustomerID": "C02"}])],
                    ["[Open Customers in Design View]", "Field Discount: Format = Percent, Decimal Places = 0", "[Save Customers]", "[Go to Datasheet View]", "Record 2: Discount = 5%"])),
        lesson("dates-and-times", "Dates and Times", "Show a date as 08-Jan-27 and a time as 09:30:00.",
               W.learn("Letters for dates and times", "<p>Access has ready formats such as <strong>Medium Date</strong> and <strong>Short Time</strong>. For any other look, use letters.</p><!--term-->", ("Custom format",), rem=4,
                       after=look(("You type", "You see"), ("dd-mmm-yy", "08-Jan-27"), ("dd/mm/yyyy", "08/01/2027"), ("dddd d mmmm", "Friday 8 January"), ("hh:nn", "09:30"), ("hh:nn:ss", "09:30:00")) + "<p>The exam may write minutes as <strong>mm</strong>, as in hh:mm:ss. Access understands this when mm comes straight after hh.</p>",
                       access={"path": "Design View > Field Properties > Format", "note": "Access may add a sign such as \\ to your format. That is fine."}),
               quiz("Which format shows 5 March 2027 as 05-Mar-27?", ["dd-mmm-yy", "d-m-yy", "dd-mm-yyyy", "mmm-dd-yy"], "dd is 05, mmm is Mar and yy is 27.", 0),
               quiz("What does nn mean in hh:nn?", ["Minutes", "The month", "The night", "The number"], "Access uses n for minutes, because m is already the month.", 3),
               code("Tidy the hires", "<p>In the table <strong>Hires</strong>:</p>" + ul("show <strong>Hire_Date</strong> as <strong>dd-mmm-yy</strong>;", "show <strong>Collect_Time</strong> with hours and minutes only, such as 09:30.") + "<p>Save the table and look at it in Datasheet View.</p>",
                    b(hires()), "For the time, choose Short Time or type hh:nn.",
                    [fmt("Hires", "Hire_Date", "2027-01-08", "08-Jan-27", "Hire_Date looks like 08-Jan-27"), fmt("Hires", "Collect_Time", "09:30:00", "09:30", "Collect_Time looks like 09:30"), same("Hires")],
                    ["[Open Hires in Design View]", "Field Hire_Date: Format = dd-mmm-yy", "Field Collect_Time: Format = Short Time", "[Save Hires]"])),
        lesson("yes-no-true-false-check-box", "Yes/No, True/False or a Check Box", "Choose how a Boolean field looks.",
               W.learn("One value, three looks", "<p>A Yes/No field stores only two values. You choose how they look: a <strong>check box</strong>, <strong>Yes/No</strong> or <strong>True/False</strong>.</p><!--term--><p>The Format does nothing while the field is a check box. For words, choose <strong>Text Box</strong> first.</p>", ("Display Control",), rem=5,
                       access={"path": "Design View > Field Properties > Lookup > Display Control", "note": "Choose <strong>Text Box</strong>, then go to the tab <strong>General</strong> and set the Format. For a tick, keep <strong>Check Box</strong>."}),
               quiz("A task says: display Boolean fields as a check box. What do you do?", ["Keep Display Control as Check Box", "Set the Format to True/False", "Change the type to Short Text", "Type a tick in each record"], "Check Box is the normal setting of a Yes/No field.", 2),
               fill("Complete the sentences.", ["For words, set", "Display Control to", "[[Text Box]]. Then set", "the Format to", "[[True/False]]."], ["Check Box", "Currency"], "Both settings are needed to see True and False."),
               code("True or False?", "<p>In <strong>Hires</strong>, show the field <strong>Returned</strong> as the words <strong>True</strong> and <strong>False</strong>. Save the table.</p>", b(hires()), "Change two settings: Display Control and Format.",
                    [fmt("Hires", "Returned", True, "True", "Returned shows True or False in a text box", control="text"), same("Hires")],
                    ["[Open Hires in Design View]", "Field Returned: Display Control = Text Box, Format = True/False", "[Save Hires]"])),
        lesson("mountain-weather-station", "Quiz and Exam Task: Mountain Weather Station", "Answer the section quiz, then set the formats of a whole table.",
               quiz("A price is stored as 12. The format is Fixed with 2 decimal places. What do you see?", ["12.00", "$12.00", "12", "1200"], "Fixed shows decimals, but no money sign.", 1),
               quiz("Does a format change the number that is stored?", ["No, only how it looks", "Yes, it rounds the number", "Yes, but only for money", "Yes, when you save"], "The Field Size changes what is stored. The Format changes what you see.", 0),
               quiz("Which setting must be Text Box before you can see True and False?", ["Display Control", "Field Size", "Decimal Places", "Default Value"], "A check box shows a tick, not words.", 2),
               W.learn("Exam tip", "<p><strong>Exam tip:</strong> formats are easy marks, because the task tells you exactly what to show. Tick off each field as you do it.</p><p>Take a screenshot of <strong>Design View</strong> with the field properties, or of the finished table if the task asks for it.</p>"),
               code("Exam task: Mountain Weather Station", "<p>A weather station on a mountain also has a small cafe. In the table <strong>Readings</strong>:</p>" + ol("Show <strong>Reading_Date</strong> as <strong>dd-mmm-yy</strong> and <strong>Reading_Time</strong> as <strong>hh:mm:ss</strong>.", "Show <strong>Temperature</strong> with <strong>1</strong> decimal place.", "Show <strong>Humidity</strong> as a percentage with <strong>1</strong> decimal place.",
                    "Show <strong>Takings</strong> in <strong>pounds (\u00a3)</strong> with <strong>2</strong> decimal places.", "Show <strong>Snow</strong> as <strong>True/False</strong> in a text box.", "Save the table."),
                    base(table("Readings", XF, X), design=True, formats=True) | {"file": "mountain-weather"}, "For pounds, type the format \u00a3#,##0.00.",
                    [fmt("Readings", "Reading_Date", "2027-01-04", "04-Jan-27", "Reading_Date looks like 04-Jan-27"), fmt("Readings", "Reading_Time", "08:15:00", "08:15:00", "Reading_Time looks like 08:15:00"), fmt("Readings", "Temperature", -6, "-6.0", "Temperature has 1 decimal place"),
                     fmt("Readings", "Humidity", 0.82, "82.0%", "Humidity is a percentage with 1 decimal place"), fmt("Readings", "Takings", 63, GBP, "Takings shows \u00a3 and 2 decimal places"), fmt("Readings", "Snow", False, "False", "Snow shows True or False", control="text"), same("Readings")],
                    ["[Open Readings in Design View]", "Field Reading_Date: Format = dd-mmm-yy", "Field Reading_Time: Format = hh:mm:ss", "Field Temperature: Format = Fixed, Decimal Places = 1", "Field Humidity: Format = Percent, Decimal Places = 1", "Field Takings: Format = \u00a3#,##0.00", "Field Snow: Display Control = Text Box, Format = True/False", "[Save Readings]"])),
    ]


N = [
    ("whole-numbers-and-decimals", "Whole numbers and decimals", "The Field Size of a Number field decides what it can store. Choose it before you type the data.", ["Field Size", "Rounding"],
     ["Open the table in Design View.", "Click the field.", "Choose <strong>Long Integer</strong> for whole numbers, or <strong>Double</strong> for decimals.", "Save the table."], [("A weight field with the size Long Integer", "3.2 becomes 3. The part after the point is lost, and a format cannot bring it back.", "A weight field with the size Double")], P_SIZE),
    ("decimal-places-and-currency", "Decimal places and currency symbols", "The Format property changes how a number looks. The number in the table stays the same.", ["Format property", "Decimal Places", "Currency symbol"],
     ["Click the field in Design View.", "Choose a Format, such as Fixed or Currency.", "Set Decimal Places.", "For another money sign, type a format such as <code>\u00a3#,##0.00</code>."], [("Decimal Places set to 1, with an empty Format", "Nothing changes, because Decimal Places needs a Format.", "Format Fixed and Decimal Places 1")], P_FORMAT),
    ("percentages", "Percentages", "Access stores 15% as 0.15. The Percent format shows it as 15%.", ["Percent format"], ["Set the Field Size to Double.", "Set the Format to Percent.", "Set Decimal Places.", "Type the values with a % sign, such as 15%."],
     [("Typing 15 in a Percent field", "Access may read it as 1500%.", "Typing 15% or 0.15"), ("A Percent field with the size Long Integer", "0.15 is rounded to 0, so you see 0%.", "The size Double")], None),
    ("dates-and-times", "Dates and times", "Use a ready format, or type letters for the look that the task asks for.", ["Custom format"], ["Click the date field in Design View.", "Choose a format from the list, or type your own.", "Use dd, mmm and yy for a date such as 08-Jan-27.", "Use hh:nn:ss for a time such as 09:30:00."],
     [("The format dd-mm-yy for 08-Jan-27", "mm shows the month as a number.", "The format dd-mmm-yy")], None),
    ("yes-no-true-false-check-box", "Yes/No, True/False or a check box", "A Boolean field stores two values. You choose a tick or words.", ["Display Control"], ["Click the Yes/No field in Design View.", "On the tab Lookup, choose Check Box or Text Box.", "For a text box, set the Format on the tab General to Yes/No or True/False."],
     [("The Format True/False with a check box", "The check box still shows only a tick.", "Display Control set to Text Box, and then the Format")], None),
]
if __name__ == "__main__":
    write(2, "Numbers, Dates and Yes/No", "Notes for Access for IGCSE ICT Section 2: field sizes, decimal places, currency symbols, percentages, date and time formats, and Yes/No displays.", W, lessons(), N)
