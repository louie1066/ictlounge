Revert: Unit 5 (Effects of Using ICT) syllabus audit and wording fixes

What changed
- Transport lesson: new "Impacts of autonomous vehicles" table; new "Security of data in vehicles" section with a new diagram (content/lessons/images/transport-connected-vehicle-data.svg); small wording fixes.
- Health lesson: new "Causes of headaches and prevention methods" table; wording and accuracy fixes; back and eye tables regrouped so each cause sits beside its own prevention.
- Home lesson: grammar and wording fixes; "smart fridges" and "smart ovens" wording; obesity sentence now attributed to WHO figures.
- Unit overview: lead paragraph now covers transport and health.

Files backed up here (original versions from before this change)
- effects-of-ict-in-the-home.html.bak -> content/lessons/body/effects-of-ict-in-the-home.html
- effects-of-ict-on-transport.html.bak -> content/lessons/body/effects-of-ict-on-transport.html
- effects-of-ict-on-health.html.bak -> content/lessons/body/effects-of-ict-on-health.html
- effects-of-using-ict.html.bak -> content/units/effects-of-using-ict.html

Restore commands (run from the repo root)
  cp revert-unit-5-syllabus-audit/effects-of-ict-in-the-home.html.bak content/lessons/body/effects-of-ict-in-the-home.html
  cp revert-unit-5-syllabus-audit/effects-of-ict-on-transport.html.bak content/lessons/body/effects-of-ict-on-transport.html
  cp revert-unit-5-syllabus-audit/effects-of-ict-on-health.html.bak content/lessons/body/effects-of-ict-on-health.html
  cp revert-unit-5-syllabus-audit/effects-of-using-ict.html.bak content/units/effects-of-using-ict.html
  rm content/lessons/images/transport-connected-vehicle-data.svg
  python3 generate.py && python3 check.py

Alternative: git revert <commit> of the unit 5 commit.
