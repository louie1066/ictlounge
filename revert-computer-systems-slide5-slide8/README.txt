Revert: Computer Systems lesson - slide 5 sentence and slide 8 picture (PPTX alignment, 1.1 Intro to computer systems)
Backed up: content/lessons/body/computer-systems.html.bak
Restore: cp revert-computer-systems-slide5-slide8/content/lessons/body/computer-systems.html.bak content/lessons/body/computer-systems.html
         git rm content/lessons/images/computer-systems-hardware-images.jpg   (or delete it)
         python3 generate.py
New file: content/lessons/images/computer-systems-hardware-images.jpg (slide 8 picture, cropped from the slide render; slide number and "eos" tag blanked out)
Changed: content/lessons/body/computer-systems.html
  1. New paragraph after "Examples of computer systems include...": "All computing devices require inputs, processing, memory and outputs." (slide 5)
  2. New full-width picture at the end of the Hardware section, before the "A Computer System" half-width picture, caption "Image showing computer hardware" (slide 8). An HTML comment between the two figures stops them being grouped into one row.
Licence: the picture is made of 13 web photos; sources are in the speaker notes of slides 7 to 9 of the deck. Licences not checked.
