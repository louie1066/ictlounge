REVERT: Sensors as Input Devices - "For example" text restored without the blue card (colour removed)

Backed up in this folder:
  body/sensors-as-input-devices.html  (the file as it was BEFORE this change: committed b97a9d4)

Restore (back to b97a9d4):
  cp revert-sensors-plain-examples/body/sensors-as-input-devices.html content/lessons/body/
  python3 generate.py
  python3 generate.py --preview

Changes:
  1. 2. Light sensor: "For example - a light sensor can be used to turn on street lights when it gets too dark outside:"
     restored as plain text (no blue card). Text was removed in b97a9d4.
  2. 3. Temperature sensor: "For example - a heating system in a home:"
     restored as plain text (no blue card). Text was removed in b97a9d4.
  The paragraphs use class="plain" so the build does not turn them into blue cards.
  No other text, pictures or headings changed.
