# Source of content/logo-course-2/notes-4.json. Edit the JSON directly for small changes.
"""Writes content/logo-course-2/notes-4.json: the Section 4 notes page of Logo Intermediate (Loops That Stop When You Say).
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


OUTSIDE = ["TO OUTSIDE", "  OUTPUT XCOR > 100 OR XCOR < -100 OR YCOR > 100 OR YCOR < -100", "END"]

notes = {
    "title": "Section 4 Notes: Loops That Stop When You Say",
    "summary": "Detailed notes for Section 4 of Logo Intermediate: count-controlled and condition-controlled loops, WHILE and infinite loops, UNTIL and post-condition loops, FOR with a step, random walks with stopping rules, and READWORD input with validation, with diagrams, worked examples, common mistakes and practice tasks.",
    "concepts": [
        {
            "id": "two-kinds-of-loop", "lesson": "repeat-vs-while", "title": "Count-Controlled and Condition-Controlled Loops",
            "intro": "<p>A loop repeats commands. If you know how many times before the loop starts, use a <strong>count-controlled loop</strong> such as <code>REPEAT</code>. If the loop must keep going until something happens, use a <strong>condition-controlled loop</strong> such as <code>WHILE</code>, which asks a question each time round.</p>",
            "terms": [{"term": "Iteration", "say": "means running the same commands again and again, using a loop."},
                      {"term": "A count-controlled loop", "say": "runs a set number of times, like REPEAT 4."},
                      {"term": "A condition-controlled loop", "say": "keeps going until a condition changes, like WHILE [YCOR &lt; 100]."}],
            "steps": ["Ask yourself: do I know how many times the loop must run?",
                      "If yes, use <code>REPEAT</code>: <code>REPEAT 4 [FD 60 RT 90]</code>.",
                      "If no, write the question that decides when to stop, and use <code>WHILE</code>: <code>WHILE [YCOR &lt; 100] [FD 30]</code>.",
                      "If a <code>WHILE</code> loop counts, start the counter before the loop and add 1 inside it."],
            "images": [img("logo2-two-loops.svg", "Two kinds of loop. REPEAT 4 runs exactly 4 times. A condition-controlled loop asks a question each time and stops when the answer changes."),
                       img("logo2-while-flow.svg", "How WHILE works. The question is asked first. If the answer is yes, the commands run and the question is asked again. If no, the loop ends."),
                       img("logo2-repeat-as-while.svg", "The same square drawn with REPEAT 4 and with a WHILE loop and a counter that goes 0, 1, 2, 3, 4.")],
            "example": {"title": "the same square, two ways", "intro": "<p>Both loops draw a square with sides of 60.</p>",
                        "code": ["REPEAT 4 [FD 60 RT 90]", "PU FD 80 PD", "MAKE \"n 0", "WHILE [:n < 4] [FD 60 RT 90 MAKE \"n :n + 1]", "PRINT :n"],
                        "explain": ["You see two squares, one above the other. The Output panel shows <code>4</code>.", "<code>REPEAT</code> counts by itself. The <code>WHILE</code> loop needs a counter, <code>:n</code>.",
                                    "When <code>:n</code> is 4, the question <code>:n &lt; 4</code> is false, so the loop ends."]},
            "mistakes": [{"wrong": "WHILE [:n < 4] [FD 60 RT 90]", "why": "Nothing changes :n, so the question is always true. The loop never stops.", "right": "WHILE [:n < 4] [FD 60 RT 90 MAKE \"n :n + 1]"},
                         {"wrong": "WHILE :n < 4 [FD 60 RT 90 MAKE \"n :n + 1]", "why": "The question must be in square brackets, so Logo can ask it again each time round.", "right": "WHILE [:n < 4] [FD 60 RT 90 MAKE \"n :n + 1]"},
                         {"wrong": "WHILE [:n < 4] [FD 60 RT 90 MAKE \"n :n + 1]", "why": "If :n was never made, Logo cannot ask the question. Start the counter before the loop.", "right": "MAKE \"n 0\nWHILE [:n < 4] [FD 60 RT 90 MAKE \"n :n + 1]"}],
            "practice": [
                {"level": "Easy", "title": "Up to 100", "task": "<p>Move the turtle up 20 at a time <strong>while</strong> <code>YCOR</code> is less than 100. Then print <code>YCOR</code>. You should see <code>100</code>.</p>",
                 "starter": ["; One WHILE line, then print YCOR"], "solution": ["WHILE [YCOR < 100] [FD 20]", "PRINT YCOR"],
                 "explain": pts("The turtle goes 20, 40, 60, 80 and 100.", "At 100 the question is false, so the loop stops exactly at 100.")},
                {"level": "Medium", "title": "A pentagon with WHILE", "task": "<p>Draw a pentagon with sides of 70 and turns of 72. Use a <code>WHILE</code> loop with a counter, not <code>REPEAT</code>.</p>",
                 "starter": ["; Start the counter", "; WHILE loop"], "solution": ["MAKE \"n 0", "WHILE [:n < 5] [FD 70 RT 72 MAKE \"n :n + 1]"],
                 "explain": pts("The counter goes 0, 1, 2, 3 and 4, so the loop runs 5 times.", "At 5 the question <code>:n &lt; 5</code> is false.")},
                {"level": "Challenge", "title": "Count the moves", "task": "<p>The turtle faces right and moves 35 at a time while <code>XCOR</code> is less than 150. Count the moves in <code>:moves</code>, then print the moves and <code>XCOR</code>. You should see <code>5</code> and <code>175</code>.</p>",
                 "starter": ["SETH 90", "; Start :moves at 0", "; WHILE loop that moves and counts", "; Print :moves and XCOR"],
                 "solution": ["SETH 90", "MAKE \"moves 0", "WHILE [XCOR < 150] [FD 35 MAKE \"moves :moves + 1]", "PRINT :moves", "PRINT XCOR"],
                 "explain": pts("The turtle goes 35, 70, 105, 140 and 175.", "At 140 the question is still true, so it moves once more, past 150. The loop does not look ahead.")}]
        },
        {
            "id": "while-loops", "lesson": "while-loops", "title": "WHILE Loops and Infinite Loops",
            "intro": "<p><code>WHILE</code> asks its question before every pass. While the answer is <code>true</code>, it runs the commands. It is a <strong>pre-condition loop</strong>, so if the answer is false at the start, the commands never run. Something inside the loop must be able to change the answer, or the loop never stops.</p>",
            "terms": [{"term": "WHILE", "say": "runs its commands again and again while its question is true."},
                      {"term": "A pre-condition loop", "say": "asks its question before the commands, so it can run zero times."},
                      {"term": "An infinite loop", "say": "never stops, because nothing changes the answer to its question."}],
            "steps": ["Decide when the loop should <em>keep going</em>, and write that as the question: <code>:len &lt; 150</code>.",
                      "Make every variable in the question before the loop starts: <code>MAKE \"len 5</code>.",
                      "Inside the loop, change something the question asks about: <code>MAKE \"len :len + 5</code>.",
                      "Run it. If Logo stops it after 60,000 moves, look for the line that should change the answer."],
            "images": [img("logo2-while-spiral.svg", "A square spiral. Each line is 5 longer than the one before. The loop asks :len < 150 before each line and stops when :len reaches 150."),
                       img("logo2-spiral-edge.svg", "A spiral that stops at the edge. WHILE [XCOR < 140] keeps drawing until the turtle reaches the red line at x = 140."),
                       img("logo2-infinite-loop.svg", "An infinite loop. :len never changes inside the loop, so :len < 150 is always true. The fix is MAKE \"len :len + 5 inside the loop.")],
            "example": {"title": "a pentagon spiral", "intro": "<p>The turns are 72, so the spiral has five sides each time round.</p>",
                        "code": ["MAKE \"len 5", "WHILE [:len < 120] [FD :len RT 72 MAKE \"len :len + 5]", "PRINT :len"],
                        "explain": ["A spiral with five-sided turns grows from the middle. The Output panel shows <code>120</code>.", "The last line drawn is 115 long. Then <code>:len</code> becomes 120, the question is false and the loop ends.",
                                    "Try changing 72 to 90, 60 or 144 for different spirals."]},
            "mistakes": [{"wrong": "MAKE \"len 5\nWHILE [:len > 150] [FD :len RT 90 MAKE \"len :len + 5]", "why": "5 is not more than 150, so the question is false at the start and nothing is drawn. WHILE goes on while the question is true.", "right": "MAKE \"len 5\nWHILE [:len < 150] [FD :len RT 90 MAKE \"len :len + 5]"},
                         {"wrong": "MAKE \"len 5\nWHILE [:len < 150] [FD :len RT 90 MAKE \"len :len - 5]", "why": ":len gets smaller, so it will always be less than 150. The loop never stops.", "right": "MAKE \"len 5\nWHILE [:len < 150] [FD :len RT 90 MAKE \"len :len + 5]"},
                         {"wrong": "MAKE \"len 5\nWHILE [:len < 150] [FD :len RT 90]\nMAKE \"len :len + 5", "why": "The line that changes :len is outside the square brackets, so it never runs inside the loop.", "right": "MAKE \"len 5\nWHILE [:len < 150] [FD :len RT 90 MAKE \"len :len + 5]"}],
            "practice": [
                {"level": "Easy", "title": "A smaller spiral", "task": "<p>Draw a square spiral that starts at 10, grows by 10 each line and stops when <code>:len</code> reaches 100.</p>",
                 "starter": ["MAKE \"len 10", "; WHILE loop"], "solution": ["MAKE \"len 10", "WHILE [:len < 100] [FD :len RT 90 MAKE \"len :len + 10]"],
                 "explain": pts("The lines are 10, 20, 30 and so on, up to 90.", "When <code>:len</code> is 100, the question is false and the spiral stops.")},
                {"level": "Medium", "title": "Stop at the top", "task": "<p>Draw a square spiral that starts at 10 and grows by 10, but stops when the turtle reaches <code>YCOR</code> 120 or more. Use a question about <code>YCOR</code>.</p>",
                 "starter": ["MAKE \"len 10", "; WHILE YCOR is less than 120"], "solution": ["MAKE \"len 10", "WHILE [YCOR < 120] [FD :len RT 90 MAKE \"len :len + 10]", "PRINT YCOR"],
                 "explain": pts("The loop does not know how many lines it will draw.", "It stops on the first line that takes the turtle to 120 or more.")},
                {"level": "Challenge", "title": "Find the bug", "task": "<p>This loop never stops: <code>MAKE \"n 1</code> then <code>WHILE [:n &lt;&gt; 10] [MAKE \"n :n + 2]</code>. Explain why, then fix it so it stops and prints <code>:n</code>.</p>",
                 "starter": ["MAKE \"n 1", "WHILE [:n <> 10] [MAKE \"n :n + 2]", "PRINT :n"],
                 "solution": ["MAKE \"n 1", "WHILE [:n < 10] [MAKE \"n :n + 2]", "PRINT :n"],
                 "explain": pts(":n goes 1, 3, 5, 7, 9, 11 ... It jumps over 10, so <code>:n &lt;&gt; 10</code> is always true.", "Use <code>&lt;</code> instead. The loop stops at 11, the first value that is not less than 10.")}]
        },
        {
            "id": "until-loops", "lesson": "until-loops", "title": "UNTIL and REPEAT ... UNTIL",
            "intro": "<p><code>UNTIL</code> keeps going <strong>until</strong> its question is true. It does the same job as <code>WHILE</code> with the question flipped. In Logo, <code>UNTIL</code> asks first. Cambridge pseudocode <code>REPEAT</code> ... <code>UNTIL</code> asks at the end, so its commands always run at least once: it is a <strong>post-condition loop</strong>.</p>",
            "terms": [{"term": "UNTIL", "say": "runs its commands again and again until its question is true."},
                      {"term": "A post-condition loop", "say": "asks its question after the commands, so it always runs at least once. Cambridge REPEAT ... UNTIL works this way, but Logo's UNTIL asks first."}],
            "steps": ["Decide when the loop should <em>stop</em>, and write that as the question: <code>XCOR &gt;= 0</code>.",
                      "Write <code>UNTIL</code>, the question in square brackets, then the commands: <code>UNTIL [XCOR &gt;= 0] [FD 25]</code>.",
                      "Use <code>&gt;=</code> or <code>&lt;=</code> rather than <code>=</code> when the value moves in jumps, so it cannot jump over the end.",
                      "To swap to <code>WHILE</code>, flip the question: <code>WHILE [XCOR &lt; 0] [FD 25]</code>."],
            "images": [img("logo2-until-home.svg", "The turtle walks right from x = -150, 25 at a time, until XCOR >= 0 is true at home."),
                       img("logo2-while-until-pair.svg", "UNTIL [XCOR >= 0] does the same job as WHILE [XCOR < 0]. Opposite signs: < and >=, > and <=, = and <>."),
                       img("logo2-pre-post.svg", "A pre-condition loop asks first and can run zero times. A post-condition loop asks at the end and always runs at least once.")],
            "example": {"title": "doubling until it is big", "intro": "<p>Start at 3 and keep doubling until the number is more than 100.</p>",
                        "code": ["MAKE \"n 3", "UNTIL [:n > 100] [MAKE \"n :n * 2 PRINT :n]"],
                        "explain": ["The Output panel shows 6, 12, 24, 48, 96 and 192.", "96 is not more than 100, so the loop runs once more and makes 192.",
                                    "The same loop with <code>WHILE</code> would be <code>WHILE [:n &lt;= 100]</code>."]},
            "mistakes": [{"wrong": "UNTIL [YCOR = 100] [FD 30]", "why": "The turtle goes up 30, 60, 90, 120 ... and jumps over 100, so the question is never true.", "right": "UNTIL [YCOR >= 100] [FD 30]"},
                         {"wrong": "UNTIL [YCOR < 100] [FD 30]", "why": "This stops at once, because the turtle starts at 0, which is less than 100. UNTIL needs the stopping question.", "right": "UNTIL [YCOR >= 100] [FD 30]"},
                         {"wrong": "UNTIL [:guess = 7] [MAKE \"guess READWORD]", "why": "Logo's UNTIL asks its question first, but :guess has not been made yet. Pseudocode REPEAT ... UNTIL would read a guess first, so it does not need this.", "right": "MAKE \"guess 0\nUNTIL [:guess = 7] [MAKE \"guess READWORD]"}],
            "practice": [
                {"level": "Easy", "title": "Walk to the top", "task": "<p>Move the turtle up 30 at a time <strong>until</strong> <code>YCOR</code> is 150 or more. Print <code>YCOR</code>. You should see <code>150</code>.</p>",
                 "starter": ["; One UNTIL line, then print YCOR"], "solution": ["UNTIL [YCOR >= 150] [FD 30]", "PRINT YCOR"],
                 "explain": pts("The turtle goes 30, 60, 90, 120 and 150.", "At 150 the question is true, so the loop stops.")},
                {"level": "Medium", "title": "Flip it", "task": "<p>Rewrite <code>WHILE [:n &lt; 50] [MAKE \"n :n + 7]</code> as an <code>UNTIL</code> loop. Start <code>:n</code> at 0 and print it at the end. You should see <code>56</code>.</p>",
                 "starter": ["MAKE \"n 0", "; UNTIL loop", "PRINT :n"], "solution": ["MAKE \"n 0", "UNTIL [:n >= 50] [MAKE \"n :n + 7]", "PRINT :n"],
                 "explain": pts("The opposite of <code>&lt;</code> is <code>&gt;=</code>.", ":n goes 7, 14 ... 49, 56. At 56 the question is true.")},
                {"level": "Challenge", "title": "Halve it", "task": "<p>Start <code>:n</code> at 200. Halve it <strong>until</strong> it is less than 10, printing each new value. You should see 100, 50, 25, 12.5 and 6.25.</p>",
                 "starter": ["MAKE \"n 200", "; UNTIL loop that halves :n and prints it"], "solution": ["MAKE \"n 200", "UNTIL [:n < 10] [MAKE \"n :n / 2 PRINT :n]"],
                 "explain": pts("Each pass divides <code>:n</code> by 2.", "12.5 is not less than 10, so it halves once more to 6.25 and stops.")}]
        },
        {
            "id": "for-loops", "lesson": "for-with-a-step", "title": "FOR Loops With a Step",
            "intro": "<p><code>FOR</code> is a count-controlled loop that gives you a <strong>loop variable</strong>. You give it a name, a start, an end and, if you like, a <strong>step</strong>. The step can be negative, to count down. In Cambridge pseudocode it is <code>FOR</code> ... <code>TO</code> ... <code>STEP</code>, ending with <code>NEXT</code>.</p>",
            "terms": [{"term": "FOR", "say": "counts a loop variable from a start to an end, running the commands once for each value."},
                      {"term": "A loop variable", "say": "is a variable that the loop changes each time round."},
                      {"term": "The step", "say": "is how much the loop variable changes each time round."}],
            "steps": ["Choose a name for the loop variable, such as <code>size</code>.",
                      "Write the start, the end and the step: <code>FOR [size 20 100 20]</code>.",
                      "Use <code>:size</code> inside the loop: <code>[REPEAT 4 [FD :size RT 90]]</code>.",
                      "To count down, start big, end small and use a negative step: <code>FOR [i 5 1 -1]</code>."],
            "images": [img("logo2-for-counter.svg", "FOR [i 1 5] [PRINT :i]: the name i, the start 1 and the end 5. :i is 1, 2, 3, 4 and 5."),
                       img("logo2-for-step.svg", "FOR [size 20 100 20] draws squares with sides of 20, 40, 60, 80 and 100."),
                       img("logo2-for-countdown.svg", "FOR [i 5 1 -1] counts 5, 4, 3, 2, 1, then Lift off!")],
            "example": {"title": "a row of growing squares", "intro": "<p>Each square is drawn, then the turtle moves along to the next spot.</p>",
                        "code": ["PU SETXY -150 0 PD", "FOR [s 10 50 10] [", "  REPEAT 4 [FD :s RT 90]", "  PU RT 90 FD :s + 10 LT 90 PD", "]"],
                        "explain": ["Five squares sit in a row, growing from 10 to 50.", "The gap move uses <code>:s + 10</code>, so the next square starts 10 after the end of this one.",
                                    "In pseudocode the first line is <code>FOR S ← 10 TO 50 STEP 10</code>."]},
            "mistakes": [{"wrong": "FOR [s 50 10 10] [REPEAT 4 [FD :s RT 90]]", "why": "You cannot count up from 50 to 10, so the loop runs zero times.", "right": "FOR [s 10 50 10] [REPEAT 4 [FD :s RT 90]]"},
                         {"wrong": "FOR [i 1 5] [PRINT i]", "why": "Inside the loop, use the variable's value with a colon: :i. Without the colon, Logo looks for a command called i.", "right": "FOR [i 1 5] [PRINT :i]"},
                         {"wrong": "FOR i 1 5 [PRINT :i]", "why": "The name, start, end and step go together in their own square brackets.", "right": "FOR [i 1 5] [PRINT :i]"}],
            "practice": [
                {"level": "Easy", "title": "Count in fives", "task": "<p>Print 5, 10, 15, 20 and 25 with one <code>FOR</code> loop.</p>",
                 "starter": ["; One FOR line"], "solution": ["FOR [n 5 25 5] [PRINT :n]"],
                 "explain": pts("The start is 5, the end is 25 and the step is 5.", "The end number is included.")},
                {"level": "Medium", "title": "Growing hexagons", "task": "<p>Draw hexagons from the same corner with sides of 15, 30, 45 and 60. Each hexagon is <code>REPEAT 6 [FD :size RT 60]</code>.</p>",
                 "starter": ["; FOR loop around a REPEAT 6"], "solution": ["FOR [size 15 60 15] [REPEAT 6 [FD :size RT 60]]"],
                 "explain": pts("The loop variable <code>:size</code> is 15, 30, 45 and 60.", "Each pass draws one hexagon with that size.")},
                {"level": "Challenge", "title": "A shrinking fan", "task": "<p>Draw lines from the middle at angles 0, 30, 60 ... up to 180. Each line is shorter than the last: make the length <code>150 - :a / 2</code>. Use <code>SETH</code>, <code>FD</code> and <code>BK</code>.</p>",
                 "starter": ["; FOR loop over the angle :a"], "solution": ["FOR [a 0 180 30] [SETH :a FD 150 - :a / 2 BK 150 - :a / 2]"],
                 "explain": pts("<code>:a</code> is 0, 30, 60, 90, 120, 150 and 180.", "The length goes 150, 135, 120 and so on, down to 60.")}]
        },
        {
            "id": "random-walks", "lesson": "random-walks", "title": "Random Numbers and Stopping Rules",
            "intro": "<p><code>RANDOM 6</code> gives a whole number from 0 to 5, picked by chance. A <strong>random walk</strong> moves and turns by chance, so nobody knows how many moves it will take. That makes it a job for a condition-controlled loop. A careful programmer adds a second <strong>stopping rule</strong>, so the loop is sure to end.</p>",
            "terms": [{"term": "A random number", "say": "is picked by chance, so you cannot know it before the program runs."},
                      {"term": "A random walk", "say": "is a path where each move is picked by chance."},
                      {"term": "A stopping rule", "say": "is a condition that ends a loop. A loop can have more than one."}],
            "steps": ["Pick the range you need. <code>RANDOM 4</code> gives 0 to 3. <code>1 + RANDOM 6</code> gives 1 to 6.",
                      "Write the move: <code>FD 10 RT 90 * RANDOM 4</code>.",
                      "Write the main stopping rule as a question, or as a function such as <code>OUTSIDE</code>.",
                      "Add a safety rule with <code>AND</code>, such as a step limit: <code>WHILE [:steps &lt; 200 AND NOT OUTSIDE]</code>."],
            "images": [img("logo2-random-dice.svg", "RANDOM 6 gives 0 to 5. 1 + RANDOM 6 gives 1 to 6, like a dice."),
                       img("logo2-random-walk.svg", "A random walk from the middle of a box. The loop stops when the turtle crosses the edge."),
                       img("logo2-two-rules.svg", "Two stopping rules: the turtle leaves the box (Escaped!), or it has taken 200 steps (Tired out).")],
            "example": {"title": "a random walk with a step limit", "intro": "<p>The walk stops when it leaves the box or after 300 steps.</p>",
                        "code": OUTSIDE + ["MAKE \"steps 0", "WHILE [:steps < 300 AND NOT OUTSIDE] [", "  SETPC 1 + RANDOM 6", "  FD 10 RT 90 * RANDOM 4", "  MAKE \"steps :steps + 1", "]", "PRINT SE [Steps:] :steps"],
                        "explain": ["Each step is drawn in a random colour, from colour 1 to colour 6.", "Run it a few times. The path and the number of steps change every time.",
                                    "If the Output panel shows 300, the walk was stopped by the step limit."]},
            "mistakes": [{"wrong": "MAKE \"dice RANDOM 6", "why": "RANDOM 6 gives 0 to 5, so the dice could show 0 and never 6.", "right": "MAKE \"dice 1 + RANDOM 6"},
                         {"wrong": "REPEAT 50 [FD 10 RT 90 * RANDOM 4]", "why": "A count-controlled loop cannot stop when the turtle leaves the box. Use a question.", "right": "UNTIL [OUTSIDE] [FD 10 RT 90 * RANDOM 4]"},
                         {"wrong": "WHILE [:steps < 200 OR NOT OUTSIDE] [ ... ]", "why": "With OR, the loop goes on if either part is true, so a turtle outside the box keeps walking for 200 steps. Both must be true to keep going.", "right": "WHILE [:steps < 200 AND NOT OUTSIDE] [ ... ]"}],
            "practice": [
                {"level": "Easy", "title": "Roll two dice", "task": "<p>Roll two dice and print each one, then print their total.</p>",
                 "starter": ["; Two MAKE lines, then three PRINT lines"], "solution": ["MAKE \"a 1 + RANDOM 6", "MAKE \"b 1 + RANDOM 6", "PRINT :a", "PRINT :b", "PRINT :a + :b"],
                 "explain": pts("Each dice gives 1 to 6.", "The total is from 2 to 12.")},
                {"level": "Medium", "title": "Roll until a six", "task": "<p>Keep rolling a dice until it shows 6. Print each roll, then print how many rolls it took.</p>",
                 "starter": ["MAKE \"roll 0", "MAKE \"rolls 0", "; UNTIL loop"],
                 "solution": ["MAKE \"roll 0", "MAKE \"rolls 0", "UNTIL [:roll = 6] [MAKE \"roll 1 + RANDOM 6 MAKE \"rolls :rolls + 1 PRINT :roll]", "PRINT SE [Rolls:] :rolls"],
                 "explain": pts("Here <code>=</code> is safe, because every roll is a whole number from 1 to 6, so 6 cannot be jumped over.", "Starting <code>:roll</code> at 0 makes sure the loop runs at least once.")},
                {"level": "Challenge", "title": "Escaped or tired?", "task": "<p>Use the <code>OUTSIDE</code> function and two stopping rules: leave the box, or take 100 steps. Print <code>Escaped!</code> or <code>Tired out</code>.</p>",
                 "starter": OUTSIDE + ["MAKE \"steps 0", "; WHILE loop with two rules", "; IFELSE to print which rule stopped it"],
                 "solution": OUTSIDE + ["MAKE \"steps 0", "WHILE [:steps < 100 AND NOT OUTSIDE] [FD 10 RT 90 * RANDOM 4 MAKE \"steps :steps + 1]", "IFELSE OUTSIDE [PRINT [Escaped!]] [PRINT [Tired out]]"],
                 "explain": pts("The loop keeps going only while both rules are still false.", "After the loop, <code>OUTSIDE</code> tells you which rule ended it.")}]
        },
        {
            "id": "readword-input", "lesson": "readword-input", "title": "READWORD Input and Validation",
            "intro": "<p><code>READWORD</code> waits for the user to type an answer and press Enter, then gives the answer back. Data the user gives a program is <strong>input</strong>. Because users make mistakes, a good program checks its input before using it. That is <strong>validation</strong>. A validation loop keeps asking until the answer is sensible.</p>",
            "terms": [{"term": "Input", "say": "is data that the user gives a program while it runs."},
                      {"term": "READWORD", "say": "waits for a typed answer and gives it back. In pseudocode it is INPUT."},
                      {"term": "Validation", "say": "checks that an input is sensible before the program uses it."},
                      {"term": "A range check", "say": "is validation that a number is between a lowest and a highest value."}],
            "steps": ["Print a clear question, so the user knows what to type.",
                      "Read and store the answer: <code>MAKE \"size READWORD</code>.",
                      "Write the question that is true when the answer is <em>not</em> allowed: <code>:size &lt; 10 OR :size &gt; 150</code>.",
                      "While it is true, print a message and read again inside the loop. After the loop, the answer is safe to use."],
            "images": [img("logo2-readword-flow.svg", "READWORD in four steps: ask, wait for typing, store the answer in :name, then use it."),
                       img("logo2-input-size.svg", "The same code draws a small square when the user types 40 and a big square when the user types 120."),
                       img("logo2-validation-loop.svg", "A validation loop: read the size, then while it is out of range, print a message and read it again. Then draw.")],
            "example": {"title": "a validated polygon", "intro": "<p>Run it and type 2 first. A shape needs at least 3 sides, so the program asks again. Then type 6.</p>",
                        "code": ["PRINT [How many sides? (3 to 12)]", "MAKE \"sides READWORD", "WHILE [:sides < 3 OR :sides > 12] [", "  PRINT [Please type 3 to 12]", "  MAKE \"sides READWORD", "]", "REPEAT :sides [FD 50 RT 360 / :sides]"],
                        "explain": ["When you type 2, the Output panel shows <code>Please type 3 to 12</code>.", "When you type 6, the loop ends and a hexagon is drawn.",
                                    "In pseudocode, each <code>MAKE \"sides READWORD</code> is <code>INPUT Sides</code>."]},
            "mistakes": [{"wrong": "MAKE \"size READWORD\nWHILE [:size > 150] [PRINT [Too big]]", "why": "The loop never reads a new answer, so :size never changes. It is an infinite loop.", "right": "MAKE \"size READWORD\nWHILE [:size > 150] [PRINT [Too big] MAKE \"size READWORD]"},
                         {"wrong": "WHILE [:size > 150] [MAKE \"size READWORD]", "why": ":size has not been read yet when the question is first asked. Read once before the loop.", "right": "MAKE \"size READWORD\nWHILE [:size > 150] [MAKE \"size READWORD]"},
                         {"wrong": "WHILE [:size < 10 AND :size > 150] [ ... ]", "why": "No number is both less than 10 and more than 150, so this never catches a bad answer. Use OR.", "right": "WHILE [:size < 10 OR :size > 150] [ ... ]"}],
            "practice": [
                {"level": "Easy", "title": "Favourite colour", "task": "<p>Ask <code>What is your favourite colour?</code>, read the answer, and print <code>I like</code> followed by the colour. Type <code>blue</code> when you run it.</p>",
                 "starter": ["; Ask, read, print"], "solution": ["PRINT [What is your favourite colour?]", "MAKE \"colour READWORD", "PRINT SE [I like] :colour"],
                 "explain": pts("<code>SE</code> joins the words into one sentence.", "Typing blue shows <code>I like blue</code>.")},
                {"level": "Medium", "title": "Draw in their colour", "task": "<p>Ask for a pen colour (for example red or green), read it, set the pen to it with <code>SETPC</code>, and draw a circle with <code>REPEAT 36 [FD 10 RT 10]</code>.</p>",
                 "starter": ["; Ask, read, SETPC, draw"], "solution": ["PRINT [Which colour?]", "MAKE \"pen READWORD", "SETPC :pen", "REPEAT 36 [FD 10 RT 10]"],
                 "explain": pts("The typed word is used as the colour name.", "If you type a word that is not a colour, Logo shows a mistake. Validation could catch that.")},
                {"level": "Challenge", "title": "A score from 0 to 100", "task": "<p>Ask for a test score. Keep asking until it is from 0 to 100. Then print <code>Pass</code> if it is 50 or more, or <code>Try again next time</code> if not.</p>",
                 "starter": ["; Ask and read the score", "; Validation loop", "; IFELSE"],
                 "solution": ["PRINT [Type your score (0 to 100)]", "MAKE \"score READWORD", "WHILE [:score < 0 OR :score > 100] [PRINT [Please type 0 to 100] MAKE \"score READWORD]", "IFELSE :score >= 50 [PRINT [Pass]] [PRINT [Try again next time]]"],
                 "explain": pts("The range check uses <code>OR</code>: too low or too high.", "After the loop, the score is safe to test with <code>IFELSE</code>.")}]
        },
    ],
}

(ROOT / "notes-4.json").write_text(json.dumps(notes, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print("wrote notes-4.json:", len(notes["concepts"]), "concepts")
