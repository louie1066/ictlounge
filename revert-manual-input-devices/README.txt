Change: new draft lesson 'Manual Input Devices' (Unit 2, Input and Output Devices), converted from Manual_Input_Devices_-_Updated_for_New_Syllabus.pptx. Microphone-working slides 59 to 61 left out.
Draft only: not published. Live build does not show it.

New files to delete:
  content/lessons/body/manual-input-devices.html
  content/lessons/images/manual-input-*.jpg (64 pictures)

Changed file to restore:
  content/lessons/lessons.json (one entry added at the end)

To undo: delete the new files above, then run
  git checkout HEAD -- content/lessons/lessons.json
  python3 generate.py
  python3 generate.py --preview
  python3 check.py
