"""Builds content/js-course/notes-6.json (JavaScript Basic Section 6 notes; key word cards, alt text and Remember points come from
make_js_section6.py). Run: python3 scripts/make_js_notes6.py"""
import json

import make_js_notes3 as n3
import make_js_notes2 as n2   # after Section 3, which swaps in its own cards
from make_js_section6 import T, ALT, REM, JC, MAX, L, TEAM, c

n2.T, n2.ALT, n2.REM, n2.c = T, ALT, REM, c   # concept() and task() from Sections 2 and 3, with this section's cards
task, concept = n2.task, n3.concept

concepts = [
 concept(1, "what-is-an-array", "What an array is",
  "An array is a list of values stored under one name. Each value is an item. Each item has an index, which is its position number. The first index is 0.",
  ["Array", "Item", "Index"], ["Write `let`, a name and `=`.", "Open the list with `[`.", "Write the items with commas between them.", "Close the list with `]`.", "Get one item with its index, such as `pets[0]`."],
  ("js-array-index", "index"), ("days of the week", "Press Run. Then show the second day.",
   L("let days = [", '  "Mon", "Tue", "Wed"', "];", "console.log(days[0]);", "console.log(days[2]);"), ["days[0] is the first item, Mon.", "days[2] is the third item, Wed."]),
  [('let pets = ("cat", "dog");', "An array needs square brackets, not round ones.", 'let pets = ["cat", "dog"];'),
   ("console.log(pets(0));", "Round brackets call a function. An index needs square brackets.", "console.log(pets[0]);")],
  [task("Easy", "First in line", "Show the first name in the array.", L('let line = ["Eve", "Raj"];'), L('let line = ["Eve", "Raj"];', "console.log(line[0]);"), "The first index is 0, so the console shows Eve."),
   task("Medium", "Your own array", "Make an array called `nums` with 5, 10 and 15. Show the second item.", L("// nums"), L("let nums = [5, 10, 15];", "console.log(nums[1]);"), "The second item has index 1, so the console shows 10."),
   task("Challenge", "Add two items", "Show the first item plus the last item.", L("let coins = [20, 5, 50];"), L("let coins = [20, 5, 50];", "let sum = coins[0] + coins[2];", "console.log(sum);"), "`coins[0]` is 20 and `coins[2]` is 50. The answer is 70.")]),

 concept(2, "reading-items", "Reading items and .length",
  "`.length` gives the number of items. The last index is one less than the length. If you use an index that is not there, you get `undefined`.",
  ["Array length", "undefined"], ["Get the number of items with `.length`.", "Take away 1 to get the last index.", "Use that index in square brackets.", "If you see `undefined`, check your index."],
  ("js-array-last", "last"), ("the last song", "Press Run. Then add one more song to the list.",
   L('let songs = ["Sun", "Rain"];', "let last = songs.length - 1;", "console.log(songs.length);", "console.log(songs[last]);"), ["There are 2 songs, so the last index is 1.", "The code works for a list of any size."]),
  [("team[team.length]", "This index is one too big, so you get undefined.", "team[team.length - 1]"),
   ("team.length()", "length is not a function, so it has no round brackets.", "team.length")],
  [task("Easy", "Count them", "Show how many items are in the array.", L("let ages = [12, 13, 12, 14];"), L("let ages = [12, 13, 12, 14];", "console.log(ages.length);"), "The console shows 4. The same number can be in an array twice."),
   task("Medium", "Second to last", "Show the item before the last one. Use `.length`.", L("let nums = [3, 6, 9, 12];"), L("let nums = [3, 6, 9, 12];", "let i = nums.length - 2;", "console.log(nums[i]);"), "4 - 2 is 2, and `nums[2]` is 9."),
   task("Challenge", "Pick at random", "Show one name chosen at random.", L(TEAM), L(TEAM, "let n = team.length;", "let r = Math.random() * n;", "let i = Math.floor(r);", "console.log(team[i]);"), "`Math.floor` makes `r` into 0, 1 or 2. These are the indexes of the array.")]),

 concept(3, "changing-items", "Changing items, push and pop",
  "You can change an item by using its index. `push` adds an item to the end. `pop` removes the last item and gives it back.",
  [".push()", ".pop()"], ["To change an item, write `name[index] = value;`.", "To add an item, write `name.push(value);`.", "To remove the last item, write `name.pop();`.", "To keep the removed item, store it in a variable."],
  ("js-push-pop", "pushpop"), ("a pile of books", "Press Run. Then push one more book.",
   L('let books = ["Maths"];', 'books.push("Art");', 'books.push("Music");', "let top = books.pop();", "console.log(top);", "console.log(books);"), ["pop takes off the last book, Music.", "Maths and Art are left in the array."]),
  [('pets.push["fish"];', "push is a function, so it needs round brackets.", 'pets.push("fish");'),
   ('const pets = ["cat"];\npets = ["dog"];', "A const cannot be given a new array. Change the item inside it.", 'const pets = ["cat"];\npets[0] = "dog";'),
   ('pets = pets.push("fish");', "push gives back the new length, so pets becomes a number.", 'pets.push("fish");')],
  [task("Easy", "New high score", "Change the first score to 99. Show the array.", L("let scores = [50, 40];"), L("let scores = [50, 40];", "scores[0] = 99;", "console.log(scores);"), "The console shows `[99, 40]`."),
   task("Medium", "In and out", "Add `Bo` to the end, then add `Cy`. Then remove the last one. Show the array.", L('let line = ["Al"];'), L('let line = ["Al"];', 'line.push("Bo");', 'line.push("Cy");', "line.pop();", "console.log(line);"), "Cy went in last, so `pop` takes Cy out. Al and Bo are left."),
   task("Challenge", "Fill it with a loop", "Start with an empty array. Use a loop to add 10, 20, 30 and 40. Show the array.", L("let tens = [];"), L("let tens = [];", "for (let i = 1; i <= 4; i++) {", "  tens.push(i * 10);", "}", "console.log(tens);"), "`[]` is an array with no items. The loop adds one item each time.")]),

 concept(4, "looping-through-an-array", "Looping through an array",
  "A `for...of` loop takes each item in turn. A normal `for` loop counts through the indexes. Use the normal loop when you need to know the position.",
  ["for...of loop"], ["Ask: do I need the index?", "If not, write `for (let item of list) {`.", "If you do, start at `let i = 0`.", "Carry on while `i` is less than the length.", "Get each item with `list[i]`."],
  ("js-array-loop", "loop"), ("a register", "Press Run. Then add a name to the array.",
   L(TEAM, "for (let name of team) {", "  console.log(`Here: ${name}`);", "}"), ["The loop runs 3 times, once for each name.", "name holds a different item each time."]),
  [("for (let n in nums) {", "in gives the indexes. Use of to get the items.", "for (let n of nums) {"),
   ("for (let i = 1; i < n; i++) {", "Starting at 1 misses the first item.", "for (let i = 0; i < n; i++) {")],
  [task("Easy", "Show them all", "Use `for...of` to show each number.", L("let nums = [8, 6, 7];"), L("let nums = [8, 6, 7];", "for (let n of nums) {", "  console.log(n);", "}"), "Each number is shown on its own line."),
   task("Medium", "Passes only", "Show only the marks that are 50 or more.", L("let marks = [45, 70, 50, 32];"), L("let marks = [45, 70, 50, 32];", "for (let m of marks) {", "  if (m >= 50) {", "    console.log(m);", "  }", "}"), "The console shows 70 and 50."),
   task("Challenge", "Backwards", "Show the names from last to first.", L(TEAM), L(TEAM, "let n = team.length - 1;", "for (let i = n; i >= 0; i--) {", "  console.log(team[i]);", "}"), "Start at the last index and count down to 0. The console shows Di, Al and Jo.")]),

 concept(5, "finding-things", "Finding things",
  "`includes` tells you if an item is in the array. `indexOf` tells you where it is. Both of them look for an exact match, so capital letters matter.",
  [".includes()", ".indexOf()"], ["Choose the question: is it there, or where is it?", "Is it there? Use `includes` in an `if`.", "Where is it? Store the answer from `indexOf`.", "Check for -1 before you use the index."],
  ("js-array-find", "find"), ("a menu", "Press Run. Then look for something that is not on the menu.",
   L('let menu = ["soup", "pasta"];', 'let want = "pasta";', "let yes = menu.includes(want);", "console.log(yes);", "console.log(menu.indexOf(want));"), ["pasta is there, so includes gives true.", "It is the second item, so indexOf gives 1."]),
  [('if (pets.indexOf("cat")) {', "indexOf gives a number, and 0 counts as false. Use includes in an if.", 'if (pets.includes("cat")) {'),
   ('pets.includes(cat)', "Without quotes, JavaScript looks for a variable called cat.", 'pets.includes("cat")')],
  [task("Easy", "Is 7 there?", "Show `true` or `false`: is 7 in the array?", L("let lucky = [3, 7, 11];"), L("let lucky = [3, 7, 11];", "console.log(lucky.includes(7));"), "7 is in the array, so the console shows true."),
   task("Medium", "No copies", "Add `tag` to the array only if it is not there already. Show the array.", L('let tags = ["fun", "art"];', 'let tag = "art";'), L('let tags = ["fun", "art"];', 'let tag = "art";', "if (!tags.includes(tag)) {", "  tags.push(tag);", "}", "console.log(tags);"), "`!` means not. art is there already, so the array does not change."),
   task("Challenge", "Swap a player", "Find the index of `Al`. Use it to change `Al` to `Bo`. Show the array.", L(TEAM), L(TEAM, 'let i = team.indexOf("Al");', 'team[i] = "Bo";', "console.log(team);"), "`indexOf` gives 1, so `team[1]` is changed.")]),

 concept(6, "highest-lowest-average", "Highest, lowest and average",
  "To find the highest number, keep the highest so far in a variable and check each item. To find the average, add up the items and divide by how many there are.",
  ["Highest so far", "Average"], ["Make `high` and give it the first item.", "Loop through the array.", "If an item is bigger than `high`, store it in `high`.", "For an average, add each item to `total`.", "After the loop, divide `total` by the length."],
  ("js-highest-trace", "highest"), ("the lowest price", "Press Run. Then change one price to 1.",
   L("let prices = [7, 3, 5];", "let low = prices[0];", "for (let p of prices) {", "  if (p < low) {", "    low = p;", "  }", "}", "console.log(low);"), ["low starts at 7, the first price.", "3 is less than 7, so low becomes 3. 5 is not less than 3."]),
  [("let low = 0;", "If every number is more than 0, low never changes.", "let low = nums[0];"),
   ("let avg = total / 3;", "This is wrong if the array does not have 3 items.", "let avg = total / nums.length;")],
  [task("Easy", "Add them up", "Show the total of the numbers.", L("let nums = [4, 4, 10];"), L("let nums = [4, 4, 10];", "let total = 0;", "for (let n of nums) {", "  total += n;", "}", "console.log(total);"), "4 + 4 + 10 is 18."),
   task("Medium", "Coldest night", "Show the lowest temperature.", L("let temps = [-1, -6, 3];"), L("let temps = [-1, -6, 3];", "let low = temps[0];", "for (let t of temps) {", "  if (t < low) {", "    low = t;", "  }", "}", "console.log(low);"), "-6 is lower than -1, so the console shows -6."),
   task("Challenge", "Average function", "Define `average(list)` to return the average, rounded to a whole number. Show it for 7, 8 and 8.", L("// average"), L("function average(list) {", "  let total = 0;", "  for (let n of list) {", "    total += n;", "  }", "  let avg = total / list.length;", "  return Math.round(avg);", "}", "console.log(average([7, 8, 8]));"), "23 / 3 is about 7.67, and `Math.round` makes it 8. You can send a whole array to a function.")]),

 concept(7, "join-and-sort", "join and sort",
  "`join` makes one string from the items, with a separator between them. `sort` puts the items in order. For numbers, give `sort` a compare function.",
  [".join()", "Separator", ".sort()", "Compare function"], ["Words: use `names.sort();`.", "Numbers, smallest first: use `(a, b) => a - b`.", "Numbers, largest first: use `(a, b) => b - a`.", "Choose a separator, such as a comma and a space.", "Use `join` to show the list neatly."],
  ("js-array-sort", "sort"), ("ages in order", "Press Run. Then change it to show the oldest first.",
   L("let ages = [9, 41, 12];", "ages.sort((a, b) => a - b);", 'let line = ages.join(", ");', "console.log(line);"), ["The compare function sorts them as numbers.", "join turns the array into one neat line."]),
  [("nums.sort();", "This sorts numbers as if they were text, so 10 comes before 9.", "nums.sort((a, b) => a - b);"),
   ('pets.join(", ");\nconsole.log(pets);', "join does not change the array. Use the string it gives you.", 'let s = pets.join(", ");\nconsole.log(s);')],
  [task("Easy", "A path", "Show the items with ` > ` between them.", L('let path = ["Home", "Games"];'), L('let path = ["Home", "Games"];', 'console.log(path.join(" > "));'), "The console shows Home > Games."),
   task("Medium", "A to Z", "Put the animals in alphabetical order. Show them with a comma and a space between.", L("let pets = [", '  "dog", "ant", "cat"', "];"), L("let pets = [", '  "dog", "ant", "cat"', "];", "pets.sort();", 'console.log(pets.join(", "));'), "The console shows ant, cat, dog."),
   task("Challenge", "Two best", "Sort the scores with the largest first. Show the best two.", L("let scores = [8, 100, 25];"), L("let scores = [8, 100, 25];", "scores.sort((a, b) => b - a);", "console.log(scores[0]);", "console.log(scores[1]);"), "After sorting, the best scores are at index 0 and index 1. The console shows 100 and 25.")]),
]

notes = {"title": "Section 6 notes: Arrays",
         "summary": "Step-by-step notes for Section 6: what an array is, reading items and .length, changing items with push and pop, looping, finding things, highest, lowest and average, and join and sort.",
         "concepts": concepts}

if __name__ == "__main__":
    for k in concepts:
        for b in [k["example"]["code"]] + [t[x] for t in k["practice"] for x in ("starter", "solution")] + [m[x].split("\n") for m in k["mistakes"] for x in ("wrong", "right")]:
            for line in b:
                if len(line) > MAX:
                    print("LONG", k["id"], repr(line))
    json.dump(notes, open(JC / "notes-6.json", "w"), indent=1, ensure_ascii=False)
    open(JC / "notes-6.json", "a").write("\n")
    print("concepts", len(concepts))
