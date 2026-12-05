Revert: unit 8 (Safety and Security) syllabus audit, wording, grammar and spelling fixes

What changed
- Physical Safety Issues: new electrocution cause (touching live cables); "(cable covers are...)" lower case.
- Personal Data and the Data Protection Act: date of birth and photographs added to the personal data list; new "Sensitive data" section (with confidentiality); "next few slides" -> "below".
- eSafety and Personal Data: new email, social media and online gaming safety bullets; "As covered in Part 2" now names the lesson.
- Threats to Data: effects of hacking; pharming description; "Hacking?" -> "Hacking"; "financial institution"; "insecure"; "Password sniffers"; "Trojan horses"; key logger / key logging wording made consistent.
- Protection of Data: digital certificate purpose and full contents, new diagram digital-certificate-contents.svg; where encryption is used (hard discs, email, cloud, HTTPS); user id and password security points; firewall malware wording; TLS note; biometrics wording; "e-commerce"; commas.
- Encryption: "previous topic" now names the Protection of Data lesson.
- Network Security Issues (unit 4) and lessons.json: key logger / key logging wording only.
- New file: content/lessons/images/digital-certificate-contents.svg (delete it when reverting).

Files backed up here (versions from before this change)
- <name>.html.bak -> content/lessons/body/<name>.html
- lessons.json.bak -> content/lessons/lessons.json

Restore commands (run from the repo root)
  for f in encryption esafety-and-personal-data network-security-issues personal-data-and-the-data-protection-act physical-safety-issues protection-of-data threats-to-data; do cp revert-unit-8-syllabus-audit/$f.html.bak content/lessons/body/$f.html; done
  cp revert-unit-8-syllabus-audit/lessons.json.bak content/lessons/lessons.json
  rm content/lessons/images/digital-certificate-contents.svg
  python3 generate.py && python3 check.py

Alternative: git revert <commit> of this commit.
