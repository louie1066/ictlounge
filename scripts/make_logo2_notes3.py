# Source of content/logo-course-2/notes-3.json. Edit the JSON directly for small changes.
"""Writes content/logo-course-2/notes-3.json: the Section 3 notes page of Logo Intermediate (Decisions and Logic).
One concept per lesson: what it is, key words, step by step, diagrams, a worked example (Try it), common mistakes and practice
tasks (Easy, Medium, Challenge) with starter code and a hidden solution. Reading level about 11 to 12 years."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "content" / "logo-course-2"


def img(name, alt, caption=None):
    d = {"src": f"logo-course-2/{name}", "alt": alt}
    if caption:
        d["caption"] = caption
    return d


def pts(*items):
    return '<ul class="pc-points">' + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


MAX_FN = ["TO MAX :a :b", "  IFELSE :a > :b [OUTPUT :a] [OUTPUT :b]", "END"]
FEEL = ["TO FEEL :t", "  IF :t < 0 [OUTPUT \"freezing]", "  IF :t < 15 [OUTPUT \"cold]", "  IF :t < 25 [OUTPUT \"mild]", "  OUTPUT \"hot", "END"]

notes = {
    "title": "Section 3 Notes: Decisions and Logic",
    "summary": "Detailed notes for Section 3 of Logo Intermediate: conditions and the six comparison signs, AND, OR and NOT, IFELSE and functions that decide, nested decisions with ranges and boundary values, and edge checks that keep the turtle on the screen, with diagrams, worked examples, common mistakes and practice tasks.",
    "concepts": [
        {
            "id": "conditions", "lesson": "comparing", "title": "Conditions and IF",
            "intro": "<p>A program decides by asking a question that has only two answers: <code>true</code> or <code>false</code>. A question like that is a <strong>condition</strong>. You make one with a comparison sign, such as <code>&gt;</code>. <code>IF</code> runs a list of commands only when its condition is true.</p>",
            "terms": [{"term": "A condition", "say": "is a question that is either true or false."},
                      {"term": "A Boolean", "say": "is a value that is only ever true or false."},
                      {"term": "A comparison operator", "say": "is a sign that compares two values: = &lt; &gt; &lt;= &gt;= &lt;&gt;."},
                      {"term": "IF", "say": "runs the commands in its square brackets only when the condition is true."}],
            "steps": ["Decide what you want to ask, for example: is the side bigger than 50?",
                      "Write the question with a comparison sign: <code>:side &gt; 50</code>. Test it with <code>PRINT :side &gt; 50</code>.",
                      "Put the question after <code>IF</code>, and the commands in square brackets: <code>IF :side &gt; 50 [SETPC red]</code>.",
                      "Run the program once with a value that makes the condition true, and once with a value that makes it false. Check both."],
            "images": [img("logo2-true-false.svg", "A condition has only two answers. PRINT 5 > 3 shows true. PRINT 5 < 3 shows false."),
                       img("logo2-comparison-signs.svg", "The six comparison signs: = means equal, <> means not equal, < less than, > greater than, <= less than or equal to, and >= greater than or equal to."),
                       img("logo2-if-question.svg", "IF asks a question. When the answer is true, the commands in the square brackets run. When it is false, Logo skips them.")],
            "example": {"title": "a pen that changes colour", "intro": "<p>The pen turns red only when the side is bigger than 50.</p>",
                        "code": ["MAKE \"side 60", "PRINT :side > 50", "IF :side > 50 [SETPC red]", "REPEAT 4 [FD :side RT 90]"],
                        "explain": ["The Output panel shows <code>true</code>, because 60 is bigger than 50.", "The square is red. Change <code>60</code> to <code>40</code> and run it again. The condition is now false, so the pen keeps its normal colour.",
                                    "The question and the choice use the same variable, so one change updates both."]},
            "mistakes": [{"wrong": "IF :side > 50 SETPC red", "why": "The commands that IF controls must be in a list inside square brackets.", "right": "IF :side > 50 [SETPC red]"},
                         {"wrong": "IF :side => 50 [SETPC red]", "why": "There is no => sign. The sign for greater than or equal to puts the > first.", "right": "IF :side >= 50 [SETPC red]"},
                         {"wrong": "IF 5 [FD 10]", "why": "IF needs a question that is true or false. A number on its own is not a question.", "right": "IF :n > 5 [FD 10]"}],
            "practice": [
                {"level": "Easy", "title": "Two answers", "task": "<p>Print the answers to <code>9 &gt; 4</code> and then <code>9 &lt; 4</code>. You should see <code>true</code> and then <code>false</code>.</p>",
                 "starter": ["; Two PRINT lines"], "solution": ["PRINT 9 > 4", "PRINT 9 < 4"],
                 "explain": pts("9 is bigger than 4, so the first answer is true.", "9 is not smaller than 4, so the second answer is false.")},
                {"level": "Medium", "title": "Not the usual size", "task": "<p>The size is 75. If the size is <strong>not equal to</strong> 60, change the pen to green. Then draw a square with that size.</p>",
                 "starter": ["MAKE \"size 75", "; Add the IF line, then draw the square"],
                 "solution": ["MAKE \"size 75", "IF :size <> 60 [SETPC green]", "REPEAT 4 [FD :size RT 90]"],
                 "explain": pts("<code>&lt;&gt;</code> means not equal. 75 is not 60, so the pen turns green.", "Change 75 to 60 and the square stays in the normal colour.")},
                {"level": "Challenge", "title": "Big or small", "task": "<p>The number is 12. Print <code>Big number</code> if it is 10 or more, and <code>Small number</code> if it is less than 10. Use two IF lines.</p>",
                 "starter": ["MAKE \"n 12", "; Two IF lines"],
                 "solution": ["MAKE \"n 12", "IF :n >= 10 [PRINT [Big number]]", "IF :n < 10 [PRINT [Small number]]"],
                 "explain": pts("The two conditions cover every number, and only one can be true at a time.", "Try 10 and 9 as well. 10 is big, because 10 is 10 or more.")}]
        },
        {
            "id": "and-or-not", "lesson": "and-or-not", "title": "AND, OR and NOT",
            "intro": "<p>Some decisions need more than one question. <code>AND</code> is true only when <strong>both</strong> conditions are true. <code>OR</code> is true when <strong>at least one</strong> is true. <code>NOT</code> flips true to false and false to true.</p>",
            "terms": [{"term": "AND", "say": "is true only when both conditions are true."},
                      {"term": "OR", "say": "is true when at least one condition is true."},
                      {"term": "NOT", "say": "flips a condition: true becomes false and false becomes true."},
                      {"term": "A truth table", "say": "lists every true and false combination and the answer each one gives."}],
            "steps": ["Write each question in full on its own: <code>:n &gt; 5</code> and <code>:n &lt; 10</code>.",
                      "Join them with <code>AND</code> if both must be true, or <code>OR</code> if one is enough: <code>:n &gt; 5 AND :n &lt; 10</code>.",
                      "Use <code>NOT</code> before a whole question to flip it: <code>NOT :n = 8</code>.",
                      "Test with a value inside the range, a value outside it, and the values on the edge."],
            "images": [img("logo2-and-numberline.svg", "AND on a number line. The numbers that are more than 5 AND less than 10 are the ones where the two ranges overlap."),
                       img("logo2-or-numberline.svg", "OR on a number line. The numbers that are less than 5 OR more than 7 are the ones in either range."),
                       img("logo2-truth-tables.svg", "Truth tables. AND gives true only when both are true. OR gives false only when both are false.")],
            "example": {"title": "three questions about one number", "intro": "<p>The same number is tested three ways.</p>",
                        "code": ["MAKE \"n 8", "PRINT :n > 5 AND :n < 10", "PRINT :n < 5 OR :n > 7", "PRINT NOT :n = 8"],
                        "explain": ["The Output panel shows <code>true</code>, <code>true</code> and <code>false</code>.", "8 is between 5 and 10, so AND is true. 8 is more than 7, so one side of OR is enough.",
                                    "<code>:n = 8</code> is true, and NOT flips it to false."]},
            "mistakes": [{"wrong": "IF :n > 5 AND < 10 [FD 50]", "why": "Each side of AND must be a whole question. The second side has no number before the < sign.", "right": "IF :n > 5 AND :n < 10 [FD 50]"},
                         {"wrong": "IF :n = 3 OR 5 [FD 50]", "why": "The 5 on its own is not a question. Write the whole question again.", "right": "IF :n = 3 OR :n = 5 [FD 50]"},
                         {"wrong": "IF :x > 150 AND :x < -150 [PRINT [Outside]]", "why": "No number is both more than 150 and less than -150, so this is never true. Outside either wall needs OR.", "right": "IF :x > 150 OR :x < -150 [PRINT [Outside]]"}],
            "practice": [
                {"level": "Easy", "title": "Between two numbers", "task": "<p>The number is 20. Print whether it is more than 10 <strong>and</strong> less than 30. You should see <code>true</code>.</p>",
                 "starter": ["MAKE \"n 20", "; One PRINT line"], "solution": ["MAKE \"n 20", "PRINT :n > 10 AND :n < 30"],
                 "explain": pts("Both questions are true for 20, so AND gives true.", "Change 20 to 40. The second question is false, so the answer is false.")},
                {"level": "Medium", "title": "Outside the walls", "task": "<p>The turtle is at x = 170 and y = 0. Print <code>Outside</code> if it is past a wall at 150 or -150, in either direction. Otherwise print <code>Inside</code>. Use <code>IFELSE</code>.</p>",
                 "starter": ["MAKE \"x 170", "MAKE \"y 0", "; One IFELSE line"],
                 "solution": ["MAKE \"x 170", "MAKE \"y 0", "IFELSE :x > 150 OR :x < -150 OR :y > 150 OR :y < -150 [PRINT [Outside]] [PRINT [Inside]]"],
                 "explain": pts("OR can join more than two questions.", "170 is more than 150, so the first question is already true.")},
                {"level": "Challenge", "title": "Teenager", "task": "<p>The age is 15. Print <code>Teenager</code> if the age is 13 or more <strong>and</strong> 19 or less.</p>",
                 "starter": ["MAKE \"age 15", "; One IF line"],
                 "solution": ["MAKE \"age 15", "IF :age >= 13 AND :age <= 19 [PRINT [Teenager]]"],
                 "explain": pts("Use <code>&gt;=</code> and <code>&lt;=</code>, so 13 and 19 are counted.", "Test 12, 13, 19 and 20 to check the edges.")}]
        },
        {
            "id": "ifelse-functions", "lesson": "ifelse-in-functions", "title": "IFELSE and Functions That Decide",
            "intro": "<p><code>IF</code> does something or nothing. <code>IFELSE</code> always does one of two things: the first list when the condition is true, and the second list when it is false. Inside a function, a decision lets the answer depend on the inputs.</p>",
            "terms": [{"term": "Selection", "say": "means choosing which commands to run, using a condition."},
                      {"term": "IFELSE", "say": "needs two lists. It runs the first when the condition is true and the second when it is false."},
                      {"term": "MAX", "say": "is a function that gives back the bigger of two numbers."},
                      {"term": "A default answer", "say": "is the answer a function gives when none of its tests are true."}],
            "steps": ["Decide the two choices, for example: give back the first number, or give back the second.",
                      "Write <code>IFELSE</code>, the condition, and two lists in square brackets.",
                      "In a function, use <code>OUTPUT</code> inside each list, so every way through the function gives back a value.",
                      "Test the function with cases for each choice, and with two equal numbers."],
            "images": [img("logo2-ifelse-paths.svg", "IFELSE has two paths. When the condition is true the first list runs. When it is false the second list runs. Exactly one of them runs."),
                       img("logo2-max-function.svg", "MAX 4 9 compares 4 and 9. 4 > 9 is false, so the second list runs and the function gives back 9."),
                       img("logo2-early-output.svg", "OUTPUT ends the function at once. In a function with several IF tests, the first true test gives the answer and the rest are skipped.")],
            "example": {"title": "the bigger of two numbers", "intro": "<p>A function that decides, and three tests of it.</p>",
                        "code": MAX_FN + ["PRINT MAX 4 9", "PRINT MAX 9 4", "PRINT MAX 7 7"],
                        "explain": ["The Output panel shows <code>9</code>, <code>9</code> and <code>7</code>.", "Both tests with 4 and 9 give 9, in either order. That shows the function does not depend on the order.",
                                    "When the numbers are equal, <code>:a &gt; :b</code> is false, so the second list gives back <code>:b</code>. Both are 7, so the answer is right."]},
            "mistakes": [{"wrong": "IFELSE :a > :b [OUTPUT :a]", "why": "IFELSE needs two lists. With one list Logo shows a mistake. Use IF when there is only one choice.", "right": "IFELSE :a > :b [OUTPUT :a] [OUTPUT :b]"},
                         {"wrong": "TO MAX :a :b\n  IFELSE :a > :b [PRINT :a] [PRINT :b]\nEND", "why": "PRINT shows the answer but does not give it back. Then PRINT MAX 3 9 fails, because MAX is not a function.", "right": "TO MAX :a :b\n  IFELSE :a > :b [OUTPUT :a] [OUTPUT :b]\nEND"},
                         {"wrong": "TO BIGGER :a :b\n  IF :a > :b [OUTPUT \"first]\n  IF :a < :b [OUTPUT \"second]\nEND", "why": "When the numbers are equal, neither test is true, so the function never reaches an OUTPUT. Add a default answer at the end.", "right": "TO BIGGER :a :b\n  IF :a > :b [OUTPUT \"first]\n  IF :a < :b [OUTPUT \"second]\n  OUTPUT \"same\nEND"}],
            "practice": [
                {"level": "Easy", "title": "Positive or not", "task": "<p>The number is -3. Use <code>IFELSE</code> to print <code>positive</code> if it is more than 0, and <code>not positive</code> if it is not.</p>",
                 "starter": ["MAKE \"n -3", "; One IFELSE line"], "solution": ["MAKE \"n -3", "IFELSE :n > 0 [PRINT [positive]] [PRINT [not positive]]"],
                 "explain": pts("-3 is not more than 0, so the second list runs.", "Change -3 to 5 to see the first list run.")},
                {"level": "Medium", "title": "A SIGN function", "task": "<p>Write <code>SIGN :n</code>. It gives back <code>positive</code>, <code>negative</code> or <code>zero</code>. Test it with <code>SIGN 5</code>, <code>SIGN -3</code> and <code>SIGN 0</code>.</p>",
                 "starter": ["; Write TO SIGN :n here, then print the three tests"],
                 "solution": ["TO SIGN :n", "  IF :n > 0 [OUTPUT \"positive]", "  IF :n < 0 [OUTPUT \"negative]", "  OUTPUT \"zero", "END", "PRINT SIGN 5", "PRINT SIGN -3", "PRINT SIGN 0"],
                 "explain": pts("The default answer <code>zero</code> is at the end, for when both tests are false.", "OUTPUT ends the function, so each number gets only one answer.")},
                {"level": "Challenge", "title": "The biggest of three", "task": "<p>Use the <code>MAX</code> function to write <code>MAX3 :a :b :c</code>, which gives back the biggest of three numbers. Test it with <code>MAX3 4 9 6</code>, <code>MAX3 9 1 2</code> and <code>MAX3 1 2 3</code>. The answers are 9, 9 and 3.</p>",
                 "starter": MAX_FN + ["; Write TO MAX3 :a :b :c here, then print the three tests"],
                 "solution": MAX_FN + ["TO MAX3 :a :b :c", "  OUTPUT MAX :a MAX :b :c", "END", "PRINT MAX3 4 9 6", "PRINT MAX3 9 1 2", "PRINT MAX3 1 2 3"],
                 "explain": pts("<code>MAX :b :c</code> finds the bigger of the last two. Then MAX compares that with <code>:a</code>.", "The biggest number is in a different place in each test. That is why there are three tests.")}]
        },
        {
            "id": "nested-decisions", "lesson": "nested-decisions", "title": "Nested Decisions and Ranges",
            "intro": "<p>Some problems have more than two answers. You can put one decision after another. Tests run in order, and the first true test gives the answer. This lets you sort numbers into <strong>ranges</strong>. The numbers on the edge of a range, the <strong>boundary values</strong>, are where mistakes hide.</p>",
            "terms": [{"term": "Nested selection", "say": "is a decision that sits inside another decision, or follows it, to choose from more than two answers."},
                      {"term": "A range", "say": "is a group of numbers between two limits."},
                      {"term": "A boundary value", "say": "is a number on the edge of a range. It is the best number to test."}],
            "steps": ["Write the ranges on a number line, from the smallest to the biggest.",
                      "Test the smallest range first. A number that fails goes on to the next test, so you only need an upper limit each time.",
                      "End with a default answer for everything left over.",
                      "Test every boundary value, and one number just either side."],
            "images": [img("logo2-nested-tree.svg", "A nested decision is like a tree. If the first question is true you stop. If it is false you ask the next question, and so on, until the last answer."),
                       img("logo2-ranges-line.svg", "Ranges on a number line. Each test only needs an upper limit, because smaller numbers have already been dealt with."),
                       img("logo2-boundary-values.svg", "Boundary values. 14 and 15 are either side of the edge between cold and mild. Test numbers on the edge to find mistakes.")],
            "example": {"title": "how does the weather feel?", "intro": "<p>Four ranges, and tests on both sides of every edge.</p>",
                        "code": FEEL + ["PRINT FEEL -5", "PRINT FEEL 0", "PRINT FEEL 14", "PRINT FEEL 15", "PRINT FEEL 24", "PRINT FEEL 25"],
                        "explain": ["The Output panel shows <code>freezing</code>, <code>cold</code>, <code>cold</code>, <code>mild</code>, <code>mild</code> and <code>hot</code>.", "0 and 15 and 25 are boundary values. <code>&lt;</code> means the edge itself belongs to the range above.",
                                    "The tests run in order, from the coldest. Once a test is true, OUTPUT ends the function."]},
            "mistakes": [{"wrong": "TO FEEL :t\n  IF :t < 25 [OUTPUT \"mild]\n  IF :t < 15 [OUTPUT \"cold]\n  OUTPUT \"hot\nEND", "why": "The tests are in the wrong order. Under 25 is true for 0, so it gives mild, and the cold test is never reached. Put the smallest range first.", "right": "TO FEEL :t\n  IF :t < 15 [OUTPUT \"cold]\n  IF :t < 25 [OUTPUT \"mild]\n  OUTPUT \"hot\nEND"},
                         {"wrong": "IF :t <= 15 [OUTPUT \"cold]", "why": "Is 15 cold or mild? <= puts 15 in the cold range. Decide which, and use the sign that matches. The boundary value 15 is the number to test.", "right": "IF :t < 15 [OUTPUT \"cold]"},
                         {"wrong": "IFELSE :t < 30 [SETPC green] IFELSE :t < 40 [SETPC yellow] [SETPC red]", "why": "The second IFELSE is a decision inside the false list, so it must be inside its own square brackets.", "right": "IFELSE :t < 30 [SETPC green] [IFELSE :t < 40 [SETPC yellow] [SETPC red]]"}],
            "practice": [
                {"level": "Easy", "title": "Cinema ticket", "task": "<p>Write <code>TICKET :age</code>. Under 5 gives back <code>free</code>, under 16 gives back <code>child</code>, and anyone else is an <code>adult</code>. Test 4, 5, 15 and 16.</p>",
                 "starter": ["; Write TO TICKET :age here, then print the four tests"],
                 "solution": ["TO TICKET :age", "  IF :age < 5 [OUTPUT \"free]", "  IF :age < 16 [OUTPUT \"child]", "  OUTPUT \"adult", "END", "PRINT TICKET 4", "PRINT TICKET 5", "PRINT TICKET 15", "PRINT TICKET 16"],
                 "explain": pts("The answers are free, child, child and adult.", "5 and 16 are boundary values. They belong to the range above.")},
                {"level": "Medium", "title": "Grade a score", "task": "<p>Write <code>GRADE :score</code>. A score of 80 or more gives back <code>A</code>, 50 or more gives back <code>Pass</code>, and anything else gives back <code>Retry</code>. Test 80, 79, 50 and 49.</p>",
                 "starter": ["; Write TO GRADE :score here, then print the four tests"],
                 "solution": ["TO GRADE :score", "  IF :score >= 80 [OUTPUT \"A]", "  IF :score >= 50 [OUTPUT \"Pass]", "  OUTPUT \"Retry", "END", "PRINT GRADE 80", "PRINT GRADE 79", "PRINT GRADE 50", "PRINT GRADE 49"],
                 "explain": pts("Test the biggest range first this time, because the limits are lower limits.", "The answers are A, Pass, Pass and Retry.")},
                {"level": "Challenge", "title": "Colour by temperature", "task": "<p>The temperature is 35. Use a nested <code>IFELSE</code> to print <code>green</code> if it is under 30, <code>yellow</code> if it is under 40, and <code>red</code> otherwise.</p>",
                 "starter": ["MAKE \"t 35", "; A nested IFELSE"],
                 "solution": ["MAKE \"t 35", "IFELSE :t < 30 [PRINT \"green] [IFELSE :t < 40 [PRINT \"yellow] [PRINT \"red]]"],
                 "explain": pts("The second IFELSE is inside the false list of the first one, in its own square brackets.", "35 is not under 30, but it is under 40, so the answer is yellow.")}]
        },
        {
            "id": "staying-on-screen", "lesson": "staying-on-the-screen", "title": "Staying on the Screen",
            "intro": "<p>To keep the turtle inside a box, the program must know where it is. <code>XCOR</code> and <code>YCOR</code> report the turtle's place. A decision that checks the place before moving is an <strong>edge check</strong>. The best check <strong>looks ahead</strong>: it tests where the turtle <em>will be</em>.</p>",
            "terms": [{"term": "Coordinates", "say": "are two numbers, x then y, that give a place on the screen. The middle is 0 0."},
                      {"term": "A limit", "say": "is a number that the turtle must not go past."},
                      {"term": "An edge check", "say": "is a decision that tests where the turtle is, to keep it inside its limits."},
                      {"term": "Look ahead", "say": "means testing where the turtle will be after a move, not where it is now."}],
            "steps": ["Decide the limits, for example a wall at x = 100.",
                      "Work out where one move would take the turtle: <code>XCOR + 40</code>.",
                      "Test that against the limit, and move only if it is inside: <code>IF XCOR + 40 &lt;= 100 [FD 40]</code>.",
                      "For two walls, join two tests with <code>OR</code>: <code>XCOR &gt; 150 OR XCOR &lt; -150</code>."],
            "images": [img("logo2-screen-limits.svg", "The screen with the middle at 0 0 and walls at 150 and -150. XCOR is the turtle's place left or right, and YCOR is its place up or down."),
                       img("logo2-test-before-move.svg", "Testing before moving can overshoot. At 80 the test XCOR < 100 is true, so the turtle moves 40 and lands on 120, past the wall."),
                       img("logo2-look-ahead.svg", "Looking ahead keeps the turtle inside. At 80 the test XCOR + 40 <= 100 asks about 120, so it is false and the turtle stays put.")],
            "example": {"title": "stopping exactly at the wall", "intro": "<p>The turtle moves 50 at a time. The wall is at 100.</p>",
                        "code": ["SETH 90", "REPEAT 10 [IF XCOR + 50 <= 100 [FD 50]]", "PRINT XCOR"],
                        "explain": ["The Output panel shows <code>100</code>. The turtle goes 50, then 100, and stops.", "It tried to move 10 times, but the test was false for the last 8.",
                                    "The sign matters. With <code>&lt;</code> instead of <code>&lt;=</code> the turtle stops at 50, because 50 + 50 is not less than 100."]},
            "mistakes": [{"wrong": "IF XCOR < 100 [FD 40]", "why": "This tests where the turtle is, not where it will be. At 80 the test is true, so the turtle lands on 120, past the wall.", "right": "IF XCOR + 40 <= 100 [FD 40]"},
                         {"wrong": "IF XCOR > 150 AND XCOR < -150 [SETH 360 - HEADING]", "why": "No number is both more than 150 and less than -150, so the turtle never turns. Two walls need OR.", "right": "IF XCOR > 150 OR XCOR < -150 [SETH 360 - HEADING]"},
                         {"wrong": "IF XCOR + 50 < 100 [FD 50]", "why": "With a limit of 100, the turtle is allowed to reach 100. The < sign stops it at 50, so use <=.", "right": "IF XCOR + 50 <= 100 [FD 50]"}],
            "practice": [
                {"level": "Easy", "title": "Where am I?", "task": "<p>Move forward 30, turn right 90 and move forward 80. Then print <code>XCOR</code> and <code>YCOR</code>. You should see <code>80</code> and then <code>30</code>.</p>",
                 "starter": ["; Move, then print the coordinates"], "solution": ["FD 30", "RT 90", "FD 80", "PRINT XCOR", "PRINT YCOR"],
                 "explain": pts("The turtle went up 30, and then 80 to the right.", "So x is 80 and y is 30.")},
                {"level": "Medium", "title": "Stop at the top", "task": "<p>The turtle faces up and moves 30 at a time. There is a wall at y = 100. Use <code>REPEAT 10</code> and look ahead. Print <code>YCOR</code>. It should be <code>90</code>.</p>",
                 "starter": ["; REPEAT 10 with an edge check", "PRINT YCOR"],
                 "solution": ["REPEAT 10 [IF YCOR + 30 <= 100 [FD 30]]", "PRINT YCOR"],
                 "explain": pts("The turtle goes 30, 60 and 90. Then 90 + 30 is 120, which is past 100.", "It stops at 90, which is inside the wall.")},
                {"level": "Challenge", "title": "A wall at 120", "task": "<p>The turtle faces right and moves 40 at a time. The wall is at x = 120. Use <code>REPEAT 10</code>. Print <code>XCOR</code>. It should be <code>120</code>, and the turtle must never go past it.</p>",
                 "starter": ["SETH 90", "; REPEAT 10 with an edge check", "PRINT XCOR"],
                 "solution": ["SETH 90", "REPEAT 10 [IF XCOR + 40 <= 120 [FD 40]]", "PRINT XCOR"],
                 "explain": pts("The turtle goes 40, 80 and 120. Then 120 + 40 is 160, which is past the wall.", "It reaches the wall exactly and stops, because the sign is <code>&lt;=</code>.")}]
        },
    ],
}

(ROOT / "notes-3.json").write_text(json.dumps(notes, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print("wrote notes-3.json:", len(notes["concepts"]), "concepts")
