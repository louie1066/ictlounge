Change: new draft lesson 'Sensors as Input Devices' (IGCSE ICT, Unit 2 Input and Output Devices, order 4, after 'Direct Input Devices'), converted from 82fd7834-Sensors_as_Input_Devices_-_Master.pptx (23 slides). Slide 1 (title) and slide 23 (repeated objectives) are left out, and so are the slide headers and "eos" text. Status is draft, so it shows in the preview build only until Mark approves it.
Published: not yet (waiting for Publish).

New files to delete:
  content/lessons/body/sensors-as-input-devices.html
  content/lessons/images/sensors-s*.jpg (19 pictures)

Changed file to restore:
  content/lessons/lessons.json (one entry added after direct-input-devices)

To undo: delete the new files above, then run
  git checkout HEAD -- content/lessons/lessons.json
  python3 generate.py
  python3 generate.py --preview
  python3 check.py
