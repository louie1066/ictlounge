REVERT: Hardware and Software - diagrams beside the yellow cards, disk cleaner diagram

In content/lessons/body/hardware-and-software.html:
1. Under the Application software and System software headings, delete the desktop copy (class "lesson-figure lesson-figure--desktop") placed directly after each heading.
2. Change the phone copy under each heading from "lesson-figure lesson-figure--phone" back to "lesson-figure".
3. For System software, the old diagram was four layers (user, application software, system software, hardware) with the caption "System software sits between the application software and the hardware." Restore that alt text and caption if needed, and restore the earlier version of content/lessons/images/hardware-and-software-system-software.svg from git (commit 48815a6).

Then run python3 generate.py and python3 generate.py --preview.
