Revert v156 (cycle-a-new-aquarium diagrams and step 6 text)

Restores the v155 state of this guide. Paths are relative to the fixwise folder.

- images/cycle-a-new-aquarium.svg, images/cycle-a-new-aquarium-step6.svg, images/cycle-a-new-aquarium-step7.svg: copy back (hero labels, step 6 nitrogen cycle, step 7 ammonia source).
- scripts/make_cycle_diagrams.py and scripts/cycle_alts.json: copy back.
- guides.csv: copy back. It restores the step 6 wording and removes the step 9 image. (Only the cycle-a-new-aquarium row changed in v156.)
- Delete images/cycle-a-new-aquarium-step9log.svg and scripts/rows_cycle_v156.py (new in v156).

Then run: python3 -I generate.py
