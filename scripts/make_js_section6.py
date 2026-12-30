"""Builds content/js-course/section-6.json (JavaScript Basic, Section 6 Arrays). Run: python3 scripts/make_js_section6.py
Same helpers and rules as make_js_section5.py (console mode, code lines 32 characters max, 30 is better). Diagrams: make_js_diagrams.py
(section_6). Notes: scripts/make_js_notes6.py reuses T, ALT and REM. Key word cards and Remember points approved by Mark 22 Dec 2026.
Fill gaps are [[ ]]: never put a gap directly inside array brackets (pets[[[0]]] is read wrongly); make the gap the name or a sign."""
import json

import make_js_section2 as s2
from make_js_section1 import JC, L, RUNS, code_lacks, shows, uses
from make_js_section2 import NOVAR, T_, fill, lesson, quiz, task
from make_js_section3 import c, cond
from make_js_section4 import MAX, logs_max, only
from make_js_section5 import makes

ALT = {
    "index": "An array called pets has three boxes in a row. They hold \"cat\", \"dog\" and \"fish\". The index under each box is 0, 1 and 2. pets[0] is \"cat\", and pets[2] is \"fish\". Counting starts at 0, not 1.",
    "last": "The array team holds \"Jo\", \"Al\" and \"Di\". team.length is 3, because there are three items. The last index is 2, which is 3 - 1. team[2] is \"Di\". There is no item at index 3, so team[3] is undefined.",
    "change": "Changing one item. Before, pets holds \"cat\" and \"dog\". The line pets[1] = \"hen\"; puts \"hen\" at index 1. After, pets holds \"cat\" and \"hen\". The item at index 0 stays the same.",
    "pushpop": "Adding and removing at the end. bag holds \"map\" and \"key\". bag.push(\"pen\"); adds \"pen\" to the end, so bag has three items. bag.pop(); removes \"pen\" and gives it back, so bag has two items again.",
    "loop": "Two ways to loop through the array team. for (let name of team) gives the items: \"Jo\", then \"Al\", then \"Di\". for (let i = 0; i < n; i++) gives the indexes: 0, then 1, then 2. Use team[i] to get each item.",
    "find": "Finding things in the array team, which holds \"Jo\", \"Al\" and \"Di\" at indexes 0, 1 and 2. includes answers: Is it there? team.includes(\"Di\") gives true and team.includes(\"Bo\") gives false. indexOf answers: Where is it? team.indexOf(\"Di\") gives 2 and team.indexOf(\"Bo\") gives -1.",
    "highest": "A trace table for finding the highest number in 6, 9, 4, 12. At the start, high is 6, the first item. When n is 6, 6 > 6 is false and high stays 6. When n is 9, 9 > 6 is true and high becomes 9. When n is 4, 4 > 9 is false and high stays 9. When n is 12, 12 > 9 is true and high becomes 12.",
    "average": "The average of 6, 9 and 3. Three bars have the heights 6, 9 and 3. Add them: 6 + 9 + 3 = 18. Divide by the number of items: 18 / 3 = 6. If all three bars were the same height, each one would be 6.",
    "join": "join makes one string from an array. The array team holds \"Jo\", \"Al\" and \"Di\". team.join(\" + \") puts the separator, a plus sign with spaces, between the items. The result is the string \"Jo + Al + Di\". There is no separator after the last item.",
    "sort": "Why numbers sort strangely. The array nums holds 10, 9 and 2. nums.sort() compares them as text, so 10 comes first because it starts with 1. The order is 10, 2, 9. nums.sort((a, b) => a - b) compares them as numbers. The order is 2, 9, 10.",
}

T = {t["word"]: t for t in [
    T_("Array", "A list of values stored under one name.", 'let pets = ["cat", "dog"];', '["cat", "dog"]'),
    T_("Item", "One value in an array.", '"cat"'),
    T_("Index", "The position number of an item. It starts at 0.", "pets[0]", "0"),
    T_("Array length", "The number of items in an array.", "pets.length", ".length"),
    T_("undefined", "Means there is no value, such as when no item has that index.", "pets[99]"),
    T_(".push()", "Adds an item to the end of an array.", 'pets.push("fish");', ".push"),
    T_(".pop()", "Removes the last item and gives it back.", "let last = pets.pop();", ".pop()"),
    T_("for...of loop", "A loop that takes each item in turn.", "for (let pet of pets) { }", "of"),
    T_(".includes()", "Tells you if an item is in the array: true or false.", 'pets.includes("cat")', ".includes"),
    T_(".indexOf()", "Gives the index of the first match, or -1 if there is none.", 'pets.indexOf("dog")', ".indexOf"),
    T_("Highest so far", "A variable that keeps the biggest value found up to now.", "if (n > high) { high = n; }", "high = n;"),
    T_("Average", "The total divided by the number of items.", "total / nums.length"),
    T_(".join()", "Makes one string from all the items.", 'pets.join(", ")', ".join"),
    T_("Separator", "The text that goes between the joined items.", '", "'),
    T_(".sort()", "Puts the items in order and changes the array.", "names.sort();", ".sort()"),
    T_("Compare function", "A small function that tells sort how to order two items.", "(a, b) => a - b"),
]}

REM = {n: [c(x) for x in pts] for n, pts in {
    1: ["An array keeps many values in one variable, inside `[ ]`.", "Put a comma between the items.", "The first item has index 0, not 1."],
    2: ["`pets[0]` reads the first item.", "The last index is always one less than the length: `pets[pets.length - 1]`.",
        "If no item has that index, you get `undefined`, not an error."],
    3: ['`pets[1] = "hen";` replaces the item at index 1.', "`push` adds to the end. `pop` removes from the end.",
        "You can change the items in a `const` array, but you cannot give its name a new array."],
    4: ["Use `for...of` when you only need the items.", "Use a normal `for` loop when you also need the index.",
        "Start at 0 and use `i < pets.length`, not `<=`."],
    5: ['`includes` answers "Is it there?" `indexOf` answers "Where is it?"', "`indexOf` gives -1 when the item is not in the array.",
        'Capital letters matter: `"Cat"` and `"cat"` are different.'],
    6: ["Start `high` and `low` with the first item, not with 0.", "Work out the average after the loop, when the total is complete."],
    7: ["`join` gives you a string and does not change the array. `sort` changes the array.",
        "`sort()` on its own puts numbers in order as if they were text, so 10 comes before 9.",
        "For numbers, smallest first, use `nums.sort((a, b) => a - b);`"],
    8: ["An array stores the data, a loop goes through it, and a function does one job with it.",
        "Test your code with a short list where you already know the answers."],
}.items()}

# learn() and P() from Section 2, pointed at this section's cards, alt text, Remember points and safe c()
s2.T, s2.ALT, s2.REM, s2.c = T, ALT, REM, c
learn, P = s2.learn, s2.P


def reads(name, index):
    """The code uses name[index]."""
    return cond(f"\\b{name}\\s*\\[\\s*{index}\\s*\\]", f"Uses {name}[{index}]", f"Write <code>{name}[{index}]</code> to use the item at index {index}.")


def method(name, tool):
    """The code calls name.tool( )."""
    return cond(f"\\b{name}\\s*\\.\\s*{tool}\\s*\\(", f"Uses {name}.{tool}()", f"Write <code>{name}.{tool}( )</code>.")


def for_of(name):
    return cond(f"\\bfor\\s*\\(\\s*(?:let|const)\\s+\\w+\\s+of\\s+{name}\\s*\\)", f"Loops through {name} with for...of",
                f"Start the loop with <code>for (let x of {name}) {{</code>. You can choose another name for <code>x</code>.")


LENGTH = cond("\\.length\\b", "Uses .length", "Use <code>.length</code> to get the number of items.")
TEAM = 'let team = ["Jo", "Al", "Di"];'
PETS = ["let pets = [", '  "cat", "dog", "fish"', "];"]

lessons = [
 lesson("what-is-an-array", "What an Array Is", "Keep a whole list of values in one variable.",
  learn("A list in one variable",
        P("Imagine a team with 20 players. You do not want 20 variables called `player1`, `player2`, `player3` and so on.",
          "An array is a list of values stored under one name. Write the list in square brackets, `[ ]`.*",
          "Each value in the list is called an item. Put a comma between the items.*"),
        ["Array", "Item"], L(TEAM, "console.log(team);"),
        ["Try it and press Run. The console shows the whole array: `[\"Jo\", \"Al\", \"Di\"]`.", "Add your own name to the list and run it again. Do not forget the comma."],
        None, [('let pets = ["cat", "dog"];', "Makes an array with two items.")],
        py="A Python list looks the same: `team = [\"Jo\", \"Al\", \"Di\"]`. JavaScript calls it an array."),
  learn("Counting starts at 0",
        P("Every item has a position number called its index. The first item has index 0, the second has index 1, and so on.*",
          "To get one item, write the name of the array and then the index in square brackets.",
          "A long array can go over more than one line, as it does here."),
        ["Index"], L(*PETS, "console.log(pets[0]);", "console.log(pets[2]);"),
        ["Try it and press Run. The console shows `cat` and `fish`.", "Change the `2` to a `1` and run it again. Now you see `dog`."],
        ("js-array-index", "index"), [("pets[0]", "The first item.")], rem=1),
  quiz("What is an array?", ["A list of values stored under one name", "A loop that runs forever", "A number with a decimal point", "A function with no name"],
       "An array keeps many values together in one variable."),
  quiz("", ["Al", "Jo", "Di", "undefined"], "Index 0 is Jo, so index 1 is the second item, Al.", code=L(TEAM, "console.log(team[1]);")),
  fill("Put two snacks in an array called bag, then show the first one.", L('let bag = [[[]]"nut"[[,]] "fig"];', "let first = [[bag]][0];", "console.log(first);"), ["(", ";", "bags"],
       "[ starts the array and a comma goes between the items. bag[0] is the first item, so the console shows nut."),
  task("Spot the bug: something is missing", P("This should show `plum`, but the code does not run. Fix line 1."),
       L('let fruit = ["fig" "plum"];', "console.log(fruit[1]);"), "The two items need a comma between them.",
       [RUNS, only("plum")], L('let fruit = ["fig", "plum"];', "console.log(fruit[1]);")),
  task("Your turn: three scores", P("Make an array called `scores` that holds `12`, `30` and `7`, in that order. Show the first score, then the third score. Use an index each time. The console should show `12` and `7`."),
       L("// Make the array scores", "", "// Show the first and third"), "Write let scores = [12, 30, 7]; Then show scores[0] and scores[2].",
       [cond("\\bscores\\s*=\\s*\\[\\s*12\\s*,\\s*30\\s*,\\s*7\\s*,?\\s*\\]", "Makes the array scores", "Write <code>let scores = [12, 30, 7];</code>."),
        reads("scores", 0), reads("scores", 2), only("12", "7"), NOVAR, RUNS],
       L("let scores = [12, 30, 7];", "console.log(scores[0]);", "console.log(scores[2]);"))),

 lesson("reading-items", "Reading Items and .length", "Count the items in an array and find the last one.",
  learn("How many items?",
        P("You used `.length` to count the characters in a string. It works with arrays too, and it counts the items.*",
          "The last index is always one less than the length, because counting starts at 0. An array with 3 items has the indexes 0, 1 and 2.",
          "You can put a variable or a sum in the square brackets. JavaScript works it out first."),
        ["Array length"], L(TEAM, "console.log(team.length);", "let last = team.length - 1;", "console.log(team[last]);"),
        ["Try it and press Run. The console shows `3` and `Di`.", "Add a fourth name to the array. The code still finds the last item."],
        ("js-array-last", "last"), [("pets.length", "The number of items."), ("pets[pets.length - 1]", "The last item.")]),
  learn("An index that is not there",
        P("What happens if you ask for an item that is not in the array? You do not get an error. You get `undefined`.*",
          "If you see `undefined` in the console, check your index first. It is often one too big."),
        ["undefined"], L(TEAM, "let i = 1;", "console.log(team[i]);", "console.log(team[3]);"),
        ["Try it and press Run. The console shows `Al` and `undefined`.", "The last index is 2, so there is nothing at index 3."],
        None, [("pets[99]", "undefined, if there is no item there.")], rem=2,
        py="Python uses `len(team)`. In Python, `team[-1]` is the last item and `team[3]` is an error here. In JavaScript, both give `undefined`."),
  quiz("An array has 5 items. What is the index of the last item?", ["4", "5", "6", "0"], "The indexes are 0, 1, 2, 3 and 4. The last index is the length minus 1."),
  quiz("", ["4", "3", "20", "5"], ".length counts the items. It does not matter how big the numbers are.", code=L("let nums = [5, 10, 15, 20];", "console.log(nums.length);")),
  fill("Show the last mark in the list.", L("let marks = [60, 75, 82];", "let i = marks.[[length]] [[-]] 1;", "let last = [[marks]][i];", "console.log(last);"), ["size", "+", "mark"],
       "marks.length is 3, and 3 - 1 is 2. marks[2] is 82."),
  task("Spot the bug: one too far", P("This should show the last name, `Di`, but it shows `undefined`. Fix line 2."),
       L(TEAM, "let last = team.length;", "console.log(team[last]);"), "The length is 3, but the last index is 2. Take away 1.",
       [LENGTH, only("Di"), RUNS], L(TEAM, "let last = team.length - 1;", "console.log(team[last]);")),
  task("Your turn: temperatures", P("Show how many temperatures there are, then the first one, then the last one. Use `.length` to find the last one, so that your code works for a list of any size. The console should show `4`, `18` and `24`."),
       L("let temps = [18, 21, 19, 24];"), "Show temps.length, then temps[0]. Then make let last = temps.length - 1; and show temps[last].",
       [LENGTH, reads("temps", 0), code_lacks("temps\\s*\\[\\s*3\\s*\\]", "Finds the last index with .length", "Do not write <code>temps[3]</code>. Work out the last index with <code>temps.length - 1</code>."),
        only("4", "18", "24"), NOVAR, RUNS],
       L("let temps = [18, 21, 19, 24];", "console.log(temps.length);", "console.log(temps[0]);", "let last = temps.length - 1;", "console.log(temps[last]);"))),

 lesson("changing-items", "Changing Items, push and pop", "Replace an item, add one to the end and take one away.",
  learn("Change one item",
        P("To change an item, write the array name and the index, then `=` and the new value.",
          "This works even if you made the array with `const`. The name still points to the same array, and only an item inside it has changed.",
          "You cannot give the name of a `const` array a whole new array. That causes a TypeError."),
        (), L('const pets = ["cat", "dog"];', 'pets[1] = "hen";', "console.log(pets);"),
        ["Try it and press Run. The console shows `[\"cat\", \"hen\"]`.", "Change the index to `0` and run it again. Now the hen takes the place of the cat."],
        ("js-array-change", "change"), [('pets[1] = "hen";', "Replaces the item at index 1.")]),
  learn("Add and remove at the end",
        P("An array can grow and shrink while your program runs.",
          "`push` adds an item to the end.*",
          "`pop` removes the last item and gives it back, so you can store it in a variable.*"),
        [".push()", ".pop()"], L('let bag = ["map", "key"];', 'bag.push("pen");', "console.log(bag);", "let last = bag.pop();", "console.log(last);", "console.log(bag.length);"),
        ["Try it and press Run. The console shows `[\"map\", \"key\", \"pen\"]`, then `pen`, then `2`.", "After `pop`, the bag has two items again."],
        ("js-push-pop", "pushpop"), [('pets.push("fish");', "Adds to the end."), ("let last = pets.pop();", "Takes the last item off.")], rem=3,
        py="Python uses `bag.append(\"pen\")` to add an item. `bag.pop()` is the same in both."),
  quiz('Which line adds "jam" to the end of the array food?', ['food.push("jam");', 'food.pop("jam");', 'food + "jam";', 'push.food("jam");'], "Write the array, a dot, push, and then the new item in round brackets."),
  quiz("", ["9", "3", "2", "undefined"], "pop removes the 3, then push adds 9 to the end. So index 2 now holds 9.",
       code=L("let nums = [1, 2, 3];", "nums.pop();", "nums.push(9);", "console.log(nums[2]);")),
  fill("Put a green block on the pile, then take the top one off.", L('let pile = ["red", "blue"];', 'pile.[[push]]("green");', "let top = pile.[[pop]]();", "console.log([[top]]);"), ["add", "remove", '"top"'],
       "push adds green to the end, and pop takes it off again. top holds green."),
  task("Spot the bug: a new list", P("This should add eggs to the list and then show `2`. It stops with a TypeError, because a `const` cannot be given a new array. Fix line 2. Keep the `const`."),
       L('const list = ["milk"];', 'list = ["milk", "eggs"];', "console.log(list.length);"), 'Add the new item to the same array: list.push("eggs");',
       [RUNS, cond("\\bconst\\s+list\\b", "Keeps the const", "Leave line 1 as it is."), method("list", "push"), only("2")],
       L('const list = ["milk"];', 'list.push("eggs");', "console.log(list.length);")),
  task("Your turn: shopping list", P("The word `egs` is spelled wrong. Use its index to change it to `eggs`. Then add `rice` to the end. Do not change line 1. Then show the whole array. The console should show `[\"milk\", \"eggs\", \"rice\"]`."),
       L('let list = ["milk", "egs"];'), 'Write list[1] = "eggs"; and then list.push("rice"); and then console.log(list);',
       [cond("\\blist\\s*=\\s*\\[\\s*[\"']milk[\"']\\s*,\\s*[\"']egs[\"']\\s*\\]", "Keeps line 1 the same", "Leave line 1 as it was, and fix the word on a new line."),
        cond("\\blist\\s*\\[\\s*1\\s*\\]\\s*=", "Changes the item at index 1", "Write <code>list[1] = \"eggs\";</code>."), method("list", "push"), only('["milk", "eggs", "rice"]'), RUNS],
       L('let list = ["milk", "egs"];', 'list[1] = "eggs";', 'list.push("rice");', "console.log(list);"))),

 lesson("looping-through-an-array", "Looping Through an Array", "Do the same job for every item in a list.",
  learn("Take each item in turn",
        P("Arrays and loops work very well together. One loop can deal with 3 items or 3000 items.",
          "A `for...of` loop takes each item in turn and puts it in a variable. It stops after the last item.*",
          "You choose the name of the variable. Here, `name` holds one name each time."),
        ["for...of loop"], L(TEAM, "for (let name of team) {", "  console.log(`Hi, ${name}!`);", "}"),
        ["Try it and press Run. The console says hi to `Jo`, `Al` and `Di`.", "Add more names to the array. You do not need to change the loop."],
        ("js-array-loop", "loop"), [("for (let pet of pets) { }", "Takes each item in turn.")],
        py="Python writes `for name in team:`. In JavaScript, use the word `of` for the items of an array, not `in`."),
  learn("When you need the index",
        P("Sometimes you need the position as well as the item. Then use the normal `for` loop.",
          "Start at 0, because that is the first index. Carry on while `i` is less than the length.",
          "Here the length is stored in `n` first, to keep the loop line short."),
        (), L(TEAM, "let n = team.length;", "for (let i = 0; i < n; i++) {", "  let name = team[i];", "  console.log(`${i}: ${name}`);", "}"),
        ["Try it and press Run. The console shows `0: Jo`, `1: Al` and `2: Di`.", "Change `${i}` to `${i + 1}`. Now the list is numbered from 1, which is easier for people to read."],
        None, [("for (let i = 0; i < n; i++) { }", "i is the index. n is the length.")], rem=4),
  quiz("The array nums has 6 items. Which loop goes through every index and then stops?",
       ["let i = 0; i < nums.length; i++", "let i = 0; i <= nums.length; i++", "let i = 1; i < nums.length; i++", "let i = 1; i <= nums.length; i++"],
       "The indexes are 0 to 5, so start at 0 and stop before 6. With <=, the loop goes one too far."),
  quiz("", ["4, 10, 14", "2, 5, 7", "0, 2, 4", "14"], "n holds each item in turn: 2, 5 and 7. Each one is doubled.",
       code=L("let nums = [2, 5, 7];", "for (let n of nums) {", "  console.log(n * 2);", "}")),
  fill("Show every food in the array.", L('let foods = ["pie", "rice"];', "for (let f [[of]] [[foods]]) {", "  console.log([[f]]);", "}"), ["in", "food", '"f"'],
       "for...of goes through foods and puts each item in f. The console shows pie and rice."),
  task("Spot the bug: one time too many", P("This should show `pie` and `jam`, but it also shows `undefined`. Fix line 3."),
       L('let foods = ["pie", "jam"];', "let n = foods.length;", "for (let i = 0; i <= n; i++) {", "  console.log(foods[i]);", "}"), "The length is 2, but the last index is 1. Use < and not <=.",
       [only("pie", "jam"), logs_max(1), RUNS], L('let foods = ["pie", "jam"];', "let n = foods.length;", "for (let i = 0; i < n; i++) {", "  console.log(foods[i]);", "}")),
  task("Your turn: sale prices", P("Everything in the shop is 1 coin cheaper today. Use a `for...of` loop to show each price with 1 taken off. The console should show `3`, `9` and `5`."),
       L("let prices = [4, 10, 6];"), "Write for (let p of prices) { and show p - 1 inside the loop.",
       [for_of("prices"), only("3", "9", "5"), logs_max(1), NOVAR, RUNS],
       L("let prices = [4, 10, 6];", "for (let p of prices) {", "  console.log(p - 1);", "}"))),

 lesson("finding-things", "Finding Things", "Check if an item is in a list, and find out where it is.",
  learn("Is it there?",
        P("You could write a loop to look for something, but JavaScript has a quick way.",
          "`includes` checks the whole array and gives `true` or `false`.*",
          "That makes it a good condition for an `if`."),
        [".includes()"], L('let bag = ["map", "key"];', 'let got = bag.includes("key");', "console.log(got);", 'if (bag.includes("map")) {', '  console.log("Not lost!");', "}"),
        ["Try it and press Run. The console shows `true` and `Not lost!`", "Change `\"key\"` on line 2 to `\"Key\"`. The answer is `false`, because the capital letter makes it a different string."],
        ("js-array-find", "find"), [('pets.includes("cat")', "true or false.")],
        py="Python writes `\"key\" in bag`."),
  learn("Where is it?",
        P("`indexOf` looks for an item and gives you its index. If the item is in the array more than once, you get the first one.*",
          "If the item is not there, `indexOf` gives -1. No item can ever have the index -1, so it is a clear way to say \"not found\"."),
        [".indexOf()"], L(TEAM, 'console.log(team.indexOf("Di"));', 'let place = team.indexOf("Bo");', "if (place === -1) {", '  console.log("No Bo here");', "}"),
        ["Try it and press Run. The console shows `2` and `No Bo here`.", "Change `Bo` to `Jo` on line 3. Nothing is shown for that line now, because Jo is at index 0."],
        None, [('pets.indexOf("dog")', "The index, or -1.")], rem=5,
        py="Python uses `team.index(\"Di\")`, but it gives an error if the item is not there."),
  quiz("What does it mean when indexOf gives -1?", ["The item is not in the array", "The item is the first one", "The item is the last one", "The array has one item"], "Indexes start at 0, so -1 is used to say not found."),
  quiz("", ["1", "3", "2", "-1"], "3 is in the array twice. indexOf gives the first match, at index 1.", code=L("let nums = [7, 3, 9, 3];", "console.log(nums.indexOf(3));")),
  fill("Let Ben in if his name is on the list.", L('let list = ["Ava", "Ben"];', 'let guest = "Ben";', "if (list.[[includes]]([[guest]])) {", '  console.log([["Welcome"]]);', "}"), ["has", '"guest"', "Welcome"],
       "includes checks for the value in guest, which is Ben. The message is a string, so it needs quote marks."),
  task("Spot the bug: rice is there", P("Rice is in the array, so this should show `Yes`, but it shows `No`. Fix line 2."),
       L('let foods = ["pie", "rice"];', 'if (foods.includes("Rice")) {', '  console.log("Yes");', "} else {", '  console.log("No");', "}"), "Look at the capital R. The item in the array has a small r.",
       [method("foods", "includes"), cond("\\bfoods\\s*=\\s*\\[\\s*[\"']pie[\"']\\s*,\\s*[\"']rice[\"']\\s*\\]", "Keeps the array the same", "Leave line 1 as it was."), only("Yes"), RUNS],
       L('let foods = ["pie", "rice"];', 'if (foods.includes("rice")) {', '  console.log("Yes");', "} else {", '  console.log("No");', "}")),
  task("Your turn: who is on the team?", P("First, use `indexOf` to show the index of `Al`. Then use `includes` to check for `guest`. Show `Player` if `guest` is in the array, or `Not a player` if not. The console should show `1` and `Not a player`."),
       L(TEAM, 'let guest = "Bo";'), 'Show team.indexOf("Al") first. Then write if (team.includes(guest)) { with an else block.',
       [method("team", "indexOf"), cond("\\bteam\\s*\\.\\s*includes\\s*\\(\\s*guest\\s*\\)", "Checks for guest with includes", "Use <code>team.includes(guest)</code> as the condition."),
        uses("else", 1, "Uses else", "Add an <code>else</code> block for a name that is not there."), only("1", "Not a player"), RUNS],
       L(TEAM, 'let guest = "Bo";', 'console.log(team.indexOf("Al"));', "if (team.includes(guest)) {", '  console.log("Player");', "} else {", '  console.log("Not a player");', "}"))),

 lesson("highest-lowest-average", "Highest, Lowest and Average", "Loop through a list of numbers to find out about it.",
  learn("The highest number",
        P("How do you find the tallest person in a line? You remember the tallest one so far and compare each new person with them.",
          "Code can do the same. A variable called `high` keeps the highest number so far.*",
          "Start with the first item. If the loop finds a bigger number, store that number in `high`.",
          "To find the lowest number, change `>` to `<`."),
        ["Highest so far"], L("let nums = [6, 9, 4, 12];", "let high = nums[0];", "for (let n of nums) {", "  if (n > high) {", "    high = n;", "  }", "}", "console.log(high);"),
        ["Try it and press Run. The console shows `12`.", "Follow the trace table. `high` changes only when a bigger number is found."],
        ("js-highest-trace", "highest"), [("if (n > high) { high = n; }", "Keeps the highest so far.")],
        py="Python has `max(nums)` and `min(nums)`. In JavaScript, `Math.max` takes separate numbers and not an array, so here you use a loop."),
  learn("The average",
        P("To find the average, add up all the numbers and divide by how many there are.*",
          "You made a running total in Section 4. Use one here, and then divide it by `nums.length`.",
          "Do the division after the loop. Inside the loop, the total is not complete yet."),
        ["Average"], L("let nums = [6, 9, 3];", "let total = 0;", "for (let n of nums) {", "  total += n;", "}", "let avg = total / nums.length;", "console.log(avg);"),
        ["Try it and press Run. The total is 18 and there are 3 items, so the console shows `6`.", "Add another number to the array. The code still works, because it uses `nums.length`."],
        ("js-average", "average"), [("total / nums.length", "The average.")], rem=6),
  quiz("Why is it safer to start high with the first item than with 0?", ["All the numbers could be below 0", "Arrays cannot hold a 0", "The loop would never end", "0 is not a number"],
       "For temperatures such as -5 and -3, a high that starts at 0 would stay at 0, and 0 is not in the list."),
  quiz("", ["3", "8", "5", "0"], "low starts at 8. 3 is less than 8, so low becomes 3. 5 is not less than 3, so low stays 3.",
       code=L("let nums = [8, 3, 5];", "let low = nums[0];", "for (let n of nums) {", "  if (n < low) {", "    low = n;", "  }", "}", "console.log(low);")),
  fill("Work out the average mark.", L("let marks = [10, 20, 30];", "let total = [[0]];", "for (let m of marks) {", "  total [[+=]] m;", "}", "let avg = total / marks.[[length]];", "console.log(avg);"), ["1", "=", "average"],
       "The total starts at 0 and grows to 60. 60 divided by 3 items is 20."),
  task("Spot the bug: too low", P("This should show the lowest temperature, `2`, but it shows `0`. There is no 0 in the list. Fix line 2."),
       L("let temps = [5, 2, 8];", "let low = 0;", "for (let t of temps) {", "  if (t < low) {", "    low = t;", "  }", "}", "console.log(low);"), "Start low with the first item: temps[0].",
       [reads("temps", 0), only("2"), RUNS], L("let temps = [5, 2, 8];", "let low = temps[0];", "for (let t of temps) {", "  if (t < low) {", "    low = t;", "  }", "}", "console.log(low);")),
  task("Your turn: press-ups", P("The array shows how many press-ups someone did on three days. Use a loop to find the highest number and the total. Show the highest number, then the average. The console should show `30` and `20`."),
       L("let reps = [12, 30, 18];"), "Make high and total before the loop. Inside the loop, update both. After the loop, show high and then total / reps.length.",
       [uses("for", 1, "Uses a for loop", "Go through <code>reps</code> with a <code>for</code> loop."), LENGTH, only("30", "20"), NOVAR, RUNS],
       L("let reps = [12, 30, 18];", "let high = reps[0];", "let total = 0;", "for (let r of reps) {", "  if (r > high) {", "    high = r;", "  }", "  total += r;", "}", "let avg = total / reps.length;", "console.log(high);", "console.log(avg);"))),

 lesson("join-and-sort", "join and sort", "Turn a list into neat text, and put it in order.",
  learn("Join the items",
        P("The console shows an array with brackets and quote marks. That is fine for a coder, but not for a visitor.",
          "`join` makes one string from all the items.*",
          "You choose what goes between the items. This is called the separator.*"),
        [".join()", "Separator"], L(TEAM, 'console.log(team.join(", "));', 'console.log(team.join(" + "));', "console.log(team.length);"),
        ["Try it and press Run. The console shows `Jo, Al, Di`, then `Jo + Al + Di`, then `3`.", "The array itself has not changed. It still has 3 items."],
        ("js-array-join", "join"), [('pets.join(", ")', "One string, with commas between.")],
        py="Python writes it the other way round: `\", \".join(team)`."),
  learn("Sort the items",
        P("`sort` puts the items in order and changes the array. It works well for words that all start with a capital letter, or all with a small letter.*",
          "Numbers are a surprise. `sort` compares them as text, one character at a time. So 10 comes before 9, because \"1\" comes before \"9\".",
          "To fix this, give `sort` a compare function. `(a, b) => a - b` puts the smallest number first, and `(a, b) => b - a` puts the largest first.*"),
        [".sort()", "Compare function"], L("let nums = [10, 9, 2];", "nums.sort();", "console.log(nums);", "nums.sort((a, b) => a - b);", "console.log(nums);"),
        ["Try it and press Run. The console shows `[10, 2, 9]` and then `[2, 9, 10]`.", "Change `a - b` to `b - a` and run it again. Now the largest number is first."],
        ("js-array-sort", "sort"), [("names.sort();", "Puts words in order."), ("nums.sort((a, b) => a - b);", "Numbers, smallest first."), ("nums.sort((a, b) => b - a);", "Numbers, largest first.")], rem=7,
        py="In Python, `nums.sort()` puts numbers in the right order without any help."),
  quiz("The array nums holds 25, 100 and 3. What is the order after nums.sort();?", ["100, 25, 3", "3, 25, 100", "25, 100, 3", "25, 3, 100"],
       "With no compare function, the numbers are compared as text. \"1\" comes before \"2\", and \"2\" comes before \"3\"."),
  quiz("", ["3-1-2", "1-2-3", "312", "3, 1, 2"], "join keeps the order of the items and puts - between them.", code=L("let nums = [3, 1, 2];", 'console.log(nums.join("-"));')),
  fill("Put the numbers in order, smallest first, and show them on one line.", L("let nums = [30, 4, 100];", "let up = (a, b) => a [[-]] b;", "nums.sort([[up]]);", 'let line = nums.[[join]](" ");', "console.log(line);"), ["+", "down", "push"],
       "The compare function is stored in up, and a - b puts the smallest first. join puts a space between the items, so the console shows 4 30 100."),
  task("Spot the bug: strange order", P("This should show the race times with the smallest first: `8, 12, 100`. But it shows `100, 12, 8`. Fix line 2."),
       L("let times = [12, 8, 100];", "times.sort();", 'console.log(times.join(", "));'), "Numbers need a compare function: times.sort((a, b) => a - b);",
       [method("times", "sort"), only("8, 12, 100"), RUNS], L("let times = [12, 8, 100];", "times.sort((a, b) => a - b);", 'console.log(times.join(", "));')),
  task("Your turn: neat lists", P("Sort `names` into alphabetical order. Sort `points` with the largest first. Show each array on its own line, joined with a comma and a space. The console should show `Al, Mo` and then `20, 11, 5`."),
       L('let names = ["Mo", "Al"];', "let points = [5, 20, 11];"), "Use names.sort(); and points.sort((a, b) => b - a); Then show names.join(\", \") and points.join(\", \").",
       [method("names", "sort"), method("points", "sort"), method("names", "join"), method("points", "join"), only("Al, Mo", "20, 11, 5"), RUNS],
       L('let names = ["Mo", "Al"];', "let points = [5, 20, 11];", "names.sort();", "points.sort((a, b) => b - a);", 'console.log(names.join(", "));', 'console.log(points.join(", "));'))),

 lesson("section-6-quiz-and-project", "Section 6 Quiz and Project", "Check what you know about arrays, then build Class high scores.",
  learn("Section 6 review", "<p>Time to check what you have learned in Section 6.</p><ol><li>Answer six quiz questions.</li><li>Fill in the gaps in one piece of code.</li><li>Build the project: Class high scores.</li></ol>",
        pic=("js-array-index", "index"), rem=8),
  quiz("True or false? In an array with 4 items, the last item has index 4.", ["True", "False"], "The indexes are 0, 1, 2 and 3. The last index is the length minus 1.", answer=1),
  quiz("What does pop do?", ["Removes the last item and gives it back", "Removes the first item and gives it back", "Adds a new item to the end of the array", "Shows the last item but leaves it there"], "push adds to the end, and pop takes from the end."),
  quiz("", ["3", "2", "4", "1"], "The array starts with 2 items. push adds one, so there are 3. Changing an item does not change the length.",
       code=L('const pets = ["cat", "dog"];', 'pets.push("fish");', 'pets[0] = "hen";', "console.log(pets.length);")),
  quiz("", ["7", "2", "4", "10"], "The loop shows only the items that are more than 5. That is just 7.",
       code=L("let nums = [2, 7, 4];", "for (let n of nums) {", "  if (n > 5) {", "    console.log(n);", "  }", "}")),
  quiz("You want to know if Sam is in the array names. Which one gives true or false?", ['names.includes("Sam")', 'names.indexOf("Sam")', 'names.join("Sam")', 'names.push("Sam")'],
       "includes gives true or false. indexOf gives a number."),
  quiz("What does the compare function (a, b) => b - a do when you sort numbers?", ["Puts the largest first", "Puts the smallest first", "Takes one number away", "Removes the largest"], "a - b puts the smallest first. b - a turns the order round."),
  fill("Work out the total cost of the items in the basket.", L("let basket = [3, 5, 2];", "let total = 0;", "for ([[let]] price [[of]] basket) {", "  total += [[price]];", "}", "console.log(total);"), ["if", "in", "basket"],
       "The for...of loop puts each item in price and adds it to total. The console shows 10."),
  task("Project: Class high scores", "<p>A class has played a game. Build a program that tells the class about its scores.</p><ul>"
       "<li>One score came in late. Use <code>push</code> to add <code>90</code> to <code>scores</code>.</li>"
       "<li>Define <code>highest(list)</code>. It returns the highest number in the array.</li>"
       "<li>Define <code>average(list)</code>. It returns the average of the numbers in the array.</li>"
       "<li>Show <code>Scores: 5</code>, then <code>Highest: 95</code>, then <code>Average: 79</code>. Use <code>.length</code> and your two functions.</li>"
       "<li>Sort the scores with the largest first. Then use a loop to show the top three: <code>1: 95</code>, <code>2: 90</code> and <code>3: 80</code>.</li></ul>"
       "<p>Test your functions with a short list first. For <code>[2, 4]</code>, the highest is 4 and the average is 3.</p>"
       "<p><strong>Extra challenge:</strong> make a second array with the names of the players, in the same order as the scores. Before you sort, use <code>indexOf</code> to find out who has the highest score.</p>",
       L("let scores = [72, 95, 58, 80];", "", "// Add the late score", "", "// Define highest(list)", "", "// Define average(list)", "", "// Show the first three lines", "", "// Sort, then show the top 3"),
       "In highest, start with let high = list[0]; and loop through list. In average, return total / list.length. For the top three, use for (let i = 0; i < 3; i++) and show i + 1 and scores[i].",
       [method("scores", "push"), makes("highest", "list"), makes("average", "list"), uses("return", 2, "Both functions use return", "Each function must <code>return</code> its answer."),
        LENGTH, method("scores", "sort"), shows("Scores: 5", "Highest: 95", "Average: 79", "1: 95", "2: 90", "3: 80"), NOVAR, RUNS],
       L("let scores = [72, 95, 58, 80];", "scores.push(90);", "function highest(list) {", "  let high = list[0];", "  for (let n of list) {", "    if (n > high) {", "      high = n;", "    }", "  }", "  return high;", "}",
         "function average(list) {", "  let total = 0;", "  for (let n of list) {", "    total += n;", "  }", "  return total / list.length;", "}",
         "let n = scores.length;", "let h = highest(scores);", "let a = average(scores);", "console.log(`Scores: ${n}`);", "console.log(`Highest: ${h}`);", "console.log(`Average: ${a}`);",
         "scores.sort((a, b) => b - a);", "for (let i = 0; i < 3; i++) {", "  let s = scores[i];", "  let place = i + 1;", "  console.log(`${place}: ${s}`);", "}"),
       project=True)),
]


if __name__ == "__main__":
    for l in lessons:
        for s in l["steps"]:
            assert s.get("html", "").count("<!--term-->") == len(s.get("terms", [])), (l["id"], s.get("title"))
            for key in ("code", "starter", "solution"):
                for line in s.get(key) or []:
                    if len(line.replace("[[", "").replace("]]", "")) > MAX:
                        print("LONG", l["id"], key, repr(line))
    json.dump({"lessons": lessons}, open(JC / "section-6.json", "w"), indent=1, ensure_ascii=False)
    open(JC / "section-6.json", "a").write("\n")
    print("lessons", len(lessons))
