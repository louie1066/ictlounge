"""Makes js/vendor/pyodide: real Python (Pyodide) with NumPy and pandas for Data Analysis Advanced (/data-course-3/), used by js/data-worker.js.
Get the release first: https://github.com/pyodide/pyodide/releases/download/314.0.8/pyodide-314.0.8.tar.bz2 (337 MB), unpack it, then run:
  python3 scripts/make_python_engine.py path/to/pyodide
Only the files that the course needs are copied. The program file is zipped, and the package list is cut down to PACKAGES.
Prints the sizes for FILES in js/data-worker.js. After a new version, change V there too, so browsers fetch the new files."""
import gzip
import json
import shutil
import sys
from pathlib import Path

PACKAGES = ["numpy", "pandas", "python-dateutil", "pytz", "six"]   # Section 6 adds matplotlib, Section 7 adds scipy
src, out = Path(sys.argv[1]), Path(__file__).resolve().parent.parent / "js" / "vendor" / "pyodide"
out.mkdir(parents=True, exist_ok=True)
lock = json.loads((src / "pyodide-lock.json").read_text(encoding="utf-8"))
lock["packages"] = {k: lock["packages"][k] for k in PACKAGES}
(out / "pyodide-lock.json").write_text(json.dumps(lock, separators=(",", ":")), encoding="utf-8")
for name in ["pyodide.mjs", "pyodide.asm.mjs", "python_stdlib.zip"] + [p["file_name"] for p in lock["packages"].values()]:
    shutil.copy(src / name, out / name)
with open(out / "pyodide.mjs", encoding="utf-8") as f:   # the line that points to a file we do not have
    text = "\n".join(line for line in f.read().split("\n") if not line.startswith("//# sourceMappingURL"))
(out / "pyodide.mjs").write_text(text, encoding="utf-8")
(out / "pyodide.asm.wasm.gz").write_bytes(gzip.compress((src / "pyodide.asm.wasm").read_bytes(), 9, mtime=0))
for f in sorted(out.iterdir()):
    print(f'{f.stat().st_size:>9}  {f.name}')
