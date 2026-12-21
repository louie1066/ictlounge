Revert: booklet price and buy buttons under the intro text

Files changed: generate.py (booklet_card), css/styles.css (phone booklet order rules).

To revert, restore both files from the commit before this change (77bcee3):
  git checkout 77bcee3 -- generate.py css/styles.css
Then run:
  python3 generate.py && python3 check.py
