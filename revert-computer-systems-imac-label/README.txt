Revert: Computer Systems lesson - iMac label (PPTX alignment, 1.1 Intro to computer systems)
Backed up: content/lessons/body/computer-systems.html.bak
Restore: cp revert-computer-systems-imac-label/content/lessons/body/computer-systems.html.bak content/lessons/body/computer-systems.html
         python3 generate.py
Changed: content/lessons/body/computer-systems.html, "Performance of computer systems" section:
         sentence "...much slower than the Apple iMac Pro (2022)." -> "...much slower than the Apple iMac (2020)."
         caption "Apple iMac Pro (2022)" -> "Apple iMac (2020)"
Reason: the picture is a silver 27-inch iMac (2020); the iMac Pro was space grey and was sold 2017-2021. Slide 14 of the deck was changed to match.
