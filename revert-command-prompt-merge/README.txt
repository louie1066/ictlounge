REVERT: v113 merge of the Command Prompt guide (made in another chat as v112)

What v113 changed:
 1. guides.csv      - new row "command-prompt-terminal-main-commands" (Computers, published, 23 steps, 19 diagrams), placed after set-up-steam-account.
                      video_url / video_title now accept several videos separated by ";;" (this row has two).
 2. generate.py     - rich(): text between `backticks` becomes a <code> chip in steps and "If it did not work" answers.
                      plain(): removes the backticks for structured data (HowTo JSON-LD).
                      Several videos supported (split_videos); one video renders exactly as before.
 3. css/styles.css  - theme/search button hover: border turns teal only (no fill change);
                      new .steps/.troubleshoot/.warning code chip style (no wrapping above 360px).
 4. images/         - command-prompt-terminal-main-commands.svg + 19 step SVGs, images/share/command-prompt-terminal-main-commands.png (new files).

To go back to v112-before-merge (the v109 state):
 - copy guides.csv, generate.py and styles.css from this folder over the ones in the site
   (styles.css goes in css/).
 - delete images/command-prompt-terminal-main-commands*.svg and images/share/command-prompt-terminal-main-commands.png
   (optional: unused files do no harm, check.py may warn about them).
 - run: python3 -I check.py  then  python3 -I generate.py
Note: guides.csv here is the v109 file (knife + bug hotel kept), so only the Command Prompt row is removed.
