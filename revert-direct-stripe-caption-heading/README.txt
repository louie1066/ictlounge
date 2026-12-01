REVERT: Direct Input Devices - magnetic stripe divider/heading removed, caption moved

Backed up in this folder:
  body/direct-input-devices.html  (the file as it was BEFORE this round; published 14f8969)

Restore (back to 14f8969):
  cp revert-direct-stripe-caption-heading/body/direct-input-devices.html content/lessons/body/
  python3 generate.py
  python3 generate.py --preview

Changes:
  1. Removed the section divider heading "Magnetic Stripe Reader - Characteristics (continued)"
     (with its divider line).
  2. "Details about bank accounts are stored on a magnetic stripe." moved from a paragraph above
     the picture (direct-s06-1.jpg) into its figcaption, below the picture.
  No other text, images or lessons.json entries changed.
