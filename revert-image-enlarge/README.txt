REVERT: v116 - tap to enlarge guide pictures

What changed
 1. js/main.js     - new section "2b. Enlarge a guide picture" (before the Ads section). Step diagrams and hero pictures in a guide become
                     focusable buttons; tap, click or Enter opens a full-screen viewer. On phones the picture is shown at least 760px wide
                     (scroll sideways or pinch to zoom); on screens 1000px and wider it fits the screen (up to 1040px).
                     Close with the Close button, Escape, or a tap on the dark area. Focus returns to the picture.
 2. css/styles.css - appended block "Enlarge a picture": zoom cursor and focus ring on pictures, the viewer overlay, Close button, hint line, print rule.
 No change to guides.csv, generate.py or any page text. Pages without pictures are unaffected.

To go back: copy main.js into js/ and styles.css into css/ from this folder over the site's files, then run python3 -I generate.py.
