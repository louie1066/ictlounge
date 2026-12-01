REVERT: Sensors as Input Devices - "For example" lines restored as plain text in every section

Backed up in this folder:
  body/sensors-as-input-devices.html  (the file as it was BEFORE this change: committed 1a10482)

Restore (back to 1a10482):
  cp revert-sensors-restore-examples/body/sensors-as-input-devices.html content/lessons/body/
  python3 generate.py
  python3 generate.py --preview

Changes: each "For example" line that was removed is restored as plain text (class="plain", no blue card),
placed directly after its blue card:
  1. 2. Uses of sensors: "For example - a burglar alarm motion sensor:"
  2. 1. Motion (infrared) sensors: "For example - burglar alarm:"
  3. 4. Pressure sensor: "For example - a robotic vacuum cleaner:"
  4. 5. Magnetism sensor: "For example - home security systems:"
  5. 6. Moisture and humidity sensor: "For example - automatic greenhouse:"
  6. 7. pH sensors: "For example - monitoring patient's blood:"
  7. 8. Acoustic sensors: "For example - plumbing fault finding:"
  8. 9. Gas sensors: "For example - environmental monitoring:"
  9. 10. Accelerometer sensors: "For example - smartphone camera:"
  10. 11. Proximity sensors: "For example - parking assistance in cars:"
  11. 12. Flow sensors: "For example - fuel injection systems:"
  12. 13. Level sensors: "For example - car fuel tanks:"
  Sections 2 and 3 (light and temperature) were restored in 1a10482. No pictures, headings or other text changed.
