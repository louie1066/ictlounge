REVERT: extra space above and below picture groups

In css/styles.css, delete the block at the very end of the file that starts with the comment "v285: extra space above and below picture groups" (the comment and the four rules under it, ending with .lesson-card .figure-group:last-child { margin-bottom: 16px; }).

Then run python3 generate.py and python3 generate.py --preview.
