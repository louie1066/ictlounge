Revert: practical unit overview pages and click colour (css v313, v314)
Backed up: css/styles.css.bak, generate.py.bak
Restore: cp revert-practical-overviews-and-click-colour/css/styles.css.bak css/styles.css
         cp revert-practical-overviews-and-click-colour/generate.py.bak generate.py
         git rm the new files listed below (or delete them), then python3 generate.py
New files: content/units/{file-management,images,layout,styles,proofing,graphs-and-charts,document-production,data-manipulation,presentations,data-analysis,website-authoring}.html
           content/units/<same names>-syllabus.html (syllabus requirements, transcribed from the 0417 PDF and checked against its text),
           images/units/<same names>-overview.svg and <same names>-syllabus-extract.png,
           scripts/make_practical_overviews.py, scripts/make_syllabus_extracts.py
           content/units/images.json (11 entries added)
Changed: generate.py (topic_targets, overview_targets, unit_neighbours, unit_page, unit_card, quick_links: a unit with an overview page and no lessons still gets its page; UNIT_SHORT, UNIT_EMPTY added)
         css/styles.css v313 (phones and tablets: pressed, hover and focus states and the current course-menu row use --accent-cyan, not orange) and v314 (.unit-empty)
