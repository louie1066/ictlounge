REVERT: Sensors as Input Devices - wording and grammar check

Backed up in this folder:
  body/sensors-as-input-devices.html  (the file as it was BEFORE this check; published 1eaf664)

Restore (back to 1eaf664 wording):
  cp revert-sensors-wording-check/body/sensors-as-input-devices.html content/lessons/body/
  python3 generate.py
  python3 generate.py --preview

Changes (wording and grammar only; no facts, headings, definition or pictures changed):
  1. "detect the changing temp" -> "detect the changing temperature"
  2. "(signaling motion)" -> "(signalling motion)" (British spelling, matches the rest of the lesson)
  3. "Humidity detects water in the air." -> "Humidity sensors detect water in the air."
  4. "Infrared sensor is constantly shining" -> "An infrared sensor is constantly shining"
  5. "the infra-red light" -> "the infrared light" (matches the rest of the lesson)
  6. "burglar alarms and games systems" -> "burglar alarms and games consoles"
  7. "if a windows are open or closed" -> "if a window is open or closed"
  8. "alert a doctor of acidity levels get too high" -> "alert a doctor if acidity levels get too high"
  9. "and also provided to the public" -> "and can also be provided to the public"
