/* The terminal window of the Linux courses and of the Linux Terminal tool. Load js/linux-run.js and its parts first.
   It shares the look of the Command Prompt window (css/cmd-course.css), plus css/linux-course.css.

   Parts of this file:
   1. Colours for Bash
   2. The window: the text, the prompt, typing, keys, questions and waiting
   3. nano, less, man and top, inside the window
   4. The script editor beside or above the window

   G.LinuxTerm = { colour, makeWindow, makePad, kit } . kit: the small helpers that js/py-course.js gives in a lesson, for pages without it. */
(function (G) {
  "use strict";
  const L = G.LinuxRun || (typeof require === "function" ? require("./linux-run.js") : null);
  if (!L) { return; }

  /* ---------- 1. Colours ---------- */

  const esc = (t) => String(t).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;"), span = (c, t) => "<span class=\"ce-" + c + "\">" + esc(t) + "</span>";
  const KEYS = new Set(["if", "then", "elif", "else", "fi", "for", "in", "while", "until", "do", "done", "case", "esac", "function"]);
  const TOKEN = /(#.*$)|('[^']*'?)|("(?:\\.|[^"\\])*"?)|(\$(?:\{[^}]*\}|\(\(|\(|[A-Za-z_]\w*|[0-9?#@*$!]))|(\\.)|([^\s;|&<>()"'$\\]+)|(&&|\|\||;;|>>|[;|&<>()])|(\s+)/g;
  function colourLine(line) {
    if (/^» ?/.test(line)) { return span("str", line); }   // typed in nano
    if (/^\^[A-Z]$/.test(line)) { return span("fn", line); }
    let out = "", first = true, k, head = false;
    TOKEN.lastIndex = 0;
    while ((k = TOKEN.exec(line)) !== null) {
      if (k[1]) { out += TOKEN.lastIndex === line.length && (k.index === 0 || /\s/.test(line[k.index - 1])) ? span("com", k[1]) : esc(k[1]); } else if (k[2] || k[3]) { out += span("str", k[0]); first = false; } else if (k[4]) { out += span("fn", k[0]); first = k[4] === "$("; } else if (k[6]) {
        const w = k[6];
        if (/^[A-Za-z_]\w*=/.test(w) && first) { const at = w.indexOf("="); out += span("fn", w.slice(0, at)) + esc(w.slice(at)); } else if (KEYS.has(w) && (first || w === "in" || w === "do")) { out += span("kw", w); first = !/^(for|in|case|function)$/.test(w); head = w === "for" || w === "case"; continue; } else if (first && !head && (L.COMMANDS[w] || w === "[" || w === "[[" || w === "!")) { out += span("kw", w); first = w === "sudo" || w === "!" || w === "nohup" || w === "xargs"; } else if (/^--?[A-Za-z]/.test(w)) { out += span("num", w); } else { out += esc(w); first = false; }
        head = false;
      } else if (k[7]) { out += esc(k[7]); if (/^(&&|\|\||;;|[;|&(])$/.test(k[7])) { first = true; } if (k[7] === ")") { first = true; } } else { out += esc(k[0]); }
    }
    return out;
  }
  const colour = (text) => String(text).split("\n").map(colourLine).join("\n");
  if (typeof document === "undefined") { G.LinuxTerm = { colour: colour }; if (typeof module !== "undefined" && module.exports) { module.exports = G.LinuxTerm; } return; }

  /* ---------- Helpers for a page without the lesson player ---------- */

  const el = (tag, cls, text) => { const e = document.createElement(tag); if (cls) { e.className = cls; } if (text !== undefined && text !== null) { e.textContent = text; } return e; };
  const button = (cls, text, title) => { const b = el("button", cls, text); b.type = "button"; if (title) { b.title = title; } return b; };
  const vv = window.visualViewport;
  const kit = {
    el: el, PHONE: window.matchMedia("(max-width: 767px)"),
    keyboardOpen: () => !!vv && window.innerHeight - vv.height > 120,
    closeKeyboard: () => { const a = document.activeElement, was = kit.keyboardOpen(); if (a && /^(INPUT|TEXTAREA)$/.test(a.tagName)) { a.blur(); } return was; },
    waitForSettle: (fn) => setTimeout(fn, 350),
    scrollFor: (r) => { const h = vv ? vv.height : window.innerHeight, over = r.bottom - h + 12; return over > 0 ? window.scrollY + over : null; },
    reveal: (node) => { const r = node.getBoundingClientRect(), head = document.querySelector(".site-header, header"), top = head ? head.getBoundingClientRect().height + 10 : 10; if (r.top < top || r.bottom > window.innerHeight) { window.scrollTo({ top: Math.max(0, window.scrollY + r.top - top), behavior: window.matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth" }); } return Promise.resolve(); }
  };

  /* ---------- 2. The window ---------- */

  const TOUCH = ["Tab", "↑", "Ctrl C", "/", "-", "~", "|", ">", "*", "$", "\"", "'", ".", "&"];

  // o: { kit, id, before (runs before every command), after (runs after every change) }
  function makeWindow(o) {
    const kit = o.kit; let m = null, shownI = 0, shownLen = 0, shownArr = null, hist = 0, tabs = 0, timer = null, askShown = null, app = null, draft = "";
    const win = el("div", "cmd-win lx-term"), bar = el("div", "cmd-title"), name = el("span", "", "Terminal"), scroll = el("div", "cmd-screen"), log = el("div", "cmd-text"), form = el("form", "cmd-line");
    win.setAttribute("role", "region"); win.setAttribute("aria-label", "Linux terminal");
    bar.appendChild(el("span", "cmd-title-icon", ">_")).setAttribute("aria-hidden", "true"); bar.appendChild(name);
    scroll.tabIndex = 0; scroll.setAttribute("aria-label", "Text in the terminal"); log.setAttribute("role", "log"); log.setAttribute("aria-live", "polite");
    const row = el("div", "cmd-row"), prompt = el("label", "cmd-prompt"), input = el("input", "cmd-input"), enter = el("button", "cmd-key cmd-enter", "Enter"), answers = el("div", "cmd-answers"), note = el("p", "cmd-wait"), touch = el("div", "cmd-touch"), hidden = el("span", "visually-hidden");
    input.type = "text"; input.id = "lx-input-" + o.id; prompt.htmlFor = input.id; input.name = "lx-command";
    ["autocomplete", "autocapitalize", "autocorrect"].forEach((a) => input.setAttribute(a, "off")); input.setAttribute("spellcheck", "false"); input.setAttribute("enterkeyhint", "enter"); input.setAttribute("data-1p-ignore", ""); input.setAttribute("data-lpignore", "true");
    enter.type = "submit"; note.setAttribute("role", "status");
    row.append(prompt, input, enter); touch.setAttribute("role", "group"); touch.setAttribute("aria-label", "Extra keys");
    TOUCH.forEach((k) => { const b = button("cmd-key", k); if (k === "↑") { b.setAttribute("aria-label", "Earlier command"); } b.addEventListener("click", () => touchKey(k)); touch.appendChild(b); });
    form.append(row, answers, note, touch); scroll.append(log, form);
    const cover = el("div", "lx-app"); cover.hidden = true;
    win.append(bar, scroll, cover);
    form.addEventListener("mousedown", (e) => { if (e.target.tagName === "BUTTON" && document.activeElement === input) { e.preventDefault(); } });   // keeps the phone keyboard open

    function add(kind, text) {
      const piece = (c, t) => { const s = el("span", c); s.textContent = t; log.appendChild(s); }, p = kind === "in" && /^([a-z_][\w-]*@[\w-]+:[^\n]*?[$#] )([^]*)$/.exec(text);
      if (p) { piece("cmd-in-prompt lx-prompt", p[1]); piece("cmd-in", p[2]); } else { piece("cmd-" + kind, text); }
    }
    function render() {
      const s = m.screen;
      if (s !== shownArr) { log.textContent = ""; shownArr = s; shownI = 0; shownLen = 0; }   // clear, or another computer
      for (let i = shownI; i < s.length; i++) { const t = i === shownI ? s[i].t.slice(shownLen) : s[i].t; if (t) { add(s[i].k, t); } }
      if (s.length) { shownI = s.length - 1; shownLen = s[shownI].t.length; }
    }
    const toEnd = () => { scroll.scrollTop = scroll.scrollHeight; scroll.scrollLeft = 0; };
    const stopTimer = () => { if (timer) { clearInterval(timer); timer = null; } };
    function state() {
      const s = m.state, secret = s === "line" && !!m.ask.secret;
      name.textContent = m.user + "@" + m.w.host + ": " + m.short(m.cwd);
      prompt.textContent = s === "ready" ? m.prompt() : "";
      hidden.textContent = s === "ready" ? " Type a command, then press Enter" : secret ? "Type the practice password, then press Enter" : "Type your answer, then press Enter"; prompt.appendChild(hidden);
      prompt.classList.toggle("cmd-prompt--empty", s !== "ready"); prompt.classList.toggle("lx-prompt", s === "ready");
      input.classList.toggle("lx-secret", secret); input.disabled = false;
      input.placeholder = s === "line" ? (secret ? "practice password" : m.ask.typing ? "Type a line. Ctrl + D ends" : m.ask.cont ? "Go on with the command" : "Type your answer") : s === "wait" ? "Busy" : "";
      if (m.ask === askShown) { return; }
      askShown = m.ask; stopTimer(); answers.textContent = ""; note.textContent = "";
      const put = (t, fn) => { const b = button("cmd-key cmd-answer", t); b.addEventListener("click", () => { fn(); input.focus({ preventScroll: true }); }); answers.appendChild(b); };
      if (s === "line" && m.ask.typing) { put("Ctrl D", () => { m.eof(); changed(); }); }
      if (s === "wait") {
        if (!m.ask.follow) { put("Skip the wait", () => press()); }
        put("Ctrl C", halt); if (!m.ask.follow) { put("Ctrl Z", pause); countDown(m.ask.secs); } else { note.textContent = "Waiting. Press Ctrl + C to stop."; }
      }
      if (s === "app") { openApp(); } else if (!cover.hidden) { closeCover(); }
    }
    function countDown(secs) {   // real seconds, but never more than 5: this is practice
      let left = Math.min(Math.ceil(secs), 5); const mine = m;
      const tell = () => { note.textContent = "Busy for " + left + (left === 1 ? " second" : " seconds") + (secs > 5 ? " (shortened from " + Math.ceil(secs) + ")" : "") + "."; };
      tell(); timer = setInterval(() => { left -= 1; if (mine !== m || m.state !== "wait") { stopTimer(); return; } if (left <= 0) { stopTimer(); press(); } else { tell(); } }, 1000);
    }
    const update = () => { render(); state(); toEnd(); };
    function changed() { update(); o.after(); keepRow(); }
    const commands = () => m.history.map((h) => h.line.replace(/\n/g, "; "));

    function send(text) { o.before(); if (m.state === "ready") { m.type(text); hist = commands().length; } else { m.answer(text); } input.value = ""; draft = ""; tabs = 0; changed(); }
    function press() { if (m.state !== "wait") { return; } stopTimer(); m.answer(""); input.value = ""; changed(); }
    function halt() { stopTimer(); if (m.state === "ready" && input.value) { m.show("in", m.prompt() + input.value + "^C\n"); } else { m.stop(); } input.value = ""; tabs = 0; changed(); }
    function pause() { stopTimer(); m.suspend(); changed(); }
    function older(step) { const list = commands(); if (hist >= list.length) { draft = input.value; } hist = Math.max(0, Math.min(list.length, hist + step)); input.value = hist === list.length ? draft : list[hist]; tabs = 0; setTimeout(() => input.setSelectionRange(input.value.length, input.value.length), 0); }
    function complete() {
      const at = input.selectionStart, rest = input.value.slice(at), r = m.complete(input.value.slice(0, at));
      if (r.text !== input.value.slice(0, at)) { input.value = r.text + rest; input.setSelectionRange(r.text.length, r.text.length); tabs = 0; return true; }
      if (r.list.length) { if (tabs++) { m.showList(input.value, r.list); update(); tabs = 0; } else { note.textContent = "More than one name fits. Press Tab again to see them."; setTimeout(() => { if (/^More than/.test(note.textContent)) { note.textContent = ""; } }, 2500); } return true; }
      return false;
    }
    function insert(ch) { const a = input.selectionStart, b = input.selectionEnd; input.value = input.value.slice(0, a) + ch + input.value.slice(b); input.setSelectionRange(a + ch.length, a + ch.length); tabs = 0; }
    function touchKey(k) { if (k === "Ctrl C") { halt(); } else if (m.state === "wait") { return; } else if (k === "Tab") { complete(); } else if (k === "↑") { older(-1); } else { insert(k); } input.focus({ preventScroll: true }); }
    form.addEventListener("submit", (e) => { e.preventDefault(); if (m.state === "wait") { press(); } else { send(input.value); } });
    input.addEventListener("keydown", (e) => {
      const k = e.key, low = k.toLowerCase();
      if (e.isComposing || e.metaKey || e.altKey) { return; }
      if (e.ctrlKey) {
        if (low === "c" && input.selectionStart === input.selectionEnd && !String(window.getSelection())) { e.preventDefault(); halt(); } else if (low === "d" && !input.value) { e.preventDefault(); if (m.state !== "wait") { m.eof(); changed(); } } else if (low === "l") { e.preventDefault(); if (m.state === "ready") { m.screen = []; update(); } } else if (low === "z" && m.state === "wait") { e.preventDefault(); pause(); } else if (low === "u" && input.value) { e.preventDefault(); input.value = input.value.slice(input.selectionStart); input.setSelectionRange(0, 0); } else if (low === "a" && m.state === "ready") { e.preventDefault(); input.setSelectionRange(0, 0); } else if (low === "e") { e.preventDefault(); input.setSelectionRange(input.value.length, input.value.length); } else if (low === "r" && m.state === "ready") { e.preventDefault(); const t = input.value, f = commands().slice(0, t ? undefined : hist).reverse().find((c) => t && c.includes(t) && c !== t); if (f) { input.value = f; } else { note.textContent = "Type a part of an old command, then press Ctrl + R to find it."; setTimeout(() => { if (/Ctrl \+ R/.test(note.textContent)) { note.textContent = ""; } }, 3000); } }
        return;
      }
      if (m.state === "wait") { if (k === "Enter") { e.preventDefault(); } return; }
      if (k === "Enter") { e.preventDefault(); if (!e.repeat) { send(input.value); } } else if (k === "ArrowUp" && m.state === "ready") { e.preventDefault(); older(-1); } else if (k === "ArrowDown" && m.state === "ready") { e.preventDefault(); older(1); } else if (k === "Tab" && !e.shiftKey && m.state === "ready" && input.value.trim()) { if (complete()) { e.preventDefault(); } } else if (k === "Escape" && input.value) { e.preventDefault(); input.value = ""; }
    });
    input.addEventListener("input", () => { tabs = 0; if (/[“”‘’]/.test(input.value)) { const at = input.selectionStart; input.value = input.value.replace(/[“”]/g, "\"").replace(/[‘’]/g, "'"); input.setSelectionRange(at, at); } });   // phones change quotes
    input.addEventListener("paste", (e) => { const t = (e.clipboardData || window.clipboardData).getData("text"); if (!/\n/.test(t)) { return; } e.preventDefault(); const ls = t.replace(/\r/g, "").replace(/\n+$/, "").split("\n"); insert(ls.shift()); while (ls.length) { send(input.value); insert(ls.shift()); } });
    scroll.addEventListener("click", (e) => { if (e.target.closest("button, input, label") || String(window.getSelection())) { return; } input.focus({ preventScroll: true }); });
    function keepRow() { if (!kit.PHONE.matches || document.activeElement !== input || !kit.keyboardOpen()) { return; } toEnd(); const y = kit.scrollFor(form.getBoundingClientRect()); if (y !== null) { window.scrollTo({ top: y, behavior: "auto" }); } }
    input.addEventListener("focus", () => kit.waitForSettle(keepRow));

    /* ---------- 3. nano, less, man and top ---------- */

    function closeCover() { cover.hidden = true; cover.textContent = ""; app = null; win.classList.remove("has-app"); }
    function leave(text) { closeCover(); m.closeApp(text); changed(); input.focus({ preventScroll: true }); }
    function openApp() { const a = m.ask; if (app === a) { return; } app = a; cover.textContent = ""; cover.hidden = false; win.classList.add("has-app"); (a.app === "nano" ? nano : pager)(a); }
    function pager(a) {
      const head = el("p", "lx-app-head", a.app === "top" ? "top: the busiest programs first" : a.title), text = el("div", "lx-pager"), foot = el("div", "lx-app-foot"), status = el("span", "lx-app-status", ""), find = el("input", "lx-find");
      text.tabIndex = 0; text.textContent = a.text; text.setAttribute("aria-label", a.title + ". Press q to leave"); text.setAttribute("role", "document"); find.type = "text"; find.hidden = true; find.placeholder = "Find a word, then Enter"; find.setAttribute("aria-label", "Find a word"); find.autocapitalize = "off"; let word = "", at = -1;
      const page = (d) => text.scrollBy({ top: d * text.clientHeight * 0.9 }), tell = () => { status.textContent = text.scrollTop + text.clientHeight >= text.scrollHeight - 4 ? "(END)" : ":"; };
      function search(next) { if (!word) { return; } const low = a.text.toLowerCase(), w = word.toLowerCase(); let i = low.indexOf(w, next ? at + 1 : 0); if (i === -1) { i = low.indexOf(w); } if (i === -1) { status.textContent = "Pattern not found"; return; } at = i; text.innerHTML = esc(a.text.slice(0, i)) + "<mark>" + esc(a.text.slice(i, i + w.length)) + "</mark>" + esc(a.text.slice(i + w.length)); const k = text.querySelector("mark"); text.scrollTop = Math.max(0, k.offsetTop - 40); }
      const openFind = () => { find.hidden = false; find.value = ""; find.focus(); };
      const btn = (t, l, fn) => { const b = button("cmd-key", t); b.setAttribute("aria-label", l); b.addEventListener("click", fn); foot.appendChild(b); return b; };
      foot.appendChild(status);
      if (a.app !== "top") { btn("Space", "Next page", () => { page(1); text.focus({ preventScroll: true }); }); btn("b", "Page before", () => { page(-1); text.focus({ preventScroll: true }); }); btn("/", "Find a word", openFind); }
      btn("q", "Leave", () => leave()).classList.add("lx-key-main"); foot.appendChild(find);
      text.addEventListener("scroll", tell);
      text.addEventListener("keydown", (e) => { const k = e.key; if (e.ctrlKey && k === "c") { if (a.app === "top") { e.preventDefault(); leave(); } return; } if (e.ctrlKey || e.metaKey || e.altKey) { return; } if (k === "q" || k === "Q") { e.preventDefault(); leave(); } else if (a.app === "top") { return; } else if (k === " " || k === "f" || k === "PageDown") { e.preventDefault(); page(1); } else if (k === "b" || k === "PageUp") { e.preventDefault(); page(-1); } else if (k === "/") { e.preventDefault(); openFind(); } else if (k === "n") { search(true); } else if (k === "g") { text.scrollTop = 0; } else if (k === "G") { text.scrollTop = text.scrollHeight; } else if (k === "j" || k === "Enter") { e.preventDefault(); text.scrollTop += 20; } else if (k === "k") { text.scrollTop -= 20; } });
      find.addEventListener("keydown", (e) => { if (e.key === "Enter") { e.preventDefault(); word = find.value; at = -1; find.hidden = true; text.focus({ preventScroll: true }); search(false); } else if (e.key === "Escape") { find.hidden = true; text.focus({ preventScroll: true }); } });
      cover.append(head, text, foot); setTimeout(() => { text.focus({ preventScroll: true }); tell(); }, 0);
    }
    function nano(a) {
      let saved = null, dirty = false, asking = null, clip = "";
      const head = el("p", "lx-app-head lx-nano-head"), area = el("textarea", "lx-nano"), status = el("p", "lx-app-status lx-nano-status", a.status || ""), ask = el("div", "lx-nano-ask"), foot = el("div", "lx-app-foot lx-nano-keys");
      status.setAttribute("role", "status"); ask.hidden = true; area.value = a.text; area.setAttribute("aria-label", "nano: " + a.title); area.setAttribute("spellcheck", "false"); ["autocomplete", "autocapitalize", "autocorrect"].forEach((x) => area.setAttribute(x, "off")); area.wrap = "off"; area.readOnly = !!a.locked;
      const title = () => { head.textContent = ""; head.append(el("span", "", "GNU nano 8.7"), el("span", "", a.title), el("span", "", dirty ? "Modified" : "")); };
      const say = (t) => { status.textContent = t; };
      function write(then) { saved = area.value; dirty = false; title(); say("[ Wrote " + (saved ? saved.replace(/\n$/, "").split("\n").length : 0) + " lines ]"); if (then) { then(); } }
      function question(text, keys) { ask.hidden = false; ask.textContent = ""; ask.appendChild(el("span", "", text)); asking = keys; keys.forEach((k) => { const b = button("cmd-key", k[1]); b.addEventListener("click", () => answer(k)); ask.appendChild(b); }); ask.querySelector("button").focus({ preventScroll: true }); }
      function answer(k) { asking = null; ask.hidden = true; k[2](); if (app === a) { area.focus({ preventScroll: true }); } }
      function save(then) { if (a.cron) { write(then); return; } question("File Name to Write: " + a.title, [["Enter", "Enter: save", () => write(then)], ["Escape", "Cancel", () => say("[ Cancelled ]")]]); }
      function exit() { if (!dirty) { leave(saved === null ? undefined : saved); return; } question("Save modified buffer?", [["y", "Y Yes", () => save(() => leave(saved))], ["n", "N No", () => leave(saved === null ? undefined : saved)], ["Escape", "Cancel", () => say("[ Cancelled ]")]]); }
      function cut() { const v = area.value, p = area.selectionStart, s = v.lastIndexOf("\n", p - 1) + 1; let e = v.indexOf("\n", p); e = e === -1 ? v.length : e + 1; clip = v.slice(s, e); area.value = v.slice(0, s) + v.slice(e); area.setSelectionRange(s, s); touchText(); }
      function paste() { const p = area.selectionStart; area.value = area.value.slice(0, p) + clip + area.value.slice(p); area.setSelectionRange(p + clip.length, p + clip.length); touchText(); }
      function find() { const f = el("input", "lx-find"); f.type = "text"; f.setAttribute("aria-label", "Search"); ask.hidden = false; ask.textContent = ""; ask.append(el("span", "", "Search: "), f); f.focus({ preventScroll: true }); f.addEventListener("keydown", (e) => { if (e.key !== "Enter" && e.key !== "Escape") { return; } e.preventDefault(); e.stopPropagation(); ask.hidden = true; area.focus({ preventScroll: true }); if (e.key === "Escape" || !f.value) { return; } const low = area.value.toLowerCase(), w = f.value.toLowerCase(); let i = low.indexOf(w, area.selectionEnd); if (i === -1) { i = low.indexOf(w); } if (i === -1) { say("[ \"" + f.value + "\" not found ]"); } else { area.setSelectionRange(i, i + w.length); } }); }
      function touchText() { if (!dirty) { dirty = true; title(); } say(""); }
      [["^O", "Save", () => save()], ["^X", "Exit", exit], ["^W", "Find", find], ["^K", "Cut line", cut], ["^U", "Paste", paste]].forEach((k) => { const b = button("cmd-key" + (k[0] === "^O" || k[0] === "^X" ? " lx-key-main" : ""), ""); b.append(el("b", "", k[0]), document.createTextNode(" " + k[1])); b.addEventListener("click", () => { k[2](); if (app === a && !asking && ask.hidden) { area.focus({ preventScroll: true }); } }); foot.appendChild(b); });
      area.addEventListener("input", touchText);
      cover.onkeydown = (e) => {
        if (app !== a) { return; } const k = e.key.toLowerCase();
        if (asking) { const hit = asking.find((x) => x[0].toLowerCase() === k || (x[0] === "Escape" && e.ctrlKey && k === "c")); if (hit && !(k === "enter" && e.target.tagName === "BUTTON" && hit[0] !== "Enter")) { e.preventDefault(); answer(hit); } return; }
        if (!e.ctrlKey || e.altKey) { if (e.key === "Tab" && e.target === area && !e.shiftKey) { e.preventDefault(); const p = area.selectionStart; area.value = area.value.slice(0, p) + "  " + area.value.slice(area.selectionEnd); area.setSelectionRange(p + 2, p + 2); touchText(); } return; }
        const act = { o: () => save(), s: () => write(), x: exit, w: find, f: find, k: cut, u: paste }[k]; if (act && !(k === "x" && area.selectionStart !== area.selectionEnd && false)) { e.preventDefault(); act(); }
      };
      title(); cover.append(head, area, status, ask, foot); setTimeout(() => { area.focus({ preventScroll: true }); const n = a.keep ? area.value.length : 0; area.setSelectionRange(n, n); kit.waitForSettle(() => { if (kit.PHONE.matches && app === a) { kit.reveal(win, false); } }); }, 0);
    }

    return {
      node: win, input: input, send: send, update: update, changed: changed, halt: halt,
      machine: function (next) { if (next) { stopTimer(); closeCover(); m = next; shownArr = null; askShown = null; input.value = ""; tabs = 0; hist = commands().length; update(); } return m; },
      type: (text) => { input.value = text; tabs = 0; input.focus({ preventScroll: true }); },
      focus: (quiet) => { const t = cover.hidden ? input : cover.querySelector("textarea, .lx-pager"); if (t) { t.focus(quiet ? { preventScroll: true } : undefined); } }
    };
  }

  /* ---------- 4. The script editor ---------- */

  // o: { id, machine() (the computer now), after (the file was saved), label }
  function makePad(o) {
    let path = null, dirty = false, loaded = "", timer = null;
    const pad = el("div", "cmd-pad lx-pad"), head = el("div", "cmd-pad-head"), title = el("h3", "cmd-pad-title"), wrap = el("div", "cmd-pad-wrap"), pre = el("pre", "cmd-pad-code"), area = el("textarea", "cmd-pad-area"), foot = el("div", "cmd-pad-foot"), saveBtn = button("quiz-button pdf-secondary cmd-pad-save", "Save"), status = el("p", "cmd-pad-status");
    pad.hidden = true; pre.setAttribute("aria-hidden", "true"); ["autocomplete", "autocapitalize", "autocorrect"].forEach((a) => area.setAttribute(a, "off")); area.setAttribute("spellcheck", "false"); area.setAttribute("wrap", "off"); status.setAttribute("role", "status");
    head.appendChild(title); wrap.append(pre, area); foot.append(saveBtn, status); pad.append(head, wrap, foot);
    const sync = () => { pre.scrollTop = area.scrollTop; pre.scrollLeft = area.scrollLeft; };
    function paint() { pre.innerHTML = colour(area.value) + "\n"; pad.style.setProperty("--cmd-lines", Math.max(6, Math.min(20, area.value.split("\n").length + 1))); sync(); }
    function show(t) { area.value = t; loaded = t; dirty = false; area.scrollTop = area.scrollLeft = 0; paint(); }
    function save() { clearTimeout(timer); if (!path || !dirty) { return true; } const m = o.machine(); if (!m.edit(path, area.value && !/\n$/.test(area.value) ? area.value + "\n" : area.value)) { status.textContent = "Permission denied. You may not save here."; return false; } dirty = false; loaded = area.value; return true; }
    function saveNow() { dirty = true; if (save()) { status.textContent = "Saved."; o.after(); } }
    area.addEventListener("scroll", sync);
    area.addEventListener("input", () => { dirty = true; status.textContent = ""; paint(); clearTimeout(timer); timer = setTimeout(() => { if (save()) { o.after(); } }, 800); });
    area.addEventListener("keydown", (e) => {
      if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === "s") { e.preventDefault(); saveNow(); return; }
      if (e.ctrlKey || e.metaKey || e.altKey) { return; }
      if (e.key === "Escape") { area.dataset.out = "1"; return; }
      if (e.key === "Tab" && !area.dataset.out && !e.shiftKey) { e.preventDefault(); area.setRangeText("  ", area.selectionStart, area.selectionEnd, "end"); area.dispatchEvent(new Event("input")); }
      if (e.key === "Enter") { const p = area.selectionStart, line = area.value.slice(area.value.lastIndexOf("\n", p - 1) + 1, p), ind = /^\s*/.exec(line)[0] + (/(\bthen|\bdo|\{|\belse)\s*$/.test(line) ? "  " : ""); if (ind) { e.preventDefault(); area.setRangeText("\n" + ind, p, area.selectionEnd, "end"); area.dispatchEvent(new Event("input")); } }
      delete area.dataset.out;
    });
    saveBtn.addEventListener("click", saveNow);
    return {
      node: pad, area: area, save: save, title: title,
      open: (file) => { const m = o.machine(); save(); path = m.full(file); title.textContent = (o.label || "Script") + ": " + m.base(path); area.setAttribute("aria-label", "Text of " + m.base(path)); status.textContent = ""; pad.hidden = false; show(m.read(path) || ""); },
      shut: () => { save(); path = null; pad.hidden = true; }, path: () => (pad.hidden ? null : path), drop: () => { clearTimeout(timer); dirty = false; path = null; },
      reload: () => { if (pad.hidden || dirty || !path) { return; } const t = o.machine().read(path); if (t !== null && t !== loaded && t !== loaded + "\n") { show(t); } }, repaint: paint
    };
  }

  // The yellow box (a mistake in plain words) and the red box (what a dangerous command does on a real computer)
  function makeHelp() {
    const box = el("div", "lx-help"), tip = el("div", "py-help pc-help"), tipText = el("p", "lc-help-text"), warn = el("div", "lx-warn"), warnText = el("p", "lc-help-text");
    tip.hidden = warn.hidden = true; tip.setAttribute("role", "status"); warn.setAttribute("role", "status"); tip.append(el("h3", "py-help-title", "Hint"), tipText); warn.append(el("h3", "lx-warn-title", "On a real computer"), warnText); box.append(warn, tip);
    return { node: box, show: (m) => { tip.hidden = !m.tip; warn.hidden = !m.warn; if (m.tip) { tipText.textContent = m.tip; } if (m.warn) { warnText.textContent = m.warn.replace(/^On a real computer, (\w)/, (a, c) => c.toUpperCase()); } }, open: () => !tip.hidden || !warn.hidden };
  }

  G.LinuxTerm = { colour: colour, makeWindow: makeWindow, makePad: makePad, makeHelp: makeHelp, kit: kit, el: el, button: button };
}(typeof window !== "undefined" ? window : globalThis));
