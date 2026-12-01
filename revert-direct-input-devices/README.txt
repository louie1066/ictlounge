Change: new draft lesson 'Direct Input Devices' (IGCSE ICT, Unit 2 Input and Output Devices, order 3, after 'Manual Input Devices (continued)'), converted from 819f0381-Direct_Input_Devices.pptx (44 slides). Slide 1 pictures, slide 2 and 44 icons, slide 44 repeated objectives and the template header bar and 'eos' text are left out.
Published: commit on main. Revert by deleting the new files and restoring lessons.json (below).
Checked: wording and grammar check run and fixes applied (list in the commit message). Slide 5 caption changed to "direct". Blue cards not added (Mark will check). Picture licences not checked (Mark: later). Slide 19 table inside its picture still shows "5Ib" (needs a new picture).

New files to delete:
  content/lessons/body/direct-input-devices.html
  content/lessons/images/direct-s*.jpg (36 pictures)

Changed file to restore:
  content/lessons/lessons.json (one entry added after manual-input-devices-2)

To undo: delete the new files above, then run
  git checkout HEAD -- content/lessons/lessons.json
  python3 generate.py
  python3 generate.py --preview
  python3 check.py
