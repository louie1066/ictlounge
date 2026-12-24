"""Builds content/access-course/section-7.json (Access Basic, Section 7 Forms). Run: python3 scripts/make_access_section7.py
Diagrams: scripts/make_access_diagrams.py. Notes: scripts/make_access_notes7.py. Practice files: scripts/make_access_practice.py and make_access_answer_pdf.py.

Tasks: "base" is the starting database, "solution" a list of steps (see js/access-course.js, Forms).
Checked on 24 Dec 2026 against Microsoft support: Create a form by using the Form tool (click the table, Create > Form, all the fields, one record at a time, opens in Layout
View, Home > View > Form View), Introduction to forms (Form Wizard, Layout View shows data while you change the design, Add Existing Fields), Automatically align controls on
a form (stacked layout, label to the left, drag), Ways to add, edit, and delete records (New, Shift + Enter, Search box, a form writes to the table).
Not sure (claude/access-course-checks-for-mark.md): the names of the wizard layouts, double-click to change a label, that a deleted box takes its label with it, and that Enter in
the Search box goes to the next match."""
import json

from make_access_section1 import PC, base, chk, img, rec, rest, table

# Key word cards and Remember boxes, as Mark approved them (24 Dec 2026)
T = {
    "Form": "A screen that shows the data from a table or query in boxes with labels.",
    "Data entry": "Typing new data into a database.",
    "Form tool": "The Form button on the Create tab. It makes a form with all the fields of the table you chose.",
    "Form View": "The view where you use a form to read, add and change records.",
    "Form Wizard": "A set of steps that makes a form. You choose the fields, the layout and the title.",
    "Columnar": "A form layout that shows one record at a time, with the fields under each other.",
    "Tabular": "A form layout that shows many records at a time, in rows and columns.",
    "Layout View": "The view where you change how a form looks while you can see the data.",
    "Text box": "The box on a form that shows the value of a field.",
    "Label": "The words beside a box that say what the box is for.",
    "Form title": "The words at the top of a form that say what the form is about.",
    "New (blank) record button": "The button with a star at the bottom of a form. It opens an empty record.",
    "Search box": "The box beside the record buttons. Type a word to go to the first match.",
}
REM = {
    1: ["A form does not keep its own copy of the data.", "Change a record in the form and it changes in the table too."],
    2: ["Click the table first, then click Create &gt; Form.", "Press Ctrl + S to save the form."],
    3: ["A field you leave out of a form is still in the table.", "If people will add records, put every required field on the form."],
    4: ["A new label does not change the field name in the table.", "Make each box wide enough for its longest value."],
    5: ["Click New (blank) record before you type a new record.", "If you do not, you change the record on the screen."],
}


def term(word):
    return {"word": word, "say": T[word]}


# "In Access" boxes (Microsoft 365 Access for Windows)
OPEN = {"mouse": "double-click a form in the Navigation Pane to open it.", "note": "Press <kbd>Tab</kbd> to go to the next box. Access saves the record when you go to another one, as in a table."}
ONE = {"path": "Create > Form", "mouse": "click the table in the Navigation Pane first. Click it once. You do not need to open it.", "note": "The form opens in Layout View. To use it, choose <strong>Home</strong> &gt; <strong>View</strong> &gt; <strong>Form View</strong>. On this page, the button <strong>Form View</strong> does the same. Until you save the form, its tab may show the name of the table."}
WIZ = {"path": "Create > Form Wizard", "mouse": "double-click a field to put it on the form, or use the button <strong>&gt;</strong>. The button <strong>&gt;&gt;</strong> takes all the fields.", "note": "Leave <strong>Open the form to view or enter information</strong> as it is on the last page, and click <strong>Finish</strong>. The wizard saves the form for you."}
LAY = {"path": "Home > View > Layout View", "mouse": "click a box and drag it to a new place. Drag its right edge to make it wider or narrower. Double-click a label or the title to change the words.", "note": "The other boxes in the same column get wider too, because Access keeps them in line. On this page, each box has its own width."}
ADD = {"path": "Home > New", "win": "Ctrl + +", "mouse": "or click the button with the star at the bottom of the form.", "note": "<strong>Home</strong> &gt; <strong>Find</strong> also works in a form, as in a table."}

AF = [["AnimalID", "auto"], ["AnimalName", "text"], ["Species", "text"], ["Age", "number"], ["Fee", "money"], ["Arrived", "date"], ["Adopted", "yesno"]]
A = [[1, "Biscuit", "Dog", 4, 90, "2026-03-05", False], [2, "Misty", "Cat", 2, 60, "2026-01-19", True], [3, "Pepper", "Rabbit", 1, 25, "2026-03-12", False], [4, "Rolo", "Dog", 7, 70, "2025-11-02", False],
     [5, "Clover", "Rabbit", 3, 25, "2026-02-14", True], [6, "Smudge", "Cat", 9, 40, "2026-03-31", False], [7, "Hazel", "Guinea pig", 1, 20, "2026-04-08", False], [8, "Bruno", "Dog", 5, 90, "2026-02-28", True]]


def form(name, *boxes, of="Animals", **kw):   # boxes: field names, or [name, {"label", "width"}]
    return {"name": name, "of": of, **({"boxes": list(boxes)} if boxes else {}), **kw}


def rescue(*forms, keep=None, change=None, extra=(), rows=A, **kw):
    """The Animals table with only the fields in keep (left out: all), and forms. change: {AnimalID: {field: value}}."""
    names = [f[0] for f in AF]
    rows = [list(r) for r in rows]
    for r in rows:
        for f, v in (change or {}).get(r[0], {}).items():
            r[names.index(f)] = v
    at = [i for i, n in enumerate(names) if n == "AnimalID" or not keep or n in keep]
    animals = table("Animals", [AF[i] for i in at], *[[r[i] for i in at] for r in rows])
    return base(animals, *extra, form=True, **({"forms": list(forms)} if forms else {}), **{"open": "", **kw})


def words(names):
    return " and ".join([", ".join(names[:-1]), names[-1]]) if len(names) > 1 else names[0]


def on_form(*fields, name=None, order=False):
    return chk("form_fields", f"The form has {words(fields)}" + (", in this order" if order else ""), "The form should have " + words(fields) + (", in this order" if order else ", and no other field") + ". Now it has: {got}.",
               is_=list(fields), **({"name": name} if name else {}), **({"order": True} if order else {}))


def saved(name):
    return chk("form_saved", f"The form is saved with the name {name}", f"There should be a saved form with the name {name}. Now it is: {{got}}.", name=name)


def titled(title, name=None):
    return chk("form_title", f"The title of the form is {title}", f"The title should be {title}. Now it is {{got}}.", is_=title, **({"name": name} if name else {}))


def labels(want, name=None):
    return chk("form_labels", "The labels are right: " + ", ".join(v if isinstance(v, str) else v[0] for v in want.values()), "One label is not right yet: {got}.", is_=want, **({"name": name} if name else {}))


def looks(kind, name=None):
    return chk("form_layout", f"The layout is {kind.capitalize()}", f"The layout should be {kind.capitalize()}. Now it is {{got}}.", is_=kind, **({"name": name} if name else {}))


def wide(*fields, name=None):
    return chk("form_size", f"You can read every value in the box of {words(fields)}", "Look again: {got}. Make the box wider.", fields=list(fields), **({"name": name} if name else {}))


ALL = [f[0] for f in AF]
HELPERS = table("Volunteers", [["VolunteerID", "auto"], ["FirstName", "text"], ["Phone", "text"]], [1, "Ana", "555 0101"], [2, "Ben", "555 0102"], [3, "Cara", "555 0103"])


def lessons():
    out = []

    # ---------- Lesson 1 ----------
    card = form("Animal form", title="Animals")
    small = form("Animal form", "AnimalName", "Species", "Age", "Fee", title="Animals")
    out.append({
        "id": "why-use-a-form", "title": "Why Use a Form",
        "summary": "See one record at a time in clear boxes, and find out how a form and a table work together.",
        "steps": [
            {"type": "learn", "title": "One record at a time",
             "html": "<p>A table shows many records in small cells. It is easy to look at the wrong row. A form shows <strong>one record</strong> in big, clear boxes.</p><!--term-->"
                     "<p>Try it:</p><ol><li>Look at the table <strong>Animals</strong>. Find <strong>Smudge</strong> and read the date in Arrived.</li><li>Open <strong>Animal form</strong> under Forms in the Navigation Pane.</li><li>Use the arrows at the bottom to go to Smudge. Which one is easier to read?</li></ol>",
             "terms": [term("Form")], "image": img("datasheet-or-form"), "base": rescue(card, open="Animals"),
             "after": "<p>Smudge arrived on 31-Mar-2026. The form and the table show the same record, but the form shows nothing else around it.</p>"},
            {"type": "quiz", "ask": "Which job is easier with a form than with a table?", "options": ["Reading and typing one record", "Comparing the ages of all the animals", "Seeing forty records at the same time", "Choosing the data type of a field"], "answer": 0,
             "explain": "A form is made for one record at a time. To compare many records, a table or a query is better.", "pos": 1},
            {"type": "learn", "title": "Two windows, one set of data",
             "html": "<p>Many people use a form for <strong>data entry</strong>. Where does the new data go? Into the table.</p><!--term-->"
                     "<p>Try it:</p><ol><li>The form shows Biscuit. Change his <strong>Age</strong> from 4 to <strong>5</strong>.</li><li>Click the arrow for the <strong>next record</strong>. Now the change is saved.</li><li>Open the table <strong>Animals</strong>. How old is Biscuit there?</li></ol>",
             "terms": [term("Data entry")], "image": img("form-and-table-share-the-data"), "base": rescue(small, keep=["AnimalName", "Species", "Age", "Fee"], open="Animal form"),
             "after": "<p>He is 5 in the table too. It also works the other way: change something in the table, and the form shows it.</p>",
             "access": OPEN, "cheat": [{"code": "Form", "say": "Shows records in boxes with labels"}, {"code": "Double-click", "say": "Opens a form from the Navigation Pane"}, {"code": "Tab", "say": "Goes to the next box"}], "remember": REM[1]},
            {"type": "quiz", "title": "Predict the result", "ask": "You open this form and go to Rolo. You change his Age to 8 and go to the next record. What is the Age of Rolo in the table Animals?", "base": rescue(form("Animal form", "AnimalName", "Species", "Age", title="Animals"), keep=["AnimalName", "Species", "Age"], rows=A[:4]),
             "options": ["8", "7", "7, until you save the form", "The field is empty"], "answer": 0, "explain": "The form writes the new age in the table when you go to another record. You save a form only when you change its design.", "pos": 3},
            {"type": "fill", "ask": "Complete the sentences about forms.", "code": ["A form shows data", "from a [[table]] or query.", "The data stays in the table,", "[[not]] in the form.", "Typing new data is called", "[[data entry]]."], "extra": ["report", "only"],
             "explain": "The table is the store. The form is a window to look into the store."},
            {"type": "code", "title": "Find the mistake: the wrong animal",
             "html": "<p>Misty had her birthday. She is <strong>3</strong> now. But a volunteer did not look at the name on the form, and typed the 3 in the record of <strong>Biscuit</strong>. Biscuit is <strong>4</strong>.</p><p>Mend both records with the form.</p>",
             "base": rescue(small, keep=["AnimalName", "Species", "Age", "Fee"], change={1: {"Age": 3}}, open="Animal form"), "hint": "Record 1 is Biscuit: type 4 in Age. Then click the arrow for the next record and type 3 for Misty.",
             "checks": [rec("Biscuit", "Age", 4, "Biscuit is 4"), rec("Misty", "Age", 3, "Misty is 3"), rest(1, 2)], "solution": ["Record 1 (Biscuit): Age = 4", "Record 2 (Misty): Age = 3"]},
            {"type": "code", "title": "Your turn: two new facts",
             "html": "<p>Use the form to change two records:</p><ul><li><strong>Pepper</strong> has a new home. Put a tick in <strong>Adopted</strong>.</li><li>The fee for <strong>Smudge</strong> is lower now. Change it to <strong>$30</strong>.</li></ul>",
             "base": rescue(form("Animal form", "AnimalName", "Species", "Fee", "Adopted", title="Animals"), keep=["AnimalName", "Species", "Fee", "Adopted"], open="Animal form"), "hint": "Pepper is record 3 and Smudge is record 6. Read the name in the first box before you change something.",
             "checks": [rec("Pepper", "Adopted", "Yes", "Pepper has a tick in Adopted"), rec("Smudge", "Fee", 30, "The fee for Smudge is $30"), rest(3, 6)], "solution": ["Record 3 (Pepper): Adopted = Yes", "Record 6 (Smudge): Fee = 30"]},
        ]})

    # ---------- Lesson 2 ----------
    out.append({
        "id": "make-a-form-with-one-click", "title": "Make a Form with One Click",
        "summary": "Turn a table into a form with the Form button, then use the form and save it.",
        "steps": [
            {"type": "learn", "title": "Click the table, then click Form",
             "html": "<p>You do not have to draw a form. Access can make one for you.</p><!--term--><p>Try it:</p><ol><li>Click the table <strong>Animals</strong> in the Navigation Pane. (On a phone, tap it. It opens, and that is fine.)</li><li>Click the button <strong>Form</strong>.</li><li>Count the boxes. Is there one for every field?</li></ol>",
             "terms": [term("Form tool")], "image": img("form-in-one-click"), "base": rescue(),
             "after": "<p>There are 7 fields and 7 boxes. The boxes look like a design that you can change. That is <strong>Layout View</strong>, and Lesson 4 is about it.</p>"},
            {"type": "quiz", "ask": "There are three tables in a database. How does Access know which one your new form is for?", "options": ["It uses the table you clicked", "It always uses the first table", "It uses the table with the most records", "It makes three forms"], "answer": 0,
             "explain": "Click the table in the Navigation Pane first. Then click Form.", "pos": 2},
            {"type": "learn", "title": "Use it, then save it",
             "html": "<p>To work with the records, you need a different view.</p><!--term--><p>Try it:</p><ol><li>Click <strong>Form View</strong>. Now you can read and change the records.</li><li>Press <kbd>Ctrl</kbd> + <kbd>S</kbd> or click <strong>Save</strong>. Type the name <strong>Animal form</strong>.</li><li>Close the form, and open it again from the Navigation Pane.</li></ol>",
             "terms": [term("Form View")], "image": img("the-parts-of-a-form"), "base": rescue({"name": "Form1", "of": "Animals", "title": "Animals", "view": "layout", "unsaved": True}, open="Form1"),
             "after": "<p>Access saves the <strong>records</strong> for you. But the <strong>form</strong> is a new object, so you must save it. If you close it and choose No, the form is gone. The records are safe.</p>",
             "access": ONE, "cheat": [{"code": "Create > Form", "say": "Makes a form with all the fields"}, {"code": "Form View", "say": "Use the form"}, {"code": "Ctrl + S", "say": "Saves the form with a name"}], "remember": REM[2]},
            {"type": "quiz", "title": "Predict the result", "ask": "The table Volunteers has 3 fields and 3 records. You click it, and then you click Form. What does the form show?", "base": base(HELPERS), "options": ["3 boxes with one record", "9 boxes with all the records", "1 box with a name", "3 empty boxes"], "answer": 0,
             "explain": "The Form tool makes one box for each field, and shows one record at a time. Here it is the record of Ana.", "pos": 0},
            {"type": "fill", "ask": "Put the steps in order.", "code": ["1. Click the [[table]].", "2. Click Create > [[Form]].", "3. Press Ctrl + [[S]]", "and type a name."], "extra": ["Query Design", "F"],
             "explain": "The table comes first. If you forget it, Access does not know which data you want."},
            {"type": "code", "title": "Find the mistake: a form for the wrong table",
             "html": "<p>Ben wanted a form for the <strong>animals</strong>. But he clicked the wrong table before he clicked Form. His new form shows the volunteers.</p><p>Close his form <strong>without</strong> saving it. Then make a form for the table <strong>Animals</strong> and save it as <strong>Animal form</strong>.</p>",
             "base": rescue({"name": "Form1", "of": "Volunteers", "title": "Volunteers", "view": "layout", "unsaved": True}, keep=["AnimalName", "Species", "Age"], extra=[HELPERS], open="Form1"),
             "hint": "Click the \u00d7 on the tab Form1 and choose No. Click Animals in the Navigation Pane, click Form, and save.",
             "checks": [saved("Animal form"), on_form("AnimalID", "AnimalName", "Species", "Age", name="Animal form")], "solution": ["[Close Form1]", "[Create a form for Animals]", "[Save Form1 as Animal form]"]},
            {"type": "code", "title": "Your turn: a card for each animal",
             "html": "<p>The people at the front desk want to see one animal at a time.</p><ul><li>Make a form with <strong>all the fields</strong> of the table <strong>Animals</strong>.</li><li>Save it as <strong>Animal card</strong>.</li><li>Leave it open in <strong>Form View</strong>.</li></ul>",
             "base": rescue(), "hint": "Click Animals, click Form, save, and then click Form View.",
             "checks": [saved("Animal card"), on_form(*ALL, name="Animal card"), chk("form_view", "The form is open in Form View", "The form is {got}. Click Form View.", is_="form", name="Animal card")],
             "solution": ["[Create a form for Animals]", "[Save Form1 as Animal card]", "[Go to Form View]"]},
        ]})

    # ---------- Lesson 3 ----------
    need = [["AnimalID", "auto"], ["AnimalName", "text", {"required": True}], ["Species", "text", {"required": True}], ["Age", "number"]]
    out.append({
        "id": "form-wizard", "title": "Choose the Fields with the Form Wizard",
        "summary": "Make a form with only the fields you need, and choose how it shows the records.",
        "steps": [
            {"type": "learn", "title": "Only the fields you need",
             "html": "<p>The vet wants to see only the name, the species and the age. The Form tool would show all 7 fields. The wizard lets you choose.</p><!--term-->"
                     "<p>Try it:</p><ol><li>Click <strong>Form Wizard</strong>.</li><li>Double-click <strong>AnimalName</strong>, <strong>Species</strong> and <strong>Age</strong>. (On a phone, tap them.) Click <strong>Next</strong>.</li><li>Leave <strong>Columnar</strong> and click <strong>Next</strong>.</li><li>Type the title <strong>Vet form</strong> and click <strong>Finish</strong>.</li></ol>",
             "terms": [term("Form Wizard")], "image": img("form-wizard-steps"), "base": rescue(open="Animals"),
             "after": "<p>The form has three boxes. It is saved already, with the name Vet form. The other fields, such as Fee, are still in the table.</p>"},
            {"type": "quiz", "ask": "You make a form with only AnimalName and Age. What happens to the field Species in the table?", "options": ["Nothing, it is still there", "It is deleted", "It is empty now", "It moves to another table"], "answer": 0,
             "explain": "A form only chooses what you see. It does not take fields out of the table.", "pos": 0},
            {"type": "learn", "title": "Columnar or tabular?",
             "html": "<p>The second page of the wizard asks for a layout. These are the two that people use most.</p><!--term--><!--term--><p>Try it: open <strong>Vet form</strong> and then <strong>Vet list</strong>. They have the same fields. In which one can you compare the ages?</p>",
             "terms": [term("Columnar"), term("Tabular")], "image": img("columnar-or-tabular"),
             "base": rescue(form("Vet form", "AnimalName", "Species", "Age"), form("Vet list", "AnimalName", "Species", "Age", layout="tabular"), keep=["AnimalName", "Species", "Age"], open="Vet form"),
             "after": "<p>In Vet list, you see all the ages under each other. Columnar is better when there are many fields, or when you type in new records. Access has two more layouts, Datasheet and Justified, but you do not need them now.</p>",
             "access": WIZ, "cheat": [{"code": "Form Wizard", "say": "You choose the fields, the layout and the title"}, {"code": "Columnar", "say": "One record, fields under each other"}, {"code": "Tabular", "say": "Many records, in rows"}], "remember": REM[3]},
            {"type": "quiz", "title": "Predict the result", "ask": "In the Form Wizard you choose AnimalName and Species for this table. The layout is Tabular. What does the form show?", "base": rescue(keep=["AnimalName", "Species", "Age"], rows=A[:4]), "options": ["Four rows with a name and a species", "Only Biscuit and Dog", "Four rows with a name, a species and an age", "Only the names"], "answer": 0,
             "explain": "Tabular shows many records in rows. Age is not on the form, because you did not choose it.", "pos": 2},
            {"type": "fill", "ask": "Which word is it?", "code": ["one record at a time:", "[[Columnar]]", "many records in rows:", "[[Tabular]]", "you choose the fields:", "Form [[Wizard]]"], "extra": ["Text File", "Primary"],
             "explain": "The table has columns too, so take care: Columnar means one record, with its fields in a column."},
            {"type": "code", "title": "Find the mistake: a record that nobody can save",
             "html": "<p>In this table, <strong>AnimalName</strong> and <strong>Species</strong> are <strong>required</strong> fields. The form <strong>New animal</strong> has no box for Species. So nobody can add an animal with it! (Try it: click New, type a name and an age, and go to another record. Press <kbd>Esc</kbd> to leave it.)</p>"
                     "<p>Make a better form with the <strong>Form Wizard</strong>: the fields <strong>AnimalName</strong>, <strong>Species</strong> and <strong>Age</strong>, the layout <strong>Columnar</strong> and the title <strong>Add an animal</strong>.</p>",
             "base": base(table("Animals", need, *[r[:4] for r in A]), form=True, forms=[form("New animal", "AnimalName", "Age")], open="New animal"), "hint": "Choose Form Wizard. Put the three fields in the list Selected Fields. AnimalID is an AutoNumber, so the form does not need it.",
             "checks": [saved("Add an animal"), on_form("AnimalName", "Species", "Age", name="Add an animal"), looks("columnar", "Add an animal")], "solution": ["[Form Wizard: Animals; AnimalName, Species, Age; Columnar; Add an animal]"]},
            {"type": "code", "title": "Your turn: a price list",
             "html": "<p>Visitors want to compare the fees of all the animals. Use the <strong>Form Wizard</strong>:</p><ul><li>the fields <strong>AnimalName</strong>, <strong>Species</strong> and <strong>Fee</strong>, in this order</li><li>a layout that shows <strong>many records</strong> at a time</li><li>the title <strong>Price list</strong></li></ul>",
             "base": rescue(open="Animals"), "hint": "The fields go on the form in the order in which you choose them. Tabular shows many records.",
             "checks": [saved("Price list"), on_form("AnimalName", "Species", "Fee", name="Price list", order=True), looks("tabular", "Price list")], "solution": ["[Form Wizard: Animals; AnimalName, Species, Fee; Tabular; Price list]"]},
        ]})

    # ---------- Lesson 4 ----------
    out.append({
        "id": "change-the-layout", "title": "Change the Layout",
        "summary": "Give a form a clear title and labels, put the boxes in a good order, and make them the right size.",
        "steps": [
            {"type": "learn", "title": "Words that people understand",
             "html": "<p>A new form uses the names of the fields, such as <strong>AnimalName</strong>. That is not very friendly. You can change the words.</p><!--term--><!--term--><!--term-->"
                     "<p>Try it:</p><ol><li>The form is open in Layout View. Click the title and type <strong>Our animals</strong>.</li><li>Click the label <strong>AnimalName</strong> and type <strong>Name</strong>.</li><li>Click <strong>Form View</strong> to see the form as other people see it.</li><li>Open the table. What is the field called there?</li></ol>",
             "terms": [term("Layout View"), term("Label"), term("Form title")], "image": img("a-label-is-not-the-field-name"),
             "base": rescue(form("Animal form", "AnimalName", "Species", "Age", title="Animals", view="layout"), keep=["AnimalName", "Species", "Age"], open="Animal form"),
             "after": "<p>In the table, the field is still called AnimalName. A label is only text on the form.</p>"},
            {"type": "quiz", "ask": "You change the label Arrived to \u201cDate of arrival\u201d. What is the name of the field in the table?", "options": ["Arrived", "Date of arrival", "Arrived, Date of arrival", "The field has no name now"], "answer": 0,
             "explain": "The label is on the form. The field name is in the table, and it stays the same.", "pos": 1},
            {"type": "learn", "title": "Order and size",
             "html": "<p>Now the boxes. Put the most important field at the top, and make sure that you can read every value.</p><!--term-->"
                     "<p>Try it:</p><ol><li>Look at the box of <strong>Species</strong>. Hazel is a guinea pig, but the box cuts off the word.</li><li>Click the box. Drag the red edge to the right, or click <strong>Wider</strong>, until you can read it all.</li><li>Drag the box <strong>AnimalName</strong> to the top, or select it and click <strong>Move up</strong>.</li><li>Save the form.</li></ol>",
             "terms": [term("Text box")], "image": img("wide-enough-for-the-longest-value"),
             "base": rescue(form("Animal form", "Age", ["Species", {"width": 5}], "AnimalName", title="Our animals", view="layout"), keep=["AnimalName", "Species", "Age"], open="Animal form", at=7),
             "after": "<p>Check more than one record. A box can be fine for \u201cDog\u201d and too small for \u201cGuinea pig\u201d.</p>",
             "access": LAY, "cheat": [{"code": "Layout View", "say": "Change how the form looks"}, {"code": "Drag a box", "say": "Moves it"}, {"code": "Drag the right edge", "say": "Makes the box wider or narrower"}, {"code": "Delete", "say": "Takes the selected box off the form"}], "remember": REM[4]},
            {"type": "quiz", "title": "Predict the result", "ask": "You move the box Age to the top of this form and save it. You do nothing else. What is different in the table Animals?", "base": rescue(form("Animal form", "AnimalName", "Species", "Age", title="Our animals"), keep=["AnimalName", "Species", "Age"], rows=A[:4]),
             "options": ["Nothing", "Age is the first field", "The records are sorted by age", "The other fields are gone"], "answer": 0, "explain": "Layout View changes the form only. The table keeps its own order.", "pos": 3},
            {"type": "fill", "ask": "Complete the sentences about Layout View.", "code": ["The [[title]] is at the top.", "The [[label]] is beside the box.", "The [[text box]] shows", "the value of the field."], "extra": ["record", "ribbon"],
             "explain": "A clear title and clear labels help people to type the right thing in the right box."},
            {"type": "code", "title": "Find the mistake: What does it say?",
             "html": "<p>Nobody understands this form. The label <strong>Sp</strong> is too short, and the box beside it cuts off the word <strong>Guinea pig</strong>.</p><p>In Layout View, change the label to <strong>Species</strong> and make the box wide enough. Then <strong>save</strong> the form.</p>",
             "base": rescue(form("Animal form", ["AnimalName", {"label": "Name"}], ["Species", {"label": "Sp", "width": 5}], "Age", title="Our animals"), keep=["AnimalName", "Species", "Age"], open="Animal form", at=7), "hint": "Click Layout View first. Select the box of Species and click Wider until you can read Guinea pig.",
             "checks": [labels({"Species": "Species"}, "Animal form"), wide("Species", name="Animal form"), saved("Animal form")], "solution": ["[Go to Layout View]", "Box Species: Label = Species, Width = 13", "[Save Animal form]"]},
            {"type": "code", "title": "Your turn: a tidy form for the front desk",
             "html": "<p>This form comes from the Form tool. Make it better in Layout View, and save it:</p><ul><li>the title is <strong>Animals at Willow Lane</strong></li><li>the label of AnimalName is <strong>Name</strong></li><li>people do not need <strong>AnimalID</strong>, so take that box off the form</li><li>the order is <strong>AnimalName</strong>, <strong>Species</strong>, <strong>Age</strong>, <strong>Fee</strong></li></ul>",
             "base": rescue(form("Front desk", "AnimalID", "Fee", "AnimalName", "Species", "Age", title="Animals", view="layout"), keep=["AnimalName", "Species", "Age", "Fee"], open="Front desk"), "hint": "Click the box of AnimalID and press Delete. Then move Fee down, under Age.",
             "checks": [titled("Animals at Willow Lane", "Front desk"), labels({"AnimalName": "Name"}, "Front desk"), on_form("AnimalName", "Species", "Age", "Fee", name="Front desk", order=True), saved("Front desk")],
             "solution": ["Form title: Animals at Willow Lane", "[Delete box AnimalID]", "Box AnimalName: Label = Name", "[Move box Fee to 4]", "[Save Front desk]"]},
        ]})

    # ---------- Lesson 5 ----------
    entry = form("Animal form", ["AnimalID", {"label": "Number"}], ["AnimalName", {"label": "Name"}], "Species", "Age", "Fee", title="Our animals")
    keep = ["AnimalName", "Species", "Age", "Fee"]
    out.append({
        "id": "add-and-find-records", "title": "Add and Find Records with a Form",
        "summary": "Start a new record without changing an old one, and jump to the record you need.",
        "steps": [
            {"type": "learn", "title": "Start with an empty record",
             "html": "<p>When you open a form, it shows record 1. That record belongs to Biscuit! Before you type a new animal, you need an empty record.</p><!--term-->"
                     "<p>Try it:</p><ol><li>Click the button with the <strong>star</strong> at the bottom. All the boxes are empty.</li><li>Type <strong>Juno</strong>, <strong>Dog</strong>, <strong>3</strong> and <strong>80</strong>. Use <kbd>Tab</kbd> to go to the next box. Access fills in the number for you.</li><li>Open the table. Is Juno there?</li></ol>",
             "terms": [term("New (blank) record button")], "image": img("new-record-before-you-type"), "base": rescue(entry, keep=keep, open="Animal form"),
             "after": "<p>Juno is record 9, at the end of the table. The record was saved when you went to another object.</p>"},
            {"type": "quiz", "ask": "The form shows Biscuit. You do not click New. You type Poppy in the box Name and go to the next record. What happens?", "options": ["Biscuit is called Poppy now", "There is a new record for Poppy", "Access puts Poppy after Biscuit", "Nothing, the form is only for reading"], "answer": 0,
             "explain": "You typed in the record of Biscuit, so you changed it. Press Esc before you leave the record to undo this.", "pos": 2},
            {"type": "learn", "title": "Jump to a record",
             "html": "<p>With 8 records you can click the arrows. With 800, you need something faster.</p><!--term--><p>Try it:</p><ol><li>Type <strong>haz</strong> in the box <strong>Search</strong>. Where does the form go?</li><li>Take the word away and type <strong>rabbit</strong>. You see the first rabbit.</li><li>Press <kbd>Enter</kbd> to go to the next one.</li></ol>",
             "terms": [term("Search box")], "image": img("search-box-goes-to-the-first-match"), "base": rescue(entry, keep=keep, open="Animal form"),
             "after": "<p>haz finds Hazel. You do not have to type the whole word, and capital letters do not matter. The other records are not hidden. This is not a filter.</p>",
             "access": ADD, "cheat": [{"code": "Button with a star", "say": "Opens an empty record"}, {"code": "Search", "say": "Goes to the first match while you type"}, {"code": "Esc", "say": "Undoes the change before you leave the record"}], "remember": REM[5]},
            {"type": "quiz", "title": "Predict the result", "ask": "You open a form for this table and type cat in the Search box. Which record do you see?", "base": rescue(keep=["AnimalName", "Species", "Age"], rows=A[:6]), "options": ["Misty", "Smudge", "Misty and Smudge together", "Biscuit"], "answer": 0,
             "explain": "Two animals are cats. The Search box goes to the first match, and that is Misty.", "pos": 0},
            {"type": "fill", "ask": "Complete the sentences.", "code": ["To add a record, click", "the button with the [[star]].", "To find a record, type", "in the [[Search]] box.", "To undo, press [[Esc]]."], "extra": ["arrow", "F11"],
             "explain": "First look at the record number. Then type."},
            {"type": "code", "title": "Find the mistake: Biscuit is gone",
             "html": "<p>A new goat came in. A volunteer opened the form and typed the facts at once, over the record of <strong>Biscuit</strong>.</p><p>Use the form:</p><ol><li>Put Biscuit back in record 1: <strong>Biscuit</strong>, <strong>Dog</strong>, <strong>4</strong> years old, <strong>$90</strong>.</li><li>Add the goat as a <strong>new record</strong>: <strong>Poppy</strong>, <strong>Goat</strong>, <strong>2</strong> years old, <strong>$50</strong>.</li></ol>",
             "base": rescue(entry, keep=keep, change={1: {"AnimalName": "Poppy", "Species": "Goat", "Age": 2, "Fee": 50}}, open="Animal form"), "hint": "Type over all four boxes of record 1. Then click the button with the star and type the facts about Poppy.",
             "checks": [chk("record", "Record 1 is Biscuit again: Dog, 4, $90", "Look at record 1 again. There is still something wrong: {got}.", find={"AnimalID": 1}, is_={"AnimalName": "Biscuit", "Species": "Dog", "Age": 4, "Fee": 90}),
                        chk("record", "Poppy is a new record: Goat, 2, $50", "Look at the record of Poppy: {got}.", find={"AnimalName": "Poppy"}, is_={"Species": "Goat", "Age": 2, "Fee": 50}), chk("records", "There are 9 records", "There should be 9 records. Now there are {got}.", is_=9), rest(1)],
             "solution": ["Record 1: AnimalName = Biscuit, Species = Dog, Age = 4, Fee = 90", "New record: AnimalName = Poppy, Species = Goat, Age = 2, Fee = 50"]},
            {"type": "code", "title": "Your turn: one in, one changed",
             "html": "<p>Use the form for two jobs:</p><ol><li>Find <strong>Smudge</strong> with the Search box. He had his birthday, so change his <strong>Age</strong> to <strong>10</strong>.</li><li>Add a new animal: <strong>Fern</strong>, a <strong>Rabbit</strong>, <strong>1</strong> year old, with a fee of <strong>$25</strong>.</li></ol>",
             "base": rescue(entry, keep=keep, open="Animal form"), "hint": "Type smu in the Search box. After you change the age, click the button with the star.",
             "checks": [rec("Smudge", "Age", 10, "Smudge is 10"), chk("record", "Fern is a new record: Rabbit, 1, $25", "Look at the record of Fern: {got}.", find={"AnimalName": "Fern"}, is_={"Species": "Rabbit", "Age": 1, "Fee": 25}), chk("records", "There are 9 records", "There should be 9 records. Now there are {got}.", is_=9), rest(6)],
             "solution": ["[Search for Smudge]", "Record 6 (Smudge): Age = 10", "New record: AnimalName = Fern, Species = Rabbit, Age = 1, Fee = 25"]},
        ]})

    # ---------- Lesson 6 ----------
    out.append({
        "id": "section-7-quiz-and-project", "title": "Section 7 Quiz and Project",
        "summary": "Check what you know about forms, then make a booking form for a pet sitter.",
        "steps": [
            {"type": "learn", "title": "Which button do I need?",
             "html": "<p>Before you start, ask yourself:</p><ul><li>Do you want <strong>all</strong> the fields? Use <strong>Form</strong>.</li><li>Do you want to <strong>choose</strong> the fields? Use the <strong>Form Wizard</strong>.</li><li>Do you want to <strong>change how it looks</strong>? Use <strong>Layout View</strong>.</li><li>Do you want to <strong>work with the records</strong>? Use <strong>Form View</strong>.</li></ul>",
             "image": img("which-form-button-do-i-need"), "base": rescue(open="Animals"), "after": "<p>Try each button once here before you start the quiz.</p>"},
            {"type": "quiz", "ask": "Where does the data go that you type in a form?", "options": ["Into the table", "Into the form", "Into a query", "Into the label"], "answer": 0, "explain": "A form has no data of its own. It writes what you type in the table.", "pos": 1},
            {"type": "quiz", "ask": "You want a form with 3 of the 9 fields of a table. What is the quickest way?", "options": ["Create > Form Wizard", "Create > Form", "Create > Table Design", "Create > Query Design"], "answer": 0, "explain": "In the wizard you choose the fields. The Form tool takes all 9.", "pos": 3},
            {"type": "quiz", "ask": "If you change a label on a form, the field in the table gets a new name too.", "options": ["True", "False"], "answer": 1, "explain": "False. A label is only text on the form."},
            {"type": "quiz", "ask": "In which view do you move the boxes of a form?", "options": ["Layout View", "Form View", "Datasheet View", "Report View"], "answer": 0, "explain": "Layout View is for changing how the form looks. Form View is for using it.", "pos": 0},
            {"type": "quiz", "ask": "Which form shows many records in rows?", "options": ["Tabular", "Columnar", "Blank", "Default"], "answer": 0, "explain": "Tabular is like a table: each record has its own row.", "pos": 2},
            {"type": "quiz", "ask": "What do you do first when you want to add a record with a form?", "options": ["Click New (blank) record", "Type over record 1", "Click the label", "Close the table"], "answer": 0, "explain": "You need an empty record, or you change the one on the screen.", "pos": 1},
            {"type": "quiz", "ask": "A form for new customers has no box for a required field. What happens?", "options": ["Nobody can save a new record", "Access fills in the field", "The field is deleted", "The form does not open"], "answer": 0, "explain": "The table stops a record when a required field is empty. So put every required field on the form.", "pos": 3},
            {"type": "fill", "ask": "Complete the sentences.", "code": ["use the form: [[Form]] View", "change its look:", "[[Layout]] View", "go to the first match:", "[[Search]] box"], "extra": ["Design", "Title"], "explain": "To save the form after a change, press Ctrl + S."},
            {"type": "code", "project": True, "title": "Project: Pet sitter bookings",
             "html": "<p>Marta looks after pets when their owners are away. She writes her bookings in a table, but it is hard to read on a busy day. Make a form for her.</p>"
                     "<ol><li>Make a form with <strong>all the fields</strong> of the table <strong>Bookings</strong>. Save it as <strong>Booking form</strong>.</li><li>Change the title to <strong>Pet sitter bookings</strong>.</li>"
                     "<li>Change the label PetName to <strong>Name of pet</strong>, and the label StartDate to <strong>First day</strong>.</li><li>Put <strong>Owner</strong> above PetName, just under BookingID.</li><li>One owner has a very long name. Make the box of <strong>Owner</strong> wide enough. Save the form again.</li>"
                     "<li>In Form View, add a booking: owner <strong>Priya Shah</strong>, pet <strong>Luna</strong>, a <strong>Cat</strong>, first day <strong>14-Aug-2026</strong>, <strong>5</strong> days.</li><li>Find the booking of <strong>Coco</strong>. Her owner stays away longer. Change Days to <strong>6</strong>.</li></ol>",
             "base": {"file": "pet-sitter", "form": True, "tables": [BOOKINGS], "open": "Bookings"},
             "hint": "Do the design first: Form, then the title, labels, order and size in Layout View. The longest name of an owner has 28 characters. Save, click Form View, and only then add and change the bookings.",
             "checks": [saved("Booking form"), titled("Pet sitter bookings", "Booking form"), labels({"PetName": "Name of pet", "StartDate": "First day"}, "Booking form"), on_form("BookingID", "Owner", "PetName", "PetType", "StartDate", "Days", name="Booking form", order=True), wide("Owner", name="Booking form"),
                        chk("record", "There is a booking for Luna: Priya Shah, Cat, 14-Aug-2026, 5 days", "Look at the booking for Luna: {got}.", find={"PetName": "Luna"}, is_={"Owner": "Priya Shah", "PetType": "Cat", "StartDate": "2026-08-14", "Days": 5}),
                        chk("record", "The booking of Coco is for 6 days", "Days should be 6 for Coco. Now it is: {got}.", find={"PetName": "Coco"}, is_={"Days": 6}),
                        chk("unchanged", "The other bookings are the same as before", "Something else changed too: look at {got}. Press Ctrl + Z to undo, or click Reset database to start again.", **{"except": [{"BookingID": 6}]}), chk("records", "There are 9 bookings", "There should be 9 bookings. Now there are {got}.", is_=9)],
             "solution": ["[Create a form for Bookings]", "Form title: Pet sitter bookings", "Box PetName: Label = Name of pet", "Box StartDate: Label = First day", "[Move box Owner to 2]", "Box Owner: Width = 30", "[Save Form1 as Booking form]", "[Go to Form View]",
                          "New record: Owner = Priya Shah, PetName = Luna, PetType = Cat, StartDate = 14-Aug-2026, Days = 5", "[Search for Coco]", "Record 6 (Coco): Days = 6"]},
            {"type": "learn", "title": "Now try it in Access", "practice": True,
             "html": "<p>Now make the same form in the real program. You need a Windows computer with Access. If you do not have one, you can go on to the next section.</p>"
                     "<p><strong>Start:</strong> open the practice file in Access. If a yellow bar says that macros are blocked, click <strong>Enable Content</strong>, or close the bar. There are no macros in this file. Choose <strong>File</strong> &gt; <strong>Save As</strong> &gt; <strong>Save Database As</strong>, click <strong>Save As</strong> and give the copy the name <strong>my-bookings</strong>.</p>"
                     "<p><strong>Part 1: make the form</strong></p><ol><li>Click the table <strong>Bookings</strong> once. Choose <strong>Create</strong> &gt; <strong>Form</strong>.</li><li>Press <kbd>Ctrl</kbd> + <kbd>S</kbd> and type the name <strong>Booking form</strong>.</li></ol>"
                     "<p><strong>Part 2: change the layout</strong></p><ol><li>The form is in Layout View. Double-click the title and type <strong>Pet sitter bookings</strong>.</li><li>Change the labels to <strong>Name of pet</strong> and <strong>First day</strong>.</li><li>Click the box of Owner and drag it up, until it is under BookingID.</li>"
                     "<li>The boxes are very wide in Access. Drag the right edge of a box to make them narrower. Go to record 4, and check that you can still read the longest owner's name.</li><li>Save the form.</li></ol>"
                     "<p><strong>Part 3: use the form</strong></p><ol><li>Choose <strong>Home</strong> &gt; <strong>View</strong> &gt; <strong>Form View</strong>.</li><li>Click the button with the star and add the booking for <strong>Luna</strong>.</li><li>Type <strong>Coco</strong> in the Search box, and change Days to <strong>6</strong>.</li><li>Open the table Bookings. Are both changes there?</li></ol>"
                     "<p>The model answer is a PDF. It shows the finished form, and the two records that you should see in the table.</p>"},
        ]})
    return out


BF = [["BookingID", "auto"], ["PetName", "text"], ["PetType", "text"], ["Owner", "text"], ["StartDate", "date"], ["Days", "number"]]
BK = [[1, "Bella", "Dog", "Tom Reed", "2026-07-04", 7], [2, "Oscar", "Cat", "Lena Fox", "2026-07-06", 3], [3, "Kiwi", "Parrot", "Sam Cole", "2026-07-11", 14], [4, "Ziggy", "Dog", "Alexandra Papadopoulos-Smith", "2026-07-18", 2],
      [5, "Nibbles", "Hamster", "Ruth Bell", "2026-07-25", 10], [6, "Coco", "Rabbit", "Dev Patel", "2026-08-01", 4], [7, "Max", "Dog", "Tom Reed", "2026-08-03", 5], [8, "Shelly", "Tortoise", "Nina Grant", "2026-08-08", 21]]
BOOKINGS = table("Bookings", BF, *BK)
BOOKING_FORM = form("Booking form", "BookingID", ["Owner", {"width": 30}], ["PetName", {"label": "Name of pet"}], "PetType", ["StartDate", {"label": "First day"}], "Days", of="Bookings", title="Pet sitter bookings")
BOOKINGS_DONE = table("Bookings", BF, *[[*r[:5], 6] if r[0] == 6 else r for r in BK], [9, "Luna", "Cat", "Priya Shah", "2026-08-14", 5])

if __name__ == "__main__":
    data = lessons()
    (PC / "section-7.json").write_text(json.dumps({"lessons": data}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    steps = [s for les in data for s in les["steps"]]
    print("wrote section-7.json:", len(data), "lessons,", len(steps), "steps,", sum(s["type"] == "code" for s in steps), "tasks")
