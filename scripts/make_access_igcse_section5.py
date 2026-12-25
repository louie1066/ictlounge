"""Access Intermediate, Section 5 Calculated Fields. Run: python3 scripts/make_access_igcse_section5.py
Checked on 26 Dec 2026 against Microsoft support: Learn to build an expression (a calculated field goes in a blank cell of the Field row, as Name: [Field]*[Field], with no equal sign), Examples of expressions,
Format a number or currency field. Store, calculate and compare Date/Time data: a date is a number of days."""
from access_igcse_lib import *

T = {
    "Calculated field": "A field whose values Access works out from other fields each time the query runs.",
    "Run time": "The time when the query or report runs. Values worked out at run time are not stored in a table.",
    "Expression": "A calculation that Access can read, such as [Days]*[Daily_Price].",
    "Operator": "A sign in a calculation: + adds, - subtracts, * multiplies and / divides.",
    "Order of operations": "Access does * and / before + and -. Round brackets come first.",
    "Property Sheet": "The panel where you set how a field looks, such as its Format.",
}
REM = [
    "A calculated field is made in a query. Its values are always up to date.",
    "Type the exact name, a colon and then the calculation. Put each field name in square brackets.",
    "Put round brackets around the part that must come first.",
    "For 15% off, multiply by 0.85. For 5% more, multiply by 1.05.",
    "Set the Format in the Property Sheet. You can sort and search a calculated field like any other field.",
]
W = Words(T, REM)
CALC = {"path": "Create > Query Design", "note": "Click the next empty box in the row <strong>Field</strong> and type. For more room, press <kbd>Shift</kbd> + <kbd>F2</kbd>."}


def b(*tables, **kw):
    names = [t["name"] for t in tables]
    return base(*tables, query=True, calc=True, **({"relate": True, "relations": [x for x in LINKS if x[0] in names and x[2] in names]} if len(tables) > 1 else {}), **{"open": "", **kw})


def saved(n):
    return chk("query_saved", f"The query is saved as {n}", "The query is {got}. Save it with the name in the task.", name=n)


def calc(q, f, same, label=None):
    return chk("query_calc", label or f"{f} has the right name and the right calculation", "I found: {got}. The name must be exactly " + f + ".", name=q, field=f, same=same)


def fmt(q, f, value, is_, label):
    return chk("query_format", label, f"{f} looks like this now: {{got}}. Use the Property Sheet.", name=q, field=f, value=value, is_=is_)


def fields(q, *f):
    return chk("query_fields", "The result shows the right fields in the right order", "The result shows: {got}.", name=q, is_=list(f), order=True)


P_CALC = picture("a-field-that-access-works-out", "Hire H305 has Days 21 and the cello has the price 9.00. The query multiplies them and shows Total_Cost 189.00. The answer is not stored in a table", [
    text(320, 40, "Days \u00d7 Daily_Price = Total_Cost", 27, bold=True), *grid(24, 76, [110, 90], [["HireID", "Days"], ["H305", "21"]], 40, 21, {(1, 1): "#fff1b8"}, (1,)), text(124, 184, "table Hires", 19), *grid(396, 76, [110, 110], [["ID", "Price"], ["HL102", "9.00"]], 40, 21, {(1, 1): "#fff1b8"}, (1,)), text(506, 184, "table Instruments", 19),
    arrow("M150 204L236 258"), arrow("M490 204L404 258"), rect(130, 270, 380, 40, AC, AC, 2), text(320, 298, "Total_Cost: [Days]*[Daily_Price]", 22, fill="#ffffff", bold=True), *grid(130, 310, [90, 80, 90, 120], [["HireID", "Days", "Price", "Total_Cost"], ["H305", "21", "9.00", "189.00"]], 40, 20, {(1, 3): "#dcfce7"}, (1, 2, 3)), text(320, 434, "The query works it out each time it runs.", 23)])
P_PARTS = picture("parts-of-a-calculated-field", "Total_Cost: [Days]*[Daily_Price] has four parts: the name, a colon, field names in square brackets and an operator", [
    text(320, 44, "Four parts, no = sign", 28, bold=True), rect(24, 150, 592, 70, PALE, AC, 3, 10), text(320, 196, "Total_Cost : [Days] * [Daily_Price]", 30, bold=True, mono=True),
    *[x for a, t1, t2 in ((120, "the exact", "name"), (252, "a", "colon"), (386, "an", "operator"), (510, "a field in", "square brackets")) for x in (text(a, 290, t1, 21), text(a, 318, t2, 21, bold=True))], arrow("M120 266V230"), arrow("M235 266V230"), arrow("M377 266V230"), arrow("M500 266V230"), text(320, 410, "* means multiply. / means divide.", 24)])

# ---------- exam task: Rainbow Paint Workshop ----------
PF = [["PaintID", "text"], ["Colour", "text"], ["Finish", "text"], ["Litre_Price", "money"], ["Trade", "yesno"]]
PR = [["RP1", "Sky blue", "Matt", 6.5, False], ["RP2", "Fire red", "Gloss", 9.2, True], ["RP3", "Moss green", "Matt", 7.4, False], ["RP4", "Snow white", "Gloss", 5.8, True], ["RP5", "Coal black", "Satin", 8.1, True]]
OF = [["OrderID", "text"], ["PaintID", "text"], ["Client", "text"], ["Litres", "number"], ["Tins", "number"], ["Order_Date", "date"]]
OR = [["PO21", "RP2", "Hill School", 5, 4, "2027-03-02"], ["PO22", "RP1", "Blue Door Cafe", 2, 6, "2027-03-03"], ["PO23", "RP4", "Hill School", 10, 3, "2027-03-05"], ["PO24", "RP5", "Boat Club", 5, 2, "2027-03-08"], ["PO25", "RP2", "Toy Museum", 1, 9, "2027-03-09"], ["PO26", "RP4", "Boat Club", 10, 7, "2027-03-11"], ["PO27", "RP3", "Toy Museum", 2, 5, "2027-03-12"], ["PO28", "RP5", "Blue Door Cafe", 1, 3, "2027-03-15"]]
PAINT = [table("Paints", PF, PR), table("Orders", OF, OR)]


def lessons():
    hire = [customers(), hires(), instruments()]
    return [
        lesson("what-a-calculated-field-is", "What a Calculated Field Is", "See how a query works out new values from other fields.",
               W.learn("A field that is not in any table", "<p>How much does each hire cost? No table has the answer, but Access can work it out.</p><!--term--><p>The exam says \u201ccalculated at <strong>run time</strong>\u201d.</p><!--term-->", ("Calculated field", "Run time"), image=P_CALC, rem=1),
               quiz("Why should you not type the total cost in the table Hires?", ["It would be wrong after a price change", "Tables cannot hold money", "Access deletes typed numbers", "A table has room for one number only"], "A calculated field is worked out again each time, so it is always right.", 1),
               quiz("Where do you make a calculated field?", ["In the design grid of a query", "In the Navigation Pane", "In the Relationships window", "In the import wizard"], "It gets its own column in the row Field.", 0),
               quiz("Predict: H302 is a trumpet for 3 days, and the price is 6.00 a day. What does Days times Daily_Price give?", ["18.00", "9.00", "2.00", "63.00"], "3 \u00d7 6.00 is 18.00.", 2)),
        lesson("name-it-exactly", "Name It Exactly", "Type a calculated field with the right name, a colon and square brackets.",
               W.learn("Name, colon, calculation", "<p>Type the field in the row <strong>Field</strong> of an empty column.</p><!--term--><p>The task gives the name. Copy it letter for letter, with its capitals and its underscore.</p>", ("Expression",), image=P_PARTS, access=CALC, rem=2,
                       after="<p>On this page, open the list in an empty Field box and choose <strong>Type a calculation\u2026</strong>. In Access you type straight in the box.</p><p>Did you make a spelling mistake in a field name? Access asks you to <strong>Enter Parameter Value</strong>. Click Cancel and correct the name.</p>"),
               quiz("Find the mistake: Total_Cost = [Days]*[Daily_Price]", ["It needs a colon, not an equals sign", "The brackets must be round", "The name must be last", "The star must be an x"], "In a query it is Name: calculation, with no = sign.", 3),
               quiz("You run the query and Access asks for a value of Day. What is wrong?", ["A field name is not spelled right", "The table is empty", "The query has no sort", "The answer is too big"], "Access does not know a field called Day. The field is Days.", 1),
               code("The cost of each hire", "<p>Make a query on <strong>Hires</strong> and <strong>Instruments</strong> with the fields <strong>HireID</strong>, <strong>InstrumentName</strong>, <strong>Days</strong> and <strong>Daily_Price</strong>. Add a new field called <strong>Total_Cost</strong>, calculated at run time. It multiplies <strong>Days</strong> by <strong>Daily_Price</strong>. Save the query as <strong>Hire costs</strong>.</p>", b(hires(), instruments()), "Total_Cost: [Days]*[Daily_Price]",
                    [fields("Hire costs", "HireID", "InstrumentName", "Days", "Daily_Price", "Total_Cost"), calc("Hire costs", "Total_Cost", "[Days]*[Daily_Price]"), saved("Hire costs")],
                    ["[Create a query in Design View]", "[Add table Hires]", "[Add table Instruments]", "[Add field HireID from Hires]", "[Add field InstrumentName from Instruments]", "[Add field Days from Hires]", "[Add field Daily_Price from Instruments]", "[Add calculated field Total_Cost: [Days]*[Daily_Price]]", "[Run]", "[Save Query1 as Hire costs]"])),
        lesson("add-subtract-divide-and-brackets", "Add, Subtract, Divide and Brackets", "Use the four operators, and brackets when one part must come first.",
               W.learn("Which part comes first?", "<p>You know the signs from maths.</p><!--term--><p>Harbour Lane adds a cleaning fee of 2.00 to every hire: <strong>[Days]*[Daily_Price]+2</strong>. Access multiplies first and then adds 2.</p><!--term-->", ("Operator", "Order of operations"), rem=3,
                       after=look(("Calculation", "With Days 3 and price 6"), ("[Days]*[Daily_Price]+2", "20"), ("[Days]*([Daily_Price]+2)", "24"), ("[Daily_Price]/2", "3")) + "<p>You can also take one date from another. <strong>[Due_Date]-[Hire_Date]</strong> gives the number of days between them.</p>"),
               quiz("Price is 10 and Fee is 5. Four people share both. Which one is right?", ["([Price]+[Fee])/4", "[Price]+[Fee]/4", "[Price]/4+[Fee]", "[Price]+([Fee]/4)"], "Add first, so the brackets go around the plus.", 2),
               quiz("Predict: [Days]+1*2 when Days is 4", ["6", "10", "8", "7"], "1*2 comes first, which is 2. Then 4+2 is 6.", 0),
               code("Two new prices", "<p>Make a query on <strong>Instruments</strong> with <strong>InstrumentName</strong> and <strong>Daily_Price</strong>. Add two calculated fields:</p>" + ul("<strong>Week_Price</strong>: seven days, minus 5.00;", "<strong>Half_Day</strong>: 1.00 is added to the daily price, and then the answer is divided by 2.") + "<p>Save the query as <strong>Other prices</strong>.</p>", b(instruments()), "Week_Price needs no brackets. Half_Day needs brackets around the plus.",
                    [calc("Other prices", "Week_Price", "[Daily_Price]*7-5"), calc("Other prices", "Half_Day", "([Daily_Price]+1)/2"), fields("Other prices", "InstrumentName", "Daily_Price", "Week_Price", "Half_Day"), saved("Other prices")],
                    ["[Create a query in Design View]", "[Add table Instruments]", "[Add field InstrumentName]", "[Add field Daily_Price]", "[Add calculated field Week_Price: [Daily_Price]*7-5]", "[Add calculated field Half_Day: ([Daily_Price]+1)/2]", "[Run]", "[Save Query1 as Other prices]"])),
        lesson("percentages-off-and-more", "Percentages: 15% Off, 5% More", "Turn a percentage in the task into a number that Access can use.",
               W.learn("From % to a number", "<p>Access does not read % in a calculation. Write the percentage as a decimal: 15% is 0.15.</p>" + look(("The task says", "Multiply by", "Why"), ("15% of the price", "0.15", "15 out of 100"), ("15% off", "0.85", "1 - 0.15"), ("5% more", "1.05", "1 + 0.05")), rem=4,
                       after="<p>Is the percentage in a field, such as Discount? Then use <strong>[Daily_Price]*(1-[Discount])</strong>.</p>"),
               quiz("A price goes up by 20%. What do you multiply by?", ["1.2", "0.2", "0.8", "20"], "The old price is 1, and 20% more is 0.2.", 3),
               quiz("A price is reduced by 30%. What do you multiply by?", ["0.7", "0.3", "1.3", "30"], "1 - 0.3 is 0.7. You still pay 70%.", 1),
               quiz("Find the mistake: Sale_Price: [Price]*0.1 for 10% off", ["It gives the discount, not the new price", "It needs a % sign", "It adds 10%", "It must be divided by 10"], "[Price]*0.1 is only the 10%. The new price is [Price]*0.9.", 2),
               code("Prices for members", "<p>Members pay less. Make a query on all three tables with <strong>Last_Name</strong>, <strong>InstrumentName</strong>, <strong>Days</strong>, <strong>Daily_Price</strong> and <strong>Discount</strong>. Add:</p>" + ul("<strong>Member_Price</strong>: Daily_Price with the discount of the customer taken off;", "<strong>New_Price</strong>: Daily_Price with 5% added.") + "<p>Save the query as <strong>Member prices</strong>.</p>", b(*hire), "Member_Price: [Daily_Price]*(1-[Discount])",
                    [calc("Member prices", "Member_Price", "[Daily_Price]*(1-[Discount])"), calc("Member prices", "New_Price", "[Daily_Price]*1.05"), fields("Member prices", "Last_Name", "InstrumentName", "Days", "Daily_Price", "Discount", "Member_Price", "New_Price"), saved("Member prices")],
                    ["[Create a query in Design View]", "[Add table Customers]", "[Add table Hires]", "[Add table Instruments]", "[Add field Last_Name from Customers]", "[Add field InstrumentName from Instruments]", "[Add field Days from Hires]", "[Add field Daily_Price from Instruments]", "[Add field Discount from Customers]", "[Add calculated field Member_Price: [Daily_Price]*(1-[Discount])]", "[Add calculated field New_Price: [Daily_Price]*1.05]", "[Run]", "[Save Query1 as Member prices]"])),
        lesson("format-search-and-sort-the-answer", "Format, Search and Sort the Answer", "Show the answer as money, find the biggest answers and sort them.",
               W.learn("Make the answer look right", "<p>An answer can have too many decimals, such as 4.4625. Set its Format, as you did for a field in a table.</p><!--term--><p>You can also type criteria such as <strong>>50</strong> under a calculated field, and sort it.</p>".replace("<strong>>50", "<strong>&gt;50"), ("Property Sheet",), rem=5,
                       access={"path": "Query Design > Property Sheet", "note": "Click the calculated field in the grid first. Then set <strong>Format</strong>, and <strong>Decimal Places</strong> if you need it."}),
               quiz("Total_Cost must show \u00a3 and 2 decimal places. Where do you set this?", ["In the Property Sheet of the field", "In the calculation, with a \u00a3 sign", "In the row Criteria", "In the name of the field"], "A \u00a3 sign in the calculation gives an error.", 0),
               quiz("Which criteria find the hires that cost 50 or more?", [">=50 under Total_Cost", ">=50 under Days", ">50 under Daily_Price", "=50 under HireID"], "The rule belongs under the calculated field.", 3),
               code("The biggest bills", "<p>Open the query <strong>Hire costs</strong> in Design View. Change it, so that it:</p>" + ul("shows only the hires with a <strong>Total_Cost</strong> of <strong>50 or more</strong>;", "sorts them by <strong>Total_Cost</strong>, biggest first;", "shows <strong>Total_Cost</strong> in the format <strong>Currency</strong> with <strong>2</strong> decimal places.") + "<p>Save the query.</p>",
                    b(hires(), instruments(), queries=[{"name": "Hire costs", "of": ["Hires", "Instruments"], "grid": [["HireID"], ["InstrumentName", {"table": "Instruments"}], ["Days"], ["Total_Cost", {"calc": "[Days]*[Daily_Price]", "format": "General Number"}]], "view": "design"}], open="Hire costs"), "Click the column Total_Cost first. Then use Criteria, Sort and Property Sheet.",
                    [chk("query_records", "Only hires of 50 or more are found", "The result has {got}. Type >=50 under Total_Cost.", name="Hire costs", where={"Total_Cost": ">=50"}), chk("query_sorted", "Total_Cost is sorted, biggest first", "The query is {got}.", name="Hire costs", by=[["Total_Cost", "desc"]]), fmt("Hire costs", "Total_Cost", 189, "$189.00", "Total_Cost shows money with 2 decimal places"), calc("Hire costs", "Total_Cost", "[Days]*[Daily_Price]", "The calculation is still right"), saved("Hire costs")],
                    ["Column Total_Cost: Criteria = >=50, Sort = Descending, Format = Currency, Decimal Places = 2", "[Run]", "[Save Hire costs]"])),
        lesson("rainbow-paint-workshop", "Quiz and Exam Task: Rainbow Paint Workshop", "Answer the section quiz, then make a search with two calculated fields.",
               quiz("Which one is a good calculated field?", ["Area: [Length]*[Width]", "Area = Length * Width", "[Length]*[Width]: Area", "Area: (Length)x(Width)"], "Name, colon, then field names in square brackets.", 1),
               quiz("Litres is 5, Tins is 4 and Litre_Price is 2. What does [Litres]*[Tins]*[Litre_Price] give?", ["40", "11", "22", "28"], "5 \u00d7 4 is 20, and 20 \u00d7 2 is 40.", 2),
               quiz("The price is 12% lower. What do you multiply by?", ["0.88", "0.12", "1.12", "12"], "1 - 0.12 is 0.88.", 0),
               W.learn("Exam tip", "<p><strong>Exam tip:</strong> the marks are often split: one for the exact name, one for the calculation and one for the format. Check all three.</p><p>Work out one answer with a calculator, and compare it with the first record.</p>"),
               code("Exam task: Rainbow Paint Workshop", "<p>A workshop sells paint in tins. Using both tables, make a query that:</p>" + ol("shows only the fields <strong>OrderID</strong>, <strong>Client</strong>, <strong>Colour</strong>, <strong>Tins</strong>, <strong>Full_Price</strong> and <strong>Sale_Price</strong>, in this order;", "has a new field called <strong>Full_Price</strong>, calculated at run time: <strong>Litres</strong> multiplied by <strong>Tins</strong> multiplied by <strong>Litre_Price</strong>;", "has a new field called <strong>Sale_Price</strong>, calculated at run time: the same answer, reduced by <strong>15%</strong>;",
                    "shows both new fields in <strong>pounds (\u00a3)</strong> with <strong>2</strong> decimal places;", "finds only the orders where <strong>Finish</strong> is <strong>Gloss</strong> or <strong>Satin</strong>, and does not show Finish;", "is sorted by <strong>Client</strong> in ascending order, and is saved as <strong>Paint sale</strong>."),
                    {"file": "rainbow-paint", "tables": PAINT, "query": True, "calc": True, "relate": True, "relations": [["Paints", "PaintID", "Orders", "PaintID", True]], "open": ""}, "Sale_Price: [Litres]*[Tins]*[Litre_Price]*0.85. For pounds, type the format \u00a3#,##0.00.",
                    [fields("Paint sale", "OrderID", "Client", "Colour", "Tins", "Full_Price", "Sale_Price"), calc("Paint sale", "Full_Price", "[Litres]*[Tins]*[Litre_Price]"), calc("Paint sale", "Sale_Price", "[Litres]*[Tins]*[Litre_Price]*0.85"), fmt("Paint sale", "Full_Price", 184, "\u00a3184.00", "Full_Price shows \u00a3 and 2 decimal places"), fmt("Paint sale", "Sale_Price", 156.4, "\u00a3156.40", "Sale_Price shows \u00a3 and 2 decimal places"),
                     chk("query_records", "Only Gloss and Satin are found", "The result has {got}. Check the criteria.", name="Paint sale", where=[{"Finish": '"Gloss"'}, {"Finish": '"Satin"'}]), chk("query_sorted", "Sorted by Client", "The query is {got}.", name="Paint sale", by=[["Client"]]), saved("Paint sale")],
                    ["[Create a query in Design View]", "[Add table Paints]", "[Add table Orders]", "[Add field OrderID from Orders]", "[Add field Client from Orders]", "[Add field Colour from Paints]", "[Add field Tins from Orders]", "[Add calculated field Full_Price: [Litres]*[Tins]*[Litre_Price]]", "[Add calculated field Sale_Price: [Litres]*[Tins]*[Litre_Price]*0.85]", "[Add field Finish from Paints]", "Column Finish: Criteria = Gloss, or = Satin, Show = No", "Column Client: Sort = Ascending",
                     "Column Full_Price: Format = \u00a3#,##0.00", "Column Sale_Price: Format = \u00a3#,##0.00", "[Run]", "[Save Query1 as Paint sale]"])),
    ]


N = [
    ("what-a-calculated-field-is", "What a calculated field is", "A query can work out new values from the fields of a record.", ["Calculated field", "Run time"], ["Decide which fields you need.", "Decide what to do with them: multiply, divide, add or subtract.", "Work out one answer yourself first."], [("The total cost typed in a table", "It stays the same when a price changes, so it becomes wrong.", "A calculated field in a query")], P_CALC),
    ("name-it-exactly", "Name it exactly", "A calculated field has a name, a colon and a calculation.", ["Expression"], ["Click an empty box in the row Field.", "Type the name from the task and a colon.", "Type the calculation, with each field in square brackets.", "Run the query and check one answer."],
     [("Total Cost: [Days]*[Daily_Price] when the task says Total_Cost", "The underscore is missing, so the name is not exact.", "Total_Cost: [Days]*[Daily_Price]")], P_PARTS),
    ("add-subtract-divide-and-brackets", "Operators and brackets", "Access multiplies and divides before it adds and subtracts.", ["Operator", "Order of operations"], ["Read the task: what happens first?", "Is it an add or a subtract? Put round brackets around it.", "Test the calculation with easy numbers."], [("[Price]+[Fee]/4 to share both", "Only the fee is divided by 4.", "([Price]+[Fee])/4")], None),
    ("percentages-off-and-more", "Percentages", "Write a percentage as a decimal number.", [], ["Change the percentage to a decimal: 15% is 0.15.", "For less, take it from 1: 0.85.", "For more, add it to 1: 1.15.", "Multiply the price by this number."], [("[Price]*15%", "Access cannot read % in a calculation.", "[Price]*0.15")], None),
    ("format-search-and-sort-the-answer", "Format, search and sort", "Treat a calculated field like any other field.", ["Property Sheet"], ["Click the calculated field in the grid.", "Open the Property Sheet and set the Format.", "Type criteria or choose a sort under the field.", "Run the query."], [("A \u00a3 sign inside the calculation", "Access cannot read it.", "A format with \u00a3 in the Property Sheet")], None),
]
if __name__ == "__main__":
    write(5, "Calculated Fields", "Notes for Access for IGCSE ICT Section 5: calculated fields in queries, exact names, operators, brackets, percentages and formats.", W, lessons(), N)
