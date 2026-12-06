Change: Sensors as Input Devices page matched to the checked 2.3 deck (Opus log, Mark said "Fix all", 2026-12-06).
Page text: objectives (verb, full stop), ADC wording, thermostat removed, pH direction (blood acidity), plural headings 2-6, grammar and wording fixes, table full stops.
Pictures: slide 6 label "Infrared" and slide 9 "digitised" re-cropped as sensors-s06-2.jpg and sensors-s09-2.jpg (new names because of browser caching).
Not published.

Backed up in backup/: sensors-as-input-devices.html, sensors-s06-1.jpg, sensors-s09-1.jpg

To undo:
  cp revert-sensors-deck-match/backup/sensors-as-input-devices.html content/lessons/body/
  rm content/lessons/images/sensors-s06-2.jpg content/lessons/images/sensors-s09-2.jpg
  python3 generate.py && python3 generate.py --preview && python3 check.py
