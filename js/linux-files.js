/* The practice computer of the Linux courses: commands of the shell, and commands for files. Load js/linux-run.js first.
   Each command is a generator: function* (args, io, name), with this = the machine. It writes with io.out and io.err and returns
   the exit status (nothing = 0). this.fail(io, error, tip) shows an error and a hint in plain words.

   Parts of this file:
   1. Small commands of the shell: echo, cd, type, alias, export, set, read, test, source, jobs...
   2. Facts: date, whoami, uname, history, man
   3. Looking: ls, file, cat, less, nano, find, du, df, tree, stat
   4. Changing: mkdir, touch, cp, mv, rm, ln, chmod, chown
   5. Archives: tar, gzip, zip */
(function (G) {
  "use strict";
  const L = G.LinuxRun || require("./linux-run.js"), opt = L.options, pad = L.pad, padEnd = L.padEnd, shq = L.shq, DAY = L.DAY;
  Object.assign(L.REAL, { ls: "ABCDfGgHIkLmNnopqQsTuUvwxXZ", cp: "abdHlLPstuxZ", mv: "bfStTuZ", rm: "dI", cat: "AbeEtTuv", mkdir: "Z", touch: "acdhrt", less: "aAbBcCdDeEfFgGhiIjJkKLmMnoOpPqQrRsStTuUVwWxXyz", du: "BDHkLlmPStxX0", df: "aBHiklPtTx", date: "fIrRs", chmod: "f", chown: "fhHLP", tar: "ArudkOmpPUWjJaTX", ln: "bdiLnPrtTv", find: "", tree: "", uname: "iop", file: "iLz", grep: "abBCdDhHIqLmPsTuUxyZz", sort: "bdgiMRVcCmosSz", history: "anrwps", gzip: "nNqrStv" });
  const sh = {}, cmd = {};

  /* ---------- 1. The shell ---------- */

  const ESC = (t) => { let end = false; const s = t.replace(/\\(n|t|\\|a|r|e|c|0[0-7]{0,3}|033\[[\d;]*m)/g, (a, c, at) => { if (end) { return ""; } if (c === "c") { end = at; return "\u0000"; } return c === "n" ? "\n" : c === "t" ? "\t" : c === "\\" ? "\\" : c === "r" ? "\r" : c === "a" || c === "e" || c[0] === "0" ? "" : c; }); return end === false ? s : s.split("\u0000")[0]; };
  sh.echo = function* (a, io) {
    let nl = true, e = false, i = 0;
    while (/^-[neE]+$/.test(a[i] || "")) { if (a[i].includes("n")) { nl = false; } if (a[i].includes("e")) { e = true; } i++; }
    const t = a.slice(i).join(" ");
    if (this.emptyVar && !t.trim() && this.sh.interactive) { this.tip = "$" + this.emptyVar + " has no value yet. Variable names need the same capitals each time."; }
    this.emptyVar = null;
    io.out((e ? ESC(t) : t) + (nl ? "\n" : ""));
  };
  sh.printf = function* (a, io) {
    if (!a.length) { return this.fail(io, "printf: usage: printf [-v var] format [arguments]", "printf needs a text first."); }
    const f = a[0], rest = a.slice(1); let out = "", guard = 0;
    do { out += ESC(f).replace(/%(-?)(0?)(\d*)(?:\.(\d+))?([sdifcxb%])/g, (all, l, z, w, p, k) => { if (k === "%") { return "%"; } let v = rest.length ? rest.shift() : k === "s" || k === "b" || k === "c" ? "" : "0"; if (k === "d" || k === "i") { v = String(Math.trunc(Number(v) || 0)); } else if (k === "f") { v = (Number(v) || 0).toFixed(p === undefined ? 6 : Number(p)); } else if (k === "x") { v = (Number(v) || 0).toString(16); } else if (p !== undefined) { v = v.slice(0, Number(p)); } return l ? v.padEnd(Number(w)) : v.padStart(Number(w || 0), z ? "0" : " "); }); } while (rest.length && /%[^%]/.test(f) && guard++ < 999);
    io.out(out);
  };
  sh.true = function* () { return 0; }; sh.false = function* () { return 1; }; sh[":"] = sh.true;
  sh.pwd = function* (a, io) { io.out(this.cwd + "\n"); };
  sh.cd = function* (a, io) {
    a = a.filter((x) => x !== "--" && x !== "-P" && x !== "-L");
    if (a.length > 1) { return this.fail(io, this.who() + "cd: too many arguments", "cd takes one name. A name with a space needs quotes: cd \"" + a.join(" ") + "\""); }
    let to = a.length ? a[0] : this.getVar("HOME") || L.HOME;
    if (to === "") { return 0; }
    if (to === "-") { if (!this.oldcwd) { return this.fail(io, this.who() + "cd: OLDPWD not set", "cd - goes back to the last folder, but you have not moved yet."); } to = this.oldcwd; io.out(to + "\n"); }
    const l = this.look(to);
    if (l.error) { return this.fail(io, this.who() + "cd: " + to + ": " + l.error, this.pathTip(to, l.error)); }
    if (l.n.t !== "d") { return this.fail(io, this.who() + "cd: " + to + ": Not a directory", to + " is a file. cd goes into folders. To read a file, use cat " + to); }
    if (!this.can(l.n, 1)) { return this.fail(io, this.who() + "cd: " + to + ": Permission denied", "This folder is closed to you."); }
    this.oldcwd = this.cwd; this.cwd = l.f;
  };
  sh.exit = function* (a) { throw { exit: a.length ? Number(a[0]) & 255 : this.sh.last }; };
  sh.logout = sh.exit;
  sh.return = function* (a, io) { if (this.sh.interactive && !this.sh.depth && !this.sh.sourcing) { return this.fail(io, "bash: return: can only `return' from a function or sourced script", "return only works inside a function."); } throw { ret: a.length ? Number(a[0]) & 255 : this.sh.last }; };
  sh.break = function* (a) { throw { brk: Number(a[0]) || 1 }; };
  sh.continue = function* (a) { throw { cont: Number(a[0]) || 1 }; };
  sh.shift = function* (a) { const n = a.length ? Number(a[0]) : 1; if (n > this.sh.args.length) { return 1; } this.sh.args = this.sh.args.slice(n); };
  const assign = (x) => /^([A-Za-z_]\w*)(?:=([^]*))?$/.exec(x);
  sh.local = function* (a, io) {
    if (!this.sh.locals) { return this.fail(io, this.who() + "local: can only be used in a function", "local only works inside a function."); }
    for (const x of a) { const m = assign(x); if (!m) { return this.fail(io, this.who() + "local: `" + x + "': not a valid identifier"); } if (!(m[1] in this.sh.locals)) { this.sh.locals[m[1]] = this.sh.vars[m[1]] || null; } delete this.sh.vars[m[1]]; if (m[2] !== undefined) { this.setVar(m[1], m[2]); } else { this.setVar(m[1], ""); } }
  };
  sh.export = function* (a, io) {
    if (!a.length || a[0] === "-p") { Object.keys(this.sh.vars).filter((k) => this.sh.vars[k].x).sort().forEach((k) => io.out("declare -x " + k + "=\"" + this.sh.vars[k].v + "\"\n")); return 0; }
    let code = 0;
    a.forEach((x) => { const m = assign(x); if (!m) { code = this.fail(io, this.who() + "export: `" + x + "': not a valid identifier", x === "=" || /^=/.test(x) ? "Do not put spaces round the = sign." : "A variable name has letters, numbers and _ only. It does not start with a number, and here it has no $ sign."); return; } const o = this.sh.vars[m[1]]; if (m[2] !== undefined) { this.setVar(m[1], m[2], true); } else if (o) { o.x = true; } });
    return code;
  };
  sh.declare = function* (a, io) { const f = a.filter((x) => x[0] === "-"), r = a.filter((x) => x[0] !== "-"); r.forEach((x) => { const m = assign(x); if (m && m[2] !== undefined) { this.setVar(m[1], m[2], f.includes("-x")); if (f.includes("-r")) { this.sh.vars[m[1]].ro = true; } } }); if (f.includes("-p")) { r.forEach((x) => { if (this.sh.vars[x]) { io.out("declare -- " + x + "=\"" + this.sh.vars[x].v + "\"\n"); } }); } };
  sh.readonly = function* (a) { a.forEach((x) => { const m = assign(x); if (m) { if (m[2] !== undefined) { this.setVar(m[1], m[2]); } if (this.sh.vars[m[1]]) { this.sh.vars[m[1]].ro = true; } } }); };
  sh.unset = function* (a, io) { for (const x of a) { if (x === "-f" || x === "-v") { continue; } if (/^\$/.test(x)) { return this.fail(io, this.who() + "unset: `" + x + "': not a valid identifier", "unset takes the name without the $ sign."); } const v = this.sh.vars[x]; if (v && v.ro) { return this.fail(io, this.who() + "unset: " + x + ": cannot unset: readonly variable"); } delete this.sh.vars[x]; delete this.sh.funcs[x]; } };
  sh.set = function* (a, io) {
    if (!a.length) { Object.keys(this.sh.vars).sort().forEach((k) => io.out(k + "=" + shq(this.sh.vars[k].v) + "\n")); return 0; }
    const N = { e: "errexit", u: "nounset", x: "xtrace", f: "noglob", C: "noclobber", n: "noexec", v: "verbose" };
    for (let i = 0; i < a.length; i++) {
      const m = /^([-+])([a-zA-Z]*)$/.exec(a[i]);
      if (a[i] === "--") { this.sh.args = a.slice(i + 1); return 0; }
      if (!m) { this.sh.args = a.slice(i); return 0; }
      for (const c of m[2]) { if (c === "o") { const n = a[++i]; if (!n) { Object.keys(N).map((k) => N[k]).concat("pipefail").sort().forEach((k) => io.out(padEnd(k, 15) + "\t" + (this.sh.opts[k] ? "on" : "off") + "\n")); return 0; } if (!/^(errexit|nounset|xtrace|noglob|noclobber|pipefail|noexec|verbose)$/.test(n)) { return this.fail(io, this.who() + "set: " + n + ": invalid option name"); } this.sh.opts[n] = m[1] === "-"; } else if (N[c]) { this.sh.opts[N[c]] = m[1] === "-"; } else { return this.fail(io, this.who() + "set: -" + c + ": invalid option", null, 2); } }
    }
  };
  sh.shopt = function* () { return 0; }; sh.trap = function* () { return 0; };
  sh.alias = function* (a, io) {
    const show = (k) => io.out("alias " + k + "='" + this.sh.alias[k].replace(/'/g, "'\\''") + "'\n");
    if (!a.length) { Object.keys(this.sh.alias).sort().forEach(show); return 0; }
    let code = 0;
    a.forEach((x) => { const k = x.indexOf("="); if (k > 0) { this.sh.alias[x.slice(0, k)] = x.slice(k + 1); } else if (this.sh.alias[x] !== undefined) { show(x); } else { code = this.fail(io, this.who() + "alias: " + x + ": not found", a.length > 1 ? "Write it with no spaces round = and with quotes: alias name='command'" : "There is no alias with this name."); } });
    return code;
  };
  sh.unalias = function* (a, io) { let code = 0; a.forEach((x) => { if (x === "-a") { this.sh.alias = {}; } else if (this.sh.alias[x] === undefined) { code = this.fail(io, this.who() + "unalias: " + x + ": not found", "Type alias to see the names."); } else { delete this.sh.alias[x]; } }); return code; };
  sh.type = function* (a, io) {
    let code = 0; const t = a[0] === "-t"; if (t || a[0] === "-a") { a = a.slice(1); }
    a.forEach((x) => {
      if (this.sh.alias[x] !== undefined) { io.out(t ? "alias\n" : x + " is aliased to `" + this.sh.alias[x] + "'\n"); } else if (/^(if|then|else|elif|fi|for|while|until|do|done|case|esac|\{|\}|!|\[\[|function|in)$/.test(x)) { io.out(t ? "keyword\n" : x + " is a shell keyword\n"); } else if (this.sh.funcs[x]) { io.out(t ? "function\n" : x + " is a function\n"); } else if (L.BUILTIN.has(x)) { io.out(t ? "builtin\n" : x + " is a shell builtin\n"); } else { const w = this.which(x); if (w.error) { code = t ? 1 : this.fail(io, this.who() + "type: " + x + ": not found", "No command has this name."); } else { io.out(t ? "file\n" : x + " is " + w.f + "\n"); } }
    });
    return code;
  };
  sh.source = function* (a, io, name) {
    if (!a.length) { return this.fail(io, this.who() + name + ": filename argument required", "Name the file: source ~/.bashrc", 2); }
    const l = this.look(a[0]), er = l.error || (l.n.t === "d" ? "Is a directory" : !this.can(l.n, 4) ? "Permission denied" : "");
    if (er) { return this.fail(io, this.who() + a[0] + ": " + er, this.pathTip(a[0], er)); }
    const s = this.sh, was = s.interactive, args = s.args, n = s.name, so = s.sourcing; if (a.length > 1) { s.args = a.slice(1); } s.sourcing = true; s.interactive = false; s.name = a[0];
    try { return yield* this.runText(this.textOf(l.n), io, a[0]); } catch (e) { if (e && e.ret !== undefined) { return e.ret; } throw e; } finally { s.interactive = was; s.args = args; s.name = n; s.sourcing = so; }
  };
  sh["."] = sh.source;
  sh.eval = function* (a, io) { return yield* this.runText(a.join(" "), io, "bash"); };
  sh.read = function* (a, io) {
    let prompt = "", raw = false, secret = false, i = 0, many = 0;
    for (; i < a.length && /^-./.test(a[i]); i++) { const f = a[i].slice(1); for (let j = 0; j < f.length; j++) { if (f[j] === "r") { raw = true; } else if (f[j] === "s") { secret = true; } else if (f[j] === "p" || f[j] === "n" || f[j] === "t" || f[j] === "d") { const v = f.slice(j + 1) || a[++i]; if (f[j] === "p") { prompt = v || ""; } if (f[j] === "n") { many = Number(v); } break; } else { return this.fail(io, this.who() + "read: -" + f[j] + ": invalid option", null, 2); } } }
    const names = a.slice(i), cut0 = io.in && io.in.cut;
    const bad = names.find((n) => !/^[A-Za-z_]\w*$/.test(n));
    if (bad !== undefined) { return this.fail(io, this.who() + "read: `" + bad + "': not a valid identifier", /^\$/.test(bad) ? "read takes the name without the $ sign." : / /.test(bad) || prompt === "" ? "The question goes after -p, in quotes. The name of the variable comes last." : "A variable name has letters, numbers and _ only."); }
    let l = yield* this.line(io, io.in ? "" : prompt, { secret: secret });
    if (l === null) { (names.length ? names : ["REPLY"]).forEach((n) => this.setVar(n, "")); return 1; }
    if (io.in) { io.in.cut = cut0; } else if (secret) { /* the line break is shown by the window */ }
    if (many) { l = l.slice(0, many); }
    if (!raw) { l = l.replace(/\\(.)/g, "$1"); }
    const end = io.in && io.in.p >= io.in.s.length && !/\n$/.test(io.in.s) ? 1 : 0;
    if (!names.length) { this.setVar("REPLY", l); return end; }
    const ifs = this.getVar("IFS") === undefined ? " \t\n" : this.getVar("IFS"), ws = Array.from(ifs).filter((c) => /\s/.test(c)).join(""), trim = (t) => { let x = 0, y = t.length; while (x < y && ws.includes(t[x])) { x++; } while (y > x && ws.includes(t[y - 1])) { y--; } return t.slice(x, y); };
    let rest = trim(l);
    names.forEach((n, k) => {
      if (k === names.length - 1) { this.setVar(n, trim(rest)); return; }
      let j = 0; while (j < rest.length && !ifs.includes(rest[j])) { j++; }
      this.setVar(n, rest.slice(0, j));
      let s = j; while (s < rest.length && ws.includes(rest[s])) { s++; } if (s < rest.length && ifs.includes(rest[s]) && !ws.includes(rest[s])) { s++; while (s < rest.length && ws.includes(rest[s])) { s++; } }
      rest = rest.slice(s);
    });
    return end;
  };
  sh.test = function* (a, io, name) {
    const w = this.who() + (name === "[" ? "[: " : "test: ");
    a = a.slice();
    if (name === "[") { if (a.pop() !== "]") { return this.fail(io, this.who() + "[: missing `]'", "Put a space before the ] at the end.", 2); } }
    const self = this; let i = 0;
    const or = () => { let v = and(); while (a[i] === "-o") { i++; const b = and(); v = v || b; } return v; };
    const and = () => { let v = not(); while (a[i] === "-a") { i++; const b = not(); v = v && b; } return v; };
    const not = () => { if (a[i] === "!" && a.length - i > 1) { i++; return !not(); } if (a[i] === "(") { i++; const v = or(); i++; return v; } return prim(); };
    const two = /^(=|==|!=|<|>|-(eq|ne|lt|le|gt|ge|nt|ot))$/;
    const prim = () => {
      if (i >= a.length) { return false; }
      if (a.length - i >= 3 && two.test(a[i + 1])) { const v = self.testTwo(a[i], a[i + 1], a[i + 2]); i += 3; return v; }
      if (/^-[a-zA-Z]$/.test(a[i]) && i + 1 < a.length) { const v = self.testOne(a[i], a[i + 1]); if (v === null) { throw { bad: a[i] + ": unary operator expected" }; } i += 2; return v; }
      if (a.length - i >= 2 && two.test(a[i]) ) { throw { bad: a[i] + ": unary operator expected", empty: true }; }
      if (a.length - i === 2 && two.test(a[i + 1])) { throw { bad: a[i] + ": unary operator expected", empty: true }; }
      return a[i++] !== "";
    };
    try { const v = or(); if (i < a.length) { throw { bad: a.length > 3 && !/^-/.test(a[i]) ? "too many arguments" : a[i] + ": binary operator expected" }; } return v ? 0 : 1; } catch (e) {
      if (e && e.badInt !== undefined) { return this.fail(io, w + e.badInt + ": integer expression expected", "-eq, -gt and friends compare whole numbers. \"" + e.badInt + "\" is not one. Use = for text.", 2); }
      if (e && e.bad) { return this.fail(io, w + e.bad, e.empty ? "One side is empty. Put quotes round the variable: \"$name\"" : e.bad === "too many arguments" ? "A value has spaces in it. Put quotes round the variable: \"$name\"" : "Check the spaces and signs between [ and ].", 2); }
      throw e;
    }
  };
  sh["["] = sh.test;
  sh.umask = function* (a, io) { if (!a.length) { io.out(this.umask.toString(8).padStart(4, "0") + "\n"); } else if (/^[0-7]{1,4}$/.test(a[0])) { this.umask = parseInt(a[0], 8); } else { return this.fail(io, this.who() + "umask: " + a[0] + ": invalid symbolic mode operator"); } };
  sh.history = function* (a, io) { if (a[0] === "-c") { this.history = []; return 0; } const h = this.history.map((x, i) => pad(i + 1, 5) + "  " + x.line.replace(/\n/g, "; ") + "\n"); io.out(h.slice(/^\d+$/.test(a[0] || "") ? -Number(a[0]) : 0).join("")); };
  const jobOf = (m, x) => { const js = m.sh.jobs; if (!x || x === "%%" || x === "%+" || x === "%") { return js[js.length - 1]; } if (x === "%-") { return js[js.length - 2]; } const k = x.replace(/^%/, ""); return js.find((j) => String(j.n) === k) || js.find((j) => j.cmd.startsWith(k)); };
  L.jobOf = jobOf;
  sh.jobs = function* (a, io) { this.sh.jobs.forEach((j) => { if (j.st === "Running" && j.end <= this.now()) { j.st = "Done"; } io.out(this.jobLine(j) + "\n"); if (j.st === "Done") { j.gone = true; } }); this.sh.jobs = this.sh.jobs.filter((j) => !j.gone); };
  sh.fg = function* (a, io) {
    const j = jobOf(this, a[0]); if (!j || j.st === "Done") { return this.fail(io, "bash: fg: " + (a[0] || "current") + ": no such job", "Type jobs to see what is in the background."); }
    io.out(j.cmd + "\n"); this.sh.jobs.splice(this.sh.jobs.indexOf(j), 1); this.w.procs = this.w.procs.filter((p) => p.pid !== j.pid);
    yield { type: "wait", secs: j.st === "Stopped" ? j.left : Math.max(1, Math.round((j.end - this.now()) / 1000)), cmd: j.cmd, pid: j.pid };
  };
  sh.bg = function* (a, io) { const j = jobOf(this, a[0]); if (!j) { return this.fail(io, "bash: bg: " + (a[0] || "current") + ": no such job", "Type jobs to see them. Ctrl + Z stops a program first."); } if (j.st !== "Stopped") { return this.fail(io, "bash: bg: job " + j.n + " already in background"); } j.st = "Running"; j.end = this.now() + j.left * 1000; io.out("[" + j.n + "]+ " + j.cmd + " &\n"); };
  sh.wait = function* () { const left = Math.max(0, ...this.sh.jobs.filter((j) => j.st === "Running").map((j) => j.end - this.now())); if (left > 0) { yield { type: "wait", secs: Math.ceil(left / 1000), cmd: "wait" }; } };
  sh.disown = function* () { this.sh.jobs = []; };
  cmd.sleep = function* (a, io) {
    if (!a.length) { return this.fail(io, "sleep: missing operand\nTry 'sleep --help' for more information.", "Say how many seconds: sleep 5"); }
    let s = 0; for (const x of a) { const m = /^(\d*\.?\d+)([smhd]?)$/.exec(x); if (!m) { return this.fail(io, "sleep: invalid time interval '" + x + "'\nTry 'sleep --help' for more information.", "sleep needs a number, such as 5."); } s += Number(m[1]) * { "": 1, s: 1, m: 60, h: 3600, d: 86400 }[m[2]]; }
    yield { type: "wait", secs: s, cmd: "sleep " + a.join(" ") };
  };
  cmd.nohup = function* (a, io) { if (!a.length) { return this.fail(io, "nohup: missing operand\nTry 'nohup --help' for more information."); } if (io.tty) { io.err("nohup: ignoring input and appending output to 'nohup.out'\n"); const er = this.write("nohup.out", "", true), n = this.node("nohup.out"); if (!er && n) { io = Object.assign({}, io, { out: (t) => { n.d += t; }, tty: false }); } } return yield* this.call(a, io); };
  cmd.env = function* (a, io) { let i = 0; const sets = []; while (/^[A-Za-z_]\w*=/.test(a[i] || "")) { sets.push(assign(a[i++])); } if (i < a.length) { const old = Object.assign({}, this.sh.vars); sets.forEach((m) => this.setVar(m[1], m[2], true)); try { return yield* this.call(a.slice(i), io); } finally { this.sh.vars = old; } } Object.keys(this.sh.vars).filter((k) => this.sh.vars[k].x).forEach((k) => io.out(k + "=" + this.sh.vars[k].v + "\n")); sets.forEach((m) => io.out(m[1] + "=" + m[2] + "\n")); io.out("PWD=" + this.cwd + "\n"); };
  cmd.printenv = function* (a, io) { if (!a.length) { return yield* cmd.env.call(this, a, io); } let c = 0; a.forEach((k) => { const v = this.sh.vars[k]; if (v && v.x) { io.out(v.v + "\n"); } else { c = 1; } }); return c; };
  cmd.bash = function* (a, io, name) {
    const o = {}; let i = 0;
    for (; i < a.length && /^-/.test(a[i]); i++) { if (a[i] === "-c") { const t = a[i + 1] || "", r = { t: "f", mode: 0o755, u: this.user, g: this.user, d: t, m: 0 }; return yield* this.script(r, a[i + 2] || "bash", a.slice(i + 3), io, o); } if (a[i] === "--version") { io.out("GNU bash, version 5.3.0(1)-release (x86_64-pc-linux-gnu)\n"); return 0; } for (const c of a[i].slice(1)) { const N = { x: "xtrace", e: "errexit", u: "nounset", n: "noexec" }; if (!N[c]) { return this.fail(io, "bash: -" + c + ": invalid option", null, 2); } o[N[c]] = true; } }
    if (i >= a.length) { if (io.in) { return yield* this.script({ t: "f", mode: 0o755, u: this.user, g: this.user, d: yield* this.all(io), m: 0 }, "bash", [], io, o); } this.show("note", "A new shell starts inside this one. Here you stay in the same one.\n"); return 0; }
    const l = this.look(a[i]), er = l.error || (l.n.t === "d" ? "Is a directory" : "");
    if (er) { return this.fail(io, name + ": " + a[i] + ": " + er, this.pathTip(a[i], er), 127); }
    return yield* this.script({ t: "f", mode: l.n.mode, u: l.n.u, g: l.n.g, d: this.textOf(l.n).replace(/^#![^\n]*/, "#"), s: l.n.s, m: 0 }, a[i], a.slice(i + 1), io, o);
  };
  cmd.sh = cmd.bash;
  cmd.clear = function* (a, io) { if (io.tty) { this.screen = []; } }; cmd.reset = cmd.clear;
  cmd.which = function* (a, io) { let c = 0; a.forEach((x) => { const w = this.which(x); if (w.error) { c = 1; } else { io.out(w.f + "\n"); } }); if (c && io.tty && !this.tip) { this.tip = "which shows nothing when it finds no program file. Commands that are part of the shell, such as cd, have no file: use type for them."; } return c; };

  /* ---------- 2. Facts ---------- */

  cmd.whoami = function* (a, io) { io.out(this.user + "\n"); };
  cmd.hostname = function* (a, io) { if (a[0] === "-I") { io.out("192.168.1.24 \n"); return 0; } if (a.length) { return this.fail(io, "hostname: you must be root to change the host name", "hostname alone shows the name."); } io.out(this.w.host + "\n"); };
  cmd.uname = function* (a, io) {
    const p = opt(this, io, "uname", a, "asrnmv", { all: "a", "kernel-release": "r", "kernel-name": "s", nodename: "n", machine: "m" }); if (!p) { return 1; }
    if (p.args.length) { return this.fail(io, "uname: extra operand '" + p.args[0] + "'\nTry 'uname --help' for more information."); }
    const V = { s: "Linux", n: this.w.host, r: "7.0.0-15-generic", v: "#15-Ubuntu SMP PREEMPT_DYNAMIC Fri May 21 10:12:04 UTC 2027", m: "x86_64" }, o = p.o;
    const ks = o.a ? ["s", "n", "r", "v", "m"] : ["s", "n", "r", "v", "m"].filter((k) => o[k]);
    io.out((ks.length ? ks : ["s"]).map((k) => V[k]).concat(o.a ? ["GNU/Linux"] : []).join(" ") + "\n");
  };
  cmd.date = function* (a, io) {
    let utc = false, f = "%a %b %e %H:%M:%S %Z %Y", when = this.now();
    for (let i = 0; i < a.length; i++) {
      const x = a[i];
      if (x === "-u" || x === "--utc" || x === "--universal") { utc = true; } else if (x[0] === "+") { f = x.slice(1); } else if (x === "-d" || /^--date=/.test(x)) {
        const t = x === "-d" ? a[++i] || "" : x.slice(7), m = /^(?:(\d+|next|last) )?(day|week|month|year)s?( ago)?$/.exec(t), iso = /^(\d{4})-(\d\d)-(\d\d)(?:[ T](\d\d):(\d\d))?$/.exec(t);
        if (t === "yesterday") { when -= DAY; } else if (t === "tomorrow") { when += DAY; } else if (t === "now" || t === "today") { /* now */ } else if (iso) { when = Date.UTC(+iso[1], +iso[2] - 1, +iso[3], +(iso[4] || 0), +(iso[5] || 0)); if (!utc && L.strftime("%Z", when) === "BST") { when -= 3600000; } } else if (m) { const n = (m[1] === "next" ? 1 : m[1] === "last" ? -1 : Number(m[1] || 1)) * (m[3] ? -1 : 1), d = new Date(when); if (m[2] === "day") { d.setUTCDate(d.getUTCDate() + n); } if (m[2] === "week") { d.setUTCDate(d.getUTCDate() + 7 * n); } if (m[2] === "month") { d.setUTCMonth(d.getUTCMonth() + n); } if (m[2] === "year") { d.setUTCFullYear(d.getUTCFullYear() + n); } when = d.getTime(); } else { return this.fail(io, "date: invalid date '" + t + "'", "Write the date as 2027-06-14, or a word such as yesterday."); }
      } else if (/^-/.test(x)) { if (!opt(this, io, "date", [x], "u")) { return 1; } } else { return this.fail(io, /^\d+$/.test(x) ? "date: cannot set date: Operation not permitted" : "date: invalid date '" + x + "'", x[0] === "%" ? "Put a + before the format: date +" + x : "date alone shows the date. A format starts with +, such as +%F"); }
    }
    io.out(L.strftime(f, when, utc) + "\n");
  };
  sh.help = function* (a, io) {
    if (!a.length) { io.out("These shell commands are part of Bash. Type 'help name' to find out more about one.\n\n" + this.columns(Array.from(L.BUILTIN).filter((x) => /^[a-z]/.test(x) && this.helpText(x)).sort())); return 0; }
    const t = L.BUILTIN.has(a[0]) && this.helpText(a[0]);
    if (!t) { return this.fail(io, "bash: help: no help topics match '" + a[0] + "'.  Try 'help help' or 'man -k " + a[0] + "' or 'info " + a[0] + "'.", L.COMMANDS[a[0]] ? a[0] + " is a program, not a part of Bash. Use " + a[0] + " --help or man " + a[0] : "No command has this name."); }
    io.out(a[0] + ": " + t.replace(/^Usage: /, ""));
  };
  cmd.man = function* (a, io) {
    a = a.filter((x) => !/^\d$/.test(x));
    if (!a.length) { return this.fail(io, "What manual page do you want?\nFor example, try 'man man'.", "Name a command: man ls"); }
    const n = a[a.length - 1], t = this.manText && this.manText(n);
    if (!t) { return this.fail(io, "No manual entry for " + n, L.COMMANDS[n] ? "The practice computer has no page for " + n + ". Try " + n + " --help" : "Check the name of the command.", 16); }
    if (!io.tty) { io.out(t); return 0; }
    yield { type: "app", app: "man", title: "Manual page " + n + "(1)", text: t };
  };

  /* ---------- 3. Looking ---------- */

  const bits = (n) => { const r = (b) => (b & 4 ? "r" : "-") + (b & 2 ? "w" : "-") + (b & 1 ? "x" : "-"); let t = r(n.mode >> 6) + r(n.mode >> 3) + r(n.mode); if (n.mode & 0o1000) { t = t.slice(0, 8) + (n.mode & 1 ? "t" : "T"); } return (n.t === "d" ? "d" : n.t === "l" ? "l" : n.dev ? "c" : "-") + t; };
  L.bits = bits;
  const stamp = (m, ms) => { const now = m.now(); return L.strftime(ms > now - 183 * DAY && ms <= now + 1000 ? "%b %e %H:%M" : "%b %e  %Y", ms); };
  cmd.ls = function* (a, io) {
    const p = opt(this, io, "ls", a, "laAhtrRdS1iFs", { all: "a", "almost-all": "A", "human-readable": "h", reverse: "r", recursive: "R", directory: "d", size: "s", classify: "F", color: "0" , "group-directories-first": "9" }, 2); if (!p) { return 2; }
    const o = p.o, m = this, names = p.args.length ? p.args : ["."], tty = io.tty, out = []; let code = 0;
    const mark = (n) => (o.F ? (n.t === "d" ? "/" : n.t === "l" ? "@" : n.mode & 0o111 ? "*" : "") : "");
    const order = (list) => { list.sort((x, y) => (o.t ? y.n.m - x.n.m : o.S ? m.sizeOf(y.n) - m.sizeOf(x.n) : 0) || L.compare(x.name, y.name)); if (o.r) { list.reverse(); } return list; };
    const blocks = (n) => (n.t === "l" ? 0 : n.t === "d" ? 4 : Math.ceil(m.sizeOf(n) / 4096) * 4);
    const show = (list, total) => {
      const quote = tty && list.some((x) => shq(x.name)[0] === "'" || shq(x.name)[0] === "\""), nm = (x) => (tty ? (quote && !/^['"]/.test(shq(x.name)) ? " " : "") + shq(x.name) : x.name);
      if (!o.l) { const t = list.map((x) => nm(x) + mark(x.n)); out.push(o[1] || !tty ? t.map((x) => x + "\n").join("") : m.columns(t)); return; }
      if (total) { const b = list.reduce((s, x) => s + blocks(x.n), 0); out.push("total " + (o.h ? L.human(b * 1024) : b) + "\n"); }
      const rows = list.map((x) => [bits(x.n), String(x.n.t === "d" ? 2 + Object.keys(x.n.c).filter((k) => x.n.c[k].t === "d").length : x.n.links || 1), x.n.u, x.n.g, o.h ? L.human(m.sizeOf(x.n)) : String(m.sizeOf(x.n)), stamp(m, x.n.m), nm(x) + (x.n.t === "l" ? " -> " + shq(x.n.to) : mark(x.n))]), w = [1, 2, 3, 4].map((k) => Math.max(...rows.map((r) => r[k].length)));
      rows.forEach((r) => out.push([r[0], pad(r[1], w[0]), padEnd(r[2], w[1]), padEnd(r[3], w[2]), pad(r[4], w[3]), r[5], r[6]].join(" ") + "\n"));
    };
    const files = [], dirs = [];
    names.forEach((f) => { let l = m.look(f, { nofollow: !!(o.l || o.d) && !/\/$/.test(f) }); if (l.error) { const k = m.look(f, { nofollow: true }); if (k.n) { l = k; } } if (l.error) { code = 2; const g = /[*?\[]/.test(f); m.fail(io, "ls: cannot access " + "'" + f + "'" + ": " + l.error, g ? "No name fits the pattern " + f + ", so ls looked for a file with exactly that name." : m.pathTip(f, l.error)); return; } (l.n.t === "d" && !o.d ? dirs : files).push({ name: f, n: l.n }); });
    if (files.length) { show(order(files), false); }
    const list = (d, head) => {
      if (head) { out.push((out.length ? "\n" : "") + (tty ? shq(d.name) : d.name) + ":\n"); }
      if (!m.can(d.n, 4)) { code = 2; io.out(out.splice(0).join("")); m.fail(io, "ls: cannot open directory '" + d.name + "': Permission denied", "You may not look inside this folder."); return; }
      let k = m.kids(d.n).map((x) => ({ name: x, n: d.n.c[x] }));
      if (!o.a) { k = k.filter((x) => x.name[0] !== "." || o.A); } else { const f = m.full(d.name); k.push({ name: ".", n: d.n }, { name: "..", n: m.node(m.up(f)) || d.n }); }
      k = o.a && !o.t && !o.S ? (() => { const dots = k.filter((x) => /^\.\.?$/.test(x.name)), r = order(k.filter((x) => !/^\.\.?$/.test(x.name))); return o.r ? r.concat(dots.reverse()) : dots.concat(r); })() : order(k);
      show(k, true);
      if (o.R) { k.forEach((x) => { if (x.n.t === "d" && !/^\.\.?$/.test(x.name)) { list({ name: d.name.replace(/\/$/, "") + "/" + x.name, n: x.n }, true); } }); }
    };
    order(dirs).forEach((d) => list(d, dirs.length + files.length > 1 || names.length > 1 || o.R));
    io.out(out.join(""));
    return code;
  };
  cmd.file = function* (a, io) {
    if (!a.length) { return this.fail(io, "Usage: file [-b] [file ...]", "Name a file."); }
    const KIND = { jpg: "JPEG image data, JFIF standard 1.01, baseline, precision 8, 3024x4032, components 3", png: "PNG image data, 1920 x 1080, 8-bit/color RGB, non-interlaced", mp4: "ISO Media, MP4 v2", pdf: "PDF document, version 1.7" }, w = Math.max(...a.map((x) => x.length)) + 2;
    a.filter((x) => x[0] !== "-").forEach((f) => {
      const l = this.look(f, { nofollow: true }), n = l.n; let t;
      if (!n) { t = "cannot open `" + f + "' (" + l.error + ")"; this.tip = this.pathTip(f, l.error); } else if (n.t === "d") { t = "directory"; } else if (n.t === "l") { t = (this.node(f) ? "" : "broken ") + "symbolic link to " + n.to; } else if (!this.can(n, 4)) { t = "regular file, no read permission"; } else if (n.prog) { t = "ELF 64-bit LSB pie executable, x86-64, dynamically linked, stripped"; } else if (n.gz || (n.ar && /gz/.test(n.ar.kind))) { t = "gzip compressed data, from Unix"; } else if (n.ar) { t = n.ar.kind === "zip" ? "Zip archive data, at least v2.0 to extract, compression method=deflate" : "POSIX tar archive (GNU)"; } else if (n.s !== undefined) { t = KIND[(f.split(".").pop() || "").toLowerCase()] || (/jpe?g/.test(n.kind || "") ? KIND.jpg : "data"); } else if (!n.d) { t = "empty"; } else if (/^#!.*\b(ba)?sh\b/.test(n.d)) { t = "Bourne-Again shell script, ASCII text executable"; } else { t = (/^[^\n,]+,[^\n,]+(,[^\n]*)?\n/.test(n.d) && /^.*,.*\n.*,/.test(n.d) ? "CSV " : "") + (/[^\x00-\x7f]/.test(n.d) ? "Unicode text, UTF-8 text" : "ASCII text") + (/\n$/.test(n.d) || n.d.includes("\n") ? "" : ", with no line terminators"); }
      io.out(padEnd(f + ":", w) + t + "\n");
    });
  };
  cmd.cat = function* (a, io) {
    const p = opt(this, io, "cat", a, "nbsAET", { number: "n" }); if (!p) { return 1; }
    let n = 0, m = this;
    return yield* this.inputs(p.args, io, "cat", function* (t, name, node) {
      if (node && node.s !== undefined && io.tty && !m.tip) { m.tip = name + " is not a text file, so cat shows strange signs."; }
      if (!p.o.n && !p.o.b) { io.out(t); return; }
      const ls = t.split("\n"), last = ls.pop(); ls.forEach((l) => io.out((p.o.b && !l ? "" : pad(++n, 6) + "\t") + l + "\n")); if (last) { io.out(pad(++n, 6) + "\t" + last); }
    });
  };
  cmd.tac = function* (a, io) { return yield* this.inputs(a, io, "tac", function* (t) { const ls = t.replace(/\n$/, "").split("\n").reverse(); io.out(ls.join("\n") + "\n"); }); };
  cmd.less = function* (a, io) {
    const p = opt(this, io, "less", a, "NSiRFX"); if (!p) { return 1; }
    if (!p.args.length && !io.in) { return this.fail(io, "Missing filename (\"less --help\" for help)", "Name a file: less monday.log"); }
    let t = "", name = p.args[0] || "";
    if (p.args.length) { const l = this.look(name), er = l.error || (l.n.t === "d" ? "Is a directory" : !this.can(l.n, 4) ? "Permission denied" : ""); if (er) { return this.fail(io, er === "Is a directory" ? name + " is a directory" : name + ": " + er, this.pathTip(name, er)); } t = this.textOf(l.n); } else { t = yield* this.all(io); }
    if (!io.tty) { io.out(t); return 0; }
    yield { type: "app", app: "less", title: name, text: p.o.N ? t.replace(/\n$/, "").split("\n").map((l, i) => pad(i + 1, 7) + " " + l).join("\n") + "\n" : t };
  };
  cmd.more = cmd.less;
  cmd.nano = function* (a, io) {
    a = a.filter((x) => !/^-/.test(x));
    const f = a[0];
    if (!f) { this.tip = "nano opened an empty page. It is easier to name the file first: nano plan.txt"; }
    let l = f ? this.look(f) : { error: "No such file or directory" };
    if (l.n && l.n.t === "d") { return this.fail(io, "nano: " + f + ": is a directory", f + " is a folder. nano opens files."); }
    if (l.n && !this.can(l.n, 4)) { this.tip = "You may not read this file, so nano cannot show it."; yield { type: "app", app: "nano", title: f, text: "", status: "[ Error reading " + f + ": Permission denied ]", locked: true }; return 1; }
    if (l.n && l.n.s !== undefined) { this.tip = f + " is not a text file. nano is for plain text."; return 1; }
    const up = f ? this.look(this.up(this.full(f))) : {}, noDir = f && !l.n && !up.n, locked = l.n ? !this.can(l.n, 2) : !!(up.n && !this.can(up.n, 3));
    const r = yield { type: "app", app: "nano", title: f || "New Buffer", file: f ? this.full(f) : null, text: l.n ? this.textOf(l.n) : "", status: noDir ? "[ Directory '" + f.replace(/\/[^\/]*$/, "") + "' does not exist ]" : l.n ? (locked ? "[ File '" + f + "' is unwritable ]" : "[ Read " + (this.textOf(l.n).split("\n").length - 1) + " lines ]") : "[ New File ]" };
    if (r === null) { return 0; }
    if (!f) { this.tip = "This page had no name, so it was not saved. Start nano with a name."; return 1; }
    const er = this.write(f, r && !/\n$/.test(r) ? r + "\n" : r);
    if (er) { return this.fail(io, "[ Error writing " + f + ": " + er + " ]", er === "Permission denied" ? "You may not change this file. If it is a system file that you are allowed to manage, open it with sudo nano." : this.pathTip(noDir ? this.up(this.full(f)) : f, er)); }
  };
  const age = (v, d) => { const m = /^([-+]?)(\d+)$/.exec(v); return m ? (m[1] === "+" ? d > Number(m[2]) : m[1] === "-" ? d < Number(m[2]) : d === Number(m[2])) : null; };
  cmd.find = function* (a, io) {
    const m = this, roots = []; let i = 0, code = 0;
    while (i < a.length && !/^[-!(]/.test(a[i])) { roots.push(a[i++]); }
    if (!roots.length) { roots.push("."); }
    const T = a.slice(i); let k = 0, acts = false, max = Infinity, min = 0; const batch = [];
    const bad = (t, tip) => { throw { find: t, tip: tip }; };
    const need = (o) => { if (k >= T.length) { bad("find: missing argument to `" + o + "'", o + " needs a value after it."); } return T[k++]; };
    const or = () => { let x = and(); while (T[k] === "-o" || T[k] === "-or") { k++; const l = x, r = and(); x = function* (e) { return (yield* l(e)) || (yield* r(e)); }; } return x; };
    const and = () => { let x = not(); while (k < T.length && T[k] !== "-o" && T[k] !== "-or" && T[k] !== ")") { if (T[k] === "-a" || T[k] === "-and") { k++; } const l = x, r = not(); x = function* (e) { return (yield* l(e)) && (yield* r(e)); }; } return x; };
    const not = () => { if (T[k] === "!" || T[k] === "-not") { k++; const x = not(); return function* (e) { return !(yield* x(e)); }; } if (T[k] === "(") { k++; const x = or(); if (T[k++] !== ")") { bad("find: invalid expression; expected to find a ')' but didn't see one."); } return x; } return prim(); };
    const simple = (fn) => function* (e) { return fn(e); };
    const prim = () => {
      const o = T[k++];
      switch (o) {
        case "-name": case "-iname": { const v = need(o), re = L.globRe(L.plain(o === "-iname" ? v.toLowerCase() : v)); return simple((e) => re.test(o === "-iname" ? m.base(e.p === "." ? "." : e.p).toLowerCase() : e.p === "." ? "." : m.base(e.p))); }
        case "-path": { const re = L.globRe(L.plain(need(o))); return simple((e) => re.test(e.p)); }
        case "-type": { const v = need(o); if (!/^[fdl]$/.test(v)) { bad("find: Unknown argument to -type: " + v, "Use f for files or d for folders (directories)."); } return simple((e) => e.n.t === v); }
        case "-size": { const v = need(o), x = /^([-+]?)(\d+)([ckMGbw]?)$/.exec(v); if (!x) { bad("find: invalid argument `" + v + "' to `-size'", "Write a number and a letter: +1M means more than 1 megabyte."); } const u = { c: 1, k: 1024, M: 1048576, G: 1073741824, b: 512, w: 2, "": 512 }[x[3]]; return simple((e) => age(x[1] + x[2], Math.ceil(m.sizeOf(e.n) / u))); }
        case "-mtime": case "-mmin": { const v = need(o), u = o === "-mtime" ? DAY : 60000; if (age(v, 1) === null) { bad("find: invalid argument `" + v + "' to `" + o + "'", "-7 means less than 7 days ago, +7 means more."); } return simple((e) => age(v, Math.floor((m.now() - e.n.m) / u))); }
        case "-empty": return simple((e) => (e.n.t === "d" ? !Object.keys(e.n.c).length : e.n.t === "f" && m.sizeOf(e.n) === 0));
        case "-user": { const v = need(o); return simple((e) => e.n.u === v); } case "-group": { const v = need(o); return simple((e) => e.n.g === v); }
        case "-perm": { const v = need(o), x = parseInt(v.replace(/^[-\/]/, ""), 8); return simple((e) => (v[0] === "-" ? (e.n.mode & x) === x : v[0] === "/" ? (e.n.mode & x) !== 0 : (e.n.mode & 0o777) === x)); }
        case "-newer": { const n = m.node(need(o)); return simple((e) => !!n && e.n.m > n.m); }
        case "-maxdepth": max = Number(need(o)); return simple(() => true); case "-mindepth": min = Number(need(o)); return simple(() => true);
        case "-print": acts = true; return simple((e) => { io.out(e.p + "\n"); return true; }); case "-print0": acts = true; return simple((e) => { io.out(e.p + "\u0000"); return true; });
        case "-ls": acts = true; return simple((e) => { io.out("   " + bits(e.n) + " 1 " + e.n.u + " " + e.n.g + " " + pad(m.sizeOf(e.n), 8) + " " + stamp(m, e.n.m) + " " + e.p + "\n"); return true; });
        case "-prune": return simple(() => true);
        case "-delete": acts = true; depth = true; return simple((e) => { if (e.p === ".") { return true; } const er = remove(m, e.f, false); if (er) { code = 1; m.fail(io, "find: cannot delete '" + e.p + "': " + er, er === "Directory not empty" ? "-delete removes a folder only when it is empty." : null); return false; } return true; });
        case "-exec": case "-ok": {
          acts = true; const w = []; while (k < T.length && T[k] !== ";" && !(T[k] === "+" && w[w.length - 1] === "{}")) { w.push(T[k++]); }
          if (k >= T.length) { bad("find: missing argument to `-exec'", "-exec ends with a space and \\; (or with + after {})."); }
          if (T[k++] === "+") { const b = { w: w.slice(0, -1), files: [] }; batch.push(b); return simple((e) => { b.files.push(e.p); return true; }); }
          return function* (e) { const c = yield* m.call(w.map((x) => x.split("{}").join(e.p)), io); return c === 0; };
        }
        default: bad(o[0] === "-" ? "find: unknown predicate `" + o + "'" : "find: paths must precede expression: `" + o + "'\nfind: possible unquoted pattern after predicate `-name'?", o[0] === "-" ? "Check the spelling: " + (L.near(o, ["-name", "-iname", "-type", "-size", "-mtime", "-exec", "-delete"]) || "-name") + "?" : "The shell changed your pattern into file names before find saw it. Put quotes round it: -name \"*.csv\"");
      }
    };
    let depth = false, test;
    try { test = T.length ? or() : simple(() => true); if (k < T.length) { bad("find: you have too many ')'"); } } catch (e) { if (e && e.find) { return this.fail(io, e.find, e.tip); } throw e; }
    const all = [];
    const walk = (p, f, n, d) => {
      if (d > max) { return; }
      const e = { p: p, f: f, n: n };
      if (!depth && d >= min) { all.push(e); }
      if (n.t === "d") { if (!m.can(n, 5)) { code = 1; m.fail(io, "find: '" + p + "': Permission denied", "find may not look in some folders. 2> /dev/null hides these lines."); } else { Object.keys(n.c).forEach((x) => walk((p === "/" ? "" : p.replace(/\/$/, "")) + "/" + x, (f === "/" ? "" : f) + "/" + x, n.c[x], d + 1)); } }
      if (depth && d >= min) { all.push(e); }
    };
    roots.forEach((r) => { const l = m.look(r, { nofollow: !/\/$/.test(r) }); if (l.error) { code = 1; m.fail(io, "find: '" + r + "': " + l.error, r.includes(".") || /^\*/.test(r) ? "First say where to look, then what: find . -name \"" + r + "\"" : m.pathTip(r, l.error)); } else { walk(r, l.f, l.n, 0); } });
    let gone = 0;
    for (const e of all) { const before = T.includes("-delete") && m.node(e.f, { nofollow: true }); const r = yield* test(e); if (r && !acts) { io.out(e.p + "\n"); } if (before && !m.node(e.f, { nofollow: true })) { gone++; } }
    for (const b of batch) { if (b.files.length) { const c = yield* m.call(b.w.concat(b.files), io); if (c) { code = 1; } } }
    if (gone) { m.warn = "find deleted " + gone + (gone === 1 ? " item" : " items") + ". On a real computer there is no undo. Run the same find without -delete first."; }
    return code;
  };
  const total = (m, n) => (n.t === "d" ? 4096 + Object.keys(n.c).reduce((s, x) => s + total(m, n.c[x]), 0) : n.t === "l" ? 0 : Math.ceil(m.sizeOf(n) / 4096) * 4096);
  cmd.du = function* (a, io) {
    const p = opt(this, io, "du", a, "shacd:b", { "human-readable": "h", summarize: "s", all: "a", total: "c", "max-depth": "d" }); if (!p) { return 1; }
    const o = p.o, m = this, f = (n) => (o.h ? L.human(n) : String(n / 1024)) + "\t"; let code = 0, sum = 0;
    (p.args.length ? p.args : ["."]).forEach((x) => { const l = m.look(x, { nofollow: true }); if (l.error) { code = 1; m.fail(io, "du: cannot access '" + x + "': " + l.error, m.pathTip(x, l.error)); return; } const t = total(m, l.n); sum += t;
      const walk = (q, n, d) => { if (n.t === "d") { m.kids(n).forEach((c) => walk(q.replace(/\/$/, "") + "/" + c, n.c[c], d + 1)); } if (d === 0 || (!o.s && (n.t === "d" || o.a) && (o.d === undefined || d <= Number(o.d)))) { io.out(f(total(m, n)) + q + "\n"); } };
      walk(x, l.n, 0); });
    if (o.c) { io.out(f(sum) + "total\n"); }
    return code;
  };
  cmd.df = function* (a, io) {
    const p = opt(this, io, "df", a, "hT", { "human-readable": "h" }); if (!p) { return 1; }
    const D = [["tmpfs", 812, 2, "/run"], ["/dev/nvme0n1p2", 240128, 198400, "/"], ["/dev/nvme0n1p1", 1075, 6, "/boot/efi"]], rows = D.map((d) => { const u = d[2], s = d[1], v = d[0] === "/dev/nvme0n1p2" ? s - u - 12288 : s - u; return p.o.h ? [d[0], L.human(s * 1048576), L.human(u * 1048576), L.human(v * 1048576), Math.ceil(100 * u / (u + v)) + "%", d[3]] : [d[0], String(s * 1024), String(u * 1024), String(v * 1024), Math.ceil(100 * u / (u + v)) + "%", d[3]]; });
    const all = [["Filesystem", p.o.h ? "Size" : "1K-blocks", "Used", p.o.h ? "Avail" : "Available", "Use%", "Mounted on"]].concat(p.args.length ? [rows[1]] : rows), w = [0, 1, 2, 3].map((k) => Math.max(k ? 5 : 14, ...all.map((r) => r[k].length)));
    all.forEach((r) => io.out([padEnd(r[0], w[0]), pad(r[1], w[1]), pad(r[2], w[2]), pad(r[3], w[3]), pad(r[4], 4), r[5]].join(" ") + "\n"));
  };
  cmd.tree = function* (a, io) {
    const m = this; let all = false, dirs = false, max = Infinity; const names = [];
    for (let i = 0; i < a.length; i++) { if (a[i] === "-a") { all = true; } else if (a[i] === "-d") { dirs = true; } else if (a[i] === "-L") { max = Number(a[++i]); } else if (a[i][0] === "-") { return this.fail(io, "tree: Invalid argument -`" + a[i].slice(1) + "'.", "tree works here with -a, -d and -L."); } else { names.push(a[i]); } }
    let nd = 0, nf = 0;
    (names.length ? names : ["."]).forEach((r) => { const l = m.look(r); if (l.error || l.n.t !== "d") { io.out(r + "  [error opening dir]\n"); m.tip = l.error ? m.pathTip(r, l.error) : r + " is not a folder."; return; } io.out(r + "\n");
      const walk = (n, pre, d) => { if (d > max) { return; } const k = m.kids(n).filter((x) => (all || x[0] !== ".") && (!dirs || n.c[x].t === "d")); k.forEach((x, i) => { const last = i === k.length - 1, c = n.c[x]; io.out(pre + (last ? "└── " : "├── ") + x + (c.t === "l" ? " -> " + c.to : "") + "\n"); if (c.t === "d") { nd++; walk(c, pre + (last ? "    " : "│   "), d + 1); } else { nf++; } }); }; walk(l.n, "", 1); });
    io.out("\n" + (nd) + (nd === 1 ? " directory" : " directories") + (dirs ? "" : ", " + nf + (nf === 1 ? " file" : " files")) + "\n");
  };
  cmd.stat = function* (a, io) { let c = 0; a.filter((x) => x[0] !== "-").forEach((f) => { const l = this.look(f, { nofollow: true }), n = l.n; if (!n) { c = this.fail(io, "stat: cannot statx '" + f + "': " + l.error, this.pathTip(f, l.error)); return; } const u = this.userInfo(n.u) || { uid: 0 }, g = this.groupInfo(n.g) || { gid: 0 }; io.out("  File: " + f + "\n  Size: " + padEnd(this.sizeOf(n), 10) + "\tBlocks: " + padEnd(Math.ceil(this.sizeOf(n) / 4096) * 8, 10) + " IO Block: 4096   " + (n.t === "d" ? "directory" : n.t === "l" ? "symbolic link" : "regular file") + "\nAccess: (" + (n.mode & 0o7777).toString(8).padStart(4, "0") + "/" + bits(n) + ")  Uid: (" + pad(u.uid, 5) + "/" + pad(n.u, 8) + ")   Gid: (" + pad(g.gid, 5) + "/" + pad(n.g, 8) + ")\nModify: " + L.strftime("%F %T.000000000 %z", n.m) + "\n"); }); return c; };
  cmd.basename = function* (a, io) { if (!a.length) { return this.fail(io, "basename: missing operand\nTry 'basename --help' for more information.", "Give it a path. Put quotes round a variable, in case it is empty."); } let b = this.base(a[0]); if (a[1] && b !== a[1] && b.endsWith(a[1])) { b = b.slice(0, -a[1].length); } io.out(b + "\n"); };
  cmd.dirname = function* (a, io) { if (!a.length) { return this.fail(io, "dirname: missing operand\nTry 'dirname --help' for more information."); } const p = a[0].replace(/\/+$/, ""); io.out((p.includes("/") ? p.replace(/\/[^\/]*$/, "") || "/" : ".") + "\n"); };
  cmd.realpath = function* (a, io) { let c = 0; a.forEach((f) => { const l = this.look(f); if (l.error) { c = this.fail(io, "realpath: " + f + ": " + l.error, this.pathTip(f, l.error)); } else { io.out(this.real(f) + "\n"); } }); return c; };
  cmd.readlink = function* (a, io) { const f = a[a.length - 1]; if (a[0] === "-f") { io.out(this.real(f || ".") + "\n"); return 0; } const n = this.node(f || "", { nofollow: true }); if (!n || n.t !== "l") { return 1; } io.out(n.to + "\n"); };
  cmd.mktemp = function* (a, io) { const d = a.includes("-d"), n = "/tmp/tmp." + Math.abs(this.seed = (this.seed * 7919 + 104729) % 2147483647).toString(36).padEnd(10, "xK4q9Lr2Zt").slice(0, 10), up = this.node("/tmp"); up.c[this.base(n)] = this.make(d ? "d" : "f", { mode: d ? 0o700 : 0o600 }); io.out(n + "\n"); };

  /* ---------- 4. Changing ---------- */

  cmd.mkdir = function* (a, io) {
    const p = opt(this, io, "mkdir", a, "pvm:", { parents: "p", verbose: "v", mode: "m" }); if (!p) { return 1; }
    if (!p.args.length) { return this.fail(io, "mkdir: missing operand\nTry 'mkdir --help' for more information.", "Name the folder that you want to make."); }
    let code = 0;
    p.args.forEach((d) => {
      const er = (w, e, tip) => { code = this.fail(io, "mkdir: cannot create directory " + "'" + w + "'" + ": " + e, tip); };
      const l = this.look(d);
      if (l.n) { if (!(p.o.p && l.n.t === "d")) { er(d, "File exists", "There is already a " + (l.n.t === "d" ? "folder" : "file") + " with this name here."); } return; }
      const parts = this.full(d).split("/").filter(Boolean); let at = "";
      for (let i = 0; i < parts.length; i++) {
        const up = this.look(at || "/"); at += "/" + parts[i];
        const n = this.node(at);
        if (n) { if (n.t !== "d") { er(d, "Not a directory", at + " is a file."); return; } continue; }
        if (i < parts.length - 1 && !p.o.p) { er(d, "No such file or directory", "The folder " + this.short(at) + " does not exist yet. mkdir -p makes the folders in between too."); return; }
        if (!up.n || !this.can(up.n, 3)) { er(d, "Permission denied", "You may not make folders here. Your own place is your home folder, ~."); return; }
        up.n.c[parts[i]] = this.make("d", p.o.m && i === parts.length - 1 ? { mode: parseInt(p.o.m, 8) } : {}); up.n.m = this.now();
        if (p.o.v) { io.out("mkdir: created directory '" + d.split("/").slice(0, d.split("/").filter(Boolean).length - parts.length + i + 1 + (d[0] === "/" ? 1 : 0)).join("/") + "'\n"); }
      }
    });
    return code;
  };
  cmd.touch = function* (a, io) {
    let when = this.now(); const names = [];
    for (let i = 0; i < a.length; i++) { if (a[i] === "-d") { const t = a[++i] || "", m = /^(\d+) days? ago$/.exec(t); when = m ? when - m[1] * DAY : Date.parse(t) || when; } else if (a[i] === "-c") { continue; } else if (a[i][0] === "-" && a[i].length > 1) { if (!opt(this, io, "touch", [a[i]], "")) { return 1; } } else { names.push(a[i]); } }
    if (!names.length) { return this.fail(io, "touch: missing file operand\nTry 'touch --help' for more information.", "Name the file that you want to make."); }
    let code = 0;
    names.forEach((f) => { const l = this.look(f); if (l.n) { if (!this.can(l.n, 2)) { code = this.fail(io, "touch: cannot touch '" + f + "': Permission denied", "You may not change this file."); return; } l.n.m = when; return; } const er = /\/$/.test(f) ? "No such file or directory" : this.write(f, ""); if (er) { code = this.fail(io, "touch: cannot touch '" + f + "': " + er, /^No such/.test(er) ? "touch makes files, not folders. Make the folder first with mkdir." : this.pathTip(f, er)); } else { this.node(f).m = when; } });
    return code;
  };
  // Where a copied or moved file goes: into a folder, or to a new name
  function target(m, src, dst) { const d = m.look(dst); return d.n && d.n.t === "d" ? m.full(dst + "/" + m.base(m.full(src))) : m.full(dst); }
  const shown = (m, src, dst) => { const d = m.look(dst); return d.n && d.n.t === "d" ? dst.replace(/\/+$/, "") + "/" + m.base(src === "." || src === ".." ? m.full(src) : src) : dst; };
  function* ask(m, io, text) { const r = yield* m.line(io.in ? io : Object.assign({}, io, { in: null }), text); if (io.in) { io.err(text); } return /^\s*y/i.test(r || ""); }
  function* transfer(m, a, io, name) {
    const isMv = name === "mv", p = opt(m, io, name, a, isMv ? "invft:" : "rRipafnvut:", { recursive: "r", interactive: "i", verbose: "v", "no-clobber": "n", force: "f", archive: "a", "target-directory": "t", update: "u" }); if (!p) { return 1; }
    const o = p.o, s = p.args.slice(); let dst = o.t || s.pop();
    if (!dst) { return m.fail(io, name + ": missing file operand\nTry '" + name + " --help' for more information.", "Say what to " + (isMv ? "move" : "copy") + ", then where to."); }
    if (!s.length) { return m.fail(io, name + ": missing destination file operand after '" + dst + "'\nTry '" + name + " --help' for more information.", "Two names are needed: first the old one, then the new place or name."); }
    const d = m.look(dst); let code = 0;
    if (s.length > 1 && !(d.n && d.n.t === "d")) { return m.fail(io, name + ": target '" + dst + "'" + (d.n ? " is not a directory" : ": No such file or directory"), "When you name several files, the last name must be a folder that exists. " + (d.n ? "" : "Make it first with mkdir.")); }
    for (const f of s) {
      const l = m.look(f, { nofollow: isMv || !!o.a }), to = target(m, f, dst), say = shown(m, f, dst);
      const er = (t, tip) => { code = m.fail(io, name + ": " + t, tip); };
      if (l.error) { er("cannot stat '" + f + "': " + l.error, /[*?\[]/.test(f) ? "No name fits the pattern " + f + "." : m.pathTip(f, l.error)); continue; }
      if (!isMv && l.n.t === "d" && !(o.r || o.R || o.a)) { er("-r not specified; omitting directory '" + f + "'", f + " is a folder. cp needs -r to copy a folder and everything in it."); continue; }
      if (!isMv && l.n.t === "f" && !m.can(l.n, 4)) { er("cannot open '" + f + "' for reading: Permission denied", m.pathTip(f, "Permission denied")); continue; }
      const up = m.look(m.up(to)), old = m.node(to, { nofollow: isMv });
      if (!up.n || up.n.t !== "d" || (/\/$/.test(dst) && !d.n)) { er(isMv ? "cannot move '" + f + "' to '" + say + "': " + (up.n ? "Not a directory" : "No such file or directory") : "cannot create " + (l.n.t === "d" ? "directory" : "regular file") + " '" + say + "': " + (up.n ? "Not a directory" : "No such file or directory"), up.n ? dst + " does not exist. Make the folder first with mkdir." : m.pathTip(m.up(to), "No such file or directory")); continue; }
      const srcUp = m.look(m.up(l.f));
      if (!m.can(up.n, 3) && !(old && !isMv && m.can(old, 2)) || (isMv && !m.can(srcUp.n, 3))) { er((isMv ? "cannot move '" + f + "' to '" + say + "'" : "cannot create " + (l.n.t === "d" ? "directory" : "regular file") + " '" + say + "'") + ": Permission denied", "You may not write in that folder."); continue; }
      if (m.real(l.f) === m.real(to) && old === (isMv ? l.n : m.node(f))) { er("'" + f + "' and '" + say + "' are the same file", "The two names point to the same place."); continue; }
      if (l.n.t === "d" && (to + "/").startsWith(l.f + "/")) { er("cannot " + (isMv ? "move '" + f + "' to a subdirectory of itself, '" + say + "'" : "copy a directory, '" + f + "', into itself, '" + say + "'"), "A folder cannot go inside itself."); continue; }
      if (old && old.t === "d" && l.n.t !== "d") { er("cannot overwrite directory '" + say + "' with non-directory '" + f + "'", "There is a folder with that name."); continue; }
      if (old && old.t !== "d" && l.n.t === "d") { er("cannot overwrite non-directory '" + say + "' with directory '" + f + "'", "There is a file with that name."); continue; }
      if (old && o.n) { continue; }
      if (old && o.u && old.m >= l.n.m) { continue; }
      if (old && old.t === "f" && o.i && !o.f) { if (!(yield* ask(m, io, name + ": overwrite '" + say + "'? "))) { continue; } }
      if (isMv && old && old.t === "d" && Object.keys(old.c).length) { er("cannot move '" + f + "' to '" + say + "': Directory not empty", "A folder with that name is already there, and it is not empty."); continue; }
      const b = m.base(to);
      if (isMv) { delete srcUp.n.c[m.base(l.f)]; up.n.c[b] = l.n; srcUp.n.m = m.now(); } else {
        const keep = o.a || o.p;
        const into = (src, dir, n) => { const at = dir.c[n]; if (src.t === "d") { const k = at && at.t === "d" ? at : (dir.c[n] = Object.assign({}, src, { c: {}, u: keep ? src.u : m.user, g: keep ? src.g : m.groupsOf(m.user)[0], m: keep ? src.m : m.now(), mode: keep ? src.mode : src.mode & ~m.umask })); Object.keys(src.c).forEach((x) => into(src.c[x], k, x)); } else if (at && at.t === "f") { at.d = src.d; if (src.s !== undefined) { at.s = src.s; } else { delete at.s; } at.ar = src.ar; at.gz = src.gz; at.m = keep ? src.m : m.now(); } else { const c = m.copyNode(src, keep); if (!keep && src.t === "f") { c.mode = src.mode & ~m.umask; } dir.c[n] = c; } };
        into(l.n, up.n, b);
      }
      up.n.m = m.now();
      if (o.v) { const all = (n, x, y) => { io.out((isMv ? "renamed " : "") + "'" + x + "' -> '" + y + "'\n"); if (!isMv && n.t === "d") { m.kids(n).forEach((k) => all(n.c[k], x + "/" + k, y + "/" + k)); } }; all(l.n, f.replace(/(.)\/$/, "$1"), say); }
      if (isMv && !d.n && l.n.t === "f" && !/\./.test(b) && /\./.test(m.base(l.f)) && !dst.includes("/")) { m.tip = "There is no folder called " + dst + ", so " + f + " is now a file with the name " + dst + ". Use mv " + dst + " " + f + " to change it back."; }
    }
    return code;
  }
  cmd.cp = function* (a, io) { return yield* transfer(this, a, io, "cp"); };
  cmd.mv = function* (a, io) { return yield* transfer(this, a, io, "mv"); };
  function remove(m, f, deep) { const up = m.node(m.up(f)), b = m.base(f), n = up && up.c[b]; if (!n) { return "No such file or directory"; } if (!m.can(up, 3) || ((up.mode & 0o1000) && n.u !== m.user && !m.isRoot)) { return "Permission denied"; } if (n.t === "d" && !deep && Object.keys(n.c).length) { return "Directory not empty"; } delete up.c[b]; up.m = m.now(); return null; }
  cmd.rm = function* (a, io) {
    const p = opt(this, io, "rm", a, "rRfiIvd", { recursive: "r", force: "f", interactive: "i", verbose: "v", "no-preserve-root": "9", "preserve-root": "8", dir: "d" }); if (!p) { return 1; }
    const o = p.o, deep = o.r || o.R, m = this; let code = 0, gone = 0;
    if (!p.args.length) { return o.f ? 0 : this.fail(io, "rm: missing operand\nTry 'rm --help' for more information.", "Name the file that you want to delete."); }
    const tops = Object.keys(this.w.root.c).map((x) => "/" + x), full = p.args.map((f) => this.full(f));
    if (deep && full.includes("/") && !o[9]) { this.warn = "This tries to delete the whole computer. Ubuntu stops this one, but not rm -rf /*. Never try it on a real computer."; return this.fail(io, "rm: it is dangerous to operate recursively on '/'\nrm: use --no-preserve-root to override this failsafe", "/ is the top of the whole computer. Check for a space in the wrong place."); }
    const home = full.find((f) => f === this.homeOf(this.user) || this.homeOf(this.user).startsWith(f + "/"));
    if (deep && (home !== undefined || tops.filter((t) => full.includes(t)).length > 2)) { this.warn = "On a real computer, this command deletes " + (home === this.homeOf(this.user) ? "everything in your home folder" : "most of the computer") + ", with no way back. The practice computer did not do it."; this.tip = "Check the path before each rm -r. Look for a stray space, a missing name or an empty variable."; return 1; }
    for (const f of p.args) {
      const er = (t, tip) => { code = this.fail(io, "rm: " + t, tip); }, l = this.look(f, { nofollow: !/\/$/.test(f) });
      if (/(^|\/)\.\.?\/?$/.test(f) && deep) { er("refusing to remove '.' or '..' directory: skipping '" + f + "'", "Go up with cd .. first, then name the folder."); continue; }
      if (l.error) { if (!(o.f && /^No such/.test(l.error))) { er("cannot remove '" + f + "': " + l.error, /[*?\[]/.test(f) ? "No name fits the pattern " + f + "." : this.pathTip(f, l.error)); } continue; }
      if (l.n.t === "d" && !deep && !(o.d && !Object.keys(l.n.c).length)) { er("cannot remove '" + f + "': Is a directory", f + " is a folder. rmdir removes an empty folder. rm -r removes a folder and everything in it."); continue; }
      const up = this.node(this.up(l.f)), may = this.can(up, 3);
      if (o.i && !o.f) { const kind = l.n.t === "d" ? "directory" : this.sizeOf(l.n) ? "regular file" : "regular empty file"; if (l.n.t === "d" && Object.keys(l.n.c).length) { if (!(yield* ask(this, io, "rm: descend into directory '" + f + "'? "))) { continue; } let left = false; const walk = function* (q, n) { for (const x of m.kids(n)) { const c = n.c[x], path = q + "/" + x; if (c.t === "d") { if (Object.keys(c.c).length) { if (!(yield* ask(m, io, "rm: descend into directory '" + path + "'? "))) { left = true; continue; } yield* walk(path, c); } } if (yield* ask(m, io, "rm: remove " + (c.t === "d" ? "directory" : "regular file") + " '" + path + "'? ")) { if (c.t === "d" && Object.keys(c.c).length) { left = true; er("cannot remove '" + path + "': Directory not empty"); } else { delete n.c[x]; gone++; } } else { left = true; } } }; yield* walk(f, l.n); if (left) { if (yield* ask(this, io, "rm: remove directory '" + f + "'? ")) { er("cannot remove '" + f + "': Directory not empty", "You kept something in this folder, so the folder stays too."); } continue; } } if (!(yield* ask(this, io, "rm: remove " + kind + " '" + f + "'? "))) { continue; } } else if (!o.f && !o.i && may && l.n.t === "f" && !this.can(l.n, 2) && !io.in) { if (!(yield* ask(this, io, "rm: remove write-protected regular file '" + f + "'? "))) { continue; } }
      const e = remove(this, l.f, deep); if (e) { er("cannot remove '" + f + "': " + e, e === "Permission denied" ? "To delete a file you need the right to write in its folder." : null); continue; }
      gone++; if (o.v && l.n.t === "d") { const tell = (n, q) => m.kids(n).forEach((x) => { if (n.c[x].t === "d") { tell(n.c[x], q + "/" + x); } io.out("removed " + (n.c[x].t === "d" ? "directory " : "") + "'" + q + "/" + x + "'\n"); }); tell(l.n, f.replace(/\/$/, "")); } if (o.v) { io.out("removed " + (l.n.t === "d" ? "directory " : "") + "'" + f + "'\n"); }
      if (l.n.t === "d") { const inside = (n) => Object.keys(n.c).reduce((s, x) => s + 1 + (n.c[x].t === "d" ? inside(n.c[x]) : 0), 0), k = inside(l.n); if (k) { this.warn = "The folder " + f + " and the " + k + (k === 1 ? " item" : " items") + " in it are gone. On a real computer there is no Recycle Bin for rm."; } }
      if (this.cwd === l.f || this.cwd.startsWith(l.f + "/")) { this.tip = "You deleted the folder that you are in. Go somewhere else with cd."; }
    }
    return code;
  };
  cmd.rmdir = function* (a, io) {
    const p = opt(this, io, "rmdir", a, "pv", { parents: "p", verbose: "v" }); if (!p) { return 1; }
    if (!p.args.length) { return this.fail(io, "rmdir: missing operand\nTry 'rmdir --help' for more information.", "Name the empty folder."); }
    let code = 0;
    p.args.forEach((f) => { const l = this.look(f), e = l.error || (l.n.t !== "d" ? "Not a directory" : Object.keys(l.n.c).length ? "Directory not empty" : remove(this, l.f)); if (e) { code = this.fail(io, "rmdir: failed to remove '" + f + "': " + e, e === "Directory not empty" ? "rmdir only removes empty folders, which is why it is safe. Look inside with ls -a " + f : e === "Not a directory" ? f + " is a file. Use rm for files." : this.pathTip(f, e)); } });
    return code;
  };
  cmd.ln = function* (a, io) {
    const p = opt(this, io, "ln", a, "sf", { symbolic: "s", force: "f" }); if (!p) { return 1; }
    if (!p.args.length) { return this.fail(io, "ln: missing file operand\nTry 'ln --help' for more information.", "First the real file, then the name of the link: ln -s real link"); }
    const src = p.args[0], dst = p.args[1] || this.base(src), to = target(this, src, dst), up = this.look(this.up(to)), b = this.base(to);
    if (!up.n) { return this.fail(io, "ln: failed to create " + (p.o.s ? "symbolic" : "hard") + " link '" + dst + "': " + up.error, this.pathTip(this.up(to), up.error)); }
    if (!this.can(up.n, 3)) { return this.fail(io, "ln: failed to create symbolic link '" + dst + "': Permission denied", "You may not write in that folder."); }
    if (up.n.c[b] && !p.o.f) { return this.fail(io, "ln: failed to create " + (p.o.s ? "symbolic" : "hard") + " link '" + shown(this, src, dst) + "': File exists", "There is already something with this name. First comes the real file, then the name of the link."); }
    if (!p.o.s) { const l = this.look(src); if (l.error) { return this.fail(io, "ln: failed to access '" + src + "': " + l.error, this.pathTip(src, l.error)); } if (l.n.t === "d") { return this.fail(io, "ln: " + src + ": hard link not allowed for directory", "Use ln -s for a folder."); } l.n.links = (l.n.links || 1) + 1; up.n.c[b] = l.n; return 0; }
    up.n.c[b] = { t: "l", mode: 0o777, u: this.user, g: this.groupsOf(this.user)[0], m: this.now(), to: src };
    if (!this.node(to)) { this.tip = "The link is made, but it points to nothing: " + src + " is read from the folder where the link is."; }
  };
  function modeOf(text, n, umask) {   // 755 or u+x,go-w. Returns null if it is not a mode
    if (/^[0-7]{1,4}$/.test(text)) { return (n.t === "d" && text.length < 4 ? n.mode & 0o7000 : 0) | parseInt(text, 8); }
    let mode = n.mode;
    for (const part of text.split(",")) {
      const m = /^([ugoa]*)((?:[-+=][rwxXst]*)+)$/.exec(part); if (!m) { return null; }
      const who = m[1] ? (m[1].includes("a") ? "ugo" : m[1]) : "ugo";
      (m[2].match(/[-+=][rwxXst]*/g) || []).forEach((op) => {
        const b = (op.includes("r") ? 4 : 0) | (op.includes("w") ? 2 : 0) | (op.includes("x") || (op.includes("X") && (n.t === "d" || n.mode & 0o111)) ? 1 : 0);
        for (const w of who) { const s = { u: 6, g: 3, o: 0 }[w], v = (m[1] ? b : b & ~((umask >> s) & 7)) << s; if (op[0] === "+") { mode |= v; } else if (op[0] === "-") { mode &= ~v; } else { mode = (mode & ~(7 << s)) | v; } }
        if (op.includes("t")) { mode = op[0] === "-" ? mode & ~0o1000 : mode | 0o1000; }
      });
    }
    return mode;
  }
  const BIG = /^\/(bin|etc|usr|var|home|boot|dev|opt|root|lib)?$/;
  function* owners(m, io, name, args, change, recursive) {   // the files of chmod, chown and chgrp
    let code = 0;
    if (recursive) { const big = args.find((f) => BIG.test(m.full(f)) || m.full(f) === m.homeOf(m.user)); if (big && (m.isRoot || name === "chmod")) { m.warn = "On a real computer, " + name + " -R on " + big + " changes thousands of files at once and can stop the computer from working. The practice computer did not do it."; m.tip = "Name only the folder that you mean."; return 1; } }
    args.forEach((f) => { const l = m.look(f); if (l.error) { code = m.fail(io, name + ": cannot access '" + f + "': " + l.error, /^[-+=ugoa]+[rwx]/.test(f) ? "First the change, then the file." : m.pathTip(f, l.error)); return; } const walk = (n, p) => { const e = change(n, p); if (e) { code = m.fail(io, name + ": changing " + (name === "chmod" ? "permissions" : name === "chgrp" ? "group" : "ownership") + " of '" + p + "': " + e, name === "chmod" ? "Only the owner of a file can change its permissions." : "Only root can give a file to another user. You can use sudo, if you are allowed to manage this computer."); } if (recursive && n.t === "d" && !m.can(n, 4)) { code = m.fail(io, name + ": cannot read directory '" + p + "': Permission denied", "The folder needs r and x before you can change what is in it."); } else if (recursive && n.t === "d" && !m.can(n, 1)) { m.kids(n).forEach((x) => { code = m.fail(io, name + ": cannot access '" + p.replace(/\/$/, "") + "/" + x + "': Permission denied", "The folder lost its x first, so you cannot reach the files in it. Give it back with chmod u+x " + p); }); } else if (recursive && n.t === "d") { m.kids(n).forEach((x) => { if (n.c[x].t !== "l") { walk(n.c[x], p.replace(/\/$/, "") + "/" + x); } }); } }; walk(l.n, f); });
    return code;
  }
  cmd.chmod = function* (a, io) {
    const o = {}; while (/^-(R|v|c|Rv|vR|-recursive)$/.test(a[0] || "")) { if (/R|recursive/.test(a[0])) { o.R = true; } a = a.slice(1); }
    if (a.length > 1 && /^-R$|^--recursive$/.test(a[a.length - 1])) { o.R = true; a = a.slice(0, -1); } else if (a[1] === "-R") { o.R = true; a = [a[0]].concat(a.slice(2)); }
    if (a.length < 2) { return this.fail(io, "chmod: missing operand" + (a.length ? " after '" + a[0] + "'" : "") + "\nTry 'chmod --help' for more information.", "First the change, then the file: chmod u+x hello.sh"); }
    if (modeOf(a[0], { mode: 0, t: "f" }, 0) === null) { return this.fail(io, "chmod: invalid mode: '" + a[0] + "'\nTry 'chmod --help' for more information.", /^\d+$/.test(a[0]) ? "Each number goes from 0 to 7: 4 for read, 2 for write, 1 for run." : this.node(a[0]) ? "First the change, then the file." : "Write who, a sign and the rights, with no spaces: u+x or go-rwx."); }
    const big = a[0] === "777" || a[0] === "a+rwx" || a[0] === "0777", r = yield* owners(this, io, "chmod", a.slice(1), (n) => { if (n.u !== this.user && !this.isRoot) { return "Operation not permitted"; } n.mode = modeOf(a[0], n, this.umask); return null; }, o.R);
    if (big && !r && !this.warn) { this.warn = "777 lets every user change this. On a real computer that is almost never right. 755 or 644 is usually enough."; } else if (o.R && /^[0-6]{3}$/.test(a[0]) && !this.warn) { this.warn = "A folder needs x (1) before you can go into it. " + a[0] + " took it away from the folders too. On a real computer, this locks people out."; }
    return r;
  };
  cmd.chown = function* (a, io, name) {
    const p = opt(this, io, name, a, "Rv", { recursive: "R", verbose: "v" }); if (!p) { return 1; } const s = p.args;
    if (s.length < 2) { return this.fail(io, name + ": missing operand" + (s.length ? " after '" + s[0] + "'" : "") + "\nTry '" + name + " --help' for more information.", "First the new owner, then the file."); }
    let u, g; if (name === "chgrp") { g = s[0]; } else { const m = /^([^:.]*)(?:[:.](.*))?$/.exec(s[0]); u = m[1]; g = m[2] === "" ? (this.groupsOf(u)[0]) : m[2]; }
    if (u && !this.userInfo(u)) { return this.fail(io, "chown: invalid user: '" + s[0] + "'", "There is no user called " + u + "."); }
    if (g && !this.groupInfo(g)) { return this.fail(io, name === "chgrp" ? "chgrp: invalid group: '" + g + "'" : "chown: invalid group: '" + s[0] + "'", "There is no group called " + g + ". sudo groupadd makes one."); }
    return yield* owners(this, io, name, s.slice(1), (n) => { if (!this.isRoot && !(n.u === this.user && (!u || u === n.u) && (!g || this.groupsOf(this.user).includes(g)))) { return "Operation not permitted"; } if (u) { n.u = u; } if (g) { n.g = g; } return null; }, p.o.R);
  };
  cmd.chgrp = cmd.chown;

  /* ---------- 5. Archives ---------- */

  const packed = (m, list, zip) => { let n = 0; list.forEach((e) => { const s = m.sizeOf(e.n); n += e.n.t === "d" ? 60 : 90 + (e.n.s !== undefined ? Math.round(s * 0.985) : zip ? Math.round(s * 0.42) : s); }); return Math.max(n, 120); };
  const flat = (m, path, n, out) => { out.push({ p: path + (n.t === "d" ? "/" : ""), n: n.t === "d" ? Object.assign({}, n, { c: {} }) : Object.assign({}, n) }); if (n.t === "d") { m.kids(n).forEach((x) => flat(m, path.replace(/\/$/, "") + "/" + x, n.c[x], out)); } return out; };
  const clean = (p) => p.replace(/\/+$/, "").replace(/^\/+/, "");
  function unpack(m, e, dir, over) {   // puts one item of an archive in a folder. Returns an error text or null
    const parts = clean(e.p).split("/").filter((x) => x && x !== "."); let d = dir;
    for (let i = 0; i < parts.length - 1; i++) { d.c[parts[i]] = d.c[parts[i]] || m.make("d"); d = d.c[parts[i]]; if (d.t !== "d") { return "Not a directory"; } }
    const b = parts[parts.length - 1]; if (!b) { return null; }
    if (!m.can(d, 3)) { return "Permission denied"; }
    if (e.n.t === "d") { if (!d.c[b]) { d.c[b] = Object.assign({}, e.n, { c: {}, u: m.isRoot ? e.n.u : m.user, g: m.isRoot ? e.n.g : m.groupsOf(m.user)[0] }); } return null; }
    if (d.c[b] && over === false) { return "skip"; }
    d.c[b] = Object.assign({}, e.n, { u: m.isRoot ? e.n.u : m.user, g: m.isRoot ? e.n.g : m.groupsOf(m.user)[0] }); return null;
  }
  cmd.tar = function* (a, io) {
    const o = { ex: [] }, names = [], m = this; let i = 0;
    const letters = (t) => { for (let j = 0; j < t.length; j++) { const c = t[j]; if (c === "f" || c === "C") { const v = t.slice(j + 1) || a[++i]; if (c === "f") { o.f = v; } else { o.C = v; } if (v === undefined) { return "tar: option requires an argument -- '" + c + "'"; } if (t.slice(j + 1)) { return null; } } else if ("cxtzvjJakp".includes(c)) { o[c] = true; } else { return "tar: invalid option -- '" + c + "'"; } } return null; };
    for (; i < a.length; i++) {
      const x = a[i]; let e = null;
      if (i === 0 && x[0] !== "-") { e = letters(x); } else if (/^--exclude=/.test(x)) { o.ex.push(x.slice(10)); } else if (x === "--exclude") { o.ex.push(a[++i]); } else if (/^--/.test(x)) { const LO = { create: "c", extract: "x", list: "t", gzip: "z", verbose: "v" }, k = x.slice(2).split("="); if (LO[k[0]]) { o[LO[k[0]]] = true; } else if (k[0] === "file") { o.f = k[1]; } else if (k[0] === "directory") { o.C = k[1]; } else { e = "tar: unrecognized option '" + x + "'"; } } else if (x[0] === "-" && x.length > 1) { e = letters(x.slice(1)); } else { names.push(x); }
      if (e) { return this.fail(io, e + "\nTry 'tar --help' or 'tar --usage' for more information.", "The letters that work here: c make, x extract, t list, z compress, v show names, f file, C folder."); }
    }
    const jobs = (o.c ? 1 : 0) + (o.x ? 1 : 0) + (o.t ? 1 : 0);
    if (jobs !== 1) { return this.fail(io, jobs ? "tar: You may not specify more than one '-Acdtrux', '--delete' or  '--test-label' option\nTry 'tar --help' or 'tar --usage' for more information." : "tar: You must specify one of the '-Acdtrux', '--delete' or '--test-label' options\nTry 'tar --help' or 'tar --usage' for more information.", "Choose one job: c to make, x to extract or t to list.", 2); }
    if (!o.f) { return this.fail(io, o.c ? "tar: Refusing to write archive contents to terminal (missing -f option?)\ntar: Error is not recoverable: exiting now" : "tar: Refusing to read archive contents from terminal (missing -f option?)\ntar: Error is not recoverable: exiting now", "f is missing. It comes last, right before the name of the archive.", 2); }
    const dirL = o.C ? this.look(o.C) : { n: this.node(this.cwd), f: this.cwd };
    if (dirL.error || dirL.n.t !== "d") { return this.fail(io, "tar: " + o.C + ": Cannot open: " + (dirL.error || "Not a directory") + "\ntar: Error is not recoverable: exiting now", "The folder after -C must exist. Make it first with mkdir.", 2); }
    if (o.c) {
      if (!names.length) { return this.fail(io, "tar: Cowardly refusing to create an empty archive\nTry 'tar --help' or 'tar --usage' for more information.", this.node(o.f) ? "First the name of the new archive, then what goes in it." : "Say what goes in the archive.", 2); }
      let code = 0; const list = [], was = this.cwd; this.cwd = dirL.f;
      const ex = o.ex.map((p) => L.globRe(L.plain(p)));
      names.forEach((f) => { const l = this.look(f, { nofollow: true }); if (l.error) { code = this.fail(io, "tar: " + f + ": Cannot stat: " + l.error, this.pathTip(f, l.error), 2); return; } if (f[0] === "/") { io.err("tar: Removing leading `/' from member names\n"); } flat(this, f.replace(/^\/+/, "").replace(/\/+$/, "") || ".", l.n, list); });
      this.cwd = was;
      const keep = list.filter((e) => !ex.some((r) => r.test(m.base(clean(e.p))) || r.test(clean(e.p)) || clean(e.p).split("/").some((x) => r.test(x))));
      if (o.v) { keep.forEach((e) => io.out(e.p + "\n")); }
      if (o.f === "-") { return code; }
      const er = this.write(o.f, ""); if (er) { return this.fail(io, "tar (child): " + o.f + ": Cannot open: " + er + "\ntar: Error is not recoverable: exiting now", this.pathTip(this.up(this.full(o.f)), er), 2); }
      const n = this.node(o.f); n.ar = { kind: o.z || (o.a && /gz$/.test(o.f)) ? "tar.gz" : "tar", list: keep.filter((e) => e.n !== n) }; n.s = packed(this, keep, o.z); if (!o.z) { n.s = Math.ceil((n.s + 1024) / 10240) * 10240; }
      if (code) { io.err("tar: Exiting with failure status due to previous errors\n"); } else if (/gz$/.test(o.f) && !o.z && !o.a) { this.tip = "The name ends in .gz, but without z the archive is not compressed."; } else if (!/\.(tar|tgz|gz|bz2|xz)$/.test(o.f)) { this.tip = "An archive is easier to know by its name when it ends in .tar.gz."; }
      return code;
    }
    const l = this.look(o.f), er = l.error || (!this.can(l.n, 4) ? "Permission denied" : "");
    if (er) { return this.fail(io, "tar (child): " + o.f + ": Cannot open: " + er + "\ntar (child): Error is not recoverable: exiting now\ntar: Child returned status 2\ntar: Error is not recoverable: exiting now", this.pathTip(o.f, er), 2); }
    if (!l.n.ar || l.n.ar.kind === "zip") { return this.fail(io, o.z ? "\ngzip: stdin: not in gzip format\ntar: Child returned status 1\ntar: Error is not recoverable: exiting now" : "tar: This does not look like a tar archive\ntar: Exiting with failure status due to previous errors", o.f + (l.n.ar ? " is a zip file. Use unzip." : " is not a tar archive."), 2); }
    if (o.z && l.n.ar.kind === "tar") { return this.fail(io, "\ngzip: stdin: not in gzip format\ntar: Child returned status 1\ntar: Error is not recoverable: exiting now", "This archive is not compressed. Leave out the z.", 2); }
    const want = names.map(clean), pick = l.n.ar.list.filter((e) => !want.length || want.some((w) => clean(e.p) === w || clean(e.p).startsWith(w + "/"))); let code = 0;
    want.filter((w) => !pick.some((e) => clean(e.p) === w || clean(e.p).startsWith(w + "/"))).forEach((w) => { code = this.fail(io, "tar: " + w + ": Not found in archive", "List the archive with tar -tzf to see the exact names.", 2); });
    pick.forEach((e) => { if (o.t) { io.out((o.v ? bits(e.n) + " " + e.n.u + "/" + e.n.g + " " + pad(e.n.t === "d" ? 0 : this.sizeOf(e.n), 9) + " " + L.strftime("%F %R", e.n.m) + " " : "") + e.p + "\n"); return; } if (o.v) { io.out(e.p + "\n"); } const x = unpack(this, e, dirL.n); if (x) { code = this.fail(io, "tar: " + e.p + ": Cannot open: " + x, "You may not write in that folder.", 2); } });
    if (o.x) { dirL.n.m = this.now(); }
    if (code) { io.err("tar: Exiting with failure status due to previous errors\n"); }
    return code;
  };
  cmd.gzip = function* (a, io, name) {
    const p = opt(this, io, name, a, "kdfrclv123456789", { keep: "k", decompress: "d", force: "f", stdout: "c", list: "l" }); if (!p) { return 1; }
    const un = name === "gunzip" || p.o.d; let code = 0;
    if (!p.args.length) { if (io.in && un === undefined) { io.out(yield* this.all(io)); return 0; } return this.fail(io, "gzip: compressed data not " + (un ? "read from" : "written to") + " a terminal. Use -f to force " + (un ? "de" : "") + "compression.\nFor help, type: gzip -h", "Name a file."); }
    for (const f0 of p.args) {
      let f = f0, l = this.look(f); if (un && l.error && !/\.gz$/.test(f)) { l = this.look(f + ".gz"); if (l.n) { f += ".gz"; } else { l = { error: l.error }; } }
      if (l.error) { code = this.fail(io, "gzip: " + (un && !/\.gz$/.test(f) ? f + ".gz" : f) + ": " + l.error, this.pathTip(f, l.error)); continue; }
      if (l.n.t === "d") { code = this.fail(io, "gzip: " + f + " is a directory -- ignored", "gzip works on one file. Use tar -czf for a folder.", 2); continue; }
      const to = un ? f.replace(/\.tgz$/, ".tar").replace(/\.gz$/, "") : f + ".gz", up = this.node(this.up(this.full(f)));
      if (un && !l.n.gz && !(l.n.ar && l.n.ar.kind === "tar.gz")) { code = this.fail(io, "\ngzip: " + f + ": " + (/\.gz$/.test(f) ? "not in gzip format" : "unknown suffix -- ignored"), "This file is not compressed with gzip.", /\.gz$/.test(f) ? 1 : 2); continue; }
      if (!un && /\.gz$/.test(f)) { code = this.fail(io, "gzip: " + f + " already has .gz suffix -- unchanged", null, 2); continue; }
      if (p.o.c) { io.out(un && l.n.gz ? this.textOf(l.n.gz) : "\u001f\ufffd\b\n"); continue; }
      if (!this.can(up, 3)) { code = this.fail(io, "gzip: " + to + ": Permission denied", "You may not write in this folder."); continue; }
      if (this.node(to) && !p.o.f) { const y = yield* this.line(io.in ? { in: { s: "", p: 0 } } : io, "gzip: " + to + " already exists; do you wish to overwrite (y or n)? "); if (!/^y/i.test(y || "")) { io.err("\tnot overwritten\n"); code = 2; continue; } }
      const b = this.base(this.full(to));
      if (un) { up.c[b] = l.n.gz ? Object.assign({}, l.n.gz, { m: l.n.m }) : Object.assign({}, l.n, { ar: { kind: "tar", list: l.n.ar.list }, s: Math.ceil(packed(this, l.n.ar.list, false) / 10240) * 10240 }); } else { const s = this.sizeOf(l.n); up.c[b] = Object.assign({}, l.n, { d: "", s: l.n.s !== undefined ? Math.round(s * 0.985) + 40 : Math.round(s * 0.45) + 36, gz: Object.assign({}, l.n) }); delete up.c[b].ar; if (l.n.ar && l.n.ar.kind === "tar") { up.c[b].ar = { kind: "tar.gz", list: l.n.ar.list }; } }
      if (!p.o.k) { delete up.c[this.base(l.f)]; }
    }
    return code;
  };
  cmd.gunzip = cmd.gzip;
  cmd.zcat = function* (a, io) { let c = 0; a.forEach((f) => { const l = this.look(f); if (!l.n || !l.n.gz) { c = this.fail(io, "gzip: " + f + ": " + (l.error || "not in gzip format")); } else { io.out(this.textOf(l.n.gz)); } }); return c; };
  const entropy = (n) => (n.s !== undefined ? 1 : 100);
  cmd.zip = function* (a, io) {
    const p = opt(this, io, "zip", a, "rq", { "recurse-paths": "r", quiet: "q" }, 16); if (!p) { return 16; }
    if (p.args.length < 2) { return this.fail(io, "\nzip error: Nothing to do! (" + (p.args[0] || "zip") + ")", "First the name of the new zip file, then what goes in it.", 12); }
    const to = /\.\w+$/.test(p.args[0]) ? p.args[0] : p.args[0] + ".zip", list = []; let code = 0;
    p.args.slice(1).forEach((f) => { const l = this.look(f); if (l.error) { io.err("\tzip warning: name not matched: " + f + "\n"); this.tip = this.pathTip(f, l.error); return; } const c = clean(f).replace(/^(\.\.?\/)+/, ""); if (l.n.t === "d" && !p.o.r) { list.push({ p: c + "/", n: Object.assign({}, l.n, { c: {} }) }); this.tip = f + " is a folder. Without -r, zip stores only the empty folder."; } else { flat(this, c, l.n, list); } });
    if (!list.length) { return this.fail(io, "\nzip error: Nothing to do! (" + to + ")", this.tip, 12); }
    const old = this.look(to), had = old.n && old.n.ar ? old.n.ar.list : [], er = this.write(to, ""); if (er) { return this.fail(io, "zip I/O error: " + er + "\nzip error: Could not create output file (" + to + ")", "You may not write here.", 15); }
    const size = (n) => this.sizeOf(n);
    if (!p.o.q) { list.forEach((e) => io.out((had.some((h) => h.p === e.p) ? "updating: " : "  adding: ") + e.p + (e.n.t === "d" || size(e.n) < 60 ? " (stored 0%)" : " (deflated " + (entropy(e.n) === 1 ? 1 + size(e.n) % 3 : 30 + Math.min(40, Math.round(size(e.n) / 20))) + "%)") + "\n")); }
    const n = this.node(to); n.ar = { kind: "zip", list: had.filter((h) => !list.some((e) => e.p === h.p)).concat(list) }; n.s = packed(this, n.ar.list, true);
    return code;
  };
  cmd.unzip = function* (a, io) {
    let dir = null, list = false, over = null, quiet = false; const names = [];
    for (let i = 0; i < a.length; i++) { if (a[i] === "-d") { dir = a[++i]; } else if (a[i] === "-l") { list = true; } else if (a[i] === "-o") { over = true; } else if (a[i] === "-n") { over = false; } else if (a[i] === "-q") { quiet = true; } else if (/^-/.test(a[i])) { return this.fail(io, "unzip: option " + a[i] + " is not on the practice computer", "unzip works here with -l, -d, -o, -n and -q.", 10); } else { names.push(a[i]); } }
    if (!names.length) { return this.fail(io, "Usage: unzip [-opts] file[.zip] [list] [-d exdir]", "Name the zip file.", 10); }
    let l = this.look(names[0]); if (l.error) { l = this.look(names[0] + ".zip"); }
    if (l.error) { return this.fail(io, "unzip:  cannot find or open " + names[0] + ", " + names[0] + ".zip or " + names[0] + ".ZIP.", this.pathTip(names[0], "No such file or directory"), 9); }
    if (!l.n.ar || l.n.ar.kind !== "zip") { return this.fail(io, "Archive:  " + names[0] + "\n  End-of-central-directory signature not found.  Either this file is not\n  a zipfile, or it constitutes one disk of a multi-part archive.", "This is not a zip file." + (l.n.ar ? " It is a tar archive: use tar -xzf." : ""), 9); }
    const items = l.n.ar.list.filter((e) => names.length === 1 || names.slice(1).some((w) => L.globRe(L.plain(w)).test(clean(e.p)) || e.p === w));
    if (!quiet || list) { io.out("Archive:  " + names[0] + "\n"); }
    if (list) { let t = 0; io.out("  Length      Date    Time    Name\n---------  ---------- -----   ----\n"); items.forEach((e) => { const s = e.n.t === "d" ? 0 : this.sizeOf(e.n); t += s; io.out(pad(s, 9) + "  " + L.strftime("%F %R", e.n.m) + "   " + e.p + "\n"); }); io.out("---------                     -------\n" + pad(t, 9) + "                     " + items.length + (items.length === 1 ? " file" : " files") + "\n"); return 0; }
    if (dir && !this.node(dir)) { const c = yield* cmd.mkdir.call(this, [dir], io); if (c) { return 2; } }
    const d = this.node(dir || "."), pre = dir ? dir.replace(/\/$/, "") + "/" : "";
    for (const e of items) {
      const at = this.node(this.full(pre + e.p)); let o = over;
      if (at && at.t === "f" && over === null) { const r = yield* this.line(io.in ? { in: { s: "n\n", p: 0 } } : io, "replace " + pre + e.p + "? [y]es, [n]o, [A]ll, [N]one, [r]ename: "); if (/^A/.test(r || "")) { over = o = true; } else if (/^N/.test(r || "")) { over = o = false; } else { o = /^y/.test(r || ""); } }
      const x = unpack(this, e, d, o === null ? true : o); if (x === "skip") { continue; } if (x) { return this.fail(io, "error:  cannot create " + pre + e.p + "\n        " + x, "You may not write here.", 50); }
      if (!quiet) { io.out((e.n.t === "d" ? "   creating: " : this.sizeOf(e.n) < 60 ? " extracting: " : "  inflating: ") + pre + e.p + (e.n.t === "d" ? "" : "  ") + "\n"); }
    }
  };

  L.add(sh, true); L.add(cmd); L.ask = ask; L.flat = flat; L.total = total;
}(typeof window !== "undefined" ? window : globalThis));
