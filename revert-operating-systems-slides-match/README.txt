Revert: Operating Systems deck match (Operating_Systems_fixed.pptx, 33 slides)

WHAT CHANGED
- content/lessons/body/operating-systems.html:
  - Objectives: "why computer systems need one"; "Describe the different types of operating systems and compare them to each other."
  - "usable by people"; "such as tap icons, swipe, zoom or rotate items"; Kinect sentence now "was ... (now discontinued), which was used for"; "Controlling video playback - you can control a video stream by pointing...".
  - Heading "Comparing Gesture and Dialogue operating systems" -> "Comparing Touchscreen and Dialogue interfaces"; "touching it" -> "touching them"; "Allows hands-free" -> "Hands-free use".
  - New sections at the end: "Comparing Kinetic interfaces" (advantages and disadvantages table) and "Comparing the four types of interface" (CLI, GUI, gesture based, dialogue based). Syllabus 0417 1.3.
  - Examples picture now os-gui-cli-examples-2.jpg (Linux label "CLI and GUI"; cropped cleanly from the new slide 19).
- New file: content/lessons/images/os-gui-cli-examples-2.jpg. The old os-gui-cli-examples.jpg is kept.

BACKUP (original before this change, in backup/)
- content/lessons/body/operating-systems.html

RESTORE (from the repo root)
  cp revert-operating-systems-slides-match/backup/content/lessons/body/operating-systems.html content/lessons/body/operating-systems.html
  rm -f content/lessons/images/os-gui-cli-examples-2.jpg

ADDED: wide tables scroll on phones
- css/styles.css: new class .lesson-table--scroll (max-width table, 9rem minimum cell width) placed before .lesson-table--lists. Restore from backup/css/styles.css (the whole file) only if no other CSS has changed since this was made; otherwise delete the .lesson-table--scroll block.
- operating-systems.html: the two new tables use class "lesson-table lesson-table--scroll".
