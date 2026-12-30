"""Data Analysis Advanced, Section 1 Python for Data: content/data-course-3/section-1.json and notes-1.json. Run: python3 scripts/make_data_course3_section1.py
Key word cards, Remember boxes and the project "Rain Gauge" were approved by Mark on 30 Dec 2026 (claude/data-analysis-advanced-section1-proposal.md)."""
from data_course3_lib import card, concept, finish, gaps, has, learn, lesson, py, quiz, task, tf

T = {c["word"]: c for c in (
    card("Script", "A list of instructions in a file. You can run it again at any time.", "monday_report.py"),
    card("Library", "Code that other people wrote, ready for you to use.", "pandas, NumPy"),
    card("pandas", "A Python library for working with tables of data.", "100,000 trips in one table", "100,000 trips"),
    card("Cell", "A small block of code that you run on its own.", "Cell 1 opens the file, cell 2 counts the rows", "Cell 1"),
    card("Import", "Makes a library ready to use in your code.", "import pandas as pd", "import pandas"),
    card("Alias", "A short name for a library.", "pd for pandas, np for NumPy", "pd"),
    card("NumPy", "A Python library for fast maths with many numbers.", "import numpy as np", "numpy"),
    card("Array", "A row of values of one type, made for maths.", "np.array([0, 4, 12])", "np.array"),
    card("Array maths", "One sum that works on every value at once.", "rain * 2"),
    card("Mask", "A True or False for each value. It chooses which values to keep.", "rain > 5"),
    card("DataFrame", "A table in pandas, with named columns.", "days and rain"),
    card("Series", "One column of a DataFrame.", 'df["rain"]'),
    card("Index", "The labels of the rows. They start at 0 if you do not choose your own.", "0, 1, 2"),
    card("CSV file", "A text file that holds a table, with commas between the values.", "2026-08-01,7.2,21"),
    card("read_csv", "Opens a CSV file as a DataFrame.", 'pd.read_csv("rain.csv")', "read_csv"),
)}
REM = {
    1: ["A script does the same steps in the same way every time.", "Your raw file does not change unless you save over it.", "Excel is still a good choice for a small, quick job."],
    2: ["Run the cells from top to bottom.", "A cell can use what earlier cells made.", "If you change a cell, run it again, and then run the cells below it."],
    3: ["A list times 2 repeats the list. An array times 2 doubles every number.", "Keep one type of value in an array. One word turns all the numbers into text."],
    4: ["A mask is the answer to a yes or no question about every value.", "True counts as 1, so the sum of a mask tells you how many.", "Two arrays must have the same length before you add them."],
    5: ["A DataFrame is the table. A Series is one column.", "Write a column name exactly as it is in the table. “Rain” and “rain” are different.", "Array maths and masks work on a Series too."],
    6: ["Look at the first rows before you do anything else.", "Check the number of rows and columns with shape.", "“FileNotFoundError” usually means that the file name is wrong."],
}
NP, PD = "import numpy as np\n", "import pandas as pd\n"
RAIN = '# Cell 1\nimport pandas as pd\nrain = pd.read_csv("rain.csv")\n'
TRIPS = '# Cell 1\nimport pandas as pd\nfile = "trips.csv"\ntrips = pd.read_csv(file)\n'
DAYS = '# Cell 1\nimport pandas as pd\nday = ["Mon", "Tue", "Wed"]\nmm = [0, 4, 12]\ndf = pd.DataFrame(\n    {"day": day, "rain": mm}\n)\n'
READ = '__import__("pandas").read_csv'   # the checks open the file themselves, so the learner may use any names
MM = READ + '("rain.csv")["rain_mm"]'

lessons = [
lesson("why-analysts-use-python", "Why Analysts Use Python", "See what a script does better than a spreadsheet, and run your first one on 100,000 bike trips.",
  learn("The same report, every Monday", """Saltmarsh Bikes wants a report every Monday. By hand, someone opens the file, cleans it, counts the trips and writes the numbers down. The next Monday, it all starts again.
A person can forget a step. A **script** does not. It is a list of instructions that you write once and run again each week.
@""", [T["Script"]], image="script-or-by-hand"),
  quiz("Which job is the best one for a script?", "The same sales report, made every week", "Adding up three numbers once", "Choosing a colour for a poster", "Writing a birthday card", why="A script is most useful for a job with the same steps that comes back again and again."),
  learn("Use code that is ready", """You already know some Python. For data, you do not have to write everything yourself. You use a **library**.
@
The most important library in this course is **pandas**. The name has nothing to do with the animal. It comes from “panel data”, a kind of table.
@
This script opens a file with 100,000 trips and shows the table. Do not worry about each word yet. The next lessons explain them.""", [T["Library"], T["pandas"]],
    code=PD + 'file = "trips.csv"\ntrips = pd.read_csv(file)\ntrips',
    after=["Click **Try it**. The first time, your browser gets Python (about 14 MB). It can take a minute on a phone.", "Press **Run**. You see the first and the last rows, and the size of the table.", "The names at the top, such as `trip_id` and `station`, are the columns."],
    cheat=[("import pandas as pd", "Gets pandas ready, with the short name pd."), ("pd.read_csv(file)", "Opens a CSV file as a table.")]),
  learn("One question, one line", """Which station is the busiest? In Excel, you would make a PivotTable. In SQL, you would write GROUP BY. In pandas, one short line counts the trips for each station.""",
    code=TRIPS + '\n# Cell 2\nplace = trips["station"]\nplace.value_counts()',
    after=["Click **Try it**, then press **Run all**. The code is in two blocks here. You learn about them in the next lesson.", "Harbour is the busiest station, with 21,842 trips.", "If the company sends a new file next week, you run the same script again. The steps stay the same."],
    cheat=[("place.value_counts()", "Counts how often each value comes, biggest first.")]),
  tf("When a script opens a file and counts the rows, the file on the disk changes.", False, "The script works on a copy in the computer’s memory. The file stays the same, unless your code saves something over it."),
  learn("Three tools, three jobs", """Python does not replace the tools you know. Good analysts choose the tool for the job.
- **Excel:** a small table, a quick look, or a sheet that other people type in.
- **SQL:** getting the right rows out of a big database.
- **Python:** many steps, many rows, or a job that you repeat.
A script is also a record. Another person can read it and see exactly what you did.""", remember=REM[1]),
  quiz("Your friend has a list of 12 party guests and wants to sort it once. Which tool is enough?", "Excel", "A Python script", "A database", "A new library", why="It is a small job that you do once. A script would take longer to write than the job itself."),
  task("Your turn: members or visitors?", "This script counts the trips for each station. The manager has a new question: **how many trips were by members, and how many by visitors?**\n- The answer is in the column `rider`.\n- Change **one word**, then press **Run all**.",
    TRIPS + '\n# Cell 2\nplace = trips["station"]\nplace.value_counts()', TRIPS + '\n# Cell 2\nplace = trips["rider"]\nplace.value_counts()', "In cell 2, change station to rider. Keep the quote marks.",
    py("Counts the trips of members and of visitors", '_last.to_dict() == {"Member": 61396, "Visitor": 38604}', 'Use the column `"rider"` and keep `value_counts()` on the last line.')),
  task("Spot the bug: the lost file", "This script stops with an error. Press **Run** and read the yellow box. Then fix the file name.",
    PD + 'file = "trip.csv"\ntrips = pd.read_csv(file)\ntrips', PD + 'file = "trips.csv"\ntrips = pd.read_csv(file)\ntrips', "The file is called trips.csv, with an s.",
    py("Shows the table with 100,000 trips", "len(_last) == 100000", 'Write the file name exactly: `"trips.csv"`. Keep `trips` on the last line.')),
  db="trips.csv.gz"),

lesson("run-a-data-page", "Run a Data Page, One Cell at a Time", "Write code in small blocks, run them in the right order, and get your libraries ready.",
  learn("Small blocks of code", """Analysts do not write one long program and hope for the best. They write a little, run it, look at the answer, and then decide what to do next.
So a data page is made of **cells**.
@
Python remembers what each cell made. The next cells can use it.""", [T["Cell"]], image="cells-share-memory",
    code="# Cell 1\nbikes = 30\n\n# Cell 2\ntrips = bikes * 4\ntrips",
    after=["Click **Try it**. Press **Run** on cell 1, then on cell 2.", "Cell 1 says that it has nothing to show. It only made `bikes`.", "Cell 2 shows 120. A cell shows the value on its **last line**, even without print."],
    cheat=[("trips", "A name alone on the last line of a cell shows its value.")]),
  quiz("Predict: what will this cell show? Choose, then run it to check.", "7", "5", "6 and 7", "Nothing", why="A cell shows only the value on its last line. To show more than one value, use print.", code="a = 5\na + 1\na + 2"),
  learn("The order matters", """What if you run cell 2 before cell 1? Python does not know `bikes` yet, so it stops with a **NameError**. You did not break anything. Run the cells from the top.
**Restart Python** makes Python forget every variable. Use it to check that your page still works from top to bottom.""",
    code="# Cell 1\nprice = 3\n\n# Cell 2\nhires = 250\nprice * hires",
    after=["Click **Try it**. Press **Run** on cell 2 only, and read the message.", "Now press **Run all**. It runs every cell in order, so it works.", "Press **Restart Python** and run cell 2 again. The NameError is back."],
    cheat=[("Run all", "Forgets the old variables, then runs every cell in order.")]),
  quiz("Cell 1 is bikes = 30 and cell 2 shows bikes * 4. You change 30 to 40 and run only cell 1. What does cell 2 show now?", "Still 120, until you run it again", "160, because it changes by itself", "An error", "Nothing, because it is empty", why="A spreadsheet works everything out again by itself. A data page does not. Run the cells below your change."),
  learn("Get your libraries ready", """A library is on the computer, but Python does not open it by itself. You **import** it once, in the first cell.
@
The names are long, and you use them all the time. So everybody uses the same short names, called an **alias**.
@
To use something from a library, write the alias, a full stop and the name: `np.mean` means “mean, from NumPy”.""", [T["Import"], T["Alias"]],
    code="# Cell 1\nimport pandas as pd\nimport numpy as np\n\n# Cell 2\nnp.mean([4, 8, 6])",
    after=["Click **Try it**, then press **Run all**.", "The average of 4, 8 and 6 is 6.0.", "After a restart, run the import cell first. Python has forgotten the libraries too."],
    cheat=[("import numpy as np", "Gets NumPy ready, with the short name np."), ("np.mean([4, 8, 6])", "Gives the average of the numbers.")], remember=REM[2]),
  gaps("Complete the first cell of a data page.", "[[import]] pandas as [[pd]]\nimport [[numpy]] as np", ["open", "np", "excel"], "The word import comes first. pd is the alias for pandas, and np is the alias for NumPy."),
  tf("The alias pd is a rule of Python. No other name would work.", False, "You could choose another name, but everybody uses pd and np. Your code is easier for other people to read if you do the same."),
  task("Your turn: put the cells in order", "This page cannot run from top to bottom. Cell 1 uses `hires`, but cell 2 makes it.\n- Change the cells so that **Run all** works.\n- The last cell should show the `income`: 3 for each hire.",
    "# Cell 1\nincome = hires * 3\nincome\n\n# Cell 2\nhires = 250", "# Cell 1\nhires = 250\n\n# Cell 2\nincome = hires * 3\nincome", "Swap the code: hires = 250 goes in cell 1. The two lines with income go in cell 2.",
    py("The last cell shows the income, 750", "_last == 750", "Make `hires` in cell 1. In cell 2, work out `income` and put its name on the last line."),
    py("Works out the income from the 250 hires", "hires == 250 and income == hires * 3", "Keep `hires = 250` and `income = hires * 3`.")),
  task("Spot the bug: who is np?", "Press **Run all** and read the message under cell 2. Something is missing in **cell 1**. Add it.",
    "# Cell 1\nhires = [40, 55, 30]\n\n# Cell 2\nnp.sum(hires)", "# Cell 1\nimport numpy as np\nhires = [40, 55, 30]\n\n# Cell 2\nnp.sum(hires)", "np is the alias for NumPy. Write import numpy as np at the top of cell 1.",
    has("Imports NumPy with its alias", r"^\s*import\s+numpy\s+as\s+np\b", "Write `import numpy as np` in cell 1."), py("The last cell shows the total, 125", "_last == 125", "Keep `np.sum(hires)` on the last line of cell 2."))),

lesson("lists-and-numpy-arrays", "Lists and NumPy Arrays", "Find out why a list is not enough for maths, and make your first array.",
  learn("A list is not made for maths", """You know lists from Python Basic. They can hold anything: numbers, words, or other lists.
Here is the rain of three days, in millimetres. You want to double every number. Try `* 2`.""",
    code="rain = [0, 4, 12]\nrain * 2", after=["Click **Try it** and press **Run**.", "You get the list twice: `[0, 4, 12, 0, 4, 12]`. For a list, `* 2` means “repeat”.", "With only a list, you would need a loop to double each number."]),
  learn("An array is", """**NumPy** gives you something better for numbers.
@
You turn a list into an **array**. Then `* 2` doubles every value.
@""", [T["NumPy"], T["Array"]], image="list-or-array", code=NP + "rain = np.array([0, 4, 12])\nrain * 2",
    after=["Click **Try it** and press **Run**: `array([ 0,  8, 24])`.", "The spaces only line up the numbers. They do not matter.", "Note the two pairs of brackets: round ones for `np.array`, square ones for the list inside."],
    cheat=[("np.array([0, 4, 12])", "Turns a list of numbers into an array.")]),
  quiz("Predict: what will this code show? Choose, then run it to check.", "array([10, 20, 30])", "[1, 2, 3, 1, 2, 3]", "array([1, 2, 3])", "60", why="It is an array, so the sum works on every value: each number is multiplied by 10.", code=NP + "a = np.array([1, 2, 3])\na * 10"),
  learn("Ask the array for facts", """An array can answer the usual questions itself. Write its name, a full stop and the question, with empty brackets at the end.
To get one value, use its position. As in a list, the first position is **0**.""",
    code="# Cell 1\nimport numpy as np\nrain = np.array([0, 4, 12, 8])\n\n# Cell 2\nprint(\"Total:\", rain.sum())\nprint(\"Mean:\", rain.mean())\nprint(\"Most:\", rain.max())\nprint(\"First:\", rain[0])",
    after=["Click **Try it**, then press **Run all**.", "The total is 24, the mean is 6.0 and the most is 12.", "Change a number in cell 1 and press **Run all** again. All the answers change."],
    cheat=[("rain.sum()", "Adds up all the values."), ("rain.mean()", "Gives the average."), ("rain.max()", "Gives the biggest value. min() gives the smallest."), ("rain[0]", "Gives the first value. Positions start at 0.")]),
  quiz("temps = np.array([21, 25, 20]). What is temps[1]?", "25", "21", "20", "1", why="Position 0 is 21, so position 1 is the second value, 25."),
  learn("One type of value", """All the values in an array have the same type. If one of them is a word, NumPy turns **all** of them into text. Then you cannot do maths with them any more.""",
    code=NP + 'np.array([0, "none", 12])', after=["Click **Try it** and press **Run**. Look at the quote marks: `'0'` and `'12'` are text now.", "The `U` in `dtype` tells you that the type is text.", "Real files often have a word in a column of numbers. You learn to clean them in Section 3."], remember=REM[3]),
  tf('np.array([5, "ten", 15]) can still add up 5 and 15, because those two are numbers.', False, "The word changes the whole array into text. The 5 and the 15 are now text too."),
  gaps("Make an array of temperatures and show the average.", "import numpy as np\nt = np.[[array]]([21, 25, 20])\nt.[[mean]]()", ["list", "sum", "average"], "np.array makes the array. NumPy calls the average the mean."),
  task("Your turn: a warm week", "The highest temperatures of four days were **21, 25, 20 and 22** degrees.\n- Put them into an array called `temps`.\n- Show the **mean** on the last line.",
    NP + "\n# Your code here", NP + "temps = np.array(\n    [21, 25, 20, 22]\n)\ntemps.mean()", "temps = np.array([21, 25, 20, 22]) makes the array. Then write temps.mean() on the last line.",
    py("temps is an array with the four values", 'type(temps).__name__ == "ndarray" and temps.tolist() == [21, 25, 20, 22]', "Write `temps = np.array([21, 25, 20, 22])`."),
    py("The last line shows the mean, 22.0", "abs(float(_last) - 22) < 0.001", "Write `temps.mean()` on the last line.")),
  task("Spot the bug: a number in disguise", "This code should show the total number of hires, but it stops with an error. One of the values is not a number. Find it and fix it.",
    NP + "hires = np.array(\n    [40, 55, \"30\"]\n)\nhires.sum()", NP + "hires = np.array(\n    [40, 55, 30]\n)\nhires.sum()", "\"30\" has quote marks, so it is text. Take the quote marks away.",
    py("The last line shows the total, 125", "int(_last) == 125", 'Change `"30"` to `30`, and keep `hires.sum()` on the last line.'))),

lesson("array-maths-and-masks", "Array Maths and Masks", "Do one sum on every value at once, and keep only the values you want.",
  learn("One sum for every value", """Rain is measured in millimetres (mm). The manager wants centimetres (cm), and 10 mm is 1 cm. With **array maths**, you divide the whole array by 10 in one go.
@
You can also add two arrays. Then NumPy adds the first value to the first, the second to the second, and so on.""", [T["Array maths"]], image="array-maths",
    code="# Cell 1\nimport numpy as np\nam = np.array([2, 0, 5, 1])\npm = np.array([3, 4, 0, 1])\n\n# Cell 2\nam + pm\n\n# Cell 3\nam / 10", after=["Click **Try it**, then press **Run all**.", "Cell 2 adds the rain of the morning (am) and the evening (pm): 5, 4, 5 and 2 mm.", "Cell 3 gives the morning rain in centimetres. NumPy writes 0.0 as `0.` to save space."],
    cheat=[("am + pm", "Adds two arrays, value by value."), ("am / 10", "Divides every value by 10.")]),
  quiz("Predict: two stations have 40 and 30 trips, with 10 and 15 bikes. What will this code show? Choose, then run it to check.", "array([4., 2.])", "array([4., 3.])", "array([50, 45])", "2.8", why="The first value is divided by the first, and the second by the second: 40 / 10 = 4 and 30 / 15 = 2. NumPy writes 4.0 as 4. to save space.",
    code=NP + "trips = np.array([40, 30])\nbikes = np.array([10, 15])\ntrips / bikes"),
  learn("Two arrays need the same length", """Value by value works only if every value has a partner. This code has three mornings but only two evenings, so it stops with an error **on purpose**.""",
    code=NP + "am = np.array([2, 0, 5])\npm = np.array([3, 4])\nam + pm", after=["Click **Try it**, press **Run** and read the yellow box.", "Add a third number to `pm` and run it again. Now it works.", "This error is useful. It tells you that some data is missing."], stops="ValueError"),
  learn("Ask a yes or no question", """Which days had more than 5 mm of rain? Ask the array: `rain > 5`. You get one answer for each day, True or False. This row of answers is a **mask**.
@
Put the mask in square brackets after the array. You keep only the values where the mask is True.""", [T["Mask"]], image="mask",
    code="# Cell 1\nimport numpy as np\nrain = np.array(\n    [0, 4, 12, 0, 7]\n)\n\n# Cell 2\nwet = rain > 5\nwet\n\n# Cell 3\nrain[wet]", after=["Click **Try it**, then press **Run all**.", "Cell 2 shows the mask. The third and the fifth answer are True.", "Cell 3 shows the values that stay: 12 and 7."],
    cheat=[("wet = rain > 5", "Makes a mask: True or False for each value."), ("rain[wet]", "Keeps the values where the mask is True.")]),
  quiz("Which mask is True for the days with no rain at all?", "rain == 0", "rain = 0", "rain > 0", "rain < 0", why="Two equals signs compare. One equals sign gives a value to a name, so rain = 0 would replace your data with 0."),
  learn("Count with a mask", """True counts as 1 and False counts as 0. So the **sum** of a mask tells you how many values pass the test.
The **mean** of a mask is the share. 0.4 means 40 percent.""",
    code="# Cell 1\nimport numpy as np\nrain = np.array(\n    [0, 4, 12, 0, 7]\n)\nwet = rain > 5\n\n# Cell 2\nprint(\"Days:\", wet.sum())\nprint(\"Share:\", wet.mean())", after=["Click **Try it**, then press **Run all**.", "2 of the 5 days had more than 5 mm of rain. That is a share of 0.4.", "Change 5 to 0 in cell 1 and run it again: 3 days had some rain."],
    cheat=[("wet.sum()", "Counts how many are True."), ("wet.mean()", "Gives the share that is True, such as 0.4.")], remember=REM[4]),
  quiz("mask = np.array([True, False, True, True]). What is mask.sum()?", "3", "4", "1", "True", why="Three values are True, and each True counts as 1."),
  gaps("Count the days with 25 degrees or more.", "import numpy as np\nt = np.array([21, 25, 20, 26])\nhot = t [[>=]] 25\nhot.[[sum]]()", [">", "==", "max", "mean"], ">= means “25 or more”, so the day with exactly 25 counts too. The sum of the mask is 2."),
  task("Your turn: the long trips", "Here are the minutes of six trips. Show only the trips that took **more than 40 minutes**.\n- Make a mask called `long`.\n- On the last line, show the minutes that you keep.",
    NP + "minutes = np.array(\n    [12, 45, 8, 75, 30, 62]\n)", NP + "minutes = np.array(\n    [12, 45, 8, 75, 30, 62]\n)\nlong = minutes > 40\nminutes[long]", "First long = minutes > 40. Then minutes[long] on the last line.",
    py("long is a mask with True for the trips over 40 minutes", "long.tolist() == [False, True, False, True, False, True]", "Write `long = minutes > 40`."),
    py("The last line shows 45, 75 and 62", "_last.tolist() == [45, 75, 62]", "Put the mask in square brackets: `minutes[long]`.")),
  task("Spot the bug: the missing day", "A busy day has **at least 300** hires. This code should count the busy days, but it finds only 1. Look at the data. There are 2. Fix the mask.",
    NP + "hires = np.array(\n    [210, 300, 180, 405]\n)\nbusy = hires > 300\nbusy.sum()", NP + "hires = np.array(\n    [210, 300, 180, 405]\n)\nbusy = hires >= 300\nbusy.sum()", "“At least 300” includes 300 itself. Use >= instead of >.",
    py("busy is True for 300 and for 405", "busy.tolist() == [False, True, False, True]", "“At least 300” means 300 or more: `hires >= 300`."), py("The last line shows 2", "int(_last) == 2", "Keep `busy.sum()` on the last line."), wrong=[NP + "hires = np.array(\n    [210, 300, 180, 405]\n)\n2"])),

lesson("series-and-dataframes", "Series and DataFrames", "Build a table in pandas, take one column out of it, and use masks on it.",
  learn("A table in pandas", """An array is one row of values. Real data has columns with names, such as the day and the rain. For this, pandas has the **DataFrame**.
@
You can build a small one from lists. In the curly brackets, write each column name, a colon and the list of its values.""", [T["DataFrame"]],
    code=DAYS + "df", after=["Click **Try it** and press **Run**.", "Each list is now a column, with its name at the top.", "People often use the name `df` for a DataFrame. You can choose a clearer name, such as `days`."],
    cheat=[("pd.DataFrame({...})", "Builds a table. Each name in the {} is a column.")]),
  learn("Rows have labels too", """Look at the numbers 0, 1 and 2 on the left. They are not a column of your data. They are the **index**.
@
You can choose your own labels. Here, the days are the index.""", [T["Index"]],
    code='import pandas as pd\nday = ["Mon", "Tue", "Wed"]\nmm = [0, 4, 12]\ndf = pd.DataFrame(\n    {"rain": mm}, index=day\n)\ndf', after=["Click **Try it** and press **Run**.", "Mon, Tue and Wed are the labels now. The table has only one column, rain.", "In this section, you keep the numbers that pandas gives you."],
    cheat=[("index=day", "Uses your own labels for the rows.")]),
  quiz("A DataFrame with 5 rows has the usual index. What is the label of the last row?", "4", "5", "0", "1", why="The labels start at 0, so five rows have the labels 0, 1, 2, 3 and 4."),
  learn("One column is a Series", """To take one column out of the table, write its name in square brackets, with quote marks. You get a **Series**.
@
A Series can do everything that an array can: sum, mean, max and array maths. It also keeps its index.""", [T["Series"]], image="dataframe-parts",
    code=DAYS + '\n# Cell 2\ndf["rain"]\n\n# Cell 3\ndf["rain"].sum()\n\n# Cell 4\ndf["rain"] / 10', after=["Click **Try it**, then press **Run all**.", "Cell 2 shows the column with its index.", "Cell 3 shows the total, 16. Cell 4 shows the rain in centimetres."],
    cheat=[('df["rain"]', "Takes one column out of the table."), ('df["rain"].sum()', "Adds up the column.")]),
  quiz('The table has the columns day and rain. What happens with df["Rain"]?', "Python stops with a KeyError", "You get the column rain", "You get an empty column", "pandas makes a new column", why="A column name must match exactly, with the same capital letters. The yellow box says “Did you mean rain?”"),
  learn("Masks on a table", """A mask works on a DataFrame too. Ask the question about **one column**. Then put the mask in the square brackets of the **table**. You keep the whole rows.""",
    code=DAYS + '\n# Cell 2\nwet = df["rain"] > 3\nwet\n\n# Cell 3\ndf[wet]', after=["Click **Try it**, then press **Run all**.", "Cell 3 shows two whole rows, Tuesday and Wednesday.", "Look at the index: 1 and 2. The rows keep their labels, so you can find them again in the big table."],
    cheat=[("df[wet]", "Keeps the whole rows where the mask is True.")], remember=REM[5]),
  tf("After df[wet], the rows that you left out are deleted from df.", False, "df[wet] gives a new, smaller table. The table df still has all its rows."),
  gaps("A table called shops has the columns name and bikes. Complete the code.", 'import pandas as pd\nshops = pd.[[DataFrame]](\n    {"name": ["Park", "Pier"],\n     "bikes": [12, 25]}\n)\nshops["[[bikes]]"].[[sum]]()', ["Series", "name", "total"], "pd.DataFrame builds the table. The brackets with the column name take out one Series, and sum adds it up: 37 bikes."),
  task("Your turn: build a table", "The two lists are ready. Make a DataFrame called `stations`.\n- The columns are called `name` and `bikes`.\n- Show the table on the last line.",
    'import pandas as pd\nn = ["Harbour", "Castle"]\nb = [40, 20]', 'import pandas as pd\nn = ["Harbour", "Castle"]\nb = [40, 20]\nstations = pd.DataFrame(\n    {"name": n, "bikes": b}\n)\nstations', 'stations = pd.DataFrame({"name": n, "bikes": b}), then stations on the last line.',
    py("stations has the columns name and bikes", 'list(stations.columns) == ["name", "bikes"]', "Write the column names in quote marks: `{\"name\": n, \"bikes\": b}`."),
    py("The table has the right values", 'stations["name"].tolist() == ["Harbour", "Castle"] and stations["bikes"].tolist() == [40, 20]', "Use the list `n` for the names and the list `b` for the bikes."),
    py("The last line shows the table", 'type(_last).__name__ == "DataFrame" and _last.equals(stations)', "Write `stations` alone on the last line.")),
  task("Your turn: the big stations", "Show the **whole rows** of the stations with **more than 22** bikes.",
    '# Cell 1\nimport pandas as pd\nn = ["Harbour", "Castle",\n     "Market"]\nb = [40, 20, 25]\ndf = pd.DataFrame(\n    {"name": n, "bikes": b}\n)\n\n# Cell 2\n# Your mask here', '# Cell 1\nimport pandas as pd\nn = ["Harbour", "Castle",\n     "Market"]\nb = [40, 20, 25]\ndf = pd.DataFrame(\n    {"name": n, "bikes": b}\n)\n\n# Cell 2\nbig = df["bikes"] > 22\ndf[big]', 'big = df["bikes"] > 22 makes the mask. Then df[big] on the last line.',
    py("Shows the rows of Harbour and Market", '_last["name"].tolist() == ["Harbour", "Market"] and list(_last.columns) == ["name", "bikes"]', 'Ask about one column, `df["bikes"] > 22`, and put the mask in `df[...]`.')),
  task("Spot the bug: the capital letter", "This code should show the total number of bikes. Press **Run**, read the yellow box and fix the code.",
    'import pandas as pd\nn = ["Park", "Beach"]\nb = [12, 25]\ndf = pd.DataFrame(\n    {"name": n, "bikes": b}\n)\ndf["Bikes"].sum()', 'import pandas as pd\nn = ["Park", "Beach"]\nb = [12, 25]\ndf = pd.DataFrame(\n    {"name": n, "bikes": b}\n)\ndf["bikes"].sum()', "The column is called bikes, with a small b.",
    py("The last line shows the total, 37", "int(_last) == 37", 'Use the exact name of the column: `df["bikes"].sum()`.'))),

lesson("read-a-csv-file", "Read a CSV File", "Open real files with pandas, check their size, and ask them a question.",
  learn("A table in a text file", """Nobody types 100,000 trips into a list. The data comes in a file, and the most common kind is the **CSV file**. The letters stand for “comma-separated values”.
@
Open one in a text editor and you see only plain text. Each line is a row, and a comma starts the next column. Excel, Google Sheets and databases can all save CSV files.""", [T["CSV file"]], image="csv-to-dataframe"),
  quiz("What is usually on the first line of a CSV file?", "The names of the columns", "The biggest value", "The name of the file", "The number of rows", why="pandas uses the first line for the column names, unless you tell it something else."),
  learn("Open it with pandas", """One line of code opens the file and gives you a DataFrame.
@
The file `rain.csv` has the weather of August 2026 at Saltmarsh Bikes, one row for each day. Always look at the first rows before you do anything else. `head()` shows the first five.""", [T["read_csv"]],
    code=RAIN + "\n# Cell 2\nrain.head()", after=["Click **Try it**, then press **Run all**.", "There are three columns: the date, the rain in millimetres and the highest temperature in degrees.", "Write `rain.head(10)` to see ten rows."],
    cheat=[('pd.read_csv("rain.csv")', "Opens the file as a DataFrame."), ("rain.head()", "Shows the first 5 rows.")]),
  learn("Check what you have", """Did the whole file arrive? `shape` tells you the number of rows and the number of columns, in this order. August has 31 days, so you expect 31 rows.
Write `shape` **without** brackets at the end. It is a fact about the table, not a job for it to do.""",
    code=RAIN + "\n# Cell 2\nrain.shape", after=["Click **Try it**, then press **Run all**: `(31, 3)`.", "31 rows and 3 columns. Nothing is missing.", "The line with the column names does not count as a row."],
    cheat=[("rain.shape", "Gives (rows, columns). No brackets at the end.")], remember=REM[6]),
  quiz("trips.shape gives (100000, 6). What does the 6 mean?", "The table has 6 columns", "The table has 6 rows", "6 values are missing", "The first trip took 6 minutes", why="shape always gives the rows first and the columns second."),
  learn("Ask a big file a question", """Everything you know works on a file too. This page opens 100,000 trips and keeps only the ones of more than 60 minutes.""",
    code=TRIPS + '\n# Cell 2\nlong = trips["minutes"] > 60\ntrips[long]\n\n# Cell 3\nlong.mean()', after=["Click **Try it**, then press **Run all**.", "The line under the table says that there are 5,076 long trips.", "Cell 3 shows 0.05076. About 5 percent of the trips took more than an hour.", "Change 60 to 120 and run it again."]),
  tf("read_csv changes the file rain.csv into a pandas file.", False, "The file stays as it is. pandas makes a DataFrame in the computer’s memory."),
  gaps("Open the file and show the first rows.", 'import pandas as pd\nrain = pd.[[read_csv]](\n    "[[rain.csv]]"\n)\nrain.[[head]]()', ["open_csv", "rain", "first", "shape"], "read_csv opens the file. The name needs its ending, .csv, and quote marks. head() shows the first five rows."),
  task("Your turn: how big is the file?", "Open the file **trips.csv** and show how many rows and columns it has.",
    PD + "\n# Open trips.csv", PD + 'trips = pd.read_csv(\n    "trips.csv"\n)\ntrips.shape', 'trips = pd.read_csv("trips.csv"), then trips.shape on the last line, without brackets.',
    py("Shows the size of the table", "tuple(_last) == (100000, 6)", 'Open `"trips.csv"` with `pd.read_csv` and put `shape` on the last line.'), has("Opens the file with read_csv", r"\bread_csv\s*\(", "Use `pd.read_csv` to open the file.")),
  task("Your turn: the hottest day", "What was the highest temperature in August 2026? Show the **biggest** value of the column `max_temp`.",
    RAIN + "\n# Cell 2\nrain.head()", RAIN + '\n# Cell 2\nrain["max_temp"].max()', 'rain["max_temp"] takes out the column. Add .max() at the end.',
    py("The last line shows 26", "int(_last) == 26", 'Take out the column `rain["max_temp"]`, then ask for `.max()`.'), has("Works it out from the column", r"max_temp", "Use the column `max_temp`.")),
  task("Spot the bug: not found", "This page cannot open its file. Press **Run all** and read the message. Fix cell 1.",
    '# Cell 1\nimport pandas as pd\nrain = pd.read_csv("rain.cvs")\n\n# Cell 2\nrain.shape', RAIN + "\n# Cell 2\nrain.shape", "The last three letters are in the wrong order: .csv, not .cvs.",
    py("The last cell shows (31, 3)", "tuple(_last) == (31, 3)", 'The file is called `"rain.csv"`.')),
  db="rain.csv trips.csv.gz"),

lesson("rain-gauge", "Quiz and Project: Rain Gauge", "Check what you know, then study the rain of one month for the manager.",
  learn("Section 1 in a nutshell", """- A **script** repeats the same steps every time. A **library** is code that is ready to use.
- Run the **cells** from top to bottom. The last line of a cell shows its value.
- **Array maths** works on every value at once. A **mask** answers a yes or no question about every value.
- A **DataFrame** is a table, and a **Series** is one column.
- **read_csv** opens a file. Check it with `head()` and `shape`.
First answer six quiz questions. Then do the project."""),
  quiz("Which line gets pandas ready with its usual alias?", "import pandas as pd", "import pd as pandas", "open pandas as pd", "pandas = import(pd)", why="First the real name of the library, then as, then the short name."),
  quiz("You press Restart Python and then run only cell 3. You get a NameError. What should you do?", "Run the cells from the top", "Write cell 3 again", "Load the page again", "Delete cell 1", why="Python has forgotten what the cells above made. Run all does it for you."),
  quiz("a = np.array([1, 5]). What is a * 3?", "array([ 3, 15])", "[1, 5, 1, 5, 1, 5]", "18", "array([1, 5, 3])", why="Array maths multiplies every value: 1 times 3 and 5 times 3."),
  quiz("What does (rain > 10).sum() tell you?", "How many days had more than 10 mm", "The total rain of the wet days", "The rain of the wettest day", "The average rain", why="rain > 10 is a mask. Each True counts as 1, so the sum is the number of days."),
  tf('df["rain"] is a DataFrame with one column.', False, "It is a Series: one column on its own, with its index."),
  quiz("Which code gives the number of rows and columns of df?", "df.shape", "df.shape()", "df.head()", "df.size(rows)", why="shape has no brackets at the end. With brackets, Python stops with a TypeError."),
  task("Rain Gauge 1 of 7: open the file (1 mark)", "It is 1 September 2026. The manager asks: **how wet was August?** The answer is in the file `rain.csv`.\n- Open the file as a DataFrame called `rain`.\n- Show the first five rows.",
    "import pandas as pd\n\n# Open rain.csv", 'import pandas as pd\nrain = pd.read_csv("rain.csv")\nrain.head()', 'rain = pd.read_csv("rain.csv"), then rain.head() on the last line.',
    py("rain holds the file", f'rain.equals({READ}("rain.csv"))', 'Write `rain = pd.read_csv("rain.csv")`.'), py("The last line shows the first five rows", "_last.equals(rain.head())", "Write `rain.head()` on the last line."), project=True),
  task("Rain Gauge 2 of 7: check the size (1 mark)", "Before you trust the file, check it. August has 31 days. How many rows and columns does the table have?",
    RAIN + "\n# Cell 2\n# Rows and columns", RAIN + "\n# Cell 2\nrain.shape", "rain.shape, without brackets at the end.",
    py("Shows 31 rows and 3 columns", "tuple(_last) == (31, 3)", "Use `rain.shape` on the last line."), project=True),
  task("Rain Gauge 3 of 7: how much rain? (2 marks)", "Work out two numbers from the column `rain_mm`.\n- `total`: the rain of the whole month\n- `most`: the most rain on one day\n- Print both of them.",
    RAIN + "\n# Cell 2\nmm = rain[\"rain_mm\"]", RAIN + '\n# Cell 2\nmm = rain["rain_mm"]\ntotal = mm.sum()\nmost = mm.max()\nprint(total, most)', "total = mm.sum() and most = mm.max(). Then print(total, most).",
    py("total is the rain of the whole month", f"abs(float(total) - {MM}.sum()) < 0.05", "Add up the column with `mm.sum()`."), py("most is the rain of the wettest day", f"abs(float(most) - {MM}.max()) < 0.05", "Find the biggest value with `mm.max()`."),
    py("Prints both numbers", '"73.1" in _out and "20.2" in _out', "Write `print(total, most)`."), project=True),
  task("Rain Gauge 4 of 7: the rainy days (2 marks)", "On how many days did it rain? A rainy day has **more than 0** mm.\n- Make a mask called `wet`.\n- Show the number of rainy days on the last line.",
    RAIN + "\n# Cell 2\nmm = rain[\"rain_mm\"]", RAIN + '\n# Cell 2\nmm = rain["rain_mm"]\nwet = mm > 0\nwet.sum()', "wet = mm > 0 makes the mask. wet.sum() counts the True values.",
    py("wet is True for the days with rain", f"list(wet) == list({MM} > 0)", "Write `wet = mm > 0`."), py("The last line shows the number of rainy days", "int(_last) == 14", "The sum of the mask is the number of days: `wet.sum()`."), project=True),
  task("Rain Gauge 5 of 7: in centimetres (1 mark)", "The poster in the office uses centimetres. 10 mm is 1 cm. Make a Series called `cm` with the rain of every day in centimetres, and show it.",
    RAIN + "\n# Cell 2\nmm = rain[\"rain_mm\"]", RAIN + '\n# Cell 2\nmm = rain["rain_mm"]\ncm = mm / 10\ncm', "cm = mm / 10 divides every value at once.",
    py("cm holds the rain in centimetres", f'type(cm).__name__ == "Series" and len(cm) == 31 and ((cm - {MM} / 10).abs() < 0.0001).all()', "Divide the whole column by 10: `cm = mm / 10`."), py("The last line shows cm", "_last is cm", "Write `cm` alone on the last line."), project=True),
  task("Rain Gauge 6 of 7: two averages (2 marks)", "“2 mm on a normal day” and “5 mm when it rains” are different answers. Work out both.\n- `every`: the mean of all 31 days\n- `rainy`: the mean of the rainy days only\n- Print both of them.",
    RAIN + "\n# Cell 2\nmm = rain[\"rain_mm\"]\nwet = mm > 0", RAIN + '\n# Cell 2\nmm = rain["rain_mm"]\nwet = mm > 0\nevery = mm.mean()\nrainy = mm[wet].mean()\nprint(every, rainy)', "every = mm.mean(). For the rainy days, use the mask first: rainy = mm[wet].mean().",
    py("every is the mean of all the days", f"abs(float(every) - {MM}.mean()) < 0.05", "Write `every = mm.mean()`."), py("rainy is the mean of the rainy days", f"abs(float(rainy) - {MM}[{MM} > 0].mean()) < 0.05", "Keep the rainy days with the mask, then ask for the mean: `mm[wet].mean()`."),
    py("Prints both numbers", '("2.3" in _out or "2.4" in _out) and "5.2" in _out', "Write `print(every, rainy)`."), project=True),
  quiz("Rain Gauge, step 7 of 7 (1 mark). Which sentence can you send to the manager?", "It rained on 14 of 31 days, with about 5 mm on a rainy day.", "It rained on 14 of 31 days, with about 2 mm on a rainy day.", "It rained on 17 of 31 days, with about 5 mm on a rainy day.", "It rained every day, with about 2 mm each day.", why="14 days had rain, and the mean of those days is 5.2 mm. The 2.4 mm is the mean of all 31 days, dry days too.", project=True),
  learn("Well done!", "You have opened a file, checked it and answered a real question with Python. Add up your marks: the project has 10.\nYour code is a script now. In September, the manager only has to give you a new file.\nIn Section 2, you learn to look at a table more closely: choose columns and rows, sort them, and make new columns."),
  db="rain.csv"),
]

C = lambda *w: [T[x] for x in w]
notes = {"title": "Section 1 notes: Python for Data",
 "summary": "Step-by-step notes for Section 1: scripts and libraries, cells, NumPy arrays, masks, DataFrames, Series and CSV files, with diagrams, examples, common mistakes and practice tasks.",
 "concepts": [
  concept("scripts", "why-analysts-use-python", "Scripts and libraries", "A **script** is a list of instructions in a file. It does the same steps in the same way every time. A **library**, such as pandas, gives you code that is ready to use.", C("Script", "Library", "pandas"),
    ["Ask: will I do this job again? If so, write a script.", "Import the library that you need.", "Open the file. Your script works on a copy in memory.", "Write one step for each thing you would do by hand.", "Next time, run the same script on the new file."], ["script-or-by-hand"],
    ("count the trips of each station", "Click **Try it** and press **Run all**. Then change station to rider.", TRIPS + '\n# Cell 2\nplace = trips["station"]\nplace.value_counts()', ["Cell 1 opens the file with 100,000 trips.", "Cell 2 counts how often each station comes. Harbour is first."]),
    [("Doing the same job by hand", "You can forget a step, and nobody can check it.", "Write the steps in a script"), ("Saving over the raw file", "The first data is gone, and you cannot start again.", "Keep the raw file as it is")], REM[1],
    ("Easy", "The busiest bikes", "Which bikes had the most trips? Count the values of the column `bike_id`.", TRIPS + "\n# Cell 2\n# Count the bikes", TRIPS + '\n# Cell 2\nbike = trips["bike_id"]\nbike.value_counts()', ["The number on the left is the bike. The number on the right is its trips.", "The biggest count comes first."]),
    ("Medium", "Only the visitors", "Which station do **visitors** use most? Make a mask first, then count the stations.", TRIPS + "\n# Cell 2\n# Your code here", TRIPS + '\n# Cell 2\nwho = trips["rider"]\nv = who == "Visitor"\nplace = trips[v]["station"]\nplace.value_counts()', ["The mask keeps the trips of visitors.", "Harbour is first here too, with more than half of its trips by visitors."]), db="trips.csv.gz"),
  concept("cells", "run-a-data-page", "Cells and imports", "A data page is made of **cells**. You run them one at a time, and Python remembers what they made. The first cell **imports** the libraries.", C("Cell", "Import", "Alias"),
    ["Put the imports in cell 1.", "Write one small idea in each cell.", "Run the cell and look at the answer before you go on.", "If you change a cell, run it again, and then the cells below it.", "At the end, press Run all to check that the page works from the top."], ["cells-share-memory"],
    ("three cells that share a value", "Click **Try it** and run the cells one at a time. Then press **Restart Python** and run only cell 3.", "# Cell 1\na = 30\n\n# Cell 2\nb = a * 2\n\n# Cell 3\nprint(b)", ["Cells 1 and 2 have nothing to show.", "Cell 3 prints 60. After a restart, it gives a NameError, because b is gone."]),
    [("np.mean([1, 2])", "Without the import, Python does not know np.", "import numpy as np\nnp.mean([1, 2])"), ("Running cell 3 first", "It needs what cells 1 and 2 make.", "Run all")], REM[2],
    ("Easy", "Hours to minutes", "Cell 1 makes `hours = 3`. In cell 2, show how many minutes that is.", "# Cell 1\nhours = 3\n\n# Cell 2\n# Show the minutes", "# Cell 1\nhours = 3\n\n# Cell 2\nhours * 60", ["180. The last line of a cell shows its value."]),
    ("Medium", "The biggest number", "Import NumPy in cell 1. In cell 2, use `np.max` to find the biggest number in the list 14, 52 and 37.", "# Cell 1\n\n\n# Cell 2\n# Use np.max", "# Cell 1\nimport numpy as np\n\n# Cell 2\nnp.max([14, 52, 37])", ["52. The alias np tells Python where max comes from."])),
  concept("arrays", "lists-and-numpy-arrays", "Lists and arrays", "A list can hold anything. A NumPy **array** holds values of one type and is made for maths.", C("NumPy", "Array"),
    ["Import NumPy as np.", "Write `np.array` with round brackets, and the list inside with square brackets.", "Ask for facts: `sum()`, `mean()`, `max()` and `min()`.", "Use a position to get one value. The first position is 0."], ["list-or-array"],
    ("facts about the rain", "Click **Try it** and press **Run**. Then add a number to the list.", NP + "rain = np.array([0, 4, 12, 8])\nprint(rain.sum())\nprint(rain.mean())\nprint(rain[0])", ["The sum is 24 and the mean is 6.0.", "`rain[0]` is the first value, 0."]),
    [("[1, 2, 3] * 10", "This repeats the list ten times.", "np.array([1, 2, 3]) * 10"), ("np.array(1, 2, 3)", "The values must be in one list.", "np.array([1, 2, 3])"), ('np.array([5, "10"])', "One text value turns them all into text.", "np.array([5, 10])")], REM[3],
    ("Easy", "The lowest price", "Put the prices 3, 5, 2 and 4 into an array and show the lowest one.", NP + "\n# Your code here", NP + "p = np.array([3, 5, 2, 4])\np.min()", ["2. min gives the smallest value."]),
    ("Medium", "The range", "The range is the biggest value minus the smallest. Show the range of the temperatures 21, 25, 14 and 20.", NP + "\n# Your code here", NP + "t = np.array([21, 25, 14, 20])\nt.max() - t.min()", ["25 - 14 = 11."])),
  concept("masks", "array-maths-and-masks", "Array maths and masks", "**Array maths** does one sum on every value. A **mask** asks a yes or no question about every value.", C("Array maths", "Mask"),
    ["For a sum on every value, use the array like a number: `rain / 10`.", "For two arrays, check that they have the same length.", "For a question, compare: `rain > 5`. The answer is a mask.", "Put the mask in square brackets to keep values.", "Add up the mask to count them."], ["array-maths", "mask"],
    ("how many wet days?", "Click **Try it** and press **Run all**. Then change 5 to 0.", "# Cell 1\nimport numpy as np\nrain = np.array(\n    [0, 4, 12, 0, 7]\n)\nwet = rain > 5\n\n# Cell 2\nrain[wet]\n\n# Cell 3\nwet.sum()", ["Cell 2 shows the values 12 and 7.", "Cell 3 counts them: 2."]),
    [("wet = rain => 5", "The equals sign comes second.", "wet = rain >= 5"), ("dry = rain = 0", "One equals sign gives a value. It does not compare.", "dry = rain == 0"), ("rain[wet].sum()", "This adds up the rain. It does not count the days.", "wet.sum()")], REM[4],
    ("Easy", "Minutes to hours", "Turn the minutes 30, 90 and 120 into hours, with one sum.", NP + "m = np.array([30, 90, 120])", NP + "m = np.array([30, 90, 120])\nm / 60", ["0.5, 1.5 and 2.0 hours."]),
    ("Medium", "Income of the wet days", "Each day has its rain and its income (`p`). Show the **mean income** of the days with rain.", NP + "rain = np.array([0, 5, 0, 8])\np = np.array([90, 40, 80, 50])", NP + "rain = np.array([0, 5, 0, 8])\np = np.array([90, 40, 80, 50])\nwet = rain > 0\np[wet].mean()", ["The mask comes from one array and chooses values from the other.", "The mean of 40 and 50 is 45.0."])),
  concept("dataframes", "series-and-dataframes", "DataFrames and Series", "A **DataFrame** is a table with named columns. One column on its own is a **Series**. The **index** holds the labels of the rows.", C("DataFrame", "Series", "Index"),
    ["Build a small table with `pd.DataFrame` and one list for each column.", "Take out a column with its name: `df[\"rain\"]`.", "Ask the column for facts, such as `sum()` or `mean()`.", "Make a mask from a column. Use it on the table to keep whole rows."], ["dataframe-parts"],
    ("the days with rain", "Click **Try it** and press **Run all**. Then change 3 to 5.", DAYS + '\n# Cell 2\nwet = df["rain"] > 3\ndf[wet]', ["Tuesday and Wednesday stay.", "They keep their labels, 1 and 2."]),
    [('df["Rain"]', "The capital letter is wrong, so you get a KeyError.", 'df["rain"]'), ("df[rain]", "Without quote marks, Python looks for a variable called rain.", 'df["rain"]')], REM[5],
    ("Easy", "Your own table", "Make a DataFrame of three friends (or pets) with the columns `name` and `age`, and show it.", PD + "\n# Your table here", PD + 'n = ["Ana", "Ben", "Cy"]\na = [14, 15, 13]\ndf = pd.DataFrame(\n    {"name": n, "age": a}\n)\ndf', ["Both lists need the same length."]),
    ("Medium", "The oldest ones", "Use your table. Show the whole rows of everybody who is 14 or older.", PD + 'n = ["Ana", "Ben", "Cy"]\na = [14, 15, 13]\ndf = pd.DataFrame(\n    {"name": n, "age": a}\n)', PD + 'n = ["Ana", "Ben", "Cy"]\na = [14, 15, 13]\ndf = pd.DataFrame(\n    {"name": n, "age": a}\n)\nold = df["age"] >= 14\ndf[old]', ["Ana and Ben. `>=` includes 14 itself."])),
  concept("csv-files", "read-a-csv-file", "CSV files", "A **CSV file** is a text file that holds a table. **read_csv** opens it as a DataFrame.", C("CSV file", "read_csv"),
    ["Import pandas as pd.", "Open the file: `pd.read_csv(\"rain.csv\")`. Give the table a name.", "Look at the first rows with `head()`.", "Check the rows and columns with `shape`.", "Only then start to ask questions."], ["csv-to-dataframe"],
    ("the weather of one month", "Click **Try it** and press **Run all**. Then change cell 3 to `rain[\"max_temp\"].mean()`.", RAIN + '\n# Cell 2\nrain.head()\n\n# Cell 3\nrain.shape', ["Cell 2 shows five days.", "Cell 3 shows 31 rows and 3 columns."]),
    [("pd.read_csv(rain.csv)", "The file name is text, so it needs quote marks.", 'pd.read_csv("rain.csv")'), ("rain.shape()", "shape is a fact, so it has no brackets.", "rain.shape"), ('pd.read_csv("rain")', "The ending is part of the name.", 'pd.read_csv("rain.csv")')], REM[6],
    ("Easy", "The coldest day", "Show the smallest value of `max_temp` in rain.csv.", RAIN + "\n# Cell 2\n# Your code here", RAIN + '\n# Cell 2\nrain["max_temp"].min()', ["14 degrees was the highest temperature on the coldest day."]),
    ("Medium", "Heavy rain", "Show the whole rows of the days with more than 10 mm of rain.", RAIN + "\n# Cell 2\n# Your code here", RAIN + '\n# Cell 2\nbig = rain["rain_mm"] > 10\nrain[big]', ["The mask comes from one column. The table keeps the whole rows."]),
    ("Challenge", "Warm and dry", "What was the mean of `max_temp` on the **dry** days (0 mm)? And on the rainy days?", RAIN + "\n# Cell 2\n# Your code here", RAIN + '\n# Cell 2\ntemp = rain["max_temp"]\ndry = rain["rain_mm"] == 0\nwet = rain["rain_mm"] > 0\nprint(temp[dry].mean())\nprint(temp[wet].mean())', ["Two masks from one column choose values from another column."]), db="rain.csv"),
 ]}

if __name__ == "__main__":
    finish(1, lessons, notes)
