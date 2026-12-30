/* Data Analysis Advanced (/data-course-3/): the data page, where each cell runs real Python. Python itself runs in js/data-worker.js.
   window.DataPy = { load, run, reset, check, stop, onstate, page }

   Parts of this file:
   1. The engine: one worker for the page, one job at a time, a time limit, and a fresh worker after Stop
   2. Help: one plain sentence for each kind of error
   3. The data page: cells with Run, the output under each cell, Run all, Restart and Stop */
(function (G) {
  "use strict";

  /* ---------- 1. The engine ---------- */

  var LIMIT = 30000;   // ms for one job, not counting the start of Python
  var SRC = new URL("data-worker.js?v=1", document.currentScript.src).href;
  var worker = null, ready = null, settle = null, jobs = {}, nextId = 1, wanted = ["pandas"], folder = {};
  var api = { onstate: null, startMs: 0 };

  function state(name, info) { if (api.onstate) { api.onstate(name, info || {}); } }
  function endAll(why) {
    Object.keys(jobs).forEach(function (id) { var j = jobs[id]; delete jobs[id]; clearTimeout(j.timer); j.resolve({ ended: why }); });
  }
  function kill(why) {
    if (worker) { worker.terminate(); worker = null; }
    ready = null;
    endAll(why);
  }
  // Starts Python. Safe to call again: it gives the same promise. files: { "rain.csv": Uint8Array }, put back after each fresh start
  function load(packages, files) {
    if (packages) { wanted = packages; }
    if (files) { folder = files; }
    if (ready) { return files ? ready.then(function () { return send({ op: "files", files: folder }); }) : ready; }
    var t0 = performance.now();
    ready = new Promise(function (resolve, reject) { settle = { resolve: resolve, reject: reject }; }).then(function () {
      return send({ op: "files", files: folder });
    }).then(function () { api.startMs = Math.round(performance.now() - t0); state("ready", { ms: api.startMs }); });
    ready.catch(function () { /* shown by the page */ });
    var broken = function () { kill("failed"); settle.reject(new Error("start")); state("failed", { message: "start" }); };
    try { worker = new Worker(SRC, { type: "module" }); } catch (e) { broken(); return ready; }
    worker.onerror = broken;
    worker.onmessage = function (e) {
      var d = e.data, job = jobs[d.id];
      if (d.type === "progress") { state("loading", d); }
      else if (d.type === "starting") { state("starting"); }
      else if (d.type === "ready") { settle.resolve(); }
      else if (d.type === "failed") { kill("failed"); settle.reject(new Error(d.message)); state("failed", d); }
      else if (d.type === "out" && job) { job.text += d.text; if (job.onout) { job.onout(d.text); } }
      else if (d.type === "done" && job) {
        delete jobs[d.id];
        clearTimeout(job.timer);
        d.text = job.text;
        job.resolve(d);
        if (d.broken) { kill("broken"); state("stopped"); load(); }
      }
    };
    worker.postMessage({ op: "load", packages: wanted });
    return ready;
  }
  function send(message, onout) {
    return new Promise(function (resolve) {
      var id = nextId++;
      message.id = id;
      jobs[id] = { resolve: resolve, onout: onout, text: "", timer: setTimeout(function () { restart("time"); }, LIMIT) };
      worker.postMessage(message);
    });
  }
  function restart(why) {   // the only way to end Python code that never finishes. Every variable is lost
    kill(why);
    state("stopped", { why: why });
    load();
  }
  api.load = load;
  api.run = function (cell, code, onout) { return load().then(function () { return send({ op: "run", cell: cell, code: code }, onout); }); };
  api.reset = function () { return load().then(function () { return send({ op: "reset" }); }); };
  api.check = function (cells, tests) { return load().then(function () { return send({ op: "check", cells: cells, tests: tests }); }); };
  api.stop = function () { restart("stop"); };

  /* ---------- 2. Help ---------- */

  var LIBS = { pd: "pandas", np: "numpy", plt: "matplotlib.pyplot" };
  function help(e) {
    var did = e.near ? " Did you mean " + e.near + "?" : "", m = e.message || "";
    switch (e.type) {
    case "NameError":
      if (LIBS[e.name]) { return "Python does not know " + e.name + " yet. First run a cell with: import " + LIBS[e.name] + " as " + e.name; }
      return "Python does not know the name " + e.name + "." + (did || " If you make it in another cell, run that cell first. If not, check the spelling.");
    case "KeyError": return "There is no column or label called " + e.name + "." + (did || " Check the spelling and the capital letters.");
    case "FileNotFoundError": return "There is no file called " + e.name + "." + (did || " Check the file name.");
    case "ModuleNotFoundError": return "There is no library called " + e.name + " here." + did;
    case "AttributeError": return (e.name ? "This value has nothing called " + e.name + "." : "This value cannot do that.") + (did || " Check the spelling.");
    case "IndentationError": case "TabError": return "Check the spaces at the start of the line. The lines inside a block need the same number of spaces.";
    case "SyntaxError":
      if (/never closed/.test(m)) { return "A bracket is opened but not closed. Count the brackets on this line."; }
      if (/unterminated string/.test(m)) { return "A piece of text has no quote mark at the end."; }
      if (/expected ':'/.test(m)) { return "This line needs a colon (:) at the end."; }
      if (/Maybe you meant '=='/.test(m)) { return "Use == to compare two values. One = gives a value to a name."; }
      if (/forgot a comma/.test(m)) { return "A comma or a sign may be missing between two values."; }
      return "Python cannot read this line. Look for a missing bracket, quote mark, comma or colon.";
    case "ZeroDivisionError": return "You cannot divide by zero.";
    case "IndexError": return "There is no value at this position. Positions start at 0.";
    case "TypeError":
      if (/between instances of 'list'/.test(m)) { return "You cannot compare a whole list with a number. Turn the list into an array first: np.array(...)"; }
      if (/must be str|concatenate str|unsupported operand/.test(m)) { return "Text and numbers cannot be used together here. Check the type of each value."; }
      return "One of the values has the wrong type for this.";
    case "ValueError":
      if (/broadcast|lengths must match|same length/i.test(m)) { return "The two arrays do not have the same length."; }
      if (/truth value/.test(m)) { return "This is many True and False values, not one. Use the mask inside square brackets."; }
      return "The type is right, but the value is not possible here.";
    case "MemoryError": return "This needs more memory than the browser has.";
    case "TooMuch": return "The program printed too much, so it was stopped. Look for a loop that never ends.";
    default: return "Read the last line of the message. It says what went wrong.";
    }
  }
  api.help = help;

  /* ---------- 3. The data page ---------- */

  function el(tag, cls, text) {
    var n = document.createElement(tag);
    if (cls) { n.className = cls; }
    if (text !== undefined) { n.textContent = text; }
    return n;
  }
  function button(label, cls, click) {
    var b = el("button", "dp-btn" + (cls ? " " + cls : ""), label);
    b.type = "button";
    b.addEventListener("click", click);
    return b;
  }
  function drawTable(v) {
    var box = el("div", "dp-table"), table = el("table"), head = el("tr"), body = el("tbody");
    box.tabIndex = 0;
    box.setAttribute("role", "region");
    box.setAttribute("aria-label", "Result table");
    head.appendChild(el("td"));
    (v.series ? [v.name || "value"] : v.columns).forEach(function (c) { var th = el("th", "", c); th.scope = "col"; head.appendChild(th); });
    v.rows.forEach(function (r, k) {
      var tr = el("tr"), th = el("th", "", v.index[k]);
      if (k === v.gap) {
        var gap = el("tr", "dp-gap"), td = el("td", "", "..." );
        td.colSpan = r.length + 1;
        gap.appendChild(td);
        body.appendChild(gap);
      }
      th.scope = "row";
      tr.appendChild(th);
      r.forEach(function (c) { tr.appendChild(el("td", "", c)); });
      body.appendChild(tr);
    });
    var top = el("thead");
    top.appendChild(head);
    table.appendChild(top);
    table.appendChild(body);
    box.appendChild(table);
    var wrap = el("div");
    wrap.appendChild(box);
    wrap.appendChild(el("p", "dp-size", v.total.toLocaleString("en-GB") + (v.total === 1 ? " row" : " rows") + (v.series ? "" : ", " + v.width + (v.width === 1 ? " column" : " columns")) + (v.gap > 0 ? ". The table shows the first 10 and the last 5." : "")));
    return wrap;
  }
  function drawError(e, code) {
    var box = el("div", "dp-error");
    box.appendChild(el("p", "dp-error-head", (e.line ? "Line " + e.line + (e.cell && e.cell !== code ? " of cell " + e.cell : "") + ": " : "") + (e.type === "TooMuch" ? "stopped" : e.type)));
    box.appendChild(el("p", "", help(e)));
    if (e.code) { box.appendChild(el("code", "dp-error-code", e.code)); }
    if (e.message) { box.appendChild(el("p", "dp-error-raw", "Python says: " + e.message)); }
    return box;
  }

  /* Puts a data page in box. options: { cells: ["code", ...] (or { code, skip: true }: Run all leaves it out), packages, files, onrun(cell number, result) } */
  api.page = function (box, options) {
    var cells = [], busy = 0, line = el("p", "dp-state"), bar = el("progress", "dp-bar"), list = el("div", "dp-cells"), tools = el("div", "dp-tools");
    line.setAttribute("role", "status");
    bar.setAttribute("aria-label", "Download");
    var all = button("Run all", "dp-main", runAll);
    var again = button("Restart", "", function () {
      api.reset().then(function () { cells.forEach(function (c) { clear(c); c.count.textContent = "Not run"; }); line.textContent = "Restarted. Python has forgotten every variable."; });
    });
    var stop = button("Stop", "dp-stop", api.stop);
    stop.disabled = true;
    [all, again, stop].forEach(function (b) { tools.appendChild(b); });
    [line, bar, tools, list].forEach(function (n) { box.appendChild(n); });
    box.classList.add("dp");

    api.onstate = function (name, info) {
      bar.hidden = name !== "loading";
      if (name === "loading") {
        bar.max = info.total;
        bar.value = info.loaded;
        line.textContent = "Getting Python: " + (info.loaded / 1e6).toFixed(1) + " of " + (info.total / 1e6).toFixed(1) + " MB. This happens only once.";
      } else if (name === "starting") { line.textContent = "Python is starting. You can read and type while you wait."; }
      else if (name === "ready") { line.textContent = "Python is ready."; }
      else if (name === "stopped") { cells.forEach(function (c) { c.count.textContent = "Not run"; }); line.textContent = "Stopped. Python is starting again, so run your cells from the top."; }
      else if (name === "failed") {
        line.textContent = info.message === "network" ? "Python could not be downloaded. Check your internet connection, then load this page again."
          : info.message === "old" ? "This browser is too old to run Python. Please update it, or use another browser."
            : info.message === "memory" ? "This device does not have enough free memory for Python. Close other tabs, or use a computer." : "Python could not start in this browser. Try another browser.";
      }
      if (options.onstate) { options.onstate(name, info); }
    };
    function clear(c) { c.out.textContent = ""; c.out.hidden = true; c.text = null; }
    function setBusy(n) { busy += n; stop.disabled = !busy; all.disabled = again.disabled = !!busy; cells.forEach(function (c) { c.go.disabled = !!busy; }); }
    function runCell(c) {
      setBusy(1);
      clear(c);
      c.count.textContent = "Running";
      return api.run(c.n, c.area.value, function (text) {
        if (!c.text) { c.text = el("pre", "dp-text"); c.out.appendChild(c.text); c.out.hidden = false; }
        c.text.textContent += text;
      }).then(function (r) {
        c.count.textContent = r.ended ? "Not run" : r.error ? "Error" : "Done";
        if (r.ended || r.broken) { c.out.appendChild(el("p", "dp-ended", r.ended === "time" ? "This cell ran for 30 seconds, so it was stopped. Look for a loop that never ends." : r.broken ? "Python ran out of memory and had to start again." : "You stopped this cell.")); }
        else if (r.error) { c.out.appendChild(drawError(r.error, c.n)); }
        else if (r.value) { c.out.appendChild(r.value.kind === "table" ? drawTable(r.value) : el("pre", "dp-text dp-value", r.value.text)); }
        else if (!c.text) { c.out.appendChild(el("p", "dp-quiet", "Done. This cell has nothing to show.")); }
        c.out.hidden = false;
        if (options.onrun) { options.onrun(c.n, r); }
        return !r.ended && !r.broken && !r.error;
      }, function () { c.count.textContent = "Not run"; return false; }).then(function (ok) { setBusy(-1); return ok; });
    }
    function runAll() {
      if (document.activeElement) { document.activeElement.blur(); }
      setBusy(1);
      return api.reset().then(function () {
        return cells.filter(function (c) { return !c.skip; }).reduce(function (p, c) { return p.then(function (ok) { return ok && runCell(c); }); }, Promise.resolve(true));
      }, function () { return false; }).then(function (ok) { setBusy(-1); return ok; });
    }
    (options.cells || []).forEach(function (cell, k) {
      var c = { n: k + 1, skip: !!cell.skip }, wrap = el("section", "dp-cell"), top = el("div", "dp-cell-top");
      c.go = button("Run", "dp-main", function () { if (document.activeElement === c.area) { c.area.blur(); } runCell(c); });
      c.go.setAttribute("aria-label", "Run cell " + c.n);
      c.count = el("span", "dp-count", "Not run");
      top.appendChild(el("strong", "", "Cell " + c.n));
      top.appendChild(c.count);
      top.appendChild(c.go);
      c.area = el("textarea", "dp-code");
      c.area.value = cell.code || cell;
      c.area.setAttribute("aria-label", "Python code, cell " + c.n);
      c.area.spellcheck = false;
      c.area.setAttribute("autocapitalize", "off");
      c.area.setAttribute("autocomplete", "off");
      c.area.setAttribute("autocorrect", "off");
      c.area.wrap = "off";
      var fit = function () { c.area.rows = Math.max(2, c.area.value.split("\n").length); };
      c.area.addEventListener("input", fit);
      c.area.addEventListener("keydown", function (e) { if (e.key === "Enter" && (e.shiftKey || e.ctrlKey || e.metaKey) && !busy) { e.preventDefault(); runCell(c); } });
      fit();
      c.out = el("div", "dp-out");
      c.out.hidden = true;
      [top, c.area, c.out].forEach(function (n) { wrap.appendChild(n); });
      list.appendChild(wrap);
      cells.push(c);
    });
    api.load(options.packages, options.files || {}).catch(function () { /* said in the line above */ });
    return { runAll: runAll, code: function () { return cells.map(function (c) { return c.area.value; }); } };
  };

  G.DataPy = api;
}(window));
