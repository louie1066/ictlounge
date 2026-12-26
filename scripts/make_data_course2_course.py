"""Writes content/data-course-2/course.json (the start page of Data Analysis Intermediate). Run: python3 scripts/make_data_course2_course.py
A section gets its lessons and notes when content/data-course-2/section-N.json exists; the others show as "Coming soon"."""
import json
from data_course2_lib import DC2

D, S = "../data-course/", "../data-course/index.html#section-"
SECTIONS = [   # title, summary, picture file, alt text
    ("From Sheet to Database", "Meet a database with 100,000 bike trips, read its tables and keys, and ask your first questions with SQL.", "section-1-sheet-to-database",
     "A spreadsheet with an arrow to a database that has three tables, trips, stations and bikes. Below them is the line SELECT, WHERE, COUNT"),
    ("Group and Compare", "Get one answer for each station or month with GROUP BY, make your own groups with CASE, and work out shares.", "section-2-group-and-compare",
     "Coloured dots are sorted into three groups. Below each group stands a column, and the tallest column belongs to the biggest group"),
    ("Join Tables Safely", "Put facts from several tables together, keep the rows that have no match, and stop a join from counting twice.", "section-3-join-tables",
     "Two overlapping circles, trips and stations, with a key where they meet. Below them is a small result table with columns from both"),
    ("Clean Data with SQL", "Profile a table, deal with empty values and duplicates, fix types and dates, and save a clean version.", "section-4-clean-data",
     "A list with badly written station names goes through a filter and comes out as a clean list with a tick"),
    ("Questions in Steps", "Break a hard question into named steps, rank rows, and follow a trend with running totals and moving averages.", "section-5-steps-and-trends",
     "Three steps, 1, 2 and 3, lead up to a line chart with a smooth trend line"),
    ("Describe Data with Statistics", "Use the median, quartiles, standard deviation and box plots, and decide if an outlier is a mistake or news.", "section-6-statistics",
     "A histogram with a tail on the right, a box plot below it, and one dot far away with a question mark"),
    ("Probability and Sampling", "Work out chances from data, spot a bad sample, and say how sure you are with a confidence interval.", "section-7-sampling",
     "A few coloured dots are taken out of a big box of dots. Below them, a line shows an estimate with a margin on both sides"),
    ("Correlation and Careful Claims", "Measure how two numbers move together, find hidden groups, and check a claim before you make it.", "section-8-correlation",
     "A scatter chart. All the dots together go up, but inside each of two groups the dots go down"),
    ("ETL, Warehouses and Lakes", "See how data travels from many systems into one place, and how a star schema keeps it easy to use.", "section-9-warehouse",
     "Three sources lead to a cleaning step and then to a star of tables: one fact table with four dimension tables around it"),
    ("Final Project: Why Are Members Leaving?", "Plan, query, test the claims and write a report. Then take the final quiz and get your certificate.", "section-10-final-project",
     "A report with a line chart that has one high point, a magnifying glass, and a certificate with a star"),
]
COURSE = {
    "title": "Data Analysis Intermediate: SQL and Statistics",
    "page_title": "Data Analysis with SQL and Statistics: Free Course",
    "intro": "Move from a spreadsheet to a real database. You ask questions of 100,000 bike trips with SQL, on the page and with instant checks. Then you use statistics to find out what your answers really mean, and what they cannot tell you. Each section ends with a project.",
    "description": "A free data analysis course for people who know the basics. Ask 100,000 bike trips questions with SQL in your browser, then check your answers with statistics.",
    "level": "Intermediate",
    "teaches": "Data analysis with SQL and statistics: tables, keys and schemas, SELECT, WHERE, ORDER BY, LIMIT, COUNT, SUM and AVG, grouping, joins, cleaning data, subqueries and window functions, quartiles and standard deviation, probability, sampling, confidence intervals, correlation, ETL, data warehouses and data lakes",
    "device_note": "Best on a tablet or computer. The lessons work on a phone too.",
    "before": "You need the ideas from <a href=\"../data-course/index.html\">Data Analysis Basic</a>. See <a href=\"#before-you-start\">Before you start</a> to check. You do not need to know any SQL: Section 1 starts from the beginning. For more practice, try <a href=\"../sql-course/index.html\">SQL Basic</a>.",
    "how": [
        "<strong>Learn:</strong> each lesson explains one idea in short steps, with a diagram. Click <strong>Try it</strong> to open the example in the editor and run it.",
        "<strong>Check:</strong> answer quick quiz questions, predict what a query will show, spot the bug and fill in the gaps as you go.",
        "<strong>Query:</strong> type SQL in the editor and press <strong>Run</strong>. <strong>Tables in this database</strong> lists every table and column. <strong>Submit</strong> checks your query, and the yellow box explains any error in plain words.",
        "<strong>One story:</strong> the data is from Saltmarsh Bikes, a bike-hire company that we made up. No real people are in the data. The database is about 1 MB, and your browser downloads it once.",
        "<strong>Save:</strong> your progress and your queries are kept in this browser (see <a href=\"#your-progress\">Your progress</a> below).",
    ],
    "should_know": {
        "intro": "This course is for anyone who has finished Data Analysis Basic, or who already knows these things. You should be able to:",
        "items": [
            {"text": "say what a record, a field and a data type are;", "link": "Basic, Section 1", "href": S + "1"},
            {"text": "explain why an empty value is not the same as zero;", "link": "Basic, Section 2", "href": S + "2"},
            {"text": "choose between the mean and the median;", "link": "Basic, Section 3", "href": S + "3"},
            {"text": "use a key to match two tables.", "link": "Basic, Section 4", "href": S + "4"},
        ],
    },
    "selfcheck": {
        "intro": "Five quick questions. Answer them all, then click the button. Each wrong answer links to the Data Analysis Basic lesson that teaches it.",
        "questions": [
            {"ask": "A table has one row for each bike trip. What is one column of this table called?", "options": ["A field", "A record", "A header row", "A data set"], "skill": "Rows, Columns and Data Types", "href": D + "rows-columns-and-data-types.html"},
            {"ask": "One trip has an empty cell for its minutes. What does the empty cell mean?", "options": ["We do not know the minutes", "The trip took 0 minutes", "The trip was cancelled", "The trip was very long"], "skill": "Missing Values: Empty Is Not Zero", "href": D + "missing-values.html"},
            {"ask": "The values are 10, 12, 14 and 180. Which number does the 180 pull up a lot?", "options": ["The mean", "The median", "The smallest value", "The number of values"], "skill": "Mean, Median and Mode", "href": D + "mean-median-and-mode.html"},
            {"ask": "Station A had 200 trips with 10 bikes. Station B had 300 trips with 30 bikes. Which had more trips per bike?", "options": ["Station A", "Station B", "They are the same", "You cannot work it out"], "skill": "Fair Comparisons: per Bike, per Day", "href": D + "fair-comparisons.html"},
            {"ask": "Two tables both have a column Station. What is this column called when you use it to match the rows?", "options": ["The key", "The total", "The filter", "The slicer"], "skill": "Two Tables, One Key", "href": D + "two-tables-one-key.html"},
        ],
    },
}
COURSE["sections"] = []
for n, (title, summary, *pic) in enumerate(SECTIONS, 1):
    s = {"number": n, "title": title, "summary": summary}
    if (DC2 / f"section-{n}.json").exists():
        s |= {"picture": {"src": f"data-course-2/{pic[0]}.svg", "width": 480, "height": 340, "alt": pic[1]}, "file": f"section-{n}.json", "notes": f"notes-{n}.json", "db": "bikes"}
    COURSE["sections"].append(s)
(DC2 / "course.json").write_text(json.dumps(COURSE, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print("wrote course.json")
