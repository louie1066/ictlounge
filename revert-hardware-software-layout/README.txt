REVERT: Hardware and Software lesson - desktop picture placement

In content/lessons/body/hardware-and-software.html:

1. Under "Picture examples of application software": delete the line
   <figure class="lesson-figure lesson-figure--desktop">...word-processor.jpg...</figure>
   and change the word-processor figure after the red Note box from lesson-figure--phone back to a plain <figure class="lesson-figure">.

2. Under "Picture examples of system software": delete the line
   <figure class="lesson-figure lesson-figure--desktop">...operating-system.jpg...</figure>
   and change the operating-system figure after the two paragraphs from lesson-figure--phone back to a plain <figure class="lesson-figure">.

Then run python3 generate.py and python3 generate.py --preview.
