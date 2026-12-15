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
- Take every point from the lesson text.
- Key words: only terms that the syllabus section for the unit names (`content/units/<unit>-syllabus.html`). Leave out related words from the lessons that the syllabus does not name. Variants of a syllabus term go in brackets after it, for example "Pointing device" covers mouse, touchpad and trackball in its meaning.
- The page has no "End of the topic" block and no key words box; the table is the key words section.
