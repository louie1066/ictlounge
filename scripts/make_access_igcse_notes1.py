"""Builds content/access-igcse/notes-1.json and adds "notes" to course.json. Run after the section and course scripts: python3 scripts/make_access_igcse_notes1.py"""
import json

from make_access_igcse_section1 import PC, REM, T

# lesson id, title, intro, key words, steps, (wrong, why, right)
N = [
    ("the-database-task", "The database task", "Paper 2 gives you source files. You import, link, search and report, and you prove each step with screenshots.",
     ["Source file", "Evidence Document"], ["Read the whole task.", "Open the source files and look at them.", "Do the steps in order.", "Save a screenshot after each step."],
     ("Screenshots taken only at the end", "An early mistake is found too late, and a step is easy to miss.", "A screenshot after each step")),
    ("tables-fields-and-keys", "Tables, fields and keys", "A table has records and fields. Each field has one data type, and the primary key is different in every record.",
     ["Table structure"], ["Find the field names.", "Decide the data type of each field.", "Choose the field that is different in every record."],
     ("A price stored as Short Text", "Text cannot be added up, and it sorts in the wrong order.", "A price stored as Currency")),
    ("import-a-csv-file", "Import a CSV file", "A CSV file holds a table as plain text. The Import Text Wizard turns it into an Access table.",
     ["CSV file", "Delimiter"], ["Click External Data > New Data Source > From File > Text File.", "Choose the file and click OK.", "Keep Delimited and Comma.", "Tick First Row Contains Field Names.", "Finish the wizard and name the table."],
     ("First Row Contains Field Names left empty", "The names become a record, and the fields are called Field1, Field2.", "The box ticked")),
    ("names-and-data-types", "Field names and data types", "Field Options lets you set the name and type of each column.",
     ["Field Options", "Integer", "Decimal", "Boolean"], ["Click a column.", "Check its name against the task.", "Choose its data type.", "Do the same for every column."],
     ("Decimal values imported as Long Integer", "The part after the point is lost.", "Double for decimal values")),
    ("your-own-primary-key", "Your own primary key", "When the file has a key, choose it yourself.",
     ["Choose my own primary key"], ["Find the field that the task names as the key.", "Click Choose my own primary key.", "Pick the field from the list."],
     ("Let Access add primary key", "It adds an extra field called ID, which the task did not ask for.", "Choose my own primary key")),
    ("dates-in-the-right-order", "Dates", "Access must know whether the day or the month comes first.",
     ["Date order"], ["Look for a number above 12 in the dates.", "Click Advanced in the wizard.", "Set the Date Order.", "Check some dates after the import."],
     ("MDY used for UK dates", "Days above 12 cannot be months, so those dates are left empty.", "DMY when the day is first")),
    ("check-the-import", "Check the import", "Count the records, look for empty fields and open the errors table if there is one.",
     ["Import errors table"], ["Count the records.", "Look for empty fields.", "Open the errors table.", "Check the types in Design View."],
     ("The errors table ignored", "Some values are missing, so searches and totals are wrong.", "Each error found and fixed")),
]
concepts = [{"id": i, "lesson": i, "title": t, "intro": f"<p>{intro}</p>", "terms": [{"term": w, "say": T[w]} for w in words], "steps": steps, "images": [],
             "mistakes": [{"wrong": w, "why": y, "right": r}], "practice": [], "remember": [REM[n]]} for n, (i, t, intro, words, steps, (w, y, r)) in enumerate(N)]
data = {"title": "Section 1 Notes: Import and Set Up Tables", "summary": "Notes for Access for IGCSE ICT Section 1: importing CSV files, field names and data types, primary keys, date order and checking an import.", "concepts": concepts}
(PC / "notes-1.json").write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
course = json.loads((PC / "course.json").read_text(encoding="utf-8"))
course["sections"][0]["notes"] = "notes-1.json"
(PC / "course.json").write_text(json.dumps(course, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print("wrote notes-1.json")
