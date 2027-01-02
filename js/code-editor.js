/* HTML, CSS and JavaScript Editor (Tools menu). Everything runs in the visitor's browser; code and pictures are never uploaded.
   The box marked data-codeeditor starts hidden and this script shows it, so without JavaScript only the <noscript> note is seen.

   Parts of this file:
   1. Starter code and small helpers
   2. Syntax colouring (small regex colourers for HTML, CSS and JavaScript)
   3. Code boxes: a transparent <textarea> laid over a coloured <pre>, with line numbers and synced scrolling
   4. Pictures: reading files, swapping file names for data URLs, warnings about names that do not match
   5. Preview: building the page for the sandboxed iframe and listening for error messages from it
   6. Download: a ZIP made in the browser
   7. Saving in localStorage, tabs, Reset and start-up */
(function () {
  "use strict";

  var root = document.querySelector("[data-codeeditor]");
  if (!root) { return; }

  /* ---------- 1. Starter code and helpers ---------- */

  // The editor opens with an empty page (the "Blank page" sample). The other samples are in js/code-editor-samples.js.
  var SAMPLES = window.CodeEditorSamples || { list: [], blank: { html: "<!DOCTYPE html>\n<html>\n<body>\n\n</body>\n</html>", css: "/* CSS goes here */", js: "// JavaScript goes here" } };
  var STARTER = SAMPLES.blank;

  var LANGS = ["html", "css", "js"];
  var STORE_KEY = "computelounge-code-editor-v1";
  var MAX_IMAGE_BYTES = 2 * 1024 * 1024;
  var IMAGE_EXT = /\.(png|jpe?g|gif|svg|webp|avif|bmp|ico)$/i;
  var DEBOUNCE_MS = 500;
  var MAX_IMAGES = 50;                       // pictures are kept in memory, so there is a limit in number and in total size
  var MAX_TOTAL_BYTES = 25 * 1024 * 1024;

  function $(selector) { return root.querySelector(selector); }

  function escapeHtml(text) {
    return text.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
  }

  function span(cls, text) { return "<span class=\"ce-" + cls + "\">" + escapeHtml(text) + "</span>"; }

  /* ---------- 2. Syntax colouring ---------- */
  // Each colourer takes plain text and returns safe HTML (every piece of text is escaped).

  // Goes through text with a global regex; classify(match) returns a class name or "" for plain text.
  function colourWith(text, regex, classify) {
    var out = "", last = 0, m;
    regex.lastIndex = 0;
    while ((m = regex.exec(text)) !== null) {
      if (m[0] === "") { regex.lastIndex++; continue; }
      out += escapeHtml(text.slice(last, m.index));
      var cls = classify(m);
      out += cls ? span(cls, m[0]) : escapeHtml(m[0]);
      last = m.index + m[0].length;
    }
    return out + escapeHtml(text.slice(last));
  }

  var JS_KEYWORDS = "var|let|const|function|return|if|else|for|while|do|break|continue|switch|case|default|new|this|class|extends|" +
    "typeof|instanceof|true|false|null|undefined|try|catch|finally|throw|in|of|async|await|import|export|delete|void";
  var JS_RE = new RegExp(
    "(\\/\\/[^\\n]*|\\/\\*[\\s\\S]*?(?:\\*\\/|$))" +                                  // 1 comment
    "|(\"(?:\\\\.|[^\"\\\\\\n])*\"?|'(?:\\\\.|[^'\\\\\\n])*'?|`(?:\\\\[\\s\\S]|[^`\\\\])*`?)" + // 2 string
    "|(\\b(?:" + JS_KEYWORDS + ")\\b)" +                                               // 3 keyword
    "|(\\b\\d+(?:\\.\\d+)?\\b)" +                                                       // 4 number
    "|(\\b[A-Za-z_$][\\w$]*(?=\\())", "g");                                             // 5 function call

  function colourJs(text) {
    return colourWith(text, JS_RE, function (m) {
      return m[1] ? "com" : m[2] ? "str" : m[3] ? "kw" : m[4] ? "num" : m[5] ? "fn" : "";
    });
  }

  // CSS: a small scanner that knows whether it is in a selector, a property name or a value.
  var CSS_GROUP_AT = /^\s*@(media|supports|keyframes|-webkit-keyframes|container|layer)\b/i;
  var CSS_VALUE_RE = /(#[0-9a-fA-F]{3,8}\b)|(-?\d*\.?\d+(?:px|em|rem|%|vh|vw|s|ms|deg|fr|ch|pt)?\b)|(!important)/g;

  function colourCssValue(text) {
    return colourWith(text, CSS_VALUE_RE, function (m) { return m[3] ? "kw" : "num"; });
  }

  function colourCss(text) {
    var out = "", buf = "", mode = "sel", stack = [], i = 0, n = text.length;

    function flush() {
      if (!buf) { return; }
      if (mode === "sel") { out += /^\s*@/.test(buf) ? colourWith(buf, /@[\w-]+/g, function () { return "kw"; }) : span("sel", buf); }
      else if (mode === "prop") { out += span("prop", buf); }
      else { out += colourCssValue(buf); }
      buf = "";
    }
    function afterClose() { mode = stack.length && stack[stack.length - 1] === "rule" ? "prop" : "sel"; }

    while (i < n) {
      var ch = text.charAt(i), two = text.substr(i, 2);
      if (two === "/*") {
        flush();
        var endC = text.indexOf("*/", i + 2);
        endC = endC === -1 ? n : endC + 2;
        out += span("com", text.slice(i, endC));
        i = endC;
      } else if (ch === "\"" || ch === "'") {
        var j = i + 1;
        while (j < n && text.charAt(j) !== ch && text.charAt(j) !== "\n") { j += text.charAt(j) === "\\" ? 2 : 1; }
        j = Math.min(n, j + (text.charAt(j) === ch ? 1 : 0));
        flush();
        out += span("str", text.slice(i, j));
        i = j;
      } else if (ch === "{") {
        var isGroup = mode === "sel" && CSS_GROUP_AT.test(buf);
        flush();
        out += "{";
        stack.push(isGroup ? "group" : "rule");
        mode = isGroup ? "sel" : "prop";
        i++;
      } else if (ch === "}") {
        flush();
        out += "}";
        stack.pop();
        afterClose();
        i++;
      } else if (ch === ":" && mode === "prop") {
        flush();
        out += ":";
        mode = "val";
        i++;
      } else if (ch === ";") {
        flush();
        out += ";";
        if (mode === "val") { mode = "prop"; }
        i++;
      } else {
        buf += ch;
        i++;
      }
    }
    flush();
    return out;
  }

  // HTML: comments, tags with their attributes, and the inside of <style> and <script> (coloured as CSS and JavaScript).
  var HTML_TOKEN_RE = /(<!--[\s\S]*?(?:-->|$))|(<(script|style)\b[^>]*>)([\s\S]*?)(<\/\3\s*>|$)|(<\/?[A-Za-z!][^>]*>?)/gi;
  var TAG_PART_RE = /^<\/?!?[A-Za-z0-9-]*|"[^"]*"?|'[^']*'?|[A-Za-z_:@][\w:.-]*/g;

  function colourTag(tag) {
    var first = true;
    return colourWith(tag, TAG_PART_RE, function (m) {
      if (first) { first = false; return "tag"; }
      return m[0].charAt(0) === "\"" || m[0].charAt(0) === "'" ? "str" : "attr";
    });
  }

  // colourWith cannot nest (a <style> block holds CSS), so HTML has its own loop.
  function colourHtml(text) {
    var out = "", last = 0, m;
    HTML_TOKEN_RE.lastIndex = 0;
    while ((m = HTML_TOKEN_RE.exec(text)) !== null) {
      if (m[0] === "") { HTML_TOKEN_RE.lastIndex++; continue; }
      out += escapeHtml(text.slice(last, m.index));
      if (m[1] !== undefined) { out += span("com", m[1]); }
      else if (m[2] !== undefined) {
        out += colourTag(m[2]) + (m[3].toLowerCase() === "style" ? colourCss(m[4]) : colourJs(m[4])) + colourTag(m[5]);
      } else { out += colourTag(m[6]); }
      last = m.index + m[0].length;
    }
    return out + escapeHtml(text.slice(last));
  }

  var COLOURERS = { html: colourHtml, css: colourCss, js: colourJs };

  /* ---------- 3. Code boxes ---------- */

  var boxes = {};          // lang -> { area, pre, gutter }
  var timer = null;
  var wrapOn = false;      // Wrap: on/off (set at start-up)
  var escapeArmed = false; // true after Esc, so the next Tab leaves the box instead of adding spaces
  var NAMES = { html: "HTML code", css: "CSS code", js: "JavaScript code" };

  function buildBox(lang) {
    var panel = $("[data-panel=\"" + lang + "\"]");
    var gutter = document.createElement("pre");
    gutter.className = "ce-gutter";
    gutter.setAttribute("aria-hidden", "true");
    var wrap = document.createElement("div");
    wrap.className = "ce-codewrap";
    var pre = document.createElement("pre");
    pre.className = "ce-highlight";
    pre.setAttribute("aria-hidden", "true");
    var area = document.createElement("textarea");
    area.className = "ce-area";
    area.setAttribute("aria-label", NAMES[lang]);
    area.setAttribute("aria-describedby", "ce-keynote");
    area.setAttribute("wrap", "off");
    area.setAttribute("spellcheck", "false");
    area.setAttribute("autocomplete", "off");
    area.setAttribute("autocapitalize", "off");
    area.setAttribute("autocorrect", "off");
    var measure = document.createElement("div");
    measure.className = "ce-measure";
    measure.setAttribute("aria-hidden", "true");
    wrap.appendChild(pre);
    wrap.appendChild(area);
    wrap.appendChild(measure);
    panel.appendChild(gutter);
    panel.appendChild(wrap);
    boxes[lang] = { area: area, pre: pre, gutter: gutter, measure: measure };

    area.addEventListener("input", function () { paint(lang); changed(); });
    area.addEventListener("scroll", function () { syncScroll(lang); });
    area.addEventListener("keydown", function (event) { onKey(event, area); });
    area.addEventListener("blur", function () { escapeArmed = false; });
  }

  function paint(lang) {
    var box = boxes[lang];
    var text = box.area.value;
    box.pre.innerHTML = COLOURERS[lang](text) + "\n";   // the extra line keeps the last empty line the same height as the textarea
    box.gutter.textContent = lineNumbers(box, text);
    syncScroll(lang);
  }

  // Line numbers. With Wrap on, a long line takes more than one row, so its number is followed by empty rows.
  // The invisible copy (.ce-measure) gets the same font and the same width as the text inside the typing box,
  // and each line's height is read from it. The coloured copy gets a right padding that matches the typing box's
  // scroll bar, so both wrap at exactly the same place.
  function lineNumbers(box, text) {
    var lines = text.split("\n"), numbers = [], i;
    var cs = window.getComputedStyle(box.area);
    var padLeft = parseFloat(cs.paddingLeft) || 0, padRight = parseFloat(cs.paddingRight) || 0;
    var width = box.area.clientWidth - padLeft - padRight;
    if (!wrapOn || width <= 0) {   // Wrap off, or the box is hidden (another tab): one number per line
      box.pre.style.paddingRight = "";
      for (i = 1; i <= lines.length; i++) { numbers.push(i); }
      return numbers.join("\n");
    }
    box.pre.style.paddingRight = (box.area.parentNode.clientWidth - box.area.clientWidth + padRight) + "px";
    var m = box.measure, row = parseFloat(cs.lineHeight) || 20, html = "";
    m.style.width = width + "px";
    m.style.fontFamily = cs.fontFamily; m.style.fontSize = cs.fontSize; m.style.lineHeight = cs.lineHeight;
    m.style.letterSpacing = cs.letterSpacing; m.style.tabSize = cs.tabSize;
    for (i = 0; i < lines.length; i++) { html += "<div>" + (escapeHtml(lines[i]) || " ") + "</div>"; }
    m.innerHTML = html;
    for (i = 0; i < lines.length; i++) {
      numbers.push(i + 1);
      for (var extra = Math.round(m.children[i].offsetHeight / row) - 1; extra > 0; extra--) { numbers.push(""); }
    }
    m.innerHTML = "";
    return numbers.join("\n");
  }

  function syncScroll(lang) {
    var box = boxes[lang];
    box.pre.scrollTop = box.area.scrollTop;
    box.pre.scrollLeft = box.area.scrollLeft;
    box.gutter.scrollTop = box.area.scrollTop;
  }

  // Tab inserts two spaces. Esc followed by Tab leaves the box (so keyboard users are never trapped).
  function onKey(event, area) {
    if (event.key === "Escape") { escapeArmed = true; return; }
    if (event.key === "Tab" && !event.shiftKey && !event.ctrlKey && !event.altKey && !event.metaKey) {
      if (escapeArmed) { escapeArmed = false; return; }
      event.preventDefault();
      // insertText keeps Undo working; setRangeText is the fallback
      var done = false;
      try { done = document.execCommand("insertText", false, "  "); } catch (e) { done = false; }
      if (!done) {
        area.setRangeText("  ", area.selectionStart, area.selectionEnd, "end");
        area.dispatchEvent(new Event("input", { bubbles: true }));
      }
      return;
    }
    escapeArmed = false;
  }

  function getCode() {
    return { html: boxes.html.area.value, css: boxes.css.area.value, js: boxes.js.area.value };
  }

  function setCode(code) {
    LANGS.forEach(function (lang) { boxes[lang].area.value = code[lang]; paint(lang); });
  }

  /* ---------- 3b. Pages (several HTML files that share one style.css and one script.js) ---------- */

  var pages = [{ name: "index.html", html: "" }];   // the HTML of the page being edited lives in the HTML box until you switch pages
  var current = 0;
  var pageList = $("[data-pagelist]");

  function syncCurrent() { pages[current].html = boxes.html.area.value; }

  // The whole site: every page, which page is open, and the shared CSS and JavaScript.
  function getAll() {
    syncCurrent();
    return {
      v: 2, current: current, css: boxes.css.area.value, js: boxes.js.area.value,
      pages: pages.map(function (page) { return { name: page.name, html: page.html }; })
    };
  }

  function stateJson() { return JSON.stringify(getAll()); }

  function setAll(state) {
    pages = state.pages.map(function (page) { return { name: page.name, html: page.html }; });
    current = Math.min(Math.max(state.current || 0, 0), pages.length - 1);
    setCode({ html: pages[current].html, css: state.css, js: state.js });
    drawPages();
  }

  // A single page of code (a sample, or the blank page) becomes a one-page site.
  function setSite(code) {
    setAll({ pages: [{ name: "index.html", html: code.html }], current: 0, css: code.css, js: code.js });
  }

  function pageIndex(name) {
    for (var i = 0; i < pages.length; i++) { if (pages[i].name.toLowerCase() === name.toLowerCase()) { return i; } }
    return -1;
  }

  function drawPages() {
    pageList.textContent = "";
    var activeChip = null;
    pages.forEach(function (page, index) {
      var chip = document.createElement("button");
      chip.type = "button";
      chip.className = "ce-pagechip";
      chip.textContent = page.name;
      chip.setAttribute("aria-pressed", index === current ? "true" : "false");
      chip.addEventListener("click", function () { openPage(index); });
      pageList.appendChild(chip);
      if (index === current) { activeChip = chip; }
    });
    // With many pages the row scrolls sideways (it stays one line high), so the page being edited is scrolled into view
    if (activeChip) {
      if (activeChip.offsetLeft + activeChip.offsetWidth > pageList.scrollLeft + pageList.clientWidth) { pageList.scrollLeft = activeChip.offsetLeft + activeChip.offsetWidth - pageList.clientWidth; }
      else if (activeChip.offsetLeft < pageList.scrollLeft) { pageList.scrollLeft = activeChip.offsetLeft; }
    }
    $("[data-delpage]").disabled = pages.length < 2;
    boxes.html.area.setAttribute("aria-label", "HTML code for " + pages[current].name);
  }

  function openPage(index, quiet) {
    if (index === current || !pages[index]) { return; }
    syncCurrent();
    current = index;
    boxes.html.area.value = pages[current].html;
    paint("html");
    showTab("html", false);
    drawPages();
    save();
    stale(false);
    if (!quiet) { say("Now editing " + pages[current].name + ". The CSS and JavaScript boxes are shared by all your pages."); statusLine.classList.remove("ce-bad"); }
  }

  // Page names: letters, numbers, dash, underscore and dot. ".html" is added if you leave it off.
  function cleanPageName(text) {
    var name = String(text || "").trim().toLowerCase().replace(/\s+/g, "-").replace(/[^A-Za-z0-9._-]/g, "");
    if (!name) { return ""; }
    if (!/\.html?$/i.test(name)) { name = name.replace(/\.+$/, "") + ".html"; }
    return name === ".html" ? "" : name;
  }

  $("[data-newpage]").addEventListener("click", function () {
    var typed = window.prompt("Name for the new page, for example about.html", "page" + (pages.length + 1) + ".html");
    if (typed === null) { return; }
    var name = cleanPageName(typed);
    if (!name) { say("That name did not work. Use letters, numbers, dashes and underscores, for example about.html."); statusLine.classList.add("ce-bad"); return; }
    if (pageIndex(name) !== -1) { say("You already have a page called " + name + ". Pick a different name."); statusLine.classList.add("ce-bad"); return; }
    syncCurrent();
    pages.push({ name: name, html: STARTER.html });
    current = pages.length - 1;
    boxes.html.area.value = pages[current].html;
    paint("html");
    showTab("html", true);
    drawPages();
    save();
    stale(false);
    say("New page made: " + name + ". Link to it from another page with <a href=\"" + name + "\">.");
    statusLine.classList.remove("ce-bad");
  });

  $("[data-delpage]").addEventListener("click", function () {
    if (pages.length < 2) { return; }
    var name = pages[current].name;
    window.siteConfirm({
      title: "Delete this page?",
      message: "Delete the page " + name + "? Its HTML will be lost. The CSS and JavaScript stay.",
      confirmText: "Yes, delete the page"
    }).then(function (ok) { if (ok) { deletePage(name); } });
  });

  function deletePage(name) {
    if (pages.length < 2) { return; }
    pages.splice(current, 1);
    current = Math.max(0, current - 1);
    boxes.html.area.value = pages[current].html;
    paint("html");
    drawPages();
    save();
    stale(false);
    say(name + " deleted. Now editing " + pages[current].name + ".");
    statusLine.classList.remove("ce-bad");
  }

  /* ---------- 4. Pictures ---------- */

  var images = [];   // { name, file, dataUrl }
  var imageList = $("[data-imagelist]");
  var warningList = $("[data-warnings]");
  var statusLine = $("[data-status]");

  function say(text) { statusLine.textContent = text; }

  function formatSize(bytes) {
    return bytes >= 1048576 ? (bytes / 1048576).toFixed(1) + " MB" : Math.max(1, Math.round(bytes / 1024)) + " KB";
  }

  function addFiles(fileList) {
    var files = Array.prototype.slice.call(fileList);
    var problems = [], pending = files.length, added = 0;
    if (!pending) { return; }
    files.forEach(function (file) {
      if (!/^image\//.test(file.type)) {
        problems.push("“" + file.name + "” is not a picture, so it was not added.");
        finish();
      } else if (file.size > MAX_IMAGE_BYTES) {
        problems.push("“" + file.name + "” is " + (Math.ceil(file.size / 104857.6) / 10) + " MB" + ", which is too big. Each picture can be up to 2 MB. Make it smaller and try again.");
        finish();
      } else {
        var reader = new FileReader();
        reader.onload = function () {
          images = images.filter(function (img) { return img.name !== file.name; });
          var total = images.reduce(function (sum, img) { return sum + img.file.size; }, 0);
          if (images.length >= MAX_IMAGES || total + file.size > MAX_TOTAL_BYTES) {
            problems.push("“" + file.name + "” was not added. You can have up to " + MAX_IMAGES + " pictures and 25 MB of pictures in total. Remove some pictures first.");
            finish();
            return;
          }
          images.push({ name: file.name, file: file, dataUrl: String(reader.result) });
          added++;
          finish();
        };
        reader.onerror = function () {
          problems.push("“" + file.name + "” could not be read.");
          finish();
        };
        reader.readAsDataURL(file);
      }
    });
    function finish() {
      pending--;
      if (pending > 0) { return; }
      drawImageList();
      stale(false);
      var message = [];
      if (added) { message.push(added === 1 ? "1 picture added." : added + " pictures added."); }
      say(message.concat(problems).join(" "));
      statusLine.classList.toggle("ce-bad", problems.length > 0);
    }
  }

  function drawImageList() {
    imageList.textContent = "";
    images.forEach(function (img) {
      var li = document.createElement("li");
      var thumb = document.createElement("img");
      thumb.src = img.dataUrl;
      thumb.alt = "";
      thumb.className = "ce-thumb";
      var name = document.createElement("span");
      name.className = "ce-imgname";
      name.textContent = img.name;
      var size = document.createElement("span");
      size.className = "ce-imgsize";
      size.textContent = formatSize(img.file.size);
      var remove = document.createElement("button");
      remove.type = "button";
      remove.className = "pdf-small";
      remove.textContent = "Remove";
      remove.setAttribute("aria-label", "Remove " + img.name);
      remove.addEventListener("click", function () {
        images = images.filter(function (other) { return other !== img; });
        drawImageList();
        stale(false);
        say("“" + img.name + "” removed.");
        statusLine.classList.remove("ce-bad");
      });
      li.appendChild(thumb);
      li.appendChild(name);
      li.appendChild(size);
      li.appendChild(remove);
      imageList.appendChild(li);
    });
  }

  function findImage(name) {
    var clean = name.replace(/^\.\//, "");
    for (var i = 0; i < images.length; i++) { if (images[i].name === clean) { return images[i]; } }
    return null;
  }

  // A picture name that was not added would make the preview ask our server for /tools/NAME. It gets an empty stand-in instead,
  // which keeps the name so the "could not be loaded" message can still show it.
  var MISSING = "data:,missing:";
  function missing(name) {
    name = name.trim();
    if (!name || name.charAt(0) === "/" || isOnline(name) || !IMAGE_EXT.test(name.replace(/[?#].*$/, ""))) { return ""; }
    return MISSING + encodeURIComponent(name);
  }

  // Replaces exact file names in src="NAME" and url(NAME) with the picture's data URL.
  var SRC_ATTR_RE = /(\bsrc\s*=\s*)(["'])([^"'\n]*)\2/gi;
  var URL_FN_RE = /(url\(\s*)(["']?)([^"')\n]*?)\2(\s*\))/gi;

  function swapNames(text) {
    return text
      .replace(SRC_ATTR_RE, function (all, head, quote, name) {
        var img = findImage(name.trim());
        var url = img ? img.dataUrl : missing(name);
        return url ? head + quote + url + quote : all;
      })
      .replace(URL_FN_RE, function (all, head, quote, name, tail) {
        var img = findImage(name.trim());
        var url = img ? img.dataUrl : missing(name);
        return url ? head + quote + url + quote + tail : all;
      });
  }

  function stripComments(text) { return text.replace(/<!--[\s\S]*?-->/g, "").replace(/\/\*[\s\S]*?\*\//g, ""); }

  function isOnline(name) { return /^(?:[a-z][a-z0-9+.-]*:|\/\/|#)/i.test(name); }

  // Local picture names the code uses: <img src>, any src that ends like a picture, and url() that ends like a picture.
  function referencedNames(code) {
    var found = [];
    function add(name) {
      name = name.trim().replace(/^\.\//, "");
      if (name && !isOnline(name) && found.indexOf(name) === -1) { found.push(name); }
    }
    var html = stripComments(code.html), css = stripComments(code.css), m;
    var imgTag = /<img\b[^>]*?\bsrc\s*=\s*(["'])([^"']*)\1/gi;
    while ((m = imgTag.exec(html)) !== null) { add(m[2]); }
    var srcAny = /\bsrc\s*=\s*(["'])([^"']*)\1/gi;
    while ((m = srcAny.exec(html)) !== null) { if (IMAGE_EXT.test(m[2].trim().replace(/[?#].*$/, ""))) { add(m[2]); } }
    var urlFn = /url\(\s*(["']?)([^"')]*?)\1\s*\)/gi;
    [html, css].forEach(function (text) {
      urlFn.lastIndex = 0;
      while ((m = urlFn.exec(text)) !== null) { if (IMAGE_EXT.test(m[2].trim().replace(/[?#].*$/, ""))) { add(m[2]); } }
    });
    return found;
  }

  function baseName(name) { return name.replace(/\.[^.]*$/, ""); }

  function closeMatch(name) {
    var lower = name.toLowerCase(), i;
    for (i = 0; i < images.length; i++) { if (images[i].name.toLowerCase() === lower) { return images[i].name; } }
    var base = baseName(lower);
    for (i = 0; i < images.length; i++) { if (baseName(images[i].name.toLowerCase()) === base) { return images[i].name; } }
    return "";
  }

  function checkNames(code) {
    var warnings = [];
    referencedNames(code).forEach(function (name) {
      if (findImage(name)) { return; }
      var text = "Your code uses the picture “" + name + "”, but no picture you added has exactly that name. " +
        "Names must match exactly, including capital letters and the ending (such as .jpg or .png).";
      var close = closeMatch(name);
      if (close) { text += " Did you mean “" + close + "”?"; }
      else if (!images.length) { text += " Use Add images to add it."; }
      warnings.push(text);
    });
    warningList.textContent = "";
    warnings.forEach(function (text) {
      var li = document.createElement("li");
      li.textContent = text;
      warningList.appendChild(li);
    });
  }

  /* ---------- 5. Preview ---------- */

  var frame = $("[data-preview]");
  var errorLine = $("[data-error]");
  var renderId = 0;
  var jsStartLine = 0;   // line of the page where the user's JavaScript begins, so error line numbers match the JavaScript box

  // Runs first inside the preview. It tells this page about JavaScript errors and pictures that fail to load.
  function reporterScript(id) {
    return "<script>(function(){function s(o){o.ce=" + id + ";parent.postMessage(o,\"*\");}" +
      "window.onerror=function(m,u,l){s({type:\"error\",message:String(m),line:l});return false;};" +
      "document.addEventListener(\"error\",function(e){var t=e.target;if(t&&t.tagName===\"IMG\"){" +
      "var v=t.getAttribute(\"src\")||\"\";s({type:\"img\",src:v.indexOf(\"" + MISSING + "\")===0?decodeURIComponent(v.slice(" + MISSING.length + ")):v.indexOf(\"data:\")===0?\"\":v});}},true);" +
      "window.addEventListener(\"submit\",function(e){e.preventDefault();});" +   // after the page's own listeners: the preview stays on the page
      "document.addEventListener(\"click\",function(e){var a=e.target&&e.target.closest?e.target.closest(\"a[href]\"):null;if(!a){return;}" +
      "var h=a.getAttribute(\"href\")||\"\";" +
      "if(/^(?:https?:)?\\/\\//i.test(h)){var u=h.indexOf(\"//\")===0?\"https:\"+h:h;if(a.getAttribute(\"target\")!==\"_blank\"){e.preventDefault();window.open(u,\"_blank\");}s({type:\"ext\",href:u});return;}" +
      "if(/^(?:[a-z][a-z0-9+.-]*:|\\/\\/|#)/i.test(h)||!h){return;}" +
      "e.preventDefault();s({type:\"nav\",href:h});});})();<\/script>";
  }

  // Puts the pieces into one page. headBits go in <head>, bodyBits at the end of <body>.
  function assemble(html, headBits, bodyBits) {
    var full = /<!doctype|<html[\s>]/i.test(html);
    if (!full) {
      return "<!DOCTYPE html>\n<html lang=\"en\">\n<head>\n<meta charset=\"utf-8\">\n" +
        "<meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">\n<title>My web page</title>\n" +
        headBits + "</head>\n<body>\n" + html + "\n" + bodyBits + "</body>\n</html>\n";
    }
    var out = html;
    if (/<\/head>/i.test(out)) { out = out.replace(/<\/head>/i, function () { return headBits + "</head>"; }); }
    else if (/<html[^>]*>/i.test(out)) { out = out.replace(/<html[^>]*>/i, function (tag) { return tag + "\n<head>\n" + headBits + "</head>"; }); }
    else { out = headBits + out; }
    if (/<\/body>/i.test(out)) { out = out.replace(/<\/body>/i, function () { return bodyBits + "</body>"; }); }
    else { out += "\n" + bodyBits; }
    return out;
  }

  function previewPage(code, id) {
    var js = code.js.replace(/<\/script/gi, "<\\/script");
    var css = code.css.replace(/<\/style/gi, "<\\/style");
    var scriptTag = "<script>\n" + js + "\n<\/script>\n";
    // The editor adds the CSS and JavaScript boxes itself, so the user's own style.css and script.js links would only be requests that fail.
    var html = code.html
      .replace(/<link\b[^>]*\bhref\s*=\s*(["'])(?:\.\/)?style\.css\1[^>]*>/gi, "")
      .replace(/<script\b[^>]*\bsrc\s*=\s*(["'])(?:\.\/)?script\.js\1[^>]*>\s*<\/script>/gi, "");
    // <base>: without it, a jump link (href="#visit") would load this whole website inside the preview. The same line is in js/html-course.js.
    // form-action: the preview allows forms, so a "submit" listener works, but no form can send anything.
    var page = assemble(swapNames(html),
      "<base href=\"about:srcdoc\"><meta http-equiv=\"Content-Security-Policy\" content=\"form-action 'none'\">" + reporterScript(id) + "\n<style>\n" + swapNames(css) + "\n</style>\n", scriptTag);
    var at = page.lastIndexOf(scriptTag);
    jsStartLine = at === -1 ? 0 : page.slice(0, at + "<script>\n".length).split("\n").length - 1;
    return page;
  }

  // The preview is drawn only by Run (runNow). Any other change just marks Run as the next button (stale).
  var hasRun = false, runTimer = null, runButton = $("[data-run]"), cover = $("[data-cover]");
  function stale(message) {
    if (!hasRun) { cover.textContent = "Press ▶ Run to see your page."; cover.classList.remove("is-loading"); cover.hidden = false; }
    runButton.setAttribute("data-runfirst", "");
    if (message !== false) { say(message || "Changed. Press ▶ Run to see your page."); statusLine.classList.remove("ce-bad"); }
    if (window.HtmlCourse || true) { /* orange Run: CSS in styles.css */ }
  }
  function draw() {
    var code = getCode();
    hasRun = true;
    cover.hidden = true;
    runButton.removeAttribute("data-runfirst");
    renderId++;
    errorLine.textContent = "";
    frame.srcdoc = previewPage(code, renderId);
    checkNames(code);
  }

  window.addEventListener("message", function (event) {
    if (event.source !== frame.contentWindow || !event.data || event.data.ce !== renderId) { return; }
    var data = event.data;
    if (data.type === "error") {
      var line = data.line - jsStartLine;
      var where = line >= 1 ? " on line " + line : "";
      errorLine.textContent = "JavaScript error" + where + ": " + data.message;
    } else if (data.type === "ext") {
      // A link to another website. Websites refuse to be shown inside another page, so the browser opens it in a new tab (the preview allows pop-ups for this).
      var site = String(data.href || "").replace(/^https?:\/\//i, "").replace(/[\/?#].*$/, "").slice(0, 80);
      say("That link goes to " + site + ". Websites cannot be shown inside the preview, so it opens in a new tab. If nothing opened, your browser blocked the pop-up.");
      statusLine.classList.remove("ce-bad");
    } else if (data.type === "nav") {
      var target = data.href.replace(/^\.\//, "").replace(/[?#].*$/, "");
      var found = pageIndex(target);
      if (found !== -1) {
        // A link to another of your pages shows that page in the preview straight away, as a real link would. The code box switches to the same page,
        // so the code and the preview always match. (Only a click on a link does this: typing never redraws the preview, only Run does.)
        openPage(found, true);
        draw();
        say("Showing " + pages[current].name + " in the preview. The code box now shows that page too.");
        statusLine.classList.remove("ce-bad");
      }
      else { errorLine.textContent = "That link goes to “" + target + "”, but you have no page with that name. Use New page to make it."; }
    } else if (data.type === "img") {
      errorLine.textContent = data.src
        ? "A picture could not be loaded: “" + data.src + "”. Check the name or the link."
        : "One of your pictures could not be shown. The file may be damaged.";
    }
  });

  /* ---------- 6. Download ---------- */

  // The ZIP writer below is copied from makeZip in js/pdf-tools.js (a ZIP with no compression), so this page does not load pdf-lib.
  var CRC_TABLE = (function () {
    var table = [];
    for (var n = 0; n < 256; n++) {
      var c = n;
      for (var k = 0; k < 8; k++) c = c & 1 ? 0xedb88320 ^ (c >>> 1) : c >>> 1;
      table[n] = c >>> 0;
    }
    return table;
  })();

  function crc32(bytes) {
    var crc = 0xffffffff;
    for (var i = 0; i < bytes.length; i++) crc = CRC_TABLE[(crc ^ bytes[i]) & 0xff] ^ (crc >>> 8);
    return (crc ^ 0xffffffff) >>> 0;
  }

  // entries: [{ name, bytes (Uint8Array) }]. Returns a Uint8Array holding the ZIP file.
  function makeZip(entries) {
    var encoder = new TextEncoder();
    var now = new Date();
    var time = (now.getHours() << 11) | (now.getMinutes() << 5) | (now.getSeconds() >> 1);
    var date = ((now.getFullYear() - 1980) << 9) | ((now.getMonth() + 1) << 5) | now.getDate();
    var parts = [], central = [], offset = 0;

    function u16(v) { return [v & 255, (v >>> 8) & 255]; }
    function u32(v) { return [v & 255, (v >>> 8) & 255, (v >>> 16) & 255, (v >>> 24) & 255]; }

    entries.forEach(function (entry) {
      var name = encoder.encode(entry.name);
      var crc = crc32(entry.bytes);
      var size = entry.bytes.length;
      // bit 11 of the flags says the file name is UTF-8
      var local = [0x50, 0x4b, 3, 4].concat(u16(20), u16(0x0800), u16(0), u16(time), u16(date), u32(crc), u32(size), u32(size),
        u16(name.length), u16(0));
      parts.push(new Uint8Array(local), name, entry.bytes);
      central.push(new Uint8Array([0x50, 0x4b, 1, 2].concat(u16(20), u16(20), u16(0x0800), u16(0), u16(time), u16(date), u32(crc),
        u32(size), u32(size), u16(name.length), u16(0), u16(0), u16(0), u16(0), u32(0), u32(offset))), name);
      offset += local.length + name.length + size;
    });
    var centralSize = central.reduce(function (sum, p) { return sum + p.length; }, 0);
    var end = new Uint8Array([0x50, 0x4b, 5, 6].concat(u16(0), u16(0), u16(entries.length), u16(entries.length),
      u32(centralSize), u32(offset), u16(0)));
    var all = parts.concat(central, [end]);
    var out = new Uint8Array(all.reduce(function (sum, p) { return sum + p.length; }, 0));
    var at = 0;
    all.forEach(function (p) { out.set(p, at); at += p.length; });
    return out;
  }

  function readBytes(file) {
    if (file.arrayBuffer) { return file.arrayBuffer().then(function (buf) { return new Uint8Array(buf); }); }
    return new Promise(function (resolve, reject) {
      var reader = new FileReader();
      reader.onload = function () { resolve(new Uint8Array(reader.result)); };
      reader.onerror = reject;
      reader.readAsArrayBuffer(file);
    });
  }

  function download() {
    var site = getAll();
    var encoder = new TextEncoder();
    var link = "<link rel=\"stylesheet\" href=\"style.css\">\n", script = "<script src=\"script.js\"><\/script>\n";
    Promise.all(images.map(function (img) { return readBytes(img.file); })).then(function (all) {
      var entries = site.pages.map(function (page) {
        return { name: page.name, bytes: encoder.encode(assemble(page.html, link, script)) };
      });
      entries.push({ name: "style.css", bytes: encoder.encode(site.css + "\n") });
      entries.push({ name: "script.js", bytes: encoder.encode(site.js + "\n") });
      images.forEach(function (img, i) { entries.push({ name: img.name, bytes: all[i] }); });
      var blob = new Blob([makeZip(entries)], { type: "application/zip" });
      var url = URL.createObjectURL(blob);
      var a = document.createElement("a");
      a.href = url;
      a.download = "my-web-page.zip";
      document.body.appendChild(a);
      a.click();
      document.body.removeChild(a);
      setTimeout(function () { URL.revokeObjectURL(url); }, 2000);
      say("Your ZIP file is ready: my-web-page.zip. It holds all " + site.pages.length + (site.pages.length === 1 ? " page" : " pages") +
        " and your pictures. Unzip it and open " + (pageIndex("index.html") !== -1 ? "index.html" : site.pages[0].name) + ", or use Open ZIP here to carry on editing later.");
      statusLine.classList.remove("ce-bad");
    }).catch(function () {
      say("Sorry, the ZIP file could not be made.");
      statusLine.classList.add("ce-bad");
    });
  }

  /* ---------- 6b. Open a ZIP (the file Download ZIP makes, or any simple web page folder in a ZIP) ---------- */

  function inflateRaw(bytes) {
    return new Response(new Blob([bytes]).stream().pipeThrough(new DecompressionStream("deflate-raw"))).arrayBuffer()
      .then(function (buf) { return new Uint8Array(buf); });
  }

  // Reads the list of files from the "central directory" at the end of the ZIP, then unpacks each one.
  function readZip(bytes) {
    var view = new DataView(bytes.buffer, bytes.byteOffset, bytes.byteLength);
    var end = -1, i;
    for (i = bytes.length - 22; i >= Math.max(0, bytes.length - 65557); i--) {
      if (view.getUint32(i, true) === 0x06054b50) { end = i; break; }
    }
    if (end < 0) { return Promise.reject(new Error("notzip")); }
    var count = view.getUint16(end + 10, true), at = view.getUint32(end + 16, true), list = [];
    for (i = 0; i < count; i++) {
      if (at + 46 > bytes.length || view.getUint32(at, true) !== 0x02014b50) { return Promise.reject(new Error("notzip")); }
      var flags = view.getUint16(at + 8, true), method = view.getUint16(at + 10, true), csize = view.getUint32(at + 20, true);
      var nlen = view.getUint16(at + 28, true), xlen = view.getUint16(at + 30, true), clen = view.getUint16(at + 32, true), local = view.getUint32(at + 42, true);
      var name = new TextDecoder().decode(bytes.subarray(at + 46, at + 46 + nlen));
      list.push({ name: name, method: method, csize: csize, local: local, encrypted: (flags & 1) === 1 });
      at += 46 + nlen + xlen + clen;
    }
    var files = [];
    return list.reduce(function (chain, entry) {
      return chain.then(function () {
        if (/\/$/.test(entry.name)) { return; }
        if (entry.encrypted) { throw new Error("encrypted"); }
        var start = entry.local + 30 + view.getUint16(entry.local + 26, true) + view.getUint16(entry.local + 28, true);
        var data = bytes.subarray(start, start + entry.csize);
        if (entry.method === 0) { files.push({ name: entry.name, bytes: data }); return; }
        if (entry.method !== 8 || typeof DecompressionStream !== "function") { throw new Error("method"); }
        return inflateRaw(data).then(function (out) { files.push({ name: entry.name, bytes: out }); });
      });
    }, Promise.resolve()).then(function () { return files; });
  }

  var MIME = { png: "image/png", jpg: "image/jpeg", jpeg: "image/jpeg", gif: "image/gif", svg: "image/svg+xml", webp: "image/webp", avif: "image/avif", bmp: "image/bmp", ico: "image/x-icon" };

  function openZip(file) {
    var problems = [];
    function bad(text) { say(text); statusLine.classList.add("ce-bad"); }
    readBytes(file).then(readZip).then(function (files) {
      // Drop folders from other systems (__MACOSX) and hidden files, then drop a single top folder, like "my-site/".
      files = files.filter(function (f) { return !/(^|\/)(__MACOSX|\.[^/]*)(\/|$)/.test(f.name); });
      var top = files.length && files.every(function (f) { return f.name.indexOf("/") > 0 && f.name.split("/")[0] === files[0].name.split("/")[0]; }) ? files[0].name.split("/")[0] + "/" : "";
      files.forEach(function (f) { f.name = f.name.slice(top.length); });
      var text = function (f) { return new TextDecoder().decode(f.bytes).replace(/\r\n?/g, "\n"); };
      var htmlFiles = files.filter(function (f) { return /^[^/]+\.html?$/i.test(f.name); });
      if (!htmlFiles.length) { bad("There are no .html files in that ZIP, so there is nothing to open."); return; }
      var cssFiles = files.filter(function (f) { return /\.css$/i.test(f.name); });
      var jsFiles = files.filter(function (f) { return /\.js$/i.test(f.name); });
      function pick(list, wanted) {
        for (var k = 0; k < list.length; k++) { if (list[k].name.toLowerCase() === wanted) { return list[k]; } }
        return list[0] || null;
      }
      var cssFile = pick(cssFiles, "style.css"), jsFile = pick(jsFiles, "script.js");
      cssFiles.concat(jsFiles).forEach(function (f) { if (f !== cssFile && f !== jsFile) { problems.push("“" + f.name + "” was not loaded (the editor has one CSS box and one JavaScript box)."); } });
      // The editor adds the style.css and script.js links itself, so take the ones Download ZIP wrote back out of the HTML.
      function unlink(html) {
        if (cssFile) { html = html.replace(new RegExp("[ \\t]*<link\\b[^>]*href=[\"']?(?:\\./)?" + cssFile.name.replace(/[.*+?^${}()|[\]\\]/g, "\\$&") + "[\"']?[^>]*>[ \\t]*\\n?", "gi"), ""); }
        if (jsFile) { html = html.replace(new RegExp("[ \\t]*<script\\b[^>]*src=[\"']?(?:\\./)?" + jsFile.name.replace(/[.*+?^${}()|[\]\\]/g, "\\$&") + "[\"']?[^>]*>\\s*<\\/script>[ \\t]*\\n?", "gi"), ""); }
        return html;
      }
      htmlFiles.sort(function (a, b) { return (b.name.toLowerCase() === "index.html") - (a.name.toLowerCase() === "index.html") || (a.name < b.name ? -1 : 1); });
      var newPages = htmlFiles.map(function (f) { return { name: f.name, html: unlink(text(f)).replace(/^\n+/, "") }; });
      files.filter(function (f) { return f.name.indexOf("/") > 0 && /\.html?$/i.test(f.name); })
        .forEach(function (f) { problems.push("“" + f.name + "” is in a folder, so it was not opened as a page."); });
      // Pictures
      var newImages = [], pending = [], accepted = 0;
      files.forEach(function (f) {
        var ext = (f.name.match(/\.([A-Za-z0-9]+)$/) || [])[1];
        if (!ext || !MIME[ext.toLowerCase()]) { return; }
        if (f.bytes.length > MAX_IMAGE_BYTES) { problems.push("The picture “" + f.name + "” is bigger than 2 MB, so it was not added."); return; }
        if (newImages.length + pending.length >= MAX_IMAGES || accepted + f.bytes.length > MAX_TOTAL_BYTES) {
          problems.push("The picture “" + f.name + "” was not added. You can have up to " + MAX_IMAGES + " pictures and 25 MB of pictures in total.");
          return;
        }
        accepted += f.bytes.length;
        var blob = new Blob([f.bytes], { type: MIME[ext.toLowerCase()] });
        pending.push(new Promise(function (resolve) {
          var reader = new FileReader();
          reader.onload = function () { newImages.push({ name: f.name, file: blob, dataUrl: String(reader.result) }); resolve(); };
          reader.onerror = function () { problems.push("The picture “" + f.name + "” could not be read."); resolve(); };
          reader.readAsDataURL(blob);
        }));
      });
      return Promise.all(pending).then(function () {
        clearTimeout(timer);
        images = newImages.sort(function (a, b) { return a.name < b.name ? -1 : 1; });
        setAll({ pages: newPages, current: 0, css: cssFile ? text(cssFile).replace(/\n$/, "") : "", js: jsFile ? text(jsFile).replace(/\n$/, "") : "", v: 2 });
        showTab("html", false);
        sampleBox.value = "";
        loadedCode = stateJson();
        drawImageList();
        save();
        stale(false);
        say("Opened " + file.name + ": " + newPages.length + (newPages.length === 1 ? " page" : " pages") + " and " + images.length +
          (images.length === 1 ? " picture" : " pictures") + ". Your earlier code was replaced." + (problems.length ? " " + problems.join(" ") : ""));
        statusLine.classList.toggle("ce-bad", problems.length > 0);
      });
    }).catch(function (e) {
      var why = e && e.message;
      bad(why === "encrypted" ? "That ZIP has a password, and the editor cannot open it."
        : why === "method" ? "That ZIP uses a kind of squashing this browser cannot open. Try a newer browser, or make the ZIP again."
        : "That file could not be opened as a ZIP file. Use a ZIP made by Download ZIP or a ZIP of a simple web page folder.");
    });
  }

  /* ---------- 7. Saving, tabs, Reset and start-up ---------- */

  function save() {
    try { localStorage.setItem(STORE_KEY, stateJson()); } catch (e) { /* storage is off or full: the page still works */ }
  }

  function load() {
    try {
      var data = JSON.parse(localStorage.getItem(STORE_KEY) || "null");
      if (data && typeof data.css === "string" && typeof data.js === "string") {
        if (data.pages instanceof Array && data.pages.length && data.pages.every(function (p) { return p && typeof p.name === "string" && typeof p.html === "string"; })) { return data; }
        if (typeof data.html === "string") { return { pages: [{ name: "index.html", html: data.html }], current: 0, css: data.css, js: data.js }; }   // saved by the first version of the editor
      }
    } catch (e) { /* ignore */ }
    return null;
  }

  function changed() {
    clearTimeout(timer);
    timer = setTimeout(function () { save(); stale(); }, DEBOUNCE_MS);
  }

  var tabs = Array.prototype.slice.call(root.querySelectorAll("[data-tab]"));

  function showTab(lang, focus) {
    tabs.forEach(function (tab) {
      var on = tab.getAttribute("data-tab") === lang;
      tab.setAttribute("aria-selected", on ? "true" : "false");
      tab.tabIndex = on ? 0 : -1;
      if (on && focus) { tab.focus(); }
    });
    LANGS.forEach(function (name) { $("[data-panel=\"" + name + "\"]").hidden = name !== lang; });
    if (boxes[lang]) { paint(lang); }   // the box now has a width, so wrapped line numbers can be measured
  }

  tabs.forEach(function (tab, index) {
    tab.addEventListener("click", function () { showTab(tab.getAttribute("data-tab"), false); });
    tab.addEventListener("keydown", function (event) {
      var to = event.key === "ArrowRight" ? index + 1 : event.key === "ArrowLeft" ? index - 1 :
        event.key === "Home" ? 0 : event.key === "End" ? tabs.length - 1 : -1;
      if (to < 0) { return; }
      event.preventDefault();
      showTab(tabs[(to + tabs.length) % tabs.length].getAttribute("data-tab"), true);
    });
  });

  // Clear asks first in a popup. Yes wipes the HTML, CSS and JavaScript boxes back to an empty page.
  var resetButton = $("[data-reset]");

  resetButton.addEventListener("click", function () {
    window.siteConfirm({
      title: "Clear everything?",
      message: "This wipes all your pages, the CSS and the JavaScript. Your pictures stay.",
      confirmText: "Yes, clear"
    }).then(function (ok) { if (ok) { clearAll(); } else { say("Clear cancelled. Your code is unchanged."); } });
  });

  function clearAll() {
    clearTimeout(timer);
    try { localStorage.removeItem(STORE_KEY); } catch (e) { /* ignore */ }
    setSite(STARTER);
    showTab("html", false);
    sampleBox.value = "";
    loadedCode = stateJson();
    stale("Cleared. You have one empty page again. Press ▶ Run to see it.");
    say("Cleared. You have one empty page again.");
  }

  // Run: shows the page again right now and starts the JavaScript from the top (the page also updates by itself after you stop typing).
  // Run: "Loading..." on the preview for a moment, then the page is drawn and the screen glides down to it.
  var RUN_WAIT = 700;
  var SR = window.ScrollReveal;   // js/scroll-reveal.js: the same glide-to-the-result helpers the course editors use
  runButton.addEventListener("click", function () {
    var typing = SR.keyboardOpen();   // measured before the keyboard closes (Android moves focus to the button, so focus alone is not enough)
    typing = SR.closeKeyboard() || typing;
    clearTimeout(timer);
    save();
    clearTimeout(runTimer);
    cover.textContent = "";
    var dots = document.createElement("span");
    dots.className = "hc-dots";
    dots.textContent = "Loading";
    cover.appendChild(dots);
    cover.classList.add("is-loading");
    cover.hidden = false;
    say("");   // "Loading" shows in the preview only (it showed twice, in two fonts, when the status line said it as well)
    statusLine.classList.remove("ce-bad");
    runTimer = setTimeout(function () {
      cover.classList.remove("is-loading");
      draw();
      say("Ran your code.");
      showPreview(typing);
    }, RUN_WAIT);
  });

  // After Run, wait for the keyboard to close, then glide down (smoothly) to the preview if it is not fully on screen (on a phone it is below the code).
  function showPreview(typing) {
    if (root.classList.contains("ce--full")) { return; }
    SR.reveal(frame.parentNode, typing, $("#ce-preview-label"));
  }

  // Samples: fill all three boxes with a ready-made page. If you have changed the code, it asks before replacing it.
  var sampleBox = $("[data-samples]");
  var loadedCode = "";   // the code as it was when a sample, the saved code or the blank page was put in the boxes
  SAMPLES.list.forEach(function (sample) {
    var option = document.createElement("option");
    option.value = sample.id;
    option.textContent = sample.name;
    sampleBox.appendChild(option);
  });
  sampleBox.addEventListener("change", function () {
    var chosen = SAMPLES.list.filter(function (sample) { return sample.id === sampleBox.value; })[0];
    if (!chosen) { return; }
    var now = stateJson();
    if (now !== loadedCode && now !== blankJson) {
      window.siteConfirm({
        title: "Replace your code with a sample?",
        message: "Replace your code (all pages, CSS and JavaScript) with the sample “" + chosen.name + "”? Your own code will be lost.",
        confirmText: "Yes, load the sample"
      }).then(function (ok) { if (ok) { loadSample(chosen); } else { sampleBox.value = ""; } });
      return;
    }
    loadSample(chosen);
  });

  function loadSample(chosen) {
    clearTimeout(timer);
    setSite(chosen);
    showTab("html", false);
    loadedCode = stateJson();
    save();
    stale(false);
    say("Sample loaded: " + chosen.name + ". Press ▶ Run to see it.");
    statusLine.classList.remove("ce-bad");
  }

  // Full screen (desktop): the editor fills the screen. The boxes are not rebuilt, so nothing is lost when you leave full screen.
  var fullButton = $("[data-full]");
  function setFull(state) {
    root.classList.toggle("ce--full", state);
    document.documentElement.classList.toggle("ce-full-open", state);
    fullButton.textContent = state ? "Exit full screen" : "Full screen";
    fullButton.setAttribute("aria-pressed", state ? "true" : "false");
    LANGS.forEach(function (lang) { syncScroll(lang); });
  }
  fullButton.addEventListener("click", function () {
    var on = !root.classList.contains("ce--full");
    setFull(on);
    if (on && root.requestFullscreen) { root.requestFullscreen().catch(function () { /* the page cover is enough */ }); }
    if (!on && document.fullscreenElement && document.exitFullscreen) { document.exitFullscreen().catch(function () {}); }
  });
  document.addEventListener("fullscreenchange", function () {
    if (!document.fullscreenElement && root.classList.contains("ce--full")) { setFull(false); }
  });
  document.addEventListener("keydown", function (event) {
    // Escape leaves the browser's own full screen by itself; this covers the page-cover version.
    if (event.key === "Escape" && root.classList.contains("ce--full") && !document.fullscreenElement) { setFull(false); }
  });

  $("[data-download]").addEventListener("click", download);
  $("[data-zip]").addEventListener("change", function (event) {
    var file = event.target.files[0];
    event.target.value = "";
    if (!file) { return; }
    var now = stateJson();
    if (now !== loadedCode && now !== blankJson) {
      window.siteConfirm({
        title: "Open this ZIP?",
        message: "Opening a ZIP replaces your code in the editor. Your own code will be lost.",
        confirmText: "Yes, open the ZIP"
      }).then(function (ok) { if (ok) { openZip(file); } });
      return;
    }
    openZip(file);
  });
  $("[data-file]").addEventListener("change", function (event) {
    addFiles(event.target.files);
    event.target.value = "";   // so the same file can be picked again
  });

  LANGS.forEach(buildBox);
  var blankJson = "";
  setSite(STARTER);
  blankJson = stateJson();
  var saved = load();
  if (saved) { setAll(saved); }
  loadedCode = stateJson();
  showTab("html", false);
  root.hidden = false;
  LANGS.forEach(function (lang) { syncScroll(lang); });

  // Text size (A- and A+): one size for all three code boxes, the same sizes as the Python Editor. The coloured copy, the line numbers and the
  // typing box all read --ce-fs (css/styles.css), so they always stay level. The choice is kept under its own localStorage key, not in the saved code.
  var SIZES = [10, 11, 12, 14, 16, 18, 20, 24, 28, 32];   // text sizes in px
  var SIZE_KEY = STORE_KEY + "-fs";   // saves the size in px, so adding sizes to the list never changes a saved choice (the old "-size" key saved a position)
  var sizeIndex = SIZES.indexOf(window.matchMedia && window.matchMedia("(pointer: coarse)").matches ? 16 : 14);   // phones start at 16px, which stops them zooming in when a box is tapped
  try {
    var savedSize = SIZES.indexOf(parseInt(localStorage.getItem(SIZE_KEY), 10));
    if (savedSize !== -1) { sizeIndex = savedSize; }
  } catch (e) { /* storage is off: the editor starts at the normal size */ }
  var smallerButton = $("[data-smaller]"), biggerButton = $("[data-bigger]");
  function applySize() {
    root.style.setProperty("--ce-fs", SIZES[sizeIndex] + "px");
    smallerButton.disabled = sizeIndex === 0;
    biggerButton.disabled = sizeIndex === SIZES.length - 1;
    LANGS.forEach(function (lang) { paint(lang); });   // a new size changes where long lines wrap
  }
  function changeSize(step) {
    sizeIndex = Math.max(0, Math.min(SIZES.length - 1, sizeIndex + step));
    applySize();
    try { localStorage.setItem(SIZE_KEY, String(SIZES[sizeIndex])); } catch (e) { /* storage is off or full */ }
  }
  smallerButton.addEventListener("click", function () { changeSize(-1); });
  biggerButton.addEventListener("click", function () { changeSize(1); });
  applySize();

  // Wrap: on/off. On by default, so students can see the end of every line. The choice is kept under its own localStorage key.
  var WRAP_KEY = STORE_KEY + "-wrap";
  var wrapButton = $("[data-wrap]");
  wrapOn = true;
  try { if (localStorage.getItem(WRAP_KEY) === "off") { wrapOn = false; } } catch (e) { /* storage is off: wrap stays on */ }
  function applyWrap() {
    root.classList.toggle("ce--wrap", wrapOn);
    wrapButton.textContent = wrapOn ? "Wrap: on" : "Wrap: off";
    LANGS.forEach(function (lang) { boxes[lang].area.setAttribute("wrap", wrapOn ? "soft" : "off"); paint(lang); });
  }
  wrapButton.addEventListener("click", function () {
    wrapOn = !wrapOn;
    applyWrap();
    try { localStorage.setItem(WRAP_KEY, wrapOn ? "on" : "off"); } catch (e) { /* storage is off or full */ }
  });
  applyWrap();

  // Drag bar between the code and the preview (computers, 1024px and up; the bar is hidden below that). It sets how much of the width each side gets.
  // The columns read --ce-colA and --ce-colB and the bar reads --ce-split (css/styles.css). Pointer capture keeps the drag going over the preview window.
  // Mouse, touch and pen all work. Arrow keys move it by 2% (10% with Shift), Home puts it back in the middle. The width is kept under its own localStorage key.
  var SPLIT_KEY = STORE_KEY + "-split";
  var SPLIT_MIN = 0.25, SPLIT_MAX = 0.75, SPLIT_GAP = 20;   // each side keeps at least a quarter of the width; the gap between the columns is 20px
  var workspace = $(".ce-workspace");
  var splitBar = document.createElement("div");
  splitBar.className = "ce-split";
  splitBar.setAttribute("role", "separator");
  splitBar.setAttribute("aria-orientation", "vertical");
  splitBar.setAttribute("aria-label", "Width of the code box");
  splitBar.setAttribute("aria-valuemin", String(SPLIT_MIN * 100));
  splitBar.setAttribute("aria-valuemax", String(SPLIT_MAX * 100));
  splitBar.tabIndex = 0;
  workspace.appendChild(splitBar);
  var splitRatio = 0.5;
  try {
    var savedSplit = parseFloat(localStorage.getItem(SPLIT_KEY));
    if (savedSplit >= SPLIT_MIN && savedSplit <= SPLIT_MAX) { splitRatio = savedSplit; }
  } catch (e) { /* storage is off: the two sides start equal */ }
  function applySplit() {
    splitRatio = Math.max(SPLIT_MIN, Math.min(SPLIT_MAX, splitRatio));
    root.style.setProperty("--ce-colA", (splitRatio * 100).toFixed(2) + "fr");
    root.style.setProperty("--ce-colB", ((1 - splitRatio) * 100).toFixed(2) + "fr");
    root.style.setProperty("--ce-split", splitRatio.toFixed(4));
    splitBar.setAttribute("aria-valuenow", String(Math.round(splitRatio * 100)));
  }
  function saveSplit() {
    try { localStorage.setItem(SPLIT_KEY, splitRatio.toFixed(4)); } catch (e) { /* storage is off or full */ }
  }
  splitBar.addEventListener("pointerdown", function (event) {
    if (event.button !== 0) { return; }
    event.preventDefault();
    splitBar.setPointerCapture(event.pointerId);
    splitBar.classList.add("is-dragging");
    splitBar.focus();
  });
  splitBar.addEventListener("pointermove", function (event) {
    if (!splitBar.hasPointerCapture(event.pointerId)) { return; }
    var box = workspace.getBoundingClientRect();
    splitRatio = (event.clientX - box.left - SPLIT_GAP / 2) / (box.width - SPLIT_GAP);
    applySplit();
  });
  function endDrag(event) {
    if (!splitBar.hasPointerCapture(event.pointerId)) { return; }
    splitBar.releasePointerCapture(event.pointerId);
    splitBar.classList.remove("is-dragging");
    saveSplit();
  }
  splitBar.addEventListener("pointerup", endDrag);
  splitBar.addEventListener("pointercancel", endDrag);
  splitBar.addEventListener("dblclick", function () { splitRatio = 0.5; applySplit(); saveSplit(); });
  splitBar.addEventListener("keydown", function (event) {
    var step = event.shiftKey ? 0.1 : 0.02;
    if (event.key === "ArrowLeft") { splitRatio -= step; }
    else if (event.key === "ArrowRight") { splitRatio += step; }
    else if (event.key === "Home") { splitRatio = 0.5; }
    else { return; }
    event.preventDefault();
    applySplit();
    saveSplit();
  });
  applySplit();

  // When a box changes width (window resized, full screen, a scroll bar appears, a tab is opened), the wrapped rows are measured again.
  if (window.ResizeObserver) {
    var resized = new ResizeObserver(function (entries) {
      if (!wrapOn) { return; }
      entries.forEach(function (entry) { LANGS.forEach(function (lang) { if (boxes[lang].area === entry.target) { paint(lang); } }); });
    });
    LANGS.forEach(function (lang) { resized.observe(boxes[lang].area); });
  } else {
    window.addEventListener("resize", function () { if (wrapOn) { LANGS.forEach(paint); } });
  }

  stale(false);
})();
