Revert: SEO fixes, folder links, and Encryption merged into Protection of Data

What changed
- generate.py: links to a folder's index page use the folder address (never index.html); meta descriptions cut to 160 characters; breadcrumb, lesson, website and organisation structured data; default link-preview picture; every <img> gets width and height; generic alt text "Lesson picture" is replaced by the caption or the section heading; longer titles and descriptions for the home, About, Contact, Privacy, Terms, Licence, Site map, KS3 and unit pages.
- css/styles.css: new block v312 (lesson-table--steps, a text and picture table).
- images/share/default.png (new): default link-preview picture.
- Protection of Data (unit 8): section 4 Encryption now holds all the encryption content, with a six-row process table using new diagrams (encryption-step-1..6 .svg) and encryption-one-key.svg; wording fixes; email, SSL and downloaded-file syllabus additions.
- Threats to Data and eSafety: syllabus additions (scan downloaded files; never open or reply to emails from unknown people).
- Network Security Issues (unit 4): the link now points to the Protection of Data lesson.
- The standalone Encryption lesson is deleted (lessons.json entry and body file). Four unused images are deleted: encryption.jpg, encrypted_text.jpg, encryption_example.jpg, u8p5-s16-1.jpg.

Files backed up here (versions from before this change)
- generate.py.bak -> generate.py
- styles.css.bak -> css/styles.css
- lessons.json.bak -> content/lessons/lessons.json
- protection-of-data.html.bak, network-security-issues.html.bak, esafety-and-personal-data.html.bak, threats-to-data.html.bak, encryption.html.bak -> content/lessons/body/<name>.html
- encrypted_text.jpg.bak, encryption.jpg.bak, encryption_example.jpg.bak, u8p5-s16-1.jpg.bak -> content/lessons/images/<name>

Restore commands (run from the repo root)
  R=revert-seo-encryption-merge
  cp $R/generate.py.bak generate.py
  cp $R/styles.css.bak css/styles.css
  cp $R/lessons.json.bak content/lessons/lessons.json
  for f in protection-of-data network-security-issues esafety-and-personal-data threats-to-data encryption; do cp $R/$f.html.bak content/lessons/body/$f.html; done
  for f in encrypted_text.jpg encryption.jpg encryption_example.jpg u8p5-s16-1.jpg; do cp $R/$f.bak content/lessons/images/$f; done
  rm content/lessons/images/encryption-one-key.svg content/lessons/images/encryption-step-?-*.svg
  rm -r images/share
  python3 generate.py && python3 check.py

Alternative: git revert <commit> of this commit.
