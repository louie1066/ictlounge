"""Builds section-4.json and notes-4.json of PowerPoint Expert (Section 4 Data Stories for Managers). Run: python3 scripts/make_powerpoint_expert_section4.py   The companies and all data are made up."""
from powerpoint_expert_lib import SAVE_IN, Section, adv, box, chk, deck, ex, fill, first, learn, note, only, practice, q, save_line, saved, says, slide, sol, table, task, text, tip

T = {
    "Insight": "What a number means for the people in the room.", "Waterfall chart": "A chart that shows step by step how one number becomes another.", "Set as Total": "The command that makes a column start at 0 and show the whole amount.",
    "Target": "The number that you want to reach.", "Slope chart": "A line chart with only two moments: before and after.", "Direct label": "A name beside the line, so that nobody needs a legend.",
    "Truncated axis": "A value axis that does not start at 0. It makes small differences look big.", "Decimals": "The figures after the point, such as 4.25.", "Dashboard": "One page with the most important numbers.", "KPI": "Key performance indicator: a number that shows how well something is going.",
}
REM = {
    1: ["A number alone is not a message.", "What? So what? Now what?"],
    2: ["Set the first and the last column as totals.", "The columns between them are steps."],
    3: ["Show the target in every chart about results.", "A target line has another colour and a name."],
    4: ["Use a slope chart for two moments, not for twelve months.", "Give a colour to one line only."],
    5: ["The axis of a column chart starts at 0.", "The title says what is true, not what you wish."],
    6: ["Numbers stand at the right, so that people can compare them.", "Use as few decimals as you can."],
    7: ["Three or four numbers are enough.", "Show the status with a sign and a word, not only with a colour."],
}
THINK = box("View > Notes", "PowerPoint has no button for this. Write the three answers in the <strong>Notes</strong> first. Then use <strong>Now what</strong> as the title of the slide.")
WF = box("Insert > Chart > Waterfall", "Type the numbers in the worksheet, with a minus for each decrease. Click a column twice, so that only this one is selected. Right-click it and choose <strong>Set as Total</strong>.")
TG = box("Chart Design > Change Chart Type > Combo", "In <strong>Edit Data</strong>, add a column with the same target in each row. Then change this series to <strong>Line</strong> and turn off its markers.")
SL = box("Insert > Chart > Line", "Use two rows, before and after, and one column for each name. If the lines look wrong, choose <strong>Chart Design</strong> &gt; <strong>Switch Row/Column</strong>. Click a line and choose its colour in <strong>Format</strong> &gt; <strong>Shape Outline</strong>.")
AX = box("Format Axis > Axis Options > Bounds", "Double-click the numbers of the value axis. Type <strong>0</strong> for <strong>Minimum</strong>.")
TB = box("Table Layout > Align Right", "Click above the column to select it. The colour of a row is in <strong>Table Design</strong> &gt; <strong>Shading</strong>.")
DB = box("Insert > Shapes, then Shape Format > Group", "Make one tile from a rectangle and three text boxes. Group it, copy it three times, and use <strong>Align</strong> &gt; <strong>Distribute Horizontally</strong>.")
S = Section(4, "Data Stories for Managers", "Detailed notes for PowerPoint Expert Section 4: from numbers to decisions, waterfall charts, targets, slope charts, honest charts, clear tables and dashboards.", T, REM)


def chart(data, title="", ad=None, **kw):
    return {"chart": "column", "id": 1, "x": 2.33, "y": 5.07, "w": 29.21, "h": 12.6, "data": [[str(c) for c in r] for r in data], "title": title, "leg": len(data[0]) > 2, **kw, **({"ad": ad} if ad else {})}


def own(k, alt, **ad):
    return {"pic": k, "x": 2.33, "y": 5.07, "w": 29.2, "h": 12.4, "alt": alt, "ad": ad}


def kpi(n, label, num, comp, st=None):
    return {"pic": f"kpi{n}", "x": round(2.33 + (n - 1) * 7.43, 2), "y": 4.9, "w": 6.9, "h": 4.6, "alt": "", "ad": {"kl": label, "kn": num, "kt": comp, **({"ks": st} if st else {})}}


BREW = slide("Buy a second cold brew machine now", "We sell 900 cups a week, two times more than last year", "It is empty every day at two o\u2019clock", "One machine costs 1,400 and is here in June")
WAIT0 = slide("Waiting time", "People wait 7 minutes at Station Road")
CAKE = slide("Cake", "We throw away 60 pieces of cake a week")
S.lesson("from-a-number-to-a-decision", "From a Number to a Decision", "Say what the number is, why it matters and what to do.", [
    learn("So what?", "<p>You show a chart, and the manager asks: so what? This is the most important question in every meeting. Answer it before somebody asks.</p>", terms=["Insight"], img="from-a-number-to-a-decision", box=THINK,
          cheat=[("What?", "The number"), ("So what?", "Why it matters to these people"), ("Now what?", "What they should do")]),
    q("Which sentence is the \u201cSo what\u201d?", ["We lose customers at two o\u2019clock", "We sell 900 cups a week", "Please buy a second machine", "Here is the chart"], "It says why the number matters. The number is the \u201cWhat\u201d, and the machine is the \u201cNow what\u201d."),
    learn("Find the three answers", "<p>Read the three points. Which one is What, which is So what, and which is Now what?</p><p>Try it: write the same three points for a problem in your own work.</p>", deck=deck(BREW, tools=["new", "delete"]),
          after="<p>The title is the decision. A manager who reads only the title knows what you want.</p>", rem=True),
    q("You have found nothing that people can decide or do. What do you do with the slide?", ["Move it to the appendix or delete it", "Add more numbers", "Make the chart bigger", "Make the numbers bigger and bolder"], "If a number changes nothing, it takes only time.", title="Predict the result"),
    fill("Complete the three questions.", ["The number: [[What]]?", "Why it matters: [[So]] what?", "What to do: [[Now]] what?", "The [[title]] is the decision."], ["Who", "footer"], "Three short lines are enough."),
    task("Find the mistake: a number and nothing else", "<p>The slide says how long people wait. But nobody knows why this is bad.</p><ol><li>Add a second point: why does it matter? Use the word <strong>customers</strong> and at least <strong>4 words</strong>.</li></ol>", deck(WAIT0, tools=[]),
         [text("The number is still there", 1, "body", "People wait 7 minutes at Station Road", 1), says("The second point says why it matters to customers", 1, ["customers"], 4, line=2)], sol([slide("Waiting time", "People wait 7 minutes at Station Road", "Three customers in ten leave again")]), "What do people do when they wait too long?"),
    task("Your turn: too much cake", "<ol><li>Add a second point: this costs <strong>120</strong> a week. Write a sentence with at least <strong>4 words</strong>.</li><li>Add a third point: what should the caf\u00e9 do? Use at least <strong>4 words</strong> and the word <strong>bake</strong>.</li><li>Change the title to your decision, with at least <strong>4 words</strong>. Use the word <strong>cake</strong>.</li><li>Save as <strong>cake</strong> in the <strong>Work</strong> folder.</li></ol>", deck(CAKE, tools=[], save=SAVE_IN),
         [says("The second point says what it costs", 1, ["120"], 4, line=2), says("The third point says what to do", 1, ["bake"], 4, line=3), says("The title is a decision about the cake", 1, ["cake"], 4, box="title"), saved("cake")],
         sol([slide("Bake less cake from Monday", "We throw away 60 pieces of cake a week", "This costs us 120 every week", "Let us bake 10 pieces less each day")], save_line("cake")), "Write the title at the end. Then you know what you want.",
         tip=tip("ask yourself three times", "Write a number. Ask \u201cso what?\u201d Answer it, and ask again. The third answer is usually the interesting one.")),
], note("A number becomes useful when you say why it matters and what to do.", ["What? Write the number.", "So what? Say why it matters to these people.", "Now what? Say what they should do.", "Use the decision as the title."], THINK, "from-a-number-to-a-decision",
        ("Three points, three jobs", "<p>What, So what and Now what.</p>", deck(BREW, tools=["show"]), ["Point 1 is the number.", "Point 2 is the problem.", "Point 3 is the way out, and the title says it too."]),
        ("Showing a chart and waiting", "Everybody finds a different message.", "Say your message in the title"),
        [practice("Easy", "The decision first", "<p>Change the title to <strong>Close one hour later on Friday</strong>.</p>", deck(slide("Opening hours", "80 people come after six on Friday", "They find a closed door"), tools=[]), deck(slide("Close one hour later on Friday", "80 people come after six on Friday", "They find a closed door")), "<p>Now the title says what to do.</p>")]))

STEPS_ = [["Sales", 120], ["Beans", -45], ["Staff", -38], ["Rent", -12], ["Profit", 25]]
CASH = [["1 May", 60], ["Sales", 35], ["New oven", -50], ["Rent", -12], ["31 May", 33]]
WALT = "A waterfall chart from sales to profit"
PROF = lambda **ad: only("Beans are our biggest cost", own("wfall", WALT, wd=STEPS_, **ad))   # noqa: E731
S.lesson("a-waterfall-chart", "A Waterfall Chart", "Show step by step how one number becomes another.", [
    learn("Where does the money go?", "<p>The company sells for 120 thousand and keeps 25. A waterfall chart shows every step between these two numbers.</p>", terms=["Waterfall chart", "Set as Total"], img="a-waterfall-chart", box=WF,
          cheat=[("Minus", "A step down, such as -45"), ("Set as Total", "This column starts at 0")]),
    q("Which question fits a waterfall chart?", ["How do we get from sales to profit?", "Which caf\u00e9 is the biggest?", "What time do we open?", "How many people work in each caf\u00e9?"], "It shows a start, some steps up and down, and an end."),
    learn("Set the totals", "<p>PowerPoint does not know that <strong>Profit</strong> is a total. It adds it on top.</p><p>Try it: open <strong>Waterfall Chart</strong> and tick <strong>Set Profit as Total</strong>. Then do the same for <strong>Sales</strong>. Change <strong>Beans</strong> to -60. What happens to the other columns?</p>", deck=deck(PROF(wtt="From sales to profit"), tools=["place"], adv=["waterfall"]),
          after="<p>The steps move, but a total keeps the number that you typed. So calculate the total again when you change a step.</p>", rem=True),
    q("Sales 100, costs -30, tax -20. Which number do you type for the total at the end?", ["50", "150", "0", "-50"], "100 - 30 - 20 = 50. The last column must fit the steps.", title="Predict the result"),
    fill("Complete the steps.", ["1. Insert > [[Chart]] > Waterfall", "2. Type steps down with a [[minus]]", "3. [[Right-click]] the last column", "4. Set as [[Total]]"], ["plus", "Table"], "Do not forget the first column if it is a whole amount."),
    task("Find the mistake: the profit is in the air", "<p>The last column starts where the rent ends. It looks as if profit is one more step up.</p><ol><li>Set <strong>Sales</strong> and <strong>Profit</strong> as totals.</li></ol>", deck(PROF(wtt="From sales to profit"), tools=[], adv=["waterfall"]),
         [ex("wfall", "Sales and Profit are totals", slide=1, totals=["Sales", "Profit"])], sol([PROF()], "[Set Waterfall chart, slide 1: Totals Sales + Profit]"), "Open Waterfall Chart. There is a tick for each column."),
    task("Your turn: the money in May", "<p>The numbers are ready. On 1 May we had 60 thousand, and on 31 May we have 33.</p><ol><li>Insert the waterfall chart.</li><li>Give it the title <strong>Our money in May</strong>.</li><li>Set <strong>1 May</strong> and <strong>31 May</strong> as totals.</li><li>Save as <strong>money-in-may</strong> in the <strong>Work</strong> folder.</li></ol>", deck(only("The new oven took most of our money"), tools=[], adv=["waterfall"], ad={"wfd": CASH}, save=SAVE_IN),
         [ex("wfall", "The chart has the right numbers", slide=1, data=CASH), adv("The chart has its title", key="wtt", is_="Our money in May", slide=1, of={"pic": "wfall"}), ex("wfall", "The first and the last day are totals", slide=1, totals=["1 May", "31 May"]), saved("money-in-may")],
         sol([only("The new oven took most of our money")], "[Insert Waterfall Chart, slide 1]", "[Set Waterfall chart, slide 1: Heading of the chart Our money in May; Totals 1 May + 31 May]", save_line("money-in-may")), "Click Insert Waterfall Chart first. Then the other boxes appear.",
         tip=tip("not more than eight columns", "Put small costs together in one column with the name <strong>Other</strong>. The big steps are the story.")),
], note("A waterfall chart shows how a start number becomes an end number. Every column between them is a step.", ["Choose <strong>Insert</strong> &gt; <strong>Chart</strong> &gt; <strong>Waterfall</strong>.", "Type the numbers, with a minus for decreases.", "Right-click the first and the last column.", "Choose <strong>Set as Total</strong>.", "Say the biggest step in the title."], WF, "a-waterfall-chart",
        ("From sales to profit", "<p>Look for the biggest step.</p>", deck(PROF(wtt="From sales to profit", wq=["Sales", "Profit"]), tools=[], adv=["waterfall"]), ["Sales and Profit start at 0.", "Beans take the most: 45.", "120 - 45 - 38 - 12 = 25."]),
        ("Forgetting Set as Total", "The last column hangs in the air and doubles the sum.", "Right-click it and set it as a total"),
        [practice("Easy", "A better title", "<p>Give the chart the title <strong>Profit in 2026</strong>.</p>", deck(PROF(wq=["Sales", "Profit"]), tools=[], adv=["waterfall"]), deck(PROF(wq=["Sales", "Profit"], wtt="Profit in 2026")), "<p>The first box has the title.</p>"),
         practice("Medium", "The rent goes up", "<p>Change <strong>Rent</strong> to <strong>-15</strong> and <strong>Profit</strong> to <strong>22</strong>.</p>", deck(PROF(wq=["Sales", "Profit"], wtt="Next year"), tools=[], adv=["waterfall"]), deck(only("Beans are our biggest cost", own("wfall", WALT, wd=[*STEPS_[:3], ["Rent", -15], ["Profit", 22]], wq=["Sales", "Profit"], wtt="Next year"))), "<p>120 - 45 - 38 - 15 = 22.</p>")]))

ORD = [["Month", "Orders", "Target"], ["January", 380, 500], ["February", 420, 500], ["March", 510, 500], ["April", 560, 500]]
ORDBAD = [["Month", "Orders", "Target"], ["January", 380, 500], ["February", 420, 500], ["March", 510, 50], ["April", 560, 500]]
OR = lambda t="Orders in the online shop", d=ORD, title="Online orders", **ad: only(t, chart(d, title, ad))   # noqa: E731
C1 = {"kind": "chart"}
CH = {"tools": ["cdata", "celems"], "adv": ["combo"]}
S.lesson("show-the-target", "Show the Target in the Chart", "Add a line that says if a result is good or bad.", [
    learn("Is 420 good?", "<p>420 orders: is this a party or a problem? Nobody can say it without a target. Put the target in the chart as a line.</p>", terms=["Target"], img="a-target-line", box=TG,
          cheat=[("A second series", "The same number in each row"), ("Combo: Line", "The target becomes a straight line")]),
    q("Why does the target have the same number in each row?", ["So that the line is straight", "Because PowerPoint needs four numbers", "To make the columns bigger", "It is a mistake"], "One point for each month, all at the same height, make a straight line."),
    learn("From columns to a line", "<p>The target is here as columns. This is hard to read.</p><p>Try it: open <strong>Combo Chart</strong> and change <strong>Second series</strong> to <strong>Line</strong>. Which months are over the target?</p>", deck=deck(OR(), **CH),
          after="<p>March and April. The eye sees it at once.</p>", rem=True),
    q("The target changes from 500 to 600 in July. What does the line do?", ["It goes up in July", "It stays straight", "It goes away", "It goes down"], "Type 600 from July on. The line shows the new target.", title="Predict the result"),
    fill("Complete the steps.", ["1. Open Edit [[Data]].", "2. Add a column [[Target]].", "3. Same [[number]] in each row", "4. Change it to a [[line]]."], ["pie", "colour"], "Combo is in Change Chart Type."),
    task("Find the mistake: two kinds of columns", "<p>The grey-brown columns are the target, but they look like more orders.</p><ol><li>Show <strong>Target</strong>, the second series, as a <strong>line</strong>.</li></ol>", deck(OR(), **CH), [adv("The target is a line", key="s2", is_="line", slide=1, of=C1)], sol([OR()], "[Set Chart 1, slide 1: Second series Line]"), "Open Combo Chart and look for Second series."),
    task("Your turn: a clear result", "<ol><li>One target number is wrong: it is 50. Click <strong>Edit Data</strong> and change it to <strong>500</strong>.</li><li>Show the target as a <strong>line</strong>.</li><li>Change the title of the slide to <strong>We are over the target since March</strong>.</li><li>Save as <strong>online-orders</strong> in the <strong>Work</strong> folder.</li></ol>", deck(OR(d=ORDBAD), save=SAVE_IN, **CH),
         [chk("chart", "All the target numbers are 500", "The chart {got}.", slide=1, cells=[[str(c) for c in r] for r in ORD]), adv("The target is a line", key="s2", is_="line", slide=1, of=C1), text("The title says the message", 1, "title", "We are over the target since March"), saved("online-orders")],
         sol([OR("We are over the target since March", ORDBAD)], "[Type in Chart 1, row 4, column 3, slide 1: 500]", "[Set Chart 1, slide 1: Second series Line]", save_line("online-orders")), "The wrong number is in the row March.",
         tip=tip("who made the target?", "Write under the chart who set the target and when. If the target is a secret or a guess, say so.")),
], note("A target line shows at once if a result is good or bad.", ["Open <strong>Chart Design</strong> &gt; <strong>Edit Data</strong>.", "Add a column with the target in each row.", "Choose <strong>Change Chart Type</strong> &gt; <strong>Combo</strong>.", "Set the target to <strong>Line</strong>.", "Say in the title if you reached it."], TG, "a-target-line",
        ("Orders and target", "<p>The line is the target.</p>", deck(OR("We are over the target since March", s2="line"), **CH), ["The line is straight at 500.", "Two columns end over it.", "The title says since when."]),
        ("Saying the target only with your voice", "People who read the slides later do not know it.", "Put it in the chart"),
        [practice("Easy", "A line", "<p>Show the target as a line.</p>", deck(OR(title="Orders"), **CH), deck(OR(title="Orders", s2="line")), "<p>The second series is the target.</p>")]))

CUPS = [["Tea", 70, 62], ["Cold brew", 40, 90], ["Juice", 52, 50], ["Cocoa", 30, 33]]
SA = "A slope chart of four drinks in 2025 and 2026"
SLO = lambda t="Cold brew is our new number one", **ad: only(t, own("slope", SA, sd=CUPS, sy=["2025", "2026"], **{"wtt": "Cups each day", **ad}))   # noqa: E731
S.lesson("a-slope-chart", "A Slope Chart: Before and After", "Compare two moments, and give one line a strong colour.", [
    learn("Two moments", "<p>What changed from last year to this year? With columns, people must jump from one to the next. In a slope chart, the line goes up or down. That is the answer.</p>", terms=["Slope chart", "Direct label"], img="a-slope-chart", box=SL,
          cheat=[("Two points for each line", "Before and after"), ("One strong colour", "The line of your message")]),
    q("Which data fit a slope chart?", ["Five products in 2025 and 2026", "Sales in the last twelve months", "One product today", "The names of the staff"], "Two moments for each thing that you compare."),
    learn("Make it quiet", "<p>Four colours and a legend: the eye does not know where to look.</p><p>Try it: open <strong>Slope Chart</strong>. Choose <strong>Cold brew</strong> for <strong>Highlight</strong>. Then tick <strong>Names beside the lines</strong>.</p>", deck=deck(SLO(), tools=[], adv=["slope"]),
          after="<p>Now the chart needs no legend. In PowerPoint you change the colour of each line, and turn on a data label for the last point.</p>", rem=True),
    q("You highlight all four lines with strong colours. What is the result?", ["Nothing stands out", "All four are easy to read", "The chart gets smaller", "The numbers change"], "When everything is important, nothing is.", title="Predict the result"),
    fill("Complete the rules.", ["Two [[moments]] only", "One line in [[colour]]", "The others in [[grey]]", "Names [[beside]] the lines"], ["pink", "under"], "If you have more than two moments, use a normal line chart."),
    task("Find the mistake: too many colours", "<p>The title is about cold brew, but every line has a strong colour.</p><ol><li>Highlight only <strong>Cold brew</strong>.</li></ol>", deck(SLO(), tools=[], adv=["slope"]), [adv("Only Cold brew has a colour", key="hs", is_="Cold brew", slide=1, of={"pic": "slope"})], sol([SLO()], "[Set Slope chart, slide 1: Highlight Cold brew]"), "Open Slope Chart. The list Highlight is under the other boxes."),
    task("Your turn: bad news for tea", "<ol><li>Highlight <strong>Tea</strong>.</li><li>Turn on <strong>Names beside the lines</strong>.</li><li>Change the title of the slide to a sentence with <strong>Tea</strong> and at least <strong>4 words</strong>.</li><li>Save as <strong>tea</strong> in the <strong>Work</strong> folder.</li></ol>", deck(SLO("Drinks"), tools=[], adv=["slope"], save=SAVE_IN),
         [adv("Tea has the colour", key="hs", is_="Tea", slide=1, of={"pic": "slope"}), adv("The names are beside the lines", key="sn", is_=True, slide=1, of={"pic": "slope"}), says("The title is a sentence about tea", 1, ["tea"], 4, box="title"), saved("tea")],
         sol([SLO("Tea lost eight cups a day")], "[Set Slope chart, slide 1: Highlight Tea; Names beside the lines on]", save_line("tea")), "Tea goes from 70 to 62. What does the title say?",
         tip=tip("say the change", "Under the chart, write the change in one line: <strong>Cold brew: +50 cups a day</strong>. People remember one number.")),
], note("A slope chart has two moments. The line shows if a value went up or down.", ["Insert a <strong>line chart</strong>.", "Type two rows: before and after.", "Make all the lines grey.", "Give one line a strong colour.", "Put the names beside the lines and delete the legend."], SL, "a-slope-chart",
        ("One line speaks", "<p>Change the highlight and read the title again.</p>", deck(SLO(hs="Cold brew", sn=True), tools=[], adv=["slope"]), ["Cold brew has the colour.", "The names are beside the lines.", "There is no legend."]),
        ("A slope chart for twelve months", "It shows only the first and the last.", "Use a line chart"),
        [practice("Easy", "Look at juice", "<p>Highlight <strong>Juice</strong>.</p>", deck(SLO("Juice stays the same"), tools=[], adv=["slope"]), deck(SLO("Juice stays the same", hs="Juice")), "<p>The colour follows the title.</p>")]))

VIS = [["Month", "Visitors"], ["March", 96], ["April", 98], ["May", 100], ["June", 101]]
VI = lambda t="A few more visitors each month", title="Visitors each day", **kw: only(t, chart(VIS, title, **kw))   # noqa: E731
SC = {"tools": ["cscale", "celems", "ctitles"]}
S.lesson("honest-charts", "Honest Charts", "Do not let a chart say more than the numbers.", [
    learn("Four percent or a rocket?", "<p>The same numbers can look like a small step or like a rocket. It depends on where the axis starts. A professional does not play this game.</p>", terms=["Truncated axis"], img="honest-charts", box=AX,
          cheat=[("Columns: start at 0", "People compare the height"), ("Lines: may start higher", "But say it in the axis title")]),
    q("Why must the axis of a column chart start at 0?", ["People compare the height of the columns", "PowerPoint cannot do anything else", "It looks more modern", "To save space"], "If the lower part is cut off, the heights are wrong."),
    learn("Cut and uncut", "<p>This chart starts at 95. Try it: click the chart and open the scale (<strong>Format Axis</strong>). Change the <strong>Minimum</strong> to <strong>0</strong>. How big is the change now?</p>", deck=deck(VI(mn=95, mx=102, mu=1), **SC),
          after="<p>From 96 to 101 are five visitors more. This is nice, but it is not a rocket.</p>", rem=True),
    q("A line chart of the temperature of a patient goes from 36 to 40 degrees. The axis starts at 35. Is this honest?", ["Yes: with a line, people look at the change, and 0 degrees makes no sense", "No: every chart in the world must start at 0, also a line chart", "No, use a pie chart", "Yes, but only in winter"], "In a line chart, the direction counts and not the height. Say in the axis title where it starts.", title="Predict the result"),
    fill("Complete the rules for honest charts.", ["Columns start at [[0]].", "Show [[all]] the months.", "Say the [[source]].", "The title is [[true]]."], ["100", "red"], "If you leave out a bad month, somebody will find it."),
    task("Find the mistake: the cut axis", "<p>In this chart, June looks many times bigger than March.</p><ol><li>Let the value axis start at <strong>0</strong>.</li></ol>", deck(VI(mn=95), **SC), [ex("fromzero", "The value axis starts at 0", slide=1)], sol([VI(mn=95)], "[Change Chart 1, slide 1: Scale 0 to 120 in steps of 20]"), "Click the chart. Then click Format Axis and type 0 for Minimum."),
    task("Your turn: tell the truth", "<ol><li>Let the axis start at <strong>0</strong>.</li><li>The title says that visitors explode. Change it to <strong>Visitors go up by five a day</strong>.</li><li>Save as <strong>visitors</strong> in the <strong>Work</strong> folder.</li></ol>", deck(VI("Visitors EXPLODE!", mn=90), save=SAVE_IN, **SC),
         [ex("fromzero", "The value axis starts at 0", slide=1), text("The title says what is true", 1, "title", "Visitors go up by five a day"), saved("visitors")], sol([VI("Visitors go up by five a day", mn=90)], "[Change Chart 1, slide 1: Scale 0 to 120 in steps of 20]", save_line("visitors")), "101 - 96 = 5. The title and the chart must say the same.",
         tip=tip("one honest sentence", "Add one line that a critic would say, for example: <strong>May had two holidays</strong>. It makes people trust you more.")),
], note("A chart is honest when it shows the numbers as they are. Columns start at 0.", ["Double-click the value axis.", "Type <strong>0</strong> for <strong>Minimum</strong>.", "Show all the months, the bad ones too.", "Write where the numbers come from.", "Compare the title with the chart."], AX, "honest-charts",
        ("From zero", "<p>Change the minimum to 95 and look at the difference.</p>", deck(VI(mn=0), **SC), ["The columns have nearly the same height.", "The title says: a few more.", "Chart and title fit together."]),
        ("Cutting the axis to look better", "When somebody sees it, they do not trust your other slides.", "Start at 0"),
        [practice("Easy", "Start at 0", "<p>Change the minimum to <strong>0</strong>.</p>", deck(VI(mn=80), **SC), deck(VI(mn=0)), "<p>It is in Format Axis.</p>")]))

RAW = [["Caf\u00e9", "Cups a day", "Per person"], ["Station Road", "412", "2.4371"], ["Harbour", "1250", "3.1264"], ["Mill Lane", "85", "1.9018"]]
OKT = [["Caf\u00e9", "Cups a day", "Per person"], ["Station Road", "412", "2.4"], ["Harbour", "1250", "3.1"], ["Mill Lane", "85", "1.9"]]


def tab(rows, al="lcc", **kw):
    return table(1, rows, 3, 5.5, 26, ts=24, al=al, **kw)


YEL = [["", "", ""], ["", "", ""], ["paleyellow"] * 3, ["", "", ""]]
TT = {"tools": ["cells", "talign", "tshade", "tstyle"]}
S.lesson("tables-full-of-numbers", "Tables Full of Numbers", "Help people to compare: right-aligned numbers, few decimals and one coloured row.", [
    learn("When a table is better", "<p>Sometimes managers need the exact numbers. Then a table is right. But it must help them to compare.</p>", terms=["Decimals"], img="a-table-that-people-can-read", box=TB,
          cheat=[("Align Right", "For every column with numbers"), ("One coloured row", "The row that you talk about")]),
    q("Why do numbers stand at the right?", ["Then ones are under ones, and tens are under tens", "It saves paper", "The left side of a table is only for pictures and names", "Excel cannot do anything else"], "85, 412 and 1250 are easy to compare when they end at the same place."),
    learn("Before and after", "<p>Try it: click in the column <strong>Cups a day</strong> and click <strong>Align Right</strong>. Do the same for the last column. Then click in the row <strong>Harbour</strong> and give it a colour with <strong>Select Row</strong> and <strong>Shading</strong>.</p>", deck=deck(only("Harbour sells the most", tab(RAW)), **TT),
          after="<p>One question is left: does anybody need 2.4371 cups? No. 2.4 is enough.</p>", rem=True),
    q("Your table has 14 rows and 9 columns. What do you do?", ["Show the five most important rows, and give the full table as a file", "Use 9 pt", "Use three slides for the table, and read every row aloud", "Delete the header"], "On a slide, a table is for a few numbers. The full table belongs in Excel or in the appendix.", title="Predict the result"),
    fill("Complete the rules for tables.", ["Words: [[left]]", "Numbers: [[right]]", "Few [[decimals]]", "One row with a [[colour]]"], ["center", "logo"], "Write the unit in the header, not in each cell."),
    task("Find the mistake: numbers in the centre", "<p>85 and 1250 are in the middle, so they are hard to compare.</p><ol><li>Align the two columns with numbers to the <strong>right</strong>.</li></ol>", deck(only("Harbour sells the most", tab(OKT)), **TT), [chk("table", "Both columns with numbers are at the right", "The table {got}.", slide=1, align={"2": "right", "3": "right"})], sol([only("Harbour sells the most", tab(OKT))], "[Change Table 1, slide 1: Align column 2 Right, Align column 3 Right]"), "Click in a cell of the column. Then click Align Right."),
    task("Your turn: a table for the meeting", "<ol><li>Change the numbers in the last column to one decimal: <strong>2.4</strong>, <strong>3.1</strong> and <strong>1.9</strong>.</li><li>Align the two columns with numbers to the <strong>right</strong>.</li><li>Give the row <strong>Harbour</strong> the shading <strong>Pale Yellow</strong>.</li><li>Save as <strong>cups</strong> in the <strong>Work</strong> folder.</li></ol>", deck(only("Harbour sells the most", tab(RAW)), save=SAVE_IN, **TT),
         [chk("cells", "The numbers have one decimal", "The table {got}.", slide=1, is_=OKT), chk("table", "Both columns with numbers are at the right", "The table {got}.", slide=1, align={"2": "right", "3": "right"}), chk("cells", "Only the row Harbour is pale yellow", "The table {got}.", slide=1, shade={"row 3": "paleyellow", "row 2": "", "row 4": ""}), saved("cups")],
         sol([only("Harbour sells the most", tab(RAW))], "[Type in Table 1, row 2, column 3, slide 1: 2.4]", "[Type in Table 1, row 3, column 3, slide 1: 3.1]", "[Type in Table 1, row 4, column 3, slide 1: 1.9]", "[Change Table 1, slide 1: Align column 2 Right, Align column 3 Right, Shading row 3 Pale Yellow]", save_line("cups")), "For the colour: click in the row, choose Select Row, then Shading.",
         tip=tip("sort the rows", "Put the biggest number first, not the first letter of the alphabet. Then people see the order at once.")),
], note("A good table helps people to compare. Numbers are right-aligned, short, and one row has a colour.", ["Click in a column with numbers.", "Choose <strong>Table Layout</strong> &gt; <strong>Align Right</strong>.", "Delete decimals that nobody needs.", "Give your most important row a pale colour.", "Say in the title what the table shows."], TB, "a-table-that-people-can-read",
        ("Ready for the meeting", "<p>Where does your eye go first?</p>", deck(only("Harbour sells the most", tab(OKT, "lrr", sh=YEL)), **TT), ["The numbers end at the same place.", "One decimal is enough.", "The coloured row is the message of the title."]),
        ("Many colours in a table", "People look for a meaning that is not there.", "Give a colour to one row"),
        [practice("Easy", "One decimal", "<p>Change <strong>4.8333</strong> to <strong>4.8</strong>.</p>", deck(only("Happy guests", table(1, [["Caf\u00e9", "Stars"], ["Harbour", "4.8333"]], 5, 6, 18, ts=24, al="lr")), **TT), deck(only("Happy guests", table(1, [["Caf\u00e9", "Stars"], ["Harbour", "4.8"]], 5, 6, 18, ts=24, al="lr"))), "<p>Click in the cell and type.</p>")]))

WT = [["Month", "Minutes"], ["February", 5], ["March", 5], ["April", 6], ["May", 7]]


def low(data, title):
    return {**chart(data, title), "y": 9.8, "h": 8.6}


DASH = [kpi(1, "Cups in May", "31,000", "Target: 30,000", "good"), kpi(2, "Waiting time", "7 min", "Target: 5 min", "bad"), kpi(3, "Stars", "4.4", "Target: 4.5", "watch")]
BADD = [DASH[0], kpi(2, "Waiting time", "7 min", "Target: 5 min", "good"), DASH[2]]
MAY = "May was good, but people wait too long"
S.lesson("a-dashboard-on-one-slide", "A Dashboard on One Slide", "Put the most important numbers in tiles, with one chart under them.", [
    learn("Everything in ten seconds", "<p>A manager opens your slide between two meetings and has ten seconds. Three numbers, one chart and one sentence must be enough.</p>", terms=["Dashboard", "KPI"], img="a-dashboard-on-one-slide", box=DB,
          cheat=[("Tile", "Name, number, target and status"), ("One chart", "The reason for the most important number")]),
    q("Which three numbers belong on the dashboard of a caf\u00e9?", ["Cups sold, waiting time, stars from guests", "Chairs, tables, lamps", "The birthdays of the staff", "All the numbers that are in the till"], "They change every month, and people can do something about them."),
    learn("Build a tile", "<p>Try it: open <strong>KPI Tile</strong> and choose a tile. Change its number and its status. What tells you the status, besides the colour?</p><p>Click <strong>Insert a Tile</strong> and fill in a fourth one.</p>", deck=deck(only(MAY, *DASH, low(WT, "Waiting time in minutes")), tools=["place"], adv=["kpi"]),
          after="<p>There is a sign and a word. So people who cannot see red and green can read it too.</p>", rem=True),
    q("The waiting time is 7 minutes. The target is 5 minutes. Which status is right?", ["Off target", "On target", "No status", "It depends on the colour"], "For time and for cost, less is better. 7 is more than 5, so it is off target.", title="Predict the result"),
    fill("Complete the parts of a tile.", ["The [[name]] of the number", "The number, very [[big]]", "The [[target]]", "A sign and a [[word]]"], ["small", "song"], "The title of the slide says what all the tiles mean together."),
    task("Find the mistake: a wrong status", "<p>One of the tiles says <strong>On target</strong>, but this is not true.</p><ol><li>Change its status to <strong>Off target</strong>.</li></ol>", deck(only(MAY, *BADD), tools=[], adv=["kpi"]), [adv("The waiting time is off target", key="ks", is_="bad", slide=1, of={"pic": "kpi2"}), adv("The cups are still on target", key="ks", is_="good", slide=1, of={"pic": "kpi1"})], sol([only(MAY, *BADD)], "[Set KPI 2, slide 1: Status Off target]"), "Compare each number with its target. Is less better, or more?"),
    task("Your turn: finish the dashboard", "<ol><li>Click <strong>Insert a Tile</strong>. The new tile is <strong>KPI 3</strong>.</li><li>It measures <strong>Bread waste</strong>. The number is <strong>12 kg</strong>, compared with <strong>Target: 15 kg</strong>. Choose the right status.</li><li>Give <strong>KPI 1</strong> the right status too.</li><li>Save as <strong>dashboard</strong> in the <strong>Work</strong> folder.</li></ol>", deck(only("Less waste, but fewer guests", kpi(1, "Guests", "5,200", "Target: 6,000"), kpi(2, "Stars", "4.6", "Target: 4.5", "good")), tools=["place"], adv=["kpi"], save=SAVE_IN),
         [adv("The new tile has its words", want={"kl": "Bread waste", "kn": "12 kg", "kt": "Target: 15 kg"}, slide=1, of={"pic": "kpi3"}), adv("The status of Bread waste is right", key="ks", is_="good", slide=1, of={"pic": "kpi3"}), adv("The status of Guests is right", key="ks", is_="bad", slide=1, of={"pic": "kpi1"}), saved("dashboard")],
         sol([only("Less waste, but fewer guests", kpi(1, "Guests", "5,200", "Target: 6,000"), kpi(2, "Stars", "4.6", "Target: 4.5", "good"))], "[Insert a Tile, slide 1]", "[Set KPI 3, slide 1: What it measures Bread waste; Number 12 kg; Compared with Target: 15 kg; Status On target]", "[Set KPI 1, slide 1: Status Off target]", save_line("dashboard")), "For waste, less is better. For guests, more is better.",
         tip=tip("the same place every month", "Keep every tile in the same place each month. After three months, managers read your page in five seconds.")),
], note("A dashboard shows the most important numbers on one page. Each tile has a name, a number, a target and a status.", ["Choose three or four numbers.", "Build one tile and group it.", "Copy the tile and distribute the copies.", "Add one chart with the reason.", "Write the meaning in the title."], DB, "a-dashboard-on-one-slide",
        ("A page for May", "<p>Look at it for ten seconds. What do you remember?</p>", deck(only(MAY, *DASH, low(WT, "Waiting time in minutes")), tools=["show"], adv=["kpi"]), ["Two numbers are fine or nearly fine.", "One is off target.", "The chart shows this one."]),
        ("Only red and green", "Many people cannot see the difference, and a black and white print loses it.", "Add a sign and a word"),
        [practice("Easy", "New number", "<p>Change the number of <strong>KPI 1</strong> to <strong>4.7</strong>.</p>", deck(only("Stars in June", kpi(1, "Stars", "4.4", "Target: 4.5", "good")), tools=[], adv=["kpi"]), deck(only("Stars in June", kpi(1, "Stars", "4.7", "Target: 4.5", "good"))), "<p>The status fits now too.</p>")]))

TOOLS_ = [["Sales", 90], ["Steel", -34], ["Staff", -28], ["Transport", -10], ["Profit", 18]]
SPADE = [["Month", "Spades", "Target"], ["March", 150, 200], ["April", 210, 200], ["May", 260, 200]]
G = [first("What to do in the summer", "Stonebridge Garden Tools"), only("Steel is our biggest cost"), only("Spades", chart(SPADE, "Spades sold", mn=100)), only("Pruning saws are the new star", own("slope", "A slope chart of three tools", sd=[["Rakes", 60, 55], ["Pruning saws", 25, 80], ["Buckets", 45, 40]], sy=["2025", "2026"], wtt="Sold each week")), only("A good spring, but late parcels", kpi(1, "Profit", "18", "Target: 15"), kpi(2, "Late parcels", "9 %", "Target: 4 %"))]
GX = [G[0], G[1], {**G[2], "title": "Spades beat the target since April"}, G[3], G[4]]
S.lesson("section-4-quiz-and-project", "Section 4 Quiz and Project", "Test yourself, then make the data slides for a garden tool company.", [
    learn("What you can do now", "<p>Now you can:</p><ul><li>turn a number into a decision</li><li>make a waterfall chart and a slope chart</li><li>show a target</li><li>keep charts honest</li><li>make clear tables and a dashboard</li></ul><p>This lesson has a short quiz and a project.</p>"),
    q("\u201cWe lose three customers in ten.\u201d Which question does this answer?", ["So what?", "What time is it?", "Now what?", "Who made it?"], "It says why the waiting time matters."),
    q("Which column of a waterfall chart starts at 0?", ["A total", "Every column", "Every decrease", "Only the second one"], "The steps start where the last column ended."),
    q("The axis of a column chart may start at 95 if the title is honest.", False, "The columns still have the wrong height. Start at 0."),
    q("You compare six products in 2025 and 2026. Which chart shows best who went up?", ["A slope chart", "A pie chart", "Six pie charts", "A map"], "Each product is one line, and it goes up or down."),
    q("What makes a tile readable for people who cannot see red and green?", ["A sign and a word for the status", "A darker red and a lighter green", "A bigger tile", "A blinking tile"], "The colour is only an extra help."),
    q("In a table, numbers are easier to compare at the right.", True, "Then ones are under ones, and tens are under tens."),
    fill("Complete the table.", ["Way to a result: [[waterfall]]", "Before and after: [[slope]] chart", "What you want: [[target]]", "One page of numbers: [[dashboard]]", "Column axis starts at [[0]]"], ["pie", "95"], "Five words from this section."),
    task("Project: Stonebridge Garden Tools", "<p>The managers decide about the summer. Finish the four slides with data.</p><ol><li>Slide 2: insert the waterfall chart. Set <strong>Sales</strong> and <strong>Profit</strong> as totals. [3]</li><li>Slide 3: show the target as a <strong>line</strong>, and let the axis start at <strong>0</strong>. [2]</li><li>Slide 3: change the title to a sentence with the words <strong>target</strong> and <strong>April</strong>, at least 4 words. [1]</li><li>Slide 4: highlight the line of the title, and turn on the names beside the lines. [2]</li>"
         "<li>Slide 5: give both tiles the right status. [2]</li><li>Save as <strong>garden-tools</strong> in the <strong>Work</strong> folder. [2]</li></ol><p>12 marks.</p>",
         deck(*G, tools=["cscale", "celems", "cdata"], adv=["waterfall", "combo", "slope", "kpi"], ad={"wfd": TOOLS_}, save=SAVE_IN),
         [ex("wfall", "Slide 2 has the waterfall chart", slide=2, data=TOOLS_), ex("wfall", "Sales and Profit are totals", slide=2, totals=["Sales", "Profit"]), adv("The target is a line", key="s2", is_="line", slide=3, of=C1), ex("fromzero", "The axis on slide 3 starts at 0", slide=3), says("The title of slide 3 is the message", 3, ["target", "April"], 4, box="title"),
          adv("Pruning saws has the colour", key="hs", is_="Pruning saws", slide=4, of={"pic": "slope"}), adv("The names are beside the lines", key="sn", is_=True, slide=4, of={"pic": "slope"}), adv("The status of Profit is right", key="ks", is_="good", slide=5, of={"pic": "kpi1"}), adv("The status of Late parcels is right", key="ks", is_="bad", slide=5, of={"pic": "kpi2"}), saved("garden-tools")],
         sol(GX, "[Insert Waterfall Chart, slide 2]", "[Set Waterfall chart, slide 2: Totals Sales + Profit; Heading of the chart From sales to profit]", "[Change Chart 1, slide 3: Scale 0 to 300 in steps of 50]", "[Set Chart 1, slide 3: Second series Line]", "[Set Slope chart, slide 4: Highlight Pruning saws; Names beside the lines on]", "[Set KPI 1, slide 5: Status On target]", "[Set KPI 2, slide 5: Status Off target]", save_line("garden-tools")),
         "Go from slide to slide. Each box in the ribbon works on one of them.", tip=tip("read only the titles", "At the end, read the five titles. Do they answer the question on slide 1?"), project=True),
    learn("Now try it in PowerPoint", "<p>Do the same project in the real program.</p><ol><li>Download the practice file and open it.</li><li>Slide 2: <strong>Insert</strong> &gt; <strong>Chart</strong> &gt; <strong>Waterfall</strong>. The numbers are in the notes under the slide.</li><li>Slide 3: <strong>Change Chart Type</strong> &gt; <strong>Combo</strong>, and <strong>Format Axis</strong> &gt; <strong>Minimum</strong> 0.</li><li>Slide 4: click a line and change its colour. Add a data label with the <strong>Series Name</strong> to the last point.</li><li>Slide 5: change the colour, the sign and the word of each tile.</li></ol>", practice=True,
          after="<p>Compare your work with the model answer. The waterfall chart in the model answer is a picture, because it is a new kind of chart that our program cannot write. Yours is a real chart, and that is better.</p>"),
])
if __name__ == "__main__":
    S.write()
