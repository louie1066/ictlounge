"""Writes content/data-course-3/course.json (the start page of Data Analysis Advanced). Run: python3 scripts/make_data_course3_course.py
A section gets its lessons and notes when content/data-course-3/section-N.json exists; the others show as "Coming soon"."""
import json
from data_course3_lib import DC3

B, I, P = "../data-course/", "../data-course-2/", "../python-course/"
SECTIONS = [   # title, summary, CSV files, picture file, alt text
    ("Python for Data", "Run Python one cell at a time, do maths on many numbers at once, and open your first CSV file with pandas.", "rain.csv", "section-1-python-for-data",
     "A small code window with two cells. An arrow leads to a table with one highlighted column, and a raindrop is next to it"),
    ("Look, Select and Sort", "Look at a new table, choose the columns and rows you need, sort them, and make new columns.", "trips.csv.gz stations.csv repairs.csv", "section-2-look-select-and-sort",
     "A table with one highlighted row and one highlighted column under a magnifying glass. Next to it, four bars go from big to small"),
    ("Clean with pandas", "Deal with missing values, untidy text, wrong types, dates and duplicates, and turn your steps into a function.", "trips.csv.gz jobs_oct.csv jobs_nov.csv harbour.csv castle.csv beach.csv", "section-3-clean-with-pandas",
     "A messy table with crooked marks, one gap and a repeated row. A brush and an arrow lead to a tidy green table with a tick"),
    ("Group, Join and Reshape", "Get one answer for each group, join two tables safely, and change the shape of a table.", "trips.csv.gz stations.csv repairs.csv jobs_oct.csv bikes.csv docks.csv targets.csv weather.csv", "section-4-group-join-and-reshape",
     "A table with rows of two colours is split into two small groups, which are then joined into one new table with a tick"),
    ("Explore the Data", "Plan an exploration, look at one column and then at two, follow time, and write down what you find.", "trips.csv.gz weather.csv log.csv repairs.csv", "section-5-explore-the-data",
     "A small drawing of columns with one very tall column under a magnifying glass. Beside it is a page with lines of writing and a tick"),
    ("Charts with Matplotlib", "Draw bars, lines, histograms and scatter plots that are easy to read, for everybody.", "trips.csv.gz weather.csv", "section-6-charts-with-matplotlib",
     "A chart with five bars, one of them in a strong colour, beside a small scatter plot with dots of two shapes and a rising line"),
    ("Test an Idea", "Find out if a difference is real or only chance, with shuffling, a t-test and an A/B test.", "trips.csv.gz weather.csv bikes.csv repairs.csv app.csv", "section-7-test-an-idea",
     "A group of round dots and a group of square dots with a question mark between them. Below them is a small bell-shaped chart with coloured ends"),
    ("Predict", "Draw the best line through your data, measure how wrong it is, and make a simple forecast.", "trips.csv.gz weather.csv", "section-8-predict",
     "Round dots rising from left to right with a straight line through them. The line goes on as dashes to a question mark"),
    ("Save Time with Automation", "Read a whole folder of files, stop bad data, and let a script write the monthly report.",
     "trips.csv.gz stations.csv months/2026-07.csv months/2026-08.csv months/2026-09.csv months/2026-10.csv new/2026-11.csv", "section-9-save-time-with-automation",
     "A folder with several files. An arrow goes through a gear to a finished report with a tick, and a small clock is next to it"),
    ("Final Project: Where Should the New Station Go?", "Plan, clean, join, test and report. Then take the final quiz and get your certificate.",
     "places.csv van.csv trips.csv.gz weather.csv", "section-10-final-project-new-station",
     "A map with a road and five places marked by pins. One pin is big and green with a tick, and a bicycle stands next to it"),
]
COURSE = {
    "title": "Data Analysis Advanced: Python and pandas",
    "page_title": "Data Analysis with Python and pandas: Free Course",
    "intro": "Take the step from spreadsheets and SQL to Python. You work with real Python and pandas on the page, with nothing to install, and open files with up to 100,000 bike trips. You learn to clean, explore and chart data, to test an idea, and to let a script do the boring work. Each section ends with a project.",
    "description": "A free data analysis course with Python and pandas. Run real code in your browser, open CSV files, and clean, explore and chart 100,000 bike trips.",
    "level": "Advanced",
    "teaches": "Data analysis with Python: NumPy arrays, pandas DataFrames, reading CSV files, selecting and sorting, cleaning data, grouping, joining and reshaping, exploring data, charts with Matplotlib, hypothesis tests, simple prediction and automation",
    "device_note": "Best on a computer. The lessons work on a phone too, but Python can take a minute to start.",
    "before": "You need a little Python and the ideas from the first two data courses: <a href=\"../python-course/index.html\">Python Basic</a>, <a href=\"../data-course/index.html\">Data Analysis Basic</a> and the statistics in <a href=\"../data-course-2/index.html\">Data Analysis Intermediate</a>, Sections 6 to 8. See <a href=\"#before-you-start\">Before you start</a> to check. You do not need to know NumPy or pandas.",
    "how": [
        "<strong>Learn:</strong> each lesson explains one idea in short steps, with examples. Click <strong>Try it</strong> to open an example and run it.",
        "<strong>Check:</strong> answer quick quiz questions, predict what code will show, spot the bug and fill in the gaps as you go.",
        "<strong>Code:</strong> you write Python in small blocks, called cells. Press <strong>Run</strong> on one cell, or <strong>Run all</strong>. <strong>Submit</strong> runs your code from the top and checks it. A yellow box explains any error in plain words.",
        "<strong>Real Python:</strong> it runs inside your browser. The first lesson downloads it once (about 14 MB). After that, your browser keeps it, but it needs a moment to start on each page.",
        "<strong>One story:</strong> the data is from Saltmarsh Bikes, a bike-hire company that we made up. No real people are in the data.",
        "<strong>Save:</strong> your progress and your code are kept in this browser (see <a href=\"#your-progress\">Your progress</a> below).",
    ],
    "should_know": {
        "intro": "You should be able to:",
        "items": [
            {"text": "use variables and print in Python;", "link": "Python Basic, Section 2", "href": P + "index.html#section-2"},
            {"text": "make a list in Python and get a value from it;", "link": "Python Basic, Section 10", "href": P + "index.html#section-10"},
            {"text": "explain why an empty value is not the same as zero;", "link": "Data Analysis Basic, Section 2", "href": B + "index.html#section-2"},
            {"text": "choose between the mean and the median;", "link": "Data Analysis Intermediate, Section 6", "href": I + "index.html#section-6"},
            {"text": "say why a small sample can give a wrong answer.", "link": "Data Analysis Intermediate, Section 7", "href": I + "index.html#section-7"},
        ],
    },
    "selfcheck": {
        "intro": "Five quick questions. Answer them all, then click the button. Each wrong answer links to the lesson that teaches it.",
        "questions": [
            {"ask": "price = 3 and hires = 5. What does print(price * hires) show?", "options": ["15", "price * hires", "8", "35"], "skill": "Variables", "href": P + "variables.html"},
            {"ask": "days = [\"Mon\", \"Tue\", \"Wed\"]. What is days[0]?", "options": ["Mon", "Tue", "Wed", "3"], "skill": "What is a list?", "href": P + "what-is-a-list.html"},
            {"ask": "One trip has an empty cell for its minutes. What does the empty cell mean?", "options": ["We do not know the minutes", "The trip took 0 minutes", "The trip was cancelled", "The trip was very long"], "skill": "Missing Values: Empty Is Not Zero", "href": B + "missing-values.html"},
            {"ask": "Most trips take about 20 minutes, but a few take many hours. Which number describes a normal trip best?", "options": ["The median", "The mean", "The biggest value", "The total"], "skill": "Mean or Median? Skewed Data", "href": I + "mean-or-median.html"},
            {"ask": "You ask 5 customers and all of them are happy. What can you say about all 2,000 customers?", "options": ["Very little, because the sample is small", "All of them are happy", "Exactly 5 of them are happy", "None of them are unhappy"], "skill": "Bigger Samples, Smaller Error", "href": I + "bigger-samples-smaller-error.html"},
        ],
    },
}
COURSE["sections"] = []
for n, (title, summary, *more) in enumerate(SECTIONS, 1):
    s = {"number": n, "title": title, "summary": summary}
    if (DC3 / f"section-{n}.json").exists():
        db, pic, alt = more
        s |= {"picture": {"src": f"data-course-3/{pic}.svg", "width": 480, "height": 340, "alt": alt}, "file": f"section-{n}.json", "notes": f"notes-{n}.json", "db": db}
    COURSE["sections"].append(s)
(DC3 / "course.json").write_text(json.dumps(COURSE, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print("wrote course.json")
