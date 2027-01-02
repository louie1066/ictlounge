/* The practice computer of the Linux courses: marking a task, and doing its solution. Load js/linux-run.js first.
   A task: {checks: [...], solution: [lines], cmd: {how the computer starts; see linux-run.js. Also edit, file, run, inputs}}.
   cmd.edit: the task is a script with this path. cmd.file: its first text. cmd.run: the lines that run it.
   A solution line can also be: "» text" typed in nano (the line before it opens nano), "^C", "^D", "^Z", "^T" (jump to the next cron job).

   Checks (each has "label" and "fail"):
     typed        a command that matches "pattern" was typed and worked ("any": true also counts one with an error)
     cwd          the prompt is in the folder "path"
     exists / gone      "path" is there ("is": "file", "dir" or "link"), or is not there
     file_is / file_has / file_lacks   the text of "path" is, has or does not have "text" (a list: all of them, in order)
     same_as      "path" has the same content as "to" (files or folders)
     output_has / output_lacks   the window showed "text" (a list: all of them, in this order)
     mode         "path" has the permissions "is" ("640"), or "has" / "lacks" such as "u+x"
     owner        "path" belongs to "user" and/or "group"
     member       the user "user" is in the group "group"
     link         "path" is a link to "to"
     archive_has / archive_lacks   the archive "path" holds "text" (the end of a name inside it)
     var / alias  the variable or alias "name" "is" this text ("exported": true: programs can see it)
     process / no_process   a program with "name" runs, or does not
     service      "name" "is" running or stopped ("enabled": true or false)
     installed    the package "name" is there ("is": false: it is not)
     cron         a cron line matches "pattern"
     host         the learner is signed in to "is"
     code_has / code_lacks   the script ("path", or the one of the task) matches "pattern" ("min" times), or does not
     exit         the last command ended with the status "is"
     runs         runs "command" on a copy, with "inputs" as answers and "add" for extra files; every check in "checks" must pass there
   A path in a check is read from the folder where the task starts, or from ~ or /. "on": "lighthouse" looks on that computer. */
(function (G) {
  "use strict";
  const L = G.LinuxRun || require("./linux-run.js");
  const loose = (t) => String(t).replace(/\s+/g, " ").trim(), low = (t) => loose(t).toLowerCase();
  const inOrder = (where, list) => { let at = 0; return [].concat(list).every((t) => { const k = where.indexOf(low(t), at); at = k + low(t).length; return k !== -1; }); };
  const TYPES = ["typed", "cwd", "exists", "gone", "file_is", "file_has", "file_lacks", "same_as", "output_has", "output_lacks", "mode", "owner", "member", "link", "archive_has", "archive_lacks", "var", "alias", "process", "no_process", "service", "installed", "cron", "host", "code_has", "code_lacks", "exit", "runs"];

  function newMachine(cmd) {
    cmd = cmd || {};
    const m = new L.Machine(cmd);
    if (cmd.edit) { m.file = m.full(cmd.edit); if (cmd.file) { m.put(m.file, { text: cmd.file.join("\n") + (cmd.file.length ? "\n" : ""), mode: cmd.mode || "664" }, m.now()); } }
    return m;
  }
  function drive(m, lines, keep) {   // types lines one after the other; a line answers a question if the computer asks one
    for (let i = 0; i < lines.length; i++) {
      const l = lines[i];
      if (l === "^C") { m.stop(); continue; } if (l === "^D") { m.eof(); continue; } if (l === "^Z") { m.suspend(); continue; } if (l === "^T") { m.cronNext(); continue; }
      if (/^» ?/.test(l)) { let t = ""; while (i < lines.length && /^» ?/.test(lines[i])) { t += lines[i++].replace(/^» ?/, "") + "\n"; } i--; if (m.state === "app") { m.closeApp(m.ask.keep ? m.ask.text + t : t); } continue; }
      let n = 0; while ((m.state === "wait" || m.state === "app") && n++ < 9) { m.state === "app" ? m.closeApp() : m.answer(""); }
      if (l === "q" && m.state !== "line") { continue; }
      if (auto(m, l)) { continue; }
      m.type(l);
    }
    if (keep) { return; }   // the window: what is open stays open
    auto(m, null);
    let n = 0; while ((m.state === "wait" || m.state === "app") && n++ < 9) { m.state === "app" ? m.closeApp() : m.answer(""); }
  }
  // Passwords and "press Enter" questions answer themselves, so a solution does not need those lines. True when the line was such an answer
  function auto(m, l) { let n = 0; while (m.state === "line" && m.ask.auto !== undefined && n++ < 20) { if (l !== null && l === m.ask.auto) { m.answer(l); return true; } m.answer(m.ask.auto); } return false; }
  function cloneWorlds(a, b) { Object.keys(a.worlds).forEach((h) => { const x = a.worlds[h]; b.worlds[h] = Object.assign({}, x, { root: a.copyNode(x.root, true), procs: x.procs.map((p) => Object.assign({}, p)), services: JSON.parse(JSON.stringify(x.services)), cron: Object.assign({}, x.cron), packages: new Set(x.packages) }); }); }
  function markOne(c, m, cmd) {
    if (c.on && m.worlds[c.on] !== m.w) { if (!m.worlds[c.on]) { return false; } const w = m.w, cwd = m.cwd; m.w = m.worlds[c.on]; try { return markOne(Object.assign({}, c, { on: null }), m, cmd); } finally { m.w = w; m.cwd = cwd; } }
    const was = m.cwd, base = m.worlds.puffin, w = m.w, user = m.user;
    const at = (p) => { if (!p) { return null; } if (/^[~\/]/.test(p)) { return p[0] === "~" ? L.HOME + p.slice(1) : p; } const s = cmd.start || "~"; return (s[0] === "~" ? L.HOME + s.slice(1) : s) + "/" + p; };
    const p = at(c.path), node = (q, o) => { const z = m.cwd; m.cwd = "/"; try { return m.node(q, o); } finally { m.cwd = z; } };
    const text = () => { const n = node(p); return n && n.t === "f" ? m.textOf(n) : null; };
    if (!c.on && c.type !== "host" && c.type !== "cwd") { m.w = m.w === base || c.on === null ? m.w : base; }
    try {
      let n, t;
      switch (c.type) {
        case "typed": { const re = new RegExp(c.pattern, c.caps === false ? "i" : ""); return m.history.some((h) => (h.ok || c.any) && re.test(loose(h.line).replace(/\s*;\s*$/, ""))); }
        case "cwd": return was === m.full(p) && m.w === (c.on === null ? m.w : w);
        case "exists": n = node(p, { nofollow: c.is === "link" }); return !!n && (!c.is || { file: "f", dir: "d", link: "l" }[c.is] === n.t);
        case "gone": return !node(p, { nofollow: true });
        case "file_is": t = text(); return t !== null && t.split("\n").map(low).join("\n").trim() === [].concat(c.text).join("\n").split("\n").map(low).join("\n").trim();
        case "file_has": t = text(); return t !== null && inOrder(low(t), c.text);
        case "file_lacks": t = text(); return t !== null && ![].concat(c.text).some((x) => low(t).includes(low(x)));
        case "same_as": { const a = node(p), b = node(at(c.to)), eq = (x, y) => !!x && !!y && x.t === y.t && (x.t === "d" ? Object.keys(x.c).length === Object.keys(y.c).length && Object.keys(x.c).every((k) => eq(x.c[k], y.c[k])) : m.sizeOf(x) === m.sizeOf(y) && x.d === y.d); return eq(a, b); }
        case "output_has": return inOrder(low(m.seen), c.text);
        case "output_lacks": return ![].concat(c.text).some((x) => low(m.seen).includes(low(x)));
        case "mode": { n = node(p); if (!n) { return false; } if (c.is !== undefined) { return (n.mode & 0o777) === parseInt(c.is, 8); } const k = /^([ugo]+)\+([rwx]+)$/.exec(c.has || c.lacks); return Array.from(k[1]).every((u) => Array.from(k[2]).every((r) => !!(n.mode & ({ r: 4, w: 2, x: 1 }[r] << { u: 6, g: 3, o: 0 }[u])) === !!c.has)); }
        case "owner": n = node(p); return !!n && (!c.user || n.u === c.user) && (!c.group || n.g === c.group);
        case "member": return !!m.userInfo(c.user) && m.groupsOf(c.user).includes(c.group);
        case "link": n = node(p, { nofollow: true }); return !!n && n.t === "l" && node(p) !== null && m.full(n.to[0] === "/" ? n.to : m.up(m.full(p)) + "/" + n.to) === m.full(at(c.to));
        case "archive_has": case "archive_lacks": { n = node(p); if (!n || !n.ar) { return false; } const has = (x) => n.ar.list.some((e) => ("/" + e.p.replace(/\/$/, "")).endsWith("/" + x.replace(/\/$/, ""))); return [].concat(c.text).every((x) => has(x) === (c.type === "archive_has")); }
        case "var": { const v = (m.stack && m.stack.length ? m.stack[0].sh : m.sh).vars[c.name]; return !!v && (c.is === undefined || loose(v.v) === loose(c.is)) && (!c.exported || !!v.x); }
        case "alias": { const v = m.sh.alias[c.name]; return v !== undefined && (c.is === undefined || loose(v) === loose(c.is)); }
        case "process": return m.w.procs.some((x) => x.cmd.includes(c.name)); case "no_process": return !m.w.procs.some((x) => x.cmd.includes(c.name));
        case "service": { const s = m.w.services[c.name]; return !!s && (c.is === undefined || (s.st === "running") === (c.is === "running")) && (c.enabled === undefined || s.enabled === c.enabled); }
        case "installed": return m.w.packages.has(c.name) === (c.is !== false);
        case "cron": return (m.w.cron.robin || "").split("\n").some((l) => !/^\s*#/.test(l) && new RegExp(c.pattern).test(loose(l)));
        case "host": return w.host === c.is;
        case "exit": return m.sh.last === c.is;
        case "code_has": case "code_lacks": { const q = p || m.file, f = q ? node(q) : null, s = f ? m.textOf(f) : "", k = (s.match(new RegExp(c.pattern, "gm")) || []).length; return c.type === "code_has" ? k >= (c.min || 1) : !!f && k === 0; }
        case "runs": {
          const k = new L.Machine(cmd); cloneWorlds(m, k); k.w = k.worlds.puffin; k.file = m.file; k.cwd = k.full(cmd.start || "~"); k.clock = m.clock;
          Object.keys(c.add || {}).forEach((q) => k.put(at(q), c.add[q])); (c.remove || []).forEach((q) => { const f = at(q), up = k.node(k.up(f)); if (up && up.c) { delete up.c[k.base(f)]; } });
          k.seen = ""; drive(k, [].concat(c.command, c.inputs || []));
          let z = 0; while (k.state !== "ready" && z++ < 40) { k.state === "app" ? k.closeApp() : k.state === "line" ? k.eof() : k.answer(""); }
          return k.state === "ready" && (c.checks || []).every((x) => markOne(x, k, cmd));
        }
      }
      return false;
    } finally { m.w = w; m.user = user; m.cwd = was; }
  }
  function mark(task, m) { return (task.checks || []).map((c) => { let ok = false; try { ok = !!markOne(c, m, task.cmd || {}); } catch (e) { if (typeof console !== "undefined") { console.error(e); } } return { ok: ok, message: c.fail }; }); }
  function solve(task, m) {
    const cmd = task.cmd || {}, lines = Array.isArray(task.solution) ? task.solution : String(task.solution || "").replace(/\n$/, "").split("\n");
    m = m || newMachine(cmd);
    if (cmd.edit) { m.edit(m.file || cmd.edit, lines.join("\n") + "\n"); drive(m, (cmd.run || []).concat(cmd.inputs || [])); } else { drive(m, lines); }
    return m;
  }
  function screen(lines, cmd) { const m = newMachine(cmd); if (cmd && cmd.run_first) { drive(m, cmd.run_first); m.screen = []; } drive(m, lines); return m.text().replace(/\s+$/, ""); }

  Object.assign(L, { machine: newMachine, mark: mark, solve: solve, drive: drive, screen: screen, CHECKS: TYPES });
  Object.defineProperty(L, "names", { get: () => Object.keys(L.COMMANDS).filter((x) => /^[a-z]/.test(x)) });
}(typeof window !== "undefined" ? window : globalThis));
