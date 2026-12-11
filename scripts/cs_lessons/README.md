# IGCSE CS lesson tools

Each CS lesson keeps its activity questions in one Python data file (`<lesson>_data.py`). The same data builds:

- the in-page activities: `python3 scripts/cs_lessons/build_activities.py binary_and_denary_data content/lessons/body/binary-and-denary.html`
  (rewrites the blocks between `<!-- activity:ID -->` and `<!-- /activity:ID -->` in the lesson body; `js/activity.js` marks them)
- the Word worksheet and answer key: export the data to JSON, then `node scripts/cs_lessons/worksheet.js data.json OUTDIR "Lesson Title"`

To change a question, edit the data file and run both again, so the web page, worksheet and answer key stay the same.
`<lesson>_svgs.py OUTDIR` redraws that lesson's SVG diagrams.
