/* Data Analysis Advanced (/data-course-3/): runs real Python for the data pages (js/data-cells.js). Python itself runs in js/data-worker.js.
   window.DataPy = { load, run, reset, check, stop, change, onstate, table, errorBox }

   Parts of this file:
   1. The engine: one worker for the page, one job at a time, a time limit, and a fresh worker after Stop
   2. Help: one plain sentence for each kind of error
   3. Results: a table for a DataFrame or a Series, and the box that explains an error */
(function (G) {
  "use strict";

  /* ---------- 1. The engine ---------- */

  var LIMIT = 30000;   // ms for one job, not counting the start of Python
  var SRC = new URL("data-worker.js?v=10", document.currentScript.src).href;
  var worker = null, ready = null, settle = null, jobs = {}, nextId = 1, wanted = ["pandas"], folder = {};
  var api = { onstate: null, startMs: 0 };

  function state(name, info) { if (api.onstate) { api.onstate(name, info || {}); } }
  function endAll(why) {
    Object.keys(jobs).forEach(function (id) { var j = jobs[id]; delete jobs[id]; clearTimeout(j.timer); j.resolve({ ended: why }); });
  }
  function kill(why) {
    if (worker) { worker.terminate(); worker = null; }
    ready = null;
    if (settle) { settle.reject(new Error(why)); }   // a run that still waits for this start ends too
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
    }).then(function (r) {
      if (r.ended) { throw new Error(r.ended); }   // stopped before it was ready
      api.startMs = Math.round(performance.now() - t0); state("ready", { ms: api.startMs });
    });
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
      else if ((d.type === "chart" || d.type === "file") && job) { if (job.onout) { job.onout(d); } }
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
  api.change = function (packages) { kill("change"); return load(packages); };   // starts again with other libraries

  /* ---------- 2. Help ---------- */

  var LIBS = { pd: "pandas", np: "numpy", plt: "matplotlib.pyplot" };
  function help(e) {
    var did = e.near ? " Did you mean " + e.near + "?" : "", m = e.message || "";
    switch (e.type) {
    case "NameError":
      if (e.name === "stats") { return "Python does not know stats yet. First run a cell with: from scipy import stats"; }
      if (e.name === "Path") { return "Python does not know Path yet. First run a cell with: from pathlib import Path"; }
      if (e.name === "linregress") { return "linregress is in stats. Write stats.linregress(x, y)."; }
      if (e.name === "rng") { return "Python does not know rng yet. First make it: rng = np.random.default_rng(1)"; }
      if (LIBS[e.name]) { return "Python does not know " + e.name + " yet. First run a cell with: import " + LIBS[e.name] + " as " + e.name; }
      return "Python does not know the name " + e.name + "." + (did || " If you make it in another cell, run that cell first. If not, check the spelling.");
    case "KeyError":
      if (/^20\d\d$/.test(e.name || m.replace(/'/g, ""))) { return "To choose a year, write .loc and put the year in quote marks: w.loc[\"2025\"]"; }
      if (/^\('/.test(e.name)) { return "To choose more than one column, use two pairs of square brackets: df[[\"name\", \"bikes\"]]"; }
      if (/^\d{4}-\d\d(-\d\d)?$/.test(e.name) && !e.near) { return "There are no rows for " + e.name + ". Check that the row labels are real dates, and that you wrote .loc."; }
      if (e.near === e.name && !/not found in axis/.test(m)) { return "This table has no column called " + e.name + ", but another table has one. Check the table name. In a merge, use left_on and right_on when the two tables have different names for the key."; }
      if (/not found in axis/.test(m) && e.near === e.name) { return "drop looks for a row called " + e.name + ". To leave out a column, write: columns=\"" + e.name + "\""; }
      return "There is no column or label called " + e.name + "." + (did || " Check the spelling and the capital letters.");
    case "AssertionError": return m ? "Your assert stopped the code: " + m + "." : "Your assert stopped the code. The test after assert is not true, so look at the value it checks.";
    case "UnboundLocalError": return "The function uses " + ((/variable '(\w+)'/.exec(m) || [])[1] || "a name") + " before it has a value. Give it a value first, inside the function.";
    case "OSError": if (/non-existent directory/.test(m)) { return "This folder does not exist. Check its name, or save the file without a folder."; }
      return "Python could not open or save this file. Check its name.";
    case "IsADirectoryError": return "This is a folder, not a file. Use Path(\"...\").glob(\"*.csv\") to get the files in it.";
    case "FileNotFoundError":
      if (/\*/.test(e.name || m)) { return "read_csv opens one file at a time. Get the files with Path(\"...\").glob(\"*.csv\"), then read them in a loop."; }
      if (/\.(to_csv|write_text|savefig)\s*\(/.test(e.code) || /non-existent directory/.test(m)) { return "This folder does not exist. Check its name, or save the file without a folder."; }
      return "There is no file called " + e.name + "." + (did || " Check the file name.");
    case "ModuleNotFoundError": if (/sklearn/.test(m)) { return "This page does not have scikit-learn. Use stats.linregress for one input, or np.linalg.lstsq for more."; }
      return "There is no library called " + e.name + " here." + did;
    case "ImportError": return /from 'scipy'/.test(m) ? "Write: from scipy import stats" : "There is no tool with this name in that library. Check the spelling.";
    case "NotImplementedError": return /small SciPy/.test(m) ? "This page has a small SciPy with the common tests. This tool is not in it." : "Read the last line of the message. It says what went wrong.";
    case "AttributeError":
      if (/^'(function|method)' object/.test(m)) { return "Round brackets are missing. Write them after the name of the tool, such as r.confidence_interval()."; }
      if (/^module 'scipy/.test(m) && !e.near) { return "stats has no tool called " + e.name + " here. Check the spelling. This page has a small SciPy with the common tests."; }
      if (/^'str' object/.test(m) && e.name === "get_text") { return "A title is not written with an equals sign. Use ax.set_title(\"...\"). Then run this cell again."; }
      if (/^'NoneType'/.test(m) && e.name === "append") { return "append changes the list and gives nothing back. Write only parts.append(d), without parts = ."; }
      if (/^'str' object/.test(m) && /^(glob|name|stem|write_text|read_text)$/.test(e.name)) { return "This is only text. Turn it into a path first: Path(\"months\")."; }
      if (/^'(generator|map)' object/.test(m)) { return "glob gives the files one by one. Put sorted( ) around it to get a list."; }
      if (/^'list' object/.test(m) && !e.near) { return "This is a list, and " + e.name + " works on one table. To make one table of the list, use pd.concat."; }
      if (/^'DataFrame' object/.test(m) && e.name === "append") { return "A table has no append. Put the tables in a list, then use pd.concat."; }
      if (/^module 'pandas'/.test(m) && !e.near) { return "pandas has no tool called " + e.name + ". Check the spelling. An AI sometimes makes up a name."; }
      if (/^'LinregressResult'/.test(m)) { return "The line has no number called " + e.name + ". It has slope, intercept, rvalue, pvalue and stderr."; }
      if (/^module 'numpy'/.test(m) && e.name === "lstsq") { return "Write np.linalg.lstsq(table, outcome)."; }
      if (/^module 'numpy'/.test(m) && e.name === "default_rng") { return "Write np.random.default_rng(1)."; }
      var tool = /GroupBy' object has no attribute '(\w+)'|^'(\w+)' is not a valid function/.exec(m);
      if (/^'numpy\.ndarray'/.test(m) && /^(plot|bar|barh|hist|scatter|legend|set_\w+)$/.test(e.name)) { return "axs holds several charts. Choose one with axs[0, 0], or use axs.flat in a loop."; }
      if (/got an unexpected keyword argument 'colour'/.test(m)) { return "Write color. Python uses the American spelling here."; }
      if (/^'Axes'/.test(m) && /^[xy](label|lim)$/.test(e.name)) { return "On ax, this tool is called set_" + e.name + "."; }
      if (tool) { return "Groups have no tool called " + (tool[1] || tool[2]) + ". Use a name such as mean, median, sum, min, max, count or size."; }
      if (/\.dt accessor/.test(m)) { return "This column holds text, not real dates. Change it with pd.to_datetime first."; }
      if (/\.str accessor/.test(m)) { return ".str works only on a column of text. This column has another type."; }
      if (/'NoneType'/.test(m)) { return "There is nothing here (None). If it comes from your own function, check that the function ends with return."; }
      if (/^'Series'/.test(m) && /^(strip|lower|upper|title|capitalize|contains|startswith)$/.test(e.name)) { return "To use a text tool on a whole column, write .str first: .str." + e.name + "()"; }
      return (e.name ? "This value has nothing called " + e.name + "." : "This value cannot do that.") + (did || " Check the spelling.");
    case "IndentationError": case "TabError": return "Check the spaces at the start of the line. The lines inside a block need the same number of spaces.";
    case "SyntaxError":
      if (/never closed/.test(m)) { return "A bracket is opened but not closed. Count the brackets on this line."; }
      if (/unterminated string/.test(m)) { return "A piece of text has no quote mark at the end."; }
      if (/expected 'except' or 'finally'/.test(m)) { return "A try block needs an except block after it."; }
      if (/without a default follows/.test(m)) { return "Put the values with = at the end: def top(d, n=3)."; }
      if (/expected ':'/.test(m)) { return "This line needs a colon (:) at the end."; }
      if (/Maybe you meant '=='/.test(m)) { return "Use == to compare two values. One = gives a value to a name."; }
      if (/forgot a comma/.test(m)) { return "A comma or a sign may be missing between two values."; }
      return "Python cannot read this line. Look for a missing bracket, quote mark, comma or colon.";
    case "ZeroDivisionError": return "You cannot divide by zero.";
    case "IndexError": return "There is no value at this position. Positions start at 0.";
    case "TypeError":
      if (/^object of type 'NoneType' has no len|^'NoneType' object is not subscriptable/.test(m)) { return "This is empty (None). If it comes from your function, the function needs a return line at the end."; }
      if (/^Invalid comparison between dtype=(int|float)/.test(m)) { return "You compare a column of numbers with text. Write the number without quotes."; }
      if (/barh?\(\) missing 1 required/.test(m)) { return "A bar chart needs the names and the numbers: ax.barh(s.index, s)."; }
      if (/'Timestamp' and 'Timestamp'/.test(m)) { return "You gave a whole table, with dates in it. Give one column, such as a[\"share\"]."; }
      var key = /unexpected keyword argument '(\w+)'\. Did you mean '(\w+)'/.exec(m);
      if (key) { return "This tool has no setting called " + key[1] + ". Did you mean " + key[2] + "?"; }
      if (/^'numpy\.\w+' object is not callable/.test(m)) { return "This is a number, not a tool. Leave out the round brackets after it."; }
      if (/^'LinregressResult' object is not callable/.test(m)) { return "The line is not a tool. To predict, write line.intercept + line.slope * 20."; }
      if (/^concat\(\) takes/.test(m)) { return "Put the tables in a list, inside square brackets: pd.concat([a, b])."; }
      if (/passed to isin/.test(m)) { return "isin needs a list, such as [\"Park\", \"Beach\"], or a column."; }
      var many = /^(\w+)\(\) takes (\d+) positional arguments? but (\d+)/.exec(m);
      if (many) { return many[1] + " takes " + many[2] + (many[2] === "1" ? " value" : " values") + ", but you gave it " + many[3] + "."; }
      if (/first argument must be an iterable of pandas objects/.test(m)) { return "pd.concat needs a list of tables: pd.concat([a, b]) or pd.concat(parts)."; }
      if (/cannot concatenate object of type/.test(m)) { return "The list for pd.concat must hold tables. Here it holds something else, such as file names. Read each file first."; }
      if (/^'(generator|map)' object is not subscriptable|^object of type '(generator|map)' has no len/.test(m)) { return "glob gives the files one by one. Put sorted( ) around it to get a list."; }
      if (/^data must be str/.test(m)) { return "write_text needs text. Put the value in an f-string, or join a list with \"\\n\".join(lines)."; }
      if (/sequence item \d+: expected str/.test(m)) { return "join needs a list of text. One of the values is not text. Put it in an f-string."; }
      if (/^exceptions must derive from/.test(m)) { return "raise needs a kind of error: raise ValueError(\"your message\")."; }
      if (/^linregress\(\) missing/.test(m)) { return "linregress needs two columns, first the input and then the outcome: stats.linregress(x, y)"; }
      if (/^column_stack\(\) takes/.test(m)) { return "Put square brackets around the columns: np.column_stack([a, b])"; }
      if (/^lstsq\(\) missing/.test(m)) { return "lstsq needs the table and the outcome, with a comma between them."; }
      if (/^ttest_ind\(\) missing/.test(m)) { return "ttest_ind needs two groups: stats.ttest_ind(a, b)"; }
      if (/^crosstab\(\) missing/.test(m)) { return "crosstab needs two columns, with a comma between them."; }
      if (/between instances of '\w+Result'/.test(m)) { return "r holds several numbers. Compare the p-value: r.pvalue < 0.05"; }
      if (/chi2_contingency/.test(e.code) && /between instances of/.test(m)) { return "chi2_contingency needs one table of counts. Make it with pd.crosstab first."; }
      if (/^'Text' object is not callable/.test(m) && /\.title\s*\(/.test(e.code)) { return "To write a title, use ax.set_title(\"...\")."; }
      if (/Only valid with DatetimeIndex/.test(m)) { return "resample needs real dates as row labels. Use parse_dates, then set_index."; }
      var op = /does not support operation '(\w+)'|reduction '(\w+)' with string/.exec(m);
      if (op) { return "This column holds text, so pandas cannot work out its " + (op[1] || op[2]) + ". Choose a column of numbers."; }
      if (/for [&|]:|'r?(and|or)_'/.test(m)) { return "Python works out & and | first. Put round brackets around each test: (test 1) & (test 2)"; }
      if (/^ufunc|did not contain a loop/.test(m)) { return "This array holds text, so Python cannot do maths with it. Look for quote marks around a number."; }
      if (/between instances of 'list'/.test(m)) { return "You cannot compare a whole list with a number. Turn the list into an array first: np.array(...)"; }
      if (/must be str|concatenate str|unsupported operand/.test(m)) { return "Text and numbers cannot be used together here. Check the type of each value."; }
      var few = /^(\w+)\(\) missing (\d+) required positional arg/.exec(m);
      if (few) { return few[1] + " needs " + (few[2] === "1" ? "one more value" : few[2] + " more values") + " inside the round brackets."; }
      return "One of the values has the wrong type for this.";
    case "MergeError":
      if (/not unique/.test(m)) { return "The merge stopped, because validate found the same key more than once" + (/in right/.test(m) ? " in the second table" : /in left/.test(m) ? " in the first table" : "") + ". Look for repeats with duplicated()."; }
      if (/No common columns/.test(m)) { return "The two tables have no column with the same name. Say which columns hold the key, with left_on and right_on."; }
      return "These two tables cannot be joined like this. Check the keys.";
    case "IntCastingNaNError": return "Whole numbers cannot hold missing values. Leave out those rows with dropna first, or keep the decimals.";
    case "ValueError":
      if (/^raise\b/.test(e.code)) { return m ? "Your own check stopped the code: " + m : "Your own check stopped the code. Write a message in the brackets, so that you know why."; }
      if (/^No objects to concatenate/.test(m)) { return "The list of tables is empty. Check the folder name and the pattern, and look if every file was skipped."; }
      if (/concatenation axis must match/.test(m)) { return "The columns do not have the same number of rows."; }
      if (/^Incompatible dimensions/.test(m)) { return "The table and the outcome do not have the same number of rows. Take both from the same days."; }
      if (/^setting an array element with a sequence/.test(m) && /@/.test(e.code)) { return "lstsq gives back several results. The slopes are the first one: write [0] after its last bracket."; }
      if (/^matmul/.test(m)) { return "@ needs one number for each slope. Put the table or the day first, then @ b. A day starts with a 1."; }
      if (/shapes \(\d+,\) \(\d+,\d+\)/.test(m)) { return "This table has many columns, but you need one number for each day. Use @, not *, to work out the predictions."; }
      if (/expected frequencies has a zero/.test(m)) { return "One row or column of this table has only zeros. Take it out first."; }
      if (/^x and y must (have same first dimension|be the same size)|^shape mismatch: objects cannot be broadcast/.test(m)) { return "The two lists do not have the same length."; }
      if (/^'c' argument has \d+ elements/.test(m)) { return "c needs one number for each dot."; }
      if (/^'c' argument must be a color.*, not [^']/.test(m)) { return "c needs one number for each dot. For one colour, write color=\"navy\"."; }
      if (/is not a valid value for cmap/.test(m)) { return "Python does not know this colour scale. Try cmap=\"viridis\"."; }
      if (/is not a valid (value for )?\w*color|^'.+' (argument|kwarg) must be a (valid )?color|Invalid RGBA argument/.test(m)) { return "Python does not know this colour. Check the spelling, such as \"navy\" or \"grey\"."; }
      if (/trying to merge on.*datetime/.test(m)) { return "The key is text in one table and a date in the other. Turn the text into dates with pd.to_datetime."; }
      if (/trying to merge on/.test(m)) { return "The key is text in one table and a number in the other. Change one of them with astype, so that both have the same type."; }
      if (/could not convert string to float: '[^£$€]*'$/.test(m) && /\.corr\s*\(/.test(e.code)) { return "corr needs numbers. Choose number columns, or write numeric_only=True."; }   // the same message as for £ text: the code line tells them apart
      if (/Invalid frequency/.test(m)) { return "Use \"D\" for days, \"W\" for weeks or \"MS\" for months."; }
      if (/(percentiles should all be|Quantiles must be) in the (interval|range) \[0, 1\]/.test(m)) { return "quantile needs a share from 0 to 1. For 95 percent, write 0.95."; }
      if (/Bin labels must be one fewer/.test(m)) { return "Three groups need four edges and three labels."; }
      if (/`?bins`? must increase monotonically/.test(m)) { return "Write the edges from small to big."; }
      if (/Unable to parse string|could not convert string to float|invalid literal for int/.test(m)) { return "This text is not a number. Take out signs such as £ first. With pd.to_numeric, errors=\"coerce\" makes a value that is not a number empty."; }
      if (/match format|unconverted data/.test(m)) { return "A date does not fit this order of day, month and year. Say the right order with format, such as format=\"%d/%m/%Y\"."; }
      if (/broadcast|lengths must match|same length/i.test(m)) { return "The two arrays do not have the same length."; }
      if (/truth value/.test(m)) { return "This is many True and False values, not one. Use the mask inside square brackets. To join two tests, use & or | and put round brackets around each test."; }
      if (/Location based indexing/.test(m)) { return "iloc needs positions, which are numbers. To use a label or a column name, write loc."; }
      return "The type is right, but the value is not possible here.";
    case "MemoryError": return "This needs more memory than the browser has.";
    case "TooMuch": return "The program printed too much, so it was stopped. Look for a loop that never ends.";
    default:
      if (/matplotlib is required/.test(m)) { return "To draw a chart, add this line to your first cell: import matplotlib.pyplot as plt"; }
      if (e.type === "DataError" && /No numeric types|non-numeric type/.test(m)) { return "rolling needs a column of numbers."; }
      return "Read the last line of the message. It says what went wrong.";
    }
  }
  api.help = help;

  /* ---------- 3. Results ---------- */

  function el(tag, cls, text) {
    var n = document.createElement(tag);
    if (cls) { n.className = cls; }
    if (text !== undefined) { n.textContent = text; }
    return n;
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

  api.table = drawTable;
  api.errorBox = drawError;

  G.DataPy = api;
}(window));
