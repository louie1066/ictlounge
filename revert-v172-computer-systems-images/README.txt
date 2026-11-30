REVERT v172 - Add slide images to the Computer Systems lesson (builds on v171)

Adds 12 images from Intro_to_Computer_Systems.pptx to the lesson body, plus captions and alt text.
These are placeholders: the owner will replace them with copyright-free images or own drawings later.
The site is private for now; the lesson stays draft (not live).

Files changed:
  content/lessons/body/computer-systems.html   (edited - 12 <figure> blocks added)
  content/lessons/images/computer-systems-desktop.png      (NEW)
  content/lessons/images/computer-systems-laptop.png       (NEW)
  content/lessons/images/computer-systems-tablet.png       (NEW)
  content/lessons/images/computer-systems-mobile.jpg       (NEW)
  content/lessons/images/computer-systems-hard-disk.jpg    (NEW)
  content/lessons/images/computer-systems-labelled-system.jpg (NEW)
  content/lessons/images/computer-systems-code.jpg         (NEW)
  content/lessons/images/computer-systems-motherboard.jpg  (NEW)
  content/lessons/images/computer-systems-code-screen.jpg  (NEW)
  content/lessons/images/computer-systems-pc-and-monitor.jpg (NEW)
  content/lessons/images/computer-systems-apple-ii.jpg     (NEW)
  content/lessons/images/computer-systems-imac-pro.jpg     (NEW)

To revert:
  1. Copy revert-v172-computer-systems-images/computer-systems.html.before-v172 over content/lessons/body/computer-systems.html
  2. Delete the 12 images listed above from content/lessons/images/ (keep computer-systems-flow.svg from v171)
  3. Run: python3 generate.py   and   python3 generate.py --preview

Note: the 4 "everyday systems" images are full column width, so the page is long. Grouping them is a possible later CSS change.
