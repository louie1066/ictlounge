/* PHP Basic, and PHP and SQL: runs real PHP 8.5 (js/vendor/php, WebAssembly) in this Web Worker, so slow code never freezes the page.
   The page (js/php-run.js) ends this worker with terminate() on Stop or at its time limit: PHP code cannot block that.

   Why this is safe:
   - A worker has no web page, no localStorage and no cookies.
   - Once PHP has loaded, and before any learner code runs, lock() removes every global that is not in KEEP: fetch, indexedDB,
     caches, navigator, WebSocket, importScripts, postMessage and the rest. A new browser feature is removed too, because the
     list says what stays, not what goes.
   - PHP's own way into JavaScript (the Vrzno extension) is given an empty object in js/vendor/php/php8.5.js, and its functions
     are switched off in php.ini below.
   - PHP's files (/www) exist only in this worker's memory. That includes the database: each Run starts with a fresh copy.
   - PHP cannot load a library that learner code has made: js/vendor/php/php8.5.js takes only the ones in LIBS.

   Messages in:  { op: "load", module, db }  module: compiled files from an earlier worker on this page (then nothing is downloaded). db: true to
                 load the database part (SQLite, used from PHP with PDO) too
                 { op: "run", id, files: { "index.php": "..." }, main, query, body, method, keep, data }  query and body: the raw text of a form
                 ("game=Maze&qty=2"), read by PHP itself. keep: leave files made by the last run.
                 cookies: { name: value } from the pretend browser
                 data: { "shop.db": Uint8Array }  database files. With keep, only the ones that are missing are written
   Messages out: { type: "progress", loaded, total }, { type: "starting" }, { type: "module", module }, { type: "ready", ms, version },
                 { type: "failed", message }, { type: "flood", id, html }, { type: "done", id, html, log, ms, memory, broken, db, headers, status }
                 headers, status: what the page set with header(), setcookie() or session_start(), such as ["Location: index.php"] and 302
                 db (only when the database part is loaded): what is in the database files after the run, see READ below */
importScripts("vendor/php/php8.5.js" + self.location.search);
(function () {
  "use strict";
  // size: from scripts/make_php_engine.py. v: change it whenever that script makes a new file, so browsers fetch the new one.
  var PHP_FILE = { name: "php8.5.wasm", size: 4061132, v: "8.5.2-1" }, CACHE = "computelounge-php";
  var LIBS = [{ name: "libsqlite3.so", size: 940825, v: "3.46.1-1" }, { name: "php8.5-pdo-sqlite.so", size: 16826, v: "8.5.2-1" }];
  var MAX_OUT = 500000;   // characters of HTML from one run, then the run is stopped (an endless loop with echo)
  var INI = [
    "display_errors=1", "log_errors=1", "error_reporting=32767", "fatal_error_backtraces=0",
    "opcache.enable=0", "allow_url_fopen=0", "allow_url_include=0", "date.timezone=UTC", "default_charset=UTF-8", "open_basedir=/www:/cl", "session.save_path=/www/.sessions",
    "disable_functions=vrzno_eval,vrzno_run,vrzno_timeout,vrzno_await,vrzno_env,vrzno_shared,vrzno_import,vrzno_target,vrzno_zval,dl"
  ].join("\n") + "\n";
  var post = self.postMessage.bind(self), now = performance.now.bind(performance), decoder = new TextDecoder();
  var php = null, out = [], log = [], flood = 0, current = 0, used = false, hasDb = false;

  function fail(message) { post({ type: "failed", message: message }); }

  /* ---------- Getting PHP: from the browser's cache, or a download with progress ---------- */

  function url(file) { return new URL("vendor/php/" + file.name + ".gz?v=" + file.v, self.location.href).href; }
  function openCache() {   // missing on an http page, refused in some private windows: then PHP downloads again next time
    try { return typeof caches === "undefined" ? Promise.resolve(null) : caches.open(CACHE).catch(function () { return null; }); }
    catch (e) { return Promise.resolve(null); }
  }
  var loaded = 0, total = 0, shown = 0;   // bytes of every file that is downloading, for one progress bar
  function download(file) {
    total += file.size;
    return fetch(url(file)).then(function (r) {
      if (!r.ok || !r.body) { throw new Error("status " + r.status); }
      var reader = r.body.getReader(), parts = [], got = 0;
      return (function pump() {
        return reader.read().then(function (step) {
          if (step.done) {
            var all = new Uint8Array(got), at = 0;
            parts.forEach(function (p) { all.set(p, at); at += p.length; });
            return all;
          }
          parts.push(step.value);
          got += step.value.length;
          loaded += step.value.length;
          if (loaded - shown > 65536) { shown = loaded; post({ type: "progress", loaded: Math.min(loaded, total), total: total }); }
          return pump();
        });
      }());
    });
  }
  function bytes(file) {
    var at = url(file);
    return openCache().then(function (cache) {
      return (cache ? cache.match(at).catch(function () { return null; }) : Promise.resolve(null)).then(function (hit) {
        if (hit) { return hit.arrayBuffer().then(function (b) { return new Uint8Array(b); }); }
        return download(file).then(function (all) {
          if (cache) {   // drop copies of older versions, then keep this one
            cache.keys().then(function (keys) { return Promise.all(keys.filter(function (k) { return k.url.split("?")[0] === at.split("?")[0]; }).map(function (k) { return cache.delete(k); })); })
              .then(function () { return cache.put(at, new Response(all, { headers: { "Content-Type": "application/octet-stream" } })); })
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

  // The files this page needs, compiled: { php, libs: { "libsqlite3.so": module, ... } }
  function getAll(db) {
    return Promise.all([PHP_FILE].concat(db ? LIBS : []).map(bytes)).then(function (all) {
      post({ type: "starting" });
      return Promise.all(all.map(compile));
    }).then(function (modules) {
      var libs = {};
      modules.slice(1).forEach(function (m, k) { libs[LIBS[k].name] = m; });
      return { php: modules[0], libs: libs };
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

  function start(compiled, db) {
    var t0 = now(), module = compiled.php;
    hasDb = !!db;
    return self.PHP({
      clLibs: compiled.libs,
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
      php.FS.writeFile("/php.ini", INI + (hasDb ? "extension=php8.5-pdo-sqlite.so\n" : ""));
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
  // Reads the database files after a run, in a PHP run of its own: [{ file, tables: [{ name, columns, rows, count }] }]. rows: 300 at most.
  // tables is [] for a file with no tables, which is what a wrong file name makes. error: the file is not a database, or it is damaged
  var READ = "?><?php (function () { $out = []; foreach (glob('/www/*') as $f) { if (!is_file($f)) { continue; } " +
    "if (filesize($f) && file_get_contents($f, false, null, 0, 15) !== 'SQLite format 3' || !filesize($f) && !preg_match('/\\.(db|sqlite3?)$|\\/[^.]*$/', $f)) { continue; } " +
    "$one = ['file' => basename($f), 'tables' => []]; try { $db = new PDO('sqlite:' . $f); " +
    "foreach ($db->query(\"SELECT name FROM sqlite_master WHERE type = 'table' AND name NOT LIKE 'sqlite~_%' ESCAPE '~' ORDER BY rootpage LIMIT 20\")->fetchAll(PDO::FETCH_COLUMN) as $t) { " +
    "$q = '\"' . str_replace('\"', '\"\"', $t) . '\"'; " +
    "$one['tables'][] = ['name' => $t, 'columns' => array_column($db->query(\"PRAGMA table_info($q)\")->fetchAll(PDO::FETCH_ASSOC), 'name'), " +
    "'count' => $db->query(\"SELECT COUNT(*) FROM $q\")->fetchColumn(), " +
    "'rows' => array_map(fn($r) => array_map(fn($v) => is_string($v) ? substr($v, 0, 500) : $v, $r), $db->query(\"SELECT * FROM $q LIMIT 300\")->fetchAll(PDO::FETCH_NUM))]; } " +
    "} catch (Throwable $e) { $one['error'] = $e->getMessage(); } $out[] = $one; } " +
    "file_put_contents('/cl/db.json', json_encode($out, JSON_INVALID_UTF8_SUBSTITUTE | JSON_PARTIAL_OUTPUT_ON_ERROR)); })();";
  function pib(code) {   // one PHP request: run the code, then end the request. That sends the last output, and clears every variable and function
    return php.ccall("pib_run", "number", ["string"], [code], { async: true }).then(function () {
      php.FS.chdir("/");   // PHP looks for its settings (php.ini) in the folder it is in
      return php.ccall("pib_refresh", "number", [], [], { async: true });
    });
  }
  function readDb() {
    return pib(READ).then(function () { return JSON.parse(php.FS.readFile("/cl/db.json", { encoding: "utf8" })); });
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
      if (!php.FS.analyzePath("/www/.sessions").exists) { php.FS.mkdir("/www/.sessions"); }   // a dot: the Database tab does not look there
      Object.keys(d.data || {}).forEach(function (name) { if (/^\w+\.db$/.test(name) && !php.FS.analyzePath("/www/" + name).exists) { php.FS.writeFile("/www/" + name, d.data[name]); } });
      Object.keys(d.files || {}).forEach(function (name) { write(name, d.files[name]); });
      php.FS.writeFile("/cl/in.json", JSON.stringify({ query: String(d.query || ""), body: String(d.body || ""), method: d.method === "POST" ? "POST" : "GET", main: main, cookies: d.cookies || {} }));
    } catch (e) {
      post({ type: "done", id: d.id, html: "", log: "", ms: 0, memory: 0, broken: true });
      return;
    }
    // Superglobals only, so the learner's page starts with no variables of ours
    var code = "?><?php ini_set('html_errors', '1'); chdir('/www'); $_SERVER['cl'] = json_decode(file_get_contents('/cl/in.json'), true); $_COOKIE = $_SERVER['cl']['cookies']; " +
      // Writes down the headers when the request ends. An object, because in this build a shutdown function does not run after exit. It also saves the session, which PHP would damage after exit
      "new class { static $me; function __construct() { self::$me = $this; } function __destruct() { if (session_status() === PHP_SESSION_ACTIVE) { session_write_close(); } file_put_contents('/cl/out.json', json_encode(['headers' => headers_list(), 'status' => http_response_code()], JSON_INVALID_UTF8_SUBSTITUTE)); } }; " +
      "$_GET = $_POST = []; parse_str($_SERVER['cl']['query'], $_GET); parse_str($_SERVER['cl']['body'], $_POST); $_REQUEST = $_POST + $_GET; $_SERVER['REQUEST_METHOD'] = $_SERVER['cl']['method']; " +
      "$_SERVER['PHP_SELF'] = $_SERVER['SCRIPT_NAME'] = '/' . $_SERVER['cl']['main']; $_SERVER['QUERY_STRING'] = $_SERVER['cl']['query']; " +
      "$_SERVER['cl'] = '/www/' . $_SERVER['cl']['main']; require (function () { $f = $_SERVER['cl']; unset($_SERVER['cl']); return $f; })();";
    // When memory runs out PHP ends with an exception here, so the call is made inside a promise
    Promise.resolve().then(function () { return pib(code); }).catch(function () { broken = true; }).then(function () {
      if (flood) { return; }
      var done = { type: "done", id: d.id, html: text(out), log: text(log), ms: Math.round(now() - t0), memory: 0, broken: broken, headers: [], status: 200 };
      try { var sent = JSON.parse(php.FS.readFile("/cl/out.json", { encoding: "utf8" })); done.headers = sent.headers; done.status = sent.status || 200; } catch (e) { /* PHP stopped before it could say */ }
      return (hasDb && !broken ? readDb().then(function (db) { done.db = db; }).catch(function () { done.db = null; }) : Promise.resolve()).then(function () {
        done.memory = php.HEAPU8 ? php.HEAPU8.length : 0;
        post(done);
      });
    });
  }

  self.onmessage = function (e) {
    var d = e.data || {};
    if (d.op === "run") { if (php) { run(d); } return; }
    if (d.op !== "load" || used) { return; }
    used = true;
    (d.module ? Promise.resolve(d.module) : getAll(d.db).then(function (compiled) {
      try { post({ type: "module", module: compiled }); } catch (err) { /* this browser cannot share it: the next worker compiles again */ }
      return compiled;
    })).then(function (compiled) { return start(compiled, d.db); }).catch(function (err) {
      fail(err && err.message === "old browser" ? "old" : /status|fetch|network|load failed/i.test(String(err && err.message)) ? "network" : /memory/i.test(String(err && err.message)) ? "memory" : "start " + (err && err.message));
    });
  };
}());
