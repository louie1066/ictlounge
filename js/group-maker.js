/* Group Maker (Tools menu, Teacher tools). Everything runs in the visitor's browser. The box marked data-groupmaker
   starts hidden and this script shows it.

   Parts of this file:
   1. Random choice: a fair random whole number (crypto.getRandomValues when the browser has it) and a shuffle
   2. Names: one name per line, how many groups, and the "30 names, 6 groups of 5" line
   3. Files: read a CSV, TSV, TXT or Excel (.xlsx) file, pick the column that holds the names
   4. Groups: deal the shuffled names into groups, then sort each group A to Z
   5. Cards and the 4 second reveal: the cards spin with names changing on them, then all slow down and stop together
   6. Sound: a drum roll that speeds up and gets louder for 4 seconds, then a cymbal crash
   7. Copy the groups as text
   8. Saved classes (the same list Name Picker uses; kept in this browser only)
   9. Start-up */
(function () {
  "use strict";

  var STORE_KEY = "computelounge-name-picker-classes";   // shared with Name Picker, so a class saved in one opens in the other
  var MAX_NAMES = 200;
  var MAX_GROUPS = 50;
  var MAX_FILE_BYTES = 5 * 1024 * 1024;
  var ANIMATION_MS = 4000;   // the whole reveal, from the button press to the finished groups
  var STOP_MS = 3800;        // every card stops spinning and shows its final names at this time
  var TURNS = 16;            // full turns each card makes (fast in the middle, slowing down at the end)
  var SWAP_MS = 70;          // the names on a spinning card change this often (less often as the cards slow down)
  // Card colours: one hue each. The CSS turns a hue into soft card colours for light and dark mode.
  var HUES = [210, 345, 150, 35, 270, 180, 15, 85, 300, 55, 235, 0];

  var root = document.querySelector("[data-groupmaker]");
  if (!root) { return; }

  var el = {
    select: root.querySelector("[data-class-select]"),
    className: root.querySelector("[data-class-name]"),
    load: root.querySelector("[data-load]"),
    save: root.querySelector("[data-save]"),
    remove: root.querySelector("[data-delete]"),
    names: root.querySelector("[data-names]"),
    count: root.querySelector("[data-count]"),
    upload: root.querySelector("[data-upload]"),
    file: root.querySelector("[data-file]"),
    clear: root.querySelector("[data-clear]"),
    fileBox: root.querySelector("[data-file-box]"),
    sheetWrap: root.querySelector("[data-sheet-wrap]"),
    sheet: root.querySelector("[data-sheet]"),
    column: root.querySelector("[data-column]"),
    header: root.querySelector("[data-header]"),
    groups: root.querySelector("[data-groups]"),
    less: root.querySelector("[data-less]"),
    more: root.querySelector("[data-more]"),
    drum: root.querySelector("[data-drum]"),
    make: root.querySelector("[data-make]"),
    message: root.querySelector("[data-message]"),
    box: root.querySelector("[data-box]"),
    again: root.querySelector("[data-make-again]"),
    full: root.querySelector("[data-full]"),
    stage: root.querySelector("[data-stage]"),
    status: root.querySelector("[data-status]"),
    bar: root.querySelector("[data-bar]"),
    cards: root.querySelector("[data-cards]"),
    confetti: root.querySelector("[data-confetti]"),
    copy: root.querySelector("[data-copy]")
  };

  var busy = false;
  var lastGroups = [];
  var reduceMotion = !!(window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches);

  /* ---------- 1. Random choice ---------- */

  // Returns a whole number from 0 to n - 1. Every value is equally likely: values that would favour some
  // numbers are thrown away and a new random number is taken.
  function randomIndex(n) {
    if (n <= 1) { return 0; }
    var c = window.crypto || window.msCrypto;
    if (c && c.getRandomValues) {
      var range = 4294967296;               // 2 to the power of 32
      var limit = range - (range % n);
      var buf = new Uint32Array(1);
      do { c.getRandomValues(buf); } while (buf[0] >= limit);
      return buf[0] % n;
    }
    return Math.floor(Math.random() * n);   // older browsers without crypto
  }

  // A shuffled copy of the list (Fisher-Yates: every order is equally likely).
  function shuffled(list) {
    var a = list.slice();
    for (var i = a.length - 1; i > 0; i -= 1) {
      var j = randomIndex(i + 1);
      var t = a[i]; a[i] = a[j]; a[j] = t;
    }
    return a;
  }

  /* ---------- 2. Names and the number of groups ---------- */

  // One name on each line. Repeats are kept, because two students can share a first name.
  function parseNames(text) {
    var all = String(text).split(/\r?\n/).map(function (line) {
      return line.replace(/\s+/g, " ").trim();
    }).filter(Boolean);
    return { names: all.slice(0, MAX_NAMES), capped: all.length > MAX_NAMES };
  }

  // The names that appear more than once (ignoring capital letters), for a warning.
  function repeatedNames(names) {
    var seen = {};
    var first = {};
    var out = [];
    names.forEach(function (name) {
      var k = name.toLowerCase();
      if (!seen[k]) { first[k] = name; }   // shown as it was first written
      seen[k] = (seen[k] || 0) + 1;
      if (seen[k] === 2) { out.push(first[k]); }
    });
    return out;
  }

  function plural(n, one, many) { return n + " " + (n === 1 ? one : many); }

  // "6 groups of 5", or "2 groups of 5 and 4 groups of 4" when the names do not divide evenly.
  function sizeText(n, g) {
    var base = Math.floor(n / g);
    var extra = n % g;
    if (extra === 0) { return plural(g, "group", "groups") + " of " + base; }
    return plural(extra, "group", "groups") + " of " + (base + 1) + " and " + plural(g - extra, "group", "groups") + " of " + base;
  }

  function groupsWanted() {
    var v = parseInt(el.groups.value, 10);
    return isNaN(v) ? 0 : v;
  }

  function say(text) { el.message.textContent = text; }

  function showCount() {
    var parsed = parseNames(el.names.value);
    var n = parsed.names.length;
    el.groups.max = String(Math.max(2, Math.min(MAX_GROUPS, n)));
    var text = plural(n, "name", "names") + ".";
    var g = groupsWanted();
    if (n >= 2 && g >= 2 && g <= n) { text += " " + sizeText(n, g) + "."; }
    if (parsed.capped) { text += " Only the first " + MAX_NAMES + " names are used."; }
    var repeats = repeatedNames(parsed.names);
    if (repeats.length) {
      text += " Repeated: " + repeats.slice(0, 3).join(", ") + (repeats.length > 3 ? " and more" : "") +
        ". If these are different students, add a last initial to each.";
    }
    el.count.textContent = text;
  }

  function stepGroups(delta) {
    var max = parseInt(el.groups.max, 10) || 2;
    var v = (groupsWanted() || 2) + delta;
    v = Math.max(2, Math.min(max, v));
    el.groups.value = String(v);
    showCount();
  }

  /* ---------- 3. Files ---------- */

  var file = null;   // { rows, header, workbook, name } for the file that was opened last

  // Text from a file's bytes. UTF-8 first; an older Excel CSV (Windows-1252) is read as that when it is not UTF-8.
  function decodeText(buffer) {
    try {
      return new TextDecoder("utf-8", { fatal: true }).decode(buffer);
    } catch (e) {
      return new TextDecoder("windows-1252").decode(buffer);
    }
  }

  // The separator a CSV uses: the one that appears most in the first line, outside quote marks.
  function detectDelimiter(text) {
    var first = text.split(/\r?\n/).filter(function (l) { return l.trim() !== ""; })[0] || "";
    var counts = { ",": 0, ";": 0, "\t": 0 };
    var inQuote = false;
    for (var i = 0; i < first.length; i += 1) {
      var c = first.charAt(i);
      if (c === '"') { inQuote = !inQuote; } else if (!inQuote && counts.hasOwnProperty(c)) { counts[c] += 1; }
    }
    var best = ",";
    [";", "\t"].forEach(function (d) { if (counts[d] > counts[best]) { best = d; } });
    return best;
  }

  // CSV text to rows of cells. Handles quoted cells that hold commas, line breaks or doubled quote marks.
  function parseDelimited(text) {
    text = text.replace(/^﻿/, "");
    var delim = detectDelimiter(text);
    var rows = [];
    var row = [];
    var cell = "";
    var inQuote = false;
    for (var i = 0; i < text.length; i += 1) {
      var c = text.charAt(i);
      if (inQuote) {
        if (c === '"') {
          if (text.charAt(i + 1) === '"') { cell += '"'; i += 1; } else { inQuote = false; }
        } else {
          cell += c;
        }
      } else if (c === '"' && cell === "") {
        inQuote = true;
      } else if (c === delim) {
        row.push(cell); cell = "";
      } else if (c === "\n" || c === "\r") {
        if (c === "\r" && text.charAt(i + 1) === "\n") { i += 1; }
        row.push(cell); cell = "";
        rows.push(row); row = [];
      } else {
        cell += c;
      }
    }
    if (cell !== "" || row.length) { row.push(cell); rows.push(row); }
    return rows.filter(function (r) { return r.some(function (v) { return v.trim() !== ""; }); });
  }

  /* --- Excel (.xlsx) files are zip files that hold XML. This reads just what is needed: the sheet names, the shared
         text and the cells. The browser's own DecompressionStream unzips each part, so no library is needed. --- */

  function readZip(buffer) {
    var u8 = new Uint8Array(buffer);
    var dv = new DataView(buffer);
    var end = -1;
    for (var i = buffer.byteLength - 22; i >= Math.max(0, buffer.byteLength - 22 - 65535); i -= 1) {
      if (dv.getUint32(i, true) === 0x06054b50) { end = i; break; }
    }
    if (end < 0) { throw new Error("not a zip file"); }
    var count = dv.getUint16(end + 10, true);
    var pos = dv.getUint32(end + 16, true);
    var entries = {};
    for (var k = 0; k < count; k += 1) {
      if (dv.getUint32(pos, true) !== 0x02014b50) { throw new Error("bad zip"); }
      var nameLen = dv.getUint16(pos + 28, true);
      var extraLen = dv.getUint16(pos + 30, true);
      var commentLen = dv.getUint16(pos + 32, true);
      var name = new TextDecoder().decode(u8.subarray(pos + 46, pos + 46 + nameLen));
      entries[name] = { method: dv.getUint16(pos + 10, true), size: dv.getUint32(pos + 20, true), offset: dv.getUint32(pos + 42, true) };
      pos += 46 + nameLen + extraLen + commentLen;
    }
    return { u8: u8, dv: dv, entries: entries };
  }

  function zipText(zip, name) {
    var entry = zip.entries[name];
    if (!entry) { return Promise.resolve(null); }
    var p = entry.offset;
    var start = p + 30 + zip.dv.getUint16(p + 26, true) + zip.dv.getUint16(p + 28, true);
    var data = zip.u8.subarray(start, start + entry.size);
    if (entry.method === 0) { return Promise.resolve(new TextDecoder().decode(data)); }
    if (entry.method !== 8 || typeof DecompressionStream === "undefined") {
      return Promise.reject(new Error("cannot unzip"));
    }
    var stream = new Blob([data]).stream().pipeThrough(new DecompressionStream("deflate-raw"));
    return new Response(stream).text();
  }

  function xmlDoc(text) {
    return new DOMParser().parseFromString(text, "application/xml");
  }

  function byTag(node, tag) {
    return Array.prototype.slice.call(node.getElementsByTagNameNS("*", tag));
  }

  // The letters in a cell reference such as "C12" give the column: A is 0, B is 1, AA is 26.
  function columnNumber(ref) {
    var letters = (/^[A-Za-z]+/.exec(ref) || [""])[0].toUpperCase();
    var n = 0;
    for (var i = 0; i < letters.length; i += 1) { n = n * 26 + (letters.charCodeAt(i) - 64); }
    return n - 1;
  }

  function letters(index) {
    var s = "";
    var n = index + 1;
    while (n > 0) { var r = (n - 1) % 26; s = String.fromCharCode(65 + r) + s; n = Math.floor((n - 1) / 26); }
    return s;
  }

  function textOf(node) {
    return byTag(node, "t").filter(function (t) { return t.parentNode.localName !== "rPh"; })
      .map(function (t) { return t.textContent; }).join("");
  }

  function openWorkbook(buffer) {
    var zip = readZip(buffer);
    var shared = null;
    return Promise.all([zipText(zip, "xl/workbook.xml"), zipText(zip, "xl/_rels/workbook.xml.rels")]).then(function (parts) {
      var sheets = [];
      if (parts[0] && parts[1]) {
        var targets = {};
        byTag(xmlDoc(parts[1]), "Relationship").forEach(function (r) { targets[r.getAttribute("Id")] = r.getAttribute("Target"); });
        byTag(xmlDoc(parts[0]), "sheet").forEach(function (s) {
          var id = s.getAttributeNS("http://schemas.openxmlformats.org/officeDocument/2006/relationships", "id");
          var target = targets[id];
          if (target) {
            sheets.push({ name: s.getAttribute("name") || "Sheet", path: target.charAt(0) === "/" ? target.slice(1) : "xl/" + target });
          }
        });
      }
      if (!sheets.length) {
        Object.keys(zip.entries).filter(function (n) { return /^xl\/worksheets\/sheet\d+\.xml$/.test(n); }).sort()
          .forEach(function (n, i) { sheets.push({ name: "Sheet " + (i + 1), path: n }); });
      }
      if (!sheets.length) { throw new Error("no sheets"); }
      return { sheets: sheets, zip: zip, getShared: function () {
        if (!shared) {
          shared = zipText(zip, "xl/sharedStrings.xml").then(function (text) {
            return text ? byTag(xmlDoc(text), "si").map(textOf) : [];
          });
        }
        return shared;
      } };
    });
  }

  // The cells of one sheet as rows of text.
  function readSheet(book, index) {
    return Promise.all([zipText(book.zip, book.sheets[index].path), book.getShared()]).then(function (parts) {
      if (!parts[0]) { return []; }
      var strings = parts[1];
      var rows = [];
      var nextRow = 0;
      byTag(xmlDoc(parts[0]), "row").forEach(function (rowEl) {
        var r = parseInt(rowEl.getAttribute("r"), 10);
        var rowIndex = isNaN(r) ? nextRow : r - 1;
        nextRow = rowIndex + 1;
        if (rowIndex > 20000) { return; }
        var cells = [];
        var nextCol = 0;
        Array.prototype.slice.call(rowEl.childNodes).forEach(function (c) {
          if (c.localName !== "c") { return; }
          var ref = c.getAttribute("r");
          var col = ref ? columnNumber(ref) : nextCol;
          nextCol = col + 1;
          var type = c.getAttribute("t");
          var v = byTag(c, "v")[0];
          var value = "";
          if (type === "inlineStr") { value = textOf(c); }
          else if (!v) { value = ""; }
          else if (type === "s") { value = strings[parseInt(v.textContent, 10)] || ""; }
          else if (type === "b") { value = v.textContent === "1" ? "TRUE" : "FALSE"; }
          else { value = v.textContent; }
          cells[col] = value;
        });
        for (var i = 0; i < cells.length; i += 1) { if (cells[i] === undefined) { cells[i] = ""; } }
        rows[rowIndex] = cells;
      });
      var out = [];
      for (var k = 0; k < rows.length; k += 1) {
        if (rows[k] && rows[k].some(function (v) { return String(v).trim() !== ""; })) { out.push(rows[k]); }
      }
      return out;
    });
  }

  /* --- Choosing the column --- */

  var HEADING_WORDS = /(^|[^a-z])(name|names|student|students|pupil|pupils|first|last|surname|forename|given|family|class|form|id)([^a-z]|$)/i;

  function looksLikeHeading(rows) {
    if (rows.length < 2) { return false; }
    return rows[0].some(function (cell) { return HEADING_WORDS.test(String(cell)); });
  }

  function columnCount(rows) {
    var n = 0;
    rows.forEach(function (r) { if (r.length > n) { n = r.length; } });
    return n;
  }

  // The columns whose headings say "first name" and "last name", if the file has both.
  function findPair(rows, header) {
    if (!header) { return null; }
    var first = -1;
    var last = -1;
    rows[0].forEach(function (cell, i) {
      var h = String(cell).toLowerCase();
      if (first < 0 && /first|given|fore/.test(h)) { first = i; }
      if (last < 0 && /last|sur|family/.test(h)) { last = i; }
    });
    return first >= 0 && last >= 0 && first !== last ? { first: first, last: last } : null;
  }

  function sampleOf(rows, header, col) {
    for (var r = header ? 1 : 0; r < rows.length && r < 60; r += 1) {
      var v = rows[r][col];
      if (v && String(v).trim()) { return String(v).trim(); }
    }
    return "";
  }

  function addOption(value, label) {
    var o = document.createElement("option");
    o.value = value;
    o.textContent = label;
    el.column.appendChild(o);
  }

  // Fills the "Which column holds the names?" list. keep is the choice to keep selected, if it still exists.
  function buildColumns(keep) {
    var rows = file.rows;
    var header = el.header.checked;
    var cols = columnCount(rows);
    var pair = findPair(rows, header);
    el.column.innerHTML = "";
    if (pair) { addOption("pair", "First name and last name joined"); }
    var nameCol = -1;
    for (var c = 0; c < cols; c += 1) {
      var head = header && rows[0][c] ? String(rows[0][c]).trim() : "";
      var sample = sampleOf(rows, header, c);
      var label = (head || "Column " + letters(c)) + (sample ? " (for example " + sample + ")" : "");
      addOption(String(c), label);
      if (nameCol < 0 && /name|student|pupil/i.test(head)) { nameCol = c; }
    }
    if (cols > 1) { addOption("all", "All columns joined"); }
    var wanted = keep && el.column.querySelector('option[value="' + keep + '"]') ? keep : (pair ? "pair" : String(Math.max(0, nameCol)));
    el.column.value = wanted;
  }

  function extractNames() {
    var rows = file.rows;
    var header = el.header.checked;
    var choice = el.column.value;
    var pair = findPair(rows, header);
    var out = [];
    function clean(v) { return String(v === undefined ? "" : v).replace(/\s+/g, " ").trim(); }
    for (var r = header ? 1 : 0; r < rows.length; r += 1) {
      var row = rows[r];
      var value;
      if (choice === "all") { value = row.map(clean).filter(Boolean).join(" "); }
      else if (choice === "pair" && pair) { value = [row[pair.first], row[pair.last]].map(clean).filter(Boolean).join(" "); }
      else { value = clean(row[parseInt(choice, 10)]); }
      if (value) { out.push(value); }
    }
    return out;
  }

  // Puts the names from the file into the text box and says what happened.
  function applyFile(first) {
    var names = extractNames();
    el.names.value = names.join("\n");
    showCount();
    if (!names.length) {
      say("No names were found in that column. Try another column, or untick the heading box.");
      return;
    }
    var where = file.name + (file.book && file.book.sheets.length > 1 ? ", " + file.book.sheets[el.sheet.selectedIndex].name : "");
    say((first ? "Loaded " : "Updated: ") + plural(names.length, "name", "names") + " from " + where +
      ". Check the list above, then press Make the groups." + (names.length > MAX_NAMES ? " Only the first " + MAX_NAMES + " are used." : ""));
  }

  function openFileBox() {
    el.fileBox.hidden = false;
    el.sheetWrap.hidden = !(file.book && file.book.sheets.length > 1);
    el.header.checked = looksLikeHeading(file.rows);
    buildColumns("");
  }

  function loadFile(f) {
    var ext = ((/\.([^.]+)$/.exec(f.name) || [])[1] || "").toLowerCase();
    if (ext === "xls") {
      say("That is an old Excel (.xls) file. Open it in Excel and use Save As to make an .xlsx or .csv file, then upload that.");
      return;
    }
    if (["csv", "tsv", "txt", "xlsx"].indexOf(ext) < 0) {
      say("Upload a .csv, .xlsx or .txt file.");
      return;
    }
    if (f.size > MAX_FILE_BYTES) {
      say("That file is too big. A class list should be well under 5 MB.");
      return;
    }
    say("Reading " + f.name + "...");
    f.arrayBuffer().then(function (buffer) {
      if (ext === "xlsx") {
        if (typeof DecompressionStream === "undefined") {
          throw new Error("old browser");
        }
        return openWorkbook(buffer).then(function (book) {
          el.sheet.innerHTML = "";
          book.sheets.forEach(function (s, i) {
            var o = document.createElement("option");
            o.value = String(i);
            o.textContent = s.name;
            el.sheet.appendChild(o);
          });
          return readSheet(book, 0).then(function (rows) { return { rows: rows, book: book }; });
        });
      }
      var text = decodeText(buffer);
      var rows = ext === "txt"
        ? text.replace(/^﻿/, "").split(/\r?\n/).filter(function (l) { return l.trim() !== ""; }).map(function (l) { return [l]; })
        : parseDelimited(text);
      return { rows: rows, book: null };
    }).then(function (result) {
      if (!result.rows.length) { say("That file has no names in it."); return; }
      file = { rows: result.rows, book: result.book, name: f.name };
      openFileBox();
      applyFile(true);
    }).catch(function (e) {
      if (e && e.message === "old browser") {
        say("This browser cannot open .xlsx files. In Excel, use Save As to make a .csv file and upload that instead.");
      } else {
        say("That file could not be read. Check that it is a .csv or .xlsx file that opens in Excel.");
      }
    });
  }

  /* ---------- 4. Groups ---------- */

  function compareNames(a, b) { return a.localeCompare(b, undefined, { sensitivity: "base", numeric: true }); }

  // Shuffle, then deal the names out like playing cards, so group sizes differ by at most one.
  function dealGroups(names, count) {
    var groups = [];
    for (var i = 0; i < count; i += 1) { groups.push([]); }
    shuffled(names).forEach(function (name, i) { groups[i % count].push(name); });
    groups.forEach(function (g) { g.sort(compareNames); });
    return groups;
  }

  /* ---------- 5. Cards and the reveal ---------- */

  var spinCards = [];   // every card while the reveal runs
  var spinNames = [];   // every changing name on the cards: { li, spin }
  var pool = [];        // every name, for the changing names
  var lastSwap = 0;
  var stopped = false;
  var startTime = 0;
  var frameId = 0;
  var statusStep = 0;

  function buildCards(groups, spinning) {
    el.cards.innerHTML = "";
    spinCards = [];
    spinNames = [];
    stopped = false;
    groups.forEach(function (g, gi) {
      var card = document.createElement("section");
      card.className = "gm-card";
      card.style.setProperty("--gm-h", String(HUES[gi % HUES.length]));
      card.style.setProperty("--i", String(gi));
      var title = document.createElement("h3");
      title.className = "gm-card-title";
      title.innerHTML = '<span>Group ' + (gi + 1) + '</span><span class="gm-card-count">' + g.length + '</span>';
      var list = document.createElement("ul");
      list.className = "gm-names";
      g.forEach(function (name) {
        var li = document.createElement("li");
        li.className = "gm-slot";
        var finalName = document.createElement("span");
        finalName.className = "gm-final";
        finalName.textContent = name;
        li.appendChild(finalName);
        if (spinning) {
          // The final name is in the slot but hidden (it keeps the card's size); a changing name sits on top.
          var spin = document.createElement("span");
          spin.className = "gm-spinner";
          spin.setAttribute("aria-hidden", "true");
          spin.textContent = pool[randomIndex(pool.length)];
          li.classList.add("gm-slot--spin");
          li.appendChild(spin);
          spinNames.push({ li: li, spin: spin });
        }
        list.appendChild(li);
      });
      card.appendChild(title);
      card.appendChild(list);
      if (spinning) {
        // Every card spins the same whole number of turns over the same time, so they slow down and stop together, face-on.
        card.style.setProperty("--gm-spin-ms", STOP_MS + "ms");
        card.style.setProperty("--gm-turns", (360 * TURNS) + "deg");
        card.classList.add("gm-card--spin");
        spinCards.push(card);
      }
      el.cards.appendChild(card);
    });
  }

  // All cards stop at once: the changing names go and the final names show.
  function stopCards() {
    stopped = true;
    spinNames.forEach(function (s) {
      s.li.classList.remove("gm-slot--spin");
      if (s.spin.parentNode) { s.spin.parentNode.removeChild(s.spin); }
    });
    spinCards.forEach(function (c) {
      c.classList.remove("gm-card--spin");
      c.classList.add("gm-card--open");
    });
  }

  function setStatus(text) { el.status.textContent = text; }

  // The two Make buttons (under the controls, and under the cards for full screen) always match.
  function setMakeButtons(disabled, label) {
    [el.make, el.again].forEach(function (b) {
      b.disabled = disabled;
      if (label) { b.textContent = label; }
    });
  }

  function frame(now) {
    var t = now - startTime;
    if (t >= ANIMATION_MS) { finish(); return; }
    el.bar.style.transform = "scaleX(" + Math.max(0, t / ANIMATION_MS).toFixed(3) + ")";
    if (t > 2000 && statusStep < 1) { statusStep = 1; setStatus("Sorting everyone into groups..."); }
    if (t > 3300 && statusStep < 2) { statusStep = 2; setStatus("Here they come..."); }
    if (!stopped && t >= STOP_MS) { stopCards(); }
    // Names change every 70 ms, then less often (up to 4 times slower) in the last 1.2 seconds as the cards slow down.
    var slow = Math.max(0, (t - (STOP_MS - 1200)) / 1200);
    if (!stopped && now - lastSwap >= SWAP_MS * (1 + 3 * slow * slow)) {
      lastSwap = now;
      for (var i = 0; i < spinNames.length; i += 1) { spinNames[i].spin.textContent = pool[randomIndex(pool.length)]; }
    }
    frameId = window.requestAnimationFrame(frame);
  }

  function finish() {
    if (!stopped) { stopCards(); }
    el.bar.style.transform = "scaleX(1)";
    el.cards.classList.add("gm-cards--done");
    el.cards.removeAttribute("aria-busy");
    var n = lastGroups.reduce(function (sum, g) { return sum + g.length; }, 0);
    setStatus("Your groups are ready: " + plural(n, "name", "names") + " in " + sizeText(n, lastGroups.length) + ".");
    el.stage.classList.remove("gm-stage--busy");
    burstConfetti();
    el.copy.hidden = false;
    setMakeButtons(false, "Make new groups");
    busy = false;
  }

  // A short burst of soft coloured paper. Skipped for people who ask for less motion.
  function burstConfetti() {
    if (reduceMotion) { return; }
    el.confetti.innerHTML = "";
    for (var i = 0; i < 28; i += 1) {
      var bit = document.createElement("span");
      bit.className = "gm-bit";
      bit.style.left = (Math.random() * 100).toFixed(1) + "%";
      bit.style.setProperty("--dx", Math.round(Math.random() * 160 - 80) + "px");
      bit.style.setProperty("--rot", Math.round(Math.random() * 720 - 360) + "deg");
      bit.style.background = "hsl(" + HUES[i % HUES.length] + " 55% 62%)";
      bit.style.animationDelay = (Math.random() * 0.3).toFixed(2) + "s";
      el.confetti.appendChild(bit);
    }
    window.setTimeout(function () { el.confetti.innerHTML = ""; }, 2400);
  }

  function makeGroups() {
    if (busy) { return; }
    var parsed = parseNames(el.names.value);
    var names = parsed.names;
    if (names.length < 2) { say("Add at least 2 names to make groups."); return; }
    var count = groupsWanted();
    if (count < 2) { say("Choose 2 or more groups."); el.groups.focus(); return; }
    if (count > Math.min(names.length, MAX_GROUPS)) {
      count = Math.min(names.length, MAX_GROUPS);
      el.groups.value = String(count);
      showCount();
      say("There are only " + plural(names.length, "name", "names") + ", so the most groups is " + count + ". Using " + count + ".");
    } else {
      say("");
    }

    lastGroups = dealGroups(names, count);   // the groups are decided here; the reveal only shows them
    pool = names;
    busy = true;
    setMakeButtons(true);
    el.copy.hidden = true;
    el.stage.classList.add("gm-stage--ran", "gm-stage--busy");
    el.cards.classList.remove("gm-cards--done");
    el.cards.setAttribute("aria-busy", "true");

    if (reduceMotion) {
      buildCards(lastGroups, false);
      el.bar.style.transform = "scaleX(1)";
      finish();
    } else {
      buildCards(lastGroups, true);
      el.bar.style.transform = "scaleX(0)";
      statusStep = 0;
      setStatus("Shuffling the names...");
      if (el.drum.checked) { startDrumRoll(); }
      startTime = performance.now();          // the sound is set to start 20 ms after this
      frameId = window.requestAnimationFrame(frame);
    }
    if (!document.fullscreenElement) {
      el.box.scrollIntoView({ block: "nearest", behavior: reduceMotion ? "auto" : "smooth" });
    }
  }

  /* ---------- 6. Sound ---------- */

  var audioCtx = null;
  var masterOut = null;
  var noise = null;

  function getAudio() {
    if (!audioCtx) {
      var Ctx = window.AudioContext || window.webkitAudioContext;
      if (!Ctx) { return null; }
      audioCtx = new Ctx();
      // One output for every sound: a boost, then a limiter so the loud parts do not crackle
      masterOut = audioCtx.createGain();
      masterOut.gain.value = 2.2;
      var limiter = audioCtx.createDynamicsCompressor();
      limiter.threshold.value = -8; limiter.knee.value = 6; limiter.ratio.value = 12;
      limiter.attack.value = 0.002; limiter.release.value = 0.1;
      masterOut.connect(limiter);
      limiter.connect(audioCtx.destination);
    }
    if (audioCtx.state === "suspended") {
      var p = audioCtx.resume();
      if (p && p.catch) { p.catch(function () { /* stays silent */ }); }
    }
    return audioCtx;
  }

  function noiseBuffer(ctx) {
    if (!noise || noise.sampleRate !== ctx.sampleRate) {
      noise = ctx.createBuffer(1, Math.floor(ctx.sampleRate * 0.6), ctx.sampleRate);
      var data = noise.getChannelData(0);
      for (var i = 0; i < data.length; i += 1) { data[i] = Math.random() * 2 - 1; }
    }
    return noise;
  }

  // One drum stroke: a burst of noise (the snare) and a short low thump (the drum body).
  function drumHit(ctx, out, t, level, other) {
    var src = ctx.createBufferSource();
    src.buffer = noiseBuffer(ctx);
    var band = ctx.createBiquadFilter();
    band.type = "bandpass";
    band.frequency.value = other ? 1500 : 1900;
    band.Q.value = 0.7;
    var g = ctx.createGain();
    g.gain.setValueAtTime(0.0001, t);
    g.gain.exponentialRampToValueAtTime(level, t + 0.003);
    g.gain.exponentialRampToValueAtTime(0.0001, t + 0.085);
    src.connect(band); band.connect(g); g.connect(out);
    src.start(t); src.stop(t + 0.1);

    var osc = ctx.createOscillator();
    osc.type = "sine";
    osc.frequency.setValueAtTime(other ? 190 : 160, t);
    osc.frequency.exponentialRampToValueAtTime(95, t + 0.07);
    var og = ctx.createGain();
    og.gain.setValueAtTime(0.0001, t);
    og.gain.exponentialRampToValueAtTime(level * 0.7, t + 0.004);
    og.gain.exponentialRampToValueAtTime(0.0001, t + 0.09);
    osc.connect(og); og.connect(out);
    osc.start(t); osc.stop(t + 0.1);
  }

  // The finish: a crash cymbal (bright noise that fades over 1.5 seconds) and a low thump.
  function crash(ctx, out, t) {
    var src = ctx.createBufferSource();
    src.buffer = noiseBuffer(ctx);
    src.loop = true;
    var high = ctx.createBiquadFilter();
    high.type = "highpass";
    high.frequency.value = 5000;
    var g = ctx.createGain();
    g.gain.setValueAtTime(0.0001, t);
    g.gain.exponentialRampToValueAtTime(0.42, t + 0.004);
    g.gain.exponentialRampToValueAtTime(0.0001, t + 1.5);
    src.connect(high); high.connect(g); g.connect(out);
    src.start(t); src.stop(t + 1.6);

    var osc = ctx.createOscillator();
    osc.type = "sine";
    osc.frequency.setValueAtTime(120, t);
    osc.frequency.exponentialRampToValueAtTime(45, t + 0.4);
    var og = ctx.createGain();
    og.gain.setValueAtTime(0.0001, t);
    og.gain.exponentialRampToValueAtTime(0.6, t + 0.005);
    og.gain.exponentialRampToValueAtTime(0.0001, t + 0.5);
    osc.connect(og); og.connect(out);
    osc.start(t); osc.stop(t + 0.55);
  }

  // The roll: strokes start 100 ms apart and speed up to about 32 ms apart, and get louder. It stops a moment before
  // the 4 second mark, then the crash lands exactly on it.
  function scheduleRoll(ctx, out, t0) {
    var rollEnd = (ANIMATION_MS - 220) / 1000;
    var t = 0;
    var i = 0;
    while (t < rollEnd) {
      var p = t / rollEnd;
      drumHit(ctx, out, t0 + t, 0.1 + 0.5 * p * p, i % 2 === 1);
      t += (0.1 - 0.068 * p) * (0.92 + Math.random() * 0.16);
      i += 1;
    }
    crash(ctx, out, t0 + ANIMATION_MS / 1000);
  }

  // A sound problem must never stop the groups, so errors are caught here.
  function startDrumRoll() {
    try {
      var ctx = getAudio();
      if (ctx) { scheduleRoll(ctx, masterOut || ctx.destination, ctx.currentTime + 0.02); }
    } catch (e) { /* no sound this time */ }
  }

  /* ---------- 7. Copy the groups ---------- */

  function groupsAsText() {
    return lastGroups.map(function (g, i) { return "Group " + (i + 1) + "\n" + g.join("\n"); }).join("\n\n");
  }

  function copyGroups() {
    var text = groupsAsText();
    function done(ok) {
      el.copy.textContent = ok ? "Copied" : "Copy did not work";
      window.setTimeout(function () { el.copy.textContent = "Copy the groups"; }, 1800);
    }
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(text).then(function () { done(true); }, function () { done(false); });
      return;
    }
    var box = document.createElement("textarea");   // older browsers
    box.value = text;
    box.style.position = "fixed";
    box.style.opacity = "0";
    document.body.appendChild(box);
    box.select();
    var ok = false;
    try { ok = document.execCommand("copy"); } catch (e) { ok = false; }
    document.body.removeChild(box);
    done(ok);
  }

  /* ---------- Full screen: the cards, the status line and the buttons under them ---------- */

  function toggleFullScreen() {
    if (document.fullscreenElement) {
      document.exitFullscreen();
      return;
    }
    if (!el.box.requestFullscreen) {
      say("Full screen is not available in this browser.");
      return;
    }
    el.box.requestFullscreen().catch(function () {
      say("This browser did not allow full screen.");
    });
  }

  /* ---------- 8. Saved classes ---------- */

  function readClasses() {
    try {
      var data = JSON.parse(window.localStorage.getItem(STORE_KEY) || "[]");
      return Array.isArray(data) ? data : [];
    } catch (e) {
      return [];
    }
  }

  function writeClasses(list) {
    try {
      window.localStorage.setItem(STORE_KEY, JSON.stringify(list));
      return true;
    } catch (e) {
      return false;
    }
  }

  function fillSelect(selectedName) {
    var list = readClasses().slice().sort(function (a, b) { return a.name.localeCompare(b.name); });
    el.select.innerHTML = "";
    var first = document.createElement("option");
    first.value = "";
    first.textContent = list.length ? "Choose a saved class" : "No saved classes yet";
    el.select.appendChild(first);
    list.forEach(function (item) {
      var option = document.createElement("option");
      option.value = item.name;
      option.textContent = item.name + " (" + item.names.length + ")";
      if (item.name === selectedName) { option.selected = true; }
      el.select.appendChild(option);
    });
  }

  function saveClass() {
    var name = el.className.value.trim();
    if (!name) { say("Type a class name first, such as Form 2A."); return; }
    var names = parseNames(el.names.value).names;
    if (!names.length) { say("Type at least one name first."); return; }
    var list = readClasses();
    var found = false;
    list.forEach(function (item) {
      if (item.name.toLowerCase() === name.toLowerCase()) { item.name = name; item.names = names; found = true; }
    });
    if (!found) { list.push({ name: name, names: names }); }
    if (!writeClasses(list)) {
      say("This browser would not save the class. Check that it allows site data to be stored.");
      return;
    }
    fillSelect(name);
    say((found ? "Updated " : "Saved ") + name + " with " + plural(names.length, "name", "names") + ".");
  }

  function openClass() {
    var name = el.select.value;
    if (!name) { say("Choose a saved class first."); return; }
    var item = readClasses().filter(function (c) { return c.name === name; })[0];
    if (!item) { say("That class is no longer saved."); fillSelect(""); return; }
    el.className.value = item.name;
    el.names.value = item.names.join("\n");
    el.fileBox.hidden = true;
    file = null;
    showCount();
    say("Opened " + item.name + ".");
  }

  function deleteClass() {
    var name = el.select.value;
    if (!name) { say("Choose a saved class to delete."); return; }
    var list = readClasses().filter(function (c) { return c.name !== name; });
    if (!writeClasses(list)) { say("This browser would not change the saved classes."); return; }
    fillSelect("");
    if (el.className.value.trim().toLowerCase() === name.toLowerCase()) { el.className.value = ""; }
    say("Deleted " + name + ".");
  }

  /* ---------- 9. Start-up ---------- */

  el.names.addEventListener("input", showCount);
  el.groups.addEventListener("input", showCount);
  el.groups.addEventListener("change", function () {
    var max = parseInt(el.groups.max, 10) || 2;
    var v = groupsWanted();
    if (v < 2) { v = 2; }
    if (v > max) { v = max; }
    el.groups.value = String(v);
    showCount();
  });
  el.less.addEventListener("click", function () { stepGroups(-1); });
  el.more.addEventListener("click", function () { stepGroups(1); });
  el.make.addEventListener("click", makeGroups);
  el.again.addEventListener("click", makeGroups);
  el.full.addEventListener("click", toggleFullScreen);
  document.addEventListener("fullscreenchange", function () {
    el.full.textContent = document.fullscreenElement ? "Exit full screen" : "Full screen";
  });
  el.copy.addEventListener("click", copyGroups);
  el.save.addEventListener("click", saveClass);
  el.load.addEventListener("click", openClass);
  el.remove.addEventListener("click", deleteClass);
  el.upload.addEventListener("click", function () { el.file.click(); });
  el.file.addEventListener("change", function () {
    var f = el.file.files && el.file.files[0];
    if (f) { loadFile(f); }
    el.file.value = "";   // so the same file can be chosen again
  });
  el.clear.addEventListener("click", function () {
    el.names.value = "";
    el.fileBox.hidden = true;
    file = null;
    say("");
    showCount();
    el.names.focus();
  });
  el.sheet.addEventListener("change", function () {
    readSheet(file.book, el.sheet.selectedIndex).then(function (rows) {
      file.rows = rows;
      el.header.checked = looksLikeHeading(rows);
      buildColumns("");
      applyFile(false);
    }).catch(function () { say("That sheet could not be read."); });
  });
  el.column.addEventListener("change", function () { applyFile(false); });
  el.header.addEventListener("change", function () {
    buildColumns(el.column.value);
    applyFile(false);
  });

  root.hidden = false;
  fillSelect("");
  showCount();
})();
