"""Double-click this file to build a PREVIEW of the site, including draft guides.

It runs generate.py with the --preview flag. The result goes to the build-preview/ folder,
so your normal build/ folder (the live site) is not touched.
Open build-preview/index.html in your browser to look at it. Never upload build-preview/.
"""
import runpy
import sys
from pathlib import Path

here = Path(__file__).resolve().parent
sys.argv = [str(here / "generate.py"), "--preview"]
runpy.run_path(str(here / "generate.py"), run_name="__main__")

input("\nPreview built in build-preview/. Press Enter to close this window.")
