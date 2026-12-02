REVERT: Hardware and Software - note card and applet picture

In content/lessons/body/hardware-and-software.html:
1. Move the red Note box (starts <aside class="callout callout-red"> with "Note - in your exams, never use brand names") from after the Databases picture back to just before the word processor picture (the figure with s12-word-processor.jpg). Remove it from after the Databases figure.
2. Under <h3>Example of an applet</h3>: delete the line <figure class="lesson-figure lesson-figure--desktop">...s11-applet.jpg...</figure>.
3. Change the applet figure after the Weather applet list from class "lesson-figure is-wide lesson-figure--phone" back to "lesson-figure is-wide".

Then run python3 generate.py and python3 generate.py --preview.
