# Theory questions

One file per set: `content/theory-questions/set-<n>.json`, with its drawings in `content/theory-questions/set-<n>/<name>.html`. `generate.py` builds four pages in `lessons/` for each set (multiple choice and exam style, each with a solved page) and adds them to the "Theory Questions" card on the course page, the menus, the site map and search. The questions are original: never mention a year or a past paper.

```json
{
  "course_key": "igcse-ict", "set": 1,
  "keywords": {"State": "Give a short answer. No explanation is needed."},
  "multiple_choice": {"scenes": {"name": ["paragraph HTML"]}, "questions": []},
  "exam_style": {"questions": [
    {"no": "1", "context": "<p>HTML, optional</p>", "show": ["drawing-name"],
     "parts": [
       {"no": "(a)", "word": "State", "q": "State two ...", "marks": 2,
        "points": ["marking point", "marking point", "another accepted point"],
        "asks": "What the key word asks for here and how much to write.",
        "model": [["A sentence that earns a mark.", 1], ["Another.", 1], ["A linking sentence.", 0]],
        "why": "Why it earns the marks.", "mistake": "A common mistake.", "lesson": "lesson-id or unit:<unit>"}
     ]}
  ]}
}
```

- Multiple choice: 40 questions, in the same format as `content/past-papers/README.md` (`no`, `q`, `correct`, `wrong`, `explain`, `lesson`, or `rows`/`columns`, or `items`/`pick`, or `tf`; optional `scene`, `show`, `marks`). `no` is text.
- Exam style: the marks must add up to 80. `word` must be in `keywords` and appear in `q` as a whole word (any case); every key word listed must be used. `points` needs at least as many as `marks`. The marks in `model` must add up to `marks`. Part `no` is `""` for a question with one part.
- `q`, `points`, `asks`, `model`, `why`, `mistake` and the key words are plain text. `context`, `scenes` and drawings are HTML (no `id` in a drawing).
- Question text must not repeat within a test.

Run `python3 generate.py`, then `python3 check.py`. The build stops and names the question if something is wrong.
