Change: Direct Input Devices, QR code section. Six highlighted groups changed to blue cards (content/lessons/body/direct-input-devices.html only):
- "Once scanned, the device will quickly execute..." - bullet removed, blue card.
- "Black dots represent 1 / White dots represent 0." - bullets kept inside a blue card.
- "These help scanners read the code even if it is upside down." - bullet removed, blue card.
- "Helps scanner read the QR code from different angles." - bullet removed, blue card.
- "A typical barcode can store up to 30 characters / A QR code can store up to 4296 characters." - bullets kept inside a blue card.
- "QR codes holding more data remain the same size..." - bullet removed, blue card.

Changed file to restore:
  content/lessons/body/direct-input-devices.html

To undo: restore the body file from the previous commit, then rebuild and check:
  git checkout 48ebbfb -- content/lessons/body/direct-input-devices.html
  python3 generate.py
  python3 generate.py --preview
  python3 check.py
