Revert: lesson prototype (v157)

Adds teaching lesson pages (content/lessons/) built from the old teaching site, with an
"In this unit" box that is a sticky right column at 1024px and up.

Files changed in v157:
- generate.py: LESSON_DIR and LESSONS_FILE set; new lesson_content() function; new build step
  for lessons (before the static pages) that also copies content/lessons/images to images/lessons.
- css/styles.css: new block at the end, "Teaching lessons: body layout with an In this unit box".
- New, not in the revert: content/lessons/ (lessons.json, body/, images/), tools/convert_lesson.py.

To revert: copy this folder's generate.py over the root generate.py and styles.css over
css/styles.css. The content/lessons/ folder can stay; it is only read by the new build step.
