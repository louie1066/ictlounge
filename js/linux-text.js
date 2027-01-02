/* The practice computer of the Linux courses: commands that work on text. Load js/linux-run.js first.
   Parts of this file:
   1. Patterns (regular expressions) as grep, sed and awk read them
   2. grep
   3. head, tail, wc, sort, uniq, cut, tr, tee, diff, nl, seq, xargs
   4. sed: s, p, d, q, a, i, y, with line numbers, patterns and ranges
   5. awk: a small version of the language */
(function (G) {
  "use strict";
  const L = G.LinuxRun || require("./linux-run.js"), opt = L.options, pad = L.pad, M = L.Machine.prototype, cmd = {};

  /* ---------- 1. Patterns ---------- */

  function toJs(src, ere) {
    let out = "", i = 0, start = true;
    while (i < src.length) {
      const c = src[i], d = src[i + 1];
      if (c === "[") {
        let j = i + 1, b = "";
        if (src[j] === "^") { b = "^"; j++; }
        const from = j;
        while (j < src.length && (src[j] !== "]" || j === from)) { const k = /^\[:([a-z]+):\]/.exec(src.slice(j)); if (k) { if (!L.CLASS[k[1]]) { throw { re: "invalid character class" }; } b += L.CLASS[k[1]]; j += k[0].length; } else { b += /[\\\[\]^]/.test(src[j]) ? "\\" + src[j] : src[j]; j++; } }
        if (j >= src.length) { throw { re: "Unmatched [, [^, [:, [., or [=" }; }
        out += "[" + b + "]"; i = j + 1; start = false; continue;
      }
      if (c === "\\") {
        if (d === undefined) { throw { re: "Trailing backslash" }; }
        if (d === "<" || d === ">") { out += "\\b"; } else if (/[wWsSbB]/.test(d)) { out += "\\" + d; } else if (/[1-9]/.test(d)) { out += "\\" + d; } else if (!ere && /[+?|(){}]/.test(d)) { out += d; if (d === "(" || d === "|") { i += 2; start = true; continue; } } else if (d === "n") { out += "\\n"; } else if (d === "t") { out += "\\t"; } else { out += /[a-zA-Z0-9]/.test(d) ? d : d === "-" || d === "\"" || d === "'" || d === "/" || d === "," || d === "%" || d === "#" || d === "@" || d === ":" || d === " " || d === "&" ? d : "\\" + d; }
        i += 2; start = false; continue;
      }
      if (!ere && /[+?|(){}]/.test(c)) { out += "\\" + c; } else if (c === "*" && start) { if (ere) { /* a star with nothing before it */ } out += "\\*"; } else if (c === "^" && !ere && !start) { out += "\\^"; } else if (c === "$" && !ere && i < src.length - 1 && src.slice(i + 1, i + 3) !== "\\)" && src.slice(i + 1, i + 3) !== "\\|") { out += "\\$"; } else if (c === "/") { out += "\\/"; } else if (ere && c === "{" && !/^\{\d*,?\d*\}/.test(src.slice(i))) { out += "\\{"; } else if (ere && c === "}" && !/\{\d*,?\d*$/.test(out)) { out += "\\}"; } else { out += c; }
      start = c === "^" || (ere && (c === "(" || c === "|")); i++;
    }
    return out;
  }
  M.regex = function (src, ere, flags) { let t = toJs(src, ere); try { return new RegExp(t, flags || ""); } catch (e) { throw { re: /\(/.test(src) && !/\)/.test(src) ? "Unmatched ( or \\(" : /\)/.test(src) && !/\(/.test(src) ? "Unmatched ) or \\)" : "Invalid regular expression" }; } };
  const lines = (t) => { const l = t.split("\n"); if (l[l.length - 1] === "") { l.pop(); } return l; };

  /* ---------- 2. grep ---------- */

  cmd.grep = function* (a, io, name) {
    const files = [], m = this; let pats = null, before = 0, after = 0;
    a = a.slice();
    for (let i = 0; i < a.length; i++) { const k = /^-(\d+)$/.exec(a[i]); if (k) { before = after = Number(k[1]); a.splice(i--, 1); } }
    const p = opt(this, io, name, a, "incvrRlLEFowqshHe:A:B:C:mx".replace("mx", "m:x"), { "ignore-case": "i", "line-number": "n", count: "c", "invert-match": "v", recursive: "r", "files-with-matches": "l", "extended-regexp": "E", "only-matching": "o", "word-regexp": "w", quiet: "q", "no-filename": "h", "with-filename": "H", "fixed-strings": "F", color: "0", include: "9" }, 2); if (!p) { return 2; }
    const o = p.o, ere = o.E || name === "egrep";
    if (o.A) { after = Number(o.A); } if (o.B) { before = Number(o.B); } if (o.C) { before = after = Number(o.C); }
    pats = o.e !== undefined ? o.e : p.args.shift();
    if (pats === undefined) { return this.fail(io, "Usage: grep [OPTION]... PATTERNS [FILE]...\nTry 'grep --help' for more information.", "First the word to find, then the file: grep ERROR monday.log", 2); }
    let re;
    try { const one = pats.split("\n").map((x) => (o.F || name === "fgrep" ? x.replace(/[.*+?^${}()|[\]\\\/]/g, "\\$&") : toJs(x, ere))).join("|"); re = new RegExp(o.w ? "(?<![A-Za-z0-9_])(?:" + one + ")(?![A-Za-z0-9_])" : o.x ? "^(?:" + one + ")$" : one, (o.i ? "i" : "") + "g"); } catch (e) { return this.fail(io, "grep: " + (e.re || "Invalid regular expression"), "Some signs are special in a pattern. Put the pattern in single quotes, and \\ before a sign that is only text.", 2); }
    let code = 0, hit = false, list = p.args, many = list.length > 1 || o.r || o.R;
    if (!list.length && (o.r || o.R)) { list = ["."]; }
    const dot = !p.args.length && (o.r || o.R);
    const each = function* (t, f, node) {
      const label = f === "-" ? "(standard input)" : dot ? f.replace(/^\.\//, "") : f, head = (many && !o.h) || o.H;
      if (node && node.s !== undefined && !node.d) { return; }
      const ls = lines(t); let n = 0, last = -1, printed = false;
      for (let i = 0; i < ls.length; i++) {
        re.lastIndex = 0; const ok = re.test(ls[i]) !== !!o.v;
        if (!ok) { continue; }
        n++; hit = true;
        if (o.q) { return; }
        if (o.l || o.L || o.c) { if (o.l) { break; } if (o.m && n >= Number(o.m)) { break; } continue; }
        const pre = (k, s) => (head ? label + s : "") + (o.n ? k + 1 + s : "");
        if (o.o) { if (!o.v) { (ls[i].match(re) || []).filter(Boolean).forEach((x) => io.out(pre(i, ":") + x + "\n")); } } else {
          if (before || after) { const from = Math.max(last + 1, i - before); if (printed && from > last + 1) { io.out("--\n"); } for (let k = from; k < i; k++) { io.out(pre(k, "-") + ls[k] + "\n"); } }
          io.out(pre(i, ":") + ls[i] + "\n"); last = i; printed = true;
          if (after) { for (let k = i + 1; k <= i + after && k < ls.length; k++) { re.lastIndex = 0; if (re.test(ls[k]) !== !!o.v) { break; } io.out(pre(k, "-") + ls[k] + "\n"); last = k; } }
        }
        if (o.m && n >= Number(o.m)) { break; }
      }
      if (o.c) { io.out((head ? label + ":" : "") + n + "\n"); } else if (o.l && n) { io.out(label + "\n"); } else if (o.L && !n) { io.out(label + "\n"); }
    };
    if (!list.length) { if (!io.in) { this.tip = "No file was named, so grep waits for you to type."; } yield* each(yield* this.all(io, "No file was named, so grep reads what you type."), "-"); return hit ? 0 : 1; }
    const inc = typeof o[9] === "string" ? L.globRe(L.plain(o[9])) : null;
    const walk = function* (f, n) { if (n.t === "d") { for (const x of Object.keys(n.c)) { if (n.c[x].t !== "l") { yield* walk(f.replace(/\/$/, "") + "/" + x, n.c[x]); } } } else if (!m.can(n, 4)) { code = 2; if (!o.s) { m.fail(io, "grep: " + f + ": Permission denied"); } } else if (!inc || inc.test(m.base(f))) { files.push(f); yield* each(m.textOf(n), f, n); } };
    for (const f of list) {
      if (f === "-") { yield* each(yield* this.all(io), "-"); continue; }
      const l = this.look(f);
      if (l.error) { code = 2; if (!o.s) { this.fail(io, "grep: " + f + ": " + l.error, p.args.length > 1 && list.indexOf(f) < list.length - 1 && !this.node(pats) && !/["']/.test(this.current ? this.current.line : "'") ? "If you look for more than one word, put quotes round the words: grep \"" + pats + " " + f + "\" file" : this.node(pats) ? "First the word to find, then the file." : this.pathTip(f, l.error)); } continue; }
      if (l.n.t === "d") { if (o.r || o.R) { yield* walk(f, l.n); } else { code = 2; if (!o.s) { this.fail(io, "grep: " + f + ": Is a directory", f + " is a folder. Use grep -r to search in all its files."); } } continue; }
      if (io.toFile === l.n && !o.q && !o.l) { code = 2; this.fail(io, "grep: " + f + ": input file is also the output", "The > sign empties the file before grep can read it. Save the result in another file."); continue; }
      yield* walk(f, l.n);
    }
    if (!hit && !code && io.tty && !o.q && !o.c && !this.tip) { this.tip = "Nothing was found, so grep shows nothing. " + (o.i ? "" : "Capital letters matter: -i ignores them."); }
    return hit && !(code && !o.q) ? 0 : code || 1;
  };
  cmd.egrep = cmd.grep; cmd.fgrep = cmd.grep;

  /* ---------- 3. Small text tools ---------- */

  function* ends(m, a, io, name) {
    a = a.map((x, i) => (/^-\d+$/.test(x) && !/^-[a-z]*[nc]$/.test(a[i - 1] || "") ? "-n" + x.slice(1) : x));
    const isHead = name === "head", p = opt(m, io, name, a, isHead ? "n:c:qv" : "n:c:qvfF", { lines: "n", bytes: "c", follow: "f", quiet: "q" }); if (!p) { return 1; }
    const o = p.o, v = o.n !== undefined ? o.n : o.c !== undefined ? o.c : "10", k = /^([-+]?)(\d+)$/.exec(v);
    if (!k) { return m.fail(io, name + ": invalid number of " + (o.c !== undefined ? "bytes" : "lines") + ": '" + v + "'", "-n needs a number: " + name + " -n 5 file"); }
    const n = Number(k[2]), many = p.args.length > 1; let first = true;
    const code = yield* m.inputs(p.args, io, name, function* (t, f) {
      if (many && !o.q) { io.out((first ? "" : "\n") + "==> " + f + " <==\n"); } first = false;
      if (o.c !== undefined) { io.out(isHead ? t.slice(0, k[1] === "-" ? -n : n) : k[1] === "+" ? t.slice(n - 1) : n ? t.slice(-n) : ""); return; }
      const ls = t.split("\n"), cut = ls[ls.length - 1] === ""; if (cut) { ls.pop(); }
      const r = isHead ? (k[1] === "-" ? ls.slice(0, Math.max(0, ls.length - n)) : ls.slice(0, n)) : k[1] === "+" ? ls.slice(Math.max(0, n - 1)) : n ? ls.slice(-n) : [];
      if (r.length) { io.out(r.join("\n") + (r[r.length - 1] === ls[ls.length - 1] && !cut ? "" : "\n")); }
    }, { msg: (f, er) => (/^Is a/.test(er) ? "error reading '" + f + "': Is a directory" : "cannot open '" + f + "' for reading: " + er) });
    if (o.f || o.F) { m.show("note", "tail -f now waits for new lines. Press Ctrl + C to stop it.\n"); yield { type: "wait", secs: 30, cmd: name + " " + a.join(" "), follow: true }; }
    return code;
  }
  cmd.head = function* (a, io) { return yield* ends(this, a, io, "head"); };
  cmd.tail = function* (a, io) { return yield* ends(this, a, io, "tail"); };
  cmd.wc = function* (a, io) {
    const p = opt(this, io, "wc", a, "lwcmL", { lines: "l", words: "w", bytes: "c", chars: "m" }); if (!p) { return 1; }
    const o = p.o, any = o.l || o.w || o.c || o.m || o.L, rows = [], m = this, files = p.args;
    const code = yield* this.inputs(files, io, "wc", function* (t, f, n) { rows.push([(t.match(/\n/g) || []).length, (t.match(/\S+/g) || []).length, n && n.s !== undefined ? n.s : L.bytes(t), Array.from(t).length, Math.max(0, ...t.split("\n").map((x) => x.length)), files.length ? f : ""]); });
    if (rows.length > 1) { rows.push([0, 1, 2, 3].map((k) => rows.reduce((s, r) => s + r[k], 0)).concat([Math.max(...rows.map((r) => r[4])), "total"])); }
    const ks = any ? [o.l && 0, o.w && 1, o.m && 3, o.c && 2, o.L && 4].filter((k) => typeof k === "number") : [0, 1, 2], biggest = rows.length ? Math.max(...rows.map((r) => r[2])) : 0;
    const w = ks.length === 1 && rows.length === 1 ? 1 : !files.length ? 7 : Math.max(String(files.length > 1 ? rows[rows.length - 1][2] : biggest).length, 1);
    rows.forEach((r) => io.out(ks.map((k) => pad(r[k], w)).join(" ") + (r[5] && r[5] !== "-" ? " " + r[5] : "") + "\n"));
    return m.w ? code : code;
  };
  const num = (t) => { const k = /^\s*(-?\d*\.?\d+|-?\d+)/.exec(t); return k ? Number(k[1]) : 0; };
  const big = (t) => { const k = /^\s*(-?\d*\.?\d+)([KMGT]?)/i.exec(t); return k ? Number(k[1]) * Math.pow(1024, " KMGT".indexOf((k[2] || " ").toUpperCase())) : 0; };
  cmd.sort = function* (a, io) {
    const keys = [], flags = {}, files = []; let sep = null, out = null;
    const letters = "nrufhbVR";
    for (let i = 0; i < a.length; i++) {
      const x = a[i];
      if (x === "--reverse") { flags.r = true; } else if (x === "--numeric-sort") { flags.n = true; } else if (x === "--unique") { flags.u = true; } else if (x[0] !== "-" || x === "-") { files.push(x); } else if (/^--/.test(x)) { return this.fail(io, "sort: unrecognized option '" + x + "'\nTry 'sort --help' for more information.", "Look at sort --help.", 2); } else {
        for (let j = 1; j < x.length; j++) { const c = x[j]; if (letters.includes(c)) { flags[c] = true; } else if (c === "k" || c === "t" || c === "o") { const v = x.slice(j + 1) || a[++i]; if (v === undefined) { return this.fail(io, "sort: option requires an argument -- '" + c + "'\nTry 'sort --help' for more information.", c === "k" ? "-k needs the number of the column: -k3" : "-" + c + " needs a value.", 2); } if (c === "t") { sep = v === "\\t" ? "\t" : v; if (sep.length !== 1) { return this.fail(io, "sort: multi-character tab '" + v + "'", "-t takes one sign, such as -t,", 2); } } else if (c === "o") { out = v; } else { const k = /^(\d+)(?:\.(\d+))?([a-zA-Z]*)(?:,(\d+)(?:\.\d+)?([a-zA-Z]*))?$/.exec(v); if (!k) { return this.fail(io, "sort: invalid number at field start: invalid count at start of '" + v + "'", "-k needs the number of the column.", 2); } const f = {}; for (const y of k[3] + (k[5] || "")) { f[y] = true; } keys.push({ a: Number(k[1]), b: k[4] ? Number(k[4]) : 0, f: Object.keys(f).length ? f : null }); } break; } else if ((L.REAL.sort || "").includes(c)) { this.show("note", "sort -" + c + " works on a real computer, but not on the practice computer.\n"); return 2; } else { return this.fail(io, "sort: invalid option -- '" + c + "'\nTry 'sort --help' for more information.", "sort has no option -" + c + ".", 2); } }
      }
    }
    let all = []; const code = yield* this.inputs(files, io, "sort", function* (t) { all = all.concat(lines(t)); }, { code: 2, msg: (f, er) => (/^Is a/.test(er) ? "read failed: " + f + ": Is a directory" : "cannot read: " + f + ": " + er) });
    if (code && files.length === 1) { return code; }
    const part = (l, k) => { if (sep) { const f = l.split(sep); return f.slice(k.a - 1, k.b || undefined).join(sep); } const f = l.match(/\s*\S+/g) || []; return f.slice(k.a - 1, k.b || undefined).join(""); };
    const by = (x, y, f) => (f.n ? num(x) - num(y) : f.h ? big(x) - big(y) : f.V ? x.localeCompare(y, "en", { numeric: true }) : f.f ? L.compare(x.toLowerCase(), y.toLowerCase()) : L.compare(f.b ? x.trim() : x, f.b ? y.trim() : y));
    const cmp = (x, y, full) => { if (keys.length) { for (const k of keys) { const f = k.f || flags, d = by(part(x, k), part(y, k), f); if (d) { return f.r ? -d : d; } } } else { const d = by(x, y, flags); if (d) { return flags.r ? -d : d; } } if (!full || flags.u) { return 0; } const d = L.compare(x, y); return flags.r ? -d : d; };
    all = all.map((l, i) => [l, i]).sort((x, y) => cmp(x[0], y[0], true) || x[1] - y[1]).map((x) => x[0]);
    if (flags.u) { all = all.filter((l, i) => !i || cmp(all[i - 1], l, false) !== 0); }
    const t = all.map((l) => l + "\n").join("");
    if (out) { const er = this.write(out, t); if (er) { return this.fail(io, "sort: open failed: " + out + ": " + er, this.pathTip(out, er), 2); } } else { io.out(t); }
    return code;
  };
  cmd.uniq = function* (a, io) {
    const p = opt(this, io, "uniq", a, "cdui", { count: "c", repeated: "d", unique: "u", "ignore-case": "i" }); if (!p) { return 1; }
    const o = p.o, out = [];
    const code = yield* this.inputs(p.args.slice(0, 1), io, "uniq", function* (t) { let n = 0, was = null; const same = (x, y) => (o.i ? x.toLowerCase() === y.toLowerCase() : x === y), end = () => { if (was !== null && !(o.d && n < 2) && !(o.u && n > 1)) { out.push((o.c ? pad(n, 7) + " " : "") + was + "\n"); } }; lines(t).forEach((l) => { if (was !== null && same(l, was)) { n++; } else { end(); was = l; n = 1; } }); end(); });
    if (p.args[1]) { this.write(p.args[1], out.join("")); } else { io.out(out.join("")); }
    return code;
  };
  function ranges(v) { const r = []; for (const x of v.split(",")) { const k = /^(\d*)(-?)(\d*)$/.exec(x); if (!k || (!k[1] && !k[3]) || k[1] === "0") { return null; } r.push([Number(k[1] || 1), k[2] ? Number(k[3] || Infinity) : Number(k[1])]); } return (n) => r.some((x) => n >= x[0] && n <= x[1]); }
  cmd.cut = function* (a, io) {
    const p = opt(this, io, "cut", a, "d:f:c:b:s", { delimiter: "d", fields: "f", characters: "c", "only-delimited": "s" }); if (!p) { return 1; }
    const o = p.o, v = o.f !== undefined ? o.f : o.c !== undefined ? o.c : o.b;
    if (v === undefined) { return this.fail(io, "cut: you must specify a list of bytes, characters, or fields\nTry 'cut --help' for more information.", "Say which column: cut -d, -f2 file"); }
    const d = o.d === undefined ? "\t" : o.d; if (d.length !== 1) { return this.fail(io, "cut: the delimiter must be a single character\nTry 'cut --help' for more information.", "-d takes one sign, such as -d, or -d' '"); }
    const inR = ranges(v); if (!inR) { return this.fail(io, "cut: invalid field value '" + v + "'\nTry 'cut --help' for more information.", "-f takes numbers from 1, such as -f2 or -f1,3"); }
    const m = this; let joined = false;
    const code = yield* this.inputs(p.args, io, "cut", function* (t) { lines(t).forEach((l) => { if (o.f === undefined) { io.out(Array.from(l).filter((c, i) => inR(i + 1)).join("") + "\n"); return; } if (!l.includes(d)) { if (!o.s) { io.out(l + "\n"); } return; } joined = true; io.out(l.split(d).filter((c, i) => inR(i + 1)).join(d) + "\n"); }); });
    if (o.f !== undefined && !joined && io.tty && !code && !m.tip) { m.tip = "The sign " + (d === "\t" ? "Tab" : d === " " ? "space" : d) + " is not in these lines, so cut shows them whole. -d says which sign is between the columns."; }
    return code;
  };
  cmd.tr = function* (a, io) {
    const p = opt(this, io, "tr", a, "dscC", { delete: "d", "squeeze-repeats": "s", complement: "c" }); if (!p) { return 1; }
    const o = p.o, set = (t) => { let r = ""; t = t.replace(/\\(n|t|r|\\)/g, (x, c) => ({ n: "\n", t: "\t", r: "\r", "\\": "\\" }[c])); for (let i = 0; i < t.length; i++) { const k = /^\[:([a-z]+):\]/.exec(t.slice(i)); if (k && L.CLASS[k[1]]) { for (let c = 9; c < 127; c++) { if (new RegExp("[" + L.CLASS[k[1]] + "]").test(String.fromCharCode(c))) { r += String.fromCharCode(c); } } i += k[0].length - 1; } else if (t[i + 1] === "-" && t[i + 2] !== undefined) { for (let c = t.charCodeAt(i); c <= t.charCodeAt(i + 2); c++) { r += String.fromCharCode(c); } i += 2; } else { r += t[i]; } } return r; };
    if (!p.args.length) { return this.fail(io, "tr: missing operand\nTry 'tr --help' for more information.", "Say which characters to change, and into what: tr a-z A-Z"); }
    if (p.args.length === 1 && !o.d && !o.s) { return this.fail(io, "tr: missing operand after '" + p.args[0] + "'\nTwo strings must be given when translating.\nTry 'tr --help' for more information.", "tr needs two sets: the old characters and the new ones."); }
    if (p.args.length > 2 || (o.d && !o.s && p.args.length > 1)) { const x = p.args[o.d && !o.s ? 1 : 2]; return this.fail(io, "tr: extra operand '" + x + "'\n" + (o.d ? "Only one string may be given when deleting without squeezing repeats.\n" : "") + "Try 'tr --help' for more information.", "tr does not take a file name. Send the file in: tr a-z A-Z < " + x); }
    const s1 = set(p.args[0]), s2 = p.args[1] === undefined ? "" : set(p.args[1]), t = yield* this.all(io, "tr only reads from a pipe or from <, so it waits for you to type."), has = (c) => s1.includes(c) !== !!(o.c || o.C);
    let out = "", last = "";
    for (const c of t) { let x = c; if (o.d) { if (has(c)) { continue; } } else if (s2 && has(c)) { const k = o.c || o.C ? s2.length - 1 : s1.lastIndexOf(c); x = s2[Math.min(k, s2.length - 1)]; } if (o.s && x === last && (s2 && !o.d ? s2.includes(x) : o.d ? s2.includes(x) : has(x))) { continue; } out += x; last = x; }
    io.out(out);
  };
  cmd.tee = function* (a, io) {
    const p = opt(this, io, "tee", a, "a", { append: "a" }); if (!p) { return 1; }
    const t = yield* this.all(io, "tee reads from a pipe, so it waits for you to type."); let code = 0;
    io.out(t); p.args.forEach((f) => { const er = this.write(f, t, p.o.a); if (er) { code = this.fail(io, "tee: " + f + ": " + er, this.pathTip(f, er)); } });
    return code;
  };
  function changes(x, y) {   // the differences between two lists of lines: [{a, b, c, d}], lines a to b of x against c to d of y
    const n = x.length, m = y.length, T = []; for (let i = n; i >= 0; i--) { T[i] = []; for (let j = m; j >= 0; j--) { T[i][j] = i === n || j === m ? 0 : x[i] === y[j] ? T[i + 1][j + 1] + 1 : Math.max(T[i + 1][j], T[i][j + 1]); } }
    const out = []; let i = 0, j = 0;
    while (i < n || j < m) { if (i < n && j < m && x[i] === y[j]) { i++; j++; continue; } const a = i, c = j; while ((i < n || j < m) && !(i < n && j < m && x[i] === y[j])) { if (j >= m || (i < n && T[i + 1][j] >= T[i][j + 1])) { i++; } else { j++; } } out.push({ a: a, b: i, c: c, d: j }); }
    return out;
  }
  cmd.diff = function* (a, io) {
    const p = opt(this, io, "diff", a, "urqiwbByN", { unified: "u", recursive: "r", brief: "q", "side-by-side": "y" }, 2); if (!p) { return 2; }
    const o = p.o, m = this; let code = 0;
    if (p.args.length !== 2) { return this.fail(io, "diff: " + (p.args.length < 2 ? "missing operand after '" + (p.args[0] || "diff") + "'" : "extra operand '" + p.args[2] + "'") + "\ndiff: Try 'diff --help' for more information.", "diff needs two files.", 2); }
    const norm = (l) => { if (o.i) { l = l.toLowerCase(); } if (o.w) { l = l.replace(/\s+/g, ""); } if (o.b) { l = l.replace(/\s+/g, " ").trimEnd(); } return l; };
    const files = (f, g, x, y, head) => {
      if (x.s !== undefined || y.s !== undefined) { if (m.sizeOf(x) !== m.sizeOf(y)) { io.out("Binary files " + f + " and " + g + " differ\n"); code = 1; } return; }
      if (x.d === y.d) { return; }
      const X = lines(x.d), Y = lines(y.d), ch = changes(X.map(norm), Y.map(norm)); if (!ch.length) { return; } code = Math.max(code, 1);
      if (o.q) { io.out("Files " + f + " and " + g + " differ\n"); return; }
      if (head) { io.out("diff " + a.filter((z) => z[0] === "-").join(" ") + " " + f + " " + g + "\n"); }
      const r = (s, e) => (e - s > 1 ? s + 1 + "," + e : String(e - s ? s + 1 : s));
      if (o.u) {
        io.out("--- " + f + "\t" + L.strftime("%F %T.000000000 %z", x.m) + "\n+++ " + g + "\t" + L.strftime("%F %T.000000000 %z", y.m) + "\n");
        const hunks = []; ch.forEach((c) => { const h = hunks[hunks.length - 1]; if (h && c.a - h[h.length - 1].b <= 6) { h.push(c); } else { hunks.push([c]); } });
        hunks.forEach((h) => { const s = Math.max(0, h[0].a - 3), e = Math.min(X.length, h[h.length - 1].b + 3), s2 = Math.max(0, h[0].c - 3), e2 = Math.min(Y.length, h[h.length - 1].d + 3), q = (k, z) => (z - k === 1 ? String(k + 1) : (z - k ? k + 1 : k) + "," + (z - k)); io.out("@@ -" + q(s, e) + " +" + q(s2, e2) + " @@\n"); let k = s; h.forEach((c) => { while (k < c.a) { io.out(" " + X[k++] + "\n"); } while (k < c.b) { io.out("-" + X[k++] + "\n"); } for (let z = c.c; z < c.d; z++) { io.out("+" + Y[z] + "\n"); } }); while (k < e) { io.out(" " + X[k++] + "\n"); } });
        return;
      }
      ch.forEach((c) => { const t = c.a === c.b ? "a" : c.c === c.d ? "d" : "c"; io.out(r(c.a, c.b) + t + r(c.c, c.d) + "\n"); for (let k = c.a; k < c.b; k++) { io.out("< " + X[k] + "\n"); } if (t === "c") { io.out("---\n"); } for (let k = c.c; k < c.d; k++) { io.out("> " + Y[k] + "\n"); } });
    };
    const dirs = (f, g, x, y) => { const names = Array.from(new Set(Object.keys(x.c).concat(Object.keys(y.c)))).sort(L.compare); names.forEach((n) => { const s = x.c[n], t = y.c[n]; if (!s || !t) { io.out("Only in " + (s ? f : g) + ": " + n + "\n"); code = Math.max(code, 1); } else if (s.t === "d" && t.t === "d") { if (o.r) { dirs(f + "/" + n, g + "/" + n, s, t); } else { io.out("Common subdirectories: " + f + "/" + n + " and " + g + "/" + n + "\n"); } } else if (s.t === t.t) { files(f + "/" + n, g + "/" + n, s, t, true); } }); };
    const get = function* (f) { if (f === "-") { return { n: { t: "f", d: yield* m.all(io), m: m.now() } }; } return m.look(f); };
    const x = yield* get(p.args[0]), y = yield* get(p.args[1]);
    [x, y].forEach((l, i) => { if (l.error) { code = 2; this.fail(io, "diff: " + p.args[i] + ": " + l.error, this.pathTip(p.args[i], l.error)); } }); if (code) { return 2; }
    if (x.n.t === "d" && y.n.t === "d") { dirs(p.args[0].replace(/\/$/, ""), p.args[1].replace(/\/$/, ""), x.n, y.n); } else if (x.n.t === "d" || y.n.t === "d") { const inDir = x.n.t === "d" ? x.n.c[this.base(this.full(p.args[1]))] : y.n.c[this.base(this.full(p.args[0]))]; if (!inDir) { return this.fail(io, "diff: " + (x.n.t === "d" ? p.args[0] + "/" + p.args[1] : p.args[1] + "/" + p.args[0]) + ": No such file or directory", "Compare two files, or two folders with -r.", 2); } files(p.args[0], p.args[1], x.n.t === "d" ? inDir : x.n, y.n.t === "d" ? inDir : y.n); } else { files(p.args[0], p.args[1], x.n, y.n); }
    return code;
  };
  cmd.cmp = function* (a, io) { const x = this.look(a[0] || ""), y = this.look(a[1] || ""); if (x.error || y.error) { return this.fail(io, "cmp: " + (x.error ? a[0] : a[1]) + ": " + (x.error || y.error), null, 2); } if (this.textOf(x.n) === this.textOf(y.n)) { return 0; } io.out(a[0] + " " + a[1] + " differ\n"); return 1; };
  cmd.nl = function* (a, io) { let n = 0; return yield* this.inputs(a.filter((x) => x[0] !== "-"), io, "nl", function* (t) { lines(t).forEach((l) => io.out(l ? pad(++n, 6) + "\t" + l + "\n" : "       \n")); }); };
  cmd.rev = function* (a, io) { return yield* this.inputs(a, io, "rev", function* (t) { lines(t).forEach((l) => io.out(Array.from(l).reverse().join("") + "\n")); }); };
  cmd.seq = function* (a, io) { const v = a.map(Number); if (!a.length || v.some(isNaN)) { return this.fail(io, a.length ? "seq: invalid floating point argument: '" + a.find((x) => isNaN(Number(x))) + "'\nTry 'seq --help' for more information." : "seq: missing operand\nTry 'seq --help' for more information.", "seq 5 counts from 1 to 5. seq 2 6 counts from 2 to 6."); } const s = v.length > 1 ? v[0] : 1, st = v.length > 2 ? v[1] : 1, e = v[v.length - 1]; let k = 0; for (let i = s; st > 0 ? i <= e : i >= e; i += st) { io.out(i + "\n"); if (!st || k++ > 9999) { break; } } };
  cmd.xargs = function* (a, io) {
    let n = Infinity, rep = null, zero = false, i = 0; for (; i < a.length && a[i][0] === "-"; i++) { if (a[i] === "-n") { n = Number(a[++i]); } else if (/^-n\d+$/.test(a[i])) { n = Number(a[i].slice(2)); } else if (a[i] === "-I") { rep = a[++i]; } else if (a[i] === "-0") { zero = true; } else if (a[i] === "-r") { continue; } else { return this.fail(io, "xargs: invalid option -- '" + a[i].slice(1) + "'"); } }
    const t = yield* this.all(io), base = a.length > i ? a.slice(i) : ["echo"], sub = Object.assign({}, io, { in: { s: "", p: 0 } }); let code = 0;
    const items = zero ? t.split("\u0000").filter(Boolean) : rep ? lines(t) : (t.match(/"[^"]*"|'[^']*'|(?:\\.|\S)+/g) || []).map((x) => x.replace(/^(["'])(.*)\1$/, "$2").replace(/\\(.)/g, "$1"));
    if (rep) { for (const x of items) { if (yield* this.call(base.map((w) => w.split(rep).join(x)), sub)) { code = 123; } } return code; }
    for (let k = 0; k < items.length || k === 0; k += n) { if (!items.length) { break; } if (yield* this.call(base.concat(items.slice(k, k + n)), sub)) { code = 123; } if (n === Infinity) { break; } }
    return code;
  };
  cmd.paste = function* (a, io) { let d = "\t"; const fs = []; let s = false; for (let i = 0; i < a.length; i++) { if (a[i] === "-d") { d = a[++i]; } else if (/^-d./.test(a[i])) { d = a[i].slice(2); } else if (a[i] === "-s") { s = true; } else if (/^-sd/.test(a[i])) { s = true; d = a[i].slice(3) || a[++i]; } else { fs.push(a[i]); } } const all = [], code = yield* this.inputs(fs, io, "paste", function* (t) { all.push(lines(t)); }); if (s) { all.forEach((l) => io.out(l.join(d) + "\n")); } else { for (let i = 0; i < Math.max(0, ...all.map((l) => l.length)); i++) { io.out(all.map((l) => l[i] || "").join(d) + "\n"); } } return code; };
  cmd.column = function* (a, io) { let sep = null; const fs = []; for (let i = 0; i < a.length; i++) { if (a[i] === "-s") { sep = a[++i]; } else if (/^-s./.test(a[i])) { sep = a[i].slice(2); } else if (a[i][0] !== "-") { fs.push(a[i]); } } return yield* this.inputs(fs, io, "column", function* (t) { const r = lines(t).map((l) => (sep ? l.split(sep) : l.trim().split(/\s+/))), w = []; r.forEach((c) => c.forEach((x, i) => { w[i] = Math.max(w[i] || 0, x.length); })); r.forEach((c) => io.out(c.map((x, i) => (i === c.length - 1 ? x : x.padEnd(w[i]))).join("  ") + "\n")); }); };

  /* ---------- 4. sed ---------- */

  function sedScript(m, src, ere) {
    const out = []; let i = 0;
    const bad = (t, tip) => { throw { sed: "sed: -e expression #1, char " + Math.min(i + 1, src.length) + ": " + t, tip: tip }; };
    const ws = (re) => { while (i < src.length && re.test(src[i])) { i++; } };
    const until = (d) => { let t = ""; while (i < src.length && src[i] !== d) { if (src[i] === "\\" && src[i + 1] === d) { t += d === "|" || d === "+" ? d : src[i + 1]; i += 2; } else if (src[i] === "\\") { t += src[i] + (src[i + 1] || ""); i += 2; } else if (src[i] === "[" && d === "/") { const k = /^\[\^?\]?[^\]]*\]/.exec(src.slice(i)); if (k && !k[0].slice(1).includes("\n") && k[0].includes(d)) { t += k[0]; i += k[0].length; } else { t += src[i++]; } } else { t += src[i++]; } } if (i >= src.length) { return null; } i++; return t; };
    const addr = () => { if (/\d/.test(src[i] || "")) { const k = /^\d+/.exec(src.slice(i)); i += k[0].length; let st = 0; const q = /^~(\d+)/.exec(src.slice(i)); if (q) { i += q[0].length; st = Number(q[1]); } return { n: Number(k[0]), st: st }; } if (src[i] === "$") { i++; return { last: true }; } if (src[i] === "/") { i++; const t = until("/"); if (t === null) { bad("unterminated address regex", "A pattern stands between two slashes: /word/"); } let f = ""; if (src[i] === "I") { f = "i"; i++; } return { re: m.regex(t, ere, f) }; } return null; };
    const stack = [];
    while (i < src.length) {
      ws(/[\s;]/); if (i >= src.length) { break; }
      if (src[i] === "}") { const b = stack.pop(); if (!b) { bad("unexpected `}'"); } i++; continue; }
      const c = { a: addr() }; if (c.a && src[i] === ",") { i++; ws(/\s/); if (src[i] === "+") { i++; const k = /^\d+/.exec(src.slice(i)); i += k ? k[0].length : 0; c.plus = k ? Number(k[0]) : 0; c.b = { n: 0 }; } else { c.b = addr(); if (!c.b) { bad("unexpected `,'"); } } }
      ws(/\s/); if (src[i] === "!") { c.not = true; i++; ws(/\s/); }
      const k = src[i++]; c.k = k; const list = stack.length ? stack[stack.length - 1].list : out;
      if (k === undefined) { bad("missing command", "After the line numbers comes a letter: p to show, d to delete."); }
      if (k === "{") { c.list = []; list.push(c); stack.push(c); continue; }
      if (k === "s" || k === "y") {
        const d = src[i++], x = until(d), y = x === null ? null : until(d); if (x === null || y === null) { bad("unterminated `" + k + "' command", "s needs three slashes: s/old/new/"); }
        if (k === "y") { const u = Array.from(x), v = Array.from(y); if (u.length !== v.length) { bad("strings for `y' command are different lengths"); } c.map = {}; u.forEach((z, n) => { c.map[z] = v[n]; }); } else {
          const f = /^[gpiIw0-9]*/.exec(src.slice(i))[0]; i += f.length; c.g = f.includes("g"); c.p = f.includes("p"); c.nth = Number((/\d+/.exec(f) || [0])[0]); c.re = m.regex(x, ere, "g" + (/[iI]/.test(f) ? "i" : "")); c.to = y;
          ws(/[ \t]/); if (i < src.length && !/[;\n}]/.test(src[i])) { bad("unknown option to `s'", "After the last slash come letters such as g. If the text has a / in it, write \\/ or use another sign: s|old|new|"); }
        }
      } else if (/[aic]/.test(k)) { ws(/[ \t]/); if (src[i] === "\\") { i++; ws(/\s/); } const e = src.indexOf("\n", i); c.text = src.slice(i, e === -1 ? src.length : e); i = e === -1 ? src.length : e; if (!c.text) { bad("expected \\ after `a', `c' or `i'"); } } else if (/[pdq=nNGhHgxPD]/.test(k)) { if (/[NGhHgxPD]/.test(k)) { throw { sed: null }; } ws(/[ \t]/); if (i < src.length && !/[;\n}]/.test(src[i])) { bad("extra characters after command", "The letter " + k + " ends this part. Put the whole script in quotes."); } } else { i--; bad("unknown command: `" + k + "'", "The script must start with a line number, a pattern or a letter such as s. Is it in quotes?"); }
      list.push(c);
    }
    if (stack.length) { bad("unmatched `{'"); }
    return out;
  }
  cmd.sed = function* (a, io) {
    let quiet = false, ere = false, place = null, scripts = []; const files = [], m = this;
    for (let i = 0; i < a.length; i++) {
      const x = a[i];
      if (x === "-n" || x === "--quiet" || x === "--silent") { quiet = true; } else if (x === "-E" || x === "-r") { ere = true; } else if (x === "-e") { scripts.push(a[++i] || ""); } else if (/^-i/.test(x)) { place = x.slice(2); } else if (/^--in-place/.test(x)) { place = (x.split("=")[1] || ""); } else if (x === "-ne") { quiet = true; scripts.push(a[++i] || ""); } else if (x === "-En" || x === "-nE") { quiet = ere = true; } else if (x === "-Ei") { ere = true; place = ""; } else if (x === "-ni") { quiet = true; place = ""; } else if (x[0] === "-" && x.length > 1) { return this.fail(io, "sed: invalid option -- '" + x[1] + "'\nUsage: sed [OPTION]... {script-only-if-no-other-script} [input-file]...", "sed works here with -n, -i, -i.bak, -e and -E."); } else { files.push(x); }
    }
    if (!scripts.length) { if (!files.length) { return this.fail(io, "Usage: sed [OPTION]... {script-only-if-no-other-script} [input-file]...", "First the script in quotes, then the file: sed 's/old/new/' file"); } scripts = [files.shift()]; }
    let prog; try { prog = sedScript(this, scripts.join("\n"), ere); } catch (e) { if (e && e.sed) { return this.fail(io, e.sed, e.tip); } if (e && e.sed === null) { this.show("note", "This sed command works on a real computer, but not on the practice computer.\n"); return 1; } if (e && e.re) { return this.fail(io, "sed: -e expression #1, char " + scripts[0].length + ": " + e.re, "The pattern has a sign that is special. Put \\ before it."); } throw e; }
    if (place !== null && !files.length) { return this.fail(io, "sed: no input files", "-i changes a file, so it needs the name of one."); }
    const run = (t) => {
      const cut = t && !/\n$/.test(t), ls = lines(t); let out = "", quit = false; const on = new Map();
      const hit = (x, l, n) => (x.last ? n === ls.length : x.re ? (x.re.lastIndex = 0, x.re.test(l)) : x.st ? n >= x.n && (n - x.n) % x.st === 0 : n === x.n);
      const active = (c, l, n) => { let r; if (!c.a) { r = true; } else if (!c.b) { r = hit(c.a, l, n); } else if (on.has(c)) { r = true; const e = on.get(c); if (c.plus !== undefined ? n >= e : c.b.n ? n >= c.b.n : hit(c.b, l, n)) { on.delete(c); if (c.b.n && n > c.b.n) { r = hit(c.a, l, n); } } } else { r = hit(c.a, l, n); if (r) { if (c.plus !== undefined) { if (c.plus) { on.set(c, n + c.plus); } } else if (!(c.b.n && c.b.n <= n)) { on.set(c, 0); } } } return r !== !!c.not; };
      for (let n = 1; n <= ls.length && !quit; n++) {
        let l = ls[n - 1], dead = false, tail = "";
        const go = (list) => { for (const c of list) { if (dead || quit === 2) { return; } if (!active(c, l, n)) { continue; } if (c.k === "{") { go(c.list); } else if (c.k === "p") { out += l + "\n"; } else if (c.k === "d") { dead = true; } else if (c.k === "q") { quit = 2; } else if (c.k === "=") { out += n + "\n"; } else if (c.k === "a") { tail += c.text + "\n"; } else if (c.k === "i") { out += c.text + "\n"; } else if (c.k === "c") { out += c.text + "\n"; dead = true; } else if (c.k === "y") { l = Array.from(l).map((z) => (c.map[z] === undefined ? z : c.map[z])).join(""); } else if (c.k === "s") { let k = 0, did = false; c.re.lastIndex = 0; l = l.replace(c.re, (...g) => { k++; const end = typeof g[g.length - 1] === "object" ? g.length - 3 : g.length - 2; if (c.nth ? (c.g ? k < c.nth : k !== c.nth) : !c.g && k > 1) { return g[0]; } did = true; return c.to.replace(/\\([1-9&nt\\\/])|&|\\(.)/g, (w, e, z) => (w === "&" ? g[0] : e === "&" ? "&" : e === "n" ? "\n" : e === "t" ? "\t" : e === "\\" ? "\\" : e === "/" ? "/" : e ? (Number(e) < end ? g[Number(e)] || "" : "") : z)); }); if (did && c.p) { out += l + "\n"; } } } };
        go(prog); if (!dead && !quiet) { out += l + (n === ls.length && cut ? "" : "\n"); } out += tail;
      }
      return out;
    };
    if (place !== null) { let code = 0; files.forEach((f) => { const l = this.look(f), er = l.error || (l.n.t === "d" ? "dir" : !this.can(l.n, 4) ? "Permission denied" : ""); if (er) { code = this.fail(io, er === "dir" ? "sed: couldn't edit " + f + ": not a regular file" : "sed: can't read " + f + ": " + er, this.pathTip(f, er === "dir" ? "Is a directory" : er), 2); return; } const was = this.textOf(l.n); if (place) { const e2 = this.write(place.includes("*") ? place.replace("*", f) : f + place, was); if (e2) { code = this.fail(io, "sed: couldn't open file " + f + place + ": " + e2); return; } } const e3 = this.write(f, run(was)); if (e3) { code = this.fail(io, "sed: couldn't open temporary file ./sedXk2: " + e3, "You may not change files here.", 4); } else if (!place && was !== this.textOf(this.node(f))) { m.warn = "sed -i changed " + f + " for good. On a real computer, -i.bak keeps a copy of the old file."; } }); return code; }
    let all = ""; const code = yield* this.inputs(files, io, "sed", function* (t) { all += t && !/\n$/.test(t) && files.length > 1 ? t + "\n" : t; }, { code: 2, msg: (f, er) => (/^Is a/.test(er) ? "couldn't edit " + f + ": not a regular file" : "can't read " + f + ": " + er) });
    io.out(run(all)); return code;
  };

  /* ---------- 5. awk ---------- */

  function awkParse(m, src) {
    const T = []; let i = 0;
    const bad = (near) => { throw { awk: near }; };
    const KEY = new Set(["BEGIN", "END", "print", "printf", "if", "else", "while", "for", "in", "next", "exit", "delete", "do", "break", "continue", "function", "getline"]);
    while (i < src.length) {
      const c = src[i], p = T[T.length - 1];
      if (c === " " || c === "\t" || c === "\r") { i++; continue; } if (c === "\\" && src[i + 1] === "\n") { i += 2; continue; } if (c === "#") { while (i < src.length && src[i] !== "\n") { i++; } continue; }
      if (c === "\n") { T.push({ t: "nl" }); i++; continue; }
      if (c === "\"") { let s = ""; i++; while (i < src.length && src[i] !== "\"") { if (src[i] === "\\") { const d = src[i + 1]; s += d === "n" ? "\n" : d === "t" ? "\t" : d === "\\" ? "\\" : d === "\"" ? "\"" : d === "/" ? "/" : "\\" + d; i += 2; } else { s += src[i++]; } } if (i >= src.length) { bad("\""); } i++; T.push({ t: "str", v: s }); continue; }
      const num1 = /^(\d+\.?\d*|\.\d+)([eE][-+]?\d+)?/.exec(src.slice(i)); if (num1) { T.push({ t: "num", v: Number(num1[0]) }); i += num1[0].length; continue; }
      const w = /^[A-Za-z_]\w*/.exec(src.slice(i)); if (w) { i += w[0].length; T.push(KEY.has(w[0]) ? { t: w[0] } : { t: "name", v: w[0], call: src[i] === "(" }); continue; }
      if (c === "/" && (!p || !(p.t === "num" || p.t === "str" || p.t === "name" || p.t === ")" || p.t === "]" || p.t === "$"))) { let s = ""; i++; while (i < src.length && src[i] !== "/") { if (src[i] === "\\" && src[i + 1] === "/") { s += "/"; i += 2; } else { s += src[i] === "\\" ? src[i++] + (src[i++] || "") : src[i++]; } } if (i >= src.length) { bad("/"); } i++; T.push({ t: "re", v: s }); continue; }
      const o = /^(\+\+|--|\+=|-=|\*=|\/=|%=|\^=|==|!=|<=|>=|&&|\|\||!~|>>|[-+*\/%^!<>=~?:;,{}()\[\]$|])/.exec(src.slice(i)); if (!o) { bad(c); } T.push({ t: o[0] }); i += o[0].length;
    }
    T.push({ t: "end" }); let k = 0;
    const is = (...x) => x.includes(T[k].t), need = (x) => { if (T[k].t !== x) { bad(T[k].v !== undefined ? T[k].v : T[k].t === "end" ? "end of file" : T[k].t); } return T[k++]; }, nl = () => { while (is("nl", ";")) { k++; } }, onlyNl = () => { while (is("nl")) { k++; } };
    const block = () => { need("{"); const b = []; nl(); while (!is("}")) { b.push(stmt()); nl(); } k++; return { s: "block", b: b }; };
    const body = () => { onlyNl(); if (is(";")) { k++; return { s: "block", b: [] }; } return is("{") ? block() : stmt(); };
    const simple = () => {
      if (is("print", "printf")) { const s = T[k++].t; let args = [], paren = false; if (is("(")) { let d = 0, j = k; do { if (T[j].t === "(") { d++; } if (T[j].t === ")") { d--; } j++; } while (d && T[j - 1].t !== "end"); if (["nl", ";", "}", ">", ">>", "|", "end"].includes(T[j].t)) { paren = true; k++; } } if (!is("nl", ";", "}", "end", ">", ">>", "|")) { args.push(expr(!paren)); while (is(",")) { k++; onlyNl(); args.push(expr(!paren)); } } if (paren) { need(")"); } const r = { s: s, args: args }; if (is(">", ">>")) { r.op = T[k++].t; r.to = concat(true); } else if (is("|")) { throw { awkNot: true }; } return r; }
      if (is("delete")) { k++; const n = need("name").v; if (is("[")) { k++; const e = subs(); return { s: "del", n: n, e: e }; } return { s: "delall", n: n }; }
      return { s: "expr", e: expr() };
    };
    const stmt = () => {
      if (is("{")) { return block(); }
      if (is("if")) { k++; need("("); const c = expr(); need(")"); const a = body(); const at = k; nl(); if (is("else")) { k++; return { s: "if", c: c, a: a, b: body() }; } k = at; return { s: "if", c: c, a: a }; }
      if (is("while")) { k++; need("("); const c = expr(); need(")"); return { s: "while", c: c, b: body() }; }
      if (is("do")) { k++; const b = body(); nl(); need("while"); need("("); const c = expr(); need(")"); return { s: "do", c: c, b: b }; }
      if (is("for")) { k++; need("("); if (T[k].t === "name" && T[k + 1].t === "in" && T[k + 2].t === "name" && T[k + 3].t === ")") { const v = T[k].v, n = T[k + 2].v; k += 4; return { s: "forin", v: v, n: n, b: body() }; } const a = is(";") ? null : simple(); need(";"); const c = is(";") ? null : expr(); need(";"); const z = is(")") ? null : simple(); need(")"); return { s: "for", a: a, c: c, z: z, b: body() }; }
      if (is("next", "break", "continue")) { return { s: T[k++].t }; } if (is("exit")) { k++; return { s: "exit", e: is("nl", ";", "}", "end") ? null : expr() }; }
      if (is("function", "getline")) { throw { awkNot: true }; }
      const s = simple(); if (!is("nl", ";", "}", "end")) { bad(T[k].v !== undefined ? T[k].v : T[k].t); } return s;
    };
    const subs = () => { let e = expr(); while (is(",")) { k++; e = { e: "cat", a: { e: "cat", a: e, b: { e: "str", v: "\u001c" } }, b: expr() }; } need("]"); return e; };
    const expr = (noGt) => { const c = or(noGt); if (is("?")) { k++; const a = expr(noGt); need(":"); return { e: "?", c: c, a: a, b: expr(noGt) }; } if (is("=", "+=", "-=", "*=", "/=", "%=", "^=")) { if (!/^(var|field|idx)$/.test(c.e)) { bad(T[k].t); } const op = T[k++].t; onlyNl(); return { e: "set", l: c, op: op, r: expr(noGt) }; } return c; };
    const left = (sub, ops) => (noGt) => { let a = sub(noGt); while (is(...ops)) { const op = T[k++].t; onlyNl(); a = { e: op, a: a, b: sub(noGt) }; } return a; };
    const or = (g) => left(and, ["||"])(g), and = (g) => left(inn, ["&&"])(g);
    const inn = (g) => { let a = match(g); while (is("in")) { k++; a = { e: "in", a: a, n: need("name").v }; } return a; };
    const match = (g) => { let a = rel(g); while (is("~", "!~")) { const op = T[k++].t; a = { e: op, a: a, b: rel(g) }; } return a; };
    const rel = (g) => { const a = concat(g); if (is("<", "<=", "==", "!=", ">=") || (is(">") && !g)) { const op = T[k++].t; return { e: op, a: a, b: concat(g) }; } return a; };
    const concat = (g) => { let a = add(g); while (is("num", "str", "name", "$", "(", "!", "-", "+", "++", "--", "re") && !(is("-", "+") )) { a = { e: "cat", a: a, b: add(g) }; } return a; };
    const add = left((g) => mul(g), ["+", "-"]), mul = left((g) => un(g), ["*", "/", "%"]);
    const un = (g) => { if (is("!")) { k++; return { e: "!", a: un(g) }; } if (is("-")) { k++; return { e: "neg", a: un(g) }; } if (is("+")) { k++; return { e: "pos", a: un(g) }; } return pow(g); };
    const pow = (g) => { const a = post(); if (is("^")) { k++; return { e: "^", a: a, b: un(g) }; } return a; };
    const post = () => { if (is("++", "--")) { const op = T[k++].t; return { e: "pre", op: op, l: prim() }; } const a = prim(); if (is("++", "--") && /^(var|field|idx)$/.test(a.e)) { return { e: "post", op: T[k++].t, l: a }; } return a; };
    const prim = () => {
      const x = T[k];
      if (is("num")) { k++; return { e: "num", v: x.v }; } if (is("str")) { k++; return { e: "str", v: x.v }; } if (is("re")) { k++; return { e: "re", re: m.regex(x.v, true), src: x.v }; }
      if (is("$")) { k++; if (is("++", "--")) { return { e: "field", a: post() }; } return { e: "field", a: prim() }; }
      if (is("(")) { k++; const e = expr(); need(")"); return { e: "paren", a: e }; } if (is("-")) { k++; return { e: "neg", a: prim() }; } if (is("!")) { k++; return { e: "!", a: prim() }; }
      if (is("name")) { k++; if (x.call || (x.v === "length" && is("("))) { need("("); const args = []; if (!is(")")) { args.push(expr()); while (is(",")) { k++; args.push(expr()); } } need(")"); return { e: "call", n: x.v, args: args }; } if (x.v === "length") { return { e: "call", n: "length", args: [] }; } if (is("[")) { k++; return { e: "idx", n: x.v, a: subs() }; } return { e: "var", n: x.v }; }
      return bad(x.t === "end" ? "end of file" : x.t === "nl" ? "newline" : x.t);
    };
    const rules = []; nl();
    while (!is("end")) { const r = {}; if (is("function")) { throw { awkNot: true }; } if (is("BEGIN", "END")) { r.w = T[k++].t; if (!is("{")) { bad("newline"); } } else if (!is("{")) { r.c = expr(); if (is(",")) { k++; onlyNl(); r.c2 = expr(); } } if (is("{")) { r.b = block(); } rules.push(r); if (!is("end", "nl", ";") && !r.b) { bad(T[k].v !== undefined ? T[k].v : T[k].t); } nl(); }
    return rules;
  }
  const isNum = (s) => /^\s*[-+]?(\d+\.?\d*|\.\d+)([eE][-+]?\d+)?\s*$/.test(s);
  const showNum = (n) => (Number.isInteger(n) ? String(n) : String(Number(n.toPrecision(6))));
  function format(f, args) { let i = 0; return f.replace(/%(-?)(0?)(\d*)(?:\.(\d+))?([sdifcgex%])/g, (all, l, z, w, p, k) => { if (k === "%") { return "%"; } let v = args[i++]; v = v === undefined ? "" : v; const n = typeof v === "number" ? v : parseFloat(v) || 0; let s = k === "s" ? (typeof v === "number" ? showNum(v) : String(v)) : k === "d" || k === "i" ? String(Math.trunc(n)) : k === "f" ? n.toFixed(p === undefined ? 6 : Number(p)) : k === "c" ? (typeof v === "number" ? String.fromCharCode(v) : String(v).charAt(0)) : k === "x" ? Math.trunc(n).toString(16) : showNum(n); if (k === "s" && p !== undefined) { s = s.slice(0, Number(p)); } return l ? s.padEnd(Number(w)) : s.padStart(Number(w || 0), z && k !== "s" ? "0" : " "); }); }
  cmd.awk = function* (a, io) {
    const V = { FS: " ", OFS: " ", ORS: "\n", NR: 0, NF: 0, FNR: 0, FILENAME: "", SUBSEP: "\u001c", RS: "\n" }, A = {}, m = this; let i = 0, prog = null;
    for (; i < a.length; i++) { const x = a[i]; if (x === "-F") { V.FS = a[++i]; } else if (/^-F./.test(x)) { V.FS = x.slice(2); } else if (x === "-v") { const k = /^(\w+)=([^]*)$/.exec(a[++i] || ""); if (k) { V[k[1]] = { s: k[2] }; } } else if (x === "-f") { const l = this.look(a[++i] || ""); if (l.error) { return this.fail(io, "awk: can't open file " + a[i], this.pathTip(a[i], l.error), 2); } prog = this.textOf(l.n); } else if (/^-./.test(x)) { return this.fail(io, "awk: unknown option " + x + " ignored", "awk works here with -F and -v.", 2); } else { break; } }
    if (V.FS === "\\t" || V.FS === "t") { V.FS = "\t"; } if (V.FS === undefined) { return this.fail(io, "awk: option requires an argument -- F", "-F needs the sign between the columns: -F,", 2); }
    if (prog === null) { if (i >= a.length) { return this.fail(io, "Usage: awk [ -F fs ][ -v var=value ][ prog | -f progfile ][ file ... ]", "First the script in single quotes, then the file: awk '{print $1}' file", 2); } prog = a[i++]; }
    let rules; try { rules = awkParse(this, prog); } catch (e) { if (e && e.awkNot) { this.show("note", "This part of awk works on a real computer, but not on the practice computer.\n"); return 2; } if (e && (e.awk !== undefined || e.re)) { return this.fail(io, "awk: line 1: syntax error at or near " + (e.awk || e.re), /^\{print \}?$/.test(prog.trim()) || /\{print\s*,/.test(prog) || /print\s+\d/.test(prog) && !/'/.test(this.current ? this.current.line : "'") ? "Use single quotes round the script. In double quotes, the shell replaces $1 before awk sees it." : "Check the brackets { }, the quotes and the commas.", 2); } throw e; }
    let F = [""]; const files = a.slice(i), outs = {};
    const str = (v) => (v === undefined || v === null ? "" : typeof v === "object" ? v.s : typeof v === "number" ? showNum(v) : v), num2 = (v) => (typeof v === "number" ? v : v === undefined || v === null ? 0 : parseFloat(str(v)) || 0);
    const strnum = (v) => typeof v === "number" || v === undefined || (typeof v === "object" && v !== null && isNum(v.s)), truth = (v) => (typeof v === "number" ? v !== 0 : v === undefined ? false : typeof v === "object" ? (isNum(v.s) ? Number(v.s) !== 0 : v.s !== "") : v !== "");
    const splitBy = (t, fs) => { if (fs === " ") { const r = t.trim(); return r ? r.split(/\s+/) : []; } if (t === "") { return []; } return fs.length === 1 && fs !== " " ? t.split(fs) : t.split(m.regex(fs, true)); };
    const setLine = (t) => { F = [t].concat(splitBy(t, str(V.FS))); V.NF = F.length - 1; }, rebuild = () => { F[0] = F.slice(1).join(str(V.OFS)); };
    const get = (l) => { if (l.e === "var") { return V[l.n]; } if (l.e === "field") { const n = num2(ev(l.a)); if (n < 0) { throw { awkRun: "attempt to access field " + n }; } return F[n] === undefined ? undefined : { s: F[n] }; } const x = A[l.n] = A[l.n] || new Map(), key = str(ev(l.a)); if (!x.has(key)) { x.set(key, undefined); } return x.get(key); };
    const put = (l, v) => { if (l.e === "var") { V[l.n] = v; if (l.n === "NF") { F.length = num2(v) + 1; for (let z = 1; z < F.length; z++) { F[z] = F[z] || ""; } rebuild(); } } else if (l.e === "field") { const n = num2(ev(l.a)); if (n === 0) { setLine(str(v)); } else { while (F.length <= n) { F.push(""); } F[n] = str(v); V.NF = F.length - 1; rebuild(); } } else { const x = A[l.n] = A[l.n] || new Map(); x.set(str(ev(l.a)), v); } return v; };
    const test = (r, t) => { const re = r.e === "re" ? r.re : m.regex(str(ev(r)), true); re.lastIndex = 0; return re.test(t); };
    const ev = (e) => {
      switch (e.e) {
        case "num": case "str": return e.v; case "re": return e.re.test(F[0]) ? 1 : 0; case "paren": return ev(e.a); case "var": case "field": case "idx": return get(e);
        case "cat": return str(ev(e.a)) + str(ev(e.b)); case "+": return num2(ev(e.a)) + num2(ev(e.b)); case "-": return num2(ev(e.a)) - num2(ev(e.b)); case "*": return num2(ev(e.a)) * num2(ev(e.b)); case "^": return Math.pow(num2(ev(e.a)), num2(ev(e.b)));
        case "/": case "%": { const x = num2(ev(e.a)), y = num2(ev(e.b)); if (y === 0) { throw { awkRun: "division by zero" + (e.e === "%" ? " in %" : "") }; } return e.e === "/" ? x / y : x % y; }
        case "neg": return -num2(ev(e.a)); case "pos": return num2(ev(e.a)); case "!": return truth(ev(e.a)) ? 0 : 1; case "&&": return truth(ev(e.a)) && truth(ev(e.b)) ? 1 : 0; case "||": return truth(ev(e.a)) || truth(ev(e.b)) ? 1 : 0;
        case "?": return truth(ev(e.c)) ? ev(e.a) : ev(e.b); case "in": return A[e.n] && A[e.n].has(str(ev(e.a))) ? 1 : 0; case "~": return test(e.b, str(ev(e.a))) ? 1 : 0; case "!~": return test(e.b, str(ev(e.a))) ? 0 : 1;
        case "<": case "<=": case "==": case "!=": case ">=": case ">": { const x = ev(e.a), y = ev(e.b); let d; if (strnum(x) && strnum(y)) { d = num2(x) - num2(y); } else { const s = str(x), t = str(y); d = s === t ? 0 : s < t ? -1 : 1; } return { "<": d < 0, "<=": d <= 0, "==": d === 0, "!=": d !== 0, ">=": d >= 0, ">": d > 0 }[e.e] ? 1 : 0; }
        case "set": { const r = ev(e.r); if (e.op === "=") { return put(e.l, r); } const x = num2(get(e.l)), y = num2(r); return put(e.l, e.op === "+=" ? x + y : e.op === "-=" ? x - y : e.op === "*=" ? x * y : e.op === "/=" ? x / y : e.op === "%=" ? x % y : Math.pow(x, y)); }
        case "pre": return put(e.l, num2(get(e.l)) + (e.op === "++" ? 1 : -1)); case "post": { const x = num2(get(e.l)); put(e.l, x + (e.op === "++" ? 1 : -1)); return x; }
        case "call": return call(e);
      }
      return "";
    };
    const call = (e) => {
      const g = e.args, s = (n) => str(ev(g[n])), n = (k) => num2(ev(g[k]));
      switch (e.n) {
        case "length": if (!g.length) { return Array.from(F[0]).length; } if (g[0].e === "var" && A[g[0].n]) { return A[g[0].n].size; } return Array.from(s(0)).length;
        case "toupper": return s(0).toUpperCase(); case "tolower": return s(0).toLowerCase(); case "int": return Math.trunc(n(0)); case "sqrt": return Math.sqrt(n(0)); case "index": return s(0).indexOf(s(1)) + 1; case "sprintf": return format(s(0), g.slice(1).map((x) => { const v = ev(x); return typeof v === "number" ? v : str(v); })); case "rand": return (m.seed = (m.seed * 7919 + 104729) % 32768) / 32768; case "srand": return 0;
        case "substr": { const t = s(0), from = Math.round(n(1)), len = g[2] ? Math.round(n(2)) : Infinity, b = Math.max(from, 1), z = Math.min(from + len, t.length + 1); return z > b ? t.slice(b - 1, z - 1) : ""; }
        case "split": { const t = s(0), name = g[1].n, fs = g[2] ? (g[2].e === "re" ? null : s(2)) : str(V.FS), r = fs === null ? t.split(g[2].re) : splitBy(t, fs); A[name] = new Map(); r.forEach((x, k) => A[name].set(String(k + 1), { s: x })); return r.length; }
        case "match": { const r = (g[1].e === "re" ? g[1].re : m.regex(s(1), true)).exec(s(0)); V.RSTART = r ? r.index + 1 : 0; V.RLENGTH = r ? r[0].length : -1; return V.RSTART; }
        case "sub": case "gsub": { const re = g[0].e === "re" ? m.regex(g[0].src, true, e.n === "gsub" ? "g" : "") : m.regex(s(0), true, e.n === "gsub" ? "g" : ""), to = s(1), l = g[2] || { e: "field", a: { e: "num", v: 0 } }; let k = 0; const r = str(get(l)).replace(re, (w) => { k++; return to.replace(/\\&|&/g, (x) => (x === "&" ? w : "&")); }); if (k) { put(l, r); } return k; }
      }
      throw { awkRun: "function " + e.n + " never defined" };
    };
    let steps = 0;
    const write = (s, t) => { if (!s.to) { io.out(t); return; } const f = str(ev(s.to)); if (!outs[f]) { m.write(f, "", s.op === ">>"); outs[f] = 1; } m.write(f, t, true); };
    const run = (s) => {
      if (++steps > 200000) { throw { stopped: true }; }
      switch (s.s) {
        case "block": s.b.forEach(run); break; case "expr": ev(s.e); break; case "print": write(s, (s.args.length ? s.args.map((x) => str(ev(x))).join(str(V.OFS)) : F[0]) + str(V.ORS)); break; case "printf": { const v = s.args.map((x) => { const y = ev(x); return typeof y === "number" ? y : str(y); }); write(s, format(str(v[0]), v.slice(1))); break; }
        case "if": if (truth(ev(s.c))) { run(s.a); } else if (s.b) { run(s.b); } break;
        case "while": case "do": case "for": { if (s.a) { run(s.a); } let first = s.s === "do"; for (;;) { if (!first && s.c && !truth(ev(s.c))) { break; } first = false; if (++steps > 200000) { throw { stopped: true }; } try { run(s.b); } catch (e) { if (e === "break") { break; } if (e !== "continue") { throw e; } } if (s.z) { run(s.z); } } break; }
        case "forin": for (const key of Array.from((A[s.n] || new Map()).keys())) { V[s.v] = { s: key }; try { run(s.b); } catch (e) { if (e === "break") { break; } if (e !== "continue") { throw e; } } } break;
        case "del": if (A[s.n]) { A[s.n].delete(str(ev(s.e))); } break; case "delall": A[s.n] = new Map(); break; case "next": case "break": case "continue": throw s.s; case "exit": throw { awkExit: s.e ? num2(ev(s.e)) : 0 };
      }
    };
    let code = 0, out = false; const on = new Set();
    const line = (t) => { V.NR++; V.FNR++; setLine(t); rules.forEach((r) => { if (r.w) { return; } let ok = !r.c; if (r.c2) { if (on.has(r)) { ok = true; if (truth(ev(r.c2))) { on.delete(r); } } else if (truth(ev(r.c))) { ok = true; if (!truth(ev(r.c2))) { on.add(r); } } } else if (r.c) { ok = truth(ev(r.c)); } if (ok) { if (r.b) { run(r.b); } else { io.out(F[0] + str(V.ORS)); } } }); };
    try {
      rules.filter((r) => r.w === "BEGIN").forEach((r) => run(r.b));
      if (rules.some((r) => r.w !== "BEGIN")) { code = yield* this.inputs(files, io, "awk", function* (t, f) { V.FILENAME = f === "-" ? "" : f; V.FNR = 0; for (const l of lines(t)) { try { line(l); } catch (e) { if (e !== "next") { throw e; } } } }, { code: 2, msg: (f, er) => "cannot open \"" + f + "\" (" + er + ")" }); }
    } catch (e) { if (e && e.awkExit !== undefined) { code = e.awkExit; out = true; } else if (e && (e.awkRun || e.re)) { return this.fail(io, "awk: " + (e.awkRun || e.re), e.awkRun && /zero/.test(e.awkRun) ? "You cannot divide by 0. Was there any line that fitted?" : null, 2); } else { throw e; } }
    try { if (!code || out) { rules.filter((r) => r.w === "END").forEach((r) => run(r.b)); } } catch (e) { if (e && e.awkExit !== undefined) { code = e.awkExit; } else if (e && e.awkRun) { return this.fail(io, "awk: " + e.awkRun, "You cannot divide by 0. Was there any line that fitted?", 2); } else { throw e; } }
    return code;
  };
  cmd.gawk = cmd.awk; cmd.mawk = cmd.awk;
  L.add(cmd);
}(typeof window !== "undefined" ? window : globalThis));
