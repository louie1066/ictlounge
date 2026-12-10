# Unit tests (multiple choice)

One file per unit: `content/tests/<unit>.json`. `generate.py` builds it as `lessons/<unit>-test.html` and lists it after the last lesson of the unit, in the Previous / Next buttons, the "In this unit" box, the unit overview, the course page, the site map and search. `js/quiz.js` marks the test in the browser.

```json
{
  "unit": "storage-devices",
  "questions": [
    {"q": "Question text", "correct": "Right answer", "wrong": ["Wrong 1", "Wrong 2", "Wrong 3"],
     "explain": "Why the answer is right.", "lesson": "lesson-id"},
    {"tf": true, "q": "A true or false statement.", "explain": "Why.", "lesson": "lesson-id"}
  ]
}
```

Rules (the build stops if they are broken):

- Up to 25 questions.
- A four-option question has `correct` and exactly three different `wrong` answers. The options are shuffled at build time with a fixed seed, so the order stays the same on every build.
- A True / False question has `"tf": true` or `"tf": false` instead.
- Every question needs `explain` and a `lesson` id from the same unit. The feedback links to that lesson.

Writing guidance:

- Take every correct answer from the lesson text, not from outside sources.
- Keep the correct answer about the same length as the wrong ones, so the length does not give it away.
- Make wrong answers believable, for example a related term from the same unit.
