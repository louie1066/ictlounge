/* Markdown Editor (Tools menu, content/tools/markdown-editor.html). Everything runs in the visitor's browser.
   Needs js/vendor/markdown-it, js/md-run.js (the same converter, checker and colours as Markdown Basic), js/scroll-reveal.js
   and js/markdown-editor-samples.js.

   Parts of this file:
   1. The code box: colours, line numbers, Show spaces
   2. Preview, HTML view and "Check your Markdown"
   3. Format buttons
   4. Files and copying
   5. Saving, samples, Clear
   6. Text size, full screen, drag bar */
(function () {
  "use strict";

  var root = document.querySelector("[data-mdeditor]");
  var MR = window.MdRun, SR = window.ScrollReveal;
  if (!root || !MR || !SR) { return; }

  var STORE_KEY = "computelounge-markdown-editor-v1";
  var MAX_FILE = 500 * 1024;

  function $(selector) { return root.querySelector(selector); }
  function esc(text) { return String(text).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;"); }
  function store(key, value) { try { localStorage.setItem(key, value); } catch (e) { /* storage is off or full: the page still works */ } }
  function read(key) { try { return localStorage.getItem(key); } catch (e) { return null; } }

  var area = $("[data-area]"), pre = $("[data-highlight]"), gutter = $("[data-gutter]");
  var frame = $("[data-preview]"), htmlView = $("[data-htmlview]"), cover = $("[data-cover]");
  var statusLine = $("[data-status]"), runButton = $("[data-run]"), nameBox = $("[data-filename]");
  var help = $("[data-help]"), helpList = $("[data-helplist]"), gotoButton = $("[data-goto]");

  function say(text, bad) { statusLine.textContent = text; statusLine.classList.toggle("ce-bad", !!bad); }

  /* ---------- 1. The code box ---------- */

  var showSpaces = false;

  // The coloured copy holds one <div> per line. Only the lines that changed are redrawn and measured, so typing stays quick in a long file.
  var drawn = [], rows = [], sizeKey = "";   // each line's colours and number of rows, and the box size they were measured at

  function paint() {
    var next = MR.colour(area.value, showSpaces).split("\n"), top = 0, end = 0, most = Math.min(next.length, drawn.length);
    var resized = measureBox();   // read before the lines change, so the browser works out the layout once
    while (top < most && next[top] === drawn[top]) { top++; }
    while (end < most - top && next[next.length - 1 - end] === drawn[drawn.length - 1 - end]) { end++; }
    var fresh = next.slice(top, next.length - end), old = drawn.length - end - top;
    if (fresh.length || old) {
      var after = pre.children[top + old] || null, holder = document.createElement("template");
      for (; old > 0; old--) { pre.removeChild(pre.children[top]); }
      holder.innerHTML = fresh.map(function (html) { return "<div>" + (html || "<br>") + "</div>"; }).join("");
      pre.insertBefore(holder.content, after);
    }
    numberLines(top, drawn.length - end - top, fresh.length, resized);
    drawn = next;
    syncScroll();
  }

  // True when the width or text size is not the one the rows were counted at, so every line must be counted again
  function measureBox() {
    var cs = window.getComputedStyle(area), padRight = parseFloat(cs.paddingRight) || 0;
    var key = [area.clientWidth, area.parentNode.clientWidth, cs.fontSize, cs.lineHeight].join(" ");
    if (key === sizeKey) { return false; }
    sizeKey = key;
    pre.style.paddingRight = (area.parentNode.clientWidth - area.clientWidth + padRight) + "px";   // the same width as the typing box, with or without a scroll bar
    return true;
  }

  // A long line wraps onto more than one row, so its number is followed by empty rows.
  // from, removed, added: the lines that changed. all: count every line again.
  function numberLines(from, removed, added, all) {
    if (!area.clientWidth) { sizeKey = ""; return; }   // hidden: counted when it shows
    var row = parseFloat(window.getComputedStyle(area).lineHeight) || 20, counts = [], i, line;
    if (all) { from = 0; removed = rows.length; added = pre.children.length; }
    line = pre.children[from];
    for (i = 0; i < added; i++, line = line.nextElementSibling) { counts.push(Math.max(1, Math.round(line.offsetHeight / row))); }
    if (!all && removed === added && counts.every(function (n, k) { return n === rows[from + k]; })) { return; }   // the numbers have not moved
    rows = rows.slice(0, from).concat(counts, rows.slice(from + removed));
    gutter.textContent = rows.map(function (n, k) { return (k + 1) + new Array(n + 1).join("\n"); }).join("");
  }

  function syncScroll() {
    pre.scrollTop = area.scrollTop;
    gutter.scrollTop = area.scrollTop;
  }

  var escapeArmed = false;
  area.addEventListener("scroll", syncScroll);
  area.addEventListener("input", function () { paint(); changed(); });
  area.addEventListener("blur", function () { escapeArmed = false; });
  // Tab adds two spaces. Esc followed by Tab leaves the box, so keyboard users are never trapped.
  area.addEventListener("keydown", function (event) {
    if (event.key === "Escape") { escapeArmed = true; return; }
    if (event.key === "Tab" && !event.shiftKey && !event.ctrlKey && !event.altKey && !event.metaKey && !escapeArmed) {
      event.preventDefault();
      insert("  ");
    }
    if (event.key !== "Shift") { escapeArmed = false; }
  });

  // Puts text over the selection. insertText keeps Undo working; setRangeText is the fallback.
  function insert(text) {
    var done = false;
    area.focus();
    try { done = document.execCommand(text ? "insertText" : "delete", false, text); } catch (e) { done = false; }
    if (!done) {
      area.setRangeText(text, area.selectionStart, area.selectionEnd, "end");
      area.dispatchEvent(new Event("input", { bubbles: true }));
    }
  }

  var spaceButton = $("[data-spaces]");
  spaceButton.addEventListener("click", function () {
    showSpaces = !showSpaces;
    spaceButton.setAttribute("aria-pressed", showSpaces ? "true" : "false");
    paint();
  });

  /* ---------- 2. Preview, HTML view and Check your Markdown ---------- */

  var hasRun = false, runTimer = null;

  function parse(src) { return new DOMParser().parseFromString(MR.toHtml(src), "text/html"); }   // never runs scripts or loads pictures

  // The preview runs no scripts. Web links open in a new tab; jump links move inside the preview; other links are switched off.
  function previewPage(src) {
    var doc = parse(src);
    Array.prototype.forEach.call(doc.querySelectorAll("a[href]"), function (a) {
      var href = a.getAttribute("href");
      if (/^(https?:)?\/\//i.test(href)) { a.setAttribute("target", "_blank"); a.setAttribute("rel", "noopener noreferrer"); }
      else if (href.charAt(0) !== "#" && !/^mailto:/i.test(href)) { a.removeAttribute("href"); a.setAttribute("title", "This link points to a file that is not in the editor: " + href); }
    });
    var head = "<base href=\"about:srcdoc\">" + (root.classList.contains("ce--full") ? "<style>html{zoom:1.3}</style>" : "");
    return MR.page("").replace("<head>", function () { return "<head>" + head; })
      .replace("</body>", function () { return doc.head.innerHTML + doc.body.innerHTML + "</body>"; });
  }

  // Colours for the HTML view: tags in one colour, attribute values in another
  function colourHtml(html) {
    return html.split(/(<!--[\s\S]*?-->|<[^>]*>)/).map(function (part, i) {
      if (i % 2 === 0) { return esc(part); }
      if (part.indexOf("<!--") === 0) { return "<span class=\"ce-com\">" + esc(part) + "</span>"; }
      return "<span class=\"ce-tag\">" + esc(part).replace(/"[^"]*"/g, function (v) { return "<span class=\"ce-str\">" + v + "</span>"; }) + "</span>";
    }).join("");
  }

  function draw() {
    clearTimeout(runTimer);
    hasRun = true;
    cover.hidden = true;
    runButton.removeAttribute("data-runfirst");
    frame.srcdoc = previewPage(area.value);
    htmlView.innerHTML = colourHtml(MR.toHtml(area.value));
  }

  // The yellow box: marks that did not work, then tips. Each has its line number.
  function check() {
    var list = MR.problems(area.value), fixes = list.filter(function (p) { return !p.tip; });
    list = fixes.concat(list.filter(function (p) { return p.tip; }));
    helpList.textContent = "";
    help.hidden = !list.length;
    list.slice(0, 6).forEach(function (p) {
      var li = document.createElement("li");
      li.innerHTML = "<strong>Line " + p.line + ":</strong> " + (p.tip ? "Tip: " : "") + p.html;
      helpList.appendChild(li);
    });
    if (list.length > 6) { helpList.appendChild(document.createElement("li")).textContent = "…and " + (list.length - 6) + " more. Fix these first, then press Run again."; }
    if (list.length) {
      gotoButton.textContent = "Show me line " + list[0].line;
      gotoButton.setAttribute("data-line", list[0].line);
    }
    return fixes.length;
  }

  gotoButton.addEventListener("click", function () {
    var lines = area.value.split("\n"), n = Math.min(lines.length, Number(gotoButton.getAttribute("data-line")) || 1);
    var start = lines.slice(0, n - 1).join("\n").length + (n > 1 ? 1 : 0);
    area.focus({ preventScroll: true });
    area.setSelectionRange(start, start + lines[n - 1].length);
    area.scrollTop = Math.max(0, (n - 3) * (parseFloat(window.getComputedStyle(area).lineHeight) || 20));
    syncScroll();
    SR.reveal(area.parentNode.parentNode, false);
  });

  function stale() {
    runButton.setAttribute("data-runfirst", "");
    if (!hasRun) { cover.textContent = "Press ▶ Run to see your page."; cover.classList.remove("is-loading"); cover.hidden = false; }
  }

  // Run: "Loading..." for a moment, then the page is drawn and checked, and a phone glides down to it
  runButton.addEventListener("click", function () {
    var typing = SR.keyboardOpen();
    typing = SR.closeKeyboard() || typing;
    clearTimeout(runTimer);
    save();
    cover.innerHTML = "<span class=\"hc-dots\">Loading</span>";
    cover.classList.add("is-loading");
    cover.hidden = false;
    say("");
    runTimer = setTimeout(function () {
      cover.classList.remove("is-loading");
      draw();
      var count = check();
      say(count ? "Your page is showing, but " + (count === 1 ? "there is 1 thing" : "there are " + count + " things") + " to fix. Read the yellow box." : "Your page is showing.", count > 0);
      if (!root.classList.contains("ce--full")) { SR.reveal($("[data-view]"), typing, help.hidden || window.innerWidth >= 1024 ? $("[data-previewhead]") : help); }
    }, 700);
  });

  // Page | HTML
  var viewTabs = Array.prototype.slice.call(root.querySelectorAll("[data-viewtab]"));
  function showView(name) {
    viewTabs.forEach(function (tab) {
      var on = tab.getAttribute("data-viewtab") === name;
      tab.setAttribute("aria-selected", on ? "true" : "false");
      tab.tabIndex = on ? 0 : -1;
    });
    frame.hidden = name !== "page";
    htmlView.hidden = name !== "html";
  }
  viewTabs.forEach(function (tab, i) {
    tab.addEventListener("click", function () { showView(tab.getAttribute("data-viewtab")); });
    tab.addEventListener("keydown", function (event) {
      if (event.key !== "ArrowLeft" && event.key !== "ArrowRight") { return; }
      var next = viewTabs[(i + 1) % viewTabs.length];
      event.preventDefault();
      showView(next.getAttribute("data-viewtab"));
      next.focus();
    });
  });

  /* ---------- 3. Format buttons ---------- */

  // Puts a mark at both ends of the selection, or takes it off if it is already there
  function wrap(mark, placeholder) {
    var a = area.selectionStart, b = area.selectionEnd, v = area.value, text = v.slice(a, b), n = mark.length, ch = mark.charAt(0);
    var lead = /^\s*/.exec(text)[0].length, tail = /\s*$/.exec(text)[0].length;
    if (text.trim()) { a += lead; b -= tail; text = v.slice(a, b); }   // spaces stay outside the marks, or the mark does not work
    var before = 0, after = 0;
    while (v.charAt(a - before - 1) === ch) { before++; }
    while (v.charAt(b + after) === ch) { after++; }
    var on = function (count) { return n === 1 ? count % 2 === 1 : count >= n; };   // one * is italic, two are bold
    if (on(before) && on(after)) {
      area.setSelectionRange(a - n, b + n);
      insert(text);
      area.setSelectionRange(a - n, b - n);
      return;
    }
    text = text || placeholder;
    area.setSelectionRange(a, b);
    insert(mark + text + mark);
    area.setSelectionRange(a + n, a + n + text.length);
  }

  // The start and end of the whole lines that hold the selection
  function wholeLines() {
    var v = area.value, a = area.selectionStart, b = area.selectionEnd;
    if (b > a && v.charAt(b - 1) === "\n") { b--; }
    var start = v.lastIndexOf("\n", a - 1) + 1, end = v.indexOf("\n", b);
    if (a === 0) { start = 0; }
    return { start: start, end: end === -1 ? v.length : end };
  }

  function replaceRange(start, end, text) {
    area.setSelectionRange(start, end);
    insert(text);
    area.setSelectionRange(start, start + text.length);
  }

  // Bullets, numbers, tasks and quotes: adds the mark to each selected line, or removes it if every line has it
  var LINE_MARKS = {
    bullets: { has: /^\s*[-*+] (?!\[[ xX]\] )/, add: function () { return "- "; } },
    numbers: { has: /^\s*\d+\. /, add: function (n) { return n + ". "; } },
    tasks: { has: /^\s*[-*+] \[[ xX]\] /, add: function () { return "- [ ] "; } },
    quote: { has: /^\s*> ?/, add: function () { return "> "; } }
  };
  function prefix(kind, placeholder) {
    var r = wholeLines(), lines = area.value.slice(r.start, r.end).split("\n"), def = LINE_MARKS[kind], count = 0;
    var filled = lines.filter(function (l) { return l.trim(); });
    var remove = filled.length > 0 && filled.every(function (l) { return def.has.test(l); });
    if (!filled.length) { lines = [placeholder]; }
    var out = lines.map(function (line) {
      if (!line.trim()) { return line; }
      if (remove) { return line.replace(def.has, ""); }
      var indent = /^\s*/.exec(line)[0], rest = line.slice(indent.length);
      if (kind !== "quote") { rest = rest.replace(/^(?:[-*+] (?:\[[ xX]\] )?|\d+\. )/, ""); }   // one kind of list mark at a time
      return indent + def.add(++count) + rest;
    }).join("\n");
    replaceRange(r.start, r.end, out);
  }

  // Heading: none, #, ##, ### and back to none
  function heading() {
    var r = wholeLines(), line = area.value.slice(r.start, r.end).split("\n")[0], end = r.start + line.length;
    var m = /^(#{1,6})\s+/.exec(line), level = m ? m[1].length : 0, text = m ? line.slice(m[0].length) : line;
    replaceRange(r.start, end, level >= 3 ? text : "###".slice(0, level + 1) + " " + (text || "Heading"));
  }

  // A block (table or code) needs a blank line above and below it
  function block(text, select) {
    var a = area.selectionStart, b = area.selectionEnd, v = area.value;
    var up = v.slice(0, a), down = v.slice(b);
    var before = !up || /\n\n$/.test(up) ? "" : /\n$/.test(up) ? "\n" : "\n\n";
    var after = /^\n\n/.test(down) ? "" : /^\n/.test(down) ? "\n" : down ? "\n\n" : "\n";
    insert(before + text + after);
    var at = a + before.length + text.indexOf(select);
    area.setSelectionRange(at, at + select.length);
  }

  function link(picture) {
    var a = area.selectionStart, text = area.value.slice(a, area.selectionEnd) || (picture ? "Describe the picture" : "Link words");
    var address = picture ? "https://example.com/picture.png" : "https://example.com";
    insert((picture ? "!" : "") + "[" + text + "](" + address + ")");
    var at = a + (picture ? 2 : 1) + text.length + 2;
    area.setSelectionRange(at, at + address.length);   // the address is selected, ready to type over
  }

  var FORMATS = {
    heading: heading,
    bold: function () { wrap("**", "bold text"); },
    italic: function () { wrap("*", "italic text"); },
    link: function () { link(false); },
    picture: function () { link(true); },
    bullets: function () { prefix("bullets", "Item"); },
    numbers: function () { prefix("numbers", "Step"); },
    tasks: function () { prefix("tasks", "Job"); },
    quote: function () { prefix("quote", "Quote"); },
    code: function () {
      var text = area.value.slice(area.selectionStart, area.selectionEnd);
      if (text.indexOf("\n") === -1 && text) { wrap("`", "code"); return; }
      var body = text.replace(/\n$/, "") || "your code";
      block("```\n" + body + "\n```", body);
    },
    table: function () { block("| Name | Score |\n|---|---|\n| Sam | 10 |", "Name"); }
  };
  Array.prototype.forEach.call(root.querySelectorAll("[data-format]"), function (button) {
    button.addEventListener("mousedown", function (event) { event.preventDefault(); });   // the box keeps its selection and the phone keyboard stays
    button.addEventListener("click", function () { area.focus({ preventScroll: true }); FORMATS[button.getAttribute("data-format")](); });
  });

  /* ---------- 4. Files and copying ---------- */

  function fileName(ending) {
    var name = nameBox.value.trim().replace(/[\\\/:*?"<>|]+/g, "-").replace(/\.(md|markdown|txt|html?)$/i, "");
    return (name || "notes") + ending;
  }

  function download(name, text, type) {
    var url = URL.createObjectURL(new Blob([text], { type: type }));
    var a = document.createElement("a");
    a.href = url;
    a.download = name;
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
    setTimeout(function () { URL.revokeObjectURL(url); }, 2000);
  }

  // For files and pasting elsewhere: scripts, frames and on... settings from the Markdown are taken out
  function cleanDoc(src) {
    var doc = parse(src);
    Array.prototype.forEach.call(doc.querySelectorAll("script, iframe, object, embed, meta, base, link, form"), function (el) { el.remove(); });
    Array.prototype.forEach.call(doc.querySelectorAll("*"), function (el) {
      Array.prototype.slice.call(el.attributes).forEach(function (at) {
        if (/^on/i.test(at.name) || /^\s*(javascript|vbscript):/i.test(at.value)) { el.removeAttribute(at.name); }
      });
    });
    return doc;
  }

  // Word and Google Docs ignore most style sheets, so the important styles go on each element
  var INLINE = {
    table: "border-collapse:collapse", th: "border:1px solid #666;padding:4px 10px;background:#eef2f6", td: "border:1px solid #666;padding:4px 10px",
    code: "font-family:Consolas,monospace;background:#eef2f6", pre: "font-family:Consolas,monospace;background:#eef2f6;padding:10px",
    blockquote: "border-left:4px solid #94a3b8;margin-left:0;padding-left:12px;color:#475569", ".md-alert": "border-left:5px solid #1d4ed8;padding-left:12px"
  };
  function richHtml(src) {
    var doc = cleanDoc(src);
    Array.prototype.forEach.call(doc.querySelectorAll("input[type=checkbox]"), function (box) { box.replaceWith(box.checked ? "☒" : "☐"); });   // tick boxes do not paste
    Object.keys(INLINE).forEach(function (selector) {
      Array.prototype.forEach.call(doc.querySelectorAll(selector), function (el) { el.setAttribute("style", INLINE[selector] + ";" + (el.getAttribute("style") || "")); });
    });
    return { html: doc.body.innerHTML, text: doc.body.textContent };
  }

  // Copies through the browser's own copy event, so nothing from the Markdown is ever put into this page
  function copy(data, done) {
    function onCopy(event) {
      Object.keys(data).forEach(function (type) { event.clipboardData.setData(type, data[type]); });
      event.preventDefault();
    }
    var ok = false;
    document.addEventListener("copy", onCopy);
    try { ok = document.execCommand("copy"); } catch (e) { ok = false; }
    document.removeEventListener("copy", onCopy);
    say(ok ? done : "Your browser did not allow copying. Use Download instead.", !ok);
  }

  function empty() {
    if (area.value.trim()) { return false; }
    say("The page is empty. Type something first, or choose a sample.", true);
    return true;
  }

  $("[data-savemd]").addEventListener("click", function () {
    if (empty()) { return; }
    download(fileName(".md"), area.value, "text/markdown");
    baseline = area.value;
    say("Saved as " + fileName(".md") + " in your downloads.");
  });
  $("[data-savehtml]").addEventListener("click", function () {
    if (empty()) { return; }
    var doc = cleanDoc(area.value), title = (doc.querySelector("h1") || {}).textContent || fileName("");
    var page = MR.page("").replace("<meta charset=\"utf-8\">", function (m) { return m + "<meta name=\"viewport\" content=\"width=device-width, initial-scale=1\"><title>" + esc(title) + "</title>"; })
      .replace("body{margin:14px;", "body{max-width:48rem;margin:0 auto;padding:16px;")
      .replace("</body>", function () { return doc.head.innerHTML + doc.body.innerHTML + "</body>"; });
    download(fileName(".html"), page, "text/html");
    say("Saved as " + fileName(".html") + " in your downloads. Open it in any web browser.");
  });
  $("[data-copyhtml]").addEventListener("click", function () {
    if (!empty()) { copy({ "text/plain": MR.toHtml(area.value) }, "HTML code copied."); }
  });
  $("[data-copyrich]").addEventListener("click", function () {
    if (empty()) { return; }
    var rich = richHtml(area.value);
    copy({ "text/html": rich.html, "text/plain": rich.text }, "Copied. Now paste into Word, Google Docs or an email.");
  });

  var fileBox = $("[data-open]");
  fileBox.addEventListener("change", function () {
    var file = fileBox.files[0];
    fileBox.value = "";
    if (!file) { return; }
    if (!/\.(md|markdown|txt)$/i.test(file.name) && !/^text\//.test(file.type)) { say("Choose a .md, .markdown or .txt file.", true); return; }
    if (file.size > MAX_FILE) { say("That file is too big. Choose a file smaller than 500 KB.", true); return; }
    ask("Open this file?", "Opening a file replaces your text. Text you have not downloaded will be lost.", "Yes, open the file", function () {
      var reader = new FileReader();
      reader.onload = function () {
        load(String(reader.result).replace(/\r\n?/g, "\n"), file.name.replace(/\.[^.]*$/, "") + ".md");
        say("Opened " + file.name + ". Press ▶ Run to see it.");
      };
      reader.onerror = function () { say("That file could not be read.", true); };
      reader.readAsText(file);
    });
  });

  /* ---------- 5. Saving, samples, Clear ---------- */

  var SAMPLES = window.MarkdownEditorSamples || [];
  var sampleBox = $("[data-samples]");
  var baseline = "";   // the text as it was last loaded or downloaded: anything else is unsaved work
  var saveTimer = null;

  function save() {
    clearTimeout(saveTimer);
    store(STORE_KEY, JSON.stringify({ text: area.value, name: nameBox.value, base: baseline }));
  }
  function changed() {
    stale();
    clearTimeout(saveTimer);
    saveTimer = setTimeout(save, 500);
  }
  window.addEventListener("pagehide", save);
  nameBox.addEventListener("input", function () { clearTimeout(saveTimer); saveTimer = setTimeout(save, 500); });

  function ask(title, message, yes, go) {
    if (!area.value.trim() || area.value === baseline) { go(); return; }
    window.siteConfirm({ title: title, message: message, confirmText: yes }).then(function (ok) {
      if (ok) { go(); } else { sampleBox.value = ""; }
    });
  }

  function load(text, name) {
    area.value = text;
    nameBox.value = name;
    baseline = text;
    area.scrollTop = 0;
    hasRun = false;
    frame.srcdoc = "";
    htmlView.textContent = "";
    help.hidden = true;
    paint();
    stale();
    save();
  }

  SAMPLES.forEach(function (sample) {
    var option = document.createElement("option");
    option.value = sample.id;
    option.textContent = sample.name;
    sampleBox.appendChild(option);
  });
  sampleBox.addEventListener("change", function () {
    var chosen = SAMPLES.filter(function (s) { return s.id === sampleBox.value; })[0];
    if (!chosen) { return; }
    ask("Replace your text with a sample?", "Text you have not downloaded will be lost.", "Yes, load the sample", function () {
      load(chosen.lines.join("\n"), (chosen.id === "readme" ? "README" : chosen.id === "blank" ? "notes" : chosen.id) + ".md");
      say(chosen.id === "blank" ? "Blank page." : "Sample loaded: " + chosen.name + ". Press ▶ Run to see it.");
    });
  });

  $("[data-clear]").addEventListener("click", function () {
    ask("Clear your text?", "This wipes the whole page. Text you have not downloaded will be lost.", "Yes, clear", function () {
      load("", "notes.md");
      sampleBox.value = "";
      say("Cleared.");
    });
  });

  /* ---------- 6. Text size, full screen, drag bar ---------- */

  var SIZES = [10, 11, 12, 14, 16, 18, 20, 24, 28, 32];
  var sizeIndex = SIZES.indexOf(window.matchMedia && window.matchMedia("(pointer: coarse)").matches ? 16 : 14);
  var savedSize = SIZES.indexOf(parseInt(read(STORE_KEY + "-fs"), 10));
  if (savedSize !== -1) { sizeIndex = savedSize; }
  var smaller = $("[data-smaller]"), bigger = $("[data-bigger]");
  function applySize() {
    root.style.setProperty("--ce-fs", SIZES[sizeIndex] + "px");
    smaller.disabled = sizeIndex === 0;
    bigger.disabled = sizeIndex === SIZES.length - 1;
    paint();
  }
  function changeSize(step) {
    sizeIndex = Math.max(0, Math.min(SIZES.length - 1, sizeIndex + step));
    applySize();
    store(STORE_KEY + "-fs", String(SIZES[sizeIndex]));
  }
  smaller.addEventListener("click", function () { changeSize(-1); });
  bigger.addEventListener("click", function () { changeSize(1); });

  var fullButton = $("[data-full]");
  function setFull(on) {
    root.classList.toggle("ce--full", on);
    document.documentElement.classList.toggle("ce-full-open", on);
    fullButton.textContent = on ? "Exit full screen" : "Full screen";
    fullButton.setAttribute("aria-pressed", on ? "true" : "false");
    paint();
    if (hasRun) { frame.srcdoc = previewPage(area.value); }   // bigger text in the preview on a projector
  }
  fullButton.addEventListener("click", function () {
    var on = !root.classList.contains("ce--full");
    setFull(on);
    if (on && root.requestFullscreen) { root.requestFullscreen().catch(function () { /* the page cover is enough */ }); }
    if (!on && document.fullscreenElement) { document.exitFullscreen().catch(function () {}); }
  });
  document.addEventListener("fullscreenchange", function () {
    if (!document.fullscreenElement && root.classList.contains("ce--full")) { setFull(false); }
  });
  document.addEventListener("keydown", function (event) {
    if (event.key === "Escape" && root.classList.contains("ce--full") && !document.fullscreenElement) { setFull(false); }
  });

  // Drag bar between the code and the preview (1024px and up): the same as in the HTML, CSS and JavaScript Editor
  var workspace = $(".ce-workspace"), bar = document.createElement("div");
  bar.className = "ce-split";
  bar.setAttribute("role", "separator");
  bar.setAttribute("aria-orientation", "vertical");
  bar.setAttribute("aria-label", "Width of the code box");
  bar.setAttribute("aria-valuemin", "25");
  bar.setAttribute("aria-valuemax", "75");
  bar.tabIndex = 0;
  workspace.appendChild(bar);
  var ratio = parseFloat(read(STORE_KEY + "-split")) || 0.5;
  function setSplit(value) {
    ratio = Math.max(0.25, Math.min(0.75, value));
    root.style.setProperty("--ce-colA", (ratio * 100).toFixed(2) + "fr");
    root.style.setProperty("--ce-colB", ((1 - ratio) * 100).toFixed(2) + "fr");
    root.style.setProperty("--ce-split", ratio.toFixed(4));
    bar.setAttribute("aria-valuenow", String(Math.round(ratio * 100)));
  }
  function saveSplit() { store(STORE_KEY + "-split", ratio.toFixed(4)); }
  bar.addEventListener("pointerdown", function (event) {
    if (event.button !== 0) { return; }
    event.preventDefault();
    bar.setPointerCapture(event.pointerId);
    bar.classList.add("is-dragging");
    bar.focus();
  });
  bar.addEventListener("pointermove", function (event) {
    if (!bar.hasPointerCapture(event.pointerId)) { return; }
    var box = workspace.getBoundingClientRect();
    setSplit((event.clientX - box.left - 10) / (box.width - 20));
  });
  ["pointerup", "pointercancel"].forEach(function (type) {
    bar.addEventListener(type, function (event) {
      if (!bar.hasPointerCapture(event.pointerId)) { return; }
      bar.releasePointerCapture(event.pointerId);
      bar.classList.remove("is-dragging");
      saveSplit();
    });
  });
  bar.addEventListener("dblclick", function () { setSplit(0.5); saveSplit(); });
  bar.addEventListener("keydown", function (event) {
    var step = event.shiftKey ? 0.1 : 0.02;
    if (event.key === "ArrowLeft") { setSplit(ratio - step); }
    else if (event.key === "ArrowRight") { setSplit(ratio + step); }
    else if (event.key === "Home") { setSplit(0.5); }
    else { return; }
    event.preventDefault();
    saveSplit();
  });
  setSplit(ratio);

  /* ---------- Start ---------- */

  var saved = null;
  try { saved = JSON.parse(read(STORE_KEY) || "null"); } catch (e) { saved = null; }
  root.hidden = false;
  if (saved && typeof saved.text === "string") {
    area.value = saved.text;
    baseline = typeof saved.base === "string" ? saved.base : "";
    if (typeof saved.name === "string") { nameBox.value = saved.name; }
  }
  applySize();
  stale();
  if (window.ResizeObserver) { new ResizeObserver(function () { paint(); }).observe(area); }
})();
