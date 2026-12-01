Change: Direct Input Devices, QR code section (content/lessons/body/direct-input-devices.html only):
- "QR codes work in a similar way as barcodes but can be used for many more tasks." is now a blue card.
- "QR Codes can be scanned and read by devices that have digital cameras and QR reader software." is now the label under the phone QR picture.
- The heading "Quick Response (QR) codes - Characteristics (continued)" and its dividing line are removed.

Changed file to restore:
  content/lessons/body/direct-input-devices.html

To undo: restore the body from the last published commit, then rebuild and check:
  git checkout HEAD -- content/lessons/body/direct-input-devices.html
  python3 generate.py
  python3 generate.py --preview
  python3 check.py
