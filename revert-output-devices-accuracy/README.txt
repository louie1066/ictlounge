REVERT: Output Devices factual and wording corrections (parts 5 and 6)

Backed up here: output-devices.html and output-devices-2.html as they were before this pass.

Restore:
  cp revert-output-devices-accuracy/output-devices.html content/lessons/body/
  cp revert-output-devices-accuracy/output-devices-2.html content/lessons/body/
  python3 generate.py
  python3 generate.py --preview

Changes: DLP name, digital-to-analogue wording (overview, speakers, ears), carbon paper, PLA cools, resin to printable material, printed organs as research, jet engine claim softened, Apple product launch wording, fire-risk wording for CRTs.
Figure captions that repeat list points were kept on purpose.
