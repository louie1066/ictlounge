Change: Direct Input Devices, QR code pictures. Captions moved directly under their matching pictures (content/lessons/body/direct-input-devices.html only):
- "This barcode is holding 21 characters." now sits under the barcode picture; "This QR code is holding 1000 characters." sits under the QR code picture.
- "Date for calendar.", "Web address." and "Geolocation." now sit under the calendar, web address and geolocation QR pictures. Matches were checked by decoding each QR code.

Changed file to restore:
  content/lessons/body/direct-input-devices.html

To undo: restore the body from the previous change, then rebuild and check:
  git checkout HEAD -- content/lessons/body/direct-input-devices.html
  python3 generate.py
  python3 generate.py --preview
  python3 check.py
