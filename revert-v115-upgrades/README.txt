REVERT: v115 - quality upgrade, batch 1 (bleed-a-radiator, check-car-engine-oil-level, clean-oven)

Standard used: claude/fixwise-guide-quality-standard.md (knife-sharpening level): one action per step, plain words, what you should see,
diagrams for every step that needs one (several angles and close-ups where useful), fuller safety and troubleshooting.

What changed
 1. guides.csv - three rows rewritten:
      bleed-a-radiator           8 -> 11 steps, 2 -> 7 step diagrams (+ new main diagram), safety, 7 troubleshooting items, tools
      check-car-engine-oil-level 9 -> 14 steps, 5 -> 13 step diagrams (steps 1,2,4,5,6 and 10b,11,12 are new; old step4-8 renamed to step7-10 and 13), 1 new troubleshooting item
      clean-oven                 9 -> 14 steps, 3 -> 7 step diagrams (new main, 3, 6, 7, 7b, 8, 10, 11), safety box 2 -> 6 points, 3 new troubleshooting items, 2 new tools
 2. images/ - new or redrawn SVGs for the three guides.
 3. scripts/make_radiator_diagrams.py, make_oil_diagrams.py, make_oven_diagrams.py (+ radiator_alts.json, oil_alts.json, oven_alts.json) draw the new diagrams.
    (The older oil diagrams had no script; they were renamed by hand.)

To go back to v114:
 - copy guides.csv from this folder over the site's guides.csv.
 - images: copy oil-images/ and oven-images/ contents back into images/ (they hold the old oil and oven files);
   copy bleed-a-radiator*.svg from this folder into images/. Then delete the new files that did not exist in v114:
     images/check-car-engine-oil-level-step{1,2,10b,11,12,13}.svg   images/clean-oven-step{6,7b,8,10}.svg   images/bleed-a-radiator-step{2,4,7,8,11}.svg
     (and restore step numbers: oil step7-10 back to step4-7 is automatic because the old files are copied back over)
 - run: python3 -I check.py  then  python3 -I generate.py
