REVERT: v170 numbered sections: smaller text, square number tag

Backed up: styles.css (v169 version)

Restore (back to v169):
  cp revert-v170-numbered-square/styles.css css/styles.css
  python3 generate.py

Changes in v170 (css/styles.css):
  1. .numbered-section font-size 1.5em -> 1.45em (about 0.9 of the h2 heading, which is 27.3px at all widths).
     Removed the 1300px (1.625em) and 1600px (1.8em) overrides, which made the band equal to or bigger than the h2.
  2. .number-tag: fixed 1.9em x 1.9em box with aspect-ratio 1/1, flex-centred, flex: none, padding 0.
     It measures 46.3 x 46.3px at every width.
