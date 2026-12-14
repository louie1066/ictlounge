Expert systems lesson, items 21 and 22 (Mark said "Fix", 14 Dec 2026).
Changed: content/lessons/images/u68-s06-symptom.png (hay fever rule now "IF sneezing OR itchy eyes", as in the inference engine and overview pictures); content/lessons/body/expert-systems.html (all 29 "Lesson picture" alt texts replaced by descriptions of each picture). Deck rebuilt with the new picture (deck alt text unchanged). Not pushed or merged.

To restore:
  cp revert-expert-systems-fixes/backup/content/lessons/body/expert-systems.html content/lessons/body/
  cp revert-expert-systems-fixes/backup/content/lessons/images/u68-s06-symptom.png content/lessons/images/
  python3 generate.py
