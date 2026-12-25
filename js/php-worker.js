/* PHP Basic course: runs real PHP 8.5 (js/vendor/php, WebAssembly) in this Web Worker, so slow code never freezes the page.
   The page (js/php-run.js) ends this worker with terminate() on Stop or at its time limit: PHP code cannot block that.

   Why this is safe:
   - A worker has no web page, no localStorage and no cookies.
   - Once PHP has loaded, and before any learner code runs, lock() removes every global that is not in KEEP: fetch, indexedDB,
     caches, navigator, WebSocket, importScripts, postMessage and the rest. A new browser feature is removed too, because the
     list says what stays, not what goes.
   - PHP's own way into JavaScript (the Vrzno extension) is given an empty object in js/vendor/php/php8.5.js, and its functions
     are switched off in php.ini below.
   - PHP's files (/www) exist only in this worker's memory.

   Messages in:  { op: "load", module }  module: compiled PHP from an earlier worker on this page (then nothing is downloaded)
                 { op: "run", id, files: { "index.php": "..." }, main, query, body, method, keep }  query and body: the raw text of a form
                 ("game=Maze&qty=2"), read by PHP itself. keep: leave files made by the last run
   Messages out: { type: "progress", loaded, total }, { type: "starting" }, { type: "module", module }, { type: "ready", ms, version },
                 { type: "failed", message }, { type: "flood", id, html }, { type: "done", id, html, log, ms, memory, broken } */
importScripts("vendor/php/php8.5.js" + self.location.search);
(function () {
  "use strict";
  // SIZE: from scripts/make_php_engine.py. V: change it whenever that script makes a new file, so browsers fetch the new one.
  var SIZE = 4061132, V = "8.5.2-1", CACHE = "computelounge-php";
  var MAX_OUT = 500000;   // characters of HTML from one run, then the run is stopped (an endless loop with echo)
  var INI = [
    "display_errors=1", "log_errors=1", "error_reporting=32767", "fatal_error_backtraces=0",
    "opcache.enable=0", "allow_url_fopen=0", "allow_url_include=0", "date.timezone=UTC", "default_charset=UTF-8", "open_basedir=/www:/cl",
    "disable_functions=vrzno_eval,vrzno_run,vrzno_timeout,vrzno_await,vrzno_env,vrzno_shared,vrzno_import,vrzno_target,vrzno_zval,dl"
  ].join("\n") + "\n";
  var post = self.postMessage.bind(self), now = performance.now.bind(performance), decoder = new TextDecoder();
  var php = null, out = [], log = [], flood = 0, current = 0, used = false;

  function fail(message) { post({ type: "failed", message: message }); }

  /* ---------- Getting PHP: from the browser's cache, or a download with progress ---------- */

  function url() { return new URL("vendor/php/php8.5.wasm.gz?v=" + V, self.location.href).href; }
  function openCache() {   // missing on an http page, refused in some private windows: then PHP downloads again next time
    try { return typeof caches === "undefined" ? Promise.resolve(null) : caches.open(CACHE).catch(function () { return null; }); }
    catch (e) { return Promise.resolve(null); }
  }
  function download() {
    return fetch(url()).then(function (r) {
      if (!r.ok || !r.body) { throw new Error("status " + r.status); }
      var reader = r.body.getReader(), parts = [], got = 0, shown = 0;
      return (function pump() {
        return reader.read().then(function (step) {
          if (step.done) {
            var all = new Uint8Array(got), at = 0;
            parts.forEach(function (p) { all.set(p, at); at += p.length; });
            return all;
          }
          parts.push(step.value);
          got += step.value.length;
          if (got - shown > 65536) { shown = got; post({ type: "progress", loaded: Math.min(got, SIZE), total: SIZE }); }
          return pump();
        });
      }());
    });
  }
  function bytes() {
    return openCache().then(function (cache) {
      return (cache ? cache.match(url()).catch(function () { return null; }) : Promise.resolve(null)).then(function (hit) {
        if (hit) { return hit.arrayBuffer().then(function (b) { return new Uint8Array(b); }); }
        return download().then(function (all) {
          if (cache) {   // drop copies of older versions, then keep this one
            cache.keys().then(function (keys) { return Promise.all(keys.map(function (k) { return cache.delete(k); })); })
              .then(function () { return cache.put(url(), new Response(all, { headers: { "Content-Type": "application/octet-stream" } })); })
              .catch(function () { /* not saved: it downloads again next visit */ });
          }
          return all;
        });
      });
    });
  }
  // Unzips and compiles at the same time, so a phone never holds the whole 16 MB file. Some servers unzip .gz files on the way.
  function compile(data) {
    var gz = data[0] === 0x1f && data[1] === 0x8b;
    if (!gz) { return WebAssembly.compile(data); }
    if (typeof DecompressionStream === "undefined") { return Promise.reject(new Error("old browser")); }
    function unzipped() {
      return new Response(new Blob([data]).stream().pipeThrough(new DecompressionStream("gzip")), { headers: { "Content-Type": "application/wasm" } });
    }
    return WebAssembly.compileStreaming(unzipped()).catch(function () {
      return unzipped().arrayBuffer().then(function (b) { return WebAssembly.compile(b); });
    });
  }

  /* ---------- Locking the worker ---------- */

  var KEEP = {};
  ("Object Function Array Number Boolean String Symbol BigInt Math JSON Reflect Proxy Date RegExp Promise Map Set WeakMap WeakSet WeakRef " +
    "FinalizationRegistry Error AggregateError EvalError RangeError ReferenceError SyntaxError TypeError URIError Iterator " +
    "ArrayBuffer SharedArrayBuffer DataView Atomics Int8Array Uint8Array Uint8ClampedArray Int16Array Uint16Array Int32Array Uint32Array " +
    "BigInt64Array BigUint64Array Float16Array Float32Array Float64Array NaN Infinity undefined globalThis parseInt parseFloat isNaN isFinite " +
    "encodeURIComponent decodeURIComponent encodeURI decodeURI escape unescape WebAssembly TextDecoder TextEncoder URL performance crypto console " +
    "setTimeout clearTimeout setInterval clearInterval queueMicrotask self constructor onmessage addEventListener removeEventListener dispatchEvent " +
    "Event EventTarget MessageEvent PHP CL_EMPTY CL_OFF").split(" ").forEach(function (k) { KEEP[k] = true; });
  function lock() {
    var left = [];
    for (var o = self; o && o !== Object.prototype; o = Object.getPrototypeOf(o)) {
      Object.getOwnPropertyNames(o).forEach(function (name) {
        if (KEEP[name]) { return; }
        try { delete o[name]; } catch (e) { /* covered below */ }
      });
    }
    // Anything that could not be deleted is covered with undefined
    for (o = self; o && o !== Object.prototype; o = Object.getPrototypeOf(o)) {
      Object.getOwnPropertyNames(o).forEach(function (name) {
        if (KEEP[name]) { return; }
        try { Object.defineProperty(self, name, { value: undefined, writable: false, configurable: false }); } catch (e) { /* checked next */ }
        if (self[name] !== undefined) { left.push(name); }
      });
    }
    var off = function () { throw new Error("switched off"); };
    self.eval = off;
    [function () {}, async function () {}, function* () {}, async function* () {}].forEach(function (f) {
      Object.defineProperty(Object.getPrototypeOf(f), "constructor", { value: off, writable: false, configurable: false });
    });
    self.Function = off;
    return left.filter(function (name) { return /fetch|request|socket|event ?source|transport|indexeddb|caches|cookie|import|worker|channel|postmessage|navigator|file/i.test(name); });
  }

  /* ---------- Starting PHP ---------- */

  function byteTo(list, isOut) {
    return function (b) {
      if (b === null || b === undefined) { return; }
      list.push(b);
      if (isOut && list.length > MAX_OUT && !flood) {   // tell the page at once: it ends this worker
        flood = 1;
        post({ type: "flood", id: current, html: text(list.slice(0, 20000)) });
      }
      if (flood) { list.length = 0; }
    };
  }
  function text(list) { return decoder.decode(new Uint8Array(list)); }

  function start(module) {
    var t0 = now();
    return self.PHP({
      stdin: function () { return null; },
      stdout: byteTo(out, true),
      stderr: byteTo(log, false),
      locateFile: function (path) { return path === "libxml2.so" ? "data:," : undefined; },
      instantiateWasm: function (imports, done) {
        WebAssembly.instantiate(module, imports).then(function (inst) { done(inst, module); }).catch(function () { fail("memory"); });
        return {};
      }
    }).then(function (m) {
      php = m;
      return php.ccall("pib_storage_init", "number", [], [], { async: true });
    }).then(function () {
      php.FS.writeFile("/php.ini", INI);
      return php.ccall("pib_init", "number", ["string"], ["embed"], { async: true });
    }).then(function () {
      var left = lock();
      if (left.length) { fail("lock " + left.join(" ")); return; }
      post({ type: "ready", ms: Math.round(now() - t0), version: "8.5" });
    });
  }

  /* ---------- One run ---------- */

  function wipe(dir) {
    var FS = php.FS;
    if (!FS.analyzePath(dir).exists) { FS.mkdir(dir); return; }
    FS.readdir(dir).forEach(function (name) {
      if (name === "." || name === "..") { return; }
      var path = dir + "/" + name;
      if (FS.isDir(FS.stat(path).mode)) { wipe(path); FS.rmdir(path); } else { FS.unlink(path); }
    });
  }
  function write(name, code) {
    if (!/^[A-Za-z0-9_-]+(\/[A-Za-z0-9_-]+)*\.[a-z]+$/.test(name)) { return; }
    var parts = name.split("/"), dir = "/www";
    parts.slice(0, -1).forEach(function (p) { dir += "/" + p; if (!php.FS.analyzePath(dir).exists) { php.FS.mkdir(dir); } });
    php.FS.writeFile("/www/" + name, String(code));
  }
  function run(d) {
    var t0 = now(), broken = false, main = String(d.main || "index.php");
    current = d.id;
    out.length = 0;
    log.length = 0;
    flood = 0;
    try {
      if (!d.keep || !php.FS.analyzePath("/www").exists) { wipe("/www"); }
      wipe("/cl");
      Object.keys(d.files || {}).forEach(function (name) { write(name, d.files[name]); });
      php.FS.writeFile("/cl/in.json", JSON.stringify({ query: String(d.query || ""), body: String(d.body || ""), method: d.method === "POST" ? "POST" : "GET", main: main }));
    } catch (e) {
      post({ type: "done", id: d.id, html: "", log: "", ms: 0, memory: 0, broken: true });
      return;
    }
    // Superglobals only, so the learner's page starts with no variables of ours
    var code = "?><?php ini_set('html_errors', '1'); chdir('/www'); $_SERVER['cl'] = json_decode(file_get_contents('/cl/in.json'), true); " +
      "$_GET = $_POST = []; parse_str($_SERVER['cl']['query'], $_GET); parse_str($_SERVER['cl']['body'], $_POST); $_REQUEST = $_POST + $_GET; $_SERVER['REQUEST_METHOD'] = $_SERVER['cl']['method']; " +
      "$_SERVER['PHP_SELF'] = $_SERVER['SCRIPT_NAME'] = '/' . $_SERVER['cl']['main']; $_SERVER['QUERY_STRING'] = $_SERVER['cl']['query']; " +
      "$_SERVER['cl'] = '/www/' . $_SERVER['cl']['main']; require (function () { $f = $_SERVER['cl']; unset($_SERVER['cl']); return $f; })();";
    // When memory runs out PHP ends with an exception here, so the call is made inside a promise
    Promise.resolve().then(function () { return php.ccall("pib_run", "number", ["string"], [code], { async: true }); }).catch(function () { broken = true; }).then(function () {
      // The refresh ends the PHP request: it sends the last output, and clears every variable and function for the next run
      if (broken) { return null; }
      php.FS.chdir("/");   // PHP looks for its settings (php.ini) in the folder it is in
      return php.ccall("pib_refresh", "number", [], [], { async: true });
    }).catch(function () { broken = true; }).then(function () {
      if (flood) { return; }
      post({ type: "done", id: d.id, html: text(out), log: text(log), ms: Math.round(now() - t0), memory: php.HEAPU8 ? php.HEAPU8.length : 0, broken: broken });
    });
  }

  self.onmessage = function (e) {
    var d = e.data || {};
    if (d.op === "run") { if (php) { run(d); } return; }
    if (d.op !== "load" || used) { return; }
    used = true;
    (d.module ? Promise.resolve(d.module) : bytes().then(function (data) {
      post({ type: "starting" });
      return compile(data);
    }).then(function (module) {
      try { post({ type: "module", module: module }); } catch (err) { /* this browser cannot share it: the next worker compiles again */ }
      return module;
    })).then(start).catch(function (err) {
      fail(err && err.message === "old browser" ? "old" : /status|fetch|network|load failed/i.test(String(err && err.message)) ? "network" : /memory/i.test(String(err && err.message)) ? "memory" : "start " + (err && err.message));
    });
  };
}());
