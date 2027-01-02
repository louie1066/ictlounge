/* C++ for the page: the C++ Editor and the C++ courses use window.CppRun. Compiling happens in js/cpp-compile-worker.js and running in
   js/cpp-worker.js, both in the visitor's browser. Code is never uploaded.

   Parts of this file:
   1. Can this browser do it?
   2. The compiler: one worker for the page. load(), compile(), and a new worker if the compiler breaks
   3. Reading what the compiler said: a list of { line, column, level, text, fix }
   4. Running: run() shows text as it comes, asks for input, and stops at a time limit or with stop()

   CppRun.supported()                      true or false
   CppRun.load(onState)                    onState({ state: "download" | "starting" | "ready", loaded, total })
   CppRun.compile(code)                    -> { ok, module, messages, log, ms }
   CppRun.run(module, options)             -> { end: "done" | "crash" | "stopped" | "time" | "input", code, crash, files, ms, out }
       options: inputs: [...]   lines that are already typed. Without ask, the input ends after them
                echo: function (text)   Submit: gets each typed line as the program reads it. A program that wants more lines than inputs has
                                        is stopped, with end "input"
                ask: function (answer) { ... answer("text") }   called when the program waits for a line
                write: function (text, isError), files: { name: text }, limit: milliseconds of running (waiting for the learner does not count)
   CppRun.stop() */
(function (G) {
  "use strict";
  var BASE = document.currentScript.src.replace(/[^\/]*$/, ""), V = "?v=2";   // raise V when a worker changes

  /* ---------- 1. Can this browser do it? ---------- */
  // A tiny program with the newest part that we need (try_table, for exceptions): Chrome and Edge 137, Firefox 131, Safari 18.4
  var PROBE = new Uint8Array([0, 97, 115, 109, 1, 0, 0, 0, 1, 4, 1, 96, 0, 0, 3, 2, 1, 0, 10, 8, 1, 6, 0, 31, 64, 0, 11, 11]);
  function supported() {
    try { return typeof DecompressionStream !== "undefined" && typeof Worker !== "undefined" && WebAssembly.validate(PROBE); } catch (e) { return false; }
  }

  /* ---------- 2. The compiler ---------- */
  var worker = null, ready = null, listeners = [], waiting = {}, count = 0, lastCode = null, lastResult = null;
  function tell(s) { listeners.forEach(function (fn) { fn(s); }); }
  function load(onState) {
    if (onState) { listeners.push(onState); }
    if (ready) { ready.then(function () { if (onState) { onState({ state: "ready" }); } }, function () {}); return ready; }
    if (!supported()) { return Promise.reject(new Error("old browser")); }
    worker = new Worker(BASE + "cpp-compile-worker.js" + V, { type: "module" });
    ready = new Promise(function (ok, no) {
      function fail(message) {
        var w = waiting;
        waiting = {}; ready = null;
        if (worker) { worker.terminate(); worker = null; }
        no(new Error(message));
        Object.keys(w).forEach(function (id) { w[id].no(new Error(message)); });
      }
      worker.onerror = function (e) { fail(e.message || "The compiler could not start."); };
      worker.onmessage = function (e) {
        var m = e.data;
        if (m.type === "progress") { tell({ state: "download", loaded: m.loaded, total: m.total }); }
        else if (m.type === "starting") { tell({ state: "starting" }); }
        else if (m.type === "ready") { tell({ state: "ready", ms: m.ms }); ok(m.ms); }
        else if (m.type === "failed") { fail(m.message); }
        else if (m.type === "compiled" && waiting[m.id]) {
          var job = waiting[m.id];
          delete waiting[m.id];
          if (m.broken) { worker.terminate(); worker = null; ready = null; job.no(new Error(m.log)); return; }   // the next compile starts a new worker
          job.ok(m);
        }
      };
      worker.postMessage({ op: "load" });
    });
    return ready;
  }
  function compile(code) {
    if (code === lastCode) { return Promise.resolve(lastResult); }   // not changed: no need to compile again
    return load().then(function () {
      return new Promise(function (ok, no) {
        var id = ++count;
        waiting[id] = { ok: ok, no: no };
        worker.postMessage({ op: "compile", id: id, code: code });
      });
    }).then(function (m) {
      var result = { ok: m.ok, module: null, messages: read(m.log), log: m.log, ms: m.ms };
      return (m.ok ? WebAssembly.compile(m.wasm) : Promise.resolve(null)).then(function (module) {
        result.module = module;
        lastCode = code; lastResult = result;
        return result;
      });
    });
  }

  /* ---------- 3. What the compiler said ---------- */
  // "main.cpp:4:16: error: expected ';' at end of declaration". A mistake inside a library header is put at the learner's line that led to it.
  function read(log) {
    var list = [], lines = log.split("\n"), from = 0;
    lines.forEach(function (row) {
      var m = /^(.+?):(\d+):(\d+): (fatal error|error|warning|note): (.*)$/.exec(row), link = /^wasm-ld: error: (.*)$/.exec(row);
      if (m) {
        var mine = m[1] === "main.cpp", level = m[4] === "fatal error" ? "error" : m[4], last = list[list.length - 1];
        if (level === "note") {
          if (last && last.library && !last.placed && mine) { last.line = +m[2]; last.column = +m[3]; last.placed = true; }
          return;
        }
        var text = m[5].replace(/ \[-W[^\]]*\]$/, "");
        list.push({ line: mine ? +m[2] : from, column: mine ? +m[3] : 0, level: level, text: text, library: !mine });
        from = 0;
      } else if (link) { list.push({ line: 0, column: 0, level: "error", text: link[1], link: true }); }
      else {
        m = /^In file included from main\.cpp:(\d+):/.exec(row);
        if (m) { from = +m[1]; }
      }
    });
    // One mistake in the learner's line can give many library errors. Only the first one is useful.
    return list.filter(function (m, i) { return !m.library || !list.slice(0, i).some(function (x) { return x.level === m.level && (x.library || x.line === m.line); }); });
  }

  /* ---------- 4. Running ---------- */
  var active = null;
  function stop() { if (active) { active("stopped"); } }
  function run(module, o) {
    stop();
    return new Promise(function (done) {
      var inputs = (o.inputs || []).slice(), w = null, timer = null, out = "", used = 0, began = 0, sent = 0, over = false;
      var seed = (Math.random() * 4294967296) >>> 0, start = Date.now(), t0 = performance.now();
      function finish(end, m) {
        if (over) { return; }
        over = true; active = null;
        clearTimeout(timer);
        if (w) { w.terminate(); }
        m = m || {};
        done({ end: end, code: m.code || 0, crash: m.crash || null, files: m.files || {}, ms: Math.round(performance.now() - t0), out: out });
      }
      active = finish;
      function go() {
        if (w) { w.terminate(); }
        w = new Worker(BASE + "cpp-worker.js" + V);
        w.onerror = function (e) { finish("crash", { crash: { kind: "other", line: 0, text: e.message || "" } }); };
        w.onmessage = function (e) {
          var m = e.data;
          if (over) { return; }
          if (m.type === "out") {
            m.parts.forEach(function (p) { if (!p[0]) { o.echo(p[1]); return; } out += p[1]; if (o.write) { o.write(p[1], p[0] === 2); } });
          } else if (m.type === "need") {
            if (!o.ask) { finish("input"); return; }
            clearTimeout(timer);
            used += performance.now() - began;
            sent = m.sent;
            o.ask(function (text) { if (!over) { inputs.push(String(text)); go(); } });
          } else { finish(m.crash ? "crash" : "done", m); }
        };
        began = performance.now();
        if (o.limit) { timer = setTimeout(function () { finish("time"); }, Math.max(1000, o.limit - used)); }
        w.postMessage({ module: module, inputs: inputs, files: o.files || {}, seed: seed, start: start, skip: sent, waits: !!(o.ask || o.echo), echo: !!o.echo });
      }
      go();
    });
  }

  G.CppRun = { supported: supported, load: load, compile: compile, run: run, stop: stop, read: read, running: function () { return !!active; } };
}(window));
