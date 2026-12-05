Revert: Hardware and Software lesson - syllabus 1.1 fixes (PPTX alignment, 1.2 Hardware and software)
Backed up: content/lessons/body/hardware-and-software.html.bak
Restore: cp revert-hardware-software-syllabus-cpu-rom/content/lessons/body/hardware-and-software.html.bak content/lessons/body/hardware-and-software.html
         python3 generate.py
Changed: content/lessons/body/hardware-and-software.html
  1. Examples of hardware, "Internal chips" bullet: "CPU (processor)" and "ROM" added (syllabus 1.1 lists CPU, processor and ROM as hardware).
  2. System software yellow definition card: "Provides the services that the computer needs to operate." added before "It allows us to interact with the computer and helps keep the system running smoothly." (syllabus 1.1: system software provides the services that the computer requires to operate).
The same text was changed on slides 5 and 10 of "1.2 Hardware and Software - aligned.pptx".
  3. "Example of an applet": the weather picture (hardware-and-software-s11-applet.jpg, used twice: desktop and phone figures) replaced by a drawn SVG, hardware-and-software-weather-applet.svg, with descriptive alt text. The same drawing is on slide 16 of the PPTX.
     Restore: cp revert-hardware-software-syllabus-cpu-rom/content/lessons/images/hardware-and-software-s11-applet.jpg content/lessons/images/
     (the .bak HTML restore above also puts back the old image references; delete content/lessons/images/hardware-and-software-weather-applet.svg if reverting)
