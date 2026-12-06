Revert: search opens at the matching word (not published yet)

What changed
- js/search.js: a result opens the lesson at the word as written on the page (for example "network" when "netw" was typed). Synonyms are included when finding that word, so "cpu" can open at "Processor".
- js/main.js: only matches that are shown are used for scrolling. Pictures and captions have a phone copy and a desktop copy, and the hidden copy's match was being chosen, so the page did not scroll (for example "requires" on the Authentication Techniques lesson).
- js/main.js: the page is re-aligned to the match as pictures above it load (for up to 5 seconds), and stops as soon as the visitor scrolls or taps. Before, the final position depended on load timing.
- Backups of the previous files are in backup/.

To revert
- Copy backup/search.js to js/search.js and backup/main.js to js/main.js, then run python3 generate.py.
- Follow-up: search passes only the typed words (completed to the whole word on the page) so other heading words are not highlighted; re-alignment waits 250 ms after the last picture loads and only scrolls if the match drifted over 60 px, so smooth scrolling is not restarted.
