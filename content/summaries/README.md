# Unit summaries

One file per unit: `content/summaries/<unit>.json`. `generate.py` builds it as `lessons/<unit>-summary.html` and lists it after the last lesson of the unit, just above the unit test (menus, Previous / Next buttons, unit overview, course page, site map and search).

```json
{
  "unit": "types-of-computers",
  "sections": [
    {"heading": "Computer systems", "points": ["<strong>Lead-in</strong>: text", "..."]}
  ],
  "keywords": [["Key word", "Very short meaning."]]
}
```

- One section per lesson topic, in lesson order. Points are HTML, so lead-ins can be bold (colon after the bold lead-in).
- The key words table is sorted A to Z at build time. A key word may not appear twice.
- Take every point from the lesson text, and check the key words against the syllabus section for the unit (`content/units/<unit>-syllabus.html`) and the `keywords` in `content/lessons/lessons.json`.
- The page has no "End of the topic" block and no key words box; the table is the key words section.
