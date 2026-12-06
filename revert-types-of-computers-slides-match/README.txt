Revert: Types of Computers page matched to the PPTX and syllabus (6 Dec 2026)

WHAT CHANGED (content/lessons/body/computer-types.html)
- Heading "Computer type 2 - Portable computers" -> "Computer type 2 - Mobile computers" (matches the 0417 syllabus wording).
- PCs uses: "Used for everyday tasks that do not require lots of computing power:" -> "Used for a wide range of tasks:" (the list includes video editing and gaming).
- Laptop uses: "Similar uses as PCs - networking, school work, business management etc." -> "Similar uses to PCs - office and business management, school work, gaming and entertainment." (syllabus uses).
- Grammar: "share a lot of the same features of" -> "as"; "Less power than PCs and laptops" -> "Less powerful than"; "similar uses as" -> "similar uses to" (tablets, smartphones, phablets); "Built-in cameras lets" -> "let"; "perform text messaging" -> "send text messages"; "Wireless and Bluetooth" -> "Wi-Fi and Bluetooth" (smartphones and phablets); "smart phone" -> "smartphone"; "tablet's on-screen keyboards" -> "tablets' on-screen keyboards".
- Smartphone picture caption: "Smartphones are easier to make phone calls than tablets" -> "It is easier to make phone calls on a smartphone than on a tablet".
- Mobile data heading "3G and 4G" -> "3G, 4G and 5G"; new bullet "4G typically has download speeds of around 20 to 100 Mbit per second" (typical range, to be checked).

PPTX (delivered separately, not in the repo): Types_of_Computers_fixed.pptx, 42 slides. New slide 39 (Portability and expandability, with the table from the page). Slide 3 syllabus list split into five bullets and "8.5 billion" -> "billions". The "Uses of ..." lines removed on slides 9, 22, 30, 36 (with their click animations). Heading "3G, 4G and 5G" on slide 40 with 4G added and 5G speed changed to 200 to 300 Mbit per second. Wording matched to the page (PCs, keep, low power, This makes them portable, let, Wi-Fi, etc.). The original PPTX is untouched.

BACKUP: backup/computer-types.html (before this change).
RESTORE (from the repo root)
  cp revert-types-of-computers-slides-match/backup/computer-types.html content/lessons/body/computer-types.html
  python3 generate.py

STATUS: not committed, pushed or published (waiting for "Publish").
