"""Builds content/basic-course/notes-5.json (Section 5 notes: Move and Fire). Run: python3 scripts/make_basic_notes5.py
Cards and Remember points match make_basic_section5.py. Keys o, p and space match star-rescue.bas."""
import json
from make_basic_section1 import BC
import make_basic_section5   # noqa: F401  (adds its alt text to ALT)
from make_basic_notes1 import im

NOTES = {
 "title": "Section 5 Notes: Move and Fire",
 "summary": "Detailed notes for Section 5 of Code Like It's 1982: INKEY$, rubbing out a picture, AND and OR, and one laser that moves up the screen.",
 "concepts": [
  {"id": "inkey-notes", "lesson": "press-a-key", "title": "Reading the keys with INKEY$",
   "intro": "<p><code>INKEY$</code> looks at the keyboard at this moment. It never waits. If no key is pressed, it gives empty text.</p>",
   "terms": [{"term": "INKEY$", "say": "Reads the key being pressed at this moment, without waiting. If no key is pressed, it gives empty text."}],
   "steps": ["Write <code>IF INKEY$=\"o\" THEN ...</code> with the key in quote marks.", "Keep the loop going with <code>GO TO</code>, so the keys are read again on every turn.", "Press Stop to end a loop that never ends by itself."],
   "images": [im("inkey-or-input"), im("keys-o-and-p")],
   "example": {"title": "Move with two keys", "intro": "<p>Each <code>IF</code> checks one key. The star moves when that key is held.</p>",
               "code": ["10 LET x=15", '20 PRINT AT 20,x;"*"', '30 IF INKEY$="o" THEN LET x=x-1', '40 IF INKEY$="p" THEN LET x=x+1', "50 PAUSE 3", "60 GO TO 20"]},
   "mistakes": [{"wrong": '10 IF INKEY$=o THEN LET x=x-1', "why": "The key must be in quote marks, because INKEY$ gives text.", "right": '10 IF INKEY$="o" THEN LET x=x-1'}],
   "practice": [{"level": "Easy", "title": "Fire key", "task": "<p>Add line 30. It prints <code>X</code> while the space bar is held. Line 50 keeps the loop going, so press Stop to end it.</p>",
                 "starter": ["10 CLS", '20 PRINT "READY"', "40 PAUSE 3", "50 GO TO 30"], "solution": ["10 CLS", '20 PRINT "READY"', '30 IF INKEY$=" " THEN PRINT "X"', "40 PAUSE 3", "50 GO TO 30"],
                 "explain": "The space bar is written as \" \" in quote marks, with a space between them."},
                {"level": "Medium", "title": "Spot the bug: the key that does nothing", "task": "<p>Hold down the <strong>p</strong> key. The star should move right, but nothing happens. Fix one line.</p>",
                 "starter": ["10 LET x=5", '20 PRINT AT 10,x;"*"', '30 IF INKEY$="P" THEN LET x=x+1', "40 PAUSE 3", "50 GO TO 20"],
                 "solution": ["10 LET x=5", '20 PRINT AT 10,x;"*"', '30 IF INKEY$="p" THEN LET x=x+1', "40 PAUSE 3", "50 GO TO 20"],
                 "explain": "A small p and a capital P are different. When you press the key without Shift, INKEY$ gives a small p."}],
   "remember": ["INKEY$ reads the keyboard without waiting for a key.", "A key you hold is read again on every turn of the loop."]},

  {"id": "rub-out-notes", "lesson": "move-without-a-trail", "title": "Rubbing out the old ship",
   "intro": "<p>A picture stays on the screen until something covers it. To move it, print spaces over the old place first, then draw it in the new place.</p>",
   "terms": [{"term": "Rub out", "say": "Print spaces over an old picture, so that it disappears before you draw it in a new place."}],
   "steps": ["Save the position in a variable before the key is read: <code>LET old=x</code>.", "Print spaces over <code>old</code>.", "Draw the picture at <code>x</code>."],
   "images": [im("rub-out-one-star")],
   "example": {"title": "The old place", "intro": "<p>The space covers the old star. The star is then drawn at its new place.</p>",
               "code": ["10 LET x=15", "20 LET old=x", '30 IF INKEY$="p" THEN LET x=x+1', '40 PRINT AT 20,old;" "', '50 PRINT AT 20,x;"*"', "60 PAUSE 3", "70 GO TO 20"]},
   "mistakes": [{"wrong": "10 LET x=0\n20 LET old=x\n30 LET x=x+1\n40 PRINT AT 10,x;\" \"", "why": "This rubs out the new place, not the old one. The ship disappears.", "right": "10 LET x=0\n20 LET old=x\n30 LET x=x+1\n40 PRINT AT 10,old;\" \""}],
   "practice": [{"level": "Easy", "title": "Move the star", "task": "<p>The star is at column 0 and moves to column 1. Rub out the old star before you draw it at column 1.</p>",
                 "starter": ["10 LET x=0", '20 PRINT AT 10,x;"*"', "30 LET x=x+1", '40 PRINT AT 10,x;"*"'],
                 "solution": ["10 LET x=0", '20 PRINT AT 10,x;"*"', "25 LET old=x", "30 LET x=x+1", '35 PRINT AT 10,old;" "', '40 PRINT AT 10,x;"*"'],
                 "explain": "The old place is saved first. Then the old star is rubbed out, and the star is drawn at the new place."},
                {"level": "Medium", "title": "Spot the bug: the wrong row", "task": "<p>Hold down <strong>p</strong>. The star leaves a trail, but there is a line that rubs it out. Why does it not work? Fix one line.</p>",
                 "starter": ["10 LET x=5", "20 LET old=x", '30 IF INKEY$="p" THEN LET x=x+1', '40 PRINT AT 11,old;" "', '50 PRINT AT 10,x;"*"', "60 PAUSE 3", "70 GO TO 20"],
                 "solution": ["10 LET x=5", "20 LET old=x", '30 IF INKEY$="p" THEN LET x=x+1', '40 PRINT AT 10,old;" "', '50 PRINT AT 10,x;"*"', "60 PAUSE 3", "70 GO TO 20"],
                 "explain": "The star is in row 10, but line 40 printed the space in row 11. Use the same row to draw and to rub out."}],
   "remember": ["Print spaces over the old picture before you draw it in a new place.", "Save the old position before you change x."]},

  {"id": "and-or-notes", "lesson": "stay-on-the-screen", "title": "AND and OR",
   "intro": "<p><code>AND</code> needs both conditions to be true. <code>OR</code> needs only one.</p>",
   "terms": [{"term": "AND", "say": "Joins two conditions. Both must be true."}, {"term": "OR", "say": "Joins two conditions. One true condition is enough."}],
   "steps": ["Use AND for a range: <code>IF x>0 AND x<30 THEN ...</code>.", "Use OR for outside a range: <code>IF x<0 OR x>30 THEN ...</code>.", "Put the check after the move, and put the ship back at <code>old</code>."],
   "images": [im("both-or-either"), im("back-to-old")],
   "example": {"title": "Inside and outside", "intro": "<p>x is 31 here, so the second test is true and OR prints OUT.</p>",
               "code": ["10 LET x=31", '20 IF x>0 AND x<30 THEN PRINT "IN"', '30 IF x<0 OR x>30 THEN PRINT "OUT"']},
   "mistakes": [{"wrong": "10 LET x=31\n20 IF x<0 AND x>30 THEN PRINT 1", "why": "No number is below 0 and above 30 at the same time, so this test is never true.", "right": "10 LET x=31\n20 IF x<0 OR x>30 THEN PRINT 1"}],
   "practice": [{"level": "Easy", "title": "Top half of the screen", "task": "<p>Print 1 when the row <code>r</code> is 0 to 10, otherwise print 2.</p>",
                 "starter": ["10 LET r=7", "20 CLS"], "solution": ["10 LET r=7", "20 CLS", '30 IF r>=0 AND r<=10 THEN PRINT 1', '40 IF r>10 THEN PRINT 2'],
                 "explain": "AND checks both ends of the range. The second line covers the rest."},
                {"level": "Medium", "title": "Spot the bug: the star that cannot move", "task": "<p>Hold down <strong>p</strong>. The star does not move at all. Line 40 should stop it only at the <strong>edges</strong>. Fix line 40.</p>",
                 "starter": ["10 LET x=5", "20 LET old=x", '30 IF INKEY$="p" THEN LET x=x+1', "40 IF x>0 OR x<30 THEN LET x=old", '50 PRINT AT 10,old;" "', '60 PRINT AT 10,x;"*"', "70 PAUSE 3", "80 GO TO 20"],
                 "solution": ["10 LET x=5", "20 LET old=x", '30 IF INKEY$="p" THEN LET x=x+1', "40 IF x<0 OR x>30 THEN LET x=old", '50 PRINT AT 10,old;" "', '60 PRINT AT 10,x;"*"', "70 PAUSE 3", "80 GO TO 20"],
                 "explain": "Every number is more than 0 or less than 30, so the old test was always true. The star was always put back."}],
   "remember": ["AND needs both conditions to be true.", "OR needs only one."]},

  {"id": "laser-notes", "lesson": "fire-one-laser", "title": "One laser",
   "intro": "<p>The laser is one variable, <code>l</code>. The value 0 means there is no laser. Space starts a laser only when none is on the screen.</p>",
   "terms": [],
   "steps": ["Start with <code>LET l=0</code>.", "Fire with <code>IF INKEY$=\" \" AND l=0 THEN LET l=18</code>.", "Each turn, rub out the laser, move it up two rows, and draw it again."],
   "images": [im("laser-goes-up"), im("one-laser-loop")],
   "example": {"title": "A laser going up", "intro": "<p>This short loop shows the same idea. FOR moves the laser, so no key is needed.</p>",
               "code": ["10 FOR l=18 TO 2 STEP -2", '20 PRINT AT l,15;"|"', "30 PAUSE 5", '40 PRINT AT l,15;" "', "50 NEXT l"]},
   "mistakes": [{"wrong": '10 LET l=0\n20 IF INKEY$=" " THEN LET l=18', "why": "Holding space would start the laser again on every turn, even while one is flying.", "right": '10 LET l=0\n20 IF INKEY$=" " AND l=0 THEN LET l=18'}],
   "practice": [{"level": "Easy", "title": "Laser speed", "task": "<p>Make the laser move up one row, not two. Change one number.</p>",
                 "starter": ["10 LET l=18", '20 PRINT AT l,15;"|"', "30 LET l=l-2", '40 PRINT AT l,15;"|"'],
                 "solution": ["10 LET l=18", '20 PRINT AT l,15;"|"', "30 LET l=l-1", '40 PRINT AT l,15;"|"'],
                 "explain": "Change the 2 in line 30 to 1. Each step now moves the laser up one row."},
                {"level": "Medium", "title": "Spot the bug: a line of lasers", "task": "<p>The laser should fly up and disappear, but it leaves a line of lasers. Two lines are in the wrong order. Swap them.</p>",
                 "starter": ["10 LET l=18", '20 PRINT AT l,15;"|"', "30 PAUSE 5", "40 LET l=l-2", '50 PRINT AT l,15;" "', "60 IF l>0 THEN GO TO 20", '70 PRINT AT 0,0;"Done"'],
                 "solution": ["10 LET l=18", '20 PRINT AT l,15;"|"', "30 PAUSE 5", '40 PRINT AT l,15;" "', "50 LET l=l-2", "60 IF l>0 THEN GO TO 20", '70 PRINT AT 0,0;"Done"'],
                 "explain": "Rub out the laser first, while l is still its old row. Then change l."}],
   "remember": ["The laser is one variable, and 0 means there is no laser.", "Space fires only when no laser is on the screen."]},
 ]
}

EXPLAIN = {
    "inkey-notes": ["Line 30 moves left only while o is held.", "Line 40 moves right only while p is held.", "Line 50 waits a moment, so the star does not move too fast.", "Line 60 sends the program back, so the keys are read again."],
    "rub-out-notes": ["Line 20 saves where the star is now.", "Line 40 covers the old place with a space.", "Line 50 draws the star at its new place."],
    "and-or-notes": ["Line 20 is false, because 31 is not below 30.", "Line 30 is true, because 31 is more than 30, so OR prints OUT."],
    "laser-notes": ["Line 20 draws the laser at its row.", "Line 40 rubs it out before the next row.", "The loop stops after the laser reaches row 2."],
}
for c in NOTES["concepts"]:
    c["example"]["explain"] = EXPLAIN[c["id"]]

if __name__ == "__main__":
    (BC / "notes-5.json").write_text(json.dumps(NOTES, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print("notes-5.json:", len(NOTES["concepts"]), "concepts")
