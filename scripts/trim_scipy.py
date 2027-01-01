"""Makes the small SciPy for Data Analysis Advanced, Section 7. Used by scripts/make_python_engine.py.
The test code of scipy.stats and scipy.special is not changed. Parts that no test on the page needs become stand-ins that say so, and the licence stays in the file.
Tested with SciPy 1.18.0 only: 33 of 35 checks give the same result as the full SciPy (claude/data-analysis-advanced-section7-prototype.md, part 5). Do the checks again for a new version."""
import re
import zipfile

STUB = '''"""Left out of the small SciPy on this page (ComputeLounge)."""
def __getattr__(name):
    if name.startswith("__"): raise AttributeError(name)
    def stop(self, *a, **k): raise NotImplementedError("The small SciPy on this page does not have this tool")
    return type(name, (), {"__init__": stop, "__module__": __name__})
'''
STUBS = ["optimize/__init__.py", "optimize/elementwise.py", "spatial/__init__.py", "spatial/distance.py", "sparse/__init__.py", "linalg/__init__.py",
         "interpolate/__init__.py", "integrate/__init__.py", "fft/__init__.py", "ndimage/__init__.py", "stats/_levy_stable/__init__.py"]
DROP = re.compile(r"/tests/|_sobol|/_unuran/|/_rcont/|/_levy_stable/levyst|/_qmc|/_qmvnt|/cobyqa/|/pyprima/|array_api_compat/(torch|dask|cupy)/|/_test_|messagestream|_uarray/_uarray|/_distribution_infrastructure|/_multivariate|/_sampling")
GONE = tuple(f"scipy/{d}/" for d in "optimize spatial sparse linalg interpolate integrate fft ndimage io signal cluster odr constants fftpack differentiate datasets misc".split()) + ("scipy.libs/",)
INIT = '''"""Statistics tools. This is a small SciPy for the ComputeLounge data pages: the t-test, the chi-square test and their relatives. The full one is at scipy.org."""
from ._warnings_errors import ConstantInputWarning, NearConstantInputWarning, DegenerateDataWarning, FitError
from ._stats_py import *
from ._variation import variation
from .distributions import *
from ._morestats import *
from ._binomtest import binomtest
from . import contingency
from .contingency import chi2_contingency
from ._resampling import bootstrap, monte_carlo_test, permutation_test, power, MonteCarloMethod, PermutationMethod, BootstrapMethod
from ._entropy import *
from ._hypotests import *
from ._mannwhitneyu import mannwhitneyu
from ._correlation import chatterjeexi, spearmanrho, theilslopes, siegelslopes
from ._quantile import quantile, estimated_cdf
import sys
__all__ = [s for s in dir() if not s.startswith("_")]
def __getattr__(name):
    if name.startswith("__"): raise AttributeError(name)
    raise AttributeError(f"module 'scipy.stats' has no attribute '{name}'", name=name, obj=sys.modules[__name__])
'''
LAPACK = '''"""A stand-in for LAPACK in the small SciPy on this page. scipy.special looks for one function, for ellipsoidal harmonics, which are left out."""
import ctypes
_d = "__pyx_t_5scipy_6linalg_13cython_lapack_d *"
_sig = ctypes.c_char_p("int (char *, char *, int *, D, D, D, D, int *, int *, D, int *, D, D, int *, int *, D, int *, int *, int *, int *)".replace("D", _d).encode())   # kept: the capsule points to it
_make = ctypes.pythonapi.PyCapsule_New
_make.restype, _make.argtypes = ctypes.py_object, [ctypes.c_void_p, ctypes.c_char_p, ctypes.c_void_p]
__pyx_capi__ = {"dstevr": _make(1, _sig, None)}
'''
INTERP = STUB + '''def interp1d(*a, **k):   # _morestats makes one when it starts
    return lambda *a, **k: __getattr__("interp1d")()
'''
new = {"scipy/linalg/cython_lapack.py": LAPACK} | {"scipy/" + s: STUB for s in STUBS} | {"scipy/stats/__init__.py": INIT, "scipy/interpolate/__init__.py": INTERP}


def trim(src, out):
    with zipfile.ZipFile(src) as a, zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as b:
        for i in a.infolist():
            n = i.filename
            if n in new or n.startswith(GONE) or n.endswith((".pyi", ".pxd", ".h", "/", "/RECORD")) or DROP.search(n):
                continue
            data = a.read(n)
            if n == "scipy/special/__init__.py":   # the three functions that would need LAPACK
                old = b"from ._ellip_harm import ("
                assert data.count(old) == 1
                data = data.replace(old, b"from scipy.linalg import (")
            b.writestr(i, data, compress_type=zipfile.ZIP_DEFLATED, compresslevel=9)
        for n, t in new.items():
            b.writestr(zipfile.ZipInfo(n, (2027, 1, 1, 0, 0, 0)), t, compress_type=zipfile.ZIP_DEFLATED, compresslevel=9)
