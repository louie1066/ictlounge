"""Builds content/powerpoint-igcse/notes-4.json (PowerPoint for IGCSE ICT, Section 4 notes). Run: python3 scripts/make_powerpoint_igcse_notes4.py
Each practice task has starting slides and finished slides; scripts/test_powerpoint_tasks.js compares them. The charts: part 4 at the top of js/powerpoint-igcse.js."""
import json

from make_powerpoint_igcse_section4 import (AXT, BESIDE, FILE, GAMES, GLASSES, HIRES, KIND, LABELS, LOANS, NP, ONEDAY, PC, PULL, REM, SCALE, SHOWS, SKATE, SNACKS, T, TIP_EXACT, TIP_KIND, TIP_LEGEND, TIP_ONE, TIP_ONLY, TIP_SCALE, TIP_SEE, TOOLS, TRIPS,
                                            beside, chart, cols, deck, img, only, slide)


def terms(*w):
    return [{"term": x, "say": T[x]} for x in w]


def task(level, title, html, starter, solution, explain):   # solution: a finished deck
    return {"level": level, "title": title, "task": html, "starter": starter, "solution": solution, "explain": explain}


SHEET = [{"name": "ferry.csv", "rows": TRIPS}]
TEAMS = [["Team", "Points"], ["Lions", "24"], ["Hawks", "31"], ["Sharks", "18"]]
HOURS = [["Lesson", "Hours"], ["Theory", "30"], ["Practice", "50"], ["Tests", "20"]]
ALL = [*TOOLS, "ctitles", "cscale", "clabels", "clegend", "cpull", "exact"]
POOL = ("Open every day", "Bring a towel", "Children swim for free")

C = []
C.append({
    "id": "chart-types", "lesson": "bar-column-stacked-or-pie", "title": "Which kind of chart?",
    "intro": "<p>The exam and PowerPoint use different names. Learn this list:</p><ul><li><strong>Vertical bar chart:</strong> Column</li><li><strong>Bar chart with sideways bars:</strong> Bar</li><li><strong>Comparative chart:</strong> Clustered</li><li><strong>Parts on top of each other:</strong> Stacked</li><li><strong>Parts of one whole:</strong> Pie</li></ul>",
    "terms": terms("Vertical bar chart", "Bar chart", "Comparative chart", "Stacked chart"),
    "steps": ["Read the task and find the words for the chart.", "Choose <strong>Insert</strong>, then <strong>Chart</strong>.", "Choose <strong>Column</strong> for a vertical bar chart.", "Choose Clustered, unless the task asks for a stacked chart.", "Wrong type? Use <strong>Chart Design</strong> &gt; <strong>Change Chart Type</strong>."],
    "powerpoint": KIND, "excel": TIP_KIND, "images": [img("chart-types-exam")],
    "example": {"title": "One chart, four types", "intro": "<p>Click the chart, then <strong>Change Chart Type</strong>. Try <strong>Stacked Column</strong>, then <strong>Clustered Bar</strong>.</p>", "deck": deck(only("Who listens to us?", chart("column", SHOWS, title="Listeners for each show")), tools=TOOLS),
                "explain": ["The numbers stay the same.", "Stacked Column shows the total of each show.", "In a bar chart, the first category is at the bottom."]},
    "mistakes": [{"wrong": "Clicking Bar because the task says bar chart", "why": "The bars go sideways.", "right": "Vertical bar chart means Column"}],
    "practice": [
        task("Easy", "Stand up", "<p>The task was: a vertical bar chart. Change the type.</p>", deck(only("Points this month", chart("bar", TEAMS, title="Points of each team")), tools=TOOLS), deck(only("Points this month", chart("column", TEAMS, title="Points of each team"))), "<p>Choose Clustered Column.</p>"),
        task("Medium", "All together", "<p>Show the <strong>total</strong> listeners of each show, with school days and weekend as the parts of each upright column.</p>", deck(only("Who listens to us?", chart("column", SHOWS, title="Listeners for each show")), tools=TOOLS), deck(only("Who listens to us?", chart("stack", SHOWS, title="Listeners for each show"))), "<p>Parts on top of each other: Stacked Column.</p>")],
    "remember": REM[1]})
C.append({
    "id": "the-right-data", "lesson": "choose-the-right-data", "title": "The right data",
    "intro": "<p>The numbers are in a .csv file. It often has more columns than you need. Take only the columns and rows that the task asks for, with their headings.</p><p>Look at the grid after you paste. Sample data from PowerPoint may still be there.</p>",
    "terms": terms("Data file", "Data range", "Contiguous data", "Non-contiguous data"),
    "steps": ["Read which columns and rows the task asks for.", "Open the .csv file in Excel.", "Select the first block. Hold <kbd>Ctrl</kbd> and select the next one.", "Copy.", "Click the first cell of the chart\u2019s grid and paste.", "Delete the sample rows and columns that are left."],
    "powerpoint": FILE, "excel": TIP_ONLY, "images": [img("data-file-to-chart")],
    "example": {"title": "Only the buses", "intro": "<p>Click <strong>Chart</strong> and <strong>Clustered Column</strong>. Open the data file, click <strong>A</strong> and <strong>C</strong>, then <strong>Copy</strong> and <strong>Paste in A1</strong>. Delete the last two columns.</p>", "deck": deck(only("On the ferry"), tools=TOOLS, sheets=SHEET),
                "explain": ["Column A has the names of the months.", "Column C has the buses.", "Series 2 and Series 3 came from the sample."]},
    "mistakes": [{"wrong": "Selecting only the numbers", "why": "The chart then has no names under its columns, or in its legend.", "right": "Select the headings and the names too"}],
    "practice": [
        task("Easy", "One series too many", "<p>The task was: cars and buses. Take the visitors away.</p>", deck(only("On the ferry", chart("column", cols(TRIPS, 0, 1, 2, 3), title="Cars and buses")), tools=TOOLS), deck(only("On the ferry", chart("column", cols(TRIPS, 0, 1, 2), title="Cars and buses"))), "<p>Click a cell in column D, then Delete Column.</p>"),
        task("Medium", "Only two months", "<p>Use <strong>ferry.csv</strong>. Make a vertical bar chart of the <strong>lorries</strong> in <strong>July and August</strong> only.</p>", deck(only("Lorries on the ferry"), tools=TOOLS, sheets=SHEET), deck(only("Lorries on the ferry", chart("column", cols(TRIPS, 0, 4, rows_=(0, 3, 4)), title=None, x=5.64, w=22.58))), "<p>Click the letters A and E, and the numbers 2 and 3 to leave out May and June. Then delete what is left of the sample.</p>")],
    "remember": REM[2]})
C.append({
    "id": "titles", "lesson": "chart-title-and-axis-titles", "title": "Chart title and axis titles",
    "intro": "<p>A column chart can have three titles. Type each one exactly as in the task.</p><ul><li><strong>Chart title:</strong> on top.</li><li><strong>Category axis title:</strong> at the names.</li><li><strong>Value axis title:</strong> at the numbers.</li></ul><p>A pie has no axes, so it has only a chart title.</p>",
    "terms": terms("Axis", "Category axis", "Value axis", "Axis title", "Chart Elements"),
    "steps": ["Click the chart.", "Click the chart title and type.", "Choose <strong>Chart Design</strong> &gt; <strong>Add Chart Element</strong> &gt; <strong>Axis Titles</strong>.", "Choose <strong>Primary Horizontal</strong> or <strong>Primary Vertical</strong> and type.", "Compare every letter with the task."],
    "powerpoint": AXT, "excel": TIP_EXACT, "images": [img("chart-parts-exam")],
    "example": {"title": "Name the axes", "intro": "<p>Click <strong>Axis Titles</strong>. Type <strong>Month</strong> for the bottom and <strong>Loans</strong> for the side.</p>", "deck": deck(only("What people borrow", chart("column", LOANS, leg=False)), tools=[*TOOLS, "ctitles"]),
                "explain": ["The months are the categories.", "The numbers are the values.", "The chart got a little smaller to make room."]},
    "mistakes": [{"wrong": "Typing the value axis title at the bottom of a column chart", "why": "The bottom has the names, not the numbers.", "right": "Look at the axis first: names or numbers?"}],
    "practice": [
        task("Easy", "A better title", "<p>Change the chart title to <strong>Loans in Spring</strong>.</p>", deck(only("What people borrow", chart("column", LOANS, leg=False, title="Chart 1")), tools=[*TOOLS, "ctitles"]), deck(only("What people borrow", chart("column", LOANS, leg=False, title="Loans in Spring"))), "<p>Spring has a capital letter in the task.</p>"),
        task("Medium", "Sideways", "<p>This is a bar chart. Category axis title: <strong>Team</strong>. Value axis title: <strong>Points</strong>.</p>", deck(only("Points this month", chart("bar", TEAMS, leg=False, title="Points of each team")), tools=[*TOOLS, "ctitles"]), deck(only("Points this month", chart("bar", TEAMS, leg=False, title="Points of each team", ct="Team", vt="Points"))), "<p>In a bar chart, the names are at the side and the numbers at the bottom.</p>")],
    "remember": REM[3]})
C.append({
    "id": "axis-scale", "lesson": "axis-scale", "title": "The scale of the axis",
    "intro": "<p>Three numbers make the scale of the value axis: the minimum, the maximum and the increment. PowerPoint calls the increment the <strong>Major unit</strong>.</p>",
    "terms": terms("Scale", "Axis minimum", "Axis maximum", "Increment"),
    "steps": ["Right-click the numbers of the value axis.", "Click <strong>Format Axis</strong>.", "Type the <strong>Minimum</strong> and the <strong>Maximum</strong>.", "Type the <strong>Major</strong> unit.", "Check that the biggest column is not cut off."],
    "powerpoint": SCALE, "excel": TIP_SCALE, "images": [img("axis-scale-exam")],
    "example": {"title": "0 to 50", "intro": "<p>Click <strong>Format Axis</strong> and type <strong>0</strong>, <strong>50</strong> and <strong>25</strong>.</p>", "deck": deck(only("Three busy days", chart("column", HIRES, title="What we hired out")), tools=[*TOOLS, "cscale"]),
                "explain": ["The axis shows 0, 25 and 50.", "The numbers of the data did not change.", "Reset gives you the automatic scale again."]},
    "mistakes": [{"wrong": "Typing the biggest number of the data as the maximum", "why": "The task gives you another number, and the axis must match it.", "right": "Type the maximum from the task"}],
    "practice": [
        task("Easy", "More room", "<p>The top of a column is cut off. Change the maximum to <strong>50</strong>.</p>", deck(SKATE, only("Three busy days", chart("column", HIRES, title="What we hired out", mn=0, mx=30, mu=10)), tools=[*TOOLS, "cscale"], at=2), deck(SKATE, only("Three busy days", chart("column", HIRES, title="What we hired out", mn=0, mx=50, mu=10))), "<p>The biggest number is 46.</p>"),
        task("Medium", "All three numbers", "<p>Value axis: minimum <strong>0</strong>, maximum <strong>36</strong>, increments of <strong>6</strong>.</p>", deck(only("Points this month", chart("column", TEAMS, leg=False, title="Points of each team")), tools=[*TOOLS, "cscale"]), deck(only("Points this month", chart("column", TEAMS, leg=False, title="Points of each team", mx=36, mu=6))), "<p>The axis shows 0, 6, 12, 18, 24, 30 and 36.</p>")],
    "remember": REM[4]})
C.append({
    "id": "labels-and-legend", "lesson": "data-labels-and-the-legend", "title": "Data labels and the legend",
    "intro": "<p>Data labels show the numbers. Outside End puts them above the columns. A legend says which colour is which series, so a chart with two series needs one, unless the task says no.</p>",
    "terms": terms("Legend", "Category labels", "Outside End"),
    "steps": ["Click the chart, then the <strong>+</strong> button.", "Tick <strong>Data Labels</strong>.", "Click its arrow and choose the place.", "Tick <strong>Legend</strong>, or take the tick away.", "Check that all the names under the chart show in full."],
    "powerpoint": LABELS, "excel": TIP_LEGEND, "images": [img("labels-and-legend")],
    "example": {"title": "Up and down", "intro": "<p>Click <strong>Data Labels</strong> and choose <strong>Inside End</strong>. Then choose <strong>Outside End</strong> again.</p>", "deck": deck(only("What people drink", chart("column", ONEDAY, title="Glasses of juice on Monday", lab="value", leg=False)), tools=ALL),
                "explain": ["Inside End is in the top of the column.", "Outside End is above the column.", "This chart has one series, so it needs no legend."]},
    "mistakes": [{"wrong": "Adding a legend because it looks better", "why": "The task said: do not display a legend.", "right": "Do what the task says"}],
    "practice": [
        task("Easy", "Say what the colours mean", "<p>Show a legend at the <strong>bottom</strong>.</p>", deck(only("Morning or afternoon?", chart("column", GLASSES, title="Glasses of juice", leg=False)), tools=ALL), deck(only("Morning or afternoon?", chart("column", GLASSES, title="Glasses of juice"))), "<p>There are two series, so the legend helps.</p>"),
        task("Medium", "Above the columns", "<p>Put the values <strong>above the columns</strong> and take the <strong>legend</strong> away.</p>", deck(only("What people drink", chart("column", ONEDAY, title="Glasses of juice", lab="value", lp="ctr")), tools=ALL), deck(only("What people drink", chart("column", ONEDAY, title="Glasses of juice", lab="value", leg=False))), "<p>Choose Outside End for the labels and None for the legend.</p>")],
    "remember": REM[5]})
C.append({
    "id": "pie-charts", "lesson": "pie-charts-for-the-exam", "title": "Pie charts",
    "intro": "<p>A pie shows the parts of one whole, so it has one series. In the exam, its slices are called sectors.</p><p>A common task: names and percentages outside the sectors, no legend, one sector pulled out.</p>",
    "terms": terms("Sector", "Sector labels", "Extract a sector", "Point Explosion"),
    "steps": ["Add data labels.", "Right-click a label and choose <strong>Format Data Labels</strong>.", "Tick <strong>Category Name</strong> and <strong>Percentage</strong>. Take the tick away from <strong>Value</strong>.", "Choose <strong>Outside End</strong>.", "Take the legend away.", "Click the pie, click one sector again, and drag it out."],
    "powerpoint": PULL, "excel": TIP_ONE, "images": [img("pie-in-three-steps")],
    "example": {"title": "One sector, or all of them", "intro": "<p>Click <strong>Point Explosion</strong>. Choose <strong>All sectors</strong> and type <strong>20</strong>. Then open the box again and click <strong>All to 0%</strong>.</p>", "deck": deck(only("What people buy", chart("pie", SNACKS, title="Snacks sold on Saturday", leg=False, **NP)), tools=ALL),
                "explain": ["With all the sectors out, nothing stands out.", "The pie gets smaller to make room.", "Pull out one sector to show what matters most."]},
    "mistakes": [{"wrong": "Dragging after only one click", "why": "The whole pie is selected, so all the sectors move.", "right": "Click the pie, then click the one sector"}],
    "practice": [
        task("Easy", "The largest one", "<p>Extract only the largest sector by <strong>15%</strong>.</p>", deck(only("Your course", chart("pie", HOURS, title="Hours in the course", leg=False, **NP)), tools=ALL), deck(only("Your course", chart("pie", HOURS, title="Hours in the course", leg=False, ex=[0, 15, 0], **NP))), "<p>Practice is the largest sector: 50%.</p>"),
        task("Medium", "Names, not a legend", "<p>Show the <strong>name</strong> and the <strong>percentage</strong> of each sector, <strong>outside</strong>. Take the legend away.</p>", deck(only("Your course", chart("pie", HOURS, title="Hours in the course", lab="value", lp="in")), tools=ALL), deck(only("Your course", chart("pie", HOURS, title="Hours in the course", leg=False, **NP))), "<p>Take the tick away from Value too.</p>")],
    "remember": REM[6]})
C.append({
    "id": "beside-the-bullets", "lesson": "place-the-chart-beside-the-bullets", "title": "The chart beside the bullets",
    "intro": "<p>With the layout <strong>Two Content</strong>, the bullets have one box and the chart has the other. The task says which side.</p><p>Then check four things: the correct side, no overlap, no split words, and all labels fully visible.</p>",
    "terms": terms("Fully visible", "Split word"),
    "steps": ["Choose <strong>Home</strong> &gt; <strong>Layout</strong> &gt; <strong>Two Content</strong>.", "Put the bullets in the box on the correct side.", "Click the chart picture in the empty box.", "Look at the edges of the chart and the words.", "Read every label on the chart.", "Look at the slide in the slide show."],
    "powerpoint": BESIDE, "excel": TIP_SEE, "images": [img("chart-mark-check")],
    "example": {"title": "Into the empty box", "intro": "<p>The left box is empty. Click <strong>Chart</strong>, then <strong>Clustered Column</strong>.</p>", "deck": deck(beside("At the pool", *POOL), tools=ALL),
                "explain": ["The chart goes into the empty box by itself.", "It has the same height as the bullets.", "It covers no words."]},
    "mistakes": [{"wrong": "Making the chart so small that its labels are cut off", "why": "The examiner cannot read them.", "right": "Use the whole box beside the bullets"}],
    "practice": [
        task("Easy", "To the left", "<p>The chart covers the bullets. Put it <strong>2.33 cm</strong> from the left and <strong>5.07 cm</strong> from the top.</p>", deck(beside("Friday is bowling night", "We open at five", "Shoes are free", pics=[chart("column", GAMES, x=15, y=7, w=14.39, title="Games", leg=False, box="body")]), tools=ALL),
             deck(beside("Friday is bowling night", "We open at five", "Shoes are free", pics=[chart("column", GAMES, w=14.39, title="Games", leg=False, box="body")])), "<p>Type both numbers in Size &amp; Position.</p>"),
        task("Medium", "Room for a chart", "<p>Give this slide the layout <strong>Two Content</strong>. Then insert a <strong>pie chart</strong>. Leave its sample numbers as they are.</p>", deck(slide("At the pool", *POOL), tools=[*ALL, "layout"]),
             deck(beside("At the pool", *POOL, side="left", pics=[chart("pie", [["", "Sales"], ["1st Qtr", "8.2"], ["2nd Qtr", "3.2"], ["3rd Qtr", "1.4"], ["4th Qtr", "1.2"]], title=None, x=17.14, w=14.39, box="body2")])), "<p>The bullets go to the left box, and the chart goes to the right one.</p>")],
    "remember": REM[7]})

(PC / "notes-4.json").write_text(json.dumps({
    "title": "Section 4 Notes: Charts for the Exam",
    "summary": "Detailed notes for PowerPoint for IGCSE ICT Section 4: chart types, the right data, titles, the scale of the axis, data labels and the legend, pie charts, and placing a chart beside bullets, with diagrams, slides to try and practice tasks.",
    "concepts": C}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print("wrote notes-4.json:", len(C), "concepts,", sum(len(c["practice"]) for c in C), "practice tasks")
