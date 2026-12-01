REVERT: Output Devices lessons set to live (status published)

Backed up here: lessons.json as it was before this change (both Output Devices entries at status draft).

Restore (set both back to draft):
  cp revert-output-devices-live/lessons.json content/lessons/lessons.json
  python3 generate.py
  python3 generate.py --preview

Changes: status "draft" changed to "published" for output-devices (order 5) and output-devices-2 (order 6). No body or image changes.
