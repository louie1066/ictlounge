REVERT: Direct Input Devices - move two sentences under their pictures as labels

Backed up in this folder:
  body/direct-input-devices.html

Restore (back to the published 9f57031 version):
  cp revert-direct-input-captions/body/direct-input-devices.html content/lessons/body/
  python3 generate.py
  python3 generate.py --preview

Changes:
  1. Chip and PIN section: "Information on a card's chip is more secure than on a magnetic stripe."
     moved from a paragraph above the picture (direct-s12-1.jpg) into its figcaption, below the picture.
  2. Barcode section: "Barcodes contain information about products and can be read with scanners."
     moved from a paragraph above the picture (direct-s14-1.jpg) into its figcaption, below the picture.
  3. Magnetic stripe section: "Information held on a card's magnetic stripe is read by swiping the card
     through a stripe reader." moved from a paragraph above the picture (direct-s07-1.jpg) into its figcaption.
  No other text, images or lessons.json entries changed.
