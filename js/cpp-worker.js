/* C++ engine, part 2 of 2: runs a finished C++ program in this Web Worker. js/cpp-run.js ends the worker on Stop: a program cannot block that.

   Why this is safe: a compiled program can use only the functions in "system" below. They reach the text box, a pretend clock, random numbers
   and files in this worker's memory. There is no way from here to the page, its storage, cookies or the network.

   Typing: a program cannot wait for the keyboard without freezing. So when it needs a line that is not typed yet, it stops here ("need").
   When the learner has typed it, js/cpp-run.js runs the program again with all the lines so far, and the text that is already on the
   screen is not sent again ("skip"). Time and random numbers are the same each time, so the program does exactly the same.

   Message in:   { module, inputs: ["Ana", ...], files: { "scores.txt": "..." or bytes }, seed, start, skip, waits, echo }
                 waits: true in the editor and for Submit (say when a line is needed). false: no more lines means the end of the input
                 echo: true for Submit: the lines from "inputs" are sent back as they are read
   Messages out: { type: "out", parts: [[1 or 2, "text"], ...] }   1 = cout, 2 = cerr, 0 = a typed line (echo)
                 { type: "need", sent }, { type: "end", code, crash, files, ms, sent }
                 crash: null, or { kind, line, text }. files: what is in the program's folder at the end */
"use strict";
var MAX_OUT = 400000;   // characters from one run, then it is stopped (an endless loop that prints)
self.onmessage = function (event) {
  var job = event.data, decoder = new TextDecoder(), encoder = new TextEncoder(), t0 = performance.now();
  var memory = null, sent = 0, out = [], lastPost = 0, crash = null, errText = "";
  var decoders = { 1: new TextDecoder(), 2: new TextDecoder() };
  /* Leaving the program from inside one of its calls. A JavaScript "throw" would be seen by the program: C++ would run its destructors, and
     catch (...) would catch it. A trap cannot be caught, so a tiny WebAssembly program with one "unreachable" makes one. */
  var why = null;
  var trap = new WebAssembly.Instance(new WebAssembly.Module(new Uint8Array([0, 97, 115, 109, 1, 0, 0, 0, 1, 4, 1, 96, 0, 0, 3, 2, 1, 0, 7, 5, 1, 1, 116, 0, 0, 10, 5, 1, 3, 0, 0, 11]))).exports.t;
  function leave(reason) { why = reason; trap(); }
  function view() { return new DataView(memory.buffer); }
  function mem() { return new Uint8Array(memory.buffer); }

  /* ---------- Text out ---------- */
  function flush() { if (out.length) { self.postMessage({ type: "out", parts: out }); out = []; } lastPost = performance.now(); }
  function show(fd, text) {
    if (!text) { return; }
    var from = Math.max(0, job.skip - sent);   // already on the screen from the run before
    sent += text.length;
    if (from < text.length) { out.push([fd, text.slice(from)]); }
    if (sent > MAX_OUT) { leave({ stop: "flood" }); }
    if (performance.now() - lastPost > 60) { flush(); }
  }
  function write(fd, bytes) {
    var text = decoders[fd].decode(bytes, { stream: true });
    if (fd === 2) {   // "@@CL kind|line|text" from scripts/cpp_engine/cl_rt.cpp is for us, not for the screen
      errText += text;
      var cut = errText.indexOf("@@CL ");
      if (cut >= 0) { text = errText.slice(0, cut); errText = errText.slice(cut); }
      else if (/@[@CL ]*$/.test(errText)) { cut = errText.search(/@[@CL ]*$/); text = errText.slice(0, cut); errText = errText.slice(cut); }
      else { text = errText; errText = ""; }
    }
    show(fd, text);
  }

  /* ---------- Text in ---------- */
  var typed = encoder.encode(job.inputs.map(function (s) { return s + "\n"; }).join("")), pos = 0, echoed = new TextDecoder();
  function readTyped(max) {
    if (pos >= typed.length) { if (job.waits) { leave({ stop: "need" }); } return typed.subarray(0, 0); }
    var end = typed.indexOf(10, pos) + 1, part = typed.subarray(pos, Math.min(end, pos + max));   // one line at a time, like a real console
    pos += part.length;
    if (job.echo) { out.push([0, echoed.decode(part, { stream: true })]); }   // Submit: show what was typed, without counting it as the program's own text
    return part;
  }

  /* ---------- Files ---------- */
  var disk = {}, open = {}, next = 4;
  Object.keys(job.files || {}).forEach(function (n) { var d = job.files[n]; d = typeof d === "string" ? encoder.encode(d) : d; disk[n] = { data: d, size: d.length }; });
  function nameAt(p, n) {
    var parts = [];
    decoder.decode(mem().slice(p, p + n)).split("/").forEach(function (s) { if (s === "..") { parts.pop(); } else if (s && s !== ".") { parts.push(s); } });
    return parts.join("/");
  }
  function put(f, at, bytes) {
    var end = at + bytes.length;
    if (end > 20000000) { leave({ stop: "flood" }); }
    if (end > f.data.length) { var bigger = new Uint8Array(Math.max(end, f.data.length * 2, 256)); bigger.set(f.data.subarray(0, f.size)); f.data = bigger; }
    f.data.set(bytes, at);
    f.size = Math.max(f.size, end);
  }
  function stat(p, kind, size) { mem().fill(0, p, p + 64); view().setUint8(p + 16, kind); view().setBigUint64(p + 24, 1n, true); view().setBigUint64(p + 32, BigInt(size), true); return 0; }

  /* ---------- Time and random numbers: the same each time the program is run again ---------- */
  var tick = 0, s = job.seed >>> 0;
  function random() { s = (s + 0x6D2B79F5) >>> 0; var t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return (t ^ t >>> 14) >>> 0; }

  var BADF = 8, NOENT = 44, EXIST = 20, INVAL = 28, SPIPE = 70, NOSYS = 52;
  var system = {
    fd_write: function (fd, list, n, done) {
      var t = 0, f = open[fd];
      if (fd !== 1 && fd !== 2 && !f) { return BADF; }
      for (var i = 0; i < n; i++) {
        var v = view(), p = v.getUint32(list + i * 8, true), len = v.getUint32(list + i * 8 + 4, true), b = mem().slice(p, p + len);
        if (f) { if (f.append) { f.pos = f.file.size; } put(f.file, f.pos, b); f.pos += len; } else { write(fd, b); }
        t += len;
      }
      view().setUint32(done, t, true);
      return 0;
    },
    fd_read: function (fd, list, n, done) {
      var t = 0, f = open[fd];
      if (fd !== 0 && !f) { return BADF; }
      for (var i = 0; i < n; i++) {
        var v = view(), p = v.getUint32(list + i * 8, true), len = v.getUint32(list + i * 8 + 4, true), b;
        if (!len) { continue; }
        if (f) { b = f.file.data.subarray(f.pos, Math.min(f.file.size, f.pos + len)); f.pos += b.length; }
        else if (t) { break; }
        else { b = readTyped(len); }
        mem().set(b, p);
        t += b.length;
        if (b.length < len) { break; }
      }
      view().setUint32(done, t, true);
      return 0;
    },
    fd_seek: function (fd, offset, from, at) {
      var f = open[fd];
      if (!f) { return fd < 3 ? SPIPE : BADF; }
      var to = Number(offset) + (from === 1 ? f.pos : from === 2 ? f.file.size : 0);
      if (to < 0) { return INVAL; }
      f.pos = to;
      view().setBigUint64(at, BigInt(to), true);
      return 0;
    },
    fd_tell: function (fd, at) { if (!open[fd]) { return BADF; } view().setBigUint64(at, BigInt(open[fd].pos), true); return 0; },
    fd_close: function (fd) { delete open[fd]; return 0; },
    fd_fdstat_get: function (fd, p) {
      if (fd > 3 && !open[fd]) { return BADF; }
      mem().fill(0, p, p + 24);
      view().setUint8(p, fd < 3 ? 2 : fd === 3 ? 3 : 4);
      if (open[fd] && open[fd].append) { view().setUint16(p + 2, 1, true); }
      var rights = fd < 3 ? 0x1fffffffn & ~0x24n : 0x1fffffffn;   // the console cannot seek or tell: this is how the C library knows it is a console
      view().setBigUint64(p + 8, rights, true);
      view().setBigUint64(p + 16, 0x1fffffffn, true);
      return 0;
    },
    fd_fdstat_set_flags: function () { return 0; },
    fd_filestat_get: function (fd, p) { var f = open[fd]; return f ? stat(p, 4, f.file.size) : fd < 3 ? stat(p, 2, 0) : fd === 3 ? stat(p, 3, 0) : BADF; },
    fd_filestat_set_size: function (fd, size) { var f = open[fd]; if (!f) { return BADF; } f.file.size = Math.min(f.file.size, Number(size)); return 0; },
    fd_sync: function () { return 0; },
    fd_prestat_get: function (fd, p) { if (fd !== 3) { return BADF; } view().setUint32(p, 0, true); view().setUint32(p + 4, 1, true); return 0; },
    fd_prestat_dir_name: function (fd, p) { mem()[p] = 47; return 0; },
    path_open: function (dir, look, p, n, how, rights, more, flags, at) {
      var name = nameAt(p, n), file = disk[name];
      if (!name || how & 2) { return NOENT; }
      if (!file) { if (!(how & 1)) { return NOENT; } file = disk[name] = { data: new Uint8Array(0), size: 0 }; }
      else if (how & 4) { return EXIST; }
      if (how & 8) { file.size = 0; }
      open[next] = { file: file, pos: 0, append: !!(flags & 1) };
      view().setUint32(at, next++, true);
      return 0;
    },
    path_filestat_get: function (dir, look, p, n, at) { var name = nameAt(p, n); return !name ? stat(at, 3, 0) : disk[name] ? stat(at, 4, disk[name].size) : NOENT; },
    path_unlink_file: function (dir, p, n) { var name = nameAt(p, n); if (!disk[name]) { return NOENT; } delete disk[name]; return 0; },
    path_rename: function (d1, p1, n1, d2, p2, n2) { var a = nameAt(p1, n1), b = nameAt(p2, n2); if (!disk[a]) { return NOENT; } if (a !== b) { disk[b] = disk[a]; delete disk[a]; } return 0; },
    clock_res_get: function (id, p) { view().setBigUint64(p, 1000n, true); return 0; },
    clock_time_get: function (id, precision, p) { tick += 1; view().setBigUint64(p, BigInt(job.start) * 1000000n + BigInt(tick) * 1000n, true); return 0; },
    random_get: function (p, n) { for (var i = 0; i < n; i++) { mem()[p + i] = random() >>> 24; } return 0; },
    environ_sizes_get: function (a, b) { view().setUint32(a, 0, true); view().setUint32(b, 0, true); return 0; },
    environ_get: function () { return 0; },
    args_sizes_get: function (a, b) { view().setUint32(a, 1, true); view().setUint32(b, 8, true); return 0; },
    args_get: function (list, p) { view().setUint32(list, p, true); mem().set(encoder.encode("program\0"), p); return 0; },
    sched_yield: function () { return 0; },
    proc_exit: function (code) { leave({ exit: code }); }
  };
  var imports = { wasi_snapshot_preview1: new Proxy({}, { get: function (t, k) { return system[k] || function () { return NOSYS; }; } }) };

  function end(code) {
    flush();
    var files = {};
    Object.keys(disk).forEach(function (n) { files[n] = disk[n].data.slice(0, disk[n].size); });
    self.postMessage({ type: "end", code: code, crash: crash, files: files, ms: Math.round(performance.now() - t0), sent: sent });
  }

  WebAssembly.instantiate(job.module, imports).then(function (program) {
    memory = program.exports.memory;
    program.exports._start();
    end(0);
  }).catch(function (e) {
    if (why && why.stop === "need") { flush(); self.postMessage({ type: "need", sent: sent }); return; }
    if (why && why.stop === "flood") { crash = { kind: "flood", line: 0, text: "" }; return end(1); }
    var told = /^@@CL ([^|]*)\|(\d+)\|([\s\S]*?)\n?$/.exec(errText);
    if (told) { crash = { kind: told[1], line: +told[2], text: told[3] }; return end(1); }
    if (why && typeof why.exit === "number") { return end(why.exit); }
    var m = String(e && e.message || e);
    crash = { kind: /out of bounds|call stack|recursion|stack/i.test(m) || e instanceof RangeError ? "stack" : /unreachable/i.test(m) ? "abort" : "other", line: 0, text: m };
    end(1);
  });
};
