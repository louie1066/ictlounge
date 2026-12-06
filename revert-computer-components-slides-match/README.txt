Revert: Computer Components page matched to the PPTX (6 Dec 2026)

WHAT CHANGED (content/lessons/body/computer-components.html)
- Objective 1: "Know the internal system hardware components and be able to identify them." (was "hardware and be able").
- CPU list: "Performing system tasks and arithmetic calculations" (removed " - such as executing programs.", which repeated the next bullet); "Executes programs" -> "Executing programs".
- "The CPU performs a bit like a manager" -> "acts a bit like a manager".
- "than a MHz CPU" -> "than an MHz CPU".
- "Peripherals usually carry out input or output purposes." -> "Peripherals are usually used for input or output."
- Desktop fix: the lead picture of "7. Secondary / Backing storage" (internal hard disk) moved to directly before its h2. Before, it showed at the top of the Peripheral devices card on desktop. Phones unchanged.

PPTX (delivered separately, not in the repo): Computer_Components_fixed.pptx, 38 slides. New slides 29 (6. Network interface card), 31 (Backing storage compared with internal memory) and 34 (Input and output devices); sections renumbered 7 and 8; wording matched to the page. The original PPTX is untouched.

BACKUP: backup/computer-components.html (before this change).
RESTORE (from the repo root)
  cp revert-computer-components-slides-match/backup/computer-components.html content/lessons/body/computer-components.html
  python3 generate.py

STATUS: not committed, pushed or published (waiting for "Publish").
