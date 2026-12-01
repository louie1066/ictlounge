REVERT: Output Devices spelling and grammar fixes (parts 5 and 6)

Backed up here: output-devices.html and output-devices-2.html as they were before the grammar pass.

Restore:
  cp revert-output-devices-grammar/output-devices.html content/lessons/body/
  cp revert-output-devices-grammar/output-devices-2.html content/lessons/body/
  python3 generate.py
  python3 generate.py --preview

Changes: spelling, apostrophes in plurals (CRTs, TFTs), quote marks, missing spaces after full stops, hyphens, capitals, "light projectors" to "projectors", "breakdown" to "break down", "NASA prints", "text to speech", "third-party", "mass production", and two sentences reworded for grammar. Facts and duplicate content were not changed.
