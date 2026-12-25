"""Makes the PHP engine files in js/vendor/php from the npm package php-wasm (PHP Basic course, /php-course/).

Run: python3 scripts/make_php_engine.py php-wasm-0.2.0.tgz      (get the file with: npm pack php-wasm@0.2.0)

Out:
  js/vendor/php/php8.5.js        the loader, changed as listed in PATCHES
  js/vendor/php/php8.5.wasm.gz   PHP 8.5 itself, zipped (unzipped in js/php-worker.js)
  js/vendor/php/LICENSE.md       licences and the list of changes (the Apache licence asks for both)

Why the loader is changed: the package has a bridge (Vrzno) that lets PHP code use everything JavaScript can reach. A learner's
PHP must not reach the network or the site, so the bridge is given an empty object, and eval and import() are cut out.
Every patch must match the expected number of times, or this script stops: a new package version needs a new look.
"""
import gzip
import re
import sys
import tarfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "js/vendor/php"
VERSION = "0.2.0"

# (what it does, old text, new text, how many times it must be there)
PATCHES = [
    ("runs in a Web Worker, not in a page", "var ENVIRONMENT_IS_WEB=true;var ENVIRONMENT_IS_WORKER=false;",
     "var ENVIRONMENT_IS_WEB=false;var ENVIRONMENT_IS_WORKER=true;", 1),
    ("does not look for a web page when it starts", "var specialHTMLTargets=[0,document,window];", "var specialHTMLTargets=[0,null,null];", 1),
    ("may use 128 MB of memory, not 4 GB, so an endless loop cannot fill a phone", "var getHeapMax=()=>4294901760;", "var getHeapMax=()=>134217728;", 1),
    ("PHP's JavaScript bridge gets an empty object, not the worker", "Module.targets.add(globalThis)", "Module.targets.add(CL_EMPTY)", 3),
    ("the bridge cannot call functions by name", "const func=globalThis[funcName]", "const func=CL_EMPTY[funcName]", 1),
    ("import() is switched off", "import(/* webpackIgnore: true */name)", "CL_OFF()", 1),
]


def main():
    tar = tarfile.open(sys.argv[1])
    read = lambda name: tar.extractfile("package/" + name).read()   # noqa: E731
    js = read("php8.5-web.js").decode("utf-8")
    for what, old, new, times in PATCHES:
        if js.count(old) != times:
            sys.exit(f"'{what}': found {js.count(old)} times, expected {times}")
        js = js.replace(old, new)
    js, n = re.subn(r"(?<![\w$.])eval\(", "CL_OFF(", js)
    if n != 6:
        sys.exit(f"eval: found {n} times, expected 6")
    wasm = set(re.findall(r"[0-9a-f]{40}\.wasm", js))
    if len(wasm) != 1:
        sys.exit(f"expected one .wasm name, found {wasm}")
    head = (f"/* PHP 8.5 loader from php-wasm {VERSION} by Sean Morris (Apache 2.0). CHANGED for ComputeLounge by scripts/make_php_engine.py: "
            "see LICENSE.md. */\n"
            'var CL_EMPTY=Object.freeze(Object.create(null));function CL_OFF(){throw new Error("switched off");}\n')
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "php8.5.js").write_text(head + js, encoding="utf-8")
    data = gzip.compress(read(wasm.pop()), 9, mtime=0)
    (OUT / "php8.5.wasm.gz").write_bytes(data)
    changes = "\n".join(f"- {p[0]}" for p in PATCHES) + "\n- eval is switched off"
    (OUT / "LICENSE.md").write_text(f"""# PHP engine: licences

This product includes PHP software, freely available from <https://www.php.net/software/>.

The files php8.5.js and php8.5.wasm.gz come from the npm package php-wasm {VERSION}
(<https://github.com/seanmorris/php-wasm>), used here under the Apache License 2.0.

ComputeLounge changed php8.5.js (scripts/make_php_engine.py):

{changes}

php8.5.wasm.gz is the package's own file, zipped and not changed.

## NOTICE (from the package)

```
{read("NOTICE").decode().strip()}
```

## Apache License 2.0 (from the package)

```
{read("LICENSE").decode().rstrip()}
```
""", encoding="utf-8")
    print(f"loader {len(js):,} bytes, engine {len(data):,} bytes zipped. Put this size in SIZE in js/php-worker.js.")


if __name__ == "__main__":
    main()
