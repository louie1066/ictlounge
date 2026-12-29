# Past paper practice

One file per paper: `content/past-papers/<year>-paper-<n>.json`. `generate.py` builds it as `lessons/<course>-<year>-paper-<n>-test.html`, plus a solved page (`...-solved.html`, every answer shown, in the same order as the last test taken in that browser, linked from the end of the test), and adds both links to the "Past Paper Practice" card on the course page, the "Past papers" box, the site map and search. The newest year is listed first. `js/quiz.js` marks it.

## Add a paper

1. Copy `2016-paper-1.json`, rename it, and change `title`, `year`, `paper` and `source`. When a year has more than one Paper 1, name the file `2024-paper-1-version-2.json` and add `"version": 2`, so that the page titles differ.
2. Replace the `scenes` and `questions`. Keep the order of the paper.
3. Put each drawing in `content/past-papers/<year>-paper-<n>/<name>.html` and list its name in `show` for every question that needs it. The `.pp-` classes at the end of `css/styles.css` (table, form, code, spreadsheet with a chart, spreadsheet, before and after) can be used again. Do not use `id` in a drawing, because it can appear more than once on the page.
4. Run `python3 generate.py`, then `python3 check.py`. The build stops and names the question if something is missing.

## Questions

```json
{"no": "5", "q": "Question?", "correct": "Right answer", "wrong": ["1", "2", "3"], "explain": "Why.", "lesson": "threats-to-data"}
{"no": "3", "q": "Tick ...", "columns": ["True", "False"], "rows": [["Statement", 0], ["Statement", 1]], "explain": "Why.", "lesson": "computer-types"}
{"no": "5", "q": "Match ...", "columns": ["Health", "Safety"], "rows": [["Issue", 1], ["Issue", 0]], "marks": 2, "explain": "Why.", "lesson": "physical-safety-issues"}
{"no": "4", "q": "Tick two ...", "items": ["Mouse", "Speaker", "Keyboard"], "pick": ["Mouse", "Keyboard"], "explain": "Why.", "lesson": "manual-input-devices"}
{"no": "6", "q": "A statement.", "tf": true, "explain": "Why.", "lesson": "computer-types"}
```

- `no`: the number in the paper. Entries with the same number are labelled "Point 1 of 3" and so on.
- `rows`: the number is the right column (0 = first, 1 = second, 2 = third). A tick table is worth 2 marks: all rows right = 2, at least half = 1. Set `marks` to the number of rows to give 1 mark for each right row, as the mark scheme sometimes does.
- `items` and `pick`: one column of tick boxes, for "tick three" or "tick four". `pick` holds the right items, worth 1 mark each. Nobody can tick more boxes than that.
- `lesson`: the id of a published lesson, or `unit:<unit>` for a unit page when there is no lesson yet.
- `scene` (optional): the name of a scenario in `scenes`, shown in full the first time and folded after that. Its text is HTML.
- `show` (optional): the drawings above the answers. Captions and `aria-label` text must not give away an answer.
- The correct answer comes from the mark scheme. A wrong answer must not be another accepted answer.
