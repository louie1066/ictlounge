/* Data Analysis Advanced (/data-course-3/): runs real Python with NumPy, pandas and Matplotlib (Pyodide, js/vendor/pyodide) in this Web Worker,
   so slow code never freezes the page. The page side is js/data-python.js. It ends this worker with terminate() on Stop or at its time limit.

   - Files are downloaded once, with progress, and kept in the browser's cache "computelounge-python" (get below).
   - All the cells of a data page share one set of variables, as in a real notebook. "reset" clears them without starting Python again.
   - Before any learner code runs, lock() switches off this worker's network and storage. The code can only reach the files we give it.

   Messages in:  { op: "load", packages: ["pandas"] }
                 { op: "files", files: { "rain.csv": Uint8Array } }   the learner's folder: old files are removed first
                 { op: "run", id, cell, code }                         cell: its number, for error messages
                 { op: "reset", id }
                 { op: "check", id, cells: [code], tests: [python expression] }   every cell in order with no old variables, then the tests.
                   A test can also use _out (all printed text), _last (the value on the last line of the last cell) and _charts (the Matplotlib figures, in order)
   Messages out: { type: "progress", loaded, total, net } (net is false while every file came from the cache), { type: "starting" }, { type: "ready", ms }, { type: "failed", message }
                 { type: "out", id, text }                             printed text, while the code runs
                 { type: "chart", id, png, alt, width }                a chart, drawn by plt.show() or at the end of its cell
                 { type: "file", id, name, data }                      a file that this cell made or changed
                 { type: "done", id, ms, value, error, broken, tests } value: see show() in SETUP. error: { type, message, cell, line, code, name, near } */
import { loadPyodide } from "./vendor/pyodide/pyodide.mjs";

// Sizes: printed by scripts/make_python_engine.py (matplotlib: with its helpers). V: change it when that script makes a new Python, not for one more library.
// LOCK: the list of libraries. A longer list needs a new name, because browsers keep the old one.
const V = "314.0.8-1", LOCK = "pyodide-lock-3.json", CACHE = "computelounge-python", BASE = new URL("vendor/pyodide/", self.location.href).href;
const SIZES = { "pyodide.asm.wasm": 3533632, "python_stdlib.zip": 2545550, numpy: 2960568, pandas: 4929180, matplotlib: 4649186, scipy: 2274787 };
const MAX_OUT = 200000;   // characters printed by one run

const post = self.postMessage.bind(self), realFetch = self.fetch.bind(self), store = self.caches;
let py = null, api = null, current = 0, loaded = 0, total = 0, shown = 0, net = false;   // net: something had to be downloaded

/* ---------- Getting the files ---------- */

async function get(name) {
  const at = BASE + name + "?v=" + V;
  let cache = null;
  try { cache = store ? await store.open(CACHE) : null; } catch (e) { /* refused in some private windows */ }
  const hit = cache && await cache.match(at).catch(() => null);
  if (hit) { loaded += Number(hit.headers.get("X-Size")) || 0; tell(); return hit.arrayBuffer(); }
  net = true;
  const r = await realFetch(at);
  if (!r.ok || !r.body) { throw new Error("network " + r.status); }
  const reader = r.body.getReader(), parts = [];
  let size = 0;
  for (;;) {
    const step = await reader.read();
    if (step.done) { break; }
    parts.push(step.value);
    size += step.value.length;
    loaded += step.value.length;
    tell();
  }
  const blob = new Blob(parts);
  if (cache) {
    try {   // remove older versions, then keep this one
      for (const k of await cache.keys()) { if (!k.url.endsWith("?v=" + V)) { await cache.delete(k); } }
      await cache.put(at, new Response(blob, { headers: { "X-Size": String(size) } }));
    } catch (e) { /* not kept: it downloads again next time */ }
  }
  return blob.arrayBuffer();
}
function tell() {
  if (loaded - shown > 65536) { shown = loaded; post({ type: "progress", loaded: Math.min(loaded, total), total: total, net: net }); }
}
// Pyodide asks for its files with fetch(). They come from get(), and the zipped program file is unzipped on the way.
self.fetch = async function (what, options) {
  const url = typeof what === "string" ? what : what.url || String(what);
  if (!url.startsWith(BASE)) { return realFetch(what, options); }
  const name = url.slice(BASE.length).split("?")[0];
  if (name !== "pyodide.asm.wasm") { return new Response(await get(name)); }
  const data = new Uint8Array(await get(name + ".gz"));
  const wasm = { headers: { "Content-Type": "application/wasm" } };
  if (data[0] !== 0x1f || data[1] !== 0x8b) { return new Response(data, wasm); }   // some servers unzip .gz files on the way
  if (typeof DecompressionStream === "undefined") { throw new Error("old browser"); }
  return new Response(new Blob([data]).stream().pipeThrough(new DecompressionStream("gzip")), wasm);
};

/* ---------- The Python side ---------- */

const SETUP = `
import sys, os, re, io, gc, time, pickle, difflib, builtins, warnings
from pyodide.code import CodeRunner
os.environ["MPLBACKEND"] = "Agg"   # Matplotlib draws pictures, not windows. Set before its first import

class TooMuch(BaseException):
    pass

class Out:
    encoding = "utf-8"
    def __init__(self): self.start()
    def start(self): self.parts, self.size, self.at, self.all = [], 0, 0, []
    def write(self, s):
        self.size += len(s)
        if self.size > MAX: raise TooMuch()
        self.parts.append(s)
        if time.monotonic() - self.at > 0.05: self.flush()
        return len(s)
    def flush(self):
        if self.parts:
            text = "".join(self.parts); self.all.append(text); self.parts = []; self.at = time.monotonic(); send(text)
    def isatty(self): return False

out = Out()
sys.stdout = sys.stderr = out
def _input(*a): raise RuntimeError("input() does not work here")
builtins.input = _input
def _warn(message, category, *a, **k):   # one short line. pandas writes ten
    text = str(message)
    if text.startswith("No artists with labels"): print("There is nothing to put in the legend. Give each line or group a label first."); return
    if category.__name__ == "SmallSampleWarning": print("One of the groups is empty or too small, so there is no answer (nan)."); return
    if text.startswith("*c* argument looks like"): return   # the error about c says it better
    print(f"{category.__name__}: " + text.split("\\n")[0] + (' Write it in one step: df.loc[mask, "column"] = value' if "row_indexer" in text else ""))
warnings.showwarning = _warn
space = {"__name__": "__main__"}

def stamp(v):   # a date without a time: 2026-10-03, not 2026-10-03 00:00:00
    pd = sys.modules.get("pandas")
    return str(v.date()) if pd and isinstance(v, pd.Timestamp) and v == v.normalize() and v.tz is None else str(v)

def label(i):   # a row label with two keys: Beach, Member
    return ", ".join(stamp(x) for x in i) if isinstance(i, tuple) else stamp(i)

def column(values, floats, dates=False):
    if dates:
        empty = [v != v for v in values]
        whole = all(e or v == v.normalize() for v, e in zip(values, empty))   # one time in the column: show all the times
        return ["NaT" if e else stamp(v) if whole else str(v) for v, e in zip(values, empty)]
    if not floats: return ["NaN" if v is None or v != v else str(v) for v in values]
    text = ["NaN" if v != v else f"{v:.6f}" for v in values]
    while all(t == "NaN" or t.endswith("0") and t[-2] != "." for t in text) and any(t != "NaN" for t in text): text = [t if t == "NaN" else t[:-1] for t in text]
    return text

def show(v):
    """What a cell shows for the value on its last line: { kind: "table", columns, index, rows, gap, total, name } or { kind: "text", text }"""
    if v is None: return None
    pd = sys.modules.get("pandas")
    if type(v).__name__ in ("DataFrameGroupBy", "SeriesGroupBy"):   # groups, and no tool after groupby
        return {"kind": "text", "text": "The groups are ready, but a tool is missing. Add one after groupby, such as .size() or .sum()."}
    if type(v).__name__.endswith("Resampler"):   # resample, and no tool after it
        return {"kind": "text", "text": "The groups are ready, but a tool is missing. Add one after resample, such as .size() or .mean()."}
    if type(v).__name__ == "LinregressResult" and v.slope != v.slope:
        return {"kind": "text", "text": "There is no line (nan). Look for an empty value, or for an input that is always the same."}
    if type(v).__name__ in ("map", "generator"):
        return {"kind": "text", "text": "The files come one by one. Put sorted( ) around glob to get a list."}
    if type(v).__name__ == "function":
        return {"kind": "text", "text": f"{v.__name__} is a function. To run it, write round brackets after it: {v.__name__}()"}
    if type(v).__name__ == "method":   # r.confidence_interval
        return {"kind": "text", "text": f"{v.__name__} is a tool. Write round brackets after it: {v.__name__}()"}
    if type(v).__name__ == "Rolling":
        return {"kind": "text", "text": "The window is ready, but a tool is missing. Add one after rolling, such as .mean() or .sum()."}
    if pd and isinstance(v, (pd.DataFrame, pd.Series)):
        series = isinstance(v, pd.Series)
        t = v.to_frame() if series else v
        gap = 10 if len(t) > 20 else -1
        part = pd.concat([t.head(10), t.tail(5)]) if gap > 0 else t
        cols = [column(part.iloc[:, k].tolist(), part.dtypes.iloc[k].kind == "f", part.dtypes.iloc[k].kind == "M") for k in range(min(part.shape[1], 30))]
        return {"kind": "table", "series": series, "columns": [str(c) for c in t.columns[:30]], "index": [label(i) for i in part.index], "rows": [list(r) for r in zip(*cols)],
                "gap": gap, "total": len(t), "width": t.shape[1], "name": "" if not series or v.name is None else str(v.name)}
    np = sys.modules.get("numpy")
    text = str(v) if np and isinstance(v, (np.number, np.bool_)) else stamp(v) if isinstance(v, getattr(pd, "Timestamp", ())) else re.sub(r"np\\.\\w+\\(([^()]*)\\)", r"\\1", repr(v)) if type(v).__module__.startswith("scipy") else repr(v).replace("PosixPath(", "Path(")   # 2.36, not np.float64(2.36)
    return {"kind": "text", "text": text if len(text) < 20000 else text[:20000] + " ..."}

def near(word, words, how=0.6):
    words = [w for w in map(str, words) if not w.startswith("_")]
    same = [w for w in words if w.lower().strip() == str(word).lower().strip()]
    return (same or difflib.get_close_matches(str(word), words, 1, how) or [""])[0]

def explain(e, codes, ns):
    cell = line = 0
    if isinstance(e, SyntaxError): cell, line = int((e.filename or "<cell 0>").strip("<>").split()[-1]) if str(e.filename).startswith("<cell") else 0, e.lineno or 0
    else:
        tb = e.__traceback__
        while tb:
            f = tb.tb_frame.f_code.co_filename
            if f.startswith("<cell"): cell, line = int(f.strip("<>").split()[-1]), tb.tb_lineno
            tb = tb.tb_next
    pd = sys.modules.get("pandas")
    name = guess = ""
    if isinstance(e, NameError): name = e.name or ""; guess = near(name, [*ns, *dir(builtins)])
    elif isinstance(e, KeyError) and e.args:
        name = str(e.args[0])
        lost = re.search(r"\\['([^']+)'.*\\b(?:not in index|not found in axis|are in the)", name)   # some of a list of columns: name the first one
        lost = lost or re.match(r"(?:Index\\()?\\['([^']+)'", name)   # dropna and drop_duplicates: subset has a wrong name
        lost = lost or re.match(r"(?:(?:Label|Column)\\(s\\) |The following id_vars or value_vars are not present in the DataFrame: )\\['([^']+)'", name) or re.match(r"Column not found: (.+)", name)   # agg and melt
        if lost: name = lost[1]
        guess = near(name, [c for v in list(ns.values()) if pd and isinstance(v, pd.DataFrame) for c in v.columns])
    elif isinstance(e, ModuleNotFoundError): name = e.name or ""; guess = near(name, ["pandas", "numpy"])
    elif isinstance(e, FileNotFoundError): name = str(e.filename or ""); guess = next((f for f in sorted(walk()) if os.path.basename(f) == os.path.basename(name)), "") or near(name, walk())
    elif isinstance(e, AttributeError): name = e.name or ""; guess = near(name, dir(e.obj), 0.75 if type(e.obj).__name__ == "module" else 0.6) if e.obj is not None else ""
    lines = codes.get(cell, "").split("\\n")
    kind = next(c.__name__ for c in type(e).__mro__ if c.__module__ == "builtins" or not c.__name__.startswith("_") and "numpy" not in c.__module__)   # NumPy has its own hidden error types: say TypeError
    return {"type": kind, "message": str(e)[:600], "cell": cell, "line": line, "code": lines[line - 1].strip() if 0 < line <= len(lines) else "", "name": name, "near": guess}

charts, keep = [], False   # keep: a check wants the figures, not the pictures
drawn = asked = 0   # in this cell: the charts on the page, and how often plt.show() was used

def describe(fig):
    """The words for a screen reader, made from the chart itself"""
    said = []
    for ax in fig.axes:
        if ax.get_label() == "<colorbar>": continue
        bits = [(ax.get_title() or ax.get_title("left") or "no title").replace("\\n", " ")]
        if ax.get_xlabel(): bits.append("across: " + ax.get_xlabel())
        if ax.get_ylabel(): bits.append("up: " + ax.get_ylabel())
        dots = sum(len(c.get_offsets()) for c in ax.collections if type(c).__name__ == "PathCollection")
        for n, word in ((sum(len(c) for c in ax.containers), "bar"), (len(ax.lines), "line"), (dots, "dot")):
            if n: bits.append(f"{n} {word}" + "s" * (n > 1))
        said.append(", ".join(bits))
    return ("Chart. " if len(said) == 1 else f"{len(said)} charts. ") + ". ".join(said)

def copy(f):   # what a later cell does to a finished chart does not count
    try: return pickle.loads(pickle.dumps(f))
    except Exception: return f

def draw():
    """Shows every open figure and closes it: on plt.show() and at the end of each cell"""
    global drawn
    plt = sys.modules.get("matplotlib.pyplot")
    if not plt: return
    figs = [f for f in map(plt.figure, plt.get_fignums()) if f.axes]
    plt.close("all")
    if keep: charts.extend(map(copy, figs)); return
    while figs:
        f = figs.pop(0)
        w, h = f.get_size_inches()
        b = io.BytesIO()
        f.savefig(b, format="png", dpi=min(200, 2400 / max(w, h)), bbox_inches="tight", facecolor="white")   # the limit: figsize=(600, 400) must not fill the memory
        out.flush()
        send_chart(b.getvalue(), describe(f), int(w * 100))
        drawn += 1
        del f
        gc.collect()   # without this, old charts fill the memory

def ready_charts():   # once, before any learner code
    import matplotlib, matplotlib.pyplot as plt
    plt.rcParams.update({"figure.figsize": (4.8, 3.6), "font.size": 11, "axes.titlesize": 12, "figure.max_open_warning": 0})
    warnings.filterwarnings("ignore", category=matplotlib.MatplotlibDeprecationWarning)
    def show_all(*a, **k):
        global asked
        asked += 1
        draw()
    plt.show = show_all

def artist(v):   # what a drawing tool gives back: nothing to read
    if isinstance(v, (list, tuple)): return any(map(artist, v))
    np = sys.modules.get("numpy")
    if np and isinstance(v, np.ndarray): return v.dtype == object and v.size > 0 and artist(v.flat[0])
    return type(v).__module__.startswith("matplotlib")

codes = {}
def run(cell, code, ns, seen):
    seen[cell] = code
    return CodeRunner(code, return_mode="last_expr", filename=f"<cell {cell}>").compile().run(ns)

def one(cell, code):
    global drawn, asked
    drawn = asked = 0
    out.start()
    try:
        v, error = run(cell, code, space, codes), None
        draw()
        value = None if artist(v) else show(v)
        if not drawn and (artist(v) or asked and v is None): value = {"kind": "text", "text": "This chart is finished. Change it in the cell that makes it."}
    except TooMuch: value, error = None, {"type": "TooMuch", "message": "", "cell": cell, "line": 0, "code": "", "name": "", "near": ""}
    except BaseException as e: value, error = None, explain(e, codes, space)
    if error and "matplotlib.pyplot" in sys.modules: sys.modules["matplotlib.pyplot"].close("all")   # half a chart helps nobody
    out.flush()
    for f in mark()[:20]:   # report.txt: a link under the cell saves it
        if os.path.getsize(f) < 5000000: send_file(f, open(f, "rb").read())
    return {"value": value, "error": error}

def reset():
    space.clear(); space["__name__"] = "__main__"; codes.clear()

def check(cells, tests):
    global keep
    keep = True
    try: return check_all(cells, tests)
    finally:
        keep = False
        charts.clear()

def check_all(cells, tests):
    ns, seen, last = {"__name__": "__main__"}, {}, None
    out.start()
    try:
        for k, code in enumerate(cells, 1):
            last = run(k, code, ns, seen)
            draw()
        value, error = None if artist(last) else show(last), None
    except TooMuch: return {"value": None, "error": {"type": "TooMuch", "message": "", "cell": 0, "line": 0, "code": "", "name": "", "near": ""}, "tests": []}
    except BaseException as e: value, error = None, explain(e, seen, ns)
    if error and "matplotlib.pyplot" in sys.modules: sys.modules["matplotlib.pyplot"].close("all")
    out.flush()
    ns["_out"], ns["_last"], ns["_charts"], done = "".join(out.all), last, list(charts), []
    for t in tests:
        try: done.append(bool(eval(t, ns)))
        except BaseException: done.append(False)
    return {"value": value, "error": error, "tests": done}

def walk():   # every file in the learner's folder, with the folders in it: weeks/2026-11-02.csv
    return [os.path.join(d, f)[2:] for d, _, fs in os.walk(".") for f in fs if not f.startswith(".")]

known = {}   # the files that the page has already shown, or gave
def mark():
    new = {f: (os.stat(f).st_size, os.stat(f).st_mtime_ns) for f in walk()}
    made = [f for f in sorted(new) if known.get(f) != new[f]]
    known.clear(); known.update(new)
    return made

def files(names):
    for f in walk():
        if f not in names: os.remove(f)
    for d, _, _ in os.walk(".", topdown=False):
        if d != "." and not os.listdir(d): os.rmdir(d)
    for f in names: os.makedirs(os.path.dirname(f) or ".", exist_ok=True)
`;

/* ---------- Locking the worker ---------- */

function lock() {
  ["fetch", "XMLHttpRequest", "WebSocket", "WebSocketStream", "WebTransport", "EventSource", "indexedDB", "caches", "cookieStore", "importScripts", "Worker", "SharedWorker",
    "BroadcastChannel", "navigator", "postMessage", "Notification", "webkitRequestFileSystem"].forEach(function (name) {
    for (let o = self; o && o !== Object.prototype; o = Object.getPrototypeOf(o)) { try { delete o[name]; } catch (e) { /* covered next */ } }
    try { Object.defineProperty(self, name, { value: undefined, writable: false, configurable: false }); } catch (e) { /* checked next */ }
    if (self[name] !== undefined) { throw new Error("lock " + name); }
  });
}

/* ---------- Start and run ---------- */

async function load(d) {
  const t0 = performance.now(), names = d.packages || [];
  total = SIZES["pyodide.asm.wasm"] + SIZES["python_stdlib.zip"] + (names.includes("pandas") ? SIZES.numpy + SIZES.pandas : names.includes("numpy") ? SIZES.numpy : 0) + (names.includes("matplotlib") ? SIZES.matplotlib : 0) + (names.includes("scipy") ? SIZES.scipy : 0);
  post({ type: "progress", loaded: 0, total: total, net: false });
  // The packages are fetched at the same time as Python itself
  py = await loadPyodide({ indexURL: BASE, packages: names, lockFileURL: BASE + LOCK });
  post({ type: "starting" });
  const space = py.toPy({ MAX: MAX_OUT });
  space.set("send", function (text) { post({ type: "out", id: current, text: text }); });
  space.set("send_chart", function (data, alt, width) { const png = data.toJs(); data.destroy(); post({ type: "chart", id: current, png: png, alt: alt, width: width }); });
  space.set("send_file", function (name, data) { const b = data.toJs(); data.destroy(); post({ type: "file", id: current, name: name, data: b }); });
  py.runPython(SETUP, { globals: space });
  names.forEach(function (n) { py.runPython("import " + (n === "scipy" ? "scipy.stats" : n), { globals: space }); });   // the slow part, done before the learner presses Run
  if (names.includes("matplotlib")) { py.runPython("ready_charts()", { globals: space }); }
  if (names.includes("pandas")) { py.runPython("warnings.simplefilter('always', pandas.errors.ChainedAssignmentError)", { globals: space }); }   // again on each run, not only on the first
  py.runPython("sys.modules['js'] = sys.modules['pyodide_js'] = None", { globals: space });
  api = {};
  ["one", "reset", "check", "files", "mark"].forEach(function (n) { api[n] = space.get(n); });
  lock();
  post({ type: "ready", ms: Math.round(performance.now() - t0) });
}
function plain(result) {
  const o = result.toJs({ dict_converter: Object.fromEntries });
  result.destroy();
  return o;
}
self.onmessage = function (e) {
  const d = e.data || {};
  if (d.op === "load") {
    load(d).catch(function (err) {
      const m = String(err && err.message || err);
      post({ type: "failed", message: /old browser/.test(m) ? "old" : /network|fetch|load failed/i.test(m) ? "network" : /memory|allocat/i.test(m) ? "memory" : m });
    });
    return;
  }
  if (!api) { return; }
  const t0 = performance.now();
  current = d.id;
  let done = { value: null, error: null };
  try {
    if (d.op === "files") {
      const keep = py.toPy(Object.keys(d.files));
      api.files(keep);
      keep.destroy();
      Object.keys(d.files).forEach(function (name) { py.FS.writeFile(name, d.files[name]); });
      api.mark().destroy();
    } else if (d.op === "run") { done = plain(api.one(d.cell, d.code)); }
    else if (d.op === "reset") { api.reset(); }
    else if (d.op === "check") {
      const cells = py.toPy(d.cells), tests = py.toPy(d.tests || []);
      done = plain(api.check(cells, tests));
    }
  } catch (err) { done = { value: null, error: null, broken: true }; }   // Python itself has stopped, for example with no memory left
  post(Object.assign({ type: "done", id: d.id, ms: Math.round(performance.now() - t0) }, done));
};
