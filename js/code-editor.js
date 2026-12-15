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
  var SAMPLES = window.CodeEditorSamples || { list: [], blank: { html: "<html>\n<body>\n\n</body>\n</html>", css: "/* CSS goes here */", js: "// JavaScript goes here" } };
  var STARTER = SAMPLES.blank;

  var LANGS = ["html", "css", "js"];
  var STORE_KEY = "computelounge-code-editor-v1";
  var MAX_IMAGE_BYTES = 2 * 1024 * 1024;
  var IMAGE_EXT = /\.(png|jpe?g|gif|svg|webp|avif|bmp|ico)$/i;
  var DEBOUNCE_MS = 500;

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
    wrap.appendChild(pre);
    wrap.appendChild(area);
    panel.appendChild(gutter);
    panel.appendChild(wrap);
    boxes[lang] = { area: area, pre: pre, gutter: gutter };

    area.addEventListener("input", function () { paint(lang); changed(); });
    area.addEventListener("scroll", function () { syncScroll(lang); });
    area.addEventListener("keydown", function (event) { onKey(event, area); });
    area.addEventListener("blur", function () { escapeArmed = false; });
  }

  function paint(lang) {
    var box = boxes[lang];
    var text = box.area.value;
    box.pre.innerHTML = COLOURERS[lang](text) + "\n";   // the extra line keeps the last empty line the same height as the textarea
    var lines = text.split("\n").length, numbers = [];
    for (var i = 1; i <= lines; i++) { numbers.push(i); }
    box.gutter.textContent = numbers.join("\n");
    syncScroll(lang);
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
      render();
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
        render();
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

  // Replaces exact file names in src="NAME" and url(NAME) with the picture's data URL.
  var SRC_ATTR_RE = /(\bsrc\s*=\s*)(["'])([^"'\n]*)\2/gi;
  var URL_FN_RE = /(url\(\s*)(["']?)([^"')\n]*?)\2(\s*\))/gi;

  function swapNames(text) {
    return text
      .replace(SRC_ATTR_RE, function (all, head, quote, name) {
        var img = findImage(name.trim());
        return img ? head + quote + img.dataUrl + quote : all;
      })
      .replace(URL_FN_RE, function (all, head, quote, name, tail) {
        var img = findImage(name.trim());
        return img ? head + quote + img.dataUrl + quote + tail : all;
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
      "var v=t.getAttribute(\"src\")||\"\";s({type:\"img\",src:v.indexOf(\"data:\")===0?\"\":v});}},true);})();<\/script>";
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
    var page = assemble(swapNames(code.html),
      reporterScript(id) + "\n<style>\n" + swapNames(css) + "\n</style>\n", scriptTag);
    var at = page.lastIndexOf(scriptTag);
    jsStartLine = at === -1 ? 0 : page.slice(0, at + "<script>\n".length).split("\n").length - 1;
    return page;
  }

  function render() {
    var code = getCode();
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
    var code = getCode();
    var encoder = new TextEncoder();
    var page = assemble(code.html, "<link rel=\"stylesheet\" href=\"style.css\">\n", "<script src=\"script.js\"><\/script>\n");
    Promise.all(images.map(function (img) { return readBytes(img.file); })).then(function (all) {
      var entries = [
        { name: "index.html", bytes: encoder.encode(page) },
        { name: "style.css", bytes: encoder.encode(code.css + "\n") },
        { name: "script.js", bytes: encoder.encode(code.js + "\n") }
      ];
      images.forEach(function (img, i) { entries.push({ name: img.name, bytes: all[i] }); });
      var blob = new Blob([makeZip(entries)], { type: "application/zip" });
      var url = URL.createObjectURL(blob);
      var link = document.createElement("a");
      link.href = url;
      link.download = "my-web-page.zip";
      document.body.appendChild(link);
      link.click();
      document.body.removeChild(link);
      setTimeout(function () { URL.revokeObjectURL(url); }, 2000);
      say("Your ZIP file is ready: my-web-page.zip. Unzip it, then open index.html.");
      statusLine.classList.remove("ce-bad");
    }).catch(function () {
      say("Sorry, the ZIP file could not be made.");
      statusLine.classList.add("ce-bad");
    });
  }

  /* ---------- 7. Saving, tabs, Reset and start-up ---------- */

  function save() {
    try { localStorage.setItem(STORE_KEY, JSON.stringify(getCode())); } catch (e) { /* storage is off or full: the page still works */ }
  }

  function load() {
    try {
      var data = JSON.parse(localStorage.getItem(STORE_KEY) || "null");
      if (data && typeof data.html === "string" && typeof data.css === "string" && typeof data.js === "string") { return data; }
    } catch (e) { /* ignore */ }
    return null;
  }

  function changed() {
    clearTimeout(timer);
    timer = setTimeout(function () { save(); render(); }, DEBOUNCE_MS);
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
    if (boxes[lang]) { syncScroll(lang); }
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

  // Clear takes two clicks. The first only asks; the second wipes the HTML, CSS and JavaScript boxes back to an empty page.
  var resetButton = $("[data-reset]");
  var cancelButton = $("[data-reset-cancel]");
  var resetTimer = null;

  function disarmReset() {
    clearTimeout(resetTimer);
    resetButton.textContent = "Clear";
    cancelButton.hidden = true;
  }

  resetButton.addEventListener("click", function () {
    if (cancelButton.hidden) {
      resetButton.textContent = "Yes, clear";
      cancelButton.hidden = false;
      say("This wipes the HTML, CSS and JavaScript boxes. Click “Yes, clear” to go ahead, or Cancel to keep your code.");
      statusLine.classList.remove("ce-bad");
      resetTimer = setTimeout(function () { disarmReset(); say(""); }, 10000);
      return;
    }
    disarmReset();
    clearTimeout(timer);
    try { localStorage.removeItem(STORE_KEY); } catch (e) { /* ignore */ }
    setCode(STARTER);
    sampleBox.value = "";
    loadedCode = JSON.stringify(getCode());
    render();
    say("Cleared. All three boxes are empty again.");
  });
  cancelButton.addEventListener("click", function () { disarmReset(); say("Clear cancelled. Your code is unchanged."); });

  // Run: shows the page again right now and starts the JavaScript from the top (the page also updates by itself after you stop typing).
  $("[data-run]").addEventListener("click", function () {
    clearTimeout(timer);
    save();
    render();
    say("Ran your code.");
    statusLine.classList.remove("ce-bad");
  });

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
    var now = JSON.stringify(getCode());
    if (now !== loadedCode && now !== JSON.stringify(STARTER) &&
        !window.confirm("Replace the code in the HTML, CSS and JavaScript boxes with the sample “" + chosen.name + "”? Your own code will be lost.")) {
      sampleBox.value = "";
      return;
    }
    disarmReset();
    clearTimeout(timer);
    setCode(chosen);
    loadedCode = JSON.stringify(getCode());
    save();
    render();
    say("Sample loaded: " + chosen.name + ". Press Run to start it again.");
    statusLine.classList.remove("ce-bad");
  });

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
  $("[data-file]").addEventListener("change", function (event) {
    addFiles(event.target.files);
    event.target.value = "";   // so the same file can be picked again
  });

  LANGS.forEach(buildBox);
  setCode(load() || STARTER);
  loadedCode = JSON.stringify(getCode());
  showTab("html", false);
  root.hidden = false;
  LANGS.forEach(function (lang) { syncScroll(lang); });
  render();
})();
