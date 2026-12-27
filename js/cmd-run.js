/* The practice PC of the Command Prompt course (cmd-course/ pages): a pretend Windows computer that lives only in the page.
   It has drives, folders and files in memory, and it understands Command Prompt commands and batch files. Nothing here can
   touch the visitor's own computer. js/cmd-course.js draws the window. The same file runs in node (scripts/test_cmd_course.js).

   Parts of this file:
   1. The practice PC: its folders, files, programs and network
   2. Paths, wildcards and small helpers
   3. Reading a command line: %variables%, quotes, ^, > >> < | & && ||, ( ), IF and FOR
   4. The machine: typing a line, answering a question, batch files, Tab, saving
   5. The commands
   6. Short help for every command (command /?)
   7. Marking a task

   Use: var m = new CmdRun.Machine(pc); m.type("dir"); then look at m.state:
     ready  waiting for a command
     line   the PC asks a question: m.answer("text")
     key    the PC waits for one key: m.answer("y")
     wait   timeout is counting: m.answer("") goes on
   pc (all optional): {start: "C:\\...", add: {path: text}, remove: [paths], net: "ok" | "nodns" | "off", live: true for the real date and time}.
   A path in add that ends with \ is an empty folder. m.screen is what the window shows: [{k, t}], k is in (typed), out, or note
   (a message from the course, not from Windows). m.tip explains the last mistake in plain words.

   Checks (each has "label" and "fail"):
     typed        a command that matches "pattern" was typed and gave no error ("any": true also counts one with an error)
     cwd          the prompt is in the folder "path"
     exists / gone      "path" is there ("is": "file" or "dir" if it matters), or is not there
     file_is / file_has / file_lacks   the text of the file "path" is, contains or does not contain "text" (a list: all of them, in order for file_has)
     attr         "path" has the attribute "has" (H or R), or does not have it ("lacks")
     output_has / output_lacks   the window showed "text" (a list: all of them, in this order)
     var          the variable "name" "is" this text
     code_has / code_lacks   the batch file ("path", or the one of the task) matches "pattern" ("min" times), or does not
     runs         runs "command" on a copy of the PC, with "inputs" as answers and "add" for extra files; every check in "checks" must pass there */
(function (G) {
  "use strict";

  /* ---------- 1. The practice PC ---------- */

  var HOME = "C:\\Users\\Sam", COMET = HOME + "\\Comet";
  var DAY = 86400000, NOON = new Date(2026, 8, 14, 10, 24, 36).getTime();   // the practice PC's clock: Monday 14 September 2026, 10:24
  function song(kb) { return { size: kb * 1024 + 317 }; }
  var LOG = {
    mon: "07:00 OPEN Station on air\n07:02 PLAY rocket-ride.mp3\n07:06 PLAY good-morning.wav\n07:15 ERROR News file missing\n07:16 PLAY neon-rain.mp3\n08:00 PLAY weather.wav\n08:05 PLAY rocket-ride.mp3\n08:30 ERROR Microphone 2 has no sound\n09:00 CLOSE Station off air\n",
    tue: "07:00 OPEN Station on air\n07:03 PLAY paper-moon.mp3\n07:20 PLAY good-morning.wav\n07:45 PLAY rocket-ride.mp3\n08:00 PLAY weather.wav\n09:00 CLOSE Station off air\n",
    wed: "07:00 OPEN Station on air\n07:04 PLAY slow-tide.mp3\n07:30 ERROR News file missing\n07:31 PLAY neon-rain.mp3\n08:10 ERROR Playlist is empty\n08:12 PLAY rocket-ride.mp3\n09:00 CLOSE Station off air\n"
  };
  var FILES = {};
  FILES[COMET + "\\readme.txt"] = "Welcome to Comet FM!\nThis folder holds everything for our school radio station.\nPlease keep it tidy.\n";
  FILES[COMET + "\\Music\\neon-rain.mp3"] = song(5210);
  FILES[COMET + "\\Music\\paper-moon.mp3"] = song(3890);
  FILES[COMET + "\\Music\\rocket-ride.mp3"] = song(4120);
  FILES[COMET + "\\Music\\slow-tide.mp3"] = song(6034);
  FILES[COMET + "\\Jingles\\good-morning.wav"] = song(820);
  FILES[COMET + "\\Jingles\\news.wav"] = song(610);
  FILES[COMET + "\\Jingles\\weather.wav"] = song(590);
  FILES[COMET + "\\Shows\\Breakfast\\guests.txt"] = "Mia\nOmar\nChen\nAva\n";
  FILES[COMET + "\\Shows\\Breakfast\\monday.txt"] = "Breakfast Show, Monday\nHost: Mia\nFirst song: rocket-ride.mp3\n";
  FILES[COMET + "\\Shows\\Breakfast\\tuesday.txt"] = "Breakfast Show, Tuesday\nHost: Omar\nFirst song: paper-moon.mp3\n";
  FILES[COMET + "\\Shows\\Sports\\friday.txt"] = "Sports Hour, Friday\nHost: Ava\nGuest: the swimming team\n";
  FILES[COMET + "\\Logs\\monday.log"] = LOG.mon;
  FILES[COMET + "\\Logs\\tuesday.log"] = LOG.tue;
  FILES[COMET + "\\Logs\\wednesday.log"] = LOG.wed;
  FILES[COMET + "\\Old Stuff\\poster draft.txt"] = "Comet FM needs YOU!\n";
  FILES[COMET + "\\Old Stuff\\song-list-2024.txt"] = "blue-door.mp3\nhold-the-line.mp3\n";
  FILES[HOME + "\\Desktop\\to-do.txt"] = "1. Learn the Command Prompt\n2. Tidy the Comet folder\n3. Make a backup\n";
  FILES[HOME + "\\Documents\\homework.txt"] = "Science: draw a circuit.\nMaths: page 42.\n";
  FILES[HOME + "\\Downloads\\"] = "";
  FILES[HOME + "\\Music\\"] = "";
  FILES[HOME + "\\Pictures\\studio.jpg"] = song(2210);
  FILES["C:\\Program Files\\Comet Player\\player.exe"] = song(9800);
  FILES["C:\\Windows\\notepad.exe"] = song(352);
  FILES["C:\\Windows\\System32\\cmd.exe"] = song(328);
  FILES["C:\\Windows\\System32\\ping.exe"] = song(28);
  FILES["D:\\"] = "";

  var TASKS = [["System Idle Process", 0, "Services", 0, 8], ["System", 4, "Services", 0, 148], ["svchost.exe", 1044, "Services", 0, 31520], ["explorer.exe", 5128, "Console", 1, 142880],
    ["cmd.exe", 7312, "Console", 1, 5240], ["notepad.exe", 6420, "Console", 1, 18760], ["player.exe", 8116, "Console", 1, 96312], ["jingle-maker.exe", 9004, "Console", 1, 412608]];
  var HOSTS = { "www.example.com": ["203.0.113.10", 18], "example.com": ["203.0.113.10", 18], "www.example.org": ["203.0.113.25", 24], "example.org": ["203.0.113.25", 24], "music.example.net": ["198.51.100.7", 31] };
  var LOCAL = { "192.168.1.1": 2, "192.168.1.24": 0, "192.168.1.30": 3, "127.0.0.1": 0 };   // the router, this PC, the studio printer, this PC again

  /* ---------- 2. Paths, wildcards and small helpers ---------- */

  function dir(name, m) { return { n: name, d: true, c: {}, m: m || NOON, a: "" }; }
  function pad(t, n) { t = String(t); while (t.length < n) { t = " " + t; } return t; }
  function padEnd(t, n) { t = String(t); while (t.length < n) { t += " "; } return t; }
  function two(n) { return (n < 10 ? "0" : "") + n; }
  function commas(n) { return String(n).replace(/\B(?=(\d{3})+(?!\d))/g, ","); }
  function ukDate(ms) { var d = new Date(ms); return two(d.getDate()) + "/" + two(d.getMonth() + 1) + "/" + d.getFullYear(); }
  function ukTime(ms) { var d = new Date(ms); return two(d.getHours()) + ":" + two(d.getMinutes()); }
  function sizeOf(node) { return node.s !== undefined ? node.s : node.t.replace(/\n/g, "\r\n").length; }
  function copyNode(node) {
    var out = {}, k;
    for (k in node) { if (k !== "c") { out[k] = node[k]; } }
    if (node.d) { out.c = {}; for (k in node.c) { out.c[k] = copyNode(node.c[k]); } }
    return out;
  }
  function kids(node) { return Object.keys(node.c).map(function (k) { return node.c[k]; }).sort(function (a, b) { return a.n.toLowerCase() < b.n.toLowerCase() ? -1 : 1; }); }
  function unquote(t) { return String(t === undefined ? "" : t).replace(/"/g, ""); }
  function wild(t) { return /[*?]/.test(t); }
  function maskRe(mask) {
    if (mask === "*.*" || mask === "*") { return /^/; }
    var body = mask.replace(/[.+^${}()|[\]\\]/g, "\\$&").replace(/\*/g, ".*").replace(/\?+(?=\\\.|$)/g, function (q) { return ".{0," + q.length + "}"; }).replace(/\?/g, ".");
    return new RegExp("^" + body.replace(/\\\.\.\*$/, "(\\..*)?") + "$", "i");   // "name.*" also finds "name"
  }
  // The new name for REN and COPY with wildcards, as Windows makes it: * keeps the rest, ? keeps one letter
  function newName(old, mask) {
    var out = "", i = 0, k, c, at;
    for (k = 0; k < mask.length; k++) {
      c = mask.charAt(k);
      if (c === "*") {
        var next = mask.charAt(k + 1);
        if (!next) { out += old.slice(i); i = old.length; } else {
          at = old.lastIndexOf(next);
          if (at >= i) { out += old.slice(i, at); i = at; } else { out += old.slice(i); i = old.length; }
        }
      } else if (c === "?") { if (i < old.length && old.charAt(i) !== ".") { out += old.charAt(i++); } } else if (c === ".") {
        out += "."; at = old.indexOf(".", i); i = at === -1 ? old.length : at + 1;
      } else { out += c; if (i < old.length && old.charAt(i) !== ".") { i++; } }
    }
    return out.replace(/\.+$/, "");
  }
  // Cuts a command's words: quotes keep spaces together, and /switches are cut even without a space (rmdir/s/q)
  function words(text) {
    var out = [], cur = "", q = false, i, c;
    for (i = 0; i < text.length; i++) {
      c = text.charAt(i);
      if (c === "\"") { q = !q; cur += c; } else if (!q && /[\s,;=]/.test(c)) { if (cur) { out.push(cur); } cur = ""; } else if (!q && c === "/" && cur) { out.push(cur); cur = c; } else { cur += c; }
    }
    if (cur) { out.push(cur); }
    return out;
  }
  function split(text) {   // {sw: {"/b": true, "/o": ":n"}, args: [...]}
    var res = { sw: {}, args: [] };
    words(text).forEach(function (w) {
      var m = /^\/([a-z?+-]+)?(.*)$/i.exec(w), key;
      if (!m || w.charAt(0) !== "/") { res.args.push(w); return; }
      key = "/" + (m[1] || "").toLowerCase();
      if (/^\/[oat]-?[a-z-]*$/i.test(w) && w.length > 2 && !/^\/(all|author)$/i.test(w)) { res.sw[w.slice(0, 2).toLowerCase()] = ":" + w.slice(2); res.sw[key] = m[2] || true; } else { res.sw[key] = m[2] || true; }
    });
    return res;
  }
  function near(word, list) {   // the closest known command, for "Did you mean...?"
    var best = null, score = 3;
    list.forEach(function (w) {
      var d = [], i, j;
      for (i = 0; i <= word.length; i++) { d[i] = [i]; }
      for (j = 0; j <= w.length; j++) { d[0][j] = j; }
      for (i = 1; i <= word.length; i++) {
        for (j = 1; j <= w.length; j++) {
          d[i][j] = Math.min(d[i - 1][j] + 1, d[i][j - 1] + 1, d[i - 1][j - 1] + (word[i - 1] === w[j - 1] ? 0 : 1));
          if (i > 1 && j > 1 && word[i - 1] === w[j - 2] && word[i - 2] === w[j - 1]) { d[i][j] = Math.min(d[i][j], d[i - 2][j - 2] + 1); }
        }
      }
      if (d[word.length][w.length] < score && d[word.length][w.length] < Math.max(word.length, 2)) { score = d[word.length][w.length]; best = w; }
    });
    return best;
  }

  /* ---------- 3. Reading a command line ---------- */

  // Cuts a line (or a whole ( ) block) into a tree: seq {op, a, b}, pipe, block, if, for, cmd
  function parse(src) {
    var i = 0, depth = 0;
    function bad(what) { throw { syntax: what }; }
    function ws(lines) { while (i < src.length && (lines ? /[\s,;=]/ : /[ \t,;=]/).test(src[i])) { i++; } }
    function peekWord() { var m = /^[^\s,;=()&|<>"\/]+/.exec(src.slice(i)); return m ? m[0].toLowerCase() : ""; }
    function redirect(list) {   // at < or >, or a digit before it
      var fd = null, op, m = /^([0-9])?(>>|>|<)(&([0-9]))?/.exec(src.slice(i));
      fd = m[1] ? Number(m[1]) : m[2] === "<" ? 0 : 1; op = m[2]; i += m[0].length;
      if (m[3]) { list.push({ fd: fd, dup: Number(m[4]) }); return; }
      while (/[ \t]/.test(src[i] || "")) { i++; }
      var t = "", q = false;
      while (i < src.length && (q || !/[\s&|<>,;=)]/.test(src[i]) || (src[i] === ")" && !depth))) {
        if (src[i] === "\n") { break; }
        if (src[i] === "\"") { q = !q; } else if (src[i] === "^" && !q) { i++; }
        t += src[i++] || "";
      }
      if (!t) { bad(src[i] || "newline"); }
      list.push({ fd: fd, op: op, to: t });
    }
    function atRedirect() { return /^[0-9]?[<>]/.test(src.slice(i)) && (/[<>]/.test(src[i]) || i === 0 || /[\s)]/.test(src[i - 1])); }
    function tailRedirects(node) { for (;;) { ws(); if (i < src.length && atRedirect()) { redirect(node.redir); } else { return node; } } }
    function operand() {
      var t = "", q = false;
      ws();
      while (i < src.length && (q || !/\s/.test(src[i])) && !(!q && src.substr(i, 2) === "==")) { if (src[i] === "\"") { q = !q; } else if (src[i] === "^" && !q) { i++; } t += src[i++]; }
      return t;
    }
    function parseIf() {
      var node = { k: "if", redir: [] }, w;
      i += 2; ws();
      while (/^\/i\b/i.test(src.slice(i))) { node.nocase = true; i += 2; ws(); }
      if (peekWord() === "not") { node.not = true; i += 3; ws(); }
      if (/^\/i\b/i.test(src.slice(i))) { node.nocase = true; i += 2; ws(); }
      w = peekWord();
      if (/^(exist|defined|errorlevel)$/.test(w) && /^\s/.test(src[i + w.length] || "")) { node.test = w; i += w.length; node.a = operand(); } else {
        node.a = operand();
        while (/\s/.test(src[i] || "")) { i++; }
        if (src.substr(i, 2) === "==") { i += 2; node.test = "=="; } else { node.test = peekWord(); i += node.test.length; if (!/^(equ|neq|lss|leq|gtr|geq)$/.test(node.test)) { bad(src.slice(i).trim().split(/\s/)[0] || node.test || "newline"); } }
        node.b = operand();
      }
      ws();
      if (i >= src.length || src[i] === "\n") { bad("newline"); }
      var isBlock = src[i] === "(";
      node.yes = isBlock ? tailRedirects(primary()) : sequence();
      if (isBlock) {
        ws();
        if (peekWord() === "else") { i += 4; ws(); node.no = src[i] === "(" ? tailRedirects(primary()) : sequence(); }
      }
      return node;
    }
    function parseFor() {
      var node = { k: "for", redir: [], kind: "" }, m;
      i += 3; ws();
      m = /^\/([lrdf])\b\s*/i.exec(src.slice(i));
      if (m) {
        node.kind = m[1].toLowerCase(); i += m[0].length;
        if (node.kind === "f" && src[i] === "\"") { m = /^"([^"]*)"\s*/.exec(src.slice(i)); node.opts = m ? m[1] : ""; i += m ? m[0].length : 0; }
        if (node.kind === "r" && src[i] !== "%") { m = /^("[^"]*"|\S+)\s*/.exec(src.slice(i)); node.root = m[1]; i += m[0].length; }
      }
      m = /^%([a-z])\s+in\s*\(/i.exec(src.slice(i));
      if (!m) { bad(src.slice(i).split(/\s/)[0] || "for"); }
      node.v = m[1]; i += m[0].length;
      var t = "", q = false;
      while (i < src.length && (q || src[i] !== ")")) { if (src[i] === "\"" ) { q = !q; } if (src[i] === "^" && !q) { i++; } t += src[i++]; }
      i++; node.set = t.trim(); ws();
      if (peekWord() !== "do") { bad(peekWord() || "newline"); }
      i += 2; ws();
      node.body = src[i] === "(" ? tailRedirects(primary()) : sequence();
      return node;
    }
    function primary() {
      ws();
      if (src[i] === "@") { i++; var quiet = primary(); if (quiet) { quiet.quiet = true; } return quiet; }
      if (src[i] === "(") {
        i++; depth++;
        var list = [], one;
        for (;;) { ws(true); if (i >= src.length) { bad("newline"); } if (src[i] === ")") { break; } one = sequence(); if (one) { list.push(one); } }
        i++; depth--;
        return { k: "block", list: list, redir: [] };
      }
      var w = peekWord();
      if (w === "if" && /[\s\/]/.test(src[i + 2] || "")) { return parseIf(); }
      if (w === "for" && /\s/.test(src[i + 3] || "")) { return parseFor(); }
      var node = { k: "cmd", text: "", redir: [] }, q = false, end;
      if (w === "rem") { end = src.indexOf("\n", i); end = end === -1 ? src.length : end; node.text = src.slice(i, end); i = end; return node; }
      while (i < src.length && src[i] !== "\n") {
        var c = src[i];
        if (q) { if (c === "\"") { q = false; } node.text += c; i++; continue; }
        if (c === "\"") { q = true; node.text += c; i++; continue; }
        if (c === "^") { if (src[i + 1] === "\n") { i += 2; } else { node.text += src[i + 1] || ""; i += 2; } continue; }
        if (c === "&" || c === "|" || (c === ")" && depth)) { break; }
        if (atRedirect()) { redirect(node.redir); continue; }
        node.text += c; i++;
      }
      if (!node.text.trim() && !node.redir.length) { bad(src[i] === "&" ? "&" : src[i] === "|" ? "|" : "newline"); }
      return node;
    }
    function pipeline() {
      var left = primary();
      ws();
      while (src[i] === "|" && src[i + 1] !== "|") { i++; ws(); if (i >= src.length) { bad("newline"); } left = { k: "pipe", a: left, b: primary(), redir: [] }; ws(); }
      return left;
    }
    function sequence() {
      var left = pipeline(), op;
      for (;;) {
        ws();
        if (src.substr(i, 2) === "&&" || src.substr(i, 2) === "||") { op = src.substr(i, 2); i += 2; } else if (src[i] === "&") { op = "&"; i++; ws(); if (i >= src.length || src[i] === "\n" || src[i] === ")") { return left; } } else { return left; }
        left = { k: "seq", op: op, a: left, b: pipeline(), redir: [] };
      }
    }
    ws(true);
    if (i >= src.length) { return null; }
    if (src[i] === ")") { return { k: "cmd", text: "rem", redir: [] }; }
    var tree = sequence();
    ws(true);
    if (i < src.length) { bad(src.slice(i).trim().split(/\s/)[0]); }
    return tree;
  }
  // How many ( are still open at the end of a batch line, so that a block is read as one piece
  function openBrackets(text) {
    var q = false, n = 0, i, line = text.split("\n");
    line.forEach(function (l) {
      var start = true;
      q = false;
      if (/^\s*@?(rem\b|:)/i.test(l) || !n && /^\s*else\b/i.test(l)) { return; }   // a line that starts with else is a mistake: Windows takes it as a command
      for (i = 0; i < l.length; i++) {
        var c = l[i];
        if (c === "\"") { q = !q; } else if (q) { continue; } else if (c === "^") { i++; } else if (c === "(") {
          var before = l.slice(0, i);
          if (n || start || /(^|[&|(]|\bdo|\belse|\bin)\s*$/i.test(before) || /^\s*@?if\b/i.test(before)) { if (!/^\s*@?echo\b/i.test(before) || /\bin\s*$/i.test(before)) { n++; } }
        } else if (c === ")" && n) { n--; }
        if (!/\s/.test(c)) { start = false; }
      }
    });
    return n;
  }

  /* ---------- 4. The machine ---------- */

  var LIMIT = 4000;   // commands in one go. A batch file that never ends is stopped there

  function Machine(pc) {
    var self = this;
    this.pc = pc = pc || {};
    this.drives = { "C:": dir("C:"), "D:": dir("D:") };
    this.cwds = { "C:": "C:\\", "D:": "D:\\" };
    this.net = pc.net || "ok";
    this.tasks = TASKS.map(function (t) { return t.slice(); });
    this.screen = []; this.log = []; this.history = []; this.state = "ready"; this.ask = null; this.tip = null;
    this.batch = null; this.echo = true; this.rc = 0; this.err = 0; this.colour = ""; this.promptMask = "$P$G"; this.dirStack = []; this.edited = null; this.seed = 7;
    this.gen = null; this.onOut = null; this.onClear = null;
    this.vars = {};
    [["ALLUSERSPROFILE", "C:\\ProgramData"], ["APPDATA", HOME + "\\AppData\\Roaming"], ["COMPUTERNAME", "COMET-PC"], ["ComSpec", "C:\\Windows\\system32\\cmd.exe"], ["HOMEDRIVE", "C:"], ["HOMEPATH", "\\Users\\Sam"],
      ["NUMBER_OF_PROCESSORS", "4"], ["OS", "Windows_NT"], ["Path", "C:\\Windows\\system32;C:\\Windows"], ["PATHEXT", ".COM;.EXE;.BAT;.CMD"], ["SystemDrive", "C:"], ["SystemRoot", "C:\\Windows"],
      ["TEMP", HOME + "\\AppData\\Local\\Temp"], ["USERDOMAIN", "COMET-PC"], ["USERNAME", "Sam"], ["USERPROFILE", HOME], ["windir", "C:\\Windows"]].forEach(function (v) { self.vars[v[0].toLowerCase()] = { n: v[0], v: v[1] }; });
    var k, day = 1;
    for (k in FILES) { this.put(k, FILES[k], NOON - (day++ % 9 + 2) * DAY - (day * 37 % 110) * 60000); }
    Object.keys(pc.add || {}).forEach(function (p) { self.put(p, pc.add[p], NOON - DAY); });
    (pc.remove || []).forEach(function (p) { self.drop(p); });
    this.go(pc.start || HOME);
  }
  Machine.prototype = {
    now: function () { return this.pc.live ? Date.now() : NOON; },
    go: function (path) { var d = path.slice(0, 2).toUpperCase(); this.drive = d; this.cwds[d] = this.real(path) || path; },
    cwd: function () { return this.cwds[this.drive]; },
    // Full path of what was typed: from the root, from this folder, or on another drive
    full: function (p) {
      p = unquote(p).trim().replace(/\//g, "\\");
      var d = this.drive, m = /^([a-z]):/i.exec(p), parts, out = [];
      if (m) { d = m[1].toUpperCase() + ":"; p = p.slice(2); }
      if (p.charAt(0) !== "\\") { p = (this.cwds[d] || d + "\\").slice(2) + "\\" + p; }
      parts = p.split("\\");
      parts.forEach(function (x) { x = /^\.+$/.test(x) ? x : x.replace(/[. ]+$/, ""); if (!x || x === ".") { return; } if (x === "..") { out.pop(); } else { out.push(x); } });
      return d + "\\" + out.join("\\");
    },
    node: function (p) {
      var f = this.full(p), n = this.drives[f.slice(0, 2)], i, parts = f.slice(3).split("\\").filter(Boolean);
      for (i = 0; n && i < parts.length; i++) { n = n.d ? n.c[parts[i].toLowerCase()] : null; }
      return n || null;
    },
    real: function (p) {   // the path with the capitals that Windows shows
      var f = this.full(p), n = this.drives[f.slice(0, 2)], out = f.slice(0, 2), i, parts = f.slice(3).split("\\").filter(Boolean);
      for (i = 0; n && i < parts.length; i++) { n = n.d ? n.c[parts[i].toLowerCase()] : null; if (!n) { return null; } out += "\\" + n.n; }
      return parts.length ? out : out + "\\";
    },
    up: function (p) { var f = this.full(p), at = f.lastIndexOf("\\"); return at <= 2 ? f.slice(0, 3) : f.slice(0, at); },
    base: function (p) { var f = this.full(p); return f.slice(f.lastIndexOf("\\") + 1); },
    isLocked: function (p) { return /^C:\\(Windows|Program Files)(\\|$)/i.test(this.full(p)) || /^C:\\[^\\]*$/i.test(this.full(p)) && !this.pc.admin && !this.node(p); },
    put: function (p, body, when) {   // makes a file (or a folder, for a path that ends with \) and every folder above it
      var isDir = /\\$/.test(p), f = this.full(p), parts = f.slice(3).split("\\").filter(Boolean), n = this.drives[f.slice(0, 2)], i, key;
      for (i = 0; i < parts.length; i++) {
        key = parts[i].toLowerCase();
        if (i === parts.length - 1 && !isDir) {
          var old = n.c[key];
          n.c[key] = { n: old ? old.n : parts[i], m: when || this.now(), a: old ? old.a : "" };
          if (body && typeof body === "object") { if (body.size !== undefined) { n.c[key].s = body.size; } n.c[key].t = body.text || ""; n.c[key].a = body.attr || ""; } else { n.c[key].t = String(body); }
          return n.c[key];
        }
        if (!n.c[key]) { n.c[key] = dir(parts[i], when || this.now()); }
        n = n.c[key];
      }
      return n;
    },
    drop: function (p) { var up = this.node(this.up(p)); if (up && up.c) { delete up.c[this.base(p).toLowerCase()]; } },
    read: function (p) { var n = this.node(p); return n && !n.d ? n.t : null; },
    prompt: function () { return this.promptMask.replace(/\$([pgtdnsa_lbq$])/gi, function (all, c) { c = c.toLowerCase(); return { p: this.cwd(), g: ">", l: "<", b: "|", q: "=", s: " ", a: "&", n: this.drive[0], d: ukDate(this.now()), t: ukTime(this.now()), _: "\n", $: "$" }[c]; }.bind(this)); },

    /* --- What the window shows --- */
    show: function (kind, text) {
      if (!text) { return; }
      var last = this.screen[this.screen.length - 1];
      if (last && last.k === kind) { last.t += text; } else { this.screen.push({ k: kind, t: text }); }
      if (kind !== "in") { this.seen = (this.seen || "") + text; }
      if (this.onOut) { this.onOut(kind, text); }
    },
    text: function () { return this.screen.map(function (s) { return s.t; }).join(""); },

    /* --- Typing --- */
    type: function (line) {
      if (this.state !== "ready") { return this.answer(line); }
      line = String(line).replace(/[\r\n]+/g, " ");
      this.log.push(["c", line]);
      this.show("in", this.prompt() + line + "\n");
      if (!line.trim()) { this.show("out", ""); return this.state; }
      this.current = { line: line.trim(), ok: true };
      this.history.push(this.current);
      this.tip = null; this.count = 0; this.io = null;
      this.gen = this.line(line);
      return this.step();
    },
    answer: function (text) {
      if (!this.gen || this.state === "ready") { return this.state; }
      text = String(text);
      if (this.state === "key") {
        text = text.charAt(0);
        if (this.ask.keys && this.ask.keys.indexOf(this.ask.cs ? text : text.toUpperCase()) === -1) { return this.state; }
        if (this.ask.keys) { this.show("in", this.ask.cs ? text : text.toUpperCase()); }
        this.show("out", "\n");
      } else if (this.state === "line") { this.show("in", text + "\n"); } else { this.show("out", "\n"); }
      this.log.push(["a", text]);
      return this.step(text);
    },
    stop: function () {   // Ctrl+C
      if (this.state === "ready") { return this.state; }
      this.log.push(["s"]);
      this.gen = null; this.batch = null; this.echo = true;
      this.show("out", "^C\n\n");
      this.state = "ready"; this.ask = null;
      return this.state;
    },
    step: function (value) {
      var r;
      try { r = this.gen.next(value); } catch (e) {
        if (e && e.stopped) { this.show("note", "\nThis never ends by itself, so the practice PC stopped it. On a real PC, press Ctrl + C.\n"); this.current.ok = false; this.tip = "Something here repeats for ever. Look for a goto that always jumps back, or a FOR loop that is too long."; } else if (!e || e.exit === undefined) { throw e; }
        r = { done: true };
      }
      if (r.done) {
        this.gen = null; this.batch = null; this.echo = true; this.state = "ready"; this.ask = null;
        this.show("out", "\n");
      } else {
        this.ask = r.value; this.state = r.value.kind;
        this.show("out", r.value.text || "");
      }
      return this.state;
    },
    edit: function (path, text) {   // Save in the Notepad panel
      if (this.isLocked(path)) { return false; }
      text = String(text).replace(/\r\n?/g, "\n");
      var last = this.log[this.log.length - 1];
      if (last && last[0] === "f" && last[1] === this.full(path)) { this.log.pop(); }   // only the newest of several saves in a row
      this.log.push(["f", this.full(path), text]);
      this.put(path, text);
      return true;
    },
    save: function () { return JSON.stringify(this.log.slice(-1000)); },
    load: function (json) {   // does everything again that was done before
      var self = this, list;
      try { list = JSON.parse(json); } catch (e) { return false; }
      if (!Array.isArray(list)) { return false; }
      list.forEach(function (x) { if (x[0] === "c") { self.type(x[1]); } else if (x[0] === "a") { self.answer(x[1]); } else if (x[0] === "s") { self.stop(); } else if (x[0] === "f") { self.edit(x[1], x[2]); } });
      if (this.state !== "ready") { this.stop(); }
      this.edited = null;
      return true;
    },
    // Tab: every way to finish the last word. The window goes through them one by one
    complete: function (text) {
      var m = /("[^"]*"?|[^\s"&|<>]*)$/.exec(text), word = unquote(m[0]), before = text.slice(0, text.length - m[0].length), at = word.lastIndexOf("\\"), self = this;
      var folder = at === -1 ? "" : word.slice(0, at + 1), start = word.slice(at + 1).toLowerCase(), n = this.node(folder || "."), only = /^\s*(cd|chdir|rd|rmdir|md|mkdir|pushd|tree)\b/i.test(before);
      if (!n || !n.d) { return []; }
      return kids(n).filter(function (k) { return k.n.toLowerCase().indexOf(start) === 0 && !/h/.test(k.a) && (!only || k.d); }).map(function (k) { var p = folder + k.n; return before + (/[ &()]/.test(p) ? "\"" + p + "\"" : p); }, self);
    },

    /* --- Variables --- */
    get: function (name) {
      var k = name.toLowerCase(), v = this.vars[k], d;
      if (v) { return v.v; }
      if (k === "cd") { return this.cwd(); }
      if (k === "date") { return ukDate(this.now()); }
      if (k === "time") { d = new Date(this.now()); return pad(d.getHours(), 2) + ":" + two(d.getMinutes()) + ":" + two(d.getSeconds()) + ".52"; }
      if (k === "random") { this.seed = (this.seed * 25173 + 13849) % 65536; return String(this.pc.live ? Math.floor(Math.random() * 32768) : this.seed >> 1); }
      if (k === "errorlevel") { return String(this.err); }
      return undefined;
    },
    set: function (name, value) { var k = name.toLowerCase(); if (value === "") { delete this.vars[k]; } else { this.vars[k] = { n: this.vars[k] ? this.vars[k].n : name, v: value }; } },
    // One variable with its extra part: %name%, %name:~0,3% or %name:old=new%. undefined: there is no such variable
    piece: function (body) {
      var m = /^([^:]+)(?::(.*))?$/.exec(body), v, s, a, b, k;
      if (!m) { return undefined; }
      v = this.get(m[1]);
      if (v === undefined || m[2] === undefined) { return v; }
      s = /^~(-?\d+)(?:,(-?\d+))?$/.exec(m[2]);
      if (s) { a = Number(s[1]); if (a < 0) { a = Math.max(0, v.length + a); } b = s[2] === undefined ? v.length : Number(s[2]); return b < 0 ? v.slice(a, v.length + b) : v.slice(a, s[2] === undefined ? v.length : a + b); }
      k = m[2].indexOf("=");
      if (k < 1) { return v; }
      a = m[2].slice(0, k); b = m[2].slice(k + 1);
      if (a.charAt(0) === "*") { s = v.toLowerCase().indexOf(a.slice(1).toLowerCase()); return s === -1 ? v : b + v.slice(s + a.length - 1); }
      return v.replace(new RegExp(a.replace(/[.*+?^${}()|[\]\\]/g, "\\$&"), "gi"), function () { return b; });
    },
    mods: function (value, mods) {   // %~n1 and %%~nxf: parts of a file name
      var v = unquote(value), f, out = "", base, dot, n;
      if (!mods) { return v; }
      f = this.real(v) || this.full(v); base = f.slice(f.lastIndexOf("\\") + 1); dot = base.lastIndexOf("."); n = this.node(v);
      mods = mods.toLowerCase();
      if (mods.indexOf("z") !== -1) { out = n && !n.d ? String(sizeOf(n)) : n ? "0" : ""; }
      if (mods.indexOf("t") !== -1) { out = n ? ukDate(n.m) + " " + ukTime(n.m) : ""; }
      if (mods.indexOf("f") !== -1) { return out + (out ? " " : "") + f; }
      if (mods.indexOf("d") !== -1) { out += f.slice(0, 2); }
      if (mods.indexOf("p") !== -1) { out += f.slice(2, f.lastIndexOf("\\") + 1); }
      if (mods.indexOf("n") !== -1) { out += dot === -1 ? base : base.slice(0, dot); }
      if (mods.indexOf("x") !== -1) { out += dot === -1 ? "" : base.slice(dot); }
      return out;
    },
    percent: function (src) {   // reads %name%, and in a batch file %1 and %%
      var out = "", i = 0, m, v, b = this.batch, rest;
      while (i < src.length) {
        if (src[i] !== "%") { out += src[i++]; continue; }
        rest = src.slice(i);
        if (b) {
          if (rest[1] === "%") { out += "%"; i += 2; continue; }
          if (rest[1] === "*") { out += b.rest; i += 2; continue; }
          m = /^%~([fdpnxszta]*)([0-9])/i.exec(rest) || /^%()([0-9])/.exec(rest);
          if (m) { v = b.args[Number(m[2])] || ""; out += /^%~/.test(m[0]) ? (v ? this.mods(v, m[1]) : "") : v; i += m[0].length; continue; }
        }
        m = /^%([^%\n]+)%/.exec(rest);
        v = m ? this.piece(m[1]) : undefined;
        if (v !== undefined) { out += v; i += m[0].length; } else if (m && b) { i += m[0].length; } else if (b) { i++; } else { out += "%"; i++; }
      }
      return out;
    },
    fill: function (text) {   // at the moment a command runs: FOR letters, and !name! when it is switched on
      var self = this, f = this.loop;
      if (f) { text = text.replace(/%~([fdpnxszta]*)([a-z])|%([a-z])/gi, function (all, mods, a, b) { var k = a || b; if (a && f[k] === undefined && mods) { k = mods.slice(-1) + ""; return all; } return f[k] === undefined ? all : a ? self.mods(f[k], mods) : f[k]; }); }
      if (this.delayed) { text = text.replace(/!([^!\s][^!]*)!/g, function (all, body) { var v = self.piece(body); return v === undefined ? "" : v; }); }
      return text;
    },

    /* --- Running --- */
    con: function () { var self = this; return { o: function (t) { self.show("out", t); }, e: function (t) { self.show("out", t); }, i: null }; },
    line: function* (text) {
      var tree;
      try { tree = parse(this.percent(text)); } catch (e) { this.syntax(e); return; }
      if (tree) { yield* this.exec(tree, this.con()); }
    },
    syntax: function (e) {
      if (!e || e.syntax === undefined) { throw e; }
      this.oops(this.con(), e.syntax === "newline" ? "The syntax of the command is incorrect." : e.syntax + " was unexpected at this time.", "Part of the command is missing or in the wrong place. Check the brackets, the quote marks and signs such as | and >.");
    },
    oops: function (io, message, tip) { io.e(message + "\n"); this.rc = this.err = 1; if (this.current && !this.quietErrors) { this.current.ok = false; } if (tip) { this.tip = tip; } },
    good: function () { this.rc = this.err = 0; },
    redirected: function (node, io) {   // the same io with > >> < 2> put in place, or null after an error
      var self = this, out = { o: io.o, e: io.e, i: io.i }, files = [], bad = false;
      node.redir.forEach(function (r) {
        if (bad) { return; }
        if (r.dup !== undefined) { if (r.fd === 2) { out.e = r.dup === 1 ? out.o : out.e; } else { out.o = r.dup === 2 ? out.e : out.o; } return; }
        var to = unquote(self.fill(r.to)), n, box;
        if (r.op === "<") { n = self.read(to); if (n === null) { self.oops(io, "The system cannot find the file specified.", "There is no file with this name here. Type dir /b to see the names."); bad = true; } else { out.i = n; } return; }
        if (/^nul$/i.test(to)) { box = function () {}; } else {
          n = self.node(to);
          if (self.isLocked(to) || n && (n.d || /r/.test(n.a))) { self.oops(io, "Access is denied.", n && n.d ? "This is the name of a folder. Give a file name after the > sign." : "Windows does not let you write here. Save the file in a folder of your own."); bad = true; return; }
          if (!self.node(self.up(to))) { self.oops(io, "The system cannot find the path specified.", "The folder in this path does not exist yet. Make it first with mkdir."); bad = true; return; }
          var fresh = r.op === ">" || !n, file = self.put(to, fresh ? "" : n.t);
          if (!fresh && n.s !== undefined) { file.s = n.s; }
          box = function (t) { file.t += t; };
        }
        files.push(1);
        if (r.fd === 2) { out.e = box; } else { out.o = box; }
      });
      return bad ? null : out;
    },
    exec: function* (node, io) {
      if (++this.count > LIMIT) { throw { stopped: true }; }
      if (node.redir.length) { io = this.redirected(node, io); if (!io) { return; } }
      if (node.k === "block") { for (var j = 0; j < node.list.length; j++) { yield* this.exec(node.list[j], io); } return; }
      if (node.k === "seq") {
        yield* this.exec(node.a, io);
        if (node.op === "&" || (node.op === "&&") === (this.rc === 0)) { yield* this.exec(node.b, io); }
        return;
      }
      if (node.k === "pipe") {
        var got = "";
        yield* this.exec(node.a, { o: function (t) { got += t; }, e: io.e, i: io.i });
        yield* this.exec(node.b, { o: io.o, e: io.e, i: got });
        return;
      }
      if (node.k === "if") {
        var yes = this.test(node);
        if (node.not) { yes = !yes; }
        if (yes) { yield* this.exec(node.yes, io); } else if (node.no) { yield* this.exec(node.no, io); }
        return;
      }
      if (node.k === "for") { yield* this.forLoop(node, io); return; }
      yield* this.command(this.fill(node.text).replace(/^\s+/, ""), io);
    },
    test: function (n) {
      var a = this.fill(n.a), b, x, y;
      if (n.test === "exist") { return wild(a) ? this.match(a, true).length > 0 : /\\nul$/i.test(a) ? !!this.node(a.slice(0, -4)) : !!this.node(a); }
      if (n.test === "defined") { return this.get(a) !== undefined; }
      if (n.test === "errorlevel") { return this.err >= Number(a); }
      b = this.fill(n.b);
      if (n.nocase) { a = a.toLowerCase(); b = b.toLowerCase(); }
      if (n.test === "==") { return a === b; }
      x = a; y = b;
      if (/^-?\d+$/.test(a) && /^-?\d+$/.test(b)) { x = Number(a); y = Number(b); }
      return { equ: x === y, neq: x !== y, lss: x < y, leq: x <= y, gtr: x > y, geq: x >= y }[n.test];
    },
    // The files (and folders, with dirs) that a name with * or ? stands for: [{path, node}]
    match: function (mask, dirs, hidden) {
      var self = this, f = unquote(mask), at = Math.max(f.lastIndexOf("\\"), f.lastIndexOf(":")), folder = at === -1 ? "" : f.slice(0, at + 1), up = this.node(folder || "."), re = maskRe(f.slice(at + 1)), root;
      if (!up || !up.d) { return []; }
      root = this.real(folder || ".").replace(/\\$/, "");
      return kids(up).filter(function (n) { return re.test(n.n) && (dirs || !n.d) && (hidden || !/h/.test(n.a)); }).map(function (n) { return { path: root + "\\" + n.n, node: n, short: folder + n.n }; }, self);
    },
    forLoop: function* (node, io) {
      var self = this, set = this.fill(node.set), outer = this.loop, list = [], k, nums, opts;
      function walk(path) { var n = self.node(path); list.push(path); kids(n).forEach(function (c) { if (c.d) { walk(path.replace(/\\$/, "") + "\\" + c.n); } }); }
      if (node.kind === "l") {
        nums = set.split(/[\s,]+/).map(Number);
        if (nums.length !== 3 || nums.some(isNaN)) { return; }
        if (!nums[1]) { throw { stopped: true }; }
        for (k = nums[0]; nums[1] > 0 ? k <= nums[2] : k >= nums[2]; k += nums[1]) { list.push(String(k)); if (list.length > LIMIT) { throw { stopped: true }; } }
        list = list.map(function (v) { return [v]; });
      } else if (node.kind === "f") {
        list = yield* this.forLines(node, set, io);
      } else {
        var items = set.match(/"[^"]*"|[^\s,;=]+/g) || [], roots = [""];
        if (node.kind === "r") { list = []; walk(this.real(node.root ? this.fill(node.root) : ".") || this.cwd()); roots = list.map(function (p) { return p.replace(/\\$/, "") + "\\"; }); list = []; }
        roots.forEach(function (root) {
          items.forEach(function (it) {
            if (!wild(it)) { list.push([root ? root + unquote(it) : it]); return; }
            self.match(root + unquote(it), node.kind === "d").forEach(function (m) { if (node.kind === "d" ? m.node.d : !m.node.d) { list.push([root ? m.path : m.short]); } });
          });
        });
      }
      for (k = 0; k < list.length; k++) {
        this.loop = Object.assign({}, outer);
        list[k].forEach(function (v, n) { self.loop[String.fromCharCode(node.v.charCodeAt(0) + n)] = v; });
        try { yield* this.exec(node.body, io); } catch (e) { this.loop = outer; throw e; }
      }
      this.loop = outer;
    },
    forLines: function* (node, set, io) {   // FOR /F: cuts each line of a file, a text or a command into pieces
      var opts = node.opts || "", get = function (re, d) { var m = re.exec(opts); return m ? m[1] : d; }, text = "", self = this, out = [];
      var delims = /delims=/i.test(opts) ? /delims=([^]*?)(?=\s+(?:tokens|skip|eol|usebackq)\b|$)/i.exec(opts)[1] : " \t", tokens = get(/tokens=([\d,*-]+)/i, "1"), skip = Number(get(/skip=(\d+)/i, "0")), eol = get(/eol=(.)/i, ";"), back = /usebackq/i.test(opts);
      var q = set.charAt(0), inner = set.slice(1, -1);
      if (back ? q === "`" : q === "'") {
        var got = "", was = this.batch;
        yield* this.exec(parse(inner), { o: function (t) { got += t; }, e: io.e, i: null });
        this.batch = was; text = got;
      } else if (back ? q === "'" : q === "\"") { text = inner; } else {
        (set.match(/"[^"]*"|\S+/g) || []).forEach(function (f) { var t = self.read(f); if (t === null) { self.oops(io, "The system cannot find the file " + unquote(f) + ".", "Check the name of the file in the brackets of FOR /F."); } else { text += t; } });
      }
      var want = [], star = false;
      tokens.split(",").forEach(function (t) { var m = /^(\d+)(?:-(\d+))?(\*)?$/.exec(t), a; if (t === "*") { star = true; } else if (m) { for (a = Number(m[1]); a <= Number(m[2] || m[1]); a++) { want.push(a); } if (m[3]) { star = true; } } });
      text.split("\n").slice(skip).forEach(function (line) {
        if (!line || line.charAt(0) === eol) { return; }
        var parts = [], i = 0, start, last = want.length ? Math.max.apply(null, want) : 0, rest = "";
        while (i < line.length) {
          while (i < line.length && delims.indexOf(line[i]) !== -1) { i++; }
          if (parts.length === last && star) { rest = line.slice(i); break; }
          start = i;
          while (i < line.length && delims.indexOf(line[i]) === -1) { i++; }
          if (i > start) { parts.push(line.slice(start, i)); }
        }
        if (!parts.length && !rest) { return; }
        var row = want.map(function (n) { return parts[n - 1] || ""; });
        if (star) { row.push(rest); }
        if (row[0] !== "" || row.length > 1) { out.push(row); }
      });
      return out;
    },

    /* --- Batch files --- */
    runBatch: function* (path, args, io, from) {   // from: a label, for CALL :label
      var was = this.batch, wasLoop = this.loop, wasDelayed = this.delayed, text = this.read(path), lines = text.split("\n"), b, end, src, tree, res = null, self = this;
      this.batch = b = { path: this.real(path), args: [was && from ? was.args[0] : args[0]].concat(args.slice(1)), rest: args.slice(1).join(" "), locals: [] };
      if (from) { b.args[0] = args[0]; }
      this.loop = null;
      function find(label) {
        for (var k = 0; k < lines.length; k++) { var m = /^\s*:\s*([^\s:+]+)/.exec(lines[k]); if (m && m[1].toLowerCase() === label.toLowerCase()) { return k + 1; } }
        return -1;
      }
      var at = from ? find(from) : 0;
      if (at === -1) { this.batch = was; this.oops(io, "The system cannot find the batch label specified - " + from, "Add a line with :" + from + " to the batch file."); return; }
      try {
        while (at < lines.length) {
          end = at + 1; src = lines[at];
          while (end < lines.length && (openBrackets(src) > 0 || /(^|[^^])(\^\^)*\^$/.test(src))) { src += "\n" + lines[end++]; }
          at = end;
          if (!src.trim() || /^\s*:/.test(src)) { if (++this.count > LIMIT) { throw { stopped: true }; } continue; }
          try { tree = parse(this.percent(src)); } catch (e) { this.syntax(e); break; }
          if (!tree) { continue; }
          if (this.echo && !tree.quiet) { io.o("\n" + this.prompt() + src.trim() + "\n"); }
          try { yield* this.exec(tree, io); } catch (e) {
            if (e && e.goto !== undefined) {
              if (/^:?eof$/i.test(e.goto)) { break; }
              at = find(e.goto);
              if (at === -1) { this.oops(io, "The system cannot find the batch label specified - " + e.goto, "goto " + e.goto + " needs a line that says :" + e.goto + " in the same file."); break; }
            } else { throw e; }
          }
        }
      } catch (e) {
        if (!e || e.exit === undefined || e.window) { throw e; }
        if (e.exit !== null) { this.err = this.rc = e.exit; } else { this.rc = this.err; }
      }
      if (b.locals.length) { this.vars = b.locals[0].vars; }
      this.batch = was; this.loop = wasLoop; this.delayed = wasDelayed;
      if (!was) { this.echo = true; }
      return res || self.err;
    },

    /* --- One command --- */
    command: function* (text, io) {
      var m, name, rest, path;
      text = text.replace(/\s+$/, function (s) { return /^(echo|set\s+\/p)/i.test(text) ? s : ""; });
      if (!text.trim()) { return; }
      if (/^[a-z]:$/i.test(text.trim())) {
        m = text.trim().toUpperCase();
        if (!this.drives[m]) { this.oops(io, "The system cannot find the drive specified.", "This PC has the drives C: and D:."); return; }
        this.drive = m; this.good(); return;
      }
      m = /^("[^"]+"|[^\s"\/,;=&|<>]+)([^]*)$/.exec(text);
      if (!m) { this.oops(io, "The syntax of the command is incorrect.", "Start with the name of a command."); return; }
      var inside = /^(cd|chdir|md|mkdir|rd|rmdir|dir|copy|del|erase|type|echo|move|ren|rename|cls|call)(?=[.\\:(+\[\]]|$)/i.exec(m[1]);
      if (inside && !this.node(m[1])) { name = inside[1].toLowerCase(); rest = text.slice(inside[1].length); } else { name = unquote(m[1]).toLowerCase(); rest = m[2]; }
      name = name.replace(/^c:\\windows\\system32\\/, "");
      var plain = name.replace(/\.exe$/, "");
      plain = ALIAS[plain] || plain;
      if (Object.prototype.hasOwnProperty.call(COMMANDS, plain) && !/^\.?\\/.test(name)) {
        if (/(^|\s)\/\?(\s|$)/.test(rest) && plain !== "echo" || /^\s*\/\?\s*$/.test(rest)) { io.o(helpText(plain)); this.good(); return; }
        yield* COMMANDS[plain].call(this, rest, io, plain);
        return;
      }
      path = this.program(name);
      if (!path) {
        var near1 = near(plain, Object.keys(COMMANDS).concat(Object.keys(ALIAS)));
        this.oops(io, "'" + unquote(m[1]) + "' is not recognized as an internal or external command,\noperable program or batch file.",
          /^(ls|cat|pwd|clear|rm|cp|mv|man|touch|grep)$/.test(plain) ? "That is a Linux and Mac command. The Command Prompt uses " + { ls: "dir", cat: "type", pwd: "cd", clear: "cls", rm: "del", cp: "copy", mv: "move", man: "help", touch: "echo with >", grep: "findstr" }[plain] + "." :
          /^c:|^[a-z]:\\|\\/.test(name) ? "This is a path, not a command. To go to a folder, start with cd." : near1 ? "Windows does not know this word. Did you mean " + near1 + "?" : "The first word must be a command or a program. Check the spelling, and put a space after it.");
        this.rc = this.err = 9009;
        return;
      }
      if (/\.(bat|cmd)$/i.test(path)) {
        var args = [m[1]].concat(rest.match(/(?:"[^"]*"|[^\s,;="])+/g) || []), parent = this.batch;
        yield* this.runBatch(path, args, io);
        if (parent && !this.calling) { throw { exit: null }; }   // without CALL, the first file does not go on
        return;
      }
      if (/\.txt$|\.log$|\.csv$/i.test(path)) { this.edited = path; this.show("note", "Notepad opens " + this.base(path) + ".\n"); this.good(); return; }
      this.show("note", this.base(path) + " opens in its own window. (Not on this practice PC.)\n"); this.good();
    },
    program: function (name) {   // the file that runs when you type its name, with or without .bat
      var tries = [name, name + ".bat", name + ".cmd", name + ".exe"], k, n;
      for (k = 0; k < tries.length; k++) { n = this.node(tries[k]); if (n && !n.d) { return this.real(tries[k]); } }
      if (!/[\\:]/.test(name)) {
        var paths = this.get("path").split(";"), p;
        for (p = 0; p < paths.length; p++) { for (k = 0; k < tries.length; k++) { n = paths[p] && this.node(paths[p] + "\\" + tries[k]); if (n && !n.d) { return this.real(paths[p] + "\\" + tries[k]); } } }
      }
      return null;
    }
  };

  /* ---------- 5. The commands ---------- */

  var ALIAS = { chdir: "cd", md: "mkdir", rd: "rmdir", erase: "del", rename: "ren" };
  var NOFILE = "The system cannot find the file specified.", NOPATH = "The system cannot find the path specified.", WRONG = "The syntax of the command is incorrect.";
  var TIP_FILE = "There is no file with this name here. Type dir to see the names. A name with a space needs quote marks.";
  var TIP_PATH = "There is no folder with this name here. Type dir to see the names. A name with a space needs quote marks.";
  var TIP_LOCKED = "This belongs to Windows or to a program, so it is protected. Work in your own folders.";

  function* confirm(self, io, text) {   // a Y or N question
    var a;
    for (;;) { a = String(yield { kind: "line", text: text }).trim().toUpperCase().charAt(0); if (a === "Y") { return true; } if (a === "N") { return false; } }
  }
  function* mayReplace(self, io, name, state) {   // Overwrite ...? (Yes/No/All)
    var a;
    if (state.all) { return true; }
    for (;;) { a = String(yield { kind: "line", text: "Overwrite " + name + "? (Yes/No/All): " }).trim().toUpperCase().charAt(0); if (a === "A") { state.all = true; } if (a === "Y" || a === "A") { return true; } if (a === "N") { return false; } }
  }
  // Lines of the files that were named, or of what came through the pipe
  function sources(self, names, io, missing) {
    var out = [];
    if (!names.length) { return [{ name: "", text: io.i === null ? "" : io.i }]; }
    names.forEach(function (n) {
      var list = wild(n) ? self.match(n) : self.node(n) && !self.node(n).d ? [{ path: self.real(n), node: self.node(n), short: unquote(n) }] : [];
      if (!list.length) { missing(unquote(n)); }
      list.forEach(function (x) { out.push({ name: x.short, text: x.node.t, path: x.path }); });
    });
    return out;
  }
  function linesOf(text) { var l = text.split("\n"); if (l[l.length - 1] === "") { l.pop(); } return l; }

  function dirList(self, path, mask, sw, io, totals) {
    var folder = self.node(path), re = maskRe(mask || "*"), a = sw["/a"] === undefined ? null : String(sw["/a"] === true ? "" : sw["/a"]).replace(/^:/, "").toLowerCase(), order = sw["/o"] === undefined ? null : String(sw["/o"] === true ? "" : sw["/o"]).replace(/^:/, "").toLowerCase();
    var list = kids(folder).filter(function (n) {
      if (!re.test(n.n)) { return false; }
      if (a === null) { return !/[hs]/.test(n.a); }
      return (a.match(/-?[a-z]/g) || []).every(function (x) { var no = x[0] === "-", c = x.slice(-1), has = c === "d" ? !!n.d : c === "a" ? !n.d : n.a.indexOf(c) !== -1; return no ? !has : has; });
    });
    if (order !== null) {
      var keys = (order || "gn").match(/-?[a-z]/g) || ["n"];
      list.sort(function (x, y) {
        for (var k = 0; k < keys.length; k++) {
          var no = keys[k][0] === "-" ? -1 : 1, c = keys[k].slice(-1), ext = function (n) { return n.n.indexOf(".") === -1 ? "" : n.n.slice(n.n.lastIndexOf(".")).toLowerCase(); }, u, v;
          u = c === "s" ? (x.d ? 0 : sizeOf(x)) : c === "d" ? x.m : c === "e" ? ext(x) : c === "g" ? (x.d ? 0 : 1) : x.n.toLowerCase();
          v = c === "s" ? (y.d ? 0 : sizeOf(y)) : c === "d" ? y.m : c === "e" ? ext(y) : c === "g" ? (y.d ? 0 : 1) : y.n.toLowerCase();
          if (u !== v) { return u < v ? -no : no; }
        }
        return 0;
      });
    }
    var real = self.real(path).replace(/\\$/, ""), files = 0, bytes = 0, dirs = 0, out = "";
    if (sw["/b"]) { list.forEach(function (n) { totals.n++; io.o((sw["/s"] ? real + "\\" : "") + n.n + "\n"); }); } else if (list.length || !totals.deep && !mask && real.length > 2) {
      var dots = real.length > 2 && (!mask || mask === "*" || mask === "*.*") && (a === null || a === "" || a === "d") ? [{ n: ".", d: true, m: folder.m, a: "" }, { n: "..", d: true, m: folder.m, a: "" }] : [];
      list = dots.concat(list);
      out = " Directory of " + (real.length > 2 ? real : real + "\\") + "\n\n";
      if (sw["/w"]) {
        var cells = list.map(function (n) { return n.d ? "[" + n.n + "]" : n.n; }), wide = Math.max.apply(null, cells.map(function (c) { return c.length; }).concat(1)) + 2, per = Math.max(1, Math.floor(80 / wide));
        cells.forEach(function (c, k) { out += (k + 1) % per && k < cells.length - 1 ? padEnd(c, wide) : c + "\n"; });
      }
      list.forEach(function (n) {
        if (n.d) { dirs++; } else { files++; bytes += sizeOf(n); }
        if (!sw["/w"]) { out += ukDate(n.m) + "  " + ukTime(n.m) + (n.d ? "    <DIR>          " : pad(commas(sizeOf(n)), 18) + " ") + n.n + "\n"; }
      });
      totals.n += list.length; totals.files += files; totals.bytes += bytes; totals.dirs += dirs;
      io.o((totals.deep && totals.shown ? "\n" : "") + out + pad(files, 16) + " File(s) " + pad(commas(bytes), 14) + " bytes\n");
      totals.shown = true;
    }
    if (sw["/s"]) { totals.deep = true; kids(folder).forEach(function (n) { if (n.d && !(a === null && /[hs]/.test(n.a))) { dirList(self, real + "\\" + n.n, mask, sw, io, totals); } }); }
  }

  function treeLines(node, lead, files, io) {
    var folders = kids(node).filter(function (n) { return n.d && !/h/.test(n.a); }), list = files ? kids(node).filter(function (n) { return !n.d && !/h/.test(n.a); }) : [];
    list.forEach(function (n) { io.o(lead + (folders.length ? "│   " : "    ") + n.n + "\n"); });
    if (list.length) { io.o((lead + (folders.length ? "│   " : "    ")).replace(/\s+$/, "") + "\n"); }
    folders.forEach(function (n, k) {
      var last = k === folders.length - 1;
      io.o(lead + (last ? "└───" : "├───") + n.n + "\n");
      treeLines(n, lead + (last ? "    " : "│   "), files, io);
    });
  }

  // Copies a folder's contents. each(path, node, target) decides about every file. Used by xcopy and robocopy
  function copyTree(self, from, to, opts, seen) {
    var src = self.node(from), names = opts.masks.map(maskRe), dest = self.node(to);
    var files = kids(src).filter(function (n) { return !n.d && (opts.hidden || !/h/.test(n.a)) && names.some(function (r) { return r.test(n.n); }) && !(opts.not || []).some(function (x) { return maskRe(x).test(n.n); }); });
    seen.dir(from, to, files, !dest);
    files.forEach(function (n) {
      var target = to.replace(/\\$/, "") + "\\" + n.n, old = self.node(target), same = old && old.m === n.m && sizeOf(old) === sizeOf(n);
      if (seen.file(from.replace(/\\$/, "") + "\\" + n.n, n, target, old, same) && !opts.dry) { var c = self.put(target, "", n.m); c.t = n.t; c.a = n.a; if (n.s !== undefined) { c.s = n.s; } else { delete c.s; } }
    });
    if (opts.deep) {
      kids(src).forEach(function (n) {
        if (!n.d || (opts.notDirs || []).some(function (x) { return maskRe(x).test(n.n); }) || !opts.empty && !hasFiles(n)) { return; }
        var t = to.replace(/\\$/, "") + "\\" + n.n, isNew = !self.node(t);
        copyTree(self, from.replace(/\\$/, "") + "\\" + n.n, t, opts, seen);
        if (!opts.dry && !self.node(t)) { self.put(t + "\\", ""); }
        if (isNew) { seen.made(t); }
      });
    }
  }
  function hasFiles(n) { return kids(n).some(function (k) { return !k.d || hasFiles(k); }); }

  // The small language of findstr, as a JavaScript pattern
  function findstrRe(t, literal) {
    if (literal) { return t.replace(/\\(["\\])/g, "$1").replace(/[.*+?^${}()|[\]\\]/g, "\\$&"); }
    return t.replace(/\\<|\\>|\\.|\[[^\]]*\]|[+?{}()|\/]/g, function (x) { return x === "\\<" ? "\\b(?=\\w)" : x === "\\>" ? "\\b(?!\\w)" : x[0] === "\\" ? "\\" + x[1].replace(/[a-z0-9]/i, function (c) { return "x" + c.charCodeAt(0).toString(16); }) : x[0] === "[" ? x : "\\" + x; });
  }

  // set /a: whole numbers with + - * / % and brackets
  function sum(self, text) {
    var i = 0, src = text.replace(/"/g, "");
    function skip() { while (/\s/.test(src[i] || "")) { i++; } }
    function atom() {
      var m, v;
      skip();
      if (src[i] === "(") { i++; v = add(); skip(); if (src[i] !== ")") { throw { sum: "Unbalanced parenthesis." }; } i++; return v; }
      if (src[i] === "-") { i++; return -atom(); }
      if (src[i] === "+") { i++; return atom(); }
      m = /^(0x[0-9a-f]+|\d+)/i.exec(src.slice(i));
      if (m) { i += m[0].length; if (/^[a-z_]/i.test(src[i] || "")) { throw { sum: "Invalid number.  Numeric constants are either decimal (17),\nhexadecimal (0x11), or octal (021)." }; } return /^0\d/.test(m[0]) ? (/[89]/.test(m[0]) ? (function () { throw { sum: "Invalid number.  Numeric constants are either decimal (17),\nhexadecimal (0x11), or octal (021)." }; }()) : parseInt(m[0], 8)) : Number(m[0]); }
      m = /^[a-z_][\w]*/i.exec(src.slice(i));
      if (m) { i += m[0].length; v = parseInt(self.get(m[0]), 10); return isNaN(v) ? 0 : v; }
      throw { sum: src[i] ? "Missing operator." : "Missing operand." };
    }
    function times() { var v = atom(), op, w; for (;;) { skip(); op = src[i]; if (op !== "*" && op !== "/" && op !== "%" || src[i + 1] === "=") { return v; } i++; w = atom(); if (op !== "*" && !w) { throw { sum: "Divide by zero error." }; } v = op === "*" ? v * w : op === "/" ? Math.trunc(v / w) : v % w; } }
    function add() { var v = times(), op; for (;;) { skip(); op = src[i]; if (op !== "+" && op !== "-" || src[i + 1] === "=") { return v; } i++; v = op === "+" ? v + times() : v - times(); } }
    function assign() {
      var m, v, old;
      skip();
      m = /^([a-z_]\w*)\s*([-+*\/%])?=/i.exec(src.slice(i));
      if (!m) { return add(); }
      i += m[0].length; v = assign(); old = parseInt(self.get(m[1]), 10) || 0;
      if (m[2]) { v = m[2] === "+" ? old + v : m[2] === "-" ? old - v : m[2] === "*" ? old * v : m[2] === "/" ? Math.trunc(old / v) : old % v; }
      self.set(m[1], String(v | 0)); return v | 0;
    }
    var out;
    do { out = assign(); skip(); } while (src[i] === "," && ++i);
    if (i < src.length) { throw { sum: "Missing operator." }; }
    return out | 0;
  }

  function hostOf(self, name, ask) {   // ask: straight to the DNS server (nslookup), not to the addresses the PC has saved
      // {ip, ms} or null
    var n = name.toLowerCase();
    if (n === "localhost" || n === "comet-pc") { return { ip: "127.0.0.1", ms: 0, name: name }; }
    if (/^\d+\.\d+\.\d+\.\d+$/.test(n)) { return { ip: n, ms: LOCAL[n] !== undefined ? LOCAL[n] : null, name: "" }; }
    if (self.net !== "ok" && !(ask && self.net === "nodns") || !HOSTS[n]) { return null; }
    return { ip: HOSTS[n][0], ms: HOSTS[n][1], name: n };
  }
  function outside(self, ip) { var k; for (k in HOSTS) { if (HOSTS[k][0] === ip) { return HOSTS[k][1]; } } return null; }

  var COMMANDS = {
    cd: function* (rest, io) {
      var t = rest.trim(), drive = false, n;
      if (/^\/d(\s|$)/i.test(t)) { drive = true; t = t.slice(2).trim(); }
      if (!t) { io.o(this.cwd() + "\n"); this.good(); return; }
      if (/^[a-z]:$/i.test(t)) { n = t.toUpperCase(); if (this.drives[n]) { io.o(this.cwds[n] + "\n"); this.good(); } else { this.oops(io, "The system cannot find the drive specified.", "This PC has the drives C: and D:."); } return; }
      n = this.node(t);
      if (!n) { this.oops(io, NOPATH, TIP_PATH); return; }
      if (!n.d) { this.oops(io, "The directory name is invalid.", "This is a file. cd only goes into folders. To read a file, use type."); return; }
      var p = this.real(t);
      this.cwds[p.slice(0, 2)] = p;
      if (p.slice(0, 2) !== this.drive) { if (drive) { this.drive = p.slice(0, 2); } else { this.tip = "You are still on drive " + this.drive + " To change the drive and the folder together, type cd /d and then the path."; } }
      this.good();
    },
    dir: function* (rest, io) {
      var s = split(rest), self = this, totals = { n: 0, files: 0, bytes: 0, dirs: 0, deep: !!s.sw["/s"] }, list = s.args.length ? s.args : ["."], bad = false;
      var known = ["/b", "/s", "/a", "/o", "/w", "/p", "/q", "/t", "/l", "/n", "/x", "/c", "/4", "/-c", "/d", "/r"], wrong = Object.keys(s.sw).filter(function (k) { return known.indexOf(k.slice(0, 2)) === -1 && k !== "/-c"; })[0];
      if (wrong) { this.oops(io, "Invalid switch - \"" + wrong.slice(1) + "\".", "dir does not know this switch. Type dir /? to see the list."); return; }
      if (s.sw["/ad"]) { s.sw["/a"] = ":d"; }
      list.forEach(function (arg) {
        var p = unquote(arg), n = self.node(p), folder = p, mask = "";
        if (bad) { return; }
        if (wild(p) || n && !n.d || !n && s.sw["/s"]) { mask = p.slice(Math.max(p.lastIndexOf("\\"), p.lastIndexOf(":")) + 1); folder = p.slice(0, p.length - mask.length) || "."; }
        if (!self.node(folder) || !self.node(folder).d) { bad = true; if (!self.drives[self.full(folder).slice(0, 2)]) { self.oops(io, NOPATH, "This PC has the drives C: and D:."); return; } if (!s.sw["/b"]) { io.o(" Volume in drive " + self.full(p)[0] + " has no label.\n Volume Serial Number is " + (self.full(p)[0] === "D" ? "77B0-2E5D" : "4C1F-9A20") + "\n\n" + (self.node(self.up(folder)) ? " Directory of " + self.real(self.up(folder)) + "\n\n" : "")); } self.oops(io, "File Not Found", TIP_PATH); return; }
        if (!s.sw["/b"]) { io.o(" Volume in drive " + self.full(p)[0] + " has no label.\n Volume Serial Number is " + (self.full(p)[0] === "D" ? "77B0-2E5D" : "4C1F-9A20") + "\n\n"); }
        dirList(self, folder, mask, s.sw, io, totals);
        if (!totals.n && (mask || s.sw["/b"] || self.real(folder).length < 4)) { bad = true; if (!s.sw["/b"]) { io.o(" Directory of " + self.real(folder) + "\n\n"); } if (mask || s.sw["/a"]) { self.oops(io, "File Not Found", "No name here fits. Check the spelling and the * signs, or try dir with no name."); } else { self.oops(io, "File Not Found", "This folder is empty."); self.tip = null; self.current.ok = true; } }
      });
      if (bad) { return; }
      if (!s.sw["/b"]) { if (s.sw["/s"]) { io.o("\n     Total Files Listed:\n" + pad(totals.files, 16) + " File(s) " + pad(commas(totals.bytes), 14) + " bytes\n"); } io.o(pad(totals.dirs, 16) + " Dir(s) " + pad("212,600,832,000", 16) + " bytes free\n"); }
      this.good();
    },
    tree: function* (rest, io) {
      var s = split(rest), p = s.args[0], n = this.node(p || ".");
      if (!n || !n.d) { io.o("Folder PATH listing\nVolume serial number is 4C1F-9A20\n" + this.full(p).toUpperCase() + "\n"); this.oops(io, "Invalid path - " + this.full(p).slice(2).toUpperCase(), TIP_PATH); return; }
      io.o("Folder PATH listing\nVolume serial number is " + (this.full(p || ".")[0] === "D" ? "77B0-2E5D" : "4C1F-9A20") + "\n" + (p ? this.full(p).toUpperCase() : this.drive + ".") + "\n");
      if (!kids(n).some(function (k) { return k.d; }) && !s.sw["/f"]) { io.o("No subfolders exist \n\n"); } else { treeLines(n, "", s.sw["/f"], io); }
      this.good();
    },
    mkdir: function* (rest, io) {
      var self = this, names = split(rest).args, fine = names.length > 0 && !Object.keys(split(rest).sw).length;
      if (!fine) { this.oops(io, WRONG, names.length ? "Paths use \\, not /. A / starts a switch." : "mkdir needs the name of the new folder."); return; }
      names.forEach(function (p) {
        var bad = /[*?<>|]|^.[^]+:|^[^a-z]:/i.test(unquote(p)) || /^(con|nul|prn|aux|com\d|lpt\d)(\.|$)/i.test(self.base(p)), n = self.node(p);
        if (bad) { fine = false; self.oops(io, "The filename, directory name, or volume label syntax is incorrect.", "A name cannot have any of these signs: \\ / : * ? \" < > |"); return; }
        if (n) { fine = false; self.oops(io, "A subdirectory or file " + unquote(p) + " already exists.", "This name is already used here."); return; }
        if (self.isLocked(p) && self.up(p).length > 3) { fine = false; self.oops(io, "Access is denied.", TIP_LOCKED); return; }
        self.put(self.full(p) + "\\", "");
      });
      if (names.length > 1 && fine) { this.tip = "This made " + names.length + " folders. For one folder with a space in its name, use quote marks."; }
      if (fine) { this.good(); }
    },
    rmdir: function* (rest, io) {
      var s = split(rest), k, p, n;
      if (!s.args.length) { this.oops(io, WRONG, "rmdir needs the name of a folder."); return; }
      for (k = 0; k < s.args.length; k++) {
        p = s.args[k]; n = this.node(p);
        if (!n) { this.oops(io, NOFILE, TIP_PATH); return; }
        if (!n.d) { this.oops(io, "The directory name is invalid.", "This is a file. To delete a file, use del."); return; }
        if (this.isLocked(p)) { this.oops(io, "Access is denied.", TIP_LOCKED); return; }
        if ((this.cwd() + "\\").toLowerCase().indexOf(this.full(p).toLowerCase() + "\\") === 0) { this.oops(io, "The process cannot access the file because it is being used by another process.", "You are inside this folder. Go up first with cd .. and then remove it."); return; }
        if (kids(n).length && !s.sw["/s"]) { this.oops(io, "The directory is not empty.", "rmdir only removes an empty folder. Add /s to remove everything in it too. Be careful: there is no undo."); return; }
        if (s.sw["/s"] && !s.sw["/q"] && !(yield* confirm(this, io, unquote(p) + ", Are you sure (Y/N)? "))) { continue; }
        this.drop(p);
      }
      this.good();
    },
    type: function* (rest, io) {
      var names = split(rest).args, self = this, many = names.length > 1 || wild(rest), fine = true;
      if (!names.length) { this.oops(io, WRONG, "type needs the name of a file."); return; }
      if (/^nul$/i.test(names[0])) { this.good(); return; }
      names.forEach(function (p) {
        var n = self.node(p), list = wild(p) ? self.match(p) : n && !n.d ? [{ node: n, short: unquote(p) }] : [];
        if (n && n.d) { fine = false; self.oops(io, "Access is denied.", "This is a folder. type shows files. To see what is in a folder, use dir."); return; }
        if (!list.length) { fine = false; self.oops(io, NOFILE, TIP_FILE); return; }
        list.forEach(function (x) {
          if (many) { io.e("\n" + x.short + "\n\n\n"); }
          if (x.node.s !== undefined && !x.node.t) { io.o("ID3♥ ▒☺ÿû ▓Ç¶\n"); self.show("note", "This is not a text file, so type shows only odd signs.\n"); return; }
          io.o(x.node.t + (x.node.t && !/\n$/.test(x.node.t) ? "\n" : ""));
        });
      });
      if (fine) { this.good(); }
    },
    more: function* (rest, io) {
      var self = this, bad = false, src = sources(this, split(rest).args, io, function (n) { bad = true; self.oops(io, "Cannot access file " + self.full(n), TIP_FILE); }), lines, k;
      if (bad) { return; }
      lines = linesOf(src.map(function (s) { return s.text; }).join(""));
      for (k = 0; k < lines.length; k++) { io.o(lines[k] + "\n"); if ((k + 1) % 20 === 0 && k < lines.length - 1) { if ((yield { kind: "key", text: "-- More --" }).toLowerCase() === "q") { break; } } }
      this.good();
    },
    copy: function* (rest, io) {
      var s = split(rest.replace(/\s*\+\s*/g, "+")), src = s.args[0], to = s.args[1], state = { all: !!s.sw["/y"] || !!this.batch && !s.sw["/-y"] }, list, k, done = 0, dest, target, self = this;
      if (!src || s.args.length > 2) { this.oops(io, WRONG, s.args.length > 2 ? "copy got too many names. A name with a space needs quote marks." : "copy needs two names: what to copy, and where to."); return; }
      if (/^con$/i.test(src)) { this.show("note", "copy con is not on this practice PC. Use notepad or echo.\n"); return; }
      var parts = src.split("+"), join = parts.length > 1;
      list = [];
      for (k = 0; k < parts.length; k++) {
        var n = this.node(parts[k]), got = /^nul$/i.test(parts[k]) ? [{ path: "nul", short: "nul", node: { n: "nul", t: "", a: "" } }] : wild(parts[k]) ? this.match(parts[k]) : n && n.d ? this.match(unquote(parts[k]) + "\\*") : n && !/h/.test(n.a) ? [{ path: this.real(parts[k]), short: unquote(parts[k]), node: n }] : [];
        if (!got.length) { if (wild(parts[k])) { io.o(unquote(parts[k]) + "\n"); } this.oops(io, NOFILE + "\n        0 file(s) copied.", TIP_FILE); return; }
        list = list.concat(got);
      }
      dest = to === undefined ? "." : to;
      var folder = this.node(dest), isDir = folder && folder.d;
      if (/\\"?$/.test(dest) && !isDir || !this.node(this.up(dest))) { this.oops(io, NOPATH + "\n        0 file(s) copied.", "The folder you copy to does not exist yet. Make it first with mkdir."); return; }
      if (this.isLocked(isDir ? unquote(dest) + "\\x" : dest)) { this.oops(io, "Access is denied.\n        0 file(s) copied.", TIP_LOCKED); return; }
      if (join || list.length > 1 && !isDir && !wild(dest)) {   // several files into one
        if (folder && !isDir && list.every(function (x) { return x.path !== self.real(dest); }) && !(yield* mayReplace(this, io, unquote(dest), state))) { io.o("        0 file(s) copied.\n"); return; }
        var all = list.map(function (x) { return x.node.t; }).join("");
        list.forEach(function (x) { io.o(x.short + "\n"); });
        this.put(isDir ? this.full(dest) + "\\" + list[0].node.n : dest, all); io.o("        1 file(s) copied.\n"); this.good(); return;
      }
      for (k = 0; k < list.length; k++) {
        target = isDir ? this.full(dest).replace(/\\$/, "") + "\\" + list[k].node.n : wild(dest) ? this.up(dest).replace(/\\$/, "") + "\\" + newName(list[k].node.n, this.base(dest)) : this.full(dest);
        if (list.length > 1 || wild(src) || this.node(src) && this.node(src).d) { io.o(list[k].short + "\n"); }
        if (target.toLowerCase() === list[k].path.toLowerCase()) { this.oops(io, "The file cannot be copied onto itself.\n        " + done + " file(s) copied.", "The copy needs another name or another folder."); return; }
        if (this.node(target) && !(yield* mayReplace(this, io, isDir ? unquote(dest).replace(/\\$/, "") + "\\" + list[k].node.n : unquote(dest), state))) { continue; }
        if (this.node(target) && /r/.test(this.node(target).a)) { this.oops(io, "Access is denied.", "The old file is read-only. Remove that with attrib -r."); continue; }
        var c = this.put(target, list[k].node.t, list[k].node.m || this.now());
        if (list[k].node.s !== undefined) { c.s = list[k].node.s; }
        done++;
      }
      io.o(pad(done, 9) + " file(s) copied.\n"); this.good();
    },
    move: function* (rest, io) {
      var s = split(rest), src = s.args[0], to = s.args[1] === undefined ? "." : s.args[1], n, list, folder, k, target, state = { all: !!s.sw["/y"] || !!this.batch && !s.sw["/-y"] }, done = 0, dirs = 0;
      if (!src || s.args.length > 2) { this.oops(io, WRONG, src ? "move got too many names. A name with a space needs quote marks." : "move needs two names: what to move, and where to."); return; }
      n = this.node(src); list = wild(src) ? this.match(src) : n ? [{ path: this.real(src), node: n }] : [];
      if (!list.length) { this.oops(io, NOFILE, TIP_FILE); return; }
      folder = this.node(to);
      if (!folder && (/\\"?$/.test(to) || !this.node(this.up(to))) ) { this.oops(io, NOPATH + "\n        0 file(s) moved.", "The folder you move to does not exist yet. Make it first with mkdir."); return; }
      if (list.length > 1 && !(folder && folder.d)) { this.oops(io, "Cannot move multiple files to a single file.", "The last name must be a folder that is already there. Make it first with mkdir."); return; }
      if (this.isLocked(list[0].path) || this.isLocked(folder && folder.d ? unquote(to) + "\\x" : to)) { this.oops(io, "Access is denied.\n        0 file(s) moved.", TIP_LOCKED); return; }
      for (k = 0; k < list.length; k++) {
        n = list[k].node; target = folder && folder.d ? this.full(to).replace(/\\$/, "") + "\\" + n.n : this.full(to);
        if (n.d && (target + "\\").toLowerCase().indexOf(list[k].path.toLowerCase() + "\\") === 0 || n.d && (this.cwd() + "\\").toLowerCase().indexOf(list[k].path.toLowerCase() + "\\") === 0) { this.oops(io, "The process cannot access the file because it is being used by another process.", "You are inside this folder, or you try to move it into itself."); return; }
        if (n.d && target.slice(0, 2).toUpperCase() !== list[k].path.slice(0, 2).toUpperCase()) { this.oops(io, "Access is denied.", "move cannot take a whole folder to another drive. Copy it with robocopy, check the copy, and then remove the old one."); return; }
        if (list.length > 1 || wild(src)) { io.o(list[k].path + "\n"); }
        if (this.node(target) && target.toLowerCase() !== list[k].path.toLowerCase()) {
          if (this.node(target).d) { this.oops(io, "Access is denied.", "There is already a folder with this name there."); return; }
          if (!(yield* mayReplace(this, io, target, state))) { continue; }
        }
        this.drop(list[k].path);
        var keep = copyNode(n), up = this.node(this.up(target)); keep.n = this.base(target); up.c[keep.n.toLowerCase()] = keep;
        if (n.d) { dirs++; } else { done++; }
      }
      io.o(dirs ? pad(dirs, 9) + " dir(s) moved.\n" : pad(done, 9) + " file(s) moved.\n"); this.good();
    },
    ren: function* (rest, io) {
      var s = split(rest), src = s.args[0], to = s.args[1], list, n, k, name, up;
      if (!src || !to || s.args.length > 2) { this.oops(io, WRONG, s.args.length > 2 ? "ren got too many names. A name with a space needs quote marks." : "ren needs two names: the old one, then the new one."); return; }
      if (/[\\:]/.test(unquote(to))) { this.oops(io, WRONG, "The new name is only a name, not a path. To put a file in another folder, use move."); return; }
      n = this.node(src); list = wild(src) ? this.match(src) : n ? [{ path: this.real(src), node: n }] : [];
      if (!list.length) { this.oops(io, NOFILE, TIP_FILE); return; }
      for (k = 0; k < list.length; k++) {
        n = list[k].node; name = wild(to) || wild(src) ? newName(n.n, unquote(to)) : unquote(to); up = this.node(this.up(list[k].path));
        if (this.isLocked(list[k].path)) { this.oops(io, "Access is denied.", TIP_LOCKED); return; }
        if (up.c[name.toLowerCase()] && up.c[name.toLowerCase()] !== n) { this.oops(io, "A duplicate file name exists, or the file\ncannot be found.", "Another file here already has the new name."); return; }
        if (n.d && this.cwd().toLowerCase().indexOf(list[k].path.toLowerCase()) === 0) { this.oops(io, "The process cannot access the file because it is being used by another process.", "You are inside this folder. Go up first with cd .."); return; }
        delete up.c[n.n.toLowerCase()]; n.n = name; up.c[name.toLowerCase()] = n;
      }
      this.good();
    },
    del: function* (rest, io) {
      var s = split(rest), k, j, p, n, list, self = this, all;
      if (!s.args.length) { this.oops(io, WRONG, "del needs the name of a file."); return; }
      function deep(folder, mask, out) { var root = self.real(folder).replace(/\\$/, ""); self.match(root + "\\" + mask).forEach(function (x) { out.push(x); }); kids(self.node(folder)).forEach(function (c) { if (c.d) { deep(root + "\\" + c.n, mask, out); } }); return out; }
      for (k = 0; k < s.args.length; k++) {
        p = unquote(s.args[k]); n = this.node(p); all = n && n.d || /^\*(\.\*)?$/.test(p.slice(p.lastIndexOf("\\") + 1));
        if (n && n.d) { p = p.replace(/\\$/, "") + "\\*"; }
        list = s.sw["/s"] ? deep(p.lastIndexOf("\\") === -1 ? "." : p.slice(0, p.lastIndexOf("\\") + 1), p.slice(p.lastIndexOf("\\") + 1), []) : wild(p) ? this.match(p) : n && !/h/.test(n.a) ? [{ path: this.real(p), node: n }] : [];
        if (s.sw["/ah"] || s.sw["/a"]) { list = wild(p) ? this.match(p, false, true) : n ? [{ path: this.real(p), node: n }] : []; }
        if (!list.length) { this.oops(io, "Could Not Find " + this.full(p), n && !n.d ? "This file is hidden. Show it first with attrib -h." : "There is nothing with this name to delete. Type dir to see the names."); continue; }
        if (this.isLocked(list[0].path)) { this.oops(io, this.real(list[0].path) + "\nAccess is denied.", TIP_LOCKED); continue; }
        if (all && !s.sw["/q"] && !(yield* confirm(this, io, this.full(p) + ", Are you sure (Y/N)? "))) { continue; }
        for (j = 0; j < list.length; j++) {
          if (s.sw["/p"] && !(yield* confirm(this, io, list[j].path + ", Delete (Y/N)? "))) { continue; }
          if (/r/.test(list[j].node.a) && !s.sw["/f"]) { this.oops(io, list[j].path + "\nAccess is denied.", "This file is read-only. Remove that with attrib -r, or add /f."); continue; }
          this.drop(list[j].path);
          if (s.sw["/s"]) { io.o("Deleted file - " + list[j].path + "\n"); }
        }
        this.rc = 0;
      }
    },
    echo: function* (rest, io) {
      var t = rest.trim();
      if (/^on$/i.test(t)) { this.echo = true; return; }
      if (/^off$/i.test(t)) { this.echo = false; if (!this.batch) { this.echo = true; this.show("note", "echo off is for batch files. The practice PC keeps the prompt on.\n"); } return; }
      if (!rest.replace(/\s/g, "")) { io.o("ECHO is " + (this.echo ? "on" : "off") + ".\n"); return; }
      io.o(rest.slice(1) + "\n"); this.rc = 0;
    },
    cls: function* () { this.screen = []; if (this.onClear) { this.onClear(); } },
    ver: function* (rest, io) { io.o("\nMicrosoft Windows [Version 10.0.26200.7462]\n"); this.good(); },
    vol: function* (rest, io) { var d = (rest.trim() || this.drive).toUpperCase(); io.o(" Volume in drive " + d[0] + " has no label.\n Volume Serial Number is " + (d[0] === "D" ? "77B0-2E5D" : "4C1F-9A20") + "\n"); this.good(); },
    date: function* (rest, io) { io.o((/\/t/i.test(rest) ? "" : "The current date is: ") + ukDate(this.now()) + "\n"); if (!/\/t/i.test(rest)) { yield { kind: "line", text: "Enter the new date: (dd-mm-yy) " }; } this.good(); },
    time: function* (rest, io) { io.o(/\/t/i.test(rest) ? ukTime(this.now()) + "\n" : "The current time is: " + this.get("time") + "\n"); if (!/\/t/i.test(rest)) { yield { kind: "line", text: "Enter the new time: " }; } this.good(); },
    hostname: function* (rest, io) { io.o("Comet-PC\n"); this.good(); },
    whoami: function* (rest, io) { io.o("comet-pc\\sam\n"); this.good(); },
    title: function* () { this.rc = 0; },
    color: function* (rest) { var t = rest.trim().toUpperCase(); if (/^[0-9A-F]{1,2}$/.test(t) && t[0] !== t[1]) { this.colour = t.length === 1 ? "0" + t : t; } else { this.colour = ""; } this.rc = 0; },
    prompt: function* (rest) { this.promptMask = rest.trim() || "$P$G"; this.good(); },
    path: function* (rest, io) { var t = rest.trim(); if (t) { this.set("Path", t.replace(/^=/, "")); } else { io.o("PATH=" + this.get("path") + "\n"); } this.good(); },
    rem: function* () { /* a note for people */ },
    pause: function* () { yield { kind: "key", text: "Press any key to continue . . . " }; },
    timeout: function* (rest, io) {
      var s = split(rest), secs = parseInt(s.args[0] !== undefined ? s.args[0] : String(s.sw["/t"]).replace(/^:/, ""), 10);
      if (isNaN(secs)) { this.oops(io, "ERROR: Invalid syntax. Default option is not allowed more than '1' time(s).\nType \"TIMEOUT /?\" for usage.", "timeout needs a number of seconds, such as timeout /t 5."); return; }
      if (io.o === undefined) { return; }
      yield { kind: "wait", secs: secs, text: "\nWaiting for " + secs + " seconds, press " + (s.sw["/nobreak"] ? "CTRL+C to quit ..." : "a key to continue ...") };
      this.good();
    },
    choice: function* (rest, io) {
      var c = /\/c[\s:]+(\S+)/i.exec(rest), msg = /\/m[\s:]+("[^"]*"|\S+)/i.exec(rest), cs = /\/cs\b/i.test(rest), keys = c ? unquote(c[1]) : "YN", a, k, d = /\/d[\s:]+(\S)/i.exec(rest), t = /\/t[\s:]+(\d+)/i.exec(rest);
      if (!cs) { keys = keys.toUpperCase(); }
      if (keys.split("").some(function (x, i) { return keys.indexOf(x) !== i; })) { this.oops(io, "ERROR: Duplicate choices are not allowed. (" + keys + ")", "Every key after /c can be there only once."); this.err = this.rc = 255; return; }
      if (t && !d) { this.oops(io, "ERROR: Invalid syntax. Specify valid default choice with the /D option.", "/t needs /d with the key that is pressed when the time is over."); this.err = this.rc = 255; return; }
      a = yield { kind: "key", keys: keys, cs: cs, text: (msg ? unquote(msg[1]) : "") + (/\/n\b/i.test(rest.replace(/"[^"]*"/g, "")) ? "" : (msg ? " " : "") + "[" + keys.split("").join(",") + "]?") };
      k = keys.indexOf(cs ? a : a.toUpperCase()) + 1; this.err = k; this.rc = k;
    },
    set: function* (rest, io) {
      var t = rest.trim(), m, v, self = this, list;
      if (/^\/a\b/i.test(t)) {
        try { v = sum(this, t.slice(2)); if (!this.batch) { io.o(v + "\n"); } this.rc = 0; } catch (e) { if (!e || !e.sum) { throw e; } this.oops(io, e.sum, "set /a works only with whole numbers, variables and + - * / signs."); }
        return;
      }
      if (/^\/p\b/i.test(t)) {
        t = rest.replace(/^\s*\/p\s*/i, ""); m = /^"([^=]+)=([^]*)"\s*$/.exec(t) || /^([^=]+)=([^]*)$/.exec(t);
        if (!m) { this.oops(io, WRONG, "Write the name, then =, then the question: set /p name=What is your name? "); return; }
        v = io.i !== null ? linesOf(io.i)[0] || "" : yield { kind: "line", text: unquote(m[2]) };
        if (v !== "") { this.set(m[1], v); this.rc = 0; } else { this.rc = this.err = 1; }
        return;
      }
      m = /^"([^=]+)=([^]*)"[^"]*$/.exec(t) || /^([^="]+)=([^]*)$/.exec(rest.replace(/^\s+/, ""));
      if (m) { this.set(m[1], m[2]); if (/\s$/.test(m[1])) { this.tip = "There is a space before the = sign, so the space is now part of the name. Write it without spaces: set name=value."; } this.rc = 0; return; }
      t = unquote(t).toLowerCase();
      list = Object.keys(this.vars).filter(function (k) { return k.indexOf(t) === 0; }).sort();
      if (!list.length) { this.oops(io, "Environment variable " + unquote(rest.trim()) + " not defined", "No variable has this name yet. Make it with set name=value."); return; }
      list.forEach(function (k) { io.o(self.vars[k].n + "=" + self.vars[k].v + "\n"); }); this.rc = 0;
    },
    setlocal: function* (rest) { if (this.batch) { this.batch.locals.push({ vars: Object.assign({}, this.vars), delayed: this.delayed }); if (/enabledelayedexpansion/i.test(rest)) { this.delayed = true; } } },
    endlocal: function* () { var l = this.batch && this.batch.locals.pop(); if (l) { this.vars = l.vars; this.delayed = l.delayed; } },
    goto: function* (rest) { if (this.batch) { throw { goto: rest.trim().replace(/^:(?!eof)/i, "").split(/\s/)[0] }; } this.show("note", "goto works only inside a batch file.\n"); },
    call: function* (rest, io) {
      var t = rest.trim(), m = /^:(\S+)\s*(.*)$/.exec(t), was = this.calling;
      if (m) { if (this.batch) { yield* this.runBatch(this.batch.path, [":" + m[1]].concat(m[2].match(/(?:"[^"]*"|[^\s,;="])+/g) || []), io, m[1]); } else { this.oops(io, "Invalid attempt to call batch label outside of batch script.", "call :label works only inside a batch file."); } return; }
      this.calling = true;
      try { yield* this.command(this.batch ? this.percent(t) : t, io); } finally { this.calling = was; }
    },
    shift: function* () { if (this.batch) { this.batch.args.shift(); } },
    exit: function* (rest) {
      var m = /^\s*(\/b)?\s*(-?\d+)?/i.exec(rest), n = m[2] === undefined ? null : Number(m[2]);
      if (this.batch && m[1]) { throw { exit: n }; }
      if (!this.batch && m[1]) { return; }
      this.show("note", "On a real PC, the window closes now. The practice PC keeps it open.\n"); throw { exit: 0, window: true };
    },
    attrib: function* (rest, io) {
      var flags = [], names = [], self = this, fine = true, deep = false;
      words(rest).forEach(function (w) { if (/^[+-][rhsai]$/i.test(w)) { flags.push(w.toLowerCase()); } else if (/^\/s$/i.test(w)) { deep = true; } else if (!/^\/d$/i.test(w)) { names.push(w); } });
      if (!names.length) { names = ["*"]; }
      function each(p) {
        var n = self.node(p), list = wild(p) ? self.match(p, false, true) : n ? [{ path: self.real(p), node: n }] : [], at;
        if (!list.length && !deep) { fine = false; self.oops(io, "File not found - " + unquote(p), TIP_FILE); }
        list.forEach(function (x) {
          if (!flags.length) { io.o((x.node.d ? " " : "A") + "  " + (/s/.test(x.node.a) ? "S" : " ") + (/h/.test(x.node.a) ? "H" : " ") + (/r/.test(x.node.a) ? "R" : " ") + "               " + x.path + "\n"); return; }
          if (self.isLocked(x.path)) { fine = false; self.oops(io, "Access denied - " + x.path, TIP_LOCKED); return; }
          flags.forEach(function (f) { x.node.a = x.node.a.replace(f[1], "") + (f[0] === "+" && f[1] !== "a" ? f[1] : ""); });
        });
        if (deep) { p = unquote(p); at = p.lastIndexOf("\\") + 1; kids(self.node(p.slice(0, at) || ".")).forEach(function (c) { if (c.d) { each(p.slice(0, at) + c.n + "\\" + p.slice(at)); } }); }
      }
      names.forEach(each);
      if (fine) { this.good(); }
    },
    xcopy: function* (rest, io) {
      var s = split(rest), src = s.args[0], to = s.args[1] || ".", n = src && this.node(src), self = this, done = 0, mask = ["*"], from = src, a, toDir;
      if (!src || s.args.length > 2) { this.oops(io, "Invalid number of parameters\n0 File(s) copied", "xcopy needs two names: the folder to copy, and where to."); return; }
      if (wild(src) || n && !n.d) { mask = [this.base(src)]; from = this.up(src); } else if (!n) { this.oops(io, "File not found - " + this.base(src) + "\n0 File(s) copied", TIP_FILE); return; }
      toDir = this.node(to);
      if (!toDir && !s.sw["/i"] && !/\\"?$/.test(to)) {
        a = yield { kind: "key", keys: "FD", text: "Does " + this.full(to) + " specify a file name\nor directory name on the target\n(F = file, D = directory)?" };
        if (a.toUpperCase() === "F" && n && !n.d) { this.put(to, n.t, n.m); if (n.s !== undefined) { this.node(to).s = n.s; } io.o(src + "\n1 File(s) copied\n"); this.good(); return; }
      }
      if (this.isLocked(this.full(to) + "\\x")) { this.oops(io, "Access denied\n0 File(s) copied", TIP_LOCKED); return; }
      if ((this.full(to) + "\\").toLowerCase().indexOf(this.full(from).toLowerCase() + "\\") === 0 && s.sw["/s"] | s.sw["/e"]) { this.oops(io, "Cannot perform a cyclic copy\n0 File(s) copied", "The new folder is inside the folder you copy. Choose a place outside it."); return; }
      var start = this.full(from), shown = unquote(from), wait = [];
      copyTree(this, start, this.full(to), { masks: mask, deep: s.sw["/s"] || s.sw["/e"], empty: s.sw["/e"], hidden: s.sw["/h"], dry: s.sw["/l"] }, {
        dir: function () {}, made: function () {},
        file: function (p, node, target, old, same) { if (s.sw["/d"] && same) { return false; } if (old && !s.sw["/y"] && !self.batch) { wait.push([p, node, target]); return false; } done++; io.o((/^[a-z]:/i.test(shown) ? p : shown.replace(/\\$/, "") + p.slice(start.length)).replace(/^\.\\/, "") + "\n"); return true; }
      });
      var state = {};
      for (var k = 0; k < wait.length; k++) { if (yield* mayReplace(this, io, wait[k][2], state)) { var c = this.put(wait[k][2], wait[k][1].t, wait[k][1].m); if (wait[k][1].s !== undefined) { c.s = wait[k][1].s; } done++; } }
      if (s.sw["/e"] && !this.node(to)) { this.put(this.full(to) + "\\", ""); }
      io.o(done + " File(s) copied\n"); this.good();
    },
    robocopy: function* (rest, io) {
      var s = split(rest), a = s.args, self = this, mir = s.sw["/mir"], o = { masks: [], not: [], notDirs: [], hidden: true, dry: s.sw["/l"], deep: s.sw["/e"] || s.sw["/s"] || mir, empty: s.sw["/e"] || mir };
      var line = "------------------------------------------------------------------------------\n", raw = words(rest), k, mode = "", n = { dt: 0, dc: 0, ds: 0, de: 0, ft: 0, fc: 0, fs: 0, fe: 0 }, moved = [], log = "", out = function (t) { log += t; };
      raw.forEach(function (w) { if (/^\/x[fd]$/i.test(w)) { mode = w.toLowerCase(); } else if (w[0] === "/") { mode = ""; } else if (mode) { (mode === "/xf" ? o.not : o.notDirs).push(unquote(w)); a.splice(a.indexOf(w), 1); } });
      if (a.length < 2) { io.o("\n" + line + "   ROBOCOPY     ::     Robust File Copy for Windows\n" + line + "\n"); this.oops(io, "ERROR : Invalid Parameter #" + (a.length + 1) + " : \"\"", "robocopy needs two folders: from, then to."); this.err = this.rc = 16; return; }
      o.masks = a.slice(2).map(unquote);
      if (!o.masks.length) { o.masks = ["*.*"]; }
      var from = this.full(a[0]), to = this.full(a[1]);
      if (!s.sw["/njh"]) { out("\n" + line + "   ROBOCOPY     ::     Robust File Copy for Windows\n" + line + "\n  Started : " + ukDate(this.now()) + " " + ukTime(this.now()) + "\n   Source : " + from.replace(/\\?$/, "\\") + "\n     Dest : " + to.replace(/\\?$/, "\\") + "\n\n    Files : " + o.masks.join(" ") + "\n\n  Options : " + (raw.filter(function (w) { return w[0] === "/"; }).join(" ").toUpperCase() || "/COPY:DAT") + "\n\n" + line + "\n"); }
      if (!this.node(from) || !this.node(from).d) { io.o(log); this.oops(io, "ERROR 2 (0x00000002) Accessing Source Directory " + from + "\\\n" + NOFILE, "The folder to copy from is not there. Check its name with dir."); this.err = this.rc = 16; return; }
      if (this.isLocked(to + "\\x")) { io.o(log); this.oops(io, "ERROR 5 (0x00000005) Creating Destination Directory " + to + "\\\nAccess is denied.", TIP_LOCKED); this.err = this.rc = 16; return; }
      copyTree(this, from, to, o, {
        dir: function (f, t, files, isNew) {
          n.dt++; n.dc += isNew ? 1 : 0; n.ds += isNew ? 0 : 1;
          if (isNew && !o.dry) { self.put(t + "\\", ""); }
          out("\t" + (isNew ? "  New Dir  " : "           ") + pad(files.length, 8) + "\t" + f.replace(/\\?$/, "\\") + "\n");
          if (!isNew && self.node(t)) {
            var there = self.node(f).c;
            kids(self.node(t)).forEach(function (x) { if (there[x.n.toLowerCase()] || x.d && !o.deep) { return; } if (x.d) { n.de++; } else { n.fe++; } out("\t  *EXTRA " + (x.d ? "Dir" : "File") + " \t" + (x.d ? "      -1" : pad(sizeOf(x), 8)) + "\t" + x.n + "\n"); if (mir && !o.dry) { self.drop(t + "\\" + x.n); } });
          }
        },
        made: function () {},
        file: function (p, node, target, old, same) { n.ft++; if (same) { n.fs++; return false; } n.fc++; moved.push(p); out("\t    " + (old ? (old.m > node.m ? "Older     " : "Newer     ") : "New File  ") + "\t" + pad(sizeOf(node), 8) + "\t" + node.n + "\n"); return true; }
      });
      if (!o.dry && (s.sw["/mov"] || s.sw["/move"])) { moved.forEach(function (p) { self.drop(p); }); if (s.sw["/move"] && o.deep) { this.drop(from); } }
      if (!s.sw["/njs"]) {
        out("\n" + line + "\n               Total    Copied   Skipped  Mismatch    FAILED    Extras\n    Dirs :" + pad(n.dt, 10) + pad(n.dc, 10) + pad(n.ds, 10) + pad(0, 10) + pad(0, 10) + pad(n.de, 10) + "\n   Files :" + pad(n.ft, 10) + pad(n.fc, 10) + pad(n.fs, 10) + pad(0, 10) + pad(0, 10) + pad(n.fe, 10) + "\n   Ended : " + ukDate(this.now()) + " " + ukTime(this.now()) + "\n");
      }
      var logTo = s.sw["/log"] || s.sw["/log+"];
      if (logTo) { k = unquote(String(logTo).replace(/^:/, "")); this.put(k, (s.sw["/log+"] ? this.read(k) || "" : "") + log); io.o("\n Log File : " + this.full(k) + "\n"); } else { io.o(log); }
      this.err = this.rc = (n.fc ? 1 : 0) + (n.fe || n.de ? 2 : 0);
    },
    find: function* (rest, io) {
      var m = /"((?:[^"]|"")*)"/.exec(rest), s, self = this, bad = false, hits = 0, piped, src;
      if (!m) { this.oops(io, "FIND: Parameter format not correct", "The text to find must be in quote marks: find \"ERROR\" monday.log"); this.err = this.rc = 2; return; }
      s = split(rest.replace(m[0], " ")); piped = !s.args.length;
      var want = m[1].replace(/""/g, "\""), low = s.sw["/i"];
      if (low) { want = want.toLowerCase(); }
      src = sources(this, s.args, io, function (n) { bad = true; self.oops(io, "File not found - " + n.toUpperCase(), TIP_FILE); });
      src.forEach(function (f) {
        var list = linesOf(f.text).map(function (t, k) { return [k + 1, t]; }).filter(function (l) { return ((low ? l[1].toLowerCase() : l[1]).indexOf(want) !== -1 && want !== "") !== !!s.sw["/v"]; });   // find "" finds nothing, as in Windows
        hits += list.length;
        if (s.sw["/c"]) { io.o(piped ? list.length + "\n" : "\n---------- " + f.name.toUpperCase() + ": " + list.length + "\n"); return; }
        if (!piped) { io.o("\n---------- " + f.name.toUpperCase() + "\n"); }
        list.forEach(function (l) { io.o((s.sw["/n"] ? "[" + l[0] + "]" : "") + l[1] + "\n"); });
      });
      if (!bad) { this.rc = this.err = hits ? 0 : 1; if (!hits && !s.sw["/i"]) { this.tip = "Nothing was found. find looks at capitals too. Add /i if they do not matter."; } }
    },
    findstr: function* (rest, io) {
      var ws = words(rest.replace(/\/c:("(?:[^"]|\\")*"|\S+)/gi, function (all) { return all; })), sw = {}, texts = [], names = [], self = this, bad = false, hits = 0, res, src, m;
      ws.forEach(function (w) { m = /^\/c:(.*)$/i.exec(w); if (m) { texts.push([unquote(m[1]), !/\/r\b/i.test(rest)]); } else if (/^\/[a-z]+$/i.test(w)) { w.slice(1).toLowerCase().split("").forEach(function (c) { sw[c] = true; }); } else if (w[0] === "/") { sw.x0 = w; } else { names.push(w); } });
      if (!texts.length) { if (!names.length) { this.oops(io, "FINDSTR: Bad command line", "findstr needs the text to find, and then a file name."); this.err = this.rc = 2; return; } unquote(names.shift()).split(/\s+/).filter(Boolean).forEach(function (t) { texts.push([t, !!sw.l]); }); }
      res = texts.map(function (t) { var b = findstrRe(t[0], t[1]); return new RegExp((sw.b || sw.x ? "^" : "") + "(?:" + b + ")" + (sw.e || sw.x ? "$" : ""), sw.i ? "i" : ""); });
      if (sw.s && names.length) {
        var all = [], walk = function (folder, lead, mask) { self.match(folder + "\\" + mask).forEach(function (x) { all.push({ name: lead + x.node.n, text: x.node.t }); }); kids(self.node(folder)).forEach(function (c) { if (c.d) { walk(folder + "\\" + c.n, lead + c.n + "\\", mask); } }); };
        names.forEach(function (p) { p = unquote(p); var at = p.lastIndexOf("\\") + 1; if (self.node(p.slice(0, at) || ".")) { walk(self.full(p.slice(0, at) || ".").replace(/\\$/, ""), p.slice(0, at), p.slice(at)); } });
        src = all;
      } else { src = sources(this, names, io, function (n) { bad = true; self.oops(io, "FINDSTR: Cannot open " + n, TIP_FILE); }); }
      var many = sw.s || names.length > 1 || names.some(wild);
      src.forEach(function (f) {
        var any = false;
        linesOf(f.text).forEach(function (t, k) {
          if (res.some(function (r) { return r.test(t); }) === !!sw.v) { return; }
          hits++;
          if (sw.m) { if (!any) { io.o(f.name + "\n"); } any = true; return; }
          io.o((many ? f.name + ":" : "") + (sw.n ? k + 1 + ":" : "") + t + "\n");
        });
      });
      if (!bad) { this.rc = this.err = hits ? 0 : 1; if (!hits && !sw.i) { this.tip = "Nothing was found. findstr looks at capitals too. Add /i if they do not matter."; } }
    },
    sort: function* (rest, io) {
      var t = rest, o = /\/o(?:utput)?[\s:]+("[^"]*"|\S+)/i.exec(t), plus = /\/\+(\d+)/.exec(t), self = this, bad = false, s, src, at, list;
      if (o) { t = t.replace(o[0], " "); }
      if (plus) { t = t.replace(plus[0], " "); }
      s = split(t); at = plus ? Number(plus[1]) - 1 : 0;
      src = sources(this, s.args, io, function () { bad = true; self.oops(io, NOFILE, TIP_FILE); });
      if (bad) { return; }
      list = linesOf(src.map(function (x) { return x.text; }).join("")).map(function (l) { return [l.slice(at).toLowerCase(), l]; }).sort(function (a, b) { return a[0] < b[0] ? -1 : a[0] > b[0] ? 1 : 0; }).map(function (l) { return l[1]; });
      if (s.sw["/r"]) { list.reverse(); }
      t = list.join("\n") + (list.length ? "\n" : "");
      if (o) { this.put(unquote(o[1]), t); } else { io.o(t); }
      this.good();
    },
    fc: function* (rest, io) {
      var a = split(rest).args, x = a[0] && this.read(a[0]), y = a[1] && this.read(a[1]), p, q, i = 0, j = 0;
      if (a.length < 2) { this.oops(io, "FC: Insufficient number of file specifications", "fc needs two file names."); return; }
      if (x === null || y === null) { this.oops(io, "FC: cannot open " + unquote(x === null ? a[0] : a[1]).toUpperCase() + " - No such file or folder", TIP_FILE); return; }
      io.o("Comparing files " + unquote(a[0]) + " and " + unquote(a[1]).toUpperCase() + "\n");
      if (x === y) { io.o("FC: no differences encountered\n\n"); this.good(); return; }
      p = linesOf(x); q = linesOf(y);
      while (i < p.length && i < q.length && p[i] === q[i]) { i++; }
      while (j < p.length - i && j < q.length - i && p[p.length - 1 - j] === q[q.length - 1 - j]) { j++; }
      function part(name, l) { return "***** " + name + "\n" + l.slice(Math.max(0, i - 1), l.length - Math.max(0, j - 1)).join("\n") + "\n"; }
      io.o(part(unquote(a[0]), p) + part(unquote(a[1]).toUpperCase(), q) + "*****\n\n"); this.rc = this.err = 1;
    },
    where: function* (rest, io) {
      var t = unquote(rest.trim()), p = this.program(t.toLowerCase()), all = wild(t) ? this.match(t) : [];
      if (p) { io.o(p + "\n"); this.good(); } else if (all.length) { all.forEach(function (x) { io.o(x.path + "\n"); }); this.good(); } else if (COMMANDS[t.toLowerCase()] && !/^(cd|dir|echo|copy|del|move|ren|mkdir|rmdir|type|set|cls|if|for|goto|call|exit|pause|rem|ver|vol|title|path|prompt|date|time|color|shift|setlocal|endlocal|pushd|popd|start)$/i.test(t)) { io.o("C:\\Windows\\System32\\" + t.toLowerCase() + ".exe\n"); this.good(); } else { this.oops(io, "INFO: Could not find files for the given pattern(s).", "Commands such as dir and cd are part of cmd.exe itself, so they have no file of their own."); }
    },
    clip: function* (rest, io) { this.clip = io.i || ""; this.show("note", "Copied. On a real PC, you can now paste it with Ctrl + V.\n"); this.good(); },
    start: function* (rest) { var a = (rest.match(/"[^"]*"|\S+/g) || []).filter(function (w) { return !/^""$/.test(w); }); this.show("note", (a.length ? unquote(a[a.length - 1]) : "A new Command Prompt") + " opens in its own window. (Not on this practice PC.)\n"); this.good(); },
    explorer: function* () { this.show("note", "File Explorer opens. (Not on this practice PC.)\n"); this.good(); },
    notepad: function* (rest, io) {
      var p = unquote(rest.trim());
      if (!p) { this.show("note", "Notepad opens an empty page. To make a file here, type notepad and a file name.\n"); this.good(); return; }
      if (!/\.[^\\.]+$/.test(p)) { p += ".txt"; }
      if (this.isLocked(p)) { this.oops(io, "Access is denied.", TIP_LOCKED); return; }
      if (!this.node(this.up(p))) { this.oops(io, NOPATH, "The folder in this path does not exist yet. Make it first with mkdir."); return; }
      if (this.node(p) && this.node(p).d) { this.oops(io, "Access is denied.", "This is a folder. Notepad opens files."); return; }
      this.edited = this.real(p) || this.full(p); this.show("note", "Notepad opens " + this.base(this.edited) + ".\n"); this.good();
    },
    pushd: function* (rest, io) { var was = this.cwd(), n = this.node(rest.trim() || "."); if (!n || !n.d) { this.oops(io, NOPATH, TIP_PATH); return; } this.dirStack.push(was); this.go(this.real(rest.trim() || ".")); this.good(); },
    popd: function* () { if (this.dirStack.length) { this.go(this.dirStack.pop()); } this.good(); },
    doskey: function* (rest, io) { if (/\/h(istory)?/i.test(rest)) { io.o(this.history.map(function (h) { return h.line; }).join("\n") + "\n"); } this.good(); },
    systeminfo: function* (rest, io) {
      io.o("\nHost Name:                     COMET-PC\nOS Name:                       Microsoft Windows 11 Education\nOS Version:                    10.0.26200 N/A Build 26200\nOS Manufacturer:               Microsoft Corporation\nRegistered Owner:              Sam\nSystem Boot Time:              " + ukDate(NOON) + ", 08:02:11\nSystem Manufacturer:           Practice Computers\nSystem Model:                  Studio One\nSystem Type:                   x64-based PC\nTotal Physical Memory:         8,058 MB\nAvailable Physical Memory:     3,214 MB\nTime Zone:                     (UTC+00:00) Dublin, Edinburgh, Lisbon, London\n"); this.good();
    },
    tasklist: function* (rest, io) {
      var m = /\/fi\s+"\s*(imagename|pid|memusage)\s+(eq|ne|gt|lt)\s+([^"]+)"/i.exec(rest), list = this.tasks.filter(function (t) {
        if (!m) { return true; }
        var v = m[1].toLowerCase() === "pid" ? t[1] : m[1].toLowerCase() === "memusage" ? t[4] : t[0].toLowerCase(), w = m[3].trim().toLowerCase(), op = m[2].toLowerCase(), same = typeof v === "number" ? v === Number(w) : /\*$/.test(w) ? v.indexOf(w.slice(0, -1)) === 0 : v === w;
        return op === "eq" ? same : op === "ne" ? !same : op === "gt" ? v > Number(w) : v < Number(w);
      });
      if (!list.length) { io.o("INFO: No tasks are running which match the specified criteria.\n"); this.good(); return; }
      io.o("\nImage Name                     PID Session Name        Session#    Mem Usage\n========================= ======== ================ =========== ============\n" + list.map(function (t) { return padEnd(t[0], 25) + " " + pad(t[1], 8) + " " + padEnd(t[2], 16) + " " + pad(t[3], 11) + " " + pad(commas(t[4]) + " K", 12) + "\n"; }).join("")); this.good();
    },
    taskkill: function* (rest, io) {
      var im = /\/im\s+("[^"]+"|\S+)/i.exec(rest), pid = /\/pid\s+(\d+)/i.exec(rest), force = /\/f\b/i.test(rest), self = this, hit;
      if (!im && !pid) { this.oops(io, "ERROR: Invalid syntax. Neither /FI nor /PID nor /IM were specified.\nType \"TASKKILL /?\" for usage.", "Say which program: /im and its name, or /pid and its number."); return; }
      hit = this.tasks.filter(function (t) { return im ? t[0].toLowerCase() === unquote(im[1]).toLowerCase() : t[1] === Number(pid[1]); });
      if (!hit.length) { this.oops(io, "ERROR: The process \"" + (im ? unquote(im[1]) : pid[1]) + "\" not found.", "No program with this name or number is running. Look at tasklist, and type the whole name with .exe."); this.err = this.rc = 128; return; }
      hit.forEach(function (t) {
        if (/^(system|system idle process|svchost\.exe)$/i.test(t[0])) { self.oops(io, "ERROR: The process \"" + t[0] + "\" with PID " + t[1] + " could not be terminated.\nReason: Access is denied.", "This is a part of Windows. Leave it running."); return; }
        if (!force && /^jingle-maker/i.test(t[0])) { self.oops(io, "ERROR: The process \"" + t[0] + "\" with PID " + t[1] + " could not be terminated.\nReason: This process can only be terminated forcefully (with /F option).", "The program does not answer. Add /f to force it to close."); return; }
        self.tasks = self.tasks.filter(function (x) { return x !== t; });
        io.o(force ? "SUCCESS: The process \"" + t[0] + "\" with PID " + t[1] + " has been terminated.\n" : "SUCCESS: Sent termination signal to the process \"" + t[0] + "\" with PID " + t[1] + ".\n"); self.good();
      });
    },
    ipconfig: function* (rest, io) {
      var all = /\/all/i.test(rest), off = this.net === "off";
      if (/\/flushdns/i.test(rest)) { if (this.net === "nodns") { this.net = "ok"; } io.o("\nWindows IP Configuration\n\nSuccessfully flushed the DNS Resolver Cache.\n"); this.good(); return; }
      if (/\/(release|renew)/i.test(rest)) { if (/renew/i.test(rest) && off) { this.net = "ok"; off = false; } }
      io.o("\nWindows IP Configuration\n\n" + (all ? "   Host Name . . . . . . . . . . . . : Comet-PC\n   Node Type . . . . . . . . . . . . : Hybrid\n   IP Routing Enabled. . . . . . . . : No\n\n" : "") + "\nWireless LAN adapter Wi-Fi:\n\n" +
        (off ? "   Media State . . . . . . . . . . . : Media disconnected\n   Connection-specific DNS Suffix  . : \n" : "   Connection-specific DNS Suffix  . : \n" + (all ? "   Physical Address. . . . . . . . . : 02-00-5E-10-00-24\n   DHCP Enabled. . . . . . . . . . . : Yes\n" : "") + "   IPv4 Address. . . . . . . . . . . : 192.168.1.24" + (all ? "(Preferred)" : "") + "\n   Subnet Mask . . . . . . . . . . . : 255.255.255.0\n   Default Gateway . . . . . . . . . : 192.168.1.1\n" + (all ? "   DHCP Server . . . . . . . . . . . : 192.168.1.1\n   DNS Servers . . . . . . . . . . . : 192.168.1.1\n" : ""))); this.good();
    },
    ping: function* (rest, io) {
      rest = rest.replace(/(^|\s)\/(?=[a-z]\b)/gi, "$1-");   // /n is the same as -n
      var c = /-n\s+(\d+)/i.exec(rest), t = rest.replace(/-[a-z0-9]+(\s+\d+(?=\s))?/gi, " ").trim().split(/\s+/)[0], n = c ? Math.min(20, Number(c[1])) : 4, h, ms, k, times = [];
      if (/-t\b/i.test(rest)) { n = 4; this.show("note", "ping -t goes on until you press Ctrl + C. The practice PC stops after 4.\n"); }
      if (!t) { io.o(helpText("ping")); this.rc = this.err = 1; return; }
      h = hostOf(this, t);
      if (!h) { this.oops(io, "Ping request could not find host " + t + ". Please check the name and try again.", this.net === "ok" ? "This name is not known. The practice internet knows www.example.com, www.example.org and music.example.net." : "The PC cannot turn this name into an address. Try an IP address, such as the router: ping 192.168.1.1"); return; }
      ms = h.ms === null ? outside(this, h.ip) : h.ms;
      if (this.net === "off" && h.ip !== "127.0.0.1") { ms = undefined; }
      io.o("\nPinging " + (h.name ? h.name + " [" + h.ip + "]" : h.ip) + " with 32 bytes of data:\n");
      for (k = 0; k < n; k++) {
        if (ms === null) { io.o("Request timed out.\n"); } else if (ms === undefined) { io.o("PING: transmit failed. General failure. \n"); } else { times.push(ms + (ms > 1 ? [0, 1, 0, 3][k % 4] : 0)); io.o("Reply from " + h.ip + ": bytes=32 time" + (ms ? "=" + times[k] : "<1") + "ms TTL=" + (ms > 9 ? 54 : ms ? 64 : 128) + "\n"); }
      }
      io.o("\nPing statistics for " + h.ip + ":\n    Packets: Sent = " + n + ", Received = " + times.length + ", Lost = " + (n - times.length) + " (" + Math.round(100 * (n - times.length) / n) + "% loss),\n");
      if (times.length) { io.o("Approximate round trip times in milli-seconds:\n    Minimum = " + Math.min.apply(null, times) + "ms, Maximum = " + Math.max.apply(null, times) + "ms, Average = " + Math.round(times.reduce(function (a, b) { return a + b; }, 0) / times.length) + "ms\n"); this.good(); } else { this.rc = this.err = 1; this.tip = "No answer came back. The address may be wrong, or that computer may be off."; }
    },
    tracert: function* (rest, io) {
      var t = rest.trim().split(/\s+/).pop(), h = t && hostOf(this, t);
      if (!h || this.net === "off") { this.oops(io, "Unable to resolve target system name " + t + ".", "This name is not known, or the network is off."); return; }
      io.o("\nTracing route to " + (h.name ? h.name + " [" + h.ip + "]" : h.ip) + "\nover a maximum of 30 hops:\n\n  1     1 ms     1 ms     2 ms  192.168.1.1\n" + (h.ms > 9 ? "  2     9 ms     8 ms     9 ms  198.51.100.1\n  3    12 ms    13 ms    12 ms  198.51.100.62\n  4  " + pad(h.ms, 4) + " ms  " + pad(h.ms + 1, 4) + " ms  " + pad(h.ms, 4) + " ms  " + h.ip + "\n" : "") + "\nTrace complete.\n"); this.good();
    },
    nslookup: function* (rest, io) {
      var t = rest.trim().split(/\s+/)[0], h = t && hostOf(this, t, true);
      io.o("Server:  router.home\nAddress:  192.168.1.1\n\n");
      if (!t) { return; }
      if (!h || !h.name) { this.oops(io, "*** router.home can't find " + t + ": Non-existent domain", "This name is not known. Check the spelling."); return; }
      io.o("Non-authoritative answer:\nName:    " + h.name + "\nAddress:  " + h.ip + "\n"); this.good();
    },
    getmac: function* (rest, io) { io.o("\nPhysical Address    Transport Name\n=================== ==========================================================\n02-00-5E-10-00-24   \\Device\\Tcpip_{4A1C0B7E-0000-4000-8000-00000000C0E7}\n"); this.good(); },
    netstat: function* (rest, io) { io.o("\nActive Connections\n\n  Proto  Local Address          Foreign Address        State\n  TCP    192.168.1.24:50412     203.0.113.10:443       ESTABLISHED\n"); this.good(); },
    sfc: function* (rest, io) { this.oops(io, "\nYou must be an administrator running a console session in order to\nuse the sfc utility.", "This command needs Run as administrator."); },
    chkdsk: function* (rest, io) { this.oops(io, "Access Denied as you do not have sufficient privileges or\nthe disk may be locked by another process.\nYou have to invoke this utility running in elevated mode\nand make sure the disk is unlocked.", "This command needs Run as administrator."); },
    shutdown: function* (rest) { this.show("note", /\/a\b/i.test(rest) ? "On a real PC, this cancels a planned shutdown.\n" : /\/[sr]\b/i.test(rest) ? "On a real PC, this turns the computer off or restarts it. The practice PC stays on.\n" : "Type shutdown /? to see what it can do.\n"); this.good(); },
    help: function* (rest, io) {
      var t = rest.trim().toLowerCase(); t = ALIAS[t] || t;
      if (t) { if (HELP[t]) { io.o(helpText(t)); this.good(); } else { this.oops(io, "This command is not supported by the help utility.  Try \"" + t + " /?\".", "Check the spelling of the command."); } return; }
      io.o("For more information on a specific command, type HELP command-name\n" + Object.keys(HELP).sort().map(function (k) { return padEnd(k.toUpperCase(), 11) + HELP[k][1] + "\n"; }).join("")); this.good();
    }
  };

  /* ---------- 6. Short help for every command: [how to type it, what it does, [switch, meaning], ...] ---------- */

  var HELP = {
    attrib: ["ATTRIB [+R | -R] [+H | -H] [file]", "Shows or changes the settings of a file.", ["+", "Turns a setting on."], ["-", "Turns a setting off."], ["R", "Read-only: the file cannot be changed."], ["H", "Hidden: dir does not show the file."]],
    call: ["CALL file [words]", "Runs another batch file, then comes back."],
    cd: ["CD [/D] [drive:][path]", "Shows the current folder, or goes to another one.", ["..", "Goes up one folder."], ["\\", "Goes to the top of the drive."], ["/D", "Changes the drive too."]],
    choice: ["CHOICE [/C keys] [/N] [/T seconds /D key] [/M text]", "Waits until you press one of the keys.", ["/C", "The keys you can press. YN if you leave it out."], ["/N", "Hides the list of keys."], ["/M", "The question to show."], ["/T", "Seconds to wait before it chooses for you."], ["/D", "The key it chooses after /T seconds."]],
    cls: ["CLS", "Clears the screen."],
    color: ["COLOR [background and text]", "Changes the colours of the window.", ["0A", "Black with bright green. The first sign is the background, the second the text."]],
    copy: ["COPY [/Y] from [to]", "Copies one or more files.", ["/Y", "Replaces old files without asking."], ["+", "Between two names: joins the files."]],
    date: ["DATE [/T]", "Shows or changes the date.", ["/T", "Only shows it."]],
    del: ["DEL [/P] [/F] [/S] [/Q] names", "Deletes one or more files.", ["/P", "Asks before each file."], ["/F", "Also deletes read-only files."], ["/S", "Also looks in every folder below."], ["/Q", "Does not ask when you use *."]],
    dir: ["DIR [drive:][path][file] [/A] [/B] [/O] [/S] [/W]", "Lists the files and folders in a folder.", ["/A", "Shows hidden files too. /A:H only hidden, /A:D only folders."], ["/B", "Only the names."], ["/O", "Sorts. /O:N by name, /O:S by size, /O:D by date. A minus turns it round."], ["/S", "Also lists every folder below."], ["/W", "Wide: many names on each line."]],
    echo: ["ECHO [ON | OFF] or ECHO text", "Shows a text, or turns the display of commands on or off."],
    exit: ["EXIT [/B] [number]", "Closes the Command Prompt.", ["/B", "Ends only the batch file."]],
    fc: ["FC file1 file2", "Compares two files and shows what is different."],
    find: ["FIND [/V] [/C] [/N] [/I] \"text\" [file]", "Shows the lines with a text in them.", ["/V", "Shows the lines without the text."], ["/C", "Only counts the lines."], ["/N", "Shows line numbers."], ["/I", "Capitals do not matter."]],
    findstr: ["FINDSTR [/I] [/N] [/S] [/V] [/M] [/C:\"text\"] text [file]", "Finds lines with one of several words, or a pattern.", ["/I", "Capitals do not matter."], ["/N", "Shows line numbers."], ["/S", "Also looks in every folder below."], ["/V", "Shows the lines without the text."], ["/M", "Only the names of the files."], ["/C:", "The whole text between the quote marks, with its spaces."]],
    for: ["FOR %letter IN (set) DO command", "Does a command for every item in a set. In a batch file, write %%letter.", ["/L", "Counts: (start, step, end)."], ["/F", "Reads a file line by line."], ["/R", "Also looks in every folder below."], ["/D", "Folders, not files."]],
    goto: ["GOTO label", "Jumps to a line that starts with : in a batch file.", [":EOF", "Jumps to the end of the file."]],
    help: ["HELP [command]", "Lists the commands, or explains one."],
    hostname: ["HOSTNAME", "Shows the name of this computer."],
    if: ["IF [NOT] EXIST file command", "Does a command only if something is true.", ["==", "IF \"%name%\"==\"Sam\" compares two texts. /I: capitals do not matter."], ["EQU NEQ", "Equal, not equal."], ["LSS LEQ", "Less than, less than or equal."], ["GTR GEQ", "Greater than, greater than or equal."], ["ELSE", "What to do if it is not true."]],
    ipconfig: ["IPCONFIG [/ALL | /FLUSHDNS]", "Shows the network addresses of this PC.", ["/ALL", "Shows every detail."], ["/FLUSHDNS", "Forgets the saved website addresses."]],
    mkdir: ["MKDIR path", "Makes a folder. MD is the short name."],
    more: ["MORE [file]", "Shows a long text one screen at a time.", ["Space", "Next page."], ["Q", "Stops."]],
    move: ["MOVE [/Y] from to", "Moves files to another folder. It can also rename a folder.", ["/Y", "Replaces old files without asking."]],
    notepad: ["NOTEPAD [file]", "Opens a text file in Notepad."],
    nslookup: ["NSLOOKUP name", "Finds the IP address of a website name."],
    path: ["PATH", "Shows the folders where Windows looks for programs."],
    pause: ["PAUSE", "Waits until you press a key."],
    ping: ["PING [-n count] name or address", "Checks if another computer answers.", ["-n", "How many times to ask. The usual number is 4."], ["-t", "Goes on until you press Ctrl + C."]],
    prompt: ["PROMPT [text]", "Changes the prompt.", ["$P$G", "The path and a > sign, as usual."]],
    rem: ["REM [note]", "A note for people. The PC does not do anything with it."],
    ren: ["REN old new", "Gives a file or a folder a new name."],
    rmdir: ["RMDIR [/S] [/Q] path", "Removes a folder. RD is the short name.", ["/S", "Also removes everything in it."], ["/Q", "Does not ask first."]],
    robocopy: ["ROBOCOPY from to [file] [/E] [/MIR] [/L]", "Copies whole folders. Good for backups.", ["/E", "All the folders inside too, even empty ones."], ["/S", "All the folders inside, but not empty ones."], ["/MIR", "Makes an exact mirror. It also DELETES files that are not in the first folder."], ["/L", "Only lists what it would do."], ["/XF", "Leaves out these files."], ["/XD", "Leaves out these folders."]],
    chkdsk: ["CHKDSK [drive:] [/F]", "Checks a disk for problems.", ["/F", "Repairs the problems it finds."]],
    sfc: ["SFC /SCANNOW", "Checks the files of Windows and repairs them.", ["/SCANNOW", "Checks all of them, and repairs what it can."]],
    set: ["SET [name=value]", "Shows, makes or changes a variable.", ["/A", "Works out a sum with whole numbers."], ["/P", "Asks the user a question and keeps the answer."]],
    setlocal: ["SETLOCAL", "Keeps new variables inside this batch file."],
    shutdown: ["SHUTDOWN [/S | /R | /A] [/T seconds]", "Turns the PC off or restarts it.", ["/S", "Turns it off."], ["/R", "Restarts it."], ["/A", "Stops a shutdown that is counting down."]],
    sort: ["SORT [/R] [file] [/O file]", "Puts lines in order.", ["/R", "Turns the order round: Z to A."], ["/O", "Saves the result in a file."]],
    start: ["START [\"\"] file or program", "Opens a file or a program in its own window."],
    systeminfo: ["SYSTEMINFO", "Shows facts about this PC and its Windows."],
    taskkill: ["TASKKILL [/F] /IM name or /PID number", "Closes a program.", ["/IM", "The name, such as notepad.exe."], ["/PID", "The number from tasklist."], ["/F", "Forces it to close."]],
    tasklist: ["TASKLIST [/FI \"filter\"]", "Lists the programs that are running.", ["/FI", "Only some of them: /FI \"IMAGENAME eq notepad.exe\""]],
    time: ["TIME [/T]", "Shows or changes the time.", ["/T", "Only shows it."]],
    timeout: ["TIMEOUT /T seconds [/NOBREAK]", "Waits some seconds.", ["/NOBREAK", "A key press does not stop the wait."]],
    title: ["TITLE text", "Changes the title of the window."],
    tracert: ["TRACERT name or address", "Shows the way to another computer, step by step."],
    tree: ["TREE [path] [/F]", "Draws the folders as a tree.", ["/F", "Shows the files too."]],
    type: ["TYPE file", "Shows the text in a file."],
    ver: ["VER", "Shows the version of Windows."],
    where: ["WHERE name", "Shows where a program is on the disk."],
    whoami: ["WHOAMI", "Shows who is signed in."],
    xcopy: ["XCOPY from to [/E] [/I] [/Y]", "Copies files and folders.", ["/E", "All the folders inside too, even empty ones."], ["/I", "Says that the new name is a folder, so it does not ask."], ["/Y", "Replaces old files without asking."]]
  };
  function helpText(name) {
    var h = HELP[name];
    if (!h) { return "There is no help for this command on the practice PC.\n"; }
    return h[1] + "\n\n" + h[0] + "\n" + (h.length > 2 ? "\n" + h.slice(2).map(function (s) { return "  " + padEnd(s[0], 10) + " " + s[1] + "\n"; }).join("") : "");
  }
  COMMANDS["if"] = COMMANDS["for"] = function* (rest, io) { this.oops(io, WRONG, "Part of the command is missing."); };

  /* ---------- 7. Marking a task ---------- */

  function loose(t) { return String(t).toLowerCase().replace(/\s+/g, " ").trim(); }
  function inOrder(where, list) { var at = 0; return [].concat(list).every(function (t) { var k = where.indexOf(loose(t), at); at = k + loose(t).length; return k !== -1; }); }
  function newMachine(cmd) {
    var pc = Object.assign({}, cmd || {}), m;
    m = new Machine(pc);
    if (pc.edit) { m.file = m.full(pc.edit); m.put(m.file, (pc.file || []).join("\n") + ((pc.file || []).length ? "\n" : "")); }
    return m;
  }
  function drive(m, lines) {   // types lines one after the other. A line answers a question if the PC asks one
    lines.forEach(function (l) { while (m.state === "wait") { m.answer(""); } m.type(l); });
    while (m.state === "wait") { m.answer(""); }
  }
  function markOne(c, m, cmd) {
    var t, n, p = c.path && !/^[a-z]:/i.test(c.path) ? (cmd.start || HOME).replace(/\\$/, "") + "\\" + c.path : c.path, text;
    switch (c.type) {
      case "typed": return m.history.some(function (h) { return (h.ok || c.any) && new RegExp(c.pattern, "i").test(h.line.replace(/\s+/g, " ")); });
      case "cwd": return m.cwd().toLowerCase() === m.full(p).toLowerCase();
      case "exists": n = m.node(p); return !!n && (!c.is || (c.is === "dir") === !!n.d);
      case "gone": return !m.node(p);
      case "file_is": t = m.read(p); return t !== null && t.split("\n").map(loose).join("\n").trim() === [].concat(c.text).join("\n").split("\n").map(loose).join("\n").trim();
      case "file_has": t = m.read(p); return t !== null && inOrder(loose(t), c.text);
      case "file_lacks": t = m.read(p); return t !== null && ![].concat(c.text).some(function (x) { return loose(t).indexOf(loose(x)) !== -1; });
      case "attr": n = m.node(p); return !!n && (c.has ? n.a.indexOf(c.has.toLowerCase()) !== -1 : n.a.indexOf(String(c.lacks).toLowerCase()) === -1);
      case "output_has": return inOrder(loose(m.seen || ""), c.text);
      case "output_lacks": return ![].concat(c.text).some(function (x) { return loose(m.seen || "").indexOf(loose(x)) !== -1; });
      case "var": t = m.get(c.name); return t !== undefined && loose(t) === loose(c.is);
      case "code_has": case "code_lacks":
        text = m.read(p || m.file || "") || ""; n = (text.match(new RegExp(c.pattern, "gim")) || []).length;
        return c.type === "code_has" ? n >= (c.min || 1) : n === 0;
      case "runs":
        var k = new Machine(Object.assign({}, cmd)), a;
        for (a in m.drives) { k.drives[a] = copyNode(m.drives[a]); }
        k.net = m.net; k.file = m.file;
        Object.keys(c.add || {}).forEach(function (q) { k.put(k.full(q), c.add[q]); });
        (c.remove || []).forEach(function (q) { k.drop(q); });
        k.seen = "";
        drive(k, [c.command].concat(c.inputs || []));
        n = 0; while (k.state !== "ready" && n++ < 60) { k.answer(k.state === "key" && k.ask.keys ? k.ask.keys.slice(-1) : ""); }
        if (k.state !== "ready") { return false; }
        return (c.checks || []).every(function (x) { return markOne(x, k, cmd); });
    }
    return false;
  }
  function mark(task, m) { return (task.checks || []).map(function (c) { var ok = false; try { ok = markOne(c, m, task.cmd || {}); } catch (e) { if (typeof console !== "undefined") { console.error(e); } } return { ok: ok, message: c.fail }; }); }
  function solve(task, m) {   // does the solution on a machine: the commands, or the finished file and then "run"
    var cmd = task.cmd || {}, lines = Array.isArray(task.solution) ? task.solution : String(task.solution || "").replace(/\n$/, "").split("\n");
    m = m || newMachine(cmd);
    if (cmd.edit) { m.edit(m.file || cmd.edit, lines.join("\n") + "\n"); drive(m, (cmd.run || []).concat(cmd.inputs || [])); } else { drive(m, lines); }
    return m;
  }
  function screen(lines, cmd) { var m = newMachine(cmd); if (cmd && cmd.run_first) { drive(m, cmd.run_first); m.screen = []; } drive(m, lines); return m.text().replace(/\s+$/, ""); }

  G.CmdRun = { Machine: Machine, machine: newMachine, mark: mark, solve: solve, screen: screen, names: Object.keys(COMMANDS).concat(Object.keys(ALIAS)), HELP: HELP, HOME: HOME, COMET: COMET };
  if (typeof module !== "undefined" && module.exports) { module.exports = G.CmdRun; }
}(typeof window !== "undefined" ? window : globalThis));
