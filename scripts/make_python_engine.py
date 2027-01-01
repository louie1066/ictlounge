"""Makes js/vendor/pyodide: real Python (Pyodide) with NumPy, pandas, Matplotlib and a small SciPy for Data Analysis Advanced (/data-course-3/), used by js/data-worker.js.
Get the release first: https://github.com/pyodide/pyodide/releases/download/314.0.8/pyodide-314.0.8.tar.bz2 (337 MB), unpack it, then run:
  python3 scripts/make_python_engine.py path/to/pyodide
Only the files that the course needs are copied. The program file is zipped, and the package list is cut down to PACKAGES and CHARTS.
Matplotlib is trimmed: no fonts that the page does not use, sample data, 3D charts or test files. fonttools is left out, because only PDF output needs it.
SciPy is made small by scripts/trim_scipy.py: the statistics tests only, 2.27 MB and not 14.
Prints the sizes for SIZES in js/data-worker.js. After a new version of Python, change V there too, so browsers fetch the new files.
To add a library only, keep V (or every learner downloads 14 MB again) and give LOCK a new name here and in js/data-worker.js: browsers keep the old list under its old name."""
import gzip
import hashlib
import json
import re
import shutil
import sys
import zipfile
from pathlib import Path

from trim_scipy import trim

PACKAGES = ["numpy", "pandas", "python-dateutil", "pytz", "six"]
CHARTS = ["matplotlib", "contourpy", "cycler", "kiwisolver", "packaging", "pillow", "pyparsing"]   # from Section 6
TESTS = ["scipy"]   # from Section 7
LOCK = "pyodide-lock-3.json"
FONTS = ("DejaVuSans.ttf", "DejaVuSans-Bold.ttf", "DejaVuSans-Oblique.ttf", "LICENSE_DEJAVU")
DROP = re.compile(r"/mpl-data/sample_data/|/mpl-data/images/|/testing/|/sphinxext/|/web_backend/|_tkagg|^mpl_toolkits/|/tests/")
src, out = Path(sys.argv[1]), Path(__file__).resolve().parent.parent / "js" / "vendor" / "pyodide"
out.mkdir(parents=True, exist_ok=True)
lock = json.loads((src / "pyodide-lock.json").read_text(encoding="utf-8"))
lock["packages"] = {k: lock["packages"][k] for k in PACKAGES + CHARTS + TESTS}
for name in ["pyodide.mjs", "pyodide.asm.mjs", "python_stdlib.zip"] + [p["file_name"] for p in lock["packages"].values()]:
    shutil.copy(src / name, out / name)
mpl = lock["packages"]["matplotlib"]
with zipfile.ZipFile(src / mpl["file_name"]) as full, zipfile.ZipFile(out / mpl["file_name"], "w", zipfile.ZIP_DEFLATED, compresslevel=9) as small:
    for i in full.infolist():
        if not (DROP.search(i.filename) or "/mpl-data/fonts/" in i.filename and not i.filename.endswith(FONTS)):
            small.writestr(i, full.read(i), compress_type=zipfile.ZIP_DEFLATED, compresslevel=9)
mpl["sha256"] = hashlib.sha256((out / mpl["file_name"]).read_bytes()).hexdigest()   # Pyodide checks it
mpl["depends"] = [d for d in mpl["depends"] if d != "fonttools"]
sci = lock["packages"]["scipy"]
trim(src / sci["file_name"], out / sci["file_name"])
sci["sha256"] = hashlib.sha256((out / sci["file_name"]).read_bytes()).hexdigest()
(out / LOCK).write_text(json.dumps(lock, separators=(",", ":")), encoding="utf-8")
with open(out / "pyodide.mjs", encoding="utf-8") as f:   # the line that points to a file we do not have
    text = "\n".join(line for line in f.read().split("\n") if not line.startswith("//# sourceMappingURL"))
(out / "pyodide.mjs").write_text(text, encoding="utf-8")
(out / "pyodide.asm.wasm.gz").write_bytes(gzip.compress((src / "pyodide.asm.wasm").read_bytes(), 9, mtime=0))
for f in sorted(out.iterdir()):
    print(f'{f.stat().st_size:>9}  {f.name}')
print("matplotlib and its helpers:", sum((out / lock["packages"][k]["file_name"]).stat().st_size for k in CHARTS))
print("scipy:", (out / sci["file_name"]).stat().st_size)
