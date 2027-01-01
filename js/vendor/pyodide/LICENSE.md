# Python engine: licences

These files come from Pyodide 314.0.8 (<https://github.com/pyodide/pyodide>), under the Mozilla Public License 2.0
(<https://www.mozilla.org/en-US/MPL/2.0/>). The source code is at that address.

They include Python 3.14 (Python Software Foundation License), NumPy and pandas (BSD 3-Clause), python-dateutil
(Apache 2.0 and BSD 3-Clause), pytz and six (MIT). For charts: Matplotlib (Matplotlib licence, based on the Python one), contourpy, cycler and kiwisolver
(BSD 3-Clause), packaging (Apache 2.0 or BSD 2-Clause), Pillow (MIT-CMU), pyparsing (MIT) and the DejaVu fonts (Bitstream Vera licence). Each .whl file holds its own licence text.

ComputeLounge changed only this (scripts/make_python_engine.py):

- pyodide.asm.wasm.gz is the package's own file, zipped
- pyodide-lock-2.json lists only the packages that are here (pyodide-lock.json is the older list, without Matplotlib)
- the Matplotlib file has no sample data, 3D charts, test files or extra fonts
- the source map line was taken out of pyodide.mjs
