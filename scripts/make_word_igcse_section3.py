"""Builds content/word-igcse/section-3.json (Word for IGCSE ICT, Section 3 Columns and Breaks). Run: python3 scripts/make_word_igcse_section3.py
Checked on 26 Dec 2026 against Microsoft support: Insert a section break (Layout > Breaks: Next Page, Continuous, Even Page, Odd Page), Use section breaks to change the layout, Columns dialog box
(Page Setup > Columns > More Columns: number, width and spacing, Equal column width, Line between, Apply to), Unbalanced and balanced columns (a continuous break balances the columns)."""
from make_word_igcse_section2 import FOLDERS, LCB, LCS, LCT
from make_word_igcse_section1 import MARGINS, TIP_NAME
from word_igcse_lib import *

T = {
    "Section": "A part of a document with its own page settings, such as columns or margins.",
    "Section break": "A mark that ends one section and starts the next one.",
    "Column break": "Moves the text after it to the top of the next column.",
    "Continuous section break": "Starts a new section on the same page.",
    "Next page section break": "Starts a new section on a new page.",
    "Columns": "Strips of text side by side, as in a newspaper.",
    "Spacing (columns)": "The empty space between two columns.",
    "Equal column width": "The tick box that makes all columns the same width. Clear it to type your own widths.",
    "Line between": "The tick box that draws a line between the columns.",
    "Apply to": "The list where you choose which part of the document gets the setting.",
    "Gutter": "Extra space at the edge where the pages are joined.",
    "Binding": "Joining the pages of a document at one side, with staples, rings or glue.",
}
REM = {
    1: ["If the layout changes, use a section break.", "If only the place of the text changes, use a page break or a column break."],
    2: ["A continuous section break changes the layout on the same page.", "Turn on Show/Hide to see your breaks."],
    3: ["Use More Columns to type the exact spacing.", "Check Apply to before you click OK."],
    4: ["The widths and the spacing together must fit between the margins.", "Use a column break to start a part at the top of the next column."],
    5: ["Put a next page section break before and after the landscape page.", "Click in the wide section first, then change the orientation."],
    6: ["Type exact margins in Custom Margins.", "The gutter is extra. Word adds it to the margin at the join."],
}
term = cards(T)
N = ["Museum News", "Every month we tell you what is new in the old station. This month there are three stories, and one of them is about a spider.",
     "A clock comes home", "In 1938, a sailor took a small brass clock from the station to his ship. Last week his granddaughter brought it back. It had been around the world twice, and it was only nine minutes slow.",
     "The night of the bells", "On the first Friday of next month, all the clocks in the long hall will strike ten together. Bring a cushion. After the bells there is hot chocolate in the old ticket office.",
     "Who stopped the tower clock?", "For two days, the tower clock stopped at four in the morning. Imani climbed up with a lamp and found the reason: a spider had made her web between two wheels. The spider now lives in the garden, and the clock is right again.",
     "Write to us", "Do you have a story about a clock? Send it to the museum, and we may print it next month."]
def news(*brk, only=99):   # noqa: E302
    out = [styled(t, LCT if k == 0 else LCS if k % 2 == 0 else ("LC-Body", LCB[1], "al:justify ls:1.2 sa:6")) for k, t in enumerate(N)]
    return out[:only]
LCB2 = ("LC-Body", LCB[1], "al:justify ls:1.2 sa:6")   # noqa: E305
ST = style_defs(LCT, LCS, LCB2)
TOOLS = ["breaks", "cols", "setup", "select"]
def pg(*q, tools=TOOLS, **kw):   # noqa: E302
    page = kw.pop("page", None)
    return paper(*q, styles=ST, tools=tools, page=page, **kw)


BREAKS = {"path": "Layout > Breaks", "note": "The page break and the column break are at the top of the list. The section breaks are under them. Click <strong>\u00b6</strong> on the Home tab to see every break."}
CONTB = {"path": "Layout > Breaks > Continuous", "note": "Click at the start of the first paragraph of the new section before you do this."}
COLS = {"path": "Layout > Columns > More Columns", "note": "If you select the text first, <strong>Apply to</strong> says <strong>Selected text</strong>. Then Word adds the section breaks for you."}
WIDTHS = {"path": "Layout > Columns > More Columns", "note": "Clear <strong>Equal column width</strong>, then type each width. For a column break: <strong>Layout</strong> &gt; <strong>Breaks</strong> &gt; <strong>Column</strong>, or <kbd>Ctrl</kbd> + <kbd>Shift</kbd> + <kbd>Enter</kbd>."}
WIDEP = {"path": "Layout > Orientation > Landscape", "note": "Click in the wide section first. Orientation changes only the section where your cursor is."}
GUT = {"path": "Layout > Margins > Custom Margins", "note": "<strong>Gutter</strong> is beside the margins. Leave <strong>Gutter position</strong> at <strong>Left</strong>, unless the task says something else."}
TIP_SPACE = tip("exact spacing", "The space between columns is often worth a mark of its own. Read the number and the unit: 1 cm is not the same as 1.25 cm.")
TIP_TITLE = tip("where the columns start", "Read the task carefully: the title and the first paragraph are often <strong>not</strong> in columns.")
TIP_WHY = tip("purpose of a break", "Theory questions can ask what a break is for. Name what changes: the page, the column or the layout.")
TIP_ONE = tip("one landscape page", "At the end, look at all the pages in the small view. Only the page that the task names should be landscape.")
ALL_THERE = HAS("and we may print it next month", "All the stories are still there", "Some text is missing. Click Undo.")


def lessons():
    out = []
    out.append(lesson(
        "which-break-and-why", "Page, Section and Column Breaks", "Choose the right break, and say why.",
        learn("Three kinds of breaks",
              "<p>You know the page break. There are two more kinds.</p><!--term--><!--term--><!--term-->", terms=[term("Section"), term("Section break"), term("Column break")], image=img("which-break"),
              after="<p>Why do you need sections? Without them, a setting such as two columns changes the <strong>whole</strong> document.</p>", word=BREAKS, cheat=cheat(("Layout > Breaks", "Page, column and section breaks"))),
        quiz("Page 4 needs to be landscape, and the other pages portrait. Which break do you use?", ["A next page section break", "A page break", "A column break", "A continuous section break"], "The layout changes, so you need a section. It also needs a new page."),
        learn("See the breaks",
              "<p>This page has breaks already. You just cannot see them.</p><ol><li>Click <strong>\u00b6</strong>. How many section breaks are there?</li><li>Click at the start of <strong>A clock comes home</strong> and press <kbd>Backspace</kbd>. What happens to the text above?</li><li>Click <strong>Undo</strong>.</li></ol>",
              doc=pg(*news(only=2), cut(CONT), *news(only=6)[2:], cut(CONT, cols=2), *news()[8:]),
              after="<p>When you delete a section break, the text above it gets the layout of the section <strong>below</strong>. So the title went into two columns too.</p>", word=TIP_WHY, cheat=cheat(("Backspace after a break", "Deletes the break")), remember=REM[1]),
        predict("The text after a column break moves. Where does it go?", ["To the top of the next column", "To the next page", "To the end of the document", "Into the footer"], "If there is no next column on the page, it goes to the first column of the next page."),
        fill("Complete the sentences.", ["New layout, same page: a", "[[continuous]] section break.", "Same layout, new page: a", "[[page]] break."], ["column", "footer"], "A section break is needed only when the layout changes."),
        task("Find the mistake: the wrong break",
             "<p><strong>Write to us</strong> should be on page 2, with the same layout. Somebody used a <strong>column break</strong> and pressed <kbd>Enter</kbd> a few times.</p><ol><li>Take away the column break and the empty lines.</li><li>Put a <strong>page break</strong> above <strong>Write to us</strong>.</li></ol>",
             (d := pg(*news(only=4), COLB, "", "", *news()[8:], marks=True)), "Click \u00b6 to see the marks. Click at the start of Write to us and press Backspace until everything above it is gone.",
             [ABOVE("Write to us", "page"), COUNT("col", 0, "There is no column break left", "There is still {got} column break. Click after it and press Backspace."), NO_BLANK],
             (lambda s: (s.d.__setitem__("paras", [q for q in s.d["paras"] if words_of(q) not in ("", COLB)]), s.say("Click at the start of Write to us. Press Backspace until the empty lines and the column break are gone."), s.brk("Write to us", PAGEB))[-1])(Sol(d))),
        task("Your turn: three breaks",
             "<p>Put the right break in each place.</p><ol><li><strong>A clock comes home</strong>: a new section starts here, on the <strong>same</strong> page.</li><li><strong>The night of the bells</strong>: a new <strong>page</strong>, with the same layout.</li><li><strong>Write to us</strong>: a new section on a <strong>new page</strong>.</li></ol>",
             (d := pg(*news(only=6), *news()[8:])), "Always click at the start of the line first.", [ABOVE("A clock comes home", "cont"), ABOVE("The night of the bells", "page"), ABOVE("Write to us", "next"), ALL_THERE],
             Sol(d).brk("A clock comes home", CONT).brk("The night of the bells", PAGEB).brk("Write to us", NEXT)),
    ))

    out.append(lesson(
        "a-continuous-section-break", "A Continuous Section Break", "Change the layout in the middle of a page.",
        learn("A title over two columns",
              "<p>In a newspaper, the title goes across the page, and the stories are in columns under it. For this, the page needs two sections.</p><!--term--><!--term-->"
              "<ol><li>Click at the start of <strong>A clock comes home</strong>.</li><li>Click <strong>Breaks</strong> &gt; <strong>Section Breaks: Continuous</strong>.</li><li>Click <strong>Columns</strong> &gt; <strong>Two</strong>.</li></ol>",
              terms=[term("Continuous section break"), term("Next page section break")], image=img("sections-of-a-page"), doc=pg(*news(only=8)),
              after="<p>The title and the first paragraph stay in one column, because they are in another section.</p>", word=CONTB, cheat=cheat(("Breaks > Continuous", "New layout on the same page"))),
        quiz("You click Two Columns, and the title goes into a column too. What did you forget?", ["A section break under the title", "A page break above the title", "A bigger font for the title", "A header with the title"], "Without a section break, the whole document is one section."),
        learn("Back to one column",
              "<p>The last part should go across the page again. So it needs one more section.</p><ol><li>Click at the start of <strong>Write to us</strong>.</li><li>Add a <strong>continuous</strong> section break.</li><li>Click <strong>Columns</strong> &gt; <strong>One</strong>.</li></ol>",
              doc=pg(*news(only=2), cut(CONT), *news()[2:], page={"cols": 2}),
              after="<p>Did you see it? As soon as a continuous break ends the section, Word makes the two columns the <strong>same length</strong>.</p>", word=TIP_TITLE, cheat=cheat(("Continuous break after columns", "Makes the columns the same length")), remember=REM[2]),
        predict("A page has a title, then two columns, then one wide paragraph at the end. How many sections does it have?", ["3", "1", "2", "4"], "One column, two columns, one column: the layout changes twice, so there are two breaks and three sections."),
        fill("Complete the sentences.", ["A [[continuous]] break stays on", "the same page.", "To see breaks, click", "[[Show/Hide]]."], ["next page", "Columns"], "Two breaks make three sections."),
        task("Find the mistake: the title is in a column",
             "<p>The title and the first paragraph should go across the page. The stories should stay in <strong>two</strong> columns.</p><p>Correct the layout.</p>",
             (d := pg(*news(only=6), page={"cols": 2})), "Put a continuous break at the start of A clock comes home. Then click in the title and choose Columns, One.",
             [ABOVE("A clock comes home", "cont"), SEC("Museum News", "The title is in one column", "Click in the title. Then choose Columns, One.", cols=1), SEC("A clock comes home", "The stories are in two columns", "Click in a story. Then choose Columns, Two.", cols=2)],
             Sol(d).brk("A clock comes home", CONT).sec("Museum News", "Click in the title. Click Columns, One.", cols=1)),
        task("Your turn: one, two, one",
             "<p>Give this page three sections.</p><ul><li>The title and the first paragraph: <strong>one</strong> column</li><li>The three stories: <strong>two</strong> columns</li><li><strong>Write to us</strong> and its text: <strong>one</strong> column</li></ul>",
             (d := pg(*news())), "First add both continuous breaks. Then click in a story and choose Two.",
             [ABOVE("A clock comes home", "cont"), ABOVE("Write to us", "cont"), SEC("Museum News", "The title is in one column", "Click in it and choose Columns, One.", cols=1), SEC("The night of the bells", "The stories are in two columns", "Click in a story and choose Columns, Two.", cols=2), SEC("Write to us", "The last part is in one column", "Click in it and choose Columns, One.", cols=1), ALL_THERE],
             Sol(d).brk("A clock comes home", CONT).brk("Write to us", CONT).sec("The night of the bells", "Click in a story. Click Columns, Two.", cols=2)),
    ))

    out.append(lesson(
        "two-columns-with-exact-spacing", "Two Columns with Exact Spacing", "Set the number of columns and the space between them.",
        learn("More Columns",
              "<p>The button <strong>Two</strong> always makes the same space between the columns: 1.25 cm. An exam task gives you another number.</p><!--term--><!--term-->"
              "<ol><li>Click in a story.</li><li>Click <strong>Columns</strong> &gt; <strong>More Columns</strong>.</li><li>Type <strong>2</strong> columns and <strong>3</strong> cm at <strong>Spacing</strong>. Click <strong>OK</strong>.</li></ol>",
              terms=[term("Columns"), term("Spacing (columns)")], image=img("space-between-columns"), doc=pg(*news(only=2), cut(CONT), *news(only=6)[2:]),
              after="<p>The columns got narrower, because the space between them is bigger.</p>", word=COLS, cheat=cheat(("Columns > More Columns", "Exact number, width and spacing"))),
        quiz("The text area is 16 cm wide. You need two equal columns with 2 cm between them. How wide is each column?", ["7 cm", "8 cm", "6 cm", "9 cm"], "16 - 2 = 14, and half of 14 is 7. Word works this out for you."),
        learn("A faster way: select first",
              "<p>If you <strong>select</strong> the text first, Word adds the section breaks by itself.</p><ol><li>Select from <strong>A clock comes home</strong> to the end of the story about the bells.</li><li>Click <strong>Columns</strong> &gt; <strong>More Columns</strong>. Look at <strong>Apply to</strong>: it says <strong>Selected text</strong>.</li><li>Type <strong>2</strong> columns and <strong>1</strong> cm. Click <strong>OK</strong>.</li><li>Click <strong>\u00b6</strong> to see the two breaks.</li></ol>",
              doc=pg(*news(only=6), *news()[8:]), after="<p>Both ways are fine. Selecting is faster, but check the breaks at the end.</p>", word=TIP_SPACE, cheat=cheat(("Select, then Columns", "Word adds the section breaks")), remember=REM[3]),
        predict("You change the spacing from 1 cm to 2 cm. The columns stay equal. What happens to their width?", ["They get narrower", "They get wider", "They stay the same", "One column disappears"], "The margins do not move, so the extra space has to come from the columns."),
        fill("Complete the sentences.", ["The gap between columns is", "the [[spacing]].", "For exact numbers, click", "[[More Columns]]."], ["margin", "Three"], "Check the unit: centimeters."),
        task("Find the mistake: almost right",
             "<p>The task asked for two columns with <strong>1 cm</strong> between them and <strong>no line</strong> between the columns. Look at this page.</p><p>Correct the settings of the columns.</p>",
             (d := pg(*news(only=2), cut(CONT), *news(only=8)[2:], page={"sx": sx(2, 1.25, line_=1)})), "Click in a story, then Columns, More Columns.",
             [SEC("A clock comes home", "The stories are in two columns, 1 cm apart, with no line", "Use More Columns.", cols=2, gap=1, line=False), SEC("Museum News", "The title is still in one column", "Click Undo.", cols=1)],
             Sol(d).sec("A clock comes home", "Click in a story. More Columns: Spacing 1, no tick at Line between. Click OK.", gap=1, line_=0)),
        task("Your turn: columns for the stories",
             "<p>Set the text <strong>from A clock comes home to the end</strong> of the document in <strong>two columns</strong> of the same width, with <strong>2 cm</strong> between them. The title and the first paragraph stay in one column.</p>",
             (d := pg(*news())), "Select from A clock comes home to the end, or add a continuous break first. Then use More Columns.",
             [SEC("Museum News", "The title is in one column", "Click in it and choose Columns, One.", cols=1), SEC("Every month", "The first paragraph is in one column", "The break should be at the start of A clock comes home.", cols=1), SEC("A clock comes home", "The stories are in two equal columns, 2 cm apart", "Use More Columns.", cols=2, gap=2, widths=[]), SEC("Write to us", "The last part is in the same two columns", "The columns go on to the end of the document.", cols=2, gap=2), ALL_THERE],
             Sol(d).brk("A clock comes home", CONT).sec("A clock comes home", "Click in a story. More Columns: 2 columns, Spacing 2. Click OK.", cols=2, gap=2)),
    ))

    out.append(lesson(
        "three-columns-and-column-breaks", "Three Columns, Widths and Column Breaks", "Make columns of different widths, and choose where a column ends.",
        learn("Columns of different widths",
              "<p>Columns do not have to be the same width.</p><!--term--><!--term-->"
              "<ol><li>Click in a story and click <strong>Columns</strong> &gt; <strong>More Columns</strong>.</li><li>Take away the tick at <strong>Equal column width</strong>.</li><li>Type <strong>9.5</strong> for column 1, <strong>5</strong> for column 2 and <strong>1.4</strong> for the spacing. Click <strong>OK</strong>.</li></ol>",
              terms=[term("Equal column width"), term("Line between")], image=img("unequal-columns"), doc=pg(*news(only=2), cut(CONT), *news(only=8)[2:], page={"cols": 2}),
              after="<p>9.5 + 1.4 + 5 = 15.9 cm. That is just enough, because the text area is 15.92 cm wide.</p>", word=WIDTHS, cheat=cheat(("Equal column width off", "Type a width for each column"))),
        quiz("The text area is 16 cm. Which columns fit exactly?", ["10 cm and 5 cm, with 1 cm between", "10 cm and 6 cm, with 1 cm between", "9 cm and 9 cm, with 1 cm between", "12 cm and 5 cm, with 1 cm between"], "10 + 1 + 5 = 16. The others are too wide."),
        learn("Start at the top of the next column",
              "<p>A subheading at the bottom of a column looks lost. A column break moves it up to the next column.</p><ol><li>Click at the start of <strong>The night of the bells</strong>.</li><li>Click <strong>Breaks</strong> &gt; <strong>Column</strong>.</li></ol>",
              doc=pg(*news(only=2), cut(CONT), *news(only=8)[2:], page={"cols": 3, "gap": 1}),
              after="<p>Now the first story has a column of its own. Try it with the next story too.</p>", word=BREAKS, cheat=cheat(("Breaks > Column", "The rest starts in the next column")), remember=REM[4]),
        predict("You press Enter ten times to push a heading into the next column. Then somebody adds a line above it. What happens?", ["The heading moves down again", "The heading stays at the top", "The new line disappears", "The page gets a third column"], "Empty lines move with the text. A column break always starts the next column."),
        fill("Complete the sentences.", ["For your own widths, clear", "[[Equal column width]].", "To end a column early, use a", "[[column break]]."], ["Line between", "page number"], "Add the widths and the spaces: they must fit."),
        task("Find the mistake: pushed with empty lines",
             "<p>Somebody pressed <kbd>Enter</kbd> to move <strong>The night of the bells</strong> to the second column.</p><ol><li>Delete the empty lines.</li><li>Use a <strong>column break</strong>.</li></ol>",
             (d := pg(*news(only=2), cut(CONT), *news(only=4)[2:], *[""] * 6, *news(only=8)[4:], page={"cols": 2}, marks=True)), "Click at the start of the heading and press Backspace until it is under the story. Then use Breaks, Column.",
             [NO_BLANK, ABOVE("The night of the bells", "col"), SEC("The night of the bells", "The stories are still in two columns", "Click Undo.", cols=2)],
             (lambda s: (s.d.__setitem__("paras", [q for q in s.d["paras"] if words_of(q)]), s.say("Click at the start of the heading. Press Backspace until the empty lines are gone."), s.brk("The night of the bells", COLB))[-1])(Sol(d))),
        task("Your turn: three stories, three columns",
             "<p>Change the section with the stories.</p><ol><li><strong>Three</strong> equal columns, with <strong>0.8 cm</strong> between them and a <strong>line</strong> between the columns.</li><li>Each story starts at the top of its own column. Use <strong>column breaks</strong>.</li></ol>",
             (d := pg(*news(only=2), cut(CONT), *news(only=8)[2:])), "You need two column breaks: above the second story and above the third one.",
             [SEC("A clock comes home", "There are three columns, 0.8 cm apart, with a line", "Use More Columns.", cols=3, gap=0.8, line=True, widths=[]), ABOVE("The night of the bells", "col"), ABOVE("Who stopped", "col"), SEC("Museum News", "The title is still in one column", "Click Undo.", cols=1)],
             Sol(d).sec("A clock comes home", "Click in a story. More Columns: 3 columns, Spacing 0.8, tick Line between. Click OK.", cols=3, gap=0.8, line_=1).brk("The night of the bells", COLB).brk("Who stopped", COLB)),
    ))

    REP = [styled("Clock Report", LCT), styled("This report has the numbers of the year. More people came than ever before.", LCB2), styled("Visitors in each month", LCS), styled("Here is the wide table with twelve months. It needs a lot of room, so this page should be landscape.", LCB2), styled("What we plan", LCS), styled("Next year we want to open the tower. It has eighty-one steps and one very loud bell.", LCB2)]
    out.append(lesson(
        "one-landscape-page", "One Landscape Page in a Portrait Document", "Turn one page and leave the others as they are.",
        learn("A page of its own",
              "<p>If you click <strong>Landscape</strong> in a document with one section, every page turns. So the wide page needs a section of its own.</p><!--term-->"
              "<ol><li>Click at the start of <strong>Visitors in each month</strong>. Click <strong>Breaks</strong> &gt; <strong>Section Breaks: Next Page</strong>.</li><li>Do the same at <strong>What we plan</strong>.</li><li>Click in <strong>Visitors in each month</strong> and click <strong>Orientation</strong> &gt; <strong>Landscape</strong>.</li></ol>",
              terms=[term("Apply to")], image=img("one-landscape-page"), doc=pg(*REP, page={"footer": "\tPage {PAGE} of {NUMPAGES}"}),
              after="<p>Only page 2 turned. The page numbers still go on: 1, 2, 3.</p>", word=WIDEP, cheat=cheat(("Next Page break, twice", "One before and one after the wide page"))),
        quiz("How many section breaks do you need for one landscape page in the middle of a portrait document?", ["2", "1", "3", "0"], "One before the wide page and one after it."),
        learn("What if it is the last page?",
              "<p>If the wide page is the last page, one break is enough.</p><ol><li>Add a <strong>next page</strong> section break at <strong>What we plan</strong>.</li><li>Your cursor is in the new section. Click <strong>Orientation</strong> &gt; <strong>Landscape</strong>.</li></ol>",
              doc=pg(*REP), after="<p>The first page is still portrait, because it is in section 1.</p>", word=TIP_ONE, cheat=cheat(("Orientation", "Turns only the section with the cursor")), remember=REM[5]),
        predict("A document has 5 pages and one section. You click in page 3 and choose Landscape. Which pages turn?", ["All five pages", "Only page 3", "Pages 3 to 5", "Pages 1 to 3"], "Orientation belongs to a section, and here all the pages are in the same one."),
        fill("Complete the sentences.", ["Before you turn a page, give it", "its own [[section]].", "Use a [[next page]] section", "break."], ["column", "continuous"], "A page cannot be half portrait and half landscape."),
        task("Find the mistake: two pages turned",
             "<p>Only <strong>Visitors in each month</strong> should be landscape. The last page turned too, because a break is missing.</p><p>Add the break, and turn <strong>What we plan</strong> back to portrait.</p>",
             (d := pg(*REP[:2], cut(NEXT), *REP[2:], page={"sx": sx(land=1), "orient": "landscape"})), "Click at the start of What we plan and add a next page section break. Then choose Orientation, Portrait.",
             [ABOVE("What we plan", "next"), SEC("Visitors in each month", "The page with the table is landscape", "Click in it, then Orientation, Landscape.", orient="landscape"), SEC("What we plan", "The last page is portrait", "Click in it, then Orientation, Portrait.", orient="portrait"), SEC("Clock Report", "The first page is portrait", "Click Undo.", orient="portrait")],
             Sol(d).brk("What we plan", NEXT).sec("What we plan", "Your cursor is in the last section. Click Orientation, Portrait.", land=0)),
        task("Your turn: turn page 2",
             "<p>Put <strong>Visitors in each month</strong> and its text on a <strong>landscape</strong> page of their own. The pages before and after it stay portrait. The document should have <strong>3 pages</strong>.</p>",
             (d := pg(*REP, page={"header": "Sam Reed", "footer": "\tPage {PAGE} of {NUMPAGES}"})), "Add both breaks first.",
             [ABOVE("Visitors in each month", "next"), ABOVE("What we plan", "next"), SEC("Visitors in each month", "The page with the table is landscape", "Click in it, then Orientation, Landscape.", orient="landscape"), SEC("Clock Report", "The first page is portrait", "Click in it, then Orientation, Portrait.", orient="portrait"), SEC("What we plan", "The last page is portrait", "Click in it, then Orientation, Portrait.", orient="portrait"), chk("page", "There are 3 pages", "Your document {got}. It should have 3 pages.", is_={"pages": 3})],
             Sol(d).brk("Visitors in each month", NEXT).brk("What we plan", NEXT).sec("Visitors in each month", "Click in Visitors in each month. Click Orientation, Landscape.", land=1)),
    ))

    BOOK = [styled("The Station Cookbook", LCT), styled("These recipes come from the kitchen of the old station cafe. The cook wrote them on the backs of train tickets.", LCB2), styled("Platform soup", LCS), styled("Cook two onions, four carrots and a cup of red lentils in a liter of water. After twenty minutes, add salt, pepper and the juice of a lemon.", LCB2)]
    out.append(lesson(
        "custom-margins-and-the-gutter", "Custom Margins and the Gutter", "Set exact margins, and leave room for the join of a booklet.",
        learn("Exact margins",
              "<p>The ready-made margins, such as Narrow, are only a start. Tasks give you exact numbers.</p><ol><li>Click <strong>Margins</strong> &gt; <strong>Custom Margins</strong>.</li><li>Type <strong>3</strong> at Top and Bottom, and <strong>2</strong> at Left and Right. Click <strong>OK</strong>.</li></ol>",
              doc=pg(*BOOK), after="<p>If a document has more than one section, look at <strong>Apply to</strong>. It says if the margins change in this section or in the whole document.</p>", word=MARGINS, cheat=cheat(("Custom Margins", "Exact margins in cm"))),
        quiz("A document has three sections. The task says: set all margins to 2 cm. What do you choose at Apply to?", ["Whole document", "This section", "Selected text", "This page"], "Otherwise only one of the three sections changes."),
        learn("Room for the join",
              "<p>A cookbook has many pages, and they are joined at one side.</p><!--term--><!--term-->"
              "<ol><li>Click <strong>Margins</strong> &gt; <strong>Custom Margins</strong>.</li><li>Type <strong>1.5</strong> at <strong>Gutter</strong>. Click <strong>OK</strong>.</li></ol>",
              terms=[term("Gutter"), term("Binding")], image=img("margins-and-gutter"), doc=pg(*BOOK),
              after="<p>The left margin is still 2.54 cm, but the text moved 1.5 cm more to the right.</p>", word=GUT, cheat=cheat(("Gutter", "Extra space for the join")), remember=REM[6]),
        predict("The left margin is 2 cm and the gutter is 1 cm. How far is the text from the left edge of the paper?", ["3 cm", "2 cm", "1 cm", "4 cm"], "The gutter is added to the margin: 2 + 1 = 3."),
        fill("Complete the sentences.", ["The [[gutter]] is extra space for", "the join.", "Word adds it to the", "[[margin]]."], ["header", "column"], "Staples, rings and glue all need some room."),
        task("Find the mistake: a margin in place of a gutter",
             "<p>The task asked for a left margin of <strong>2 cm</strong> and a gutter of <strong>1 cm</strong>. Somebody made the left margin 3 cm and left the gutter at 0.</p><p>The text is in the right place, but the settings are wrong. Correct them.</p>",
             (d := pg(*BOOK, page={"margins": [2, 2, 3, 2]})), "Open Custom Margins. Change Left and Gutter.", [chk("margins_are", "All margins are 2 cm, and the gutter is 1 cm", "Your page {got}. Open Custom Margins.", is_=[2, 2, 2, 2], gutter=1)], Sol(d).margins(2, 2, 2, 2, 1)),
        task("Your turn: a booklet",
             "<p>Set up the page for a small booklet.</p><ol><li>Page size: <strong>A5</strong></li><li>Top and bottom margins: <strong>1.8 cm</strong></li><li>Left and right margins: <strong>1.5 cm</strong></li><li>Gutter: <strong>0.7 cm</strong></li></ol>",
             (d := pg(*BOOK)), "Size is a button of its own. The other numbers are in Custom Margins.",
             [chk("page", "The page size is A5", "Your document {got}. Click Size, then A5.", is_={"size": "a5"}), chk("margins_are", "The margins are 1.8, 1.8, 1.5 and 1.5 cm, and the gutter is 0.7 cm", "Your page {got}. Open Custom Margins.", is_=[1.8, 1.8, 1.5, 1.5], gutter=0.7)],
             Sol(d).page("Click Size, then A5.", size="a5").margins(1.8, 1.8, 1.5, 1.5, 0.7)),
    ))

    HT, HH, HB = ("RB-Title", "b f:arial s:26", "ls:1 sa:10"), ("RB-Head", "b f:arial s:13", "ls:1 sb:8 sa:4"), ("RB-Text", "f:times s:12", "al:justify ls:1.15 sa:6")
    BEE = ["Rooftop Bees", "Sixty thousand bees live on the roof of Marlow Library. This newsletter tells you how they are, and how you can meet them.",
           "How it started", "Three years ago, a swarm of bees sat down on the bicycle of a librarian. She did not run away. She called a beekeeper, and he brought a wooden box. The bees moved in the same afternoon.",
           "A year on the roof", "In spring the bees visit the cherry trees in Station Road. In summer they fly to the park, two kilometers away. In winter they sit close together in the hive and keep each other warm.",
           "Meet the bees", "You can visit the roof on the last Saturday of every month. We give you a white suit and a hat with a net. Move slowly, speak quietly, and do not wear perfume.",
           "Honey for sale", "Last year the bees made ninety jars of honey. You can buy a jar at the desk on the ground floor. The money pays for new hives.",
           "Plan of the roof", "The plan shows the six hives, the water bowls and the path for visitors. Please stay on the path, because the bees fly in front of the hives."]
    bee = [styled(t, HT if k == 0 else HH if k % 2 == 0 else HB) for k, t in enumerate(BEE)]
    out.append(lesson(
        "section-3-quiz-and-exam-task", "Section 3 Quiz and Exam Task", "Check what you know, then lay out a newsletter about bees on a roof.",
        learn("What you can do now", "<p>You have finished the first six lessons. Now you can:</p><ul><li>choose between a page, column and section break</li><li>change the layout in the middle of a page</li><li>make two or three columns with exact spacing and widths</li><li>turn one page to landscape</li><li>set exact margins and a gutter</li></ul><p>This lesson has a short quiz and an exam-style task.</p>"),
        quiz("What is a section?", ["A part of a document with its own page settings", "A paragraph with a style", "The space between two columns", "The last page of a document"], "Columns, margins and orientation belong to a section."),
        quiz("Which break lets you have one column and two columns on the same page?", ["A continuous section break", "A page break", "A next page section break", "A column break"], "Continuous means that the page goes on."),
        true_false("A page break is enough to turn one page to landscape.", False, "False. The layout changes, so you need section breaks."),
        quiz("You select three paragraphs and use More Columns. What does Word add?", ["Section breaks before and after the text", "A page number on each page", "A line around the paragraphs", "Two empty paragraphs"], "So only the selected text is in columns."),
        true_false("The gutter is the space between two columns.", False, "False. That is the spacing. The gutter is extra space where the pages are joined."),
        quiz("Two equal columns with 1 cm between them, in a text area of 15 cm. How wide is each column?", ["7 cm", "7.5 cm", "8 cm", "6.5 cm"], "15 - 1 = 14, and 14 / 2 = 7."),
        quiz("Where do you type 1.8 cm for the top margin?", ["Layout, Margins, Custom Margins", "Insert, Header, Edit Header", "Home, Paragraph, Before", "Layout, Columns, More Columns"], "The gutter is in the same box."),
        fill("Complete the sentences.", ["A [[column break]] ends a", "column early.", "The space between columns is", "called [[spacing]]."], ["gutter", "footer"], "Do not press Enter again and again."),
        task("Exam task: Rooftop Bees",
             "<p>You work for a library with bees on its roof. Lay out the newsletter. The styles are ready: do not change them.</p><ol><li>Set all four margins to <strong>2 cm</strong>, and the gutter to <strong>0 cm</strong>. <em>(1 mark)</em></li><li>Set the text from <strong>How it started</strong> to the end of the paragraph under <strong>Honey for sale</strong> in <strong>two columns</strong> of the same width, with <strong>1.5 cm</strong> between them. <em>(3 marks)</em></li>"
             "<li>The title and the first paragraph stay in <strong>one</strong> column on the same page. <em>(1 mark)</em></li><li>Start <strong>Meet the bees</strong> at the top of the second column. <em>(1 mark)</em></li><li>Put <strong>Plan of the roof</strong> and its text on a new page. This page is <strong>landscape</strong>, in <strong>one</strong> column. <em>(3 marks)</em></li><li>Save the document as <strong>BEES3</strong>, a <strong>Word Document</strong>, in the folder <strong>Paper 2</strong>. <em>(1 mark)</em></li></ol>",
             (d := paper(*bee, styles=style_defs(HT, HH, HB), tools=[*TOOLS, "save", "print"], save={"folders": FOLDERS, "name": "Document1"}, page={"margins": "wide", "footer": "Sam Reed\t\tPage {PAGE} of {NUMPAGES}"})),
             "Do the margins first. Then add the two section breaks: a continuous one at How it started, and a next page one at Plan of the roof. Now click in each section and change its layout.",
             [SEC("Rooftop Bees", "The margins of page 1 are 2 cm", "Open Custom Margins and choose Whole document.", margins=[2, 2, 2, 2], gutter=0), SEC("Plan of the roof", "The margins of the last page are 2 cm", "Open Custom Margins and choose Whole document.", margins=[2, 2, 2, 2]), SEC("Rooftop Bees", "The title is in one column", "Click in it and choose Columns, One.", cols=1), ABOVE("How it started", "cont"),
              SEC("How it started", "The four stories are in two equal columns, 1.5 cm apart", "Use More Columns.", cols=2, gap=1.5, widths=[], orient="portrait"), SEC("Honey for sale", "Honey for sale is in the same columns", "The columns go on to the end of this story.", cols=2, gap=1.5), ABOVE("Meet the bees", "col"), ABOVE("Plan of the roof", "next"),
              SEC("Plan of the roof", "The plan is on a landscape page, in one column", "Click in it. Then use Orientation and Columns.", cols=1, orient="landscape"), chk("page", "There are 2 pages", "Your document {got}. It should have 2 pages.", is_={"pages": 2}), SAVED("BEES3")],
             Sol(d).sec("Rooftop Bees", "Margins, Custom Margins: 2 in all four boxes, Gutter 0. Click OK.", m=[2, 2, 2, 2]).brk("How it started", CONT).brk("Plan of the roof", NEXT).sec("How it started", "Click in How it started. More Columns: 2 columns, Spacing 1.5, Apply to: This section.", cols=2, gap=1.5).brk("Meet the bees", COLB).sec("Plan of the roof", "Click in Plan of the roof. Click Orientation, Landscape.", land=1).save("BEES3"), project=True, word=TIP_NAME),
        learn("Now try it in Word", "<p>Do the same task in the real program.</p><ol><li>Download the practice file and open it in Word. If a yellow bar says <strong>Protected View</strong>, click <strong>Enable Editing</strong>.</li><li>Do the six steps of the exam task above.</li><li>Click <strong>\u00b6</strong> and look for your three breaks.</li><li>Click <strong>File</strong> &gt; <strong>Print</strong> and look at both pages.</li></ol>", practice=True, after="<p>Compare your pages with the model answer.</p>"),
    ))
    return out


if __name__ == "__main__":
    write_section(3, lessons())
