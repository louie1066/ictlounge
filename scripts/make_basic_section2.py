"""Builds content/basic-course/section-2.json (Code Like It's 1982, Section 2 Talk to the Computer). Run: python3 scripts/make_basic_section2.py
Diagrams: section_2() in scripts/make_basic_diagrams.py. Notes: scripts/make_basic_notes2.py reuses T2, ALT2 and REM2.
Key word cards and Remember sentences were approved by Mark on 24 Dec 2026 (claude/basic-course-section2-proposal.md).
Seeds for RND are explained at the top of js/basic-course.js."""
import make_basic_section1 as s1
from make_basic_section1 import L, has, line, code, order, VALID, quiz, true_false, save, img

ALT2 = {
    "variable-box": "A box with the label score. The line LET score=0 puts the number 0 in the box. The label is the name of the variable, and 0 is its value.",
    "let-changes-value": "Three steps for LET score=score+10. 1, the box score holds 5. 2, BASIC works out 5+10, which is 15. 3, the box score now holds 15, and the old value 5 is gone.",
    "name-or-value": "Two lines side by side when lives holds 3. PRINT \"lives\" has quote marks, so the screen shows the word lives. PRINT lives has no quote marks, so the screen shows the value, 3.",
    "semicolon-joins": "The line PRINT \"Lives: \";lives in three parts: the text Lives and a colon, then a semicolon, then the variable lives. The screen shows Lives: 3 on one row.",
    "number-and-text-boxes": "Two boxes. The box n holds the number 7, from LET n=7. The box n$ holds the text Mia, from LET n$=\"Mia\". The $ sign means text.",
    "add-or-join": "With numbers, 5+5 adds up and gives 10. With text, \"5\"+\"5\" joins the two pieces and gives 55.",
    "input-steps": "Three steps for INPUT \"Name? \";n$. 1, the program asks Name? and waits. 2, you type Mia and press Enter. 3, the box n$ holds Mia.",
    "if-then-flow": "The line IF s>10 THEN PRINT \"Win!\". BASIC checks if s is greater than 10. If it is true, the screen shows Win!, then BASIC goes to the next line. If it is false, BASIC goes straight to the next line.",
    "compare-signs": "Six signs for conditions, each with an example that is true. Equal: 5=5. Not equal: 5<>8. Less than: 5<8. Greater than: 8>5. Less than or equal: 5<=5. Greater than or equal: 8>=5.",
    "stop-line": "A program with four lines. Line 10 shows One, line 20 shows Two and line 30 is STOP. Line 40, which would show Three, never runs. The screen shows only One and Two.",
    "rnd-number-line": "A number line from 0 to 1 with four examples of RND: 0.08, 0.35, 0.61 and 0.97. RND can be 0, but it is always less than 1.",
    "int-rounds-down": "INT rounds down. INT 3.1 gives 3, INT 3.9 also gives 3, and INT 7 gives 7.",
    "dice-in-steps": "INT (RND*6)+1 in four steps. 1, RND gives 0.61. 2, times 6 makes 3.66. 3, INT rounds it down to 3. 4, add 1, and the dice shows 4.",
    "guess-my-number-plan": "The plan for Guess my number. The computer picks a number, then asks for a guess. If the guess is right, it shows Yes! and stops. If not, it shows Too low or Too high and asks again. After three wrong guesses, it shows the number.",
}
s1.ALT.update(ALT2)   # img() looks here

T2 = {
    "Variable": {"word": "Variable", "say": "A named place where the computer keeps a value. The value can change.", "eg": "score", "mark": "score"},
    "LET": {"word": "LET", "say": "Puts a value in a variable.", "eg": "LET score=0", "mark": "LET"},
    "Text variable": {"word": "Text variable", "say": "A variable that holds text. Its name is one letter and a $ sign.", "eg": "LET n$=\"Mia\"", "mark": "n$"},
    "INPUT": {"word": "INPUT", "say": "Waits for you to type an answer, then keeps it in a variable.", "eg": "INPUT \"Name? \";n$", "mark": "INPUT"},
    "Condition": {"word": "Condition", "say": "A question with only two answers: true or false.", "eg": "score>10", "mark": "score>10"},
    "IF...THEN": {"word": "IF...THEN", "say": "Checks a condition. BASIC follows the command after THEN only when the condition is true.", "eg": "IF g=7 THEN PRINT \"Yes!\"", "mark": ["IF", "THEN"]},
    "STOP": {"word": "STOP", "say": "Ends the program at that line.", "eg": "70 STOP", "mark": "STOP"},
    "RND": {"word": "RND", "say": "Gives a random number from 0 up to 1, but never 1 itself.", "eg": "PRINT RND", "mark": "RND"},
    "INT": {"word": "INT", "say": "Rounds a number down to a whole number.", "eg": "INT 3.9 gives 3", "mark": "INT"},
}

REM2 = {
    1: ["<code>LET</code> puts a value in a variable. A new <code>LET</code> replaces the old value.",
        "No quote marks shows the value: <code>PRINT score</code>. Quote marks show the word: <code>PRINT \"score\"</code>.",
        "Put <code>;</code> between two things to show them side by side."],
    2: ["Text goes in quote marks. Numbers do not.", "A text variable is one letter and $, such as <code>n$</code>.", "A number variable can have a longer name, such as <code>score</code>."],
    3: ["<code>INPUT</code> waits until you press Enter.", "Use <code>n$</code> for a word and <code>n</code> for a number.", "Put your question in quote marks, then <code>;</code> and the variable."],
    4: ["<code>IF</code> asks and <code>THEN</code> acts. When the condition is false, BASIC goes to the next line.",
        "<code>=</code> equal, <code>&lt;&gt;</code> not equal, <code>&lt;</code> less than, <code>&gt;</code> greater than.", "<code>STOP</code> ends the program early."],
    5: ["<code>INT (RND*6)+1</code> gives a whole number from 1 to 6, like a dice.", "Change the 6 to change the biggest number.", "Keep the brackets. Without them you always get 1."],
}


def again(label, fail, checks, inputs=(), seed=None):
    """Runs the learner's program once more with other answers (and other random numbers)."""
    return {"type": "again", "label": label, "fail": fail, "checks": checks, "inputs": list(inputs), **({"seed": seed} if seed else {})}


def shows(text):
    return {"type": "output_has", "text": text}


def hides(text):
    return {"type": "output_lacks", "text": text}


GUESS_2_3 = L('100 INPUT "Guess 2? ";g', '110 IF g=n THEN PRINT "Yes!"', "120 IF g=n THEN STOP", '130 IF g<n THEN PRINT "Too low"', '140 IF g>n THEN PRINT "Too high"',
              '150 INPUT "Guess 3? ";g', '160 IF g=n THEN PRINT "Yes!"', "170 IF g=n THEN STOP", '180 PRINT "It was ";n')

lessons = [
 # ---------------------------------------------------------------- 1
 {"id": "variables", "title": "Variables",
  "summary": "Keep a value in a variable with LET, change it, and show it next to some text.",
  "steps": [
   {"type": "learn", "title": "A place to keep a value",
    "html": "<p>A game must remember things, such as your score and your lives. It keeps each one in a <strong>variable</strong>.</p><!--term-->"
            "<p>Think of a box with a label. The label is the name, and the value is inside.</p><!--term--><p>To see the value, use <code>PRINT</code> and the name.</p>",
    "terms": [T2["Variable"], T2["LET"]], "image": img("variable-box"), "code": L("10 LET score=0", "20 PRINT score"),
    "after": "<ul><li>Run it. The screen shows 0.</li><li>Change the 0 to another number and run it again.</li></ul>",
    "cheat": [{"code": "10 LET score=0", "say": "Puts 0 in the variable score."}, {"code": "20 PRINT score", "say": "Shows the value of score."}]},
   {"type": "learn", "title": "Change the value",
    "html": "<p>You hit a meteor and win 10 points. How do you add them to the score?</p><p>Read line 20 from the right. First, BASIC works out <code>score+10</code>. Then it puts the answer back in <code>score</code>.</p>"
            "<p>A variable holds only one value, so the old one is gone.</p>",
    "image": img("let-changes-value"), "code": L("10 LET score=5", "20 LET score=score+10", "30 PRINT score"),
    "after": "<ul><li>The screen shows 15.</li><li>Here, the = sign means \"becomes\": score becomes score+10.</li></ul>",
    "cheat": [{"code": "LET score=score+10", "say": "Adds 10 to score."}, {"code": "LET lives=lives-1", "say": "Takes 1 away from lives."}]},
   {"type": "learn", "title": "The name or the value?",
    "html": "<p>Quote marks make a big difference here too.</p><ul><li><strong>With quote marks</strong>, BASIC shows the word.</li><li><strong>Without quote marks</strong>, BASIC looks in the variable and shows its value.</li></ul>",
    "image": img("name-or-value"), "code": L("10 LET lives=3", '20 PRINT "lives"', "30 PRINT lives")},
   {"type": "learn", "title": "Side by side",
    "html": "<p>A number alone is not very clear. Is 3 your score or your lives?</p><p>Put a semicolon <code>;</code> between some text and a variable. Both then show on the same row.</p>",
    "image": img("semicolon-joins"), "code": L("10 LET lives=3", '20 PRINT "Lives: ";lives'),
    "after": "<ul><li>There is a space after the colon, inside the quote marks. It keeps the text and the number apart.</li><li>Take the space out and run it again. What changes?</li></ul>",
    "remember": REM2[1], "cheat": [{"code": 'PRINT "Lives: ";lives', "say": "Shows the text, then the value, on one row."}]},
   quiz("What will this program show?", ["7", "10", "3", "coins"], 2, "Line 10 puts 10 in coins. Line 20 takes 3 away, so coins becomes 7.", predict=True,
        code=L("10 LET coins=10", "20 LET coins=coins-3", "30 PRINT coins")),
   quiz("The variable level holds 4. Which line shows Level 4?", ['PRINT "Level ";level', 'PRINT "Level level"', 'PRINT Level;"level"', 'PRINT "Level ";"level"'], 0,
        "The word Level is text, so it needs quote marks. The variable has none, so BASIC shows its value."),
   true_false("After LET x=5 and then LET x=8, the variable x holds both numbers.", False, "False. A variable holds one value. The new value, 8, replaces the 5."),
   {"type": "fill", "ask": "The player loses a life. Complete the program so that it shows Lives: 2.", "code": L("10 [[LET]] lives=3", "20 LET lives=[[lives-1]]", '30 PRINT "Lives: "[[;]]lives'), "extra": ["PRINT", "lives+1"],
    "explain": "LET puts a value in the variable, lives-1 takes one life away, and ; shows the text and the value side by side."},
   {"type": "code", "title": "Spot the bug: the lost coins",
    "html": "<p>This program should show <strong>Coins: 20</strong>. Run it, read the yellow box, then fix line 20.</p>",
    "starter": L("10 LET coins=20", '20 PRINT "Coins: ";coin'), "hint": "Look at the name in line 10, then at the name in line 20. They must be exactly the same.",
    "checks": [has("Coins: 20", "Shows Coins: 20", "The screen should show Coins: 20."), code(r";\s*coins\b", "Line 20 uses the variable coins", "After the semicolon, use the same name as in line 10."), VALID],
    "solution": L("10 LET coins=20", '20 PRINT "Coins: ";coins')},
   {"type": "code", "title": "Your turn: keep the score",
    "html": "<p>Write a program for a space game:</p><ol><li>Line 10 puts <strong>100</strong> in the variable <code>score</code>.</li><li>Line 20 adds <strong>50</strong> to <code>score</code>.</li>"
            "<li>Line 30 shows <strong>Score: </strong> and the value, side by side.</li></ol>",
    "starter": L("10 LET "), "hint": "Line 20 is like LET score=score+10. In line 30, put ; between the text and the variable.",
    "checks": [line(10, r"^LET\s+score\s*=\s*100\s*$", "Line 10 puts 100 in score", "Line 10 should be LET score=100."),
               line(20, r"^LET\s+score\s*=\s*(score\s*\+\s*50|50\s*\+\s*score)\s*$", "Line 20 adds 50 to score", "Line 20 should be LET score=score+50. Let BASIC do the sum."),
               line(30, r"^PRINT\s*\".*\"\s*;\s*score\s*$", "Line 30 shows text and the variable", "Line 30 needs PRINT, text in quote marks, a semicolon, then score."),
               has("Score: 150", "Shows the new score", "The screen should show Score: 150."), VALID],
    "solution": L("10 LET score=100", "20 LET score=score+50", '30 PRINT "Score: ";score')},
  ]},
 # ---------------------------------------------------------------- 2
 {"id": "numbers-and-text", "title": "Numbers and Text",
  "summary": "Keep words as well as numbers, and choose the right kind of variable name for each.",
  "steps": [
   {"type": "learn", "title": "A variable for words",
    "html": "<p>A variable such as <code>score</code> holds only numbers. For a name or a word, you need a different kind.</p><!--term--><p>You can say <code>n$</code> as \"n dollar\" or \"n string\". A <strong>string</strong> is a programmer's word for text.</p>",
    "terms": [T2["Text variable"]], "image": img("number-and-text-boxes"), "code": L('10 LET n$="Mia"', '20 PRINT "Hello ";n$'),
    "after": "<ul><li>The text goes inside quote marks in line 10.</li><li>In line 20, <code>n$</code> has no quote marks, so BASIC shows the value.</li></ul>",
    "cheat": [{"code": 'LET n$="Mia"', "say": "Puts the text Mia in n$."}]},
   {"type": "learn", "title": "Add or join?",
    "html": "<p>The plus sign does two different jobs.</p><ul><li><strong>Numbers:</strong> <code>+</code> adds them up.</li><li><strong>Text:</strong> <code>+</code> joins the pieces, one after the other.</li></ul>"
            "<p>So <code>\"5\"</code> in quote marks is text. BASIC cannot do sums with it.</p>",
    "image": img("add-or-join"), "code": L("10 LET n=5", "20 PRINT n+n", '30 LET n$="5"', "40 PRINT n$+n$"),
    "after": "<ul><li>Line 20 shows 10.</li><li>Line 40 shows 55.</li><li><code>n</code> and <code>n$</code> are two different variables.</li></ul>",
    "cheat": [{"code": 'PRINT "sun"+"day"', "say": "Joins two pieces of text: sunday."}]},
   {"type": "learn", "title": "Choose a good name",
    "html": "<p>The rules for names in our BASIC:</p><ul><li><strong>For a number:</strong> start with a letter. You can add more letters and numbers, but no spaces: <code>score</code>, <code>lives</code>, <code>wave2</code>.</li>"
            "<li><strong>For text:</strong> one letter, then $: <code>n$</code>, <code>a$</code>.</li><li><strong>Not allowed:</strong> BASIC words, such as <code>PRINT</code> or <code>STOP</code>.</li></ul>"
            "<p>Capital letters do not matter in names: <code>Score</code> and <code>score</code> are the same variable.</p>",
    "code": L("10 LET score=90", '20 LET n$="Zed"', '30 PRINT n$;" has ";score'),
    "after": "<ul><li>Line 30 shows three things side by side.</li><li>The text \" has \" has a space at both ends.</li></ul>", "remember": REM2[2]},
   quiz("Which line is correct?", ['LET c$="Rome"', 'LET c="Rome"', "LET c$=Rome", 'LET city$="Rome"'], 1, "Rome is text, so it needs quote marks and a text variable: one letter and $."),
   quiz("What will this program show?", ["34", "7", "3+4", "a$b$"], 3, "Both values are in quote marks, so they are text. The plus sign joins them: 34.", predict=True,
        code=L('10 LET a$="3"', '20 LET b$="4"', "30 PRINT a$+b$")),
   true_false("LET age=12 is correct, because 12 is a number.", True, "True. A number needs no quote marks, and a number variable can have a longer name, such as age."),
   {"type": "fill", "ask": "Complete the program so that it shows Rex is 4.", "code": L("10 LET [[d$]]=[[\"Rex\"]]", "20 LET age=[[4]]", '30 PRINT d$;" is ";age'), "extra": ["dog$", "Rex", '"4"'],
    "explain": "Rex is text: use d$ and quote marks. 4 is a number: no quote marks."},
   {"type": "code", "title": "Spot the bug: the long name",
    "html": "<p>This program should show <strong>Pilot: Zed</strong>. BASIC does not like the name of the variable. Run it, read the yellow box, then fix <strong>both</strong> lines.</p>",
    "starter": L('10 LET pilot$="Zed"', '20 PRINT "Pilot: ";pilot$'), "hint": "A text variable is one letter and $. You could use p$. Use the same name in both lines.",
    "checks": [line(10, r"^LET\s+[a-z]\$\s*=\s*\"Zed\"", "Line 10 uses one letter and $", "In line 10, change pilot$ to one letter and $, such as p$."),
               line(20, r";\s*[a-z]\$\s*$", "Line 20 shows the variable", "In line 20, use the same name as in line 10, with no quote marks round it."), has("Pilot: Zed", "Shows Pilot: Zed", "The screen should show Pilot: Zed."), VALID],
    "solution": L('10 LET p$="Zed"', '20 PRINT "Pilot: ";p$')},
   {"type": "code", "title": "Your turn: name your ship",
    "html": "<p>Write a program that remembers a spaceship:</p><ol><li>Line 10 puts the text <strong>Comet</strong> in <code>s$</code>.</li><li>Line 20 puts the number <strong>80</strong> in <code>fuel</code>.</li>"
            "<li>Line 30 shows <strong>Ship: </strong> and <code>s$</code>.</li><li>Line 40 shows <strong>Fuel: </strong> and <code>fuel</code>.</li></ol>",
    "starter": L("10 LET s$="), "hint": "Comet needs quote marks, but 80 does not. Lines 30 and 40 need a semicolon between the text and the variable.",
    "checks": [line(10, r"^LET\s+s\$\s*=\s*\"\s*Comet\s*\"", "Line 10 puts Comet in s$", "Line 10 should be LET s$=\"Comet\"."), line(20, r"^LET\s+fuel\s*=\s*80\s*$", "Line 20 puts 80 in fuel", "Line 20 should be LET fuel=80, with no quote marks."),
               line(30, r"^PRINT\s*\".*\"\s*;\s*s\$\s*$", "Line 30 shows the variable s$", "Line 30 needs PRINT \"Ship: \";s$"), line(40, r"^PRINT\s*\".*\"\s*;\s*fuel\s*$", "Line 40 shows the variable fuel", "Line 40 needs PRINT \"Fuel: \";fuel"),
               order(["Ship: Comet", "Fuel: 80"], "Shows the ship, then the fuel", "The screen should show Ship: Comet, then Fuel: 80."), VALID],
    "solution": L('10 LET s$="Comet"', "20 LET fuel=80", '30 PRINT "Ship: ";s$', '40 PRINT "Fuel: ";fuel')},
  ]},
 # ---------------------------------------------------------------- 3
 {"id": "ask-a-question", "title": "Ask a Question",
  "summary": "Ask the player for a word or a number with INPUT, and use the answer in your program.",
  "steps": [
   {"type": "learn", "title": "The program asks, you answer",
    "html": "<p>So far, your programs only talk. Now they can listen too.</p><!--term--><p>The text in quote marks is the question. After the semicolon comes the variable that keeps the answer.</p>",
    "terms": [T2["INPUT"]], "image": img("input-steps"), "code": L('10 INPUT "Name? ";n$', '20 PRINT "Hello ";n$'),
    "after": "<ul><li>Run it. A box opens under the screen.</li><li>Type a name in the box, then press <strong>Enter</strong>.</li><li>Run it again with a different name.</li></ul>",
    "cheat": [{"code": 'INPUT "Name? ";n$', "say": "Asks a question and keeps the word in n$."}]},
   {"type": "learn", "title": "Ask for a number",
    "html": "<p>Do you need a sum with the answer? Then keep it in a number variable, with no $ sign.</p><p>If you type a word by mistake, BASIC asks you for a number.</p>",
    "code": L('10 INPUT "Points? ";p', '20 PRINT "Double: ";p*2'),
    "after": "<ul><li>The star <code>*</code> means times, so <code>p*2</code> is double.</li><li>Run it, and type the word <strong>ten</strong> first. What happens?</li><li>Then type <strong>10</strong>.</li></ul>",
    "cheat": [{"code": 'INPUT "Points? ";p', "say": "Asks a question and keeps the number in p."}]},
   {"type": "learn", "title": "Ask clear questions",
    "html": "<p><code>INPUT n$</code> works without a question. But then the player sees only an empty box, and does not know what to type.</p>"
            "<p>A good question says what you want. Put a space at the end, so that the answer does not touch it.</p><p>You can ask as many questions as you like. Each answer needs its own variable.</p>",
    "code": L('10 INPUT "Your ship? ";s$', '20 INPUT "How many crew? ";c', '30 PRINT s$;" has a crew of ";c'), "remember": REM2[3]},
   quiz("What does INPUT do?", ["Waits for an answer and keeps it", "Shows text on the screen", "Clears the screen", "Ends the program"], 1, "INPUT waits until you type an answer and press Enter. Then it keeps the answer in a variable."),
   quiz("Which line asks for a city and keeps the word?", ['INPUT "City? ";c$', 'INPUT "City? ";c', "INPUT City? ;c$", 'PRINT "City? ";c$'], 2, "A city is text, so it needs a text variable, c$. The question needs quote marks."),
   quiz("You run this program and type 6. What will it show?", ["16", "610", "106", "n+10"], 0, "The variable n is for numbers, so BASIC adds: 6+10 is 16.", predict=True, code=L('10 INPUT "Number? ";n', "20 PRINT n+10")),
   true_false("INPUT waits until you press Enter.", True, "True. The program does not go to the next line until you press Enter."),
   {"type": "fill", "ask": "Complete the program. It asks for a planet, then shows Welcome to and the planet.", "code": L('10 [[INPUT]] "Planet? "[[;]][[p$]]', '20 PRINT "Welcome to ";p$'), "extra": ["PRINT", "p"],
    "explain": "INPUT asks the question, ; goes between the question and the variable, and p$ keeps a word."},
   {"type": "code", "title": "Spot the bug: five more coins",
    "html": "<p>You type how many coins you have, and the program should add <strong>5</strong>. Run it, read the yellow box, then fix <strong>both</strong> lines.</p>",
    "starter": L('10 INPUT "Coins? ";c$', '20 PRINT "Now you have ";c$+5'), "inputs": ["20"], "hint": "BASIC cannot add 5 to text. Which kind of variable holds a number? Take one sign away in each line.",
    "checks": [line(10, r"^INPUT\b.*;\s*[a-z][a-z0-9]*\s*$", "Line 10 keeps the answer as a number", "In line 10, use a variable with no $ sign."), has("Now you have 25", "Adds 5 to the answer", "With 20 coins, the screen should show Now you have 25."),
               again("Works with another answer: 7", "With 7 coins, the screen should show Now you have 12.", [shows("have 12")], ["7"]), VALID],
    "solution": L('10 INPUT "Coins? ";c', '20 PRINT "Now you have ";c+5')},
   {"type": "code", "title": "Your turn: meet the pilot",
    "html": "<p>Write a program that talks to a pilot:</p><ol><li>Line 10 asks for the pilot's <strong>name</strong> and keeps it in <code>n$</code>.</li><li>Line 20 asks how many <strong>stars</strong> the pilot can see and keeps the number in <code>s</code>.</li>"
            "<li>Line 30 shows <strong>Hello </strong> and the name.</li><li>Line 40 shows <strong>One more: </strong> and the number of stars plus 1.</li></ol>",
    "starter": L('10 INPUT "Name? ";'), "inputs": ["Ada", "8"], "hint": "Lines 10 and 20 both start with INPUT and a question in quote marks. In line 40, show s+1 after the semicolon.",
    "checks": [line(10, r"^INPUT\s*\".*\"\s*;\s*n\$\s*$", "Line 10 asks for a name", "Line 10 needs INPUT, a question in quote marks, a semicolon, then n$."), line(20, r"^INPUT\s*\".*\"\s*;\s*s\s*$", "Line 20 asks for a number", "Line 20 needs INPUT, a question in quote marks, a semicolon, then s."),
               has("Hello Ada", "Says hello", "Line 30 should show Hello, then n$."), has("One more: 9", "Shows one more star", "Line 40 should show One more: and then s+1."),
               again("Works with other answers: Leo and 20", "The program should use the answers in n$ and s.", [shows("Hello Leo"), shows("one more: 21")], ["Leo", "20"]), VALID],
    "solution": L('10 INPUT "Name? ";n$', '20 INPUT "How many stars? ";s', '30 PRINT "Hello ";n$', '40 PRINT "One more: ";s+1')},
  ]},
 # ---------------------------------------------------------------- 4
 {"id": "make-a-decision", "title": "Make a Decision",
  "summary": "Let the program choose what to do with IF and THEN, and end it early with STOP.",
  "steps": [
   {"type": "learn", "title": "True or false?",
    "html": "<p>Is the score more than 10? Is the answer 7? A program makes decisions with questions like these.</p><!--term-->"
            "<p>These signs compare two values. The small, pointed end of <code>&lt;</code> or <code>&gt;</code> points to the smaller number.</p>",
    "terms": [T2["Condition"]], "image": img("compare-signs"),
    "after": "<ul><li>Type <code>&lt;&gt;</code> as two signs, with no space between them.</li><li><code>&lt;=</code> means less than or equal, and <code>&gt;=</code> means greater than or equal.</li></ul>"},
   {"type": "learn", "title": "Choose what to do",
    "html": "<p>Now the program can act on the answer.</p><!--term--><p>Line 30 has no <code>IF</code>, so it runs every time.</p>",
    "terms": [T2["IF...THEN"]], "image": img("if-then-flow"), "code": L('10 INPUT "Score? ";s', '20 IF s>10 THEN PRINT "Win!"', '30 PRINT "Game over"'),
    "after": "<ul><li>Run it and type <strong>15</strong>. You see Win! and Game over.</li><li>Run it and type <strong>4</strong>. You see only Game over.</li><li>Try <strong>10</strong> too. Is 10 greater than 10?</li></ul>",
    "cheat": [{"code": 'IF s>10 THEN PRINT "Win!"', "say": "Shows Win! only when s is greater than 10."}]},
   {"type": "learn", "title": "Yes or no?",
    "html": "<p>You can compare text as well. Put the text in quote marks.</p><p>This BASIC has no word for \"if not, do this\". So use two lines: one for equal, and one for not equal.</p>",
    "code": L('10 INPUT "Play? yes or no: ";a$', '20 IF a$="yes" THEN PRINT "Go!"', '30 IF a$<>"yes" THEN PRINT "Bye"'),
    "after": "<ul><li>Capital letters matter inside text. <strong>Yes</strong> and <strong>yes</strong> are not equal, so typing Yes shows Bye.</li><li>That is why the question tells the player what to type.</li></ul>",
    "cheat": [{"code": 'IF a$<>"yes" THEN PRINT "Bye"', "say": "Shows Bye when a$ is anything but yes."}]},
   {"type": "learn", "title": "End the program early",
    "html": "<p>Sometimes the rest of the program should not run.</p><!--term--><p>With <code>IF</code>, the program stops only when the condition is true.</p>",
    "terms": [T2["STOP"]], "image": img("stop-line"), "code": L('10 INPUT "Secret number? ";c', '20 IF c<>42 THEN PRINT "Wrong"', "30 IF c<>42 THEN STOP", '40 PRINT "The door opens"'),
    "after": "<ul><li>Type <strong>5</strong>. The program shows Wrong and stops at line 30.</li><li>Type <strong>42</strong>. Both conditions are false, so BASIC goes on to line 40.</li></ul>",
    "remember": REM2[4], "cheat": [{"code": "IF c<>42 THEN STOP", "say": "Ends the program when c is not 42."}]},
   quiz("What will this program show?", ["Hot, then End", "Only Hot", "Only End", "Nothing"], 1, "30 is greater than 25, so line 20 shows Hot. Line 30 runs every time, so it shows End.", predict=True,
        code=L("10 LET t=30", '20 IF t>25 THEN PRINT "Hot"', '30 PRINT "End"')),
   quiz("Which condition is true when lives holds 0?", ["lives=0", "lives>0", "lives<>0", "lives<0"], 3, "lives holds 0, so lives=0 is true. 0 is not greater than 0, and not less than 0."),
   quiz("What does <> mean?", ["Not equal", "Equal", "Greater than", "Less than"], 0, "<> is true when the two values are different."),
   true_false("After IF, BASIC follows the command after THEN every time.", False, "False. It follows the command only when the condition is true. When it is false, BASIC goes to the next line."),
   {"type": "fill", "ask": "Complete the program. It ends when there is no fuel left.", "code": L("10 LET fuel=0", '20 [[IF]] fuel=0 [[THEN]] PRINT "End"', "30 IF fuel=0 THEN [[STOP]]", '40 PRINT "Next level"'), "extra": ["CLS", "LET"],
    "explain": "IF asks and THEN acts. STOP ends the program, so line 40 does not run."},
   {"type": "code", "title": "Spot the bug: the empty tank",
    "html": "<p>The ship needs more fuel when it has <strong>less than 20</strong>. But this program warns you when the tank is full! Run it with 90, then with 5. Then fix line 20.</p>",
    "starter": L('10 INPUT "Fuel? ";f', '20 IF f>20 THEN PRINT "Low fuel"', '30 PRINT "Check done"'), "inputs": ["5"], "hint": "Line 20 asks if f is greater than 20. Which sign means less than?",
    "checks": [has("Low fuel", "Shows Low fuel for 5", "5 is less than 20, so the screen should show Low fuel."),
               again("Does not show Low fuel for 90", "90 is not less than 20, so Low fuel should not show.", [hides("Low fuel"), shows("Check done")], ["90"]),
               again("Does not show Low fuel for 20", "20 is not less than 20, so Low fuel should not show. Use only the < sign.", [hides("Low fuel"), shows("Check done")], ["20"]), VALID],
    "solution": L('10 INPUT "Fuel? ";f', '20 IF f<20 THEN PRINT "Low fuel"', '30 PRINT "Check done"')},
   {"type": "code", "title": "Your turn: the robot guard",
    "html": "<p>A robot guards your base. Write its program:</p><ol><li>Line 10 asks for the <strong>password</strong> and keeps it in <code>p$</code>.</li><li>Line 20: if <code>p$</code> is not equal to <strong>zap</strong>, show <strong>No</strong>.</li>"
            "<li>Line 30: if <code>p$</code> is not equal to <strong>zap</strong>, stop the program.</li><li>Line 40 shows <strong>Come in</strong>.</li></ol>",
    "starter": L('10 INPUT "Password? ";p$', "20 "), "inputs": ["zap"], "hint": "Lines 20 and 30 start the same way: IF p$<>\"zap\" THEN. One shows a message and the other stops. Write zap with small letters.",
    "checks": [line(10, r"^INPUT\b.*p\$\s*$", "Line 10 asks for the password", "Line 10 needs INPUT, a question in quote marks, a semicolon, then p$."), code(r"\bIF\b.*\bTHEN\b", "Uses IF and THEN twice", "You need IF and THEN in two lines.", 2),
               code(r"\bSTOP\b", "Uses STOP", "Line 30 should end with THEN STOP."), {"type": "again", "label": "Lets you in with zap", "fail": "With the password zap, the screen should show Come in, and not No.", "checks": [shows("Come in"), hides("No")], "inputs": ["zap"]},
               again("Keeps you out with rocket", "With the password rocket, the screen should show No, and not Come in.", [shows("No"), hides("Come in")], ["rocket"]), VALID],
    "solution": L('10 INPUT "Password? ";p$', '20 IF p$<>"zap" THEN PRINT "No"', '30 IF p$<>"zap" THEN STOP', '40 PRINT "Come in"')},
  ]},
 # ---------------------------------------------------------------- 5
 {"id": "random-numbers", "title": "Random Numbers",
  "summary": "Make the computer pick a number that nobody knows, with RND and INT.",
  "steps": [
   {"type": "learn", "title": "A surprise every time",
    "html": "<p>A game is boring if the same thing happens each time. A <strong>random</strong> number is one that you cannot guess before you see it.</p><!--term-->",
    "terms": [T2["RND"]], "image": img("rnd-number-line"), "code": L("10 PRINT RND", "20 PRINT RND", "30 PRINT RND"),
    "after": "<ul><li>Run it a few times. The numbers change every time.</li><li>Each number starts with 0, because it is always less than 1.</li></ul>",
    "cheat": [{"code": "RND", "say": "A random number from 0 up to 1, but never 1."}]},
   {"type": "learn", "title": "Cut off the decimals",
    "html": "<p>You cannot have 3.66 meteors. Games mostly need whole numbers.</p><!--term--><p><code>INT</code> always goes down, even when the number is almost at the next one.</p>",
    "terms": [T2["INT"]], "image": img("int-rounds-down"), "code": L("10 PRINT INT 3.1", "20 PRINT INT 3.9", "30 PRINT INT 7"),
    "cheat": [{"code": "INT 3.9", "say": "Rounds down to a whole number: 3."}]},
   {"type": "learn", "title": "Roll a dice",
    "html": "<p>Put the two together, and the computer can roll a dice.</p><ol><li><code>RND*6</code> gives a number from 0 up to 6, but never 6 itself.</li><li><code>INT (RND*6)</code> gives 0, 1, 2, 3, 4 or 5.</li><li><code>+1</code> makes it 1, 2, 3, 4, 5 or 6.</li></ol>",
    "image": img("dice-in-steps"), "code": L("10 LET d=INT (RND*6)+1", '20 PRINT "You rolled ";d'),
    "after": "<ul><li>Run it a few times.</li><li>Change the 6 to 20. Now the dice has 20 sides.</li></ul>", "remember": REM2[5],
    "cheat": [{"code": "INT (RND*6)+1", "say": "A random whole number from 1 to 6."}]},
   quiz("What does INT 8.7 give?", ["8", "9", "8.7", "7"], 2, "INT rounds down, so 8.7 becomes 8."),
   quiz("Which numbers can INT (RND*10)+1 give?", ["1 to 10", "0 to 10", "0 to 9", "1 to 11"], 0, "RND*10 is less than 10, so INT gives 0 to 9. Adding 1 makes it 1 to 10."),
   quiz("Which line picks a number from 1 to 100?", ["LET n=INT (RND*100)+1", "LET n=INT (RND*1)+100", "LET n=RND*100", "LET n=INT RND*100"], 3, "Put the biggest number after the star, inside the brackets, and add 1 at the end."),
   true_false("RND can give exactly 1.", False, "False. RND can give 0, but it is always less than 1."),
   {"type": "fill", "ask": "Complete the line that picks a number from 1 to 50.", "code": L("10 LET n=[[INT]] ([[RND]]*[[50]])+1"), "extra": ["49", "RUN"],
    "explain": "RND gives the random number, *50 makes it bigger, and INT rounds it down. The +1 makes the numbers go from 1 to 50."},
   {"type": "code", "title": "Spot the bug: the dice that always shows 1",
    "html": "<p>Run this program a few times. The dice shows 1 every time! Something is missing in line 10. Fix it.</p>",
    "starter": L("10 LET d=INT RND*6+1", '20 PRINT "Dice: ";d'), "seed": 786, "hint": "Without brackets, BASIC works out INT RND first, and that is always 0. Which part must be worked out before INT?",
    "checks": [code(r"INT\s*\(", "Has a bracket after INT", "Put RND*6 inside brackets, after INT."), has("Dice: 6", "Can roll a 6", "In this test, the dice should show 6. Check the brackets."),
               again("Can roll a 4", "In this test, the dice should show 4. Check the brackets and the +1.", [shows("Dice: 4")], seed=524),
               again("Can roll a 1", "In this test, the dice should show 1. The lowest number is 1, so keep the +1.", [shows("Dice: 1")], seed=1), VALID],
    "solution": L("10 LET d=INT (RND*6)+1", '20 PRINT "Dice: ";d')},
   {"type": "code", "title": "Your turn: heads or tails",
    "html": "<p>Make the computer throw a coin:</p><ol><li>Line 10 picks <strong>1 or 2</strong> and keeps it in <code>c</code>.</li><li>Line 20: if <code>c</code> is 1, show <strong>Heads</strong>.</li><li>Line 30: if <code>c</code> is 2, show <strong>Tails</strong>.</li></ol>",
    "starter": L("10 LET c="), "hint": "A dice is INT (RND*6)+1. A coin has only two sides, so change one number.",
    "checks": [line(10, r"^LET\s+c\s*=.*\bRND\b", "Line 10 uses RND", "Line 10 should put a random number in c, with INT and RND."), code(r"\bIF\b.*\bTHEN\b", "Uses IF and THEN twice", "Lines 20 and 30 both need IF and THEN.", 2),
               again("Can show Heads", "When c is 1, only Heads should show.", [shows("Heads"), hides("Tails")], seed=1), again("Can show Tails", "When c is 2, only Tails should show.", [shows("Tails"), hides("Heads")], seed=786), VALID],
    "solution": L("10 LET c=INT (RND*2)+1", '20 IF c=1 THEN PRINT "Heads"', '30 IF c=2 THEN PRINT "Tails"')},
  ]},
 # ---------------------------------------------------------------- 6
 {"id": "section-2-quiz-and-project", "title": "Section 2 Quiz and Project",
  "summary": "Check what you know about variables, INPUT, IF and RND, then build the game Guess my number.",
  "steps": [
   quiz("What is a variable?", ["A named place that keeps a value", "A line that BASIC skips", "A kind of screen", "A mistake in a program"], 3, "A variable has a name and keeps a value. The value can change."),
   quiz("What will this program show?", ["Score: 30", "Score: 20", "Score: score", "Score: 10"], 1, "score starts at 10. Line 20 adds 20, so it becomes 30.", predict=True, code=L("10 LET score=10", "20 LET score=score+20", '30 PRINT "Score: ";score')),
   quiz("Which variable can hold the word Mars?", ["p$", "p", "planet", "7"], 0, "Mars is text, so it needs a text variable: one letter and $."),
   quiz("Which line asks for a number and keeps it in a?", ['INPUT "Age? ";a', 'INPUT "Age? ";a$', 'PRINT "Age? ";a', 'LET a="Age? "'], 2, "INPUT asks and waits. The variable a, with no $ sign, holds a number."),
   true_false("In this BASIC, \"Yes\" and \"yes\" are equal.", False, "False. Capital letters matter inside text, so \"Yes\" and \"yes\" are different."),
   quiz("What will this program show?", ["A, then C", "A, then B, then C", "Only A", "B, then C"], 0, "5 is less than 8, so line 20 shows A. Line 30 is false, so B does not show. Line 40 runs every time.", predict=True,
        code=L("10 LET n=5", '20 IF n<8 THEN PRINT "A"', '30 IF n>8 THEN PRINT "B"', '40 PRINT "C"')),
   quiz("What does STOP do?", ["Ends the program at that line", "Waits for a key", "Clears the screen", "Deletes the program"], 3, "STOP ends the program. Your lines are still there, and you can run it again."),
   quiz("Which line picks a whole number from 1 to 10?", ["LET n=INT (RND*10)+1", "LET n=INT RND*10+1", "LET n=RND*10+1", "LET n=INT (RND*9)"], 1, "RND*10 goes inside the brackets, INT rounds it down, and +1 makes it 1 to 10."),
   {"type": "fill", "ask": "Complete the program. It asks for a colour, then shows You chose and the colour.", "code": L('10 [[INPUT]] "Colour? ";[[c$]]', '20 PRINT "You chose "[[;]]c$'), "extra": ["LET", "c"],
    "explain": "INPUT asks, c$ keeps the word, and ; shows the text and the word side by side."},
   {"type": "fill", "ask": "Complete the program. It says High when the guess g is bigger than the number n.", "code": L("10 LET n=4", '20 INPUT "Guess? ";g', '30 IF g[[>]]n [[THEN]] PRINT "High"'), "extra": ["<", "STOP"],
    "explain": "g>n is true when g is greater than n. THEN comes between the condition and the command."},
   {"type": "code", "project": True, "title": "Project: Guess my number",
    "html": "<p>The computer picks a number from 1 to 10, and the player has three guesses. The lines for guesses 2 and 3 are ready. You write lines 20 to 90.</p><ol>"
            "<li>Line 20 <strong>clears the screen</strong>.</li><li>Line 30 picks a <strong>random whole number from 1 to 10</strong> and keeps it in <code>n</code>.</li>"
            "<li>Line 40 shows <strong>I chose 1 to 10.</strong></li><li>Line 50 asks <strong>Guess 1? </strong> and keeps the number in <code>g</code>.</li>"
            "<li>Line 60: if <code>g</code> is equal to <code>n</code>, show <strong>Yes!</strong></li><li>Line 70: if <code>g</code> is equal to <code>n</code>, <strong>stop</strong>.</li>"
            "<li>Line 80: if <code>g</code> is less than <code>n</code>, show <strong>Too low</strong>.</li><li>Line 90: if <code>g</code> is greater than <code>n</code>, show <strong>Too high</strong>.</li></ol>"
            "<p>Then play it! In Section 3 you will learn how to make this program shorter, with lines that repeat.</p>",
    "image": img("guess-my-number-plan"), "starter": L("10 REM Guess my number", "20 ") + GUESS_2_3, "inputs": ["3", "9", "7"], "seed": 524,
    "hint": "Lines 50 to 90 are almost the same as lines 100 to 140. Read those lines first. For line 30, look at the dice in the last lesson and change the 6.",
    "checks": [line(20, r"^CLS\s*$", "Line 20 clears the screen", "Line 20 should be CLS."), line(30, r"^LET\s+n\s*=.*\bRND\b", "Line 30 picks a random number", "Line 30 should put INT (RND*10)+1 in n."),
               has("I chose 1 to 10", "Line 40 tells the player about the number", "Line 40 should show I chose 1 to 10."),
               line(50, r"^INPUT\b.*;\s*g\s*$", "Line 50 asks for the first guess", "Line 50 needs INPUT, the question Guess 1? in quote marks, a semicolon, then g."),
               order(["Too low", "Too high", "Yes"], "When the number is 7: guesses 3, 9 and 7 show Too low, Too high, Yes!", "Check lines 80 and 90. A guess of 3 is too low when the number is 7."),
               again("When the number is 7: a first guess of 7 wins and stops", "A right first guess should show Yes! and then stop. Check lines 60 and 70.", [shows("Yes"), hides("Too"), hides("It was")], ["7"], 524),
               again("When the number is 7: three wrong guesses show the number", "After guesses 1, 2 and 9, the screen should show It was 7.", [shows("It was 7"), hides("Yes")], ["1", "2", "9"], 524),
               again("The number can be 1", "Line 30 should be able to pick 1. Do you have the brackets and the +1?", [shows("Yes")], ["1"], 1),
               again("The number can be 10", "Line 30 should be able to pick 10. Is there a 10 inside the brackets?", [shows("Yes")], ["10"], 786), VALID],
    "solution": L("10 REM Guess my number", "20 CLS", "30 LET n=INT (RND*10)+1", '40 PRINT "I chose 1 to 10."', '50 INPUT "Guess 1? ";g', '60 IF g=n THEN PRINT "Yes!"', "70 IF g=n THEN STOP",
                  '80 IF g<n THEN PRINT "Too low"', '90 IF g>n THEN PRINT "Too high"') + GUESS_2_3},
  ]},
]

if __name__ == "__main__":
    save(2, lessons)
