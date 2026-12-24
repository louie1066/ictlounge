"""Builds content/access-course/notes-7.json (Access Basic, Section 7 notes). Run: python3 scripts/make_access_notes7.py
Each practice task has a starting database, "do" (the steps, as in a lesson's solution) and the finished tables and forms; scripts/test_access_tasks.js compares them."""
import json

from make_access_section1 import PC, img, table
from make_access_section7 import ADD, LAY, ONE, OPEN, REM, T, WIZ, form


def terms(*words):
    return [{"term": w, "say": T[w]} for w in words]


def task(level, title, html, starter, explain, do, solution):
    return {"level": level, "title": title, "task": html, "starter": starter, "explain": explain, "do": do, "solution": solution}


F = [["OrderID", "auto"], ["Customer", "text"], ["Cake", "text"], ["PickUpDay", "date"], ["Price", "money"], ["Paid", "yesno"]]
R = [[1, "Maya", "Lemon", "2026-09-04", 24, True], [2, "Jonas", "Carrot", "2026-09-05", 26, False], [3, "Aisha", "Chocolate and orange", "2026-09-05", 32, False], [4, "Peter", "Lemon", "2026-09-09", 24, True], [5, "Ling", "Apple", "2026-09-12", 22, False], [6, "Rosa", "Chocolate", "2026-09-18", 30, False]]


def shop(*forms, rows=R, **kw):   # the orders of a cake shop
    return {"file": "cake-shop", "form": True, "tables": [table("Orders", F, *rows)], **({"forms": list(forms)} if forms else {}), "open": "", **kw}


def order(name, *boxes, **kw):
    return form(name, *boxes, of="Orders", **kw)


def changed(n, **new):   # the rows, with new values in the order n
    names = [f[0] for f in F]
    return [[new.get(k, v) for k, v in zip(names, r)] if r[0] == n else r for r in R]


ORDER = order("Order form", "Customer", "Cake", "PickUpDay", "Price", "Paid", title="Cake orders")
WIDE = [[f[0], {"width": 24}] for f in F[:5]] + ["Paid"]   # the boxes that the Form tool makes
C = []
C.append({
    "id": "why-use-a-form", "lesson": "why-use-a-form", "title": "Why use a form",
    "intro": "<p>A <strong>form</strong> shows the data of a table in boxes with labels. Most forms show one record at a time, so you do not look at the wrong row.</p><p>The data stays in the table. When you type in a form, Access writes it in the table.</p><p>These notes use the orders of a cake shop.</p>",
    "terms": terms("Form", "Data entry"),
    "steps": ["Open the form from the Navigation Pane.", "Use the arrows at the bottom to go to a record.", "Click a box and type. Press <kbd>Tab</kbd> to go to the next box.", "Go to another record. Now the change is saved in the table."],
    "access": OPEN, "images": [img("datasheet-or-form"), img("form-and-table-share-the-data")],
    "example": {"title": "The same order, two windows", "intro": "<p>Go to the order of Jonas in this form and put a tick in <strong>Paid</strong>. Go to the next record, and then open the table <strong>Orders</strong>.</p>", "base": shop(ORDER, open="Order form"),
                "explain": ["Jonas is record 2.", "In the table, his order has a tick now.", "You did not save the form. Access saves a record when you leave it."]},
    "mistakes": [{"wrong": "Typing before you look at the record", "why": "You can change the wrong customer.", "right": "Read the name first, then type"}, {"wrong": "Deleting the table, because \u201cthe form has the data\u201d", "why": "The form is only a window. With no table, there is no data.", "right": "Keep the table"}],
    "practice": [
        task("Easy", "Ling paid", "<p>Use the form. <strong>Ling</strong> came to the shop and paid. Put a tick in <strong>Paid</strong>.</p>", shop(ORDER, open="Order form"), "<p>Ling is record 5. Click the tick box, and go to another record.</p>", ["Record 5 (Ling): Paid = Yes"], shop(ORDER, rows=changed(5, Paid=True))),
        task("Medium", "A different cake", "<p>Use the form. <strong>Rosa</strong> wants a <strong>Carrot</strong> cake in place of a chocolate cake. The price is <strong>$26</strong>.</p>", shop(ORDER, open="Order form"), "<p>Rosa is record 6. Change Cake and Price.</p>", ["Record 6 (Rosa): Cake = Carrot, Price = 26"], shop(ORDER, rows=changed(6, Cake="Carrot", Price=26)))],
    "remember": REM[1]})
C.append({
    "id": "make-a-form-with-one-click", "lesson": "make-a-form-with-one-click", "title": "Make a form with one click",
    "intro": "<p>The button <strong>Form</strong> makes a form with a box for every field of a table. It opens in Layout View. To work with the records, change to <strong>Form View</strong>.</p><p>A new form is not saved yet. Give it a name.</p>",
    "terms": terms("Form tool", "Form View"),
    "steps": ["Click the table in the Navigation Pane.", "Choose <strong>Create</strong> &gt; <strong>Form</strong>.", "Press <kbd>Ctrl</kbd> + <kbd>S</kbd> and type a name.", "Click <strong>Form View</strong> to use the form."],
    "access": ONE, "images": [img("form-in-one-click"), img("the-parts-of-a-form")],
    "example": {"title": "One click", "intro": "<p>Click the table <strong>Orders</strong>, and then click <strong>Form</strong>. How many boxes are there?</p>", "base": shop(),
                "explain": ["There are 6 fields, so you get 6 boxes. Paid is a tick box.", "The title is the name of the table.", "If you close the form and choose No, it is gone. The orders are still in the table."]},
    "mistakes": [{"wrong": "Clicking Form with no table selected", "why": "Access does not know which data you want.", "right": "Click the table first"}, {"wrong": "Closing the form and choosing No", "why": "Then the new form is lost.", "right": "Press Ctrl + S and type a name"}],
    "practice": [
        task("Easy", "Save it", "<p>This new form is not saved. Save it as <strong>Order card</strong>.</p>", shop(order("Form1", title="Orders", view="layout", unsaved=True), open="Form1"), "<p>Press Ctrl + S, type the name and click OK. The form is in the Navigation Pane now.</p>", ["[Save Form1 as Order card]"], shop(order("Order card", title="Orders"))),
        task("Medium", "Make it yourself", "<p>Make a form with all the fields of the table <strong>Orders</strong>. Save it as <strong>All orders</strong>, and open it in Form View.</p>", shop(), "<p>Click Orders, click Form, save, and click Form View.</p>", ["[Create a form for Orders]", "[Save Form1 as All orders]", "[Go to Form View]"], shop(order("All orders", *WIDE, title="Orders")))],
    "remember": REM[2]})
C.append({
    "id": "form-wizard", "lesson": "form-wizard", "title": "Choose the fields with the Form Wizard",
    "intro": "<p>The <strong>Form Wizard</strong> asks three questions: which fields, which layout, and which title. It saves the form for you.</p><p>Choose <strong>Columnar</strong> to work with one record, and <strong>Tabular</strong> to compare many records.</p>",
    "terms": terms("Form Wizard", "Columnar", "Tabular"),
    "steps": ["Choose <strong>Create</strong> &gt; <strong>Form Wizard</strong>.", "Choose the table. Double-click the fields in the order that you want.", "Choose the layout.", "Type a title and click <strong>Finish</strong>."],
    "access": WIZ, "images": [img("form-wizard-steps"), img("columnar-or-tabular"), img("required-fields-on-the-form")],
    "example": {"title": "The list on the wall", "intro": "<p>The baker needs only the cake and the day. Open the two forms. Which one is better for a list on the wall?</p>", "base": shop(order("Baker card", "Cake", "PickUpDay"), order("Baker list", "Cake", "PickUpDay", layout="tabular"), open="Baker card"),
                "explain": ["Baker card is columnar: one cake at a time.", "Baker list is tabular. The baker sees all the cakes, so it is better here.", "The other fields are still in the table."]},
    "mistakes": [{"wrong": "A form for new orders with no box for a required field", "why": "Access cannot save the new record.", "right": "Put every required field on the form"}, {"wrong": "Tabular with 12 fields", "why": "The rows are too wide for the screen.", "right": "Columnar for many fields"}],
    "practice": [
        task("Easy", "Who comes when?", "<p>Use the Form Wizard. Choose <strong>Customer</strong> and <strong>PickUpDay</strong>, the layout <strong>Tabular</strong>, and the title <strong>Pick-up list</strong>.</p>", shop(open="Orders"), "<p>You see all 6 customers in rows, with their days.</p>", ["[Form Wizard: Orders; Customer, PickUpDay; Tabular; Pick-up list]"], shop(order("Pick-up list", "Customer", "PickUpDay", layout="tabular"))),
        task("Medium", "At the till", "<p>The person at the till looks at <strong>one order</strong> at a time. Make a form with <strong>Customer</strong>, <strong>Price</strong> and <strong>Paid</strong>, in this order. The title is <strong>Till form</strong>. Which layout do you need?</p>", shop(open="Orders"), "<p>One order at a time is Columnar.</p>", ["[Form Wizard: Orders; Customer, Price, Paid; Columnar; Till form]"], shop(order("Till form", "Customer", "Price", "Paid")))],
    "remember": REM[3]})
C.append({
    "id": "change-the-layout", "lesson": "change-the-layout", "title": "Change the layout",
    "intro": "<p>In <strong>Layout View</strong> you see real data while you change the form. You can change the title and the labels, move the boxes, make them wider or narrower, and delete a box.</p><p>Nothing in the table changes: not the field names, not the order, and not the data.</p>",
    "terms": terms("Layout View", "Text box", "Label", "Form title"),
    "steps": ["Open the form and click <strong>Layout View</strong>.", "Click the title or a label and type. (In Access, double-click it.)", "Drag a box to move it.", "Find the longest value. Drag the right edge of the box until you can read it all.", "Save the form."],
    "access": LAY, "images": [img("a-label-is-not-the-field-name"), img("wide-enough-for-the-longest-value"), img("drag-a-box-to-move-it")],
    "example": {"title": "A long cake", "intro": "<p>Look at the box of <strong>Cake</strong>. Aisha ordered a cake with a long name. Make the box wider until you can read it.</p>", "base": shop(order("Order form", "Customer", ["Cake", {"width": 8}], "Price", title="Cake orders", view="layout"), open="Order form", at=3),
                "explain": ["The cake is Chocolate and orange. It has 20 characters.", "The box was fine for Lemon, so check the longest value.", "Two changes too many? Click Undo."]},
    "mistakes": [{"wrong": "Renaming the field in the table to get a nicer label", "why": "Queries and other forms use the field name.", "right": "Change the label on the form"}, {"wrong": "Deleting a box and thinking that the data is gone", "why": "The box is only on the form.", "right": "The field is still in the table"}],
    "practice": [
        task("Easy", "Better words", "<p>Change the title to <strong>Cake orders</strong> and the label of PickUpDay to <strong>Pick-up day</strong>. Save the form.</p>", shop(order("Order form", "Customer", "Cake", "PickUpDay", title="Orders", view="layout"), open="Order form"), "<p>Click the words and type. Then press Ctrl + S.</p>", ["Form title: Cake orders", "Box PickUpDay: Label = Pick-up day", "[Save Order form]"], shop(order("Order form", "Customer", "Cake", ["PickUpDay", {"label": "Pick-up day"}], title="Cake orders"))),
        task("Medium", "A better order", "<p>This form starts with the price. Put the boxes in this order: <strong>Customer</strong>, <strong>Cake</strong>, <strong>Price</strong>. Delete the box of <strong>OrderID</strong>. Save the form.</p>", shop(order("Order form", "Price", "OrderID", "Customer", "Cake", title="Cake orders", view="layout"), open="Order form"), "<p>Click OrderID and press Delete. Then move Price to the end.</p>", ["[Delete box OrderID]", "[Move box Price to 3]", "[Save Order form]"], shop(order("Order form", "Customer", "Cake", "Price", title="Cake orders")))],
    "remember": REM[4]})
C.append({
    "id": "add-and-find-records", "lesson": "add-and-find-records", "title": "Add and find records with a form",
    "intro": "<p>The buttons at the bottom of a form belong to the records. The one with the <strong>star</strong> opens an empty record.</p><p>The <strong>Search box</strong> goes to the first match while you type. It looks in all the boxes of the form.</p>",
    "terms": terms("New (blank) record button", "Search box"),
    "steps": ["To add: click the button with the star. Check that the boxes are empty.", "Type in the boxes, and press <kbd>Tab</kbd> after each one.", "To find: type a part of the word in the <strong>Search</strong> box.", "Read the name on the form before you change something."],
    "access": ADD, "images": [img("new-record-before-you-type"), img("search-box-goes-to-the-first-match")],
    "example": {"title": "The orange cake", "intro": "<p>A customer asks about \u201cthe cake with orange\u201d. Type <strong>orange</strong> in the Search box. Then try <strong>lemon</strong>, and press <kbd>Enter</kbd> for the next match.</p>", "base": shop(ORDER, open="Order form"),
                "explain": ["orange finds the order of Aisha, record 3. A part of the value is enough.", "lemon finds Maya, and then Peter.", "All 6 orders are still there: look at the number beside the arrows."]},
    "mistakes": [{"wrong": "Typing a new order over record 1", "why": "The order of Maya is lost.", "right": "Click the button with the star first"}, {"wrong": "Typing the order number in OrderID", "why": "It is an AutoNumber. Access fills it in.", "right": "Leave it, and type in the next box"}],
    "practice": [
        task("Easy", "A new order", "<p>Use the form to add an order: <strong>Emil</strong>, <strong>Apple</strong>, <strong>19-Sep-2026</strong>, <strong>$22</strong>. He has not paid yet.</p>", shop(ORDER, open="Order form"), "<p>Click the star, type in the first four boxes, and leave Paid with no tick. This is record 7.</p>", ["New record: Customer = Emil, Cake = Apple, PickUpDay = 19-Sep-2026, Price = 22"], shop(ORDER, rows=[*R, [7, "Emil", "Apple", "2026-09-19", 22, False]])),
        task("Medium", "One day later", "<p>Find the order of <strong>Peter</strong> with the Search box. He comes one day later: change PickUpDay to <strong>10-Sep-2026</strong>.</p>", shop(ORDER, open="Order form"), "<p>Type pet in the Search box. You see record 4. Then change the date.</p>", ["[Search for Peter]", "Record 4 (Peter): PickUpDay = 10-Sep-2026"], shop(ORDER, rows=changed(4, PickUpDay="2026-09-10")))],
    "remember": REM[5]})

if __name__ == "__main__":
    (PC / "notes-7.json").write_text(json.dumps({
        "title": "Section 7 Notes: Forms",
        "summary": "Detailed notes for Access Basic Section 7: why to use a form, the Form tool, the Form Wizard, Layout View, labels and box sizes, and how to add and find records, with diagrams, databases to try and practice tasks.",
        "concepts": C}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print("wrote notes-7.json:", len(C), "concepts,", sum(len(c["practice"]) for c in C), "practice tasks")
