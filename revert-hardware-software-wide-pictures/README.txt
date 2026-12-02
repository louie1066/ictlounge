REVERT: Hardware and Software - wide pictures moved up into the text

In content/lessons/body/hardware-and-software.html:
1. Delete the line  <figure class="lesson-figure lesson-figure--desktop lesson-figure--lead">...hardware-and-software-s03-hardware-touched.jpg...</figure>  placed just before <h2>Hardware</h2>.
2. Delete the line  <figure class="lesson-figure lesson-figure--desktop lesson-figure--lead">...hardware-and-software-s07-software-code.jpg...</figure>  placed just before <h2>Software</h2>.
3. Restore the full-width picture to its place: the phone-only figures after the Hardware bullets and after the Software bullets should become  <figure class="lesson-figure is-wide">  (remove the lesson-figure--phone class).

Then run python3 generate.py and python3 generate.py --preview.
