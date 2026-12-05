Revert: observation disadvantages and "hard copy" spelling

What changed
- Analysis lesson: observation table now has three disadvantages (added: can take a long time; only what happens during the observation is seen, so rare problems may be missed). The advantage "Not expensive to carry out" now spans the last two rows.
- "hard-copies" (noun) changed to "hard copies" in Development (two places) and Output Devices 2 (one place). Adjective uses such as "hard-copy documents" are unchanged.
- lessons.json: Development keyword "hard-copy" changed to "hard copy".

Files backed up here (versions from before this change)
- stage-1-systems-analysis.html.bak -> content/lessons/body/stage-1-systems-analysis.html
- stage-3a-development.html.bak -> content/lessons/body/stage-3a-development.html
- output-devices-2.html.bak -> content/lessons/body/output-devices-2.html
- lessons.json.bak -> content/lessons/lessons.json

Restore commands (run from the repo root)
  cp revert-observation-hard-copy/stage-1-systems-analysis.html.bak content/lessons/body/stage-1-systems-analysis.html
  cp revert-observation-hard-copy/stage-3a-development.html.bak content/lessons/body/stage-3a-development.html
  cp revert-observation-hard-copy/output-devices-2.html.bak content/lessons/body/output-devices-2.html
  cp revert-observation-hard-copy/lessons.json.bak content/lessons/lessons.json
  python3 generate.py && python3 check.py

Alternative: git revert <commit> of this commit.
