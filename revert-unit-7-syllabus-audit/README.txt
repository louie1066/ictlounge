Revert: Unit 7 (Systems Life Cycle) syllabus audit and wording fixes

What changed
- Analysis: new "System specification" section (identify and justify hardware and software); wording fixes.
- Design: new sections "Designing file structures", "Designing data capture forms" and "Designing output formats" (screen and report layouts); character check and check digit added to the validation table; new diagrams design-data-capture-form.svg and design-report-layout.svg; wording fixes (data type check, double entry).
- Development: wording fixes (house-building analogy, design provides plans, user interface).
- Testing: new "Why is testing needed?" and "Test strategies" sections; live data bullet; wording fixes.
- Implementation: new "Choosing a method of implementation" table; wording fixes.
- Documentation: missing technical and user documentation components added; wording fixes.
- Evaluation: users' responses to test results; "efficient"; wording fixes.
- Lesson 1: "Development and testing" capitalisation; the comedy.com link paragraph removed.
- lessons.json: summaries and keywords updated for stages 1, 2, 3b, 4 and 5.

Files backed up here (versions from before this change)
- <name>.html.bak -> content/lessons/body/<name>.html for: what-is-the-systems-life-cycle, stage-1-systems-analysis, stage-2-design, stage-3a-development, stage-3b-testing, stage-4-implementation, stage-5-documentation, stage-6-evaluation
- lessons.json.bak -> content/lessons/lessons.json

Restore commands (run from the repo root)
  for f in what-is-the-systems-life-cycle stage-1-systems-analysis stage-2-design stage-3a-development stage-3b-testing stage-4-implementation stage-5-documentation stage-6-evaluation; do cp revert-unit-7-syllabus-audit/$f.html.bak content/lessons/body/$f.html; done
  cp revert-unit-7-syllabus-audit/lessons.json.bak content/lessons/lessons.json
  rm content/lessons/images/design-data-capture-form.svg content/lessons/images/design-report-layout.svg
  python3 generate.py && python3 check.py

Alternative: git revert <commit> of the unit 7 commit.
