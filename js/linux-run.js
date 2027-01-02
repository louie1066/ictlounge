/* The practice computer of the Linux courses (linux-course/ pages) and the Linux Terminal tool: a pretend Ubuntu computer that
   lives only in the page. It has files, users, permissions and a Bash shell in memory. Nothing here can touch the visitor's own
   computer. js/linux-term.js draws the window. The same files run in node (scripts/test_linux_course.js, test_linux_bash.py).

   Parts of this file:
   1. The practice computer: its files and users
   2. Small helpers: time, order of names, closest word
   3. Reading Bash: words, pipes, lists, if, for, while, case, functions
   4. Filling in words: $name, $(command), $((sum)), { }, * and ?
   5. The machine: files and permissions
   6. The machine: typing, answering, running
   7. Options of commands
   Commands: js/linux-files.js (files and shell), js/linux-text.js (grep, sed, awk...), js/linux-system.js (processes, apt, network...).
   Help pages: js/linux-help.js. Marking: js/linux-mark.js. Load this file first.

   Use: var m = LinuxRun.machine(pc); m.type("ls"); then look at m.state:
     ready  waiting for a command
     line   a question, or the next line of a command: m.answer("text"), m.eof() for Ctrl+D. m.ask.secret: show * for each letter
     wait   sleep is counting: m.answer("") goes on, m.suspend() is Ctrl+Z
     app    nano, less, man or top is open: m.ask.app; m.closeApp(text) closes it (text: what nano saved; null: not saved)
   m.stop() is Ctrl+C. m.screen is what the window shows: [{k, t}], k is in (typed), out, err or note (from the course, not Linux).
   m.tip explains the last mistake in plain words, m.warn says what a dangerous command does on a real computer.
   pc (all optional): {start: "~/station", add: {path: text or {text, size, days, mode, owner, link}}, remove: [paths],
     users: ["ana"], groups: {rangers: ["robin"]}, procs: ["camera-sync"], services: {nginx: "stopped"}, packages: ["tree"],
     before: [lines typed silently first], cron: "lines", live: true for the real date}.
   A path in add that ends with / is an empty folder. */
(function (G) {
  "use strict";

  /* ---------- 1. The practice computer ---------- */

  const HOME = "/home/robin", DAY = 86400000, ZONE = 3600000;
  const NOON = Date.UTC(2027, 5, 14, 9, 24, 36);   // Monday 14 June 2027, 10:24:36 British Summer Time
  const HEAD = "date,bird,count,ranger\n";
  const FILES = {
    "notes.txt": "Feed the camera batteries.\nAsk Mei about the new signs.\n",
    "station/readme.txt": "Welcome to Puffin Point!\nThis folder holds everything for the wildlife station.\nPlease keep it tidy.\nAsk before you delete.\n",
    "station/sightings/january.csv": HEAD + "2027-01-04,puffin,12,Mei\n2027-01-09,gull,31,Tom\n2027-01-15,puffin,8,Mei\n2027-01-22,tern,10,Ana\n2027-01-28,seal,3,Tom\n",
    "station/sightings/february.csv": HEAD + "2027-02-03,puffin,15,Ana\n2027-02-11,gull,27,Tom\n2027-02-19,seal,5,Mei\n2027-02-25,puffin,18,Ana\n",
    "station/sightings/march.csv": HEAD + "2027-03-02,puffin,40,Mei\n2027-03-12,tern,14,Ana\n2027-03-19,gull,22,Tom\n2027-03-28,tern,9,Ana\n",
    "station/photos/puffin-01.jpg": { size: 1462310 }, "station/photos/puffin-02.jpg": { size: 2201844 }, "station/photos/puffin-03.jpg": { size: 701223 },
    "station/photos/gull-01.jpg": { size: 1398020 }, "station/photos/seal-01.jpg": { size: 2840117 },
    "station/logs/monday.log": "08:00 OK Gate camera on\n08:15 OK Nest camera on\n08:40 WARN Battery low\n09:12 ERROR Nest camera lost\n09:30 OK Nest camera on\n10:05 ERROR Disk nearly full\n11:00 OK Old pictures moved\n12:30 WARN Strong wind\n14:10 OK Tide table updated\n16:45 OK Visitors counted\n17:30 ERROR Nest camera lost\n18:00 OK Gate camera off\n",
    "station/logs/tuesday.log": "08:00 OK Gate camera on\n08:10 OK Nest camera on\n08:20 ERROR Gate battery empty\n09:00 OK Gate battery changed\n11:00 OK All quiet\n13:20 WARN Rain on the lens\n18:00 OK Gate camera off\n",
    "station/logs/wednesday.log": "08:00 OK Gate camera on\n08:05 OK Nest camera on\n08:45 WARN Strong wind\n10:30 OK All quiet\n15:15 OK Visitors counted\n18:00 OK Gate camera off\n",
    "station/reports/draft.txt": "January report\nThe puffins are back.\n",
    "station/old notes/ideas.txt": "New signs for the path\nA webcam for the nests\n",
    "station/old notes/ladder.txt": "The long ladder is in shed 2.\n"
  };
  const BASHRC = "# ~/.bashrc: read by Bash each time a terminal opens\nexport EDITOR=nano\nalias ll='ls -alF'\n";
  const ETC = {
    "/etc/hostname": "puffin\n", "/etc/hosts": "127.0.0.1 localhost\n127.0.1.1 puffin\n192.168.1.40 lighthouse\n",
    "/etc/os-release": "PRETTY_NAME=\"Ubuntu 26.04 LTS\"\nNAME=\"Ubuntu\"\nVERSION_ID=\"26.04\"\nID=ubuntu\nID_LIKE=debian\n",
    "/etc/motd": "Welcome to puffin, the computer of Puffin Point.\n",
    "/etc/nestcam.conf": { text: "camera=nest\nport=8080\n", mode: "640", owner: "root:nestcam" },
    "/etc/passwd": "root:x:0:0:root:/root:/bin/bash\nwww-data:x:33:33:www-data:/var/www:/usr/sbin/nologin\nnestcam:x:997:997::/var/lib/nestcam:/usr/sbin/nologin\nrobin:x:1000:1000:Robin:/home/robin:/bin/bash\n",
    "/etc/group": "root:x:0:\nadm:x:4:robin\nwww-data:x:33:\nshadow:x:42:\nsudo:x:27:robin\nusers:x:100:\nnestcam:x:997:\nrobin:x:1000:\n",
    "/etc/shadow": { text: "root:*:20600:0:99999:7:::\nwww-data:*:20600:0:99999:7:::\nnestcam:!:20600::::::\nrobin:$y$j9T$pretend$notarealpassword:20600:0:99999:7:::\n", mode: "640", owner: "root:shadow" },
    "/var/log/syslog": "Jun 14 08:00:01 puffin systemd[1]: Started nestcam.service - Nest camera.\nJun 14 08:00:02 puffin systemd[1]: Started nginx.service - A high performance web server.\n",
    "/var/www/html/index.html": "<h1>Puffin Point</h1>\n<p>Open from 9 to 17.</p>\n"
  };

  /* ---------- 2. Small helpers ---------- */

  const pad = (t, n) => String(t).padStart(n), padEnd = (t, n) => String(t).padEnd(n), two = (n) => String(n).padStart(2, "0");
  const MON = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"], WD = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"];
  const MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
  // British time: one hour ahead from the last Sunday of March to the last Sunday of October
  function isSummer(ms) {
    const y = new Date(ms).getUTCFullYear(), last = (mo) => { const d = new Date(Date.UTC(y, mo + 1, 0, 1)); return d.getTime() - d.getUTCDay() * DAY; };
    return ms >= last(2) && ms < last(9);
  }
  const local = (ms) => new Date(ms + (isSummer(ms) ? ZONE : 0));
  function strftime(f, ms, utc) {
    const d = utc ? new Date(ms) : local(ms), h = d.getUTCHours();
    const V = {
      Y: () => d.getUTCFullYear(), m: () => two(d.getUTCMonth() + 1), d: () => two(d.getUTCDate()), e: () => pad(d.getUTCDate(), 2), H: () => two(h), M: () => two(d.getUTCMinutes()), S: () => two(d.getUTCSeconds()),
      F: () => strftime("%Y-%m-%d", ms, utc), T: () => strftime("%H:%M:%S", ms, utc), R: () => strftime("%H:%M", ms, utc), D: () => strftime("%m/%d/%y", ms, utc), y: () => two(d.getUTCFullYear() % 100),
      A: () => WD[d.getUTCDay()], a: () => WD[d.getUTCDay()].slice(0, 3), B: () => MONTHS[d.getUTCMonth()], b: () => MON[d.getUTCMonth()], h: () => MON[d.getUTCMonth()], I: () => two(h % 12 || 12), p: () => (h < 12 ? "AM" : "PM"),
      u: () => d.getUTCDay() || 7, w: () => d.getUTCDay(), j: () => String(Math.floor((Date.UTC(d.getUTCFullYear(), d.getUTCMonth(), d.getUTCDate()) - Date.UTC(d.getUTCFullYear(), 0, 1)) / DAY) + 1).padStart(3, "0"),
      s: () => Math.floor(ms / 1000), N: () => "000000000", Z: () => (utc ? "UTC" : isSummer(ms) ? "BST" : "GMT"), z: () => (!utc && isSummer(ms) ? "+0100" : "+0000"), n: () => "\n", t: () => "\t", "%": () => "%"
    };
    return f.replace(/%(-?)([a-zA-Z%])/g, (all, dash, c) => (V[c] ? (dash ? String(V[c]()).replace(/^[0 ]+(?=\d)/, "") : V[c]()) : all));
  }
  // The order of names and lines on an Ubuntu computer in English: signs, then numbers, then letters; small letters before capitals
  // (signs count only when everything else is the same)
  const rank = (c) => (/[a-z]/i.test(c) ? 2 : /[0-9]/.test(c) ? 1 : 0), bare = (t) => t.replace(/[\x00-\x2f\x3a-\x40\x5b-\x60\x7b-\x7f]/g, "").toLowerCase();
  function compare(a, b) {
    const u = bare(a), v = bare(b), d = u === v ? 0 : order(u, v);
    return d || order(a, b);
  }
  function order(a, b) {
    const x = a.toLowerCase(), y = b.toLowerCase(), n = Math.min(x.length, y.length);
    for (let i = 0; i < n; i++) { if (x[i] !== y[i]) { const d = rank(x[i]) - rank(y[i]); return d || (x[i] < y[i] ? -1 : 1); } }
    if (x.length !== y.length) { return x.length - y.length; }
    return a === b ? 0 : a > b ? -1 : 1;
  }
  function near(word, list) {   // the closest known word, for "Did you mean...?"
    let best = null, score = 3;
    list.forEach((w) => {
      const d = [];
      for (let i = 0; i <= word.length; i++) { d[i] = [i]; }
      for (let j = 0; j <= w.length; j++) { d[0][j] = j; }
      for (let i = 1; i <= word.length; i++) {
        for (let j = 1; j <= w.length; j++) {
          d[i][j] = Math.min(d[i - 1][j] + 1, d[i][j - 1] + 1, d[i - 1][j - 1] + (word[i - 1] === w[j - 1] ? 0 : 1));
          if (i > 1 && j > 1 && word[i - 1] === w[j - 2] && word[i - 2] === w[j - 1]) { d[i][j] = Math.min(d[i][j], d[i - 2][j - 2] + 1); }
        }
      }
      const s = d[word.length][w.length];
      if (s < score && s < Math.max(word.length - 1, 2)) { score = s; best = w; }
    });
    return best;
  }
  const bytes = (t) => { let n = 0; for (const c of t) { const k = c.codePointAt(0); n += k < 128 ? 1 : k < 2048 ? 2 : k < 65536 ? 3 : 4; } return n; };
  const human = (n) => { if (n < 1024) { return String(n); } let u = -1; do { n /= 1024; u++; } while (n >= 1024 && u < 3); return (n < 10 ? (Math.ceil(n * 10 - 1e-9) / 10).toFixed(1) : String(Math.ceil(n - 1e-9))) + "KMGT"[u]; };
  const shq = (t) => (t === "" ? "''" : /^[\w@%+=:,.\/-]+$/.test(t) ? t : t.includes("'") && !/["$`\\!]/.test(t) ? "\"" + t + "\"" : "'" + t.replace(/'/g, "'\\''") + "'");   // a name as ls and tab show it
  function globRe(g) {   // a file pattern as a JavaScript pattern. g: [{c, q}], q: a quoted letter, which is not special
    let out = "", i = 0;
    const esc = (c) => c.replace(/[.+^${}()|[\]\\*?\/-]/g, "\\$&");
    while (i < g.length) {
      const k = g[i];
      if (!k.q && k.c === "*") { out += "[^]*"; } else if (!k.q && k.c === "?") { out += "[^]"; } else if (!k.q && k.c === "[") {
        let j = i + 1, body = "";
        if (g[j] && (g[j].c === "!" || g[j].c === "^")) { body = "^"; j++; }
        const from = j;
        while (j < g.length && (g[j].c !== "]" || j === from)) { if (g[j].c === "[" && g[j + 1] && g[j + 1].c === ":") { let n = ""; j += 2; while (j < g.length && g[j].c !== ":") { n += g[j++].c; } j += 2; body += CLASS[n] || ""; continue; } body += /[\]\\^]/.test(g[j].c) ? "\\" + g[j].c : g[j].c; j++; }
        if (j >= g.length) { out += "\\["; } else { out += "[" + body + "]"; i = j; }
      } else { out += esc(k.c); }
      i++;
    }
    return new RegExp("^" + out + "$");
  }
  const CLASS = { alpha: "a-zA-Z", digit: "0-9", alnum: "a-zA-Z0-9", upper: "A-Z", lower: "a-z", space: " \\t\\n\\r", punct: "!-\\/:-@\\[-`{-~", blank: " \\t", xdigit: "0-9A-Fa-f" };
  const plain = (t) => Array.from(t).map((c) => ({ c: c, q: false }));

  /* ---------- 3. Reading Bash ---------- */

  const RES = new Set(["if", "then", "elif", "else", "fi", "for", "while", "until", "do", "done", "case", "esac", "{", "}", "!", "function", "in"]);
  // Where a word that starts at i ends: quotes, ${ }, $( ) and ` ` keep their insides together. Throws {more} if something is still open
  function wordEnd(s, i) {
    while (i < s.length) {
      const c = s[i];
      if (c === "\\") { i += 2; } else if (c === "'") { const e = s.indexOf("'", i + 1); if (e === -1) { throw { more: "'" }; } i = e + 1; } else if (c === "\"") { i = dquoteEnd(s, i + 1); } else if (c === "$" && (s[i + 1] === "(" || s[i + 1] === "{")) { i = dollarEnd(s, i); } else if (c === "`") { const e = s.indexOf("`", i + 1); if (e === -1) { throw { more: "`" }; } i = e + 1; } else if (/[\s;&|<>()]/.test(c)) { break; } else { i++; }
    }
    return Math.min(i, s.length);
  }
  function dquoteEnd(s, i) {
    while (i < s.length) { if (s[i] === "\\") { i += 2; } else if (s[i] === "\"") { return i + 1; } else if (s[i] === "$" && (s[i + 1] === "(" || s[i + 1] === "{")) { i = dollarEnd(s, i); } else { i++; } }
    throw { more: "\"" };
  }
  function dollarEnd(s, i) {   // at $( or ${ or $((
    const open = s[i + 1], close = open === "(" ? ")" : "}";
    let n = 0;
    i++;
    while (i < s.length) {
      const c = s[i];
      if (c === "\\") { i += 2; continue; }
      if (c === "'" && open === "(") { const e = s.indexOf("'", i + 1); if (e === -1) { throw { more: "'" }; } i = e + 1; continue; }
      if (c === "\"") { i = dquoteEnd(s, i + 1); continue; }
      if (c === open) { n++; } else if (c === close) { n--; if (!n) { return i + 1; } }
      i++;
    }
    throw { more: close };
  }
  function parse(src) {
    let i = 0, line = 1, docs = [];
    const bad = (t) => { throw { syntax: t, line: line }; };
    const more = (t) => { throw { more: t, line: line }; };
    const ahead = (re) => re.exec(src.slice(i, i + 60));
    function blanks() {
      for (;;) {
        if (src[i] === " " || src[i] === "\t") { i++; } else if (src[i] === "\\" && src[i + 1] === "\n") { i += 2; line++; if (i >= src.length) { more("\\"); } } else if (src[i] === "#" && (i === 0 || /[\s;&|()]/.test(src[i - 1]))) { while (i < src.length && src[i] !== "\n") { i++; } } else { return; }
      }
    }
    function newline() {
      i++; line++;
      docs.splice(0).forEach((d) => {
        let body = "";
        for (;;) {
          if (i >= src.length) { more("heredoc"); }
          let e = src.indexOf("\n", i); if (e === -1) { e = src.length; }
          let l = src.slice(i, e); i = Math.min(e + 1, src.length); line++;
          if (d.dash) { l = l.replace(/^\t+/, ""); }
          if (l === d.end) { break; }
          body += l + "\n";
        }
        d.body = body;
      });
    }
    function skip() { for (;;) { blanks(); if (src[i] === "\n") { newline(); } else { return; } } }
    function word() { blanks(); const e = wordEnd(src, i), w = src.slice(i, e); line += (w.match(/\n/g) || []).length; i = e; return w; }
    function peek() { blanks(); let e; try { e = wordEnd(src, i); } catch (x) { return ""; } return src.slice(i, e); }
    function token() { blanks(); const m = ahead(/^(;;|&&|\|\||[;&|()<>]|\n)/); return m ? m[1] : peek(); }
    function unexpected() { const t = token(); if (i >= src.length) { more("end"); } bad(t === "\n" ? "newline" : t); }
    function expect(w) { skip(); if (peek() !== w || !w) { unexpected(); } i += w.length; }
    function redirects(list) {
      for (;;) {
        blanks();
        const m = ahead(/^(\d)?(<<<|<<-?|>>|>\||<|>|&>>|&>)(&\s*(\d|-))?/);
        if (!m || (m[2][0] === "&" && m[1])) { return; }
        i += m[0].length;
        const r = { fd: m[1] ? Number(m[1]) : m[2][0] === "<" ? 0 : 1, op: m[2] };
        if (m[3] && /^[<>]$/.test(m[2])) { r.dup = m[4]; list.push(r); continue; }
        blanks();
        if (i >= src.length || /[\n;&|()<>]/.test(src[i])) { if (i >= src.length || src[i] === "\n") { bad("newline"); } unexpected(); }
        r.to = word();
        if (/^<<-?$/.test(r.op)) { r.dash = r.op === "<<-"; r.raw = /['"\\]/.test(r.to); r.end = r.to.replace(/['"\\]/g, ""); docs.push(r); }
        list.push(r);
      }
    }
    function list(ends) {   // commands until one of the ending words
      const out = [];
      for (;;) {
        skip();
        if (i >= src.length) { if (ends) { more(ends[ends.length - 1]); } return out; }
        const w = token();
        if (ends && ends.includes(w)) { if (!out.length) { bad(w); } return out; }
        if (/^(;;|;|&|\||&&|\|\||\))$/.test(w) || (RES.has(w) && /^(then|elif|else|fi|do|done|esac|\}|in)$/.test(w))) { bad(w); }
        const at = i, n = andor();
        n.src = src.slice(at, i).trim();
        blanks();
        if (src[i] === "&" && src[i + 1] !== "&") { i++; n.bg = true; } else if (src[i] === ";" && src[i + 1] !== ";") { i++; } else if (src[i] === "\n") { newline(); } else if (i < src.length) { const t = token(); if (!(ends && ends.includes(t))) { bad(t); } }
        out.push(n);
      }
    }
    function andor() {
      let a = pipeline();
      for (;;) { blanks(); const op = src.substr(i, 2); if (op !== "&&" && op !== "||") { return a; } i += 2; skip(); if (i >= src.length) { more(op); } a = { k: "and", op: op, a: a, b: pipeline(), line: line }; }
    }
    function pipeline() {
      let not = false;
      while (peek() === "!") { i++; not = !not; }
      const list = [command()];
      for (;;) { blanks(); if (src[i] !== "|" || src[i + 1] === "|") { break; } i++; let both = false; if (src[i] === "&") { i++; both = true; } skip(); if (i >= src.length) { more("|"); } list[list.length - 1].both = both; list.push(command()); }
      return list.length === 1 && !not ? list[0] : { k: "pipe", list: list, not: not, line: line };
    }
    function command() {
      blanks();
      const at = line, w = peek(), n = compound(w);
      if (n) { n.line = at; n.redir = []; redirects(n.redir); return n; }
      return simple();
    }
    function compound(w) {
      if (src[i] === "(") { if (src[i + 1] === "(") { const e = src.indexOf("))", i); if (e === -1) { more("))"); } const x = src.slice(i + 2, e); i = e + 2; return { k: "sum", x: x }; } i++; const b = list([")"]); i++; return { k: "sub", body: b }; }
      if (w === "{") { i++; const b = list(["}"]); i++; return { k: "group", body: b }; }
      if (w === "if") {
        i += 2;
        const n = { k: "if", parts: [], other: null };
        let c = list(["then"]); i += 4;
        for (;;) {
          const b = list(["elif", "else", "fi"]); n.parts.push([c, b]);
          const t = peek(); i += t.length;
          if (t === "elif") { c = list(["then"]); i += 4; } else { if (t === "else") { n.other = list(["fi"]); i += 2; } return n; }
        }
      }
      if (w === "while" || w === "until") { i += 5; const c = list(["do"]); i += 2; const b = list(["done"]); i += 4; return { k: "while", until: w === "until", cond: c, body: b }; }
      if (w === "for") {
        i += 3; blanks();
        if (src.substr(i, 2) === "((") { const e = src.indexOf("))", i); if (e === -1) { more("))"); } const x = src.slice(i + 2, e).split(";"); i = e + 2; blanks(); if (src[i] === ";") { i++; } expect("do"); const b = list(["done"]); i += 4; return { k: "forsum", x: x, body: b }; }
        const v = word();
        if (!/^[A-Za-z_]\w*$/.test(v)) { if (!v) { unexpected(); } throw { plainError: "`" + v + "': not a valid identifier", line: line }; }
        let words = null;
        skip();
        if (peek() === "in") { i += 2; words = []; for (;;) { blanks(); if (i >= src.length) { more("do"); } if (src[i] === ";" || src[i] === "\n") { break; } if (/[&|()<>]/.test(src[i])) { unexpected(); } words.push(word()); } }
        blanks(); if (src[i] === ";") { i++; }
        expect("do");
        const b = list(["done"]); i += 4;
        return { k: "for", v: v, words: words, body: b };
      }
      if (w === "case") {
        i += 4; const n = { k: "case", word: word(), items: [] };
        expect("in");
        for (;;) {
          skip();
          if (i >= src.length) { more("esac"); }
          if (peek() === "esac") { i += 4; return n; }
          if (src[i] === "(") { i++; }
          const pats = [word()];
          for (;;) { blanks(); if (src[i] === "|") { i++; pats.push(word()); } else { break; } }
          if (src[i] !== ")") { unexpected(); }
          i++;
          let body = [];
          skip();
          if (token() !== ";;" && peek() !== "esac") { body = list([";;", "esac"]); }
          skip();
          if (src.substr(i, 2) === ";;") { i += 2; }
          n.items.push([pats, body]);
        }
      }
      if (w === "function" || (/^[A-Za-z_][\w-]*$/.test(w) && /^\s*\(\s*\)/.test(src.slice(i + w.length, i + w.length + 20)))) {
        let name = w;
        if (w === "function") { i += 8; name = word(); } else { i += w.length; }
        const m = /^\s*\(\s*\)/.exec(src.slice(i, i + 20)); if (m) { i += m[0].length; }
        skip();
        if (i >= src.length) { more("{"); }
        const body = command();
        return { k: "func", name: name, body: body };
      }
      if (w === "[[") {
        i += 2; const words = [];
        for (;;) { skip(); if (i >= src.length) { more("]]"); } const m = ahead(/^(&&|\|\||[()<>])/); if (m) { words.push({ op: m[1] }); i += m[1].length; continue; } const x = word(); if (x === "]]") { break; } if (!x) { unexpected(); } words.push(x); }
        return { k: "test2", words: words };
      }
      return null;
    }
    function simple() {
      const n = { k: "cmd", assigns: [], words: [], redir: [], line: line };
      for (;;) {
        blanks(); redirects(n.redir); blanks();
        if (i >= src.length || /[\n;&|)]/.test(src[i])) { break; }
        if (src[i] === "(") { bad("("); }
        const w = word();
        if (!n.words.length && /^[A-Za-z_]\w*\+?=/.test(w)) { n.assigns.push(w); if (/=$/.test(w) && src[i] === "(") { throw { plainError: "syntax error near unexpected token `('", line: line, tip: "Lists (arrays) are not part of this practice shell. Use words in a for loop." }; } } else { n.words.push(w); }
      }
      if (!n.assigns.length && !n.words.length && !n.redir.length) { unexpected(); }
      return n;
    }
    const tree = list(null);
    if (docs.length) { more("heredoc"); }
    return tree;
  }

  /* ---------- 4. Filling in words: see section 6 for the part that runs commands ---------- */

  function braces(raw) {   // {a,b} and {1..5}, outside quotes
    let i = 0, q = null;
    while (i < raw.length) {
      const c = raw[i];
      if (q) { if (c === "\\" && q === "\"") { i++; } else if (c === q) { q = null; } i++; continue; }
      if (c === "\\") { i += 2; continue; }
      if (c === "'" || c === "\"") { q = c; i++; continue; }
      if (c === "$" && (raw[i + 1] === "{" || raw[i + 1] === "(")) { i = dollarEnd(raw, i); continue; }
      if (c === "{") {
        let n = 0, j = i, parts = [], from = i + 1, qq = null;
        for (; j < raw.length; j++) {
          const d = raw[j];
          if (qq) { if (d === qq) { qq = null; } continue; }
          if (d === "'" || d === "\"") { qq = d; } else if (d === "\\") { j++; } else if (d === "$" && raw[j + 1] === "{") { j = dollarEnd(raw, j) - 1; } else if (d === "{") { n++; } else if (d === "}") { n--; if (!n) { break; } } else if (d === "," && n === 1) { parts.push(raw.slice(from, j)); from = j + 1; }
        }
        if (j < raw.length) {
          const before = raw.slice(0, i), body = raw.slice(i + 1, j), after = raw.slice(j + 1), m = /^(-?\d+|[A-Za-z])\.\.(-?\d+|[A-Za-z])(?:\.\.(-?\d+))?$/.exec(body);
          let items = null;
          if (parts.length) { parts.push(raw.slice(from, j)); items = parts; } else if (m && /\d/.test(m[1]) === /\d/.test(m[2])) {
            const num = /\d/.test(m[1]), a = num ? Number(m[1]) : m[1].charCodeAt(0), b = num ? Number(m[2]) : m[2].charCodeAt(0), st = Math.abs(Number(m[3] || 1)) || 1, w = num && /^-?0\d/.test(m[1]) | /^-?0\d/.test(m[2]) ? Math.max(m[1].length, m[2].length) : 0;
            items = [];
            for (let k = a; a <= b ? k <= b : k >= b; k += a <= b ? st : -st) { items.push(num ? String(k).padStart(w, "0") : String.fromCharCode(k)); if (items.length > 2000) { break; } }
          }
          if (items) { return [].concat(...items.map((x) => braces(before + x + after))); }
        }
      }
      i++;
    }
    return [raw];
  }

  /* ---------- 5. The machine: files and permissions ---------- */

  const LIMIT = 20000;   // commands in one go: a loop that never ends is stopped there
  const COMMANDS = {}, BUILTIN = new Set(), REAL = {};

  function Machine(pc) {
    this.pc = pc = pc || {};
    this.screen = []; this.log = []; this.history = []; this.state = "ready"; this.ask = null; this.tip = null; this.warn = null; this.seen = ""; this.onChange = null;
    this.clock = pc.live ? Date.now() : NOON; this.pid = 4200; this.seed = 7; this.gen = null; this.file = null;
    this.worlds = {};
    this.w = this.worlds.puffin = this.makeWorld("puffin");
    this.user = "robin";
    (pc.users || []).forEach((u) => this.newUser(u));
    Object.keys(pc.groups || {}).forEach((g) => { this.newGroup(g); pc.groups[g].forEach((u) => this.joinGroup(u, g)); });
    Object.keys(pc.add || {}).forEach((p) => this.put(p, pc.add[p]));
    (pc.remove || []).forEach((p) => { const f = this.full(p), up = this.node(this.up(f)); if (up && up.c) { delete up.c[this.base(f)]; } });
    if (pc.cron) { this.w.cron.robin = pc.cron; }
    this.newShell();
    this.cwd = this.full(pc.start || "~");
    this.oldcwd = null;
    (pc.before || []).forEach((l) => { this.type(l); let n = 0; while (this.state !== "ready" && n++ < 50) { this.state === "app" ? this.closeApp() : this.answer(""); } });
    this.screen = []; this.log = []; this.history = []; this.tip = this.warn = null; this.seen = "";
    if (this.setup) { this.setup(pc); }
  }
  Machine.prototype = {
    HOME: HOME,
    makeWorld: function (host) {
      const w = { host: host, root: { t: "d", mode: 0o755, u: "root", g: "root", m: NOON - 50 * DAY, c: {} }, cron: {}, procs: [], services: {}, packages: new Set() };
      const was = this.w; this.w = w;
      ["bin", "etc", "home", "root", "tmp", "usr/bin", "usr/share", "var/log", "var/www/html", "dev", "opt", "media"].forEach((d) => this.put("/" + d + "/", "", NOON - 50 * DAY));
      this.node("/tmp").mode = 0o1777; this.node("/root").mode = 0o700;
      this.put("/dev/null", { dev: true, mode: "666", text: "" });
      Object.keys(ETC).forEach((p) => this.put(p, ETC[p], NOON - 50 * DAY));
      if (host !== "puffin") { this.put("/etc/hostname", host + "\n"); this.put("/etc/motd", "Welcome to " + host + ".\n"); }
      this.put(HOME + "/", { owner: "robin:robin", mode: "750" }, NOON - 40 * DAY);
      const mine = (p, v, when) => this.put(HOME + "/" + p, typeof v === "string" ? { text: v, owner: "robin:robin" } : Object.assign({ owner: "robin:robin" }, v), when);
      mine(".bashrc", { text: BASHRC, mode: "644" }, NOON - 40 * DAY); mine(".profile", { text: "# ~/.profile: read when you sign in\n", mode: "644" }, NOON - 40 * DAY);
      if (host === "puffin") {
        let k = 0;
        Object.keys(FILES).forEach((p) => { k++; const mo = /(january|february|march)/.exec(p); mine(p, FILES[p], mo ? { january: Date.UTC(2027, 0, 31, 16, 2), february: Date.UTC(2027, 1, 28, 15, 40), march: Date.UTC(2027, 2, 31, 15, 15) }[mo[1]] : NOON - ((k * 5) % 11 + 2) * DAY - (k * 37 % 110) * 60000); });
      } else { mine("tower-log.txt", "Light on at 21:10\nLight off at 04:35\n", NOON - DAY); }
      if (this.makeSystem) { this.makeSystem(w); }
      this.w = was || w;
      return w;
    },
    programs: function (w) { Object.keys(COMMANDS).forEach((n) => { if (!BUILTIN.has(n) && !(this.optional && this.optional[n] && !w.packages.has(this.optional[n]))) { w.root.c.usr.c.bin.c[n] = { t: "f", mode: 0o755, u: "root", g: "root", m: NOON - 50 * DAY, d: "", s: 35000 + n.length * 7919, prog: n }; } }); ["bash", "echo", "test", "printf", "pwd", "kill", "true", "false"].forEach((n) => { if (COMMANDS[n]) { w.root.c.usr.c.bin.c[n] = { t: "f", mode: 0o755, u: "root", g: "root", m: NOON - 50 * DAY, d: "", s: 60000, prog: n }; } }); },
    now: function () { return this.clock; },
    get isRoot() { return this.user === "root"; },
    homeOf: function (u) { return u === "root" ? "/root" : "/home/" + u; },

    /* users and groups are read from /etc/passwd and /etc/group, as on a real computer */
    table: function (p) { const n = this.node(p); return (n ? n.d : "").split("\n").filter(Boolean).map((l) => l.split(":")); },
    userInfo: function (u) { const r = this.table("/etc/passwd").find((x) => x[0] === u); return r ? { name: r[0], uid: Number(r[2]), gid: Number(r[3]), home: r[5] } : null; },
    groupInfo: function (g) { const r = this.table("/etc/group").find((x) => x[0] === g); return r ? { name: r[0], gid: Number(r[2]), list: (r[3] || "").split(",").filter(Boolean) } : null; },
    groupsOf: function (u) { const i = this.userInfo(u), t = this.table("/etc/group"); if (!i) { return []; } const first = t.find((r) => Number(r[2]) === i.gid); return [first ? first[0] : u].concat(t.filter((r) => r !== first && (r[3] || "").split(",").includes(u)).map((r) => r[0])); },
    editLine: function (p, fn) { const n = this.node(p); n.d = n.d.split("\n").filter(Boolean).map(fn).filter((l) => l !== null).map((l) => l + "\n").join(""); n.m = this.now(); },
    nextId: function () { return Math.max(1000, ...this.table("/etc/passwd").concat(this.table("/etc/group")).map((r) => Number(r[2])).filter((n) => n < 60000)) + 1; },
    newGroup: function (g) { if (!this.groupInfo(g)) { this.node("/etc/group").d += g + ":x:" + this.nextId() + ":\n"; } },
    newUser: function (u) { if (this.userInfo(u)) { return; } const id = this.nextId(); this.node("/etc/group").d += u + ":x:" + id + ":\n"; this.node("/etc/passwd").d += u + ":x:" + id + ":" + id + ":,,,:/home/" + u + ":/bin/bash\n"; this.node("/etc/shadow").d += u + ":!:20980:0:99999:7:::\n"; this.put("/home/" + u + "/", { owner: u + ":" + u, mode: "750" }); this.put("/home/" + u + "/.bashrc", { text: BASHRC, owner: u + ":" + u, mode: "644" }); this.joinGroup(u, "users"); },
    joinGroup: function (u, g) { this.editLine("/etc/group", (l) => { const r = l.split(":"); if (r[0] === g) { const s = (r[3] || "").split(",").filter(Boolean); if (!s.includes(u)) { s.push(u); } r[3] = s.join(","); } return r.join(":"); }); },

    /* paths */
    full: function (p) {
      p = String(p);
      if (p === "~" || p.slice(0, 2) === "~/") { p = HOME + p.slice(1); }
      if (p[0] !== "/") { p = (this.cwd || HOME) + "/" + p; }
      const out = [];
      p.split("/").forEach((x) => { if (!x || x === ".") { return; } if (x === "..") { out.pop(); } else { out.push(x); } });
      return "/" + out.join("/");
    },
    up: (f) => f.replace(/\/[^\/]*$/, "") || "/",
    base: (f) => f.replace(/\/+$/, "").replace(/^.*\//, "") || "/",
    short: function (f) { const h = this.homeOf(this.user); return f === h ? "~" : f.startsWith(h + "/") ? "~" + f.slice(h.length) : f; },
    // Finds what is at a path. o.nofollow: a link itself, not what it points to. o.check: throws "denied" when a folder on the way is closed to this user
    node: function (p, o) {
      o = o || {};
      let parts = this.full(p).split("/").filter(Boolean), n = this.w.root, at = "", hops = 0;
      while (parts.length) {
        if (n.t !== "d") { if (o.check) { throw "notdir"; } return null; }
        if (o.check && !this.can(n, 1)) { throw "denied"; }
        const x = parts.shift(), k = Object.prototype.hasOwnProperty.call(n.c, x) ? n.c[x] : null;
        if (!k) { return null; }
        if (k.t === "l" && !(o.nofollow && !parts.length)) { if (hops++ > 20) { return null; } const to = k.to[0] === "/" ? k.to : (at || "") + "/" + k.to, f = this.full(to); parts = f.split("/").filter(Boolean).concat(parts); n = this.w.root; at = ""; continue; }
        n = k; at += "/" + x;
      }
      return n;
    },
    can: function (n, bit) {   // 4 read, 2 write, 1 go in or run
      if (this.isRoot) { return bit !== 1 || n.t === "d" || (n.mode & 0o111) > 0; }
      const sh = n.u === this.user ? 6 : (this.sessionGroups || this.groupsOf(this.user)).includes(n.g) ? 3 : 0;
      return ((n.mode >> sh) & bit) === bit;
    },
    // Looks up a path for a command. Returns {n, f} or {error: "No such file or directory" ...}
    look: function (p, o) {
      if (p === "") { return { error: "No such file or directory" }; }
      try {
        const n = this.node(p, Object.assign({ check: true }, o));
        if (!n) { return { error: "No such file or directory", f: this.full(p) }; }
        if (/\/$/.test(p) && n.t === "f") { return { error: "Not a directory", f: this.full(p) }; }
        return { n: n, f: this.full(p) };
      } catch (e) { if (e === "denied") { return { error: "Permission denied", f: this.full(p) }; } if (e === "notdir") { return { error: "Not a directory", f: this.full(p) }; } throw e; }
    },
    real: function (p) {   // the path with links followed
      let parts = this.full(p).split("/").filter(Boolean), at = "", hops = 0;
      while (parts.length) { const x = parts.shift(), n = this.node(at + "/" + x, { nofollow: true }); if (n && n.t === "l" && hops++ < 20) { parts = this.full(n.to[0] === "/" ? n.to : at + "/" + n.to).split("/").filter(Boolean).concat(parts); at = ""; } else { at += "/" + x; } }
      return at || "/";
    },
    put: function (p, body, when) {   // makes a file or folder and every folder above it, with no questions about permission
      const isDir = /\/$/.test(p), f = this.full(p), parts = f.split("/").filter(Boolean), b = body && typeof body === "object" ? body : { text: String(body || "") };
      const inHome = f.startsWith("/home/"), own = (b.owner || (inHome ? parts[1] + ":" + parts[1] : "root:root")).split(":"), m = b.days !== undefined ? this.now() - b.days * DAY : when || this.now() - DAY;
      let n = this.w.root;
      parts.forEach((x, i) => {
        const last = i === parts.length - 1;
        if (last && !isDir) {
          n.c[x] = b.link ? { t: "l", mode: 0o777, u: own[0], g: own[1] || own[0], m: m, to: b.link } : { t: "f", mode: b.mode ? parseInt(b.mode, 8) : inHome ? 0o664 : 0o644, u: own[0], g: own[1] || own[0], m: m, d: b.text || "" };
          if (b.size !== undefined) { n.c[x].s = b.size; }
          if (b.dev) { n.c[x].dev = true; }
        } else {
          if (!n.c[x] || n.c[x].t !== "d") { n.c[x] = { t: "d", mode: inHome && i > 0 ? 0o775 : 0o755, u: own[0], g: own[1] || own[0], m: m, c: {} }; }
          n = n.c[x];
          if (last) { if (b.mode) { n.mode = parseInt(b.mode, 8); } n.u = own[0]; n.g = own[1] || own[0]; n.m = m; }
        }
      });
      return n;
    },
    make: function (type, extra) { return Object.assign({ t: type, mode: (type === "d" ? 0o777 : 0o666) & ~this.umask, u: this.user, g: this.groupsOf(this.user)[0], m: this.now() }, type === "d" ? { c: {} } : { d: "" }, extra || {}); },
    sizeOf: (n) => (n.t === "d" ? 4096 : n.t === "l" ? n.to.length : n.s !== undefined ? n.s : bytes(n.d)),
    copyNode: function (n, keep) { const k = Object.assign({}, n); if (!keep) { k.m = this.now(); k.u = this.user; k.g = this.groupsOf(this.user)[0]; } if (n.t === "d") { k.c = {}; Object.keys(n.c).forEach((x) => { k.c[x] = this.copyNode(n.c[x], keep); }); } return k; },
    read: function (p) { const n = this.node(p); return n && n.t === "f" ? n.d : null; },
    textOf: function (n) { return n.s !== undefined && !n.d ? "\u00ff\u00d8\u00ff\u00e0JFIF\u0001\u0002\ufffd\ufffd4\u0012\ufffd#\ufffdq\u00f8\n\ufffd\ufffdZ9\ufffd\u00b5\ufffd\n" : n.d; },
    kids: function (n) { return Object.keys(n.c).sort(compare); },
    // Writes a file as this user. Returns an error text, or null when it worked
    write: function (p, text, append) {
      let l = this.look(p);
      if (l.n) {
        if (l.n.t === "d") { return "Is a directory"; }
        if (l.n.dev) { return null; }
        if (!this.can(l.n, 2)) { return "Permission denied"; }
        l.n.d = append ? (l.n.s !== undefined ? "" : l.n.d) + text : text; delete l.n.s; delete l.n.ar; delete l.n.gz; l.n.m = this.now();
        return null;
      }
      if (l.error !== "No such file or directory") { return l.error; }
      const link = this.node(p, { nofollow: true }), f = link && link.t === "l" ? this.full((link.to[0] === "/" ? "" : this.up(l.f) + "/") + link.to) : l.f, up = this.look(this.up(f));
      if (!up.n) { return up.error; }
      if (up.n.t !== "d") { return "Not a directory"; }
      if (!this.can(up.n, 3)) { return "Permission denied"; }
      up.n.c[this.base(f)] = this.make("f", { d: text }); up.n.m = this.now();
      return null;
    },
    pathTip: function (p, error) {   // plain words for a path that does not work
      if (error === "Permission denied") { return "You are not allowed to use " + p + ". Check the permissions with ls -l. Do not reach for sudo before you know why."; }
      if (error === "Not a directory") { return p + " goes through something that is a file, not a folder."; }
      if (error === "Is a directory") { return p + " is a folder. This command works on files."; }
      const f = this.full(p), parts = f.split("/").filter(Boolean);
      let at = "", n = this.w.root;
      for (let i = 0; i < parts.length; i++) {
        const k = n.t === "d" && n.c[parts[i]];
        if (!k) {
          const where = at === this.cwd ? "here" : "in " + (this.short(at) || "/"), names = n.t === "d" ? Object.keys(n.c) : [], x = parts[i];
          const same = names.find((y) => y.toLowerCase() === x.toLowerCase()), close = same || near(x, names), space = names.find((y) => y.includes(" ") && y.split(" ")[0] === x);
          return "Nothing " + where + " is called " + x + ". " + (same ? "Capital letters matter in Linux: did you mean " + same + "?" : space ? "There is a folder or file called \"" + space + "\". A name with a space needs quotes." : close ? "Did you mean " + close + "?" : "Type ls" + (at === this.cwd ? "" : " " + (this.short(at) || "/")) + " to see the names.");
        }
        n = k; at += "/" + parts[i];
      }
      return "Check the path.";
    },

    /* ---------- 6. The machine: typing, answering, running ---------- */

    newShell: function () {
      this.sh = { vars: {}, funcs: {}, alias: {}, opts: {}, args: [], name: "bash", last: 0, line: 0, jobs: [], interactive: true, depth: 0 };
      this.umask = 0o002; this.sessionGroups = this.groupsOf(this.user); this.cwd = this.homeOf(this.user);
      const h = this.homeOf(this.user);
      [["HOME", h], ["USER", this.user], ["LOGNAME", this.user], ["SHELL", "/bin/bash"], ["PATH", "/usr/local/bin:/usr/bin:/bin"], ["LANG", "en_GB.UTF-8"], ["TERM", "xterm-256color"]].forEach((v) => { this.sh.vars[v[0]] = { v: v[1], x: true }; });
      [["HOSTNAME", this.w.host], ["PS1", "\\u@\\h:\\w\\$ "], ["BASH_VERSION", "5.3.0(1)-release"]].forEach((v) => { this.sh.vars[v[0]] = { v: v[1] }; });
      const rc = this.read(h + "/.bashrc");
      if (rc) { const out = [], g = this.runText(rc, { in: { s: "", p: 0 }, out: (t) => out.push(t), err: (t) => out.push(t) }, h + "/.bashrc"); try { let n = 0; while (!g.next("").done && n++ < 99) { /* nothing to answer */ } } catch (e) { /* a mistake in .bashrc is shown when it is loaded with source */ } if (out.length) { this.show("out", out.join("")); } }
    },
    prompt: function () { return (this.getVar("PS1") || "$ ").replace(/\\([uhwW$tdHs@A])/g, (a, c) => ({ u: this.user, h: this.w.host, H: this.w.host, w: this.short(this.cwd), W: this.short(this.cwd) === "~" ? "~" : this.base(this.cwd), $: this.isRoot ? "#" : "$", t: strftime("%T", this.now()), A: strftime("%R", this.now()), d: strftime("%a %b %d", this.now()), s: "bash", "@": strftime("%I:%M %p", this.now()) }[c])).replace(/\\\[|\\\]|\\e\[[\d;]*m/g, ""); },
    getVar: function (n) { const v = this.sh.vars[n]; return v ? v.v : undefined; },
    setVar: function (n, v, x) { const o = this.sh.vars[n]; if (o && o.ro) { return false; } this.sh.vars[n] = { v: String(v), x: x || (o && o.x) || false }; return true; },

    show: function (kind, text) {
      if (!text) { return; }
      text = String(text);
      const last = this.screen[this.screen.length - 1];
      if (last && last.k === kind) { last.t += text; } else { this.screen.push({ k: kind, t: text }); }
      if (kind === "out" || kind === "err") { this.seen += text; }
    },
    text: function () { return this.screen.map((s) => s.t).join(""); },
    termIo: function () { return { in: null, out: (t) => this.show("out", t), err: (t) => this.show("err", t), tty: true }; },

    type: function (line) {
      if (this.state !== "ready") { return this.answer(line); }
      line = String(line).replace(/\r/g, "");
      this.log.push(["c", line]);
      this.show("in", this.prompt() + line + "\n");
      this.tip = this.warn = null;
      if (!line.trim()) { return this.state; }
      if (/(^|\s)!!(?=\s|$)/.test(line)) { const old = this.history[this.history.length - 1]; if (!old) { this.show("err", "bash: !!: event not found\n"); return this.state; } line = line.replace(/(^|\s)!!(?=\s|$)/, "$1" + old.line.replace(/\$/g, "$$$$")); this.show("out", line + "\n"); }
      this.current = { line: line.trim(), ok: true, where: this.w.host, cwd: this.cwd };
      this.history.push(this.current);
      this.count = 0; this.clock += 7000;
      this.gen = this.topLine(line);
      return this.step();
    },
    topLine: function* (line) {
      let tree = null, src = line;
      for (;;) {
        try { tree = parse(src); break; } catch (e) {
          if (e && e.more) { const t = yield { type: "line", text: "> ", cont: e.more }; if (t === null) { this.show("err", "bash: unexpected EOF while looking for matching `" + e.more + "'\n"); this.sh.last = 2; this.current.ok = false; return; } src += "\n" + t; this.current.line = src; continue; }
          if (e && (e.syntax || e.plainError)) { this.syntaxError(e, this.termIo(), "bash"); this.sh.last = 2; this.current.ok = false; return; }
          throw e;
        }
      }
      try { yield* this.runList(tree, this.termIo()); } catch (e) {
        if (e && e.exit !== undefined) { this.sh.last = e.exit; if (e.stay) { this.current.ok = false; } else { yield* this.leave(); } }   // stay: a wrong sum stops the line, not the terminal
        else if (e && (e.brk || e.cont || e.ret !== undefined)) { /* nothing to leave */ } else { throw e; }
      }
      this.jobNews();
    },
    syntaxError: function (e, io, who) {
      io.err(who + ": " + (who === "bash" ? "" : "line " + (e.line || 1) + ": ") + (e.plainError || "syntax error near unexpected token `" + e.syntax + "'") + "\n");
      const T = { then: "There is a then without an if, or the ; before it is missing.", fi: "There is an fi without a command before it. Check the lines above it.", do: "There is a do in the wrong place. Write: for name in list; do", done: "There is a done without a loop, or the loop is empty.", newline: "Something is missing at the end of the line, such as a file name after >.", ")": "There is a ) without a ( before it.", "(": "( has a special meaning. Put quotes round a name that has ( in it.", "|": "A pipe needs a command on both sides.", "&&": "&& needs a command on both sides.", "||": "|| needs a command on both sides.", ";;": ";; belongs inside case.", "else": "There is an else without an if above it." };
      this.tip = e.tip || T[e.syntax] || "Bash could not read this line. Check the quotes, spaces and signs near " + (e.syntax || "the place it names") + ".";
    },
    leave: function* () {   // exit: back from ssh or su, or a new terminal
      if (this.stack && this.stack.length) { const s = this.stack.pop(); this.show("out", s.bye); this.w = s.w; this.user = s.user; this.sh = s.sh; this.cwd = s.cwd; this.oldcwd = s.oldcwd; this.sessionGroups = s.groups; this.umask = s.umask; this.sh.last = 0; return; }
      this.show("out", "exit\n"); this.show("note", "The terminal window closes. Here, a new one opens.\n"); this.newShell();
    },
    enter: function (w, user, bye) { this.stack = this.stack || []; this.stack.push({ w: this.w, user: this.user, sh: this.sh, cwd: this.cwd, oldcwd: this.oldcwd, groups: this.sessionGroups, umask: this.umask, bye: bye }); this.w = w; this.user = user; this.newShell(); },
    step: function (value) {
      let r;
      try { r = this.gen.next(value); } catch (e) {
        if (e && e.stopped) { this.show("note", "\nThis never ends by itself, so the practice computer stopped it. On a real computer, press Ctrl + C.\n"); this.current.ok = false; this.tip = "Something here repeats for ever. Check what is meant to end the loop."; } else if (typeof console !== "undefined" && e) { console.error(e); this.show("note", "The practice computer could not do this one. It may work on a real computer.\n"); this.current.ok = false; }
        r = { done: true };
      }
      if (r.done) { this.gen = null; this.state = "ready"; this.ask = null; if (this.sh.last) { this.current.ok = false; } this.current.code = this.sh.last; } else {
        this.ask = r.value; this.state = r.value.type;
        if (r.value.type === "line") { this.show("out", r.value.text); }
      }
      return this.state;
    },
    answer: function (text) {
      if (!this.gen || this.state === "ready") { return this.state; }
      if (this.state === "app") { return this.closeApp(); }
      text = String(text);
      this.log.push(["a", text]);
      if (this.state === "line") { this.show("in", (this.ask.secret ? "*".repeat(text.length) : text) + "\n"); } else if (this.ask.secs) { this.clock += this.ask.secs * 1000; }
      return this.step(text);
    },
    eof: function () { if (this.state !== "line") { if (this.state === "ready") { return this.type("exit"); } return this.state; } this.log.push(["d"]); this.show("out", "\n"); return this.step(null); },
    closeApp: function (text) { if (this.state !== "app") { return this.state; } this.log.push(["n", text === undefined ? null : text]); return this.step(text === undefined ? null : text); },
    stop: function () {   // Ctrl+C
      this.log.push(["s"]);
      if (this.state === "ready") { this.show("in", this.prompt() + "^C\n"); return this.state; }
      if (this.state === "app" && this.ask.app !== "top") { this.log.pop(); return this.closeApp(); }
      this.gen = null; this.show("out", this.state === "app" ? "" : "^C\n"); this.sh.last = 130; this.current.code = 130; this.state = "ready"; this.ask = null;
      if (this.endApp) { this.endApp(); }
      return this.state;
    },
    suspend: function () {   // Ctrl+Z
      if (this.state !== "wait") { return this.state; }
      this.log.push(["z"]);
      const a = this.ask; this.gen = null; this.state = "ready"; this.ask = null; this.sh.last = 148; this.current.code = 148;
      const j = this.addJob(a.cmd || this.current.line, a.secs, a.pid); j.st = "Stopped"; j.left = a.secs;
      this.show("out", "^Z\n" + this.jobLine(j) + "\n");
      return this.state;
    },
    save: function () { return JSON.stringify(this.log); },
    load: function (text) {
      let list = []; try { list = JSON.parse(text); } catch (e) { list = []; }
      (Array.isArray(list) ? list : []).forEach((x) => { if (x[0] === "c") { this.type(x[1]); } else if (x[0] === "a") { this.answer(x[1]); } else if (x[0] === "s") { this.stop(); } else if (x[0] === "z") { this.suspend(); } else if (x[0] === "d") { this.eof(); } else if (x[0] === "n") { this.closeApp(x[1] === null ? undefined : x[1]); } else if (x[0] === "t") { this.cronNext(); } else if (x[0] === "f") { this.edit(x[1], x[2]); } });
      return this;
    },
    edit: function (p, text) { const f = this.full(p), l = this.log[this.log.length - 1]; if (this.write(f, text)) { return false; } if (l && l[0] === "f" && l[1] === f) { this.log.pop(); } this.log.push(["f", f, text]); return true; },   // saved in the script editor

    /* jobs */
    addJob: function (cmd, secs, pid) { const js = this.sh.jobs, j = { n: js.length ? js[js.length - 1].n + 1 : 1, pid: pid || ++this.pid, cmd: cmd, st: "Running", end: secs === undefined ? 0 : this.now() + secs * 1000 }; js.push(j); this.w.procs.push({ pid: j.pid, user: this.user, cpu: 0, mem: 0.1, tty: "pts/0", stat: "S", cmd: cmd, job: true }); return j; },
    jobLine: function (j) { const js = this.sh.jobs, mark = j === js[js.length - 1] ? "+" : j === js[js.length - 2] ? "-" : " "; return "[" + j.n + "]" + mark + "  " + padEnd(j.st, 23) + " " + j.cmd + (j.st === "Running" ? " &" : ""); },
    jobNews: function () {
      const js = this.sh.jobs, done = [];
      js.forEach((j) => { if (j.st === "Running" && j.end <= this.now()) { j.st = "Done"; } if (/^(Done|Exit|Terminated|Killed)/.test(j.st)) { done.push(j); } });
      done.forEach((j) => { this.show("out", this.jobLine(j) + "\n"); });
      done.forEach((j) => { js.splice(js.indexOf(j), 1); this.w.procs = this.w.procs.filter((p) => p.pid !== j.pid); });
    },

    /* running */
    fail: function (io, text, tip, code) { io.err(text + "\n"); if (tip && !io.quiet) { this.tip = tip; } return code === undefined ? 1 : code; },
    runText: function* (text, io, name) {   // a script, or the text of source
      let tree;
      try { tree = parse(text); } catch (e) {
        if (e && e.more) { io.err(name + ": line " + Math.max(1, text.split("\n").length - (/^['"`]$/.test(e.more) && /\n$/.test(text) ? 1 : 0)) + ": " + (/^['"`]$/.test(e.more) ? "unexpected EOF while looking for matching `" + e.more + "'" : "syntax error: unexpected end of file") + "\n"); this.tip = /^['"`]$/.test(e.more) ? "A quote mark is opened but never closed." : "The file ends too early. Something is still open: each if needs a fi, each do needs a done, each { needs a }."; return 2; }
        if (e && (e.syntax || e.plainError)) { this.syntaxError(e, io, name); if (e.syntax && e.syntax !== "newline") { io.err(name + ": line " + (e.line || 1) + ": `" + (text.split("\n")[(e.line || 1) - 1] || "") + "'\n"); } return 2; }
        throw e;
      }
      yield* this.runList(tree, io);
      return this.sh.last;
    },
    runList: function* (list, io) {
      for (const n of list) {
        if (n.bg) { yield* this.background(n, io); this.sh.last = 0; continue; }
        yield* this.run(n, io);
      }
      return this.sh.last;
    },
    background: function* (n, io) {
      const cmd = n.src, m = /^(?:nohup\s+)?sleep\s+(\d+)/.exec(cmd);
      if (m && n.k === "cmd") { const j = this.addJob(cmd, Number(m[1])); if (this.sh.interactive) { io.err("[" + j.n + "] " + j.pid + "\n"); } this.sh.bgpid = j.pid; if (/^nohup/.test(cmd) && io.tty) { io.err("nohup: ignoring input and appending output to 'nohup.out'\n"); this.write("nohup.out", "", true); } return; }
      const j = this.addJob(cmd, 3); if (this.sh.interactive) { io.err("[" + j.n + "] " + j.pid + "\n"); } this.sh.bgpid = j.pid;
      const code = yield* this.inSub(n, Object.assign({}, io, { in: { s: "", p: 0 } }));
      if (code) { j.st = "Exit " + code; }
      j.end = this.now();
    },
    inSub: function* (n, io) {   // runs in a copy of the shell: what it changes is lost afterwards
      const s = this.sh, cwd = this.cwd, old = this.oldcwd;
      this.sh = Object.assign({}, s, { vars: Object.assign({}, s.vars), funcs: Object.assign({}, s.funcs), alias: Object.assign({}, s.alias), opts: Object.assign({}, s.opts), args: s.args.slice() });
      let code;
      try { if (Array.isArray(n)) { yield* this.runList(n, io); } else { yield* this.run(n, io); } code = this.sh.last; } catch (e) { if (e && e.exit !== undefined) { code = e.exit; } else if (e && (e.ret !== undefined)) { code = e.ret; } else { throw e; } } finally { s.seconds = this.sh.seconds; this.sh = s; this.cwd = cwd; this.oldcwd = old; }
      return code;
    },
    redirect: function* (list, io) {   // returns a new io, or null when a file could not be opened
      const n = Object.assign({}, io);
      for (const r of list) {
        if (r.dup !== undefined) { const to = r.dup === "-" ? () => {} : r.dup === "2" ? n.err : n.out; if (r.fd === 2) { n.err = to; n.quiet = r.dup === "-"; } else if (r.fd === 1) { n.out = to; n.tty = false; } continue; }
        if (/^<<-?$/.test(r.op)) { const t = r.raw ? r.body : yield* this.fillText(r.body, io); n.in = { s: t, p: 0 }; continue; }
        if (r.op === "<<<") { n.in = { s: (yield* this.one(r.to, io)) + "\n", p: 0 }; continue; }
        const f = yield* this.words([r.to], io);
        if (f.length !== 1) { this.fail(io, this.who() + r.to + ": ambiguous redirect", "The name after the sign is empty, or it is more than one name. Put quotes round it.", 1); return null; }
        const p = f[0];
        if (r.op === "<") {
          const l = this.look(p), er = l.error || (l.n.t === "d" ? "" : !this.can(l.n, 4) ? "Permission denied" : "");
          if (er) { this.fail(io, this.who() + p + ": " + er, this.pathTip(p, er), 1); return null; }
          n.in = { s: l.n.t === "d" ? "" : this.textOf(l.n), p: 0 }; continue;
        }
        const add = />>$/.test(r.op), here = this.look(p);
        if (this.sh.opts.noclobber && !add && r.op !== ">|" && here.n && here.n.t === "f" && !here.n.dev) { this.fail(io, this.who() + p + ": cannot overwrite existing file", "noclobber is on. Use >| to replace the file.", 1); return null; }
        const er = this.write(p, "", add);
        if (er) { this.fail(io, this.who() + p + ": " + er, er === "Permission denied" ? "You may not write to " + p + ". With sudo, the > sign still works as you, not as root. Use: command | sudo tee " + p : this.pathTip(/^No such/.test(er) ? this.up(this.full(p)) : p, er), 1); return null; }
        const at = this.look(p).n, sink = at.dev ? () => {} : (t) => { at.d += t; at.m = this.now(); };
        if (r.op[0] === "&") { n.out = n.err = sink; n.tty = false; n.quiet = !!at.dev; } else if (r.fd === 2) { n.err = sink; n.quiet = !!at.dev; } else { n.out = sink; n.tty = false; n.toFile = at; }
      }
      return n;
    },
    who: function () { return this.sh.interactive ? "bash: " : this.sh.name + ": line " + this.sh.line + ": "; },
    run: function* (n, io) {
      if (++this.count > LIMIT) { throw { stopped: true }; }
      if (n.line && !this.sh.interactive) { this.sh.line = n.line; }
      if (n.k !== "cmd" && n.redir && n.redir.length) { const r = yield* this.redirect(n.redir, io); if (!r) { this.sh.last = 1; return 1; } io = r; }
      const sh = this.sh;
      let code = 0;
      switch (n.k) {
        case "cmd": code = yield* this.simple(n, io); break;
        case "pipe": code = yield* this.pipe(n, io); break;
        case "and": {
          yield* this.run(n.a, Object.assign({}, io, { cond: true }));
          if ((sh.last === 0) === (n.op === "&&")) { yield* this.run(n.b, io); }
          return sh.last;
        }
        case "group": yield* this.runList(n.body, io); return sh.last;
        case "sub": code = yield* this.inSub(n.body, io); break;
        case "sum": { const v = yield* this.sum(n.x, io); code = v === 0 ? 1 : 0; break; }
        case "test2": code = yield* this.test2(n.words, io); break;
        case "func": sh.funcs[n.name] = n.body; break;
        case "if": {
          const c = Object.assign({}, io, { cond: true });
          for (const p of n.parts) { yield* this.runList(p[0], c); if (sh.last === 0) { return yield* this.runList(p[1], io); } }
          sh.last = 0;
          return n.other ? yield* this.runList(n.other, io) : 0;
        }
        case "while": {
          const c = Object.assign({}, io, { cond: true });
          let res = 0;
          for (;;) {
            if (++this.count > LIMIT) { throw { stopped: true }; }
            yield* this.runList(n.cond, c);
            if ((sh.last === 0) === n.until) { break; }
            try { yield* this.runList(n.body, io); res = sh.last; } catch (e) { if (e && e.brk) { if (--e.brk) { throw e; } res = 0; break; } if (e && e.cont) { if (--e.cont) { throw e; } continue; } throw e; }
          }
          sh.last = res; return res;
        }
        case "for": {
          const items = n.words ? yield* this.words(n.words, io) : sh.args.slice();
          sh.last = 0;
          for (const x of items) { this.setVar(n.v, x); try { yield* this.runList(n.body, io); } catch (e) { if (e && e.brk) { if (--e.brk) { throw e; } sh.last = 0; break; } if (e && e.cont) { if (--e.cont) { throw e; } sh.last = 0; continue; } throw e; } }
          return sh.last;
        }
        case "forsum": {
          if (n.x[0].trim()) { yield* this.sum(n.x[0], io); }
          sh.last = 0;
          for (;;) { if (++this.count > LIMIT) { throw { stopped: true }; } if (n.x[1] && n.x[1].trim() && !(yield* this.sum(n.x[1], io))) { break; } try { yield* this.runList(n.body, io); } catch (e) { if (e && e.brk) { if (--e.brk) { throw e; } break; } if (e && e.cont) { if (--e.cont) { throw e; } } else { throw e; } } if (n.x[2] && n.x[2].trim()) { yield* this.sum(n.x[2], io); } }
          return sh.last;
        }
        case "case": {
          const w = yield* this.one(n.word, io);
          sh.last = 0;
          for (const it of n.items) { for (const p of it[0]) { const g = yield* this.chars(p, io); if (globRe(g).test(w)) { return yield* this.runList(it[1], io); } } }
          return 0;
        }
      }
      sh.last = code;
      if (code && sh.opts.errexit && !io.cond) { throw { exit: code }; }
      return code;
    },
    pipe: function* (n, io) {
      let input = io.in, codes = [];
      if (n.list.length === 1) { yield* this.run(n.list[0], Object.assign({}, io, { cond: true })); codes = [this.sh.last]; } else {
        const secs = [];
        for (let i = 0; i < n.list.length; i++) {
          const last = i === n.list.length - 1, buf = [];
          const o = Object.assign({}, io, { in: input }, last ? {} : { out: (t) => buf.push(t), tty: false });
          if (!last && n.list[i].both) { o.err = o.out; }
          const keep = this.sh.opts.errexit, c = yield* this.inSub(n.list[i], Object.assign(o, { cond: io.cond }));
          this.sh.opts.errexit = keep; codes.push(c); secs.push(buf);
          if (!last) { input = { s: buf.join(""), p: 0 }; }
        }
      }
      let code = codes[codes.length - 1];
      if (this.sh.opts.pipefail) { const b = codes.filter(Boolean); code = b.length ? b[b.length - 1] : 0; }
      return n.not ? (code ? 0 : 1) : code;
    },
    simple: function* (n, io) {
      const sh = this.sh;
      let raw = n.words;
      if (sh.interactive && raw.length) {   // an alias is changed before anything is filled in
        const seen = new Set(); let k = 0;
        if (raw[0] === "sudo" && raw.length > 1 && /\s$/.test(sh.alias.sudo || "")) { k = 1; }
        while (Object.prototype.hasOwnProperty.call(sh.alias, raw[k]) && !seen.has(raw[k])) {
          seen.add(raw[k]);
          let t; try { t = parse(sh.alias[raw[k]] + " " + raw.slice(k + 1).join(" ")); } catch (e) { break; }
          if (t.length !== 1 || t[0].k !== "cmd") { const rest = raw.slice(k + 1).join(" "); if (n.redir.length) { io = yield* this.redirect(n.redir, io); if (!io) { return 1; } } yield* this.runList(parse(sh.alias[raw[k]] + " " + rest), io); return sh.last; }
          raw = raw.slice(0, k).concat(t[0].words); n = Object.assign({}, n, { redir: t[0].redir.concat(n.redir), assigns: n.assigns.concat(t[0].assigns) });
        }
      }
      sh.sub = null;
      const words = yield* this.words(raw, io);
      const o = n.redir.length ? yield* this.redirect(n.redir, io) : io;
      if (!o) { return 1; }
      const sets = [];
      for (const a of n.assigns) { const m = /^([A-Za-z_]\w*)(\+?)=([^]*)$/.exec(a), v = yield* this.one(m[3], io, true); sets.push([m[1], (m[2] ? this.getVar(m[1]) || "" : "") + v]); if (!words.length) { if (!this.setVar(m[1], sets[sets.length - 1][1])) { return this.fail(io, this.who() + m[1] + ": readonly variable", null, 1); } } }
      if (sh.opts.xtrace) { io.err("+ " + sets.map((s) => s[0] + "=" + shq(s[1])).concat(words.map(shq)).join(" ") + "\n"); }
      if (!words.length) { return sh.sub === null ? 0 : sh.sub; }
      const olds = sets.map((s) => [s[0], sh.vars[s[0]]]);
      sets.forEach((s) => this.setVar(s[0], s[1], true));
      try { return yield* this.call(words, o); } finally { if (this.sh === sh) { olds.forEach((x) => { if (x[1]) { sh.vars[x[0]] = x[1]; } else { delete sh.vars[x[0]]; } }); } }
    },
    // Runs one command with its words filled in
    call: function* (words, io) {
      const name = words[0], args = words.slice(1), sh = this.sh;
      if (Object.prototype.hasOwnProperty.call(sh.funcs, name)) {
        if (sh.depth > 90) { throw { stopped: true }; }
        const was = { args: sh.args, locals: sh.locals }; sh.args = args; sh.locals = {}; sh.depth++;
        try { yield* this.run(sh.funcs[name], io); return sh.last; } catch (e) { if (e && e.ret !== undefined) { return e.ret; } throw e; } finally { Object.keys(sh.locals).forEach((k) => { if (sh.locals[k]) { sh.vars[k] = sh.locals[k]; } else { delete sh.vars[k]; } }); sh.args = was.args; sh.locals = was.locals; sh.depth--; }
      }
      if (BUILTIN.has(name)) { return yield* this.exec(name, args, io); }
      const at = this.which(name);
      if (at.error) {
        if (name.includes("/")) { const isSlash = at.error === "No such file or directory"; return this.fail(io, this.who() + name + ": " + at.error, at.error === "Permission denied" ? "This file is not allowed to run yet. Make it a program first: chmod u+x " + name : at.error === "Is a directory" ? "This is a folder. To go into it, use cd " + name : isSlash ? this.pathTip(name, at.error) : at.error, isSlash ? 127 : 126); }
        return this.unknown(name, args, io);
      }
      if (at.n.prog) { return yield* this.exec(at.n.prog, args, io, name); }
      return yield* this.script(at.n, name.includes("/") ? name : at.f, args, io);
    },
    exec: function* (name, args, io, as) {
      const fn = COMMANDS[name];
      if (!fn) { return this.fail(io, name + ": not on the practice computer", "This program works on a real computer, but not here.", 127); }
      if (args.length === 1 && args[0] === "--help" && !/^(echo|test|\[|true|false)$/.test(name) && this.helpText) { const h = this.helpText(name); if (h) { io.out(h); return 0; } }
      const c = yield* fn.call(this, args, io, name);
      return c === undefined ? 0 : c;
    },
    which: function (name) {
      if (name.includes("/")) { const l = this.look(name); if (l.error) { return l; } if (l.n.t === "d") { return { error: "Is a directory" }; } return this.can(l.n, 1) ? l : { error: "Permission denied" }; }
      for (const d of (this.getVar("PATH") || "").split(":")) { const l = this.look((d || ".") + "/" + name); if (l.n && l.n.t === "f" && this.can(l.n, 1)) { return l; } }
      return { error: "not found" };
    },
    unknown: function (name, args, io) {
      const all = Object.keys(COMMANDS).filter((c) => /^[a-z]/.test(c) && !c.includes(" ")), low = name.toLowerCase();
      const WIN = { dir: "ls", copy: "cp", move: "mv", del: "rm", erase: "rm", ren: "mv", rename: "mv", cls: "clear", md: "mkdir", rd: "rmdir", type: "cat", ipconfig: "ip addr", tasklist: "ps aux", taskkill: "kill", tracert: "traceroute", findstr: "grep", notepad: "nano", ver: "uname" };
      let tip;
      if (!(this.getVar("PATH") || "").includes("/usr/bin")) { tip = "PATH no longer has /usr/bin in it, so the shell cannot find any program. Open a new terminal with exit, and add to PATH instead of replacing it."; } else if (all.includes(low) && low !== name) { tip = "Capital letters matter in Linux. Type " + low + ", with small letters."; } else if (WIN[low]) { tip = name + " is a Windows command. In Linux, use " + WIN[low] + "."; } else if (/^[A-Za-z_]\w*$/.test(name) && /^=/.test(args[0] || "")) { tip = "Do not put spaces round the = sign: " + name + "=value"; } else if (/^\[./.test(name)) { tip = "Put a space after [ and before ]."; } else if (this.look(name).n) { tip = this.look(name).n.t === "d" ? name + " is a folder. To go into it, type cd " + name : /\.sh$/.test(name) ? "To run a script in this folder, type ./" + name : name + " is a file. To read it, type cat " + name; } else if (/^-/.test(name)) { tip = "The line starts with an option. The command comes first."; } else if (/^(vim?|emacs|ed)$/.test(name)) { tip = "The practice computer has one text editor: nano."; } else if (/^(python3?|perl|gcc|make|docker|snap|man-db|systemd)$/.test(name)) { tip = "This works on many real computers, but not on the practice computer."; } else if (/^(dd|mkfs.*|fdisk|parted|shred|wipefs)$/.test(name)) { tip = "The practice computer does not have " + name + ". On a real computer it can wipe a whole disk with one wrong letter."; } else {
        const all2 = all.filter((c) => c.length > 2), stuck = all2.filter((c) => low.startsWith(c) && (low[c.length] === "-" || low[c.length] === ".")).sort((a, b) => b.length - a.length)[0], c = near(low, all2);
        tip = stuck ? "Put a space after " + stuck + "." : c ? "Did you mean " + c + "?" : "The first word must be a command. Check its spelling.";
      }
      const pkg = this.optional && (this.optional[name] || (this.catalog && this.catalog[name] && name));
      if (pkg && this.sh.interactive) { io.err("Command '" + name + "' not found, but can be installed with:\nsudo apt install " + pkg + "\n"); this.tip = "This program is not installed yet. apt can install it."; return 127; }
      if (!this.getVar("PATH")) { return this.fail(io, this.who() + name + ": No such file or directory", tip, 127); }
      return this.fail(io, (this.sh.interactive ? "" : this.who()) + name + ": command not found", tip, 127);
    },
    script: function* (node, name, args, io, opts) {
      if (!this.can(node, 4)) { return this.fail(io, this.who() + name + ": Permission denied", "You may not read this file."); }
      const text = this.textOf(node), first = /^#!\s*(\S+)(?:\s+(\S+))?/.exec(text), prog = first ? this.base(first[1] === "/usr/bin/env" ? first[2] || "" : first[1]) : "bash";
      if (node.s !== undefined) { return this.fail(io, this.who() + name + ": cannot execute binary file: Exec format error", "This is a picture or another kind of file, not a program.", 126); }
      if (!/^(ba|da)?sh$/.test(prog)) { return first && !this.look(first[1]).n ? this.fail(io, this.who() + name + ": cannot execute: required file not found", "The first line must name a program that exists: #!/bin/bash", 127) : this.fail(io, name + ": " + prog + " is not on the practice computer", "Only Bash scripts run here. The first line should be #!/bin/bash", 126); }
      if (this.sh.depth > 40) { throw { stopped: true }; }
      const s = this.sh, cwd = this.cwd, old = this.oldcwd, vars = {};
      Object.keys(s.vars).forEach((k) => { if (s.vars[k].x) { vars[k] = { v: s.vars[k].v, x: true }; } });
      this.sh = { vars: vars, funcs: {}, alias: {}, opts: Object.assign({}, opts), args: args, name: name, last: 0, line: 1, jobs: [], interactive: false, depth: s.depth + 1 };
      try { if (opts && opts.noexec) { try { parse(text); return 0; } catch (e) { return yield* this.runText(text, io, name); } } return yield* this.runText(text, Object.assign({}, io, { cond: false }), name); } catch (e) { if (e && e.exit !== undefined) { return e.exit; } if (e && (e.ret !== undefined || e.brk || e.cont)) { return this.sh.last; } throw e; } finally { this.sh = s; this.cwd = cwd; this.oldcwd = old; }
    },
    runAs: function* (user, words, io) { const u = this.user, g = this.sessionGroups; this.user = user; this.sessionGroups = this.groupsOf(user); try { return yield* this.call(words, io); } finally { this.user = u; this.sessionGroups = g; } },

    /* filling in */
    words: function* (raws, io) { const out = []; for (const r of raws) { for (const b of braces(r)) { out.push(...(yield* this.fields(b, io))); } } return out; },
    one: function* (raw, io, isSet) { return (yield* this.chars(raw, io, isSet)).map((k) => k.c).join(""); },
    chars: function* (raw, io, isSet) { const p = yield* this.pieces(raw, io, isSet); const out = []; p.forEach((x) => { if (x.list) { Array.from(x.list.join(" ")).forEach((c) => out.push({ c: c, q: true })); } else { Array.from(x.s).forEach((c) => out.push({ c: c, q: x.q })); } }); return out; },
    fields: function* (raw, io) {
      const ps = yield* this.pieces(raw, io), ifs = this.getVar("IFS") === undefined ? " \t\n" : this.getVar("IFS"), out = [];
      let cur = null;
      const push = () => { if (cur) { out.push(cur); cur = null; } };
      ps.forEach((p) => {
        if (p.list) { p.list.forEach((x, i) => { if (i) { push(); } cur = cur || []; Array.from(x).forEach((c) => cur.push({ c: c, q: true })); }); return; }
        if (p.q || !p.x) { cur = cur || []; Array.from(p.s).forEach((c) => cur.push({ c: c, q: p.q })); return; }
        Array.from(p.s).forEach((c) => { if (ifs.includes(c)) { if (!/\s/.test(c) && !cur) { cur = []; } push(); } else { cur = cur || []; cur.push({ c: c, q: false }); } });
      });
      push();
      const res = [];
      out.forEach((f) => { const t = f.map((k) => k.c).join(""); if (!this.sh.opts.noglob && f.some((k) => !k.q && /[*?\[]/.test(k.c))) { const m = this.glob(f); if (m.length) { res.push(...m); return; } } res.push(t); });
      return res;
    },
    glob: function (f) {   // f: [{c, q}]. The names that fit, in order
      const parts = [[]]; f.forEach((k) => { if (k.c === "/") { parts.push([]); } else { parts[parts.length - 1].push(k); } });
      let at = [""];
      if (f[0].c === "/") { at = ["/"]; parts.shift(); }
      parts.forEach((p, i) => {
        const last = i === parts.length - 1, t = p.map((k) => k.c).join(""), next = [];
        if (!p.length) { if (last) { at = at.filter((a) => { const n = this.node(a || "."); return n && n.t === "d"; }); } return; }
        at.forEach((a) => {
          if (!p.some((k) => !k.q && /[*?\[]/.test(k.c))) { if (this.node((a || "./") + t, { nofollow: last })) { next.push(a + t + (last ? "" : "/")); } return; }
          const d = this.look(a || "."); if (!d.n || d.n.t !== "d" || !this.can(d.n, 4)) { return; }
          const re = globRe(p); this.kids(d.n).forEach((n) => { if (n[0] === "." && p[0].c !== ".") { return; } if (!re.test(n)) { return; } if (!last) { const k = this.node(a + n); if (!k || k.t !== "d") { return; } } next.push(a + n + (last ? "" : "/")); });
        });
        at = next;
      });
      return at.filter(Boolean);
    },
    // Cuts a word into pieces {s, q: quoted, x: filled in} or {list: [...]} for "$@"
    pieces: function* (raw, io, isSet) {
      const out = []; let i = 0, lit = "";
      const flush = () => { if (lit) { out.push({ s: lit, q: false }); lit = ""; } };
      if (raw[0] === "~" ) { const m = /^~([a-z]*)(?=\/|$)/.exec(raw); if (m) { const u = m[1] ? this.userInfo(m[1]) : null; if (!m[1] || u) { out.push({ s: m[1] ? u.home : this.getVar("HOME") || HOME, q: true }); i = m[0].length; } } }
      while (i < raw.length) {
        const c = raw[i];
        if (c === "\\") { flush(); if (raw[i + 1] !== "\n") { out.push({ s: raw[i + 1] || "\\", q: true }); } i += 2; } else if (c === "'") { flush(); const e = raw.indexOf("'", i + 1); out.push({ s: raw.slice(i + 1, e), q: true }); i = e + 1; } else if (c === "\"") {
          flush(); const e = dquoteEnd(raw, i + 1); const inner = yield* this.quoted(raw.slice(i + 1, e - 1), io); out.push(...inner); i = e;
        } else if (c === "$" || c === "`") {
          const r = yield* this.dollar(raw, i, io, false);
          if (!r) { lit += c; i++; } else { flush(); if (r.list) { out.push(...r.list.map((s, k) => ({ s: (k ? " " : "") + s, x: true, q: false }))); } else { out.push({ s: r.s, x: true, q: false }); } i = r.end; }
        } else if (isSet && c === ":" && raw[i + 1] === "~" && /^~(?=[\/:]|$)/.test(raw.slice(i + 1))) { lit += ":"; flush(); out.push({ s: this.getVar("HOME") || HOME, q: true }); i += 2; } else { lit += c; i++; }
      }
      flush();
      return out;
    },
    quoted: function* (t, io) {
      const out = []; let i = 0, lit = "";
      while (i < t.length) {
        const c = t[i];
        if (c === "\\" && /[$`"\\\n]/.test(t[i + 1] || "")) { if (t[i + 1] !== "\n") { lit += t[i + 1]; } i += 2; } else if (c === "$" || c === "`") {
          const r = yield* this.dollar(t, i, io, true);
          if (!r) { lit += c; i++; } else { if (r.list) { if (lit) { out.push({ s: lit, q: true }); lit = ""; } out.push({ list: r.list }); } else { lit += r.s; } i = r.end; }
        } else { lit += c; i++; }
      }
      if (lit || !out.length) { out.push({ s: lit, q: true }); }
      return out;
    },
    fillText: function* (t, io) { return (yield* this.quoted(t.replace(/"/g, "\\\""), io)).map((p) => (p.list ? p.list.join(" ") : p.s)).join(""); },
    special: function (n) { const sh = this.sh; return n === "?" ? String(sh.last) : n === "#" ? String(sh.args.length) : n === "0" ? sh.name : n === "$" ? "4188" : n === "!" ? String(sh.bgpid || "") : n === "-" ? "himBHs" : n === "RANDOM" ? String(this.seed = (this.seed * 7919 + 104729) % 32768) : n === "SECONDS" ? "12" : n === "PWD" ? this.cwd : n === "OLDPWD" ? this.oldcwd || undefined : n === "UID" || n === "EUID" ? String((this.userInfo(this.user) || {}).uid) : n === "LINENO" ? String(sh.line) : /^\d+$/.test(n) ? sh.args[Number(n) - 1] : this.getVar(n); },
    unbound: function (n, io) { io.err(this.who() + n + ": unbound variable\n"); this.tip = "set -u is on, and " + (/^\d/.test(n) ? "$" + n + " was not given" : n + " has no value") + ". Use ${" + n + ":-} if it may be empty."; throw { exit: 1 }; },
    dollar: function* (s, i, io, dq) {   // at $ or `. Returns {s, end} or {list, end}, or null for a plain $
      if (s[i] === "`") { const e = s.indexOf("`", i + 1); return { s: yield* this.capture(s.slice(i + 1, e).replace(/\\([$`\\])/g, "$1"), io), end: e + 1 }; }
      const n = s[i + 1];
      if (n === "(") {
        const e = dollarEnd(s, i);
        if (s[i + 2] === "(" && s.substr(e - 2, 2) === "))") { return { s: String(yield* this.sum(s.slice(i + 3, e - 2), io)), end: e }; }
        return { s: yield* this.capture(s.slice(i + 2, e - 1), io), end: e };
      }
      if (n === "{") { const e = dollarEnd(s, i), r = yield* this.param(s.slice(i + 2, e - 1), io, dq); return Object.assign({ end: e }, r); }
      const m = /^\$([A-Za-z_]\w*|[0-9?#$!@*-])/.exec(s.slice(i, i + 80));
      if (!m) { return null; }
      const end = i + m[0].length;
      if (m[1] === "@" || m[1] === "*") { return m[1] === "@" || !dq ? { list: this.sh.args.slice(), end: end } : { s: this.sh.args.join(" "), end: end }; }
      const v = this.special(m[1]);
      if (v === undefined && this.sh.opts.nounset) { this.unbound(m[1], io); }
      if (v === undefined && this.sh.interactive && !this.hinted) { this.emptyVar = m[1]; }
      return { s: v === undefined ? "" : v, end: end };
    },
    param: function* (t, io, dq) {
      let m = /^#([A-Za-z_]\w*|\d+|[@*#?])$/.exec(t);
      if (m) { const v = m[1] === "@" || m[1] === "*" ? this.sh.args.length : Array.from(this.special(m[1]) || "").length; return { s: String(v) }; }
      m = /^([A-Za-z_]\w*|\d+|[@*#?!$-])([^]*)$/.exec(t);
      if (!m) { io.err(this.who() + "${" + t + "}: bad substitution\n"); throw { exit: 1 }; }
      const name = m[1], rest = m[2], v = this.special(name);
      if (name === "@" && !rest) { return { list: this.sh.args.slice() }; }
      if (name === "*" && !rest) { return { s: this.sh.args.join(" ") }; }
      let k = /^(:?)([-=+?])([^]*)$/.exec(rest);
      if (k) {
        const empty = v === undefined || (k[1] && v === "");
        if (k[2] === "+") { return { s: empty ? "" : yield* this.one(k[3], io) }; }
        if (!empty) { return { s: v }; }
        const w = yield* this.one(k[3], io);
        if (k[2] === "=") { this.setVar(name, w); }
        if (k[2] === "?") { io.err(this.who() + name + ": " + (w || "parameter null or not set") + "\n"); throw { exit: 1 }; }
        return { s: w };
      }
      if (v === undefined && this.sh.opts.nounset) { this.unbound(name, io); }
      const val = v === undefined ? "" : v;
      if (!rest) { return { s: val }; }
      k = /^(%%?|##?)([^]*)$/.exec(rest);
      if (k) {
        const g = globRe(yield* this.chars(k[2], io)), end = k[1][0] === "%", big = k[1].length === 2, n = val.length, order = [];
        for (let j = 0; j <= n; j++) { order.push(j); }
        if (end) { (big ? order : order.reverse()); for (const j of order) { if (g.test(val.slice(j))) { return { s: val.slice(0, j) }; } } } else { if (big) { order.reverse(); } for (const j of order) { if (g.test(val.slice(0, j))) { return { s: val.slice(j) }; } } }
        return { s: val };
      }
      k = /^(\/\/?)((?:\\.|[^\/\\])+)(?:\/([^]*))?$/.exec(rest);
      if (k) { const src = globRe(yield* this.chars(k[2], io)).source.slice(1, -1).replace(/\[\^\]\*/g, "[^]*"), to = yield* this.one(k[3] || "", io); return { s: val.replace(new RegExp(src, k[1] === "//" ? "g" : ""), () => to) }; }
      k = /^:\s*([^:]+)(?::([^]+))?$/.exec(rest);
      if (k) { const a = yield* this.sum(k[1], io), from = a < 0 ? val.length + a : a, l = k[2] ? yield* this.sum(k[2], io) : null; return { s: l === null ? val.slice(from) : l < 0 ? val.slice(from, l) : val.substr(from, l) }; }
      if (rest === "^^") { return { s: val.toUpperCase() }; } if (rest === ",,") { return { s: val.toLowerCase() }; } if (rest === "^") { return { s: val.charAt(0).toUpperCase() + val.slice(1) }; } if (rest === ",") { return { s: val.charAt(0).toLowerCase() + val.slice(1) }; }
      io.err(this.who() + "${" + t + "}: bad substitution\n"); throw { exit: 1 };
    },
    capture: function* (src, io) {
      const buf = [];
      let tree; try { tree = parse(src); } catch (e) { if (e && (e.syntax || e.more || e.plainError)) { this.syntaxError(e.more ? { syntax: "newline" } : e, io, "bash"); this.sh.sub = 2; return ""; } throw e; }
      const c = yield* this.inSub(tree, Object.assign({}, io, { out: (t) => buf.push(t), tty: false, cond: true }));
      this.sh.sub = c; this.sh.last = c;
      return buf.join("").replace(/\n+$/, "");
    },
    sum: function* (src, io) {   // $(( )): whole numbers only
      const filled = (yield* this.fillText(src, io)), t = filled.match(/\d+[A-Za-z_]\w*|\d+|[A-Za-z_]\w*|\*\*|<<|>>|\+\+|--|[-+*\/%]=|[<>=!]=|&&|\|\||[-+*\/%()<>=!?:,&|^~]|\S/g) || [];
      const self = this; let i = 0;
      const fail = (w, tip) => { io.err(self.who() + filled.trim() + ": " + w + "\n"); self.tip = tip || "Bash sums use whole numbers, names and the signs + - * / % ( )."; throw { exit: 1, stay: true }; };
      const val = (n) => { const v = self.special(n); if (v === undefined && self.sh.opts.nounset) { self.unbound(n, io); } if (!v) { return 0; } if (/^-?\d+$/.test(v.trim())) { return Number(v); } if (/^[A-Za-z_]\w*$/.test(v) && v !== n) { return val(v); } return fail("syntax error: invalid arithmetic operator (error token is \"" + v + "\")", "The value \"" + v + "\" is not a whole number."); };
      const PREC = [["||"], ["&&"], ["|"], ["^"], ["&"], ["==", "!="], ["<", ">", "<=", ">="], ["<<", ">>"], ["+", "-"], ["*", "/", "%"]];
      function prim() {
        const x = t[i++];
        if (x === undefined) { fail("syntax error: operand expected (error token is \"\")"); }
        if (x === "(") { const v = comma(); if (t[i++] !== ")") { fail("missing `)'"); } return v; }
        if (x === "-") { return -prim(); } if (x === "+") { return prim(); } if (x === "!") { return prim() ? 0 : 1; } if (x === "~") { return ~prim(); }
        if (x === "++" || x === "--") { const n = t[i++], v = val(n) + (x === "++" ? 1 : -1); self.setVar(n, v); return v; }
        if (/^\d+$/.test(x)) { if (t[i] === "." ) { fail("syntax error: invalid arithmetic operator (error token is \"" + filled.slice(filled.indexOf(".")).trim() + "\")", "Bash sums use whole numbers only. 1.5 does not work here."); } return /^0\d/.test(x) ? (/[89]/.test(x) ? fail("value too great for base (error token is \"" + x + "\")", "A number that starts with 0 is read in base 8. Take the 0 away.") : parseInt(x, 8)) : Number(x); }
        if (/^[A-Za-z_]/.test(x)) { if (t[i] === "++" || t[i] === "--") { const v = val(x); self.setVar(x, v + (t[i++] === "++" ? 1 : -1)); return v; } return val(x); }
        return fail("syntax error: operand expected (error token is \"" + t.slice(i - 1).join(" ") + "\")");
      }
      function pow() { const a = prim(); if (t[i] === "**") { i++; return Math.pow(a, pow()); } return a; }
      function bin(k) {
        if (k === PREC.length) { return pow(); }
        let a = bin(k + 1);
        while (PREC[k].includes(t[i])) {
          const op = t[i++], b = bin(k + 1);
          if ((op === "/" || op === "%") && b === 0) { fail("division by 0 (error token is \"" + b + "\")", "You cannot divide by 0."); }
          a = { "+": a + b, "-": a - b, "*": a * b, "/": Math.trunc(a / b), "%": a % b, "<": +(a < b), ">": +(a > b), "<=": +(a <= b), ">=": +(a >= b), "==": +(a === b), "!=": +(a !== b), "&&": +(!!a && !!b), "||": +(!!a || !!b), "&": a & b, "|": a | b, "^": a ^ b, "<<": a << b, ">>": a >> b }[op];
        }
        return a;
      }
      function expr() {
        if (/^[A-Za-z_]\w*$/.test(t[i] || "") && /^([-+*\/%]?=)$/.test(t[i + 1] || "")) { const n = t[i], op = t[i + 1]; i += 2; const v = expr(), o = op === "=" ? 0 : val(n), r = { "=": v, "+=": o + v, "-=": o - v, "*=": o * v, "/=": Math.trunc(o / (v || 1)), "%=": o % (v || 1) }[op]; self.setVar(n, r); return r; }
        const c = bin(0);
        if (t[i] === "?") { i++; const a = expr(); if (t[i++] !== ":") { fail("`:' expected for conditional expression"); } const b = expr(); return c ? a : b; }
        return c;
      }
      function comma() { let v = expr(); while (t[i] === ",") { i++; v = expr(); } return v; }
      if (!t.length) { return 0; }
      const v = comma();
      if (i < t.length) { fail("syntax error in expression (error token is \"" + t.slice(i).join(" ") + "\")"); }
      return v === 0 ? 0 : v;
    },
    test2: function* (words, io) {   // [[ ]]: known, but not taught in the course
      let i = 0; const self = this;
      function* or() { let a = yield* and(); while (words[i] && words[i].op === "||") { i++; const b = yield* and(); a = a || b; } return a; }
      function* and() { let a = yield* not(); while (words[i] && words[i].op === "&&") { i++; const b = yield* not(); a = a && b; } return a; }
      function* not() { if (words[i] === "!") { i++; return !(yield* not()); } if (words[i] && words[i].op === "(") { i++; const v = yield* or(); i++; return v; } return yield* prim(); }
      function* prim() {
        const a = words[i++], op = words[i] && (words[i].op && /^[<>]$/.test(words[i].op) ? words[i].op : typeof words[i] === "string" && /^(==?|!=|=~|-(eq|ne|lt|le|gt|ge|nt|ot))$/.test(words[i]) ? words[i] : null);
        if (/^-[a-z]$/.test(a) && !op) { return self.testOne(a, yield* self.one(words[i++], io)); }
        const x = yield* self.one(a, io);
        if (!op) { return x !== ""; }
        i++; const r = words[i++];
        if (op === "==" || op === "=" || op === "!=") { return globRe(yield* self.chars(r, io)).test(x) === (op !== "!="); }
        const y = yield* self.one(r, io);
        if (op === "=~") { return self.regex(y, true).test(x); }
        if (op === "<") { return compare(x, y) < 0; } if (op === ">") { return compare(x, y) > 0; }
        return self.testTwo(x, op, y, io);
      }
      return (yield* or()) ? 0 : 1;
    },
    testOne: function (op, v) {
      const l = op === "-L" || op === "-h" ? this.look(v, { nofollow: true }) : this.look(v), n = l.n;
      switch (op) { case "-z": return v === ""; case "-n": return v !== ""; case "-e": return !!n; case "-f": return !!n && n.t === "f" && !n.dev; case "-d": return !!n && n.t === "d"; case "-L": case "-h": return !!n && n.t === "l"; case "-r": return !!n && this.can(n, 4); case "-w": return !!n && this.can(n, 2); case "-x": return !!n && this.can(n, 1); case "-s": return !!n && this.sizeOf(n) > 0; case "-v": return this.getVar(v) !== undefined; case "-t": return true; }
      return null;
    },
    testTwo: function (a, op, b) {
      if (/^-(eq|ne|lt|le|gt|ge)$/.test(op)) { const bad = [a, b].find((x) => !/^\s*[-+]?\d+\s*$/.test(x)); if (bad !== undefined) { throw { badInt: bad }; } const x = Number(a), y = Number(b); return { "-eq": x === y, "-ne": x !== y, "-lt": x < y, "-le": x <= y, "-gt": x > y, "-ge": x >= y }[op]; }
      if (op === "=" || op === "==") { return a === b; } if (op === "!=") { return a !== b; } if (op === "<") { return a < b; } if (op === ">") { return a > b; }
      if (op === "-nt" || op === "-ot") { const x = this.node(a), y = this.node(b); return op === "-nt" ? !!x && (!y || x.m > y.m) : !!y && (!x || x.m < y.m); }
      return null;
    },

    /* input for commands */
    all: function* (io, tip) {   // everything from the pipe, or what is typed until Ctrl+D
      if (io.in) { const t = io.in.s.slice(io.in.p); io.in.p = io.in.s.length; return t; }
      let t = "", first = true;
      if (tip !== false) { this.tip = (typeof tip === "string" ? tip : "No file was named, so this command waits for you to type.") + " Press Ctrl + D to end, or Ctrl + C to stop."; }
      for (;;) { const l = yield { type: "line", text: "", typing: true }; if (l === null) { if (first) { this.tip = null; } return t; } first = false; t += l + "\n"; }
    },
    line: function* (io, text, o) { if (io.in) { const s = io.in, e = s.s.indexOf("\n", s.p); if (s.p >= s.s.length) { return null; } const l = e === -1 ? s.s.slice(s.p) : s.s.slice(s.p, e); io.in.p = e === -1 ? s.s.length : e + 1; if (e === -1) { io.in.cut = true; } return l; } return yield Object.assign({ type: "line", text: text || "" }, o || {}); },
    // Reads the files of a command (or its input). Calls each(text, name) and returns 1 if one could not be read
    inputs: function* (names, io, cmd, each, o) {
      let code = 0; o = o || {};
      if (!names.length) { names = ["-"]; }
      for (const f of names) {
        if (f === "-") { yield* each(yield* this.all(io), "-"); continue; }
        const l = this.look(f), er = l.error || (l.n.t === "d" ? "Is a directory" : !this.can(l.n, 4) ? "Permission denied" : "");
        if (er) { code = o.code || 1; this.fail(io, cmd + ": " + (o.msg ? o.msg(f, er, l) : f + ": " + er), this.pathTip(f, er)); continue; }
        yield* each(this.textOf(l.n), f, l.n);
      }
      return code;
    },

    /* ---------- Tab ---------- */
    complete: function (input) {   // {text: the line with the name finished, list: the choices}
      const m = /(?:^|[\s;|&<>(])((?:"[^"]*|'[^']*|(?:\\.|[^\s;|&<>()"'\\]))*)$/.exec(input), word = m ? m[1] : "", head = input.slice(0, input.length - word.length);
      const open = /^["']/.test(word) ? word[0] : "", bare = open ? word.slice(1) : word.replace(/\\(.)/g, "$1"), first = /(^|[;|&(]|\bsudo)\s*$/.test(head);
      let list = [], dir = "", part = bare;
      if (first && !bare.includes("/")) { list = Array.from(new Set(Object.keys(COMMANDS).concat(Object.keys(this.sh.alias), Object.keys(this.sh.funcs)))).filter((c) => /^[a-z]/.test(c) && c.startsWith(bare) && (BUILTIN.has(c) || this.sh.alias[c] || this.sh.funcs[c] || !this.which(c).error)).sort(compare).map((c) => ({ n: c, end: " " })); } else if (/^\$[A-Za-z_]*$/.test(bare)) { list = Object.keys(this.sh.vars).filter((v) => v.startsWith(bare.slice(1))).sort().map((v) => ({ n: "$" + v, end: "", raw: true })); } else {
        const k = bare.lastIndexOf("/"); dir = bare.slice(0, k + 1); part = bare.slice(k + 1);
        const d = this.look(dir || "."), onlyDirs = /(^|[;|&]\s*)(cd|rmdir)\s+$/.test(head);
        if (d.n && d.n.t === "d" && this.can(d.n, 4)) { list = this.kids(d.n).filter((x) => x.startsWith(part) && (part[0] === "." || x[0] !== ".")).map((x) => { const t = this.node(this.full((dir || "./") + x)); return { n: x, d: !!t && t.t === "d" }; }).filter((x) => !onlyDirs || x.d).map((x) => ({ n: x.n, end: x.d ? "/" : " " })); }
      }
      if (!list.length) { return { text: input, list: [] }; }
      let pre = list[0].n; list.forEach((x) => { while (!x.n.startsWith(pre)) { pre = pre.slice(0, -1); } });
      const one = list.length === 1, full = dir + (pre.length >= part.length ? pre : part), q = (t) => (open ? open + t : list[0].raw ? t : t.replace(/([\s"'$&()*;<>?\[\]\\`|!#])/g, "\\$1"));
      let done = q(full) + (one ? (list[0].end === "/" ? "/" : open + list[0].end) : "");
      if (/^~\//.test(bare) && !open) { done = "~/" + q(full.slice(2)) + (one ? list[0].end : ""); }
      return { text: head + done, list: one ? [] : list.map((x) => x.n + (x.end === "/" ? "/" : "")) };
    },
    showList: function (input, list) { this.show("in", this.prompt() + input + "\n"); this.show("out", this.columns(list)); },
    columns: function (names, width) {   // names side by side, as ls does in a window
      width = width || 72;
      const n = names.length; if (!n) { return ""; }
      for (let rows = 1; rows <= n; rows++) {
        const cols = Math.ceil(n / rows), w = [];
        for (let c = 0; c < cols; c++) { w.push(Math.max(...names.slice(c * rows, c * rows + rows).map((x) => x.length))); }
        if (w.reduce((a, b) => a + b, 0) + 2 * (cols - 1) <= width || rows === n) { let out = ""; for (let r = 0; r < rows; r++) { const line = []; for (let c = 0; c < cols; c++) { const x = names[c * rows + r]; if (x !== undefined) { line.push(c === cols - 1 || (c + 1) * rows + r >= n ? x : x.padEnd(w[c])); } } out += line.join("  ") + "\n"; } return out; }
      }
    }
  };

  /* ---------- 7. Options of commands ---------- */

  // short: letters, with : after one that needs a value, and :: for an optional value stuck to it. long: {"all": "a"} (the letter it stands for).
  // Returns {o: {a: true, n: "3"}, args: [...]}, or null after it has shown the error
  function options(m, io, cmd, args, short, long, code) {
    const o = {}, rest = []; let i = 0, plainOnly = false;
    long = long || {};
    for (; i < args.length; i++) {
      const a = args[i];
      if (plainOnly || a === "-" || a[0] !== "-") { rest.push(a); continue; }
      if (a === "--") { plainOnly = true; continue; }
      if (a.slice(0, 2) === "--") {
        const k = /^--([^=]+)(?:=([^]*))?$/.exec(a), full = Object.keys(long).find((x) => x === k[1]) || Object.keys(long).filter((x) => x.startsWith(k[1]))[0];
        if (!full) { m.fail(io, cmd + ": unrecognized option '" + a + "'\nTry '" + cmd + " --help' for more information.", "The practice computer does not know " + a + " for " + cmd + ". It may work on a real computer. Look at " + cmd + " --help."); return null; }
        const l = long[full]; o[l] = k[2] !== undefined ? k[2] : short.includes(l + ":") && !short.includes(l + "::") ? args[++i] : true; continue;
      }
      for (let j = 1; j < a.length; j++) {
        const c = a[j], at = short.indexOf(c);
        if (at === -1 || c === ":") {
          if ((REAL[cmd] || "").includes(c)) { m.show("note", cmd + " -" + c + " works on a real computer, but not on the practice computer.\n"); m.tip = "Look at " + cmd + " --help for the options that work here."; return null; }
          const other = c !== c.toLowerCase() && short.includes(c.toLowerCase()) ? " Did you mean -" + c.toLowerCase() + "? Capitals matter." : "";
          m.fail(io, cmd + ": invalid option -- '" + c + "'\nTry '" + cmd + " --help' for more information.", cmd + " has no option -" + c + "." + other, code); return null;
        }
        if (short[at + 1] === ":") {
          const v = a.slice(j + 1);
          if (short[at + 2] === ":") { o[c] = v || true; } else if (v) { o[c] = v; } else if (i + 1 < args.length) { o[c] = args[++i]; } else { m.fail(io, cmd + ": option requires an argument -- '" + c + "'\nTry '" + cmd + " --help' for more information.", "-" + c + " needs a value after it."); return null; }
          break;
        }
        o[c] = true;
      }
    }
    return { o: o, args: rest };
  }

  G.LinuxRun = {
    Machine: Machine, machine: (pc) => new Machine(pc), COMMANDS: COMMANDS, BUILTIN: BUILTIN, REAL: REAL, HOME: HOME, NOON: NOON, DAY: DAY, options: options, parse: parse,
    compare: compare, near: near, strftime: strftime, human: human, shq: shq, bytes: bytes, pad: pad, padEnd: padEnd, globRe: globRe, plain: plain, CLASS: CLASS,
    add: function (list, builtin) { Object.keys(list).forEach((n) => { COMMANDS[n] = list[n]; if (builtin) { BUILTIN.add(n); } }); }
  };
  if (typeof module !== "undefined" && module.exports) { module.exports = G.LinuxRun; ["./linux-files.js", "./linux-text.js", "./linux-system.js", "./linux-help.js", "./linux-mark.js"].forEach((f) => require(f)); }
}(typeof window !== "undefined" ? window : globalThis));
