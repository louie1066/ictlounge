REVERT: Hardware and Software - phone diagram position

In content/lessons/body/hardware-and-software.html:
1. Under the Application software yellow card, put back the phone copy of the application software diagram (class "lesson-figure lesson-figure--phone") directly before <p>Examples include:</p>, and delete the phone copy that now sits after the Spreadsheets list (just before <h3>System software</h3>).
2. Do the same for the system software diagram: move the phone copy from after the Hardware drivers list back to directly before the <p>Examples include:</p> that follows the System software yellow card.

Then run python3 generate.py and python3 generate.py --preview.
