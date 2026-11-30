REVERT: v165 data-manipulation icon

Changed: images/units/data-manipulation.svg (and its block in scripts/make_unit_icons.py)
Now: database stack, three layers each with a data line and an orange dot. Was: single cylinder.

Restore (back to v164):
  cp revert-unit-icons-3/make_unit_icons.py scripts/make_unit_icons.py
  cp revert-unit-icons-3/data-manipulation.svg images/units/data-manipulation.svg
  python3 generate.py
