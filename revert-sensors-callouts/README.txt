REVERT: Sensors as Input Devices - blue card changes (published 1eaf664 + wording check)

Backed up in this folder:
  body/sensors-as-input-devices.html  (the file as it was BEFORE this change: published 1eaf664 plus the wording check in revert-sensors-wording-check/)

Restore (back to before this change):
  cp revert-sensors-callouts/body/sensors-as-input-devices.html content/lessons/body/
  python3 generate.py
  python3 generate.py --preview

Changes:
  1. Environmental analogue data: "Temperature doesn't suddenly jump from 10 degrees to 20 degrees."
     moved out of its bullet into the blue "For example" card, on a new line (line break).
  2. Uses of sensors: "The sensor inputs data ... which output to perform." -> blue card.
     "For example - a burglar alarm motion sensor:" removed.
  3. 1. Motion (infrared) sensors: "They are used in burglar alarms and games consoles." -> blue card.
     "For example - burglar alarm:" removed.
  4. 2. Light sensor: "For example - a light sensor can be used ..." card removed.
  5. 3. Temperature sensor: "For example - a heating system in a home:" card removed.
  6-15. Highlighted sentence -> blue card; its "For example" line removed:
     4. Pressure sensor; 5. Magnetism sensor; 6. Moisture and humidity sensor; 7. pH sensors;
     8. Acoustic sensors; 9. Gas sensors; 10. Accelerometer sensors; 11. Proximity sensors;
     12. Flow sensors; 13. Level sensors.
  No pictures, headings or other lessons changed.
