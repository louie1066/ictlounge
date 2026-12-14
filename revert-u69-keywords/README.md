# Revert: 6.9 Retail key words (check digit, primary key)

Changed: `content/lessons/lessons.json`, lesson `computers-in-the-retail-industry`, field `keywords` only.
Added "check digit" and "primary key" (token was already listed).

To restore: copy `revert-u69-keywords/lessons.json` over `content/lessons/lessons.json`, then run `python3 generate.py`.
