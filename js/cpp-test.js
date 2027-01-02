/* The hidden C++ test page (/cpp-test.html): checks on a real phone, tablet or computer that the C++ engine works. Delete it, its CSS in
   generate.py and CPP_TEST_PAGE when the C++ Editor is published.
   1. Runs the programs of scripts/cpp_engine/tests.json one after another and lists the results, to copy and send
   2. A small box to try a program by hand, with typing */
(function () {
  "use strict";
  var root = document.querySelector("[data-cpptest]");
  if (!root) { return; }
  function $(s) { return root.querySelector(s); }
  var TESTS = JSON.parse(document.getElementById("cpp-tests").textContent), KEY = "computelounge-cpptest";
  var state = $("[data-state]"), bar = $("[data-bar]"), list = $("[data-list]"), startBtn = $("[data-start]"), report = $("[data-report]"), copyBtn = $("[data-copy]");
  var runBtn = $("[data-run]"), stopBtn = $("[data-stop]"), code = $("[data-code]"), out = $("[data-out]"), loadInfo = "", lines = [];
  function seconds(ms) { return (ms / 1000).toFixed(1) + " s"; }
  function keep(o) { try { localStorage.setItem(KEY, JSON.stringify(o)); } catch (e) { /* storage is off */ } }

  // The browser closes a page that uses too much memory, then loads it again. A test that was not finished shows that this happened.
  try {
    var old = JSON.parse(localStorage.getItem(KEY) || "null");
    if (old && old.at) {
      lines = old.lines.concat("PAGE CLOSED BY THE BROWSER during: " + old.at);
      show("The browser closed this page during: " + old.at + ". It probably ran out of memory. Please copy the results below.");
      finish();
    }
  } catch (e) { /* storage is off */ }

  function show(text) { state.textContent = text; }
  function progress(s) {
    if (s.state === "download") { bar.hidden = false; bar.max = s.total; bar.value = s.loaded; show("Downloading: " + (s.loaded / 1e6).toFixed(0) + " of " + (s.total / 1e6).toFixed(0) + " MB"); }
    else if (s.state === "starting") { bar.removeAttribute("value"); show("Starting the compiler..."); }
    else if (s.state === "ready") { bar.hidden = true; }
  }
  function row(text, good) {
    lines.push((good ? "ok   " : "FAIL ") + text);
    var li = document.createElement("li");
    li.textContent = (good ? "✓ " : "✗ ") + text;
    if (!good) { li.style.fontWeight = "700"; }
    list.appendChild(li);
  }
  function finish() {
    keep(null);
    report.value = ["C++ test, " + new Date().toISOString().slice(0, 16), navigator.userAgent, "Screen " + screen.width + " x " + screen.height + ", memory " + (navigator.deviceMemory || "?") + " GB, cores " + (navigator.hardwareConcurrency || "?"), loadInfo].concat(lines).join("\n");
    report.hidden = copyBtn.hidden = false;
    startBtn.disabled = runBtn.disabled = false;
  }

  function one(t) {
    var typed = (t.type || []).slice(), asks = 0, ms = 0;
    return CppRun.compile(t.code.join("\n")).then(function (c) {
      ms = c.ms;
      if (!c.ok) { return { end: "errors", text: c.messages.map(function (m) { return m.line + " " + m.level + " " + m.text; }).join("\n") }; }
      var o = { files: t.files, limit: t.limit || 15000 };
      if (t.submit) { o.inputs = typed; } else { o.ask = function (answer) { asks++; if (typed.length) { answer(typed.shift()); } else { CppRun.stop(); } }; }
      return CppRun.run(c.module, o).then(function (r) {
        var files = {};
        Object.keys(r.files).forEach(function (n) { files[n] = new TextDecoder().decode(r.files[n]); });
        return { end: r.end, asks: asks, code: r.code, crash: r.crash ? [r.crash.kind, r.crash.line, r.crash.text].join("|") : "", out: r.out, files: files, warn: c.messages.map(function (m) { return m.text; }).join("\n") };
      });
    }).then(function (got) {
      var wrong = Object.keys(t.want).filter(function (k) {
        var want = t.want[k];
        return typeof want === "object" ? JSON.stringify(want) !== JSON.stringify(got[k]) : typeof want === "number" || k === "end" ? want !== got[k] : !new RegExp(want, "s").test(String(got[k]));
      });
      row(t.name + ", " + seconds(ms) + (wrong.length ? ": " + wrong.map(function (k) { return k + " = " + String(JSON.stringify(got[k])).slice(0, 160); }).join("; ") : ""), !wrong.length);
    });
  }
  startBtn.addEventListener("click", function () {
    startBtn.disabled = runBtn.disabled = true;
    list.textContent = ""; lines = []; report.hidden = copyBtn.hidden = true;
    if (!CppRun.supported()) { lines.push("FAIL this browser is too old"); show("This browser is too old for the C++ compiler. Please copy the results."); return finish(); }
    var t0 = performance.now(), failed = 0, i = 0;
    keep({ at: "loading the compiler", lines: [] });
    show("Starting...");
    CppRun.load(progress).then(function () {
      loadInfo = "Loaded in " + seconds(performance.now() - t0);
      t0 = performance.now();
      return (function next() {
        if (i >= TESTS.length) { return null; }
        var t = TESTS[i++];
        show("Test " + i + " of " + TESTS.length + ": " + t.name);
        keep({ at: t.name, lines: lines });
        return one(t).catch(function (e) { row(t.name + ": " + e.message, false); }).then(next);
      }());
    }).then(function () {
      failed = lines.filter(function (l) { return l.indexOf("FAIL") === 0; }).length;
      loadInfo += ", tests took " + seconds(performance.now() - t0);
      show(failed ? failed + " of " + TESTS.length + " tests failed. Please copy the results and send them." : "All " + TESTS.length + " tests passed. Please copy the results and send them.");
      finish();
    }, function (e) { lines.push("FAIL loading: " + e.message); show("The compiler did not load: " + e.message); finish(); });
  });
  copyBtn.addEventListener("click", function () {
    report.select();
    var done = function () { copyBtn.textContent = "Copied"; };
    if (navigator.clipboard) { navigator.clipboard.writeText(report.value).then(done, function () { document.execCommand("copy"); done(); }); } else { document.execCommand("copy"); done(); }
  });

  /* ---------- 2. Try it by hand ---------- */
  function write(text, bad) {
    var s = document.createElement("span");
    s.textContent = text;
    if (bad) { s.style.fontWeight = "700"; }
    out.appendChild(s);
    out.scrollTop = out.scrollHeight;
  }
  function busy(on) { runBtn.disabled = startBtn.disabled = on; stopBtn.disabled = !on; }
  function ask(answer) {
    var box = document.createElement("input");
    box.type = "text"; box.className = "py-in"; box.autocomplete = "off"; box.setAttribute("autocapitalize", "off");
    box.setAttribute("aria-label", "Type your answer, then press Enter");
    box.addEventListener("keydown", function (e) {
      if (e.key !== "Enter" || e.isComposing) { return; }
      e.preventDefault();
      var v = box.value;
      box.remove(); write(v + "\n"); answer(v);
    });
    out.appendChild(box);
    box.focus();
  }
  runBtn.addEventListener("click", function () {
    out.textContent = ""; busy(true);
    show("Compiling...");
    CppRun.load(progress).then(function () { show("Compiling..."); return CppRun.compile(code.value); }).then(function (c) {
      if (!c.ok) { c.messages.forEach(function (m) { write((m.line ? "Line " + m.line + ": " : "") + m.text + "\n", true); }); show("Not compiled, " + seconds(c.ms)); return null; }
      show("Running. Compiled in " + seconds(c.ms));
      return CppRun.run(c.module, { ask: ask, write: write }).then(function (r) {
        out.querySelectorAll("input").forEach(function (b) { b.remove(); });
        if (r.crash) { write("\nCrash: " + r.crash.kind + (r.crash.line ? ", line " + r.crash.line : "") + " " + r.crash.text, true); }
        show(r.end === "stopped" ? "Stopped" : "Finished. Compiled in " + seconds(c.ms));
      });
    }).catch(function (e) { show("Problem: " + e.message); }).then(function () { busy(false); });
  });
  stopBtn.addEventListener("click", function () { CppRun.stop(); });
}());
