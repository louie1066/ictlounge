"""Builds content/excel-advanced/notes-6.json (Excel Advanced, Section 6 notes). Run: python3 scripts/make_excel_advanced_notes6.py  (after make_excel_advanced_section6.py)
Reuses the approved key word cards, Remember sentences and boxes from make_excel_advanced_section6.py, and the lesson pictures. Its data is different from the
lessons'. Each practice solution is worked out by the page engine (needs node), so the notes cannot disagree with the sheets."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_excel_advanced_section1 import XC, col  # noqa: E402
from make_excel_advanced_notes1 import solve  # noqa: E402
from make_excel_advanced_section6 import T, REM, OPEN_BOX, EXAM_IMPORT, SPLIT_BOX, PV_BOX, REP_BOX, DUP_BOX, CON_BOX, table, filled, down, data, txt, second  # noqa: E402

LESSONS = {les["id"]: les for les in json.loads((XC / "section-6.json").read_text(encoding="utf-8"))["lessons"]}


def terms(*words):
    return [{"term": w, "say": T[w][0], "eg": T[w][1]} | ({"mark": T[w][2]} if T[w][2] else {}) for w in words]


def task(level, title, text, starter, lines, explain, shows):
    return {"level": level, "title": title, "task": text, "starter": starter, "solution": solve(starter, lines, shows), "explain": explain}


def concept(lesson, title, intro, words, steps, excel, example, mistakes, tasks, remember):
    return {"id": lesson, "lesson": lesson, "title": title, "intro": intro, "terms": terms(*words), "steps": steps,
            "images": [st["image"] for st in LESSONS[lesson]["steps"] if "image" in st], "excel": excel,
            "example": {"title": example[0], "intro": example[1], "sheet": example[2], "explain": example[3]},
            "mistakes": [{"wrong": w, "why": y, "right": r} for w, y, r in mistakes], "practice": tasks, "remember": [REM[k] for k in remember]}


FILES = ["Song;Artist;Minutes", "Blue Van;Tin Roof;3", "Slow Rain;Nomi;5", "Paper Sun;Tin Roof;4"]
PHONES = ["Shop,Phone,Opened", "Bakery,0288,14/02/2025", "Florist,0291,03/09/2024"]
FEEFX = '=XLOOKUP(A{r},Keys!$A$2:$A$3,Keys!$B$2:$B$3,"No key")'

CONCEPTS = [
    concept("import-a-text-file", "Import a text file",
            "<p>A text file keeps its fields apart with a delimiter. Excel uses the delimiter to put each field in its own column.</p>",
            ["Text file (.txt)", "Field", "Delimiter", "Text Import Wizard"],
            ["Look at the file. What is between the fields?", "Open the .txt file in Excel.", "Choose the delimiter and take the tick off the others.", "Check the preview.", "Click Finish, then save as .xlsx."],
            OPEN_BOX,
            ("A playlist", "<p>Click <strong>Open songs.txt</strong>, choose <strong>Semicolon</strong> and click <strong>Finish</strong>.</p>", txt("songs.txt", FILES, 4, {"A": 92, "B": 84, "C": 76}),
             ["Each line has two semicolons, so there are three fields.", "Blue Van stays in one cell, because Space is not ticked."]),
            [("Ticking Space for the line Blue Van;Tin Roof;3", "Blue and Van go in two columns.", "Tick only Semicolon"), ("Clicking Finish with one column in the preview", "The delimiter is wrong, so nothing is split.", "Try another delimiter first")],
            [task("Easy", "The seed packets", "<p>Import <strong>seeds.txt</strong>, so that each field is in its own column.</p>", txt("seeds.txt", ["Seed/Colour/Weeks", "Tomato/Red/10", "Pea/Green/9"], 4, {"A": 80, "B": 72, "C": 68}), ["Import: Other /"],
                  "<p>The delimiter is /. Type it in the <strong>Other</strong> box and take the tick off Tab.</p>", {"A2": "Tomato", "B2": "Red", "C3": "9"})], (1, 2, 3)),
    concept("choose-the-column-types", "Choose the column types",
            "<p>During an import, you tell Excel what each column holds. This is the moment to save the zeros and get the dates right.</p>",
            ["Column data format", "Leading zero"],
            ["Find the codes and phone numbers. Set them to Text.", "Find the dates. Look for a number bigger than 12: that number is the day.", "Choose DMY, MDY or YMD to match the file.", "Leave the other columns as General."],
            EXAM_IMPORT,
            ("Shop phones", "<p>Click <strong>Open shops.txt</strong>. Choose <strong>Comma</strong>, set Phone to <strong>Text</strong> and Opened to <strong>Date: DMY</strong>.</p>", txt("shops.txt", PHONES, 4, {"A": 76, "B": 72, "C": 96}),
             ["14/02/2025 has 14 first, so the day is first.", "With General, 0288 would be 288, and nobody could call the bakery."]),
            [("Phone numbers as General", "Excel removes the zeros at the start.", "Phone numbers as Text"), ("12/25/2026 with DMY", "There is no month 25, so Excel cannot make a date.", "12/25/2026 with MDY")],
            [task("Medium", "The bus passes", "<p>Import <strong>passes.txt</strong>. Keep the zeros in the pass numbers. The dates have the <strong>month first</strong>.</p>", txt("passes.txt", ["Pass;Name;Ends", "00317;Uma;06/30/2027", "00042;Vic;07/05/2027"], 4, {"A": 72, "B": 64, "C": 96}),
                  ["Import: Semicolon, 1 Text, 3 Date MDY"], "<p>06/30 shows that the month is first. The sheet shows the day first, so Uma's pass ends on 30/06/2027 and Vic's on 05/07/2027.</p>", {"A2": "00317", "A3": "00042"})], (4, 5, 6)),
    concept("split-into-fields", "Split into fields",
            "<p>Text to Columns takes one column apart. Use it for a job that you do once.</p>",
            ["Text to Columns", "Destination", "Fixed width"],
            ["Check that the columns on the right are empty.", "Select the cells to split, without the heading.", "Choose Delimited, or Fixed width if there is no delimiter.", "Choose the delimiter or the position.", "Set the Destination, then click Finish."],
            SPLIT_BOX,
            ("Rooms and floors", "<p>Select <strong>A2:A4</strong> and split at the <strong>/</strong>. The Destination is <strong>B2</strong>.</p>", data(table(["Room", "Floor", "Door"], [["2/14"], ["1/03"], ["3/20"]]), 4, 5, ["split"], {"A": 64, "B": 64, "C": 64}),
             ["Set the second column to Text, or 03 becomes 3.", "Column A stays, because the Destination is B2."]),
            [("Destination A2 with data in column B", "The second part replaces the data in B.", "Destination: the first empty column"), ("Reyes, Ana split only at the comma", "There is a space before Ana.", "Tick Comma and Space, and treat them as one")],
            [task("Medium", "Dog names", "<p>Split <strong>A2:A4</strong> into the dog and its owner. Put them in columns B and C.</p>", data(table(["Tag", "Dog", "Owner"], [["Rex:Lund"], ["Bella:Costa"], ["Max:Tan"]]), 4, 5, ["split"], {"A": 96, "B": 72, "C": 72}),
                  ["Split A2:A4 by Other : to B2"], "<p>The delimiter is a colon. Type it in the Other box.</p>", {"B2": "Rex", "C2": "Lund", "C4": "Tan"}),
             task("Challenge", "Product codes", "<p>Each code has <strong>three letters</strong> and then a number. Split <strong>A2:A3</strong> into columns B and C, and keep the zeros.</p>", data(table(["Code", "Type", "Number"], [["CUP0081"], ["JUG0410"]]), 4, 4, ["split"], {"A": 88, "B": 64, "C": 72}),
                  ["Split A2:A3 at 3 to B2, 2 Text"], "<p>Use Fixed width, split after character 3, and set the second column to Text.</p>", {"B2": "CUP", "C2": "0081"})], (7, 8, 9)),
    concept("combine-fields", "Combine fields",
            "<p>Join the fields in a helper column, then turn the formulas into values.</p>",
            ["Helper column", "Paste Values"],
            ["Join the fields with & in an empty column.", "Fill the formula down.", "Copy the helper column.", "Paste Values into the same cells.", "Now you can delete the original columns."],
            PV_BOX,
            ("Street and number", "<p>Copy <strong>C2:C3</strong>, then click <strong>Paste Values</strong>. Look at the formula bar before and after.</p>", data(table(["Street", "Number", "Address"], [["Mill Lane", "4"], ["Oak Road", "19"]]) | filled("C", '=B{r}&" "&A{r}', 2, 3), 4, 4, ["pvals"], {"A": 88, "B": 72, "C": 108}, fill=True),
             ["Before, C2 holds a formula.", "After, C2 holds the text 4 Mill Lane."]),
            [("=A2&B2 for a full name", "There is no space: AnaReyes.", '=A2&" "&B2'), ("Deleting column A while C2 holds =A2&B2", "The formula shows #REF!.", "Paste the values first")],
            [task("Medium", "Exam codes", "<p>In <strong>C2:C4</strong>, join the subject and the paper with a slash, such as <strong>ICT/2</strong>. Then turn the formulas into values.</p>", data(table(["Subject", "Paper", "Code"], [["ICT", "2"], ["ART", "1"], ["BIO", "4"]]), 4, 5, ["pvals"], {"A": 76, "B": 64, "C": 76}, target=col("C", 2, 4), fill=True),
                  down("C", '=A{r}&"/"&B{r}', 2, 4) + ["Paste values C2:C4 to C2"], "<p>Type =A2&amp;\"/\"&amp;B2 and fill it down. Then copy C2:C4 and paste the values into the same place.</p>", {"C2": "ICT/2", "C4": "BIO/4"})], (10, 11)),
    concept("find-and-fix-mistakes", "Find and fix mistakes",
            "<p>Excel treats two spellings as two different things. Clean the data before you count, sort or look anything up.</p>",
            ["Data cleaning", "Inconsistent data", "Replace All"],
            ["Make a copy of the sheet.", "Open a filter list to see every spelling.", "Choose one correct spelling.", "Use Replace All for each wrong one.", "Use TRIM and Paste Values for extra spaces."],
            REP_BOX,
            ("Pets", "<p>Select <strong>A2:A6</strong>. Replace <strong>Cats</strong> with <strong>Cat</strong>, and <strong>Kitty</strong> with <strong>Cat</strong>.</p>", data(table(["Pet"], [["Cat"], ["Cats"], ["Dog"], ["Kitty"], ["Cat"]]) | {"C1": "Cats counted", "C2": '=COUNTIF(A2:A6,"Cat")'}, 4, 7, ["replace"], {"A": 76, "B": 32, "C": 116}, bold=["A1", "C1"]),
             ["Before you clean the list, the count is 2.", "After both changes, the count is 4."]),
            [("Replace No with None on the whole sheet", "Nora and November change too.", "Select the column and tick Match entire cell contents"), ("Cleaning the only copy", "If a change goes wrong later, the original is gone.", "Make a copy of the sheet first")],
            [task("Easy", "Countries", "<p>Change <strong>B2:B6</strong>, so that every row says <strong>Brazil</strong> or <strong>Peru</strong>.</p>", data(table(["Name", "Country"], [["Rui", "Brazil"], ["Ines", "BR"], ["Luz", "Peru"], ["Caio", "BR"], ["Bruna", "Brasil"]]), 4, 7, ["replace"], {"A": 72, "B": 84}),
                  ['Replace "BR" with "Brazil" in B2:B6 (whole cell)', 'Replace "Brasil" with "Brazil" in B2:B6 (whole cell)'], "<p>Match entire cell contents matters here. Without it, the BR in <strong>Br</strong>azil changes too.</p>", {"B3": "Brazil", "B6": "Brazil", "B2": "Brazil"})], (12, 13, 14)),
    concept("remove-duplicates", "Remove duplicates",
            "<p>Remove Duplicates deletes every repeat and keeps the first record. Decide first what makes two records the same.</p>",
            ["Duplicate", "Remove Duplicates", "Unique field"],
            ["Clean the data first.", "Count the rows.", "Click a cell in the table and open the tool.", "Tick a unique field, or tick every column.", "Read the message and count again."],
            DUP_BOX,
            ("Library cards", "<p>Click a cell in the table, then <strong>Remove Duplicates</strong>. Tick only <strong>Card</strong>.</p>", data(table(["Card", "Name"], [["L3", "Tess"], ["L8", "Omar"], ["L3", "Tess B."], ["L9", "Tess"]]), 4, 6, ["dups"], {"A": 64, "B": 80}),
             ["Card L3 is there twice, so its second row goes.", "The Tess with card L9 is another person. She stays."]),
            [("Ticking only Name in a list of people", "Two people with the same name become one.", "Tick the ID, or every column"), ("Removing duplicates before you clean", "Oak Rd and Oak Road both stay.", "Clean, then remove duplicates")],
            [task("Medium", "The quiz teams", "<p>Every team should be in the list once. Remove the repeats. Two teams have the same <strong>captain</strong>, and both are real.</p>", data(table(["Team", "Captain"], [["Owls", "Jude"], ["Foxes", "Mia"], ["OWLS", "Jude"], ["Hawks", "Jude"], ["Foxes", "Mia K."]]), 4, 7, ["dups"], {"A": 80, "B": 80}),
                  ["Remove duplicates A1:B6 by A"], "<p>Tick only Team. OWLS and Owls count as the same, and the first one stays.</p>", {"A2": "Owls", "A3": "Foxes", "A4": "Hawks"})], (15, 16, 17, 18)),
    concept("bring-two-sources-together", "Bring two sources together",
            "<p>To get more <strong>rows</strong>, append one list to the other. To get more <strong>columns</strong>, match the records with a lookup.</p>",
            ["Append", "Shared field", "Unmatched record"],
            ["Decide: more rows or more columns?", "More rows: check the column order, then copy the second list without its headings.", "More columns: find the shared field and check that it has the same type in both lists.", "Use a lookup with a message for missing records.", "Check from the other list too."],
            CON_BOX,
            ("Who has a key?", "<p>The formulas in C look for each number on the Keys sheet.</p>", solve(data(table(["No", "Name", "Key"], [["N1", "Ali"], ["N2", "Bea"], ["N3", "Cem"]]), 4, 5, ["pvals", "f4"], {"A": 52, "B": 64, "C": 84}, fill=True, other=second("Keys", table(["No", "Key"], [["N3", "Gym"], ["N1", "Hall"]]), 4, 5, "Staff", widths={"A": 52, "B": 64})),
                                     down("C", FEEFX, 2, 4), {"C2": "Hall", "C3": "No key", "C4": "Gym"}),
             ["The lists are in a different order. That does not matter for a lookup.", "Bea is an unmatched record."]),
            [("Matching on Name", "Two people can have the same name, and both get the first answer.", "Match on the number"), ("Pasting the headings again", "The word Name is now a record in the middle of the list.", "Copy from row 2")],
            [task("Easy", "Two stalls", "<p>Append the sales on the <strong>Stall B</strong> sheet to the list on the <strong>Stall A</strong> sheet.</p>", data(table(["Item", "Sold"], [["Cards", "12"], ["Mugs", "5"]]), 4, 6, ["pvals"], {"A": 76, "B": 64}, fill=True, other=second("Stall B", table(["Item", "Sold"], [["Bags", "7"], ["Pens", "20"]]), 4, 6, "Stall A", widths={"A": 76, "B": 64})),
                  ["Copy Stall B!A2:B3 to A4"], "<p>Copy A2:B3 on Stall B, then paste into A4 on Stall A.</p>", {"A4": "Bags", "B5": "20"}),
             task("Challenge", "Lost parcels", "<p>In <strong>B2:B4</strong>, show the shelf for each parcel from the <strong>Shelves</strong> sheet. If it is not there, show <strong>Lost</strong>. The codes are text on this sheet and numbers on the other one.</p>",
                  data(table(["Parcel", "Shelf"], [["'0072"], ["'0105"], ["'0088"]]), 4, 5, ["pvals", "f4"], {"A": 72, "B": 72}, target=col("B", 2, 4), fill=True, other=second("Shelves", table(["Parcel", "Shelf"], [["88", "D"], ["72", "A"]]), 4, 5, "Parcels", widths={"A": 72, "B": 64})),
                  down("B", '=XLOOKUP(VALUE(A{r}),Shelves!$A$2:$A$3,Shelves!$B$2:$B$3,"Lost")', 2, 4), "<p>VALUE turns the text 0072 into the number 72, so the two lists match.</p>", {"B2": "A", "B3": "Lost", "B4": "D"})], (19, 20, 21, 22)),
]


def main():
    out = {"title": "Section 6 Notes: Cleaning and Combining Data",
           "summary": "Notes for Excel Advanced Section 6: import text files, choose column types, split and combine fields, fix mistakes, remove duplicates and join two lists.",
           "concepts": CONCEPTS}
    (XC / "notes-6.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("wrote notes-6.json", len(CONCEPTS), "concepts")


if __name__ == "__main__":
    main()
