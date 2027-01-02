/* C++ engine, part 1 of 2: compiles C++ in this Web Worker with Clang (js/vendor/cpp, made by scripts/make_cpp_engine.py).
   js/cpp-run.js talks to it. It stays alive while the learner works, as loading the compiler takes seconds. It only reads code: the finished
   program runs in another worker (js/cpp-worker.js), which can be stopped at any time.

   Messages in:  { op: "load" }, { op: "compile", id, code }
   Messages out: { type: "progress", loaded, total }, { type: "starting" }, { type: "ready", ms }, { type: "failed", message },
                 { type: "compiled", id, ok, wasm, log, ms, broken }   wasm: the program (bytes). log: what the compiler said.
                 broken: the compiler itself stopped (for example no memory left), so a new worker is needed */
import { COMPILE, HEADER, link } from "./cpp-flags.js?v=1";
// Sizes and versions: printed by scripts/make_cpp_engine.py
const FILES = [
  { name: "llvm.wasm.gz", size: 22504391, v: "2f6402c307" },
  { name: "lib.tar.gz", size: 5593433, v: "16613f7b1a" },
  { name: "iostream.pch.gz", size: 8152933, v: "7da6867819" }
];
const LOADER = "./vendor/cpp/llvm.js?v=" + FILES[0].v, CACHE = "computelounge-cpp";
const decoder = new TextDecoder(), post = (m, t) => self.postMessage(m, t || []);
let runLLVM = null, cpp = null, header = null, loading = null;

/* ---------- Getting the files: from the browser's store, or a download with progress ---------- */

let loaded = 0, total = 0, shown = 0;
const address = (f) => new URL("vendor/cpp/" + f.name + "?v=" + f.v, self.location.href).href;
async function openStore() {   // missing in some private windows: then the files download again next time
  try { return await caches.open(CACHE); } catch (e) { return null; }
}
async function bytes(file) {
  const at = address(file), store = await openStore();
  const hit = store && await store.match(at).catch(() => null);
  if (hit) { return hit.blob(); }
  total += file.size;
  const answer = await fetch(at);
  if (!answer.ok || !answer.body) { throw new Error("status " + answer.status); }
  const reader = answer.body.getReader(), parts = [];
  for (;;) {
    const step = await reader.read();
    if (step.done) { break; }
    parts.push(step.value);
    loaded += step.value.length;
    if (loaded - shown > 200000) { shown = loaded; post({ type: "progress", loaded: Math.min(loaded, total), total }); }
  }
  const all = new Blob(parts);   // a Blob can live on disk, so a phone does not hold the zipped copy in memory
  if (store) {
    try {
      for (const k of await store.keys()) { if (k.url.split("?")[0] === at.split("?")[0]) { await store.delete(k); } }
      await store.put(at, new Response(all, { headers: { "Content-Type": "application/octet-stream" } }));
    } catch (e) { /* not saved: it downloads again next visit */ }
  }
  return all;
}
async function unzipped(blob) {   // some servers unzip .gz files on the way
  const top = new Uint8Array(await blob.slice(0, 2).arrayBuffer());
  return top[0] === 0x1f && top[1] === 0x8b ? blob.stream().pipeThrough(new DecompressionStream("gzip")) : blob.stream();
}
const whole = async (blob) => new Uint8Array(await new Response(await unzipped(blob)).arrayBuffer());
async function program(blob) {
  const answer = async () => new Response(await unzipped(blob), { headers: { "Content-Type": "application/wasm" } });
  try { return await WebAssembly.compileStreaming(await answer()); }
  catch (e) { return WebAssembly.compile(await (await answer()).arrayBuffer()); }
}
function untar(b) {
  const text = (at, n) => decoder.decode(b.subarray(at, at + n)).replace(/\0.*$/s, ""), root = {};
  for (let at = 0; at < b.length - 512 && b[at];) {
    const size = parseInt(text(at + 124, 12), 8) || 0, long = text(at + 345, 155), names = ((long ? long + "/" : "") + text(at, 100)).split("/");
    let dir = root;
    names.slice(0, -1).forEach((n) => { dir = dir[n] || (dir[n] = {}); });
    dir[names[names.length - 1]] = b.subarray(at + 512, at + 512 + size);
    at += 512 + Math.ceil(size / 512) * 512;
  }
  return root;
}

async function load() {
  const t0 = performance.now();
  const [wasm, lib, pch] = await Promise.all(FILES.map(bytes));
  post({ type: "starting" });
  cpp = untar(await whole(lib));
  header = await whole(pch);
  const parts = { "llvm.core.wasm": await program(wasm) };
  for (const n of [2, 3, 4]) { parts["llvm.core" + n + ".wasm"] = await WebAssembly.compile(cpp.parts["llvm.core" + n + ".wasm"]); }
  delete cpp.parts;
  globalThis.CL_CPP_PARTS = parts;
  runLLVM = (await import(LOADER)).runLLVM;
  post({ type: "ready", ms: Math.round(performance.now() - t0) });
}

/* ---------- Compiling ---------- */

// Outside comments and text: "#include <iostream>" on a line of its own
const USES_IOSTREAM = /^[ \t]*#[ \t]*include[ \t]*<iostream>/m;

async function compile(id, code) {
  const t0 = performance.now();
  let log = "", ms = 0;
  const say = (b) => { if (b) { log += decoder.decode(b); } };
  const how = { stdout: say, stderr: say, decodeASCII: false, fetchProgress() {} };
  try {
    const files = { cpp, "main.cpp": code }, fast = USES_IOSTREAM.test(code);
    if (fast) { files[HEADER.name] = HEADER.text; files[HEADER.pch] = header; }
    const obj = await runLLVM([...COMPILE, "-emit-obj", ...(fast ? ["-include-pch", HEADER.pch] : []), "-main-file-name", "main.cpp", "-o", "main.o", "-x", "c++", "main.cpp"], files, how);
    // Without main(), the linker makes a program that stops at once. Say so here, in the linker's own style.
    if (!/__main_void|__main_argc_argv/.test(new TextDecoder("latin1").decode(obj["main.o"]))) {
      return post({ type: "compiled", id, ok: false, log: log + "wasm-ld: error: undefined symbol: main\n", ms: Math.round(performance.now() - t0) });
    }
    const exe = await runLLVM(link("main.o", "main.wasm"), { cpp, "main.o": obj["main.o"] }, how);
    ms = Math.round(performance.now() - t0);
    post({ type: "compiled", id, ok: true, wasm: exe["main.wasm"], log, ms }, [exe["main.wasm"].buffer]);
  } catch (e) {
    const normal = typeof e.code === "number" && log;   // the compiler ended by itself and said why
    post({ type: "compiled", id, ok: false, log: log || String(e && e.message || e), ms: Math.round(performance.now() - t0), broken: !normal });
  }
}

self.onmessage = (event) => {
  const m = event.data;
  loading = loading || load().catch((e) => { post({ type: "failed", message: String(e && e.message || e) }); throw e; });
  if (m.op === "compile") { loading.then(() => compile(m.id, m.code), () => { /* "failed" has been sent */ }); }
  else { loading.catch(() => {}); }
};
