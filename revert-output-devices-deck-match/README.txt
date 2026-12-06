Change: Output Devices pages matched to the checked 2.4 deck (Opus log, Mark said "Fix all" and agreed item 48), 2026-12-06.
- Touch screens moved from Output Devices (continued) section 10 into Output Devices section 3; later sections renumbered (lesson 1: 4 Multimedia projector; lesson 2: 5 Laser to 10 Speakers).
- Lesson summaries, keywords and short text updated for both lessons.
- Added: "For each of these devices..." list, device list order, Actuator wording, S5 / S17 / S33 / S43 pictures, voice assistant picture.
- Text: laser captions, ozone wording, "noise are", plotter example, schools and offices, Cortana removed.
- generate.py: pictures marked lesson-figure--solo get their own group (new rule; no other page uses it).
Not published.

Backed up in backup/: output-devices.html, output-devices-2.html, lessons.json, generate.py

To undo:
  cp revert-output-devices-deck-match/backup/output-devices.html revert-output-devices-deck-match/backup/output-devices-2.html content/lessons/body/
  cp revert-output-devices-deck-match/backup/lessons.json content/lessons/
  cp revert-output-devices-deck-match/backup/generate.py .
  rm content/lessons/images/output-s05-1.jpg content/lessons/images/output-s17-1.jpg content/lessons/images/output-s33-1.jpg content/lessons/images/output-s43-1.jpg content/lessons/images/output-s53-3.jpg
  python3 generate.py && python3 generate.py --preview && python3 check.py
