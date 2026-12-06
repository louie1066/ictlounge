Control and Monitoring Systems page matched to the checked 2.5 deck (2026-12-06). Not published.

Backed up in backup/: content/lessons/body/control-and-monitoring-systems.html and the seven diagram pictures control-s14/16/18/21/23/25/27-1.jpg.

To restore:
  cp revert-control-deck-match/backup/content/lessons/body/control-and-monitoring-systems.html content/lessons/body/
  cp revert-control-deck-match/backup/content/lessons/images/*.jpg content/lessons/images/
  rm content/lessons/images/control-s{14,16,18,21,23,25,27}-2.jpg
  python3 generate.py

What changed:
- Objective 2 starts with "Describe how".
- "kind of like muscles" -> "being like muscles"; "change next set" -> "change the next set"; "sprinkler" -> "sprinklers".
- Monitoring systems and Control systems definitions reworded as "A system that uses ...".
- "continuously" removed on street lamps and central heating; "sent via a DAC"; "close the gas valve and turn off the water pump"; anti-lock "the other 3 wheels".
- Diagram pictures redrawn from the fixed deck (new names -2.jpg, vital signs -3.jpg): chip label "Micro-processor", temperature 36.1 - 37.2 degrees C, pressure 18 kg, "Its output", central heating outputs (valve closed/opened, pump off/on), anti-lock "= other wheel speeds", chemical process output split into temperature and pH checks.

Update 2026-12-06 (second pass):
- All seven diagram pictures are now -3.jpg, cropped from a render with the slide title and footer text removed. The slide number is painted out of the bottom-left corner. The -2 files were deleted.
- Vital signs picture (control-s16-3.jpg, replaces -2): breathing pre-set value 12 - 25 bpm changed to 12 - 20 bpm.
- Chemical process section (slides 26-27): "continuously fed" changed to "fed", to match "regularly (every few seconds)" on slide 27.
Remove all control-s{14,16,18,21,23,25,27}-3.jpg when restoring (and -2 files if present).
