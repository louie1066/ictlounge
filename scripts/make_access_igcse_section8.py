"""Access Intermediate, Section 8 Data Entry Forms. Run: python3 scripts/make_access_igcse_section8.py
Syllabus 0417, 18.1: a form with specified fields, suitable font styles and sizes, spacing between fields, character spacing of individual fields, white space, radio buttons, check boxes and drop-down menus.
Checked on 26 Dec 2026 against Microsoft support: Add a check box control to show Yes/No values (check box for Yes/No, option group with option buttons, Option Group Wizard), Option Group control (the value can only be a number,
and Access stores this number in the table). The Text Align setting Distribute spreads the characters of a field over its box: on Mark's list of checks in real Access."""
from access_igcse_lib import *

T = {
    "Data entry form": "A form for typing new records in a table, one record at a time.",
    "Good form design": "A layout that helps people type the right data quickly, with clear labels, enough space and suitable controls.",
    "Control": "Any part of a form, such as a label, a text box, a drop-down list or a button.",
    "Font style": "The look of the letters, such as Arial, bold or size 12.",
    "White space": "The empty space on a form. It keeps the parts apart, so the form is easy to read.",
    "Drop-down menu": "A box with a list of choices. In Access it is called a combo box.",
    "Check box": "A small box that you tick for Yes. Use it for a Yes/No field.",
    "Radio buttons": "A group of round buttons. You can choose only one of them.",
    "Option group": "The name in Access for a group of radio buttons. It stores the number of the choice.",
}
REM = [
    "A good form has a clear title, clear labels and the right kind of control for each field.",
    "Use one easy font. Make the title bigger than the labels, and the labels easy to read.",
    "Leave the same space between all the fields. Do not fill every part of the form.",
    "Use a drop-down menu for a list of choices, and a check box for yes or no.",
    "Use radio buttons for a few choices when only one can be right. The table stores a number.",
]
W = Words(T, REM)
LAYV = {"path": "Home > View > Layout View"}
CON = ["New", "Good", "Old"]
JF = [*IF[:3], IF[4], ["Condition", "number"], IF[6]]
J = [[r[0], r[1], r[2], r[4], [2, 2, 1, 3, 3, 1, 2, 1, 2, 2, 1, 3][k], r[6]] for k, r in enumerate(I)]
FAM = ["Strings", "Woodwind", "Brass", "Percussion", "Keyboards"]


def fb(*tables, **kw):
    return base(*tables, form=True, formMore=True, **{"open": "", **kw})


def fc(kind, n, label, fail, **kw):
    return chk(kind, label, fail, name=n, **kw)


def saved(n):
    return fc("form_saved", n, f"The form is saved as {n}", "The form is {got}. Save it.")


def stock(**kw):
    return table("Stock", JF, J, **kw)


BOX = [["InstrumentID", {"label": "Instrument ID", "width": 10}], ["InstrumentName", {"label": "Name", "width": 18}], ["Family", {"width": 14}], ["Daily_Price", {"label": "Price per day", "width": 10}], ["Condition", {"width": 10}], "Available"]


def form(n, view="layout", boxes=None, **kw):
    return {"name": n, "of": "Stock", "title": "New instrument", "boxes": boxes or BOX, "view": view, **kw}


P_GOOD = picture("a-poor-form-and-a-good-form", "Left: a poor form with no title, labels such as fld1 and boxes that touch. Right: a good form with the title New instrument, clear labels, equal spaces, a drop-down list, radio buttons and a check box", [
    text(155, 40, "Poor", 27, bold=True, fill="#b91c1c"), text(480, 40, "Good", 27, bold=True, fill="#15803d"), rect(14, 58, 282, 340, "#ffffff", "#b91c1c", 3, 6), rect(330, 58, 296, 340, "#ffffff", "#15803d", 3, 6),
    *[x for k, (a, v) in enumerate([("fld1", "HL101"), ("fld2", "Violin"), ("fld3", "Strings"), ("fld4", "yes")]) for x in (text(26, 88 + k * 34, a, 18, "start"), rect(78, 66 + k * 34, 200, 33, "#ffffff", "#64748b"), text(86, 90 + k * 34, v, 19, "start"))],
    rect(330, 58, 296, 48, AC, AC, 3, 6), text(346, 91, "New instrument", 24, "start", "#ffffff", True), text(346, 144, "Name", 19, "start", bold=True), rect(440, 122, 170, 32, "#ffffff", "#64748b"), text(450, 145, "Violin", 19, "start"), text(346, 204, "Family", 19, "start", bold=True), rect(440, 182, 170, 32, "#ffffff", "#64748b"), text(450, 205, "Strings", 19, "start"), f'<path d="M586 194h16l-8 10z" fill="{INK}"/>',
    text(346, 264, "Condition", 19, "start", bold=True), *[x for k, n in enumerate(("New", "Old")) for x in (f'<circle cx="{454 + k * 84}" cy="258" r="9" fill="#fff" stroke="{AC}" stroke-width="3"/>' + (f'<circle cx="{454}" cy="258" r="4" fill="{AC}"/>' if not k else ""), text(470 + k * 84, 264, n, 19, "start"))],
    text(346, 324, "Available", 19, "start", bold=True), rect(444, 308, 20, 20, AC, AC, 2, 3), '<path d="M449 318l4 4l7 -8" fill="none" stroke="#fff" stroke-width="3"/>', text(320, 440, "Title, labels, space and the right controls.", 23)])
P_WHICH = picture("which-control-do-i-need", "Yes or no: a check box. A few choices, one answer: radio buttons. A long list of choices: a drop-down menu. Anything else: a text box", [
    text(320, 42, "Which control do I need?", 28, bold=True), *[x for k, (q, a, c) in enumerate([("Is it yes or no?", "Check box", GREEN), ("2 to 5 choices, only one is right?", "Radio buttons", BLUE), ("A longer list of choices?", "Drop-down menu", AMBER), ("Anything else?", "Text box", GREY)]) for x in (box(20, 72 + k * 94, 340, 72, ("#ffffff", LINE), 10, 2), text(190, 115 + k * 94, q, 20), arrow(f"M366 {108 + k * 94}H412"), box(422, 72 + k * 94, 198, 72, c, 10, 3), text(521, 116 + k * 94, a, 22, bold=True))]])

# ---------- exam task: Sky High Drone Race ----------
DF = [["PilotID", "text"], ["Pilot_Name", "text"], ["Race_Class", "text"], ["Skill_Level", "number"], ["Race_Date", "date"], ["Own_Drone", "yesno"], ["Fee", "money"]]
DR = [["DR01", "Mila Stone", "Speed", 2, "2027-06-05", True, 12], ["DR02", "Theo Banks", "Tricks", 1, "2027-06-05", False, 18], ["DR03", "Zara Khan", "Obstacle", 3, "2027-06-06", True, 12], ["DR04", "Eli Turner", "Speed", 1, "2027-06-06", False, 18], ["DR05", "Nina Perez", "Tricks", 2, "2027-06-12", True, 12]]


def lessons():
    ctl = [*BOX[:2], ["Family", {"width": 14, "control": "combo", "list": FAM}], BOX[3], ["Condition", {"width": 16, "control": "radio", "list": CON}], "Available"]
    return [
        lesson("what-makes-a-good-form", "What Makes a Good Form", "Compare a poor form with a good one.",
               W.learn("Help people type the right data", "<p>A form is often used by somebody who has never seen the database.</p><!--term--><!--term-->", ("Data entry form", "Good form design"), image=P_GOOD, rem=1,
                       after=ul("a title that says what the form is for", "labels in words that everybody knows", "the fields in an order that makes sense", "the same space between the fields", "lists and buttons, so there is less to type")),
               quiz("Which label is best for the field Daily_Price?", ["Price per day", "Daily_Price", "fld4", "DP"], "It uses everyday words. A field name with _ is for the database.", 2),
               quiz("Why does a good form use lists and buttons?", ["People make fewer typing mistakes", "The table gets fewer fields", "The form prints faster", "The records sort themselves"], "They choose from the right values, so they cannot spell them wrong.", 0),
               code("Make a form", "<p>Use the <strong>Form Wizard</strong> on the table <strong>Stock</strong>. Put these fields on the form, in this order: <strong>InstrumentID</strong>, <strong>InstrumentName</strong>, <strong>Family</strong>, <strong>Daily_Price</strong>, <strong>Available</strong>. Choose <strong>Columnar</strong> and the title <strong>Stock form</strong>.</p>", fb(stock()), "Do not add Condition.",
                    [fc("form_fields", "Stock form", "The five fields are there, in the right order", "The form has: {got}.", is_=["InstrumentID", "InstrumentName", "Family", "Daily_Price", "Available"], order=True), fc("form_layout", "Stock form", "The layout is columnar", "The layout is {got}.", is_="columnar"), saved("Stock form")],
                    ["[Form Wizard: Stock; InstrumentID, InstrumentName, Family, Daily_Price, Available; Columnar; Stock form]"])),
        lesson("title-labels-and-fonts", "A Clear Title, Clear Labels and Suitable Fonts", "Choose the words, the font and the sizes.",
               W.learn("Easy to read", "<p>Everything on a form is a control. You can change its words and its letters.</p><!--term--><!--term--><p>The title is the biggest. Labels and boxes need a size that everybody can read, such as 11 or 12.</p>", ("Control", "Font style"), rem=2,
                       access={"path": "Form Layout Design > Format > Font", "note": "Click a label or a box first. To choose more than one, hold <kbd>Ctrl</kbd> and click. Click the title and type to change it."}),
               quiz("Which sizes fit a form best?", ["Title 20, labels 12", "Title 12, labels 20", "Title 8, labels 8", "Title 28, labels 28"], "The title stands out, and the labels are easy to read.", 3),
               quiz("Which font is suitable for a form?", ["Arial", "Comic Sans MS in five colours", "A font like handwriting", "A font with only capitals"], "A plain font is easy to read on a screen.", 1),
               code("Mend the letters", "<p>On the form <strong>Stock form</strong>, the letters are hard to read. In Layout View:</p>" + ol("Change the title to <strong>Add a new instrument</strong>.", "Change the label of <strong>InstrumentName</strong> to <strong>Name of instrument</strong>.", "Click <strong>Font</strong>. Give the title a size of <strong>20</strong> or more, and the labels and boxes a size from <strong>11</strong> to <strong>14</strong>.") + "<p>Save the form.</p>",
                    fb(stock(), forms=[form("Stock form", title="Form1", boxes=[["InstrumentID", {"label": "Instrument ID", "width": 10}], ["InstrumentName", {"width": 18}], "Family"], style={"font": "Arial", "title": 9, "labels": 8, "boxes": 8})], open="Stock form"), "The button Font is in the ribbon in Layout View.",
                    [fc("form_title", "Stock form", "The title is Add a new instrument", "The title is {got}.", is_="Add a new instrument"), fc("form_labels", "Stock form", "The label is Name of instrument", "I found: {got}.", is_={"InstrumentName": "Name of instrument"}), fc("form_font", "Stock form", "The title has the size 20 or more", "The title is {got}.", part="title", min=20), fc("form_font", "Stock form", "The labels have a size from 11 to 14", "The labels are {got}.", part="labels", min=11, max=14),
                     fc("form_font", "Stock form", "The boxes have a size from 11 to 14", "The boxes are {got}.", part="boxes", min=11, max=14), saved("Stock form")],
                    ["Form title: Add a new instrument", "Box InstrumentName: Label = Name of instrument", "[Form font: Title = 20, Labels = 12, Boxes = 12]", "[Save Stock form]"])),
        lesson("spacing-and-white-space", "Spacing and White Space", "Leave enough room between the fields and inside the boxes.",
               W.learn("Empty space is useful", "<p>When boxes touch, people skip one by mistake.</p><!--term--><p>Think about three kinds of space:</p>" + ul("<strong>between the fields</strong>: the same gap everywhere;", "<strong>in the box</strong>: wide enough for the longest value;", "<strong>between the characters</strong>: letters that are not too close together."), ("White space",), rem=3,
                       access={"path": "Form Layout Design > Arrange > Control Padding", "note": "In Design View you can also use <strong>Size/Space</strong> &gt; <strong>Equal Vertical</strong>. For the space between characters, open the Property Sheet of a box and set <strong>Text Align</strong> to <strong>Distribute</strong>. It spreads the characters over the whole box."}),
               quiz("What is white space?", ["The empty space between the parts of a form", "A box with no data", "A white background colour", "A field that you cannot see"], "It can have any colour. It is the space with nothing in it.", 0),
               quiz("The name Double bass shows as Double b. What do you change?", ["The width of its box", "The title of the form", "The space between the fields", "The data type of the field"], "The box is too narrow for the value.", 2),
               code("Give it some air", "<p>The boxes of <strong>Stock form</strong> touch each other, and two are too narrow. In Layout View:</p>" + ol("Click <strong>Spacing</strong> and choose <strong>Medium</strong> or <strong>Wide</strong>.", "Make the boxes of <strong>InstrumentName</strong> and <strong>Family</strong> wide enough for their longest value.") + "<p>Save the form.</p>",
                    fb(stock(), forms=[form("Stock form", boxes=[BOX[0], ["InstrumentName", {"label": "Name", "width": 6}], ["Family", {"width": 5}], BOX[3]])], open="Stock form"), "Click a box and then Wider, or drag its right edge.",
                    [fc("form_gap", "Stock form", "There is space between the fields", "There is {got}. Choose Medium or Wide.", min=8), fc("form_size", "Stock form", "No value is cut off", "{got}.", fields=["InstrumentName", "Family"]), saved("Stock form")],
                    ["[Form spacing: 8]", "Box InstrumentName: Width = 14", "Box Family: Width = 14", "[Save Stock form]"])),
        lesson("drop-down-menus-and-check-boxes", "Drop-Down Menus and Check Boxes", "Give people a list to choose from, and a box to tick.",
               W.learn("Choose, do not type", "<p>Family has only five possible values. A list saves typing and stops spelling mistakes.</p><!--term--><!--term--><p>A Yes/No field gets a check box by itself when you make a form.</p>", ("Drop-down menu", "Check box"), image=P_WHICH, rem=4,
                       access={"path": "Form Design > Controls > Combo Box", "note": "In the wizard, choose <strong>I will type in the values that I want</strong>. Then choose <strong>Store that value in this field</strong> and pick the field."}),
               quiz("Which field suits a check box?", ["Has the person paid?", "Which town do they live in?", "What is their name?", "How old are they?"], "The answer is yes or no.", 1),
               quiz("Which field suits a drop-down menu best?", ["Day of the week", "Name of the customer\u2019s dog", "Price of the ticket", "Comments"], "There are only seven choices, and they never change.", 3),
               code("A list of families", "<p>In Layout View of <strong>Stock form</strong>, click the box of <strong>Family</strong> and then <strong>Controls</strong>. Make it a drop-down list with these five choices: <strong>Strings</strong>, <strong>Woodwind</strong>, <strong>Brass</strong>, <strong>Percussion</strong>, <strong>Keyboards</strong>. Save the form.</p><p>Then go to Form View. The trumpet (record 5) is available again. Tick its check box.</p>", fb(stock(), forms=[form("Stock form", boxes=[*BOX[:4], "Available"], style={"gap": 8, "title": 18})], open="Stock form"), "Choose Combo Box and type each choice on its own line.",
                    [fc("form_control", "Stock form", "Family is a drop-down list with the five choices", "Family has {got}.", field="Family", is_="combo", list=FAM), saved("Stock form"), chk("record", "The trumpet is available", "Available for the trumpet is {got}.", table="Stock", find={"InstrumentID": "HL105"}, is_={"Available": True})],
                    ["Box Family: Control = Combo Box, List = Strings; Woodwind; Brass; Percussion; Keyboards", "[Save Stock form]", "[Go to Form View]", "Record 5: Available = Yes"])),
        lesson("radio-buttons", "Radio Buttons", "Let people choose one of a few answers.",
               W.learn("Only one can be on", "<p>When you click one radio button, the others go off.</p><!--term--><p>Access stores a <strong>number</strong>: 1 for the first button, 2 for the second one. So the field must be a Number field.</p><!--term--><p>Try it: click <strong>Old</strong>. Then open the table Stock and look at Condition.</p>", ("Radio buttons", "Option group"), rem=5, base=fb(stock(), forms=[form("Condition form", "form", [BOX[1], ctl[4]], style={"gap": 8})], open="Condition form"),
                       after="<p>Condition is 3 now, because Old is the third button.</p>", access={"path": "Form Design > Controls > Option Group", "note": "The wizard asks for the label names, a default choice, the values (1, 2, 3), the field and the style. Choose <strong>Option buttons</strong>."}),
               quiz("Can you choose two radio buttons in one group?", ["No, only one", "Yes, all of them", "Yes, but only two", "Only in Form View"], "For more than one answer, use check boxes.", 2),
               quiz("Why can the field Family, a Short Text field, not use an option group?", ["An option group stores a number", "Its values are too long", "It has too many records", "It is not the primary key"], "Text does not fit. Use a drop-down menu for text.", 0),
               code("New, Good or Old", "<p>In Layout View of <strong>Stock form</strong>, change <strong>Condition</strong> to an option group with the choices <strong>New</strong>, <strong>Good</strong> and <strong>Old</strong>, in this order. Save the form.</p><p>In Form View, add a new instrument: ID <strong>HL113</strong>, name <strong>Tuba</strong>, family <strong>Brass</strong>, price <strong>8.00</strong>, condition <strong>Good</strong>, available.</p>",
                    fb(stock(), forms=[form("Stock form", boxes=[*ctl[:4], BOX[4], "Available"], style={"gap": 8, "title": 18})], open="Stock form"), "Click the box of Condition, then Controls. Use the New button for the new record.",
                    [fc("form_control", "Stock form", "Condition has the three radio buttons, in this order", "Condition has {got}.", field="Condition", is_="radio", list=CON), saved("Stock form"), chk("record", "The tuba is in the table, with the condition Good (2)", "The new record is not right yet: {got}.", table="Stock", find={"InstrumentID": "HL113"}, is_={"InstrumentName": "Tuba", "Family": "Brass", "Daily_Price": 8, "Condition": 2, "Available": True}), chk("unchanged", "The old records did not change", "The record {got} is different.", table="Stock")],
                    ["Box Condition: Control = Option Group, List = New; Good; Old", "[Save Stock form]", "[Go to Form View]", "New record: InstrumentID = HL113, InstrumentName = Tuba, Family = Brass, Daily_Price = 8, Condition = 2, Available = Yes"])),
        lesson("sky-high-drone-race", "Quiz and Exam Task: Sky High Drone Race", "Answer the section quiz, then design a whole data entry form.",
               quiz("A form asks: What size of T-shirt? S, M, L or XL. Only one is possible. What fits well?", ["Radio buttons", "Four check boxes", "A long text box", "A second form"], "There are four choices and only one answer.", 1),
               quiz("Which is a sign of good form design?", ["The same space between all the fields", "Four different fonts", "No labels", "All the text in size 8"], "Equal spaces make a form easy to follow.", 2),
               quiz("What does Access store for the third button of an option group?", ["3", "The word on the button", "Yes", "Nothing"], "It stores the number of the button.", 0),
               W.learn("Exam tip", "<p><strong>Exam tip:</strong> a form task lists what you need: the fields, the controls and the title. Tick each one.</p><p>Take a screenshot of the form in <strong>Form View</strong>, with a record in it.</p>"),
               code("Exam task: Sky High Drone Race", "<p>A drone race needs a form for new pilots. Using the table <strong>Pilots</strong>:</p>" + ol("Make a <strong>columnar</strong> form with all the fields, except <strong>Fee</strong>. Keep the order of the table. Save it as <strong>Pilot form</strong>.", "Its title is <strong>Sign Up for the Drone Race</strong>, with the size <strong>18</strong> or more.", "Change the label of <strong>Own_Drone</strong> to <strong>I bring my own drone</strong>.", "Make <strong>Race_Class</strong> a <strong>drop-down menu</strong> with Speed, Tricks and Obstacle.",
                    "Make <strong>Skill_Level</strong> a group of <strong>radio buttons</strong> with Beginner, Average and Expert, in this order.", "Leave a <strong>medium</strong> or <strong>wide</strong> space between the fields. No value may be cut off. Save the form.", "With the form, add this pilot: <strong>DR06</strong>, <strong>Max Rivera</strong>, <strong>Obstacle</strong>, <strong>Expert</strong>, <strong>12-Jun-2027</strong>, with his own drone."),
                    {**fb(table("Pilots", DF, DR)), "file": "drone-race"}, "Make the form with the Form Wizard. Then use Controls, Font and Spacing in Layout View.",
                    [fc("form_fields", "Pilot form", "The six fields are there, in the right order", "The form has: {got}.", is_=["PilotID", "Pilot_Name", "Race_Class", "Skill_Level", "Race_Date", "Own_Drone"], order=True), fc("form_title", "Pilot form", "The title is exact", "The title is {got}.", is_="Sign Up for the Drone Race"), fc("form_font", "Pilot form", "The title has the size 18 or more", "The title is {got}.", part="title", min=18), fc("form_labels", "Pilot form", "The label of Own_Drone is right", "I found: {got}.", is_={"Own_Drone": "I bring my own drone"}),
                     fc("form_control", "Pilot form", "Race_Class is a drop-down menu", "Race_Class has {got}.", field="Race_Class", is_="combo", list=["Speed", "Tricks", "Obstacle"]), fc("form_control", "Pilot form", "Skill_Level has three radio buttons", "Skill_Level has {got}.", field="Skill_Level", is_="radio", list=["Beginner", "Average", "Expert"]), fc("form_gap", "Pilot form", "There is space between the fields", "There is {got}.", min=8),
                     fc("form_size", "Pilot form", "No value is cut off", "{got}.", fields=["PilotID", "Pilot_Name", "Race_Class", "Race_Date"]), saved("Pilot form"), chk("record", "Max Rivera is a new pilot", "The new record is not right yet: {got}.", table="Pilots", find={"PilotID": "DR06"}, is_={"Pilot_Name": "Max Rivera", "Race_Class": "Obstacle", "Skill_Level": 3, "Race_Date": "2027-06-12", "Own_Drone": True}), chk("unchanged", "The old records did not change", "The record {got} is different.", table="Pilots")],
                    ["[Form Wizard: Pilots; PilotID, Pilot_Name, Race_Class, Skill_Level, Race_Date, Own_Drone; Columnar; Pilot form]", "[Go to Layout View]", "Form title: Sign Up for the Drone Race", "[Form font: Title = 18]", "Box Own_Drone: Label = I bring my own drone", "Box Race_Class: Control = Combo Box, List = Speed; Tricks; Obstacle", "Box Skill_Level: Control = Option Group, List = Beginner; Average; Expert", "[Form spacing: 8]", "[Save Pilot form]", "[Go to Form View]",
                     "New record: PilotID = DR06, Pilot_Name = Max Rivera, Race_Class = Obstacle, Skill_Level = 3, Race_Date = 12-Jun-2027, Own_Drone = Yes"])),
    ]


N = [
    ("what-makes-a-good-form", "What makes a good form", "A good form helps people type the right data.", ["Data entry form", "Good form design"], ["Choose the fields that people must fill in.", "Put them in an order that makes sense.", "Give the form a clear title.", "Write labels in everyday words.", "Choose the best control for each field."], [("Labels such as Daily_Price", "This is a name for the database, not for people.", "Price per day")], P_GOOD),
    ("title-labels-and-fonts", "Title, labels and fonts", "Letters must be easy to read.", ["Control", "Font style"], ["Choose one plain font.", "Make the title the biggest text.", "Give the labels and boxes a size such as 11 or 12."], [("Three fonts and four colours", "The form looks messy and is hard to read.", "One font, with a bigger title")], None),
    ("spacing-and-white-space", "Spacing and white space", "Space keeps the parts of a form apart.", ["White space"], ["Give all the fields the same gap.", "Make each box wide enough for its longest value.", "Leave some empty space around the edges."], [("Boxes that touch", "People type in the wrong box.", "The same space between all the boxes")], None),
    ("drop-down-menus-and-check-boxes", "Drop-down menus and check boxes", "People choose, so they make fewer mistakes.", ["Drop-down menu", "Check box"], ["Is the answer yes or no? Use a check box.", "Is there a list of possible answers? Use a drop-down menu.", "Type each choice on its own line in the wizard."], [("A drop-down menu for a name", "There are too many possible names.", "A text box")], P_WHICH),
    ("radio-buttons", "Radio buttons", "In a group of radio buttons, only one can be on.", ["Radio buttons", "Option group"], ["Check that the field is a Number field.", "Add an option group.", "Type a label for each button.", "Link the group to the field."], [("An option group for a Short Text field", "The group stores a number, not words.", "A Number field, or a drop-down menu")], None),
]
if __name__ == "__main__":
    write(8, "Data Entry Forms", "Notes for Access for IGCSE ICT Section 8: good form design, titles, fonts, spacing, drop-down menus, check boxes and radio buttons.", W, lessons(), N)
