"""Makes the C++ engine files in js/vendor/cpp: a real C++ compiler (Clang) that runs in the browser, for the C++ Editor and the C++ courses.

Run: python3 scripts/make_cpp_engine.py yowasp-clang-22.0.0-git20695-13.tgz wasi-sdk-33.0-x86_64-linux.tar.gz      (needs Node)
Get the files:
  npm pack @yowasp/clang@22.0.0-git20695-13
  https://github.com/WebAssembly/wasi-sdk/releases/download/wasi-sdk-33/wasi-sdk-33.0-x86_64-linux.tar.gz

Out:
  llvm.js              the compiler's loader, changed as listed in PATCHES
  llvm.wasm.gz         the compiler and the linker, zipped (Cloudflare allows 25 MiB for one file)
  lib.tar.gz           the C++ library with exceptions, its headers, cl_rt.o (scripts/cpp_engine/cl_rt.cpp) and three small parts of the compiler
  iostream.pch.gz      <iostream>, already read by the compiler: "Hello" compiles about 8 times faster
  LICENSE.md           licences and the list of changes
It prints the sizes and the version. Copy both to FILES in js/cpp-compile-worker.js.
"""
import gzip
import hashlib
import io
import re
import shutil
import subprocess
import sys
import tarfile
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "js/vendor/cpp"
HERE = ROOT / "scripts/cpp_engine"
EH = "share/wasi-sysroot/"
TARGET = "wasm32-wasip1"
LIBS = [f"lib/{TARGET}/{n}" for n in ("crt1-command.o", "libc.a", "libm.a")] + [f"lib/{TARGET}/eh/{n}" for n in ("libc++.a", "libc++abi.a", "libunwind.a")]
# Clang's own headers: only the ones that C and C++ need. The rest are for processors such as Intel and Arm.
OWN = re.compile(r"(__std|std|limits|float|__float|iso646|tgmath|inttypes|unwind|varargs)[^/]*\.h")
# Parts of the C++ library that no lesson uses and that are big, or cannot work in a web page.
SKIP = re.compile(r"c\+\+/v1/(experimental/|__cxx03/|pstl|__pstl)")

PATCHES = [   # (what it does, old text, new text)
    ("the files come from js/cpp-compile-worker.js, not from a download of its own",
     re.compile(r"var modules = async \(fetch3\) => \(\{.*?\n\}\);\nvar filesystem = async \(fetch3\) => \(\{.*?\n\}\);", re.S),
     "var modules = async () => globalThis.CL_CPP_PARTS;\nvar filesystem = async () => ({});"),
    ("never looks for Node", re.compile(r'if \(typeof process === "object" && process\.release\?\.name === "node"\) \{.*?\n\} else \{\n  fetch2 = globalThis\.fetch;\n\}', re.S), "fetch2 = globalThis.fetch;"),
]


def pack(data):   # the same bytes every time, so git sees no change when nothing has changed
    return gzip.compress(data, 9, mtime=0)


def tar_of(folder):
    buf = io.BytesIO()
    with tarfile.open(fileobj=buf, mode="w", format=tarfile.USTAR_FORMAT) as tar:
        for f in sorted(p for p in folder.rglob("*") if p.is_file()):
            info = tarfile.TarInfo(f.relative_to(folder).as_posix())
            info.size = f.stat().st_size
            tar.addfile(info, io.BytesIO(f.read_bytes()))
    return buf.getvalue()


def main():
    work = Path(tempfile.mkdtemp())
    with tarfile.open(sys.argv[1]) as t:
        t.extractall(work / "pkg", filter="data")
    gen = work / "pkg/package/gen"
    cpp = work / "cpp"
    with tarfile.open(sys.argv[2]) as t:
        for m in t:
            name = m.name.split("/", 1)[-1]
            if not m.isfile():
                continue
            to = None
            short = name.removeprefix(EH)
            if short in LIBS:
                to = f"lib/{Path(short).name}"
            elif name.startswith("lib/clang/22/lib/wasm32-unknown-wasip1/"):
                to = "lib/librt.a"
            elif short.startswith(f"include/{TARGET}/eh/"):
                to = "include/" + short.split("/eh/", 1)[1]
            elif short.startswith(f"include/{TARGET}/") and "/noeh/" not in short:
                to = "include/" + short.split(f"{TARGET}/", 1)[1]
            if to and not SKIP.search(to):
                (cpp / to).parent.mkdir(parents=True, exist_ok=True)
                (cpp / to).write_bytes(t.extractfile(m).read())
    with tarfile.open(gen / "llvm-resources.tar") as t:   # Clang's own headers, in the version that fits this compiler
        for m in t:
            if m.isfile() and re.fullmatch(r"(\./)?include/" + OWN.pattern, m.name):
                f = cpp / "clang/include" / Path(m.name).name
                f.parent.mkdir(parents=True, exist_ok=True)
                f.write_bytes(t.extractfile(m).read())
    shutil.copy(HERE / "assertion_handler.h", cpp / "include/c++/v1/__assertion_handler")
    (cpp / "skip.txt").write_text("src:/cpp/*\n")   # where the crash checks are left out (js/cpp-flags.js)
    subprocess.run(["node", str(HERE / "build.mjs"), str(work), str(work / "pkg/package")], check=True, stdout=subprocess.DEVNULL)
    for n in (2, 3, 4):
        (cpp / "parts").mkdir(exist_ok=True)
        shutil.copy(gen / f"llvm.core{n}.wasm", cpp / "parts")

    js = (gen / "bundle.js").read_text(encoding="utf-8")
    for what, old, new in PATCHES:
        js, n = old.subn(lambda _: new, js)
        if n != 1:
            sys.exit(f"'{what}': found {n} times, expected 1")
    if "import.meta.url" in js.split("// gen/llvm.js")[0]:
        sys.exit("a download of its own is left in the loader")
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "llvm.js").write_text("/* Clang and LLD 22 for the browser, by YoWASP (ISC). CHANGED for ComputeLounge by scripts/make_cpp_engine.py: see LICENSE.md. */\n" + js, encoding="utf-8")
    made = {"llvm.wasm.gz": pack((gen / "llvm.core.wasm").read_bytes()), "lib.tar.gz": pack(tar_of(cpp)), "iostream.pch.gz": pack((work / "iostream.pch").read_bytes())}
    for name, data in made.items():
        (OUT / name).write_bytes(data)
        if len(data) > 25 * 1024 * 1024:
            sys.exit(f"{name} is over Cloudflare's 25 MiB")
        print(f'  {{ name: "{name}", size: {len(data)}, v: "{hashlib.sha256(data).hexdigest()[:10]}" }}')
    (OUT / "LICENSE.md").write_text(
        "# C++ engine: licences\n\n"
        "- **llvm.js, llvm.wasm.gz:** Clang and LLD from @yowasp/clang 22.0.0-git20695-13, https://github.com/YoWASP/clang. Packaging: ISC licence, Catherine (whitequark). "
        "LLVM, Clang and LLD: Apache License 2.0 with LLVM Exceptions, https://llvm.org/LICENSE.txt\n"
        "- **lib.tar.gz, iostream.pch.gz:** from wasi-sdk 33, https://github.com/WebAssembly/wasi-sdk. libc++, libc++abi, libunwind and compiler-rt: Apache License 2.0 with LLVM Exceptions. "
        "wasi-libc: Apache License 2.0 with LLVM Exceptions, Apache License 2.0 and MIT; its musl parts are MIT, https://github.com/WebAssembly/wasi-libc\n\n"
        "## Changes\n\n" + "".join(f"- llvm.js: {what}.\n" for what, _, _ in PATCHES) +
        "- C++ library: `__assertion_handler` is replaced, so a failed check says what went wrong. Experimental and old C++03 headers are left out.\n"
        "- Added: cl_rt.o, made from scripts/cpp_engine/cl_rt.cpp.\n", encoding="utf-8")
    shutil.rmtree(work)


if __name__ == "__main__":
    main()
