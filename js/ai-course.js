/* The Artificial Intelligence course (ai-course/ pages, built by generate.py from content/ai-course).
   The lesson player is js/py-course.js, the same as the other coding courses. This file gives it what is different for this
   course, as window.AiCourse. Load order: js/ai-topics.js, js/ai-run.js (Nibble, the practice AI), this file, js/py-course.js.
   The styles are in css/ai-course.css.

   Parts of this file:
   1. Colours for the code blocks in lessons (prompts stay plain, Python is coloured)
   2. The Copy button of the "Real AI" boxes
   3. Small helpers and Nibble's face
   4. The parts of a reply: text, lists, tables, mind maps, quizzes, flash cards, pictures, web pages, documents, tunes, code
   5. The chat window: chats list, messages, composer, prompt parts meter, side panel
   6. The labs: rules, train, next word, spot, sort, Python
   7. The editor: the window, "My answer", Submit, Start again, Undo, Full screen and the saved work

   Everything the learner types is shown with textContent. Nothing is sent anywhere. */
(function (G) {
  "use strict";

  /* ---------- 1. Colours ---------- */

  function esc(t) { return String(t).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;"); }
  var PY_RE = /(#.*$)|([rf]?"(?:\\.|[^"\\])*"?|[rf]?'(?:\\.|[^'\\])*'?)|\b(False|None|True|and|as|break|continue|def|elif|else|for|from|if|import|in|is|not|or|pass|return|while)\b|\b(\d+(?:\.\d+)?)\b|\b([A-Za-z_]\w*)(?=\()/g;
  function pyLine(line) {
    var out = "", last = 0, m, cls;
    PY_RE.lastIndex = 0;
    while ((m = PY_RE.exec(line)) !== null) {
      cls = m[1] ? "com" : m[2] ? "str" : m[3] ? "kw" : m[4] ? "num" : "fn";
      out += esc(line.slice(last, m.index)) + "<span class=\"ce-" + cls + "\">" + esc(m[0]) + "</span>";
      last = PY_RE.lastIndex;
    }
    return out + esc(line.slice(last));
  }
  // Only text that is clearly Python is coloured: a prompt such as "Explain bees for a child" is left alone
  function isPython(text) {
    return /^\s*(import \w+\s*$|from \w+ import|def \w+\(|(if|elif|while) .*:\s*$|for \w+ in .*:\s*$|else:\s*$|print\(|[A-Za-z_]\w*\s*=\s*(input\(|random\.|["'\[{\d]))/m.test(text);
  }
  function colour(text) {
    text = String(text);
    return isPython(text) ? text.split("\n").map(pyLine).join("\n") : esc(text);
  }

  if (typeof document === "undefined") {
    G.AiCourse = { colour: colour };
    if (typeof module !== "undefined" && module.exports) { module.exports = G.AiCourse; }
    return;
  }

  var SCRIPT_BASE = (function () {
    var s = document.currentScript && document.currentScript.src;
    return s ? s.replace(/[^\/]*$/, "") : "../js/";
  }());

  /* ---------- 2. Copy, and the Real AI boxes ---------- */

  function copyText(text) {
    function old() {
      var a = document.createElement("textarea"), had = document.activeElement, ok = false;
      a.value = text; a.setAttribute("readonly", ""); a.className = "visually-hidden";
      (document.fullscreenElement || document.body).appendChild(a);
      a.select();
      try { ok = document.execCommand("copy"); } catch (e) { ok = false; }
      a.remove();
      if (had && had.focus) { had.focus({ preventScroll: true }); }
      return ok;
    }
    if (navigator.clipboard && window.isSecureContext) { return navigator.clipboard.writeText(text).then(function () { return true; }, old); }
    return Promise.resolve(old());
  }
  // A button that says "Copied" for a moment. Both words take the same room (css .aic-swap), so nothing moves
  function swapLabel(button, normal, done) {
    button.textContent = "";
    var box = document.createElement("span"), a = document.createElement("span"), b = document.createElement("span");
    box.className = "aic-swap"; a.textContent = normal; b.textContent = done; b.className = "aic-swap-off";
    box.appendChild(a); box.appendChild(b); button.appendChild(box);
    var timer = null;
    function show(on) { a.classList.toggle("aic-swap-off", on); b.classList.toggle("aic-swap-off", !on); }
    return function (word) {
      b.textContent = word || done;
      show(true);
      clearTimeout(timer);
      timer = setTimeout(function () { show(false); }, 2000);
    };
  }

  var realSaid = new WeakMap(), realLive = null;
  function initReal() {
    document.querySelectorAll(".ai-real").forEach(function (box) {
      var pre = box.querySelector(".ai-real-prompt");
      if (!pre || box.querySelector("button")) { return; }
      var b = document.createElement("button");
      b.type = "button"; b.className = "quiz-button pdf-secondary ai-real-copy"; b.textContent = "Copy";
      pre.parentNode.insertBefore(b, pre.nextSibling);
    });
    realLive = document.createElement("p");
    realLive.className = "visually-hidden"; realLive.setAttribute("role", "status");
    document.body.appendChild(realLive);
  }
  document.addEventListener("click", function (e) {
    var b = e.target.closest ? e.target.closest("button[data-ai-copy], .ai-real button") : null;
    if (!b) { return; }
    var box = b.closest(".ai-real"), pre = box && box.querySelector(".ai-real-prompt");
    var text = b.getAttribute("data-ai-copy") || (pre ? pre.textContent : "");
    if (!text) { return; }
    var said = realSaid.get(b);
    if (!said) { said = swapLabel(b, b.textContent.trim() || "Copy", "Copied"); realSaid.set(b, said); }
    copyText(text).then(function (ok) {
      said(ok ? "Copied" : "Failed");
      if (realLive) { realLive.textContent = ok ? "Copied" : "Could not copy. Select the text and copy it."; }
    });
  });
  if (document.readyState === "loading") { document.addEventListener("DOMContentLoaded", initReal); } else { initReal(); }

  var Ai = G.AiRun;
  if (!Ai) { G.AiCourse = { colour: colour }; return; }

  /* ---------- 3. Helpers ---------- */

  var editorCount = 0, uid = 0;
  var TOUCH = window.matchMedia ? window.matchMedia("(hover: none) and (pointer: coarse)") : { matches: false };
  var REDUCED = window.matchMedia ? window.matchMedia("(prefers-reduced-motion: reduce)") : { matches: false };

  function el(tag, cls, text) {
    var n = document.createElement(tag);
    if (cls) { n.className = cls; }
    if (text !== undefined && text !== null) { n.textContent = text; }
    return n;
  }
  function button(cls, text, label) {
    var b = el("button", cls, text);
    b.type = "button";
    if (label) { b.setAttribute("aria-label", label); b.title = label; }
    return b;
  }
  function add(parent) {
    for (var i = 1; i < arguments.length; i++) { if (arguments[i]) { parent.appendChild(arguments[i]); } }
    return parent;
  }
  function svg(inner, cls, box) {
    var s = el("span", cls);
    s.innerHTML = "<svg viewBox=\"" + (box || "0 0 24 24") + "\" aria-hidden=\"true\" focusable=\"false\">" + inner + "</svg>";
    return s;
  }
  // Nibble: a small square chat bubble with two eyes
  function face(cls) {
    return svg("<path class=\"aic-face-body\" d=\"M8 2h16a6 6 0 0 1 6 6v13a6 6 0 0 1-6 6H14l-8 4v-4.5a6 6 0 0 1-4-5.5V8a6 6 0 0 1 6-6z\"/><rect class=\"aic-face-eye\" x=\"9\" y=\"10\" width=\"4.5\" height=\"9\" rx=\"2.25\"/><rect class=\"aic-face-eye\" x=\"18.5\" y=\"10\" width=\"4.5\" height=\"9\" rx=\"2.25\"/>", "aic-face " + (cls || ""), "0 0 32 32");
  }
  var ICON_SEND = "<path d=\"M12 20V5M5.5 11.5 12 5l6.5 6.5\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2.6\" stroke-linecap=\"round\" stroke-linejoin=\"round\"/>";
  var ICON_PLUS = "<path d=\"M12 5v14M5 12h14\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2.4\" stroke-linecap=\"round\"/>";

  // An SVG as a picture with alt text: its own ids and styles cannot clash with the page
  function svgImage(source, alt, cls) {
    var img = el("img", cls);
    img.alt = alt;
    img.src = "data:image/svg+xml;charset=utf-8," + encodeURIComponent(source);
    return img;
  }

  /* ---------- 4. The parts of a reply ---------- */

  function mindmapAlt(part) {
    return "Mind map about " + part.centre + ". " + (part.branches || []).map(function (b) { return b.t + ": " + (b.items || []).join(", "); }).join(". ") + ".";
  }

  function quizPart(part) {
    var box = el("div", "aic-quiz"), done = 0, right = 0, score = el("p", "aic-quiz-score");
    score.setAttribute("role", "status");
    (part.items || []).forEach(function (q, i) {
      var group = el("div", "aic-q"), why = el("p", "aic-q-why"), opts = el("div", "aic-q-options");
      group.setAttribute("role", "group");
      var title = el("p", "aic-q-title", (i + 1) + ". " + q.q);
      title.id = "aic-q" + (++uid);
      group.setAttribute("aria-labelledby", title.id);
      why.setAttribute("role", "status");
      var picked = false;
      var buttons = q.options.map(function (o, k) {
        var b = button("aic-option");
        add(b, el("span", "aic-option-mark"), el("span", "", o));
        b.addEventListener("click", function () {
          if (picked) { return; }
          picked = true; done++; if (k === q.answer) { right++; }
          buttons.forEach(function (x, j) {
            x.setAttribute("aria-disabled", "true");
            if (j === q.answer) { x.classList.add("is-right"); x.firstChild.textContent = "✓"; x.appendChild(el("span", "visually-hidden", " (right answer)")); }
          });
          if (k !== q.answer) { b.classList.add("is-wrong"); b.firstChild.textContent = "✗"; }
          why.textContent = (k === q.answer ? "Right. " : "Not quite. ") + (q.why || "");
          if (done === part.items.length) { score.textContent = "You got " + right + " of " + done + " right."; }
        });
        opts.appendChild(b);
        return b;
      });
      add(group, title, opts, why);
      box.appendChild(group);
    });
    box.appendChild(score);
    return box;
  }

  function cardsPart(part) {
    var box = el("div", "aic-cards");
    (part.items || []).forEach(function (c, i) {
      var b = button("aic-card"), front = el("span", "aic-card-face"), back = el("span", "aic-card-face aic-card-face--off");
      add(front, el("span", "aic-card-kind", "Card " + (i + 1) + " · tap to flip"), el("span", "aic-card-text", c.front));
      add(back, el("span", "aic-card-kind", "Back of card " + (i + 1)), el("span", "aic-card-text", c.back));
      b.setAttribute("aria-pressed", "false");
      b.addEventListener("click", function () {
        var on = b.getAttribute("aria-pressed") !== "true";
        b.setAttribute("aria-pressed", String(on));
        front.classList.toggle("aic-card-face--off", on);
        back.classList.toggle("aic-card-face--off", !on);
      });
      add(b, front, back);
      box.appendChild(b);
    });
    return box;
  }

  var audio = null, playing = null;
  function stopSound() {
    if (!playing) { return; }
    var p = playing; playing = null;
    clearTimeout(p.timer);
    p.oscs.forEach(function (o) { try { o.stop(); } catch (e) { /* already stopped */ } });
    p.done();
  }
  function playSound(part, done) {
    stopSound();
    var Ctx = window.AudioContext || window.webkitAudioContext;
    if (!Ctx) { done("This browser cannot play sound."); return; }
    audio = audio || new Ctx();
    if (audio.state === "suspended") { audio.resume(); }
    var at = audio.currentTime + 0.05, beat = 60 / (part.tempo || 100), oscs = [], loud = part.wave === "square" ? 0.06 : 0.16;
    part.notes.forEach(function (n) {
      var o = audio.createOscillator(), g = audio.createGain(), len = n.d * beat;
      o.type = part.wave || "sine";
      o.frequency.value = n.f;
      g.gain.setValueAtTime(0, at);
      g.gain.linearRampToValueAtTime(loud, at + 0.02);
      g.gain.linearRampToValueAtTime(0, at + len);
      o.connect(g); g.connect(audio.destination);
      o.start(at); o.stop(at + len);
      oscs.push(o);
      at += len;
    });
    playing = { oscs: oscs, done: done, timer: setTimeout(stopSound, (at - audio.currentTime) * 1000 + 100) };
  }
  function soundPart(part, ctx) {
    var box = el("div", "aic-sound"), play = button("aic-btn aic-btn--main", "▶ Play"), stop = button("aic-btn", "■ Stop"), label = el("span", "aic-sound-label", part.label || "Tune");
    var bars = el("span", "aic-sound-notes");
    bars.setAttribute("aria-hidden", "true");
    var pitches = part.notes.map(function (n) { return n.n; }), lo = Math.min.apply(null, pitches), hi = Math.max.apply(null, pitches);
    part.notes.slice(0, 48).forEach(function (n) {
      var b = el("i");
      b.style.height = Math.round(20 + 80 * (n.n - lo) / Math.max(1, hi - lo)) + "%";
      b.style.flexGrow = n.d;
      bars.appendChild(b);
    });
    stop.disabled = true;
    play.addEventListener("click", function () {
      ctx.act("play");
      playSound(part, function (problem) { stop.disabled = true; box.classList.remove("is-playing"); if (problem) { ctx.say(problem, true); } });
      if (playing) { stop.disabled = false; box.classList.add("is-playing"); }
    });
    stop.addEventListener("click", function () { stopSound(); play.focus({ preventScroll: true }); });
    add(box, label, bars, add(el("div", "aic-sound-buttons"), play, stop));
    return box;
  }

  function listNode(tag, items) {
    var list = el(tag, "aic-list");
    (items || []).forEach(function (t) { list.appendChild(el("li", "", t)); });
    return list;
  }
  function docBody(part) {
    var box = el("div", "aic-doc");
    box.appendChild(el("p", "aic-doc-title", part.title || "Document"));
    (part.blocks || []).forEach(function (b) {
      if (b.type === "list") { box.appendChild(listNode("ul", b.items)); } else { box.appendChild(el("p", b.type === "h" ? "aic-doc-h" : "", b.text)); }
    });
    return box;
  }
  var MADE = { image: "Picture", page: "Web page", doc: "Document" };
  function madeTitle(part) { return part.type === "image" ? "Picture" : part.title || MADE[part.type]; }
  // The made thing itself: in the side panel (wide) or under the message (narrow)
  function madeView(part) {
    if (part.type === "image") { return svgImage(Ai.draw(part.scene), part.alt || "A picture made by Nibble", "aic-picture"); }
    if (part.type === "doc") { return docBody(part); }
    var frame = el("iframe", "aic-frame");
    frame.setAttribute("sandbox", "");
    frame.setAttribute("title", "Web page made by Nibble: " + (part.title || ""));
    frame.srcdoc = part.html;
    return frame;
  }

  // ctx: { act(name), say(text, bad), openPanel(part, button) }
  function partNode(part, ctx) {
    var box, wrap, table;
    switch (part.type) {
      case "p": return el("p", "aic-p", part.text);
      case "list": return listNode("ul", part.items);
      case "steps": return listNode("ol", part.items);
      case "table":
        wrap = el("div", "aic-tablewrap"); table = el("table", "aic-table");
        wrap.tabIndex = 0; wrap.setAttribute("role", "region"); wrap.setAttribute("aria-label", "Table");
        var head = el("tr");
        part.head.forEach(function (h) { var th = el("th", "", h); th.scope = "col"; head.appendChild(th); });
        add(table, add(el("thead"), head));
        var body = el("tbody");
        part.rows.forEach(function (r) { var tr = el("tr"); r.forEach(function (c) { tr.appendChild(el("td", "", c)); }); body.appendChild(tr); });
        table.appendChild(body); wrap.appendChild(table);
        return wrap;
      case "mindmap":
        box = el("div", "aic-mindmap");
        var scroll = el("div", "aic-mindmap-scroll"), big = button("aic-btn aic-mindmap-zoom", "Make bigger");
        big.setAttribute("aria-pressed", "false");
        big.addEventListener("click", function () {
          var on = !box.classList.contains("is-big");
          box.classList.toggle("is-big", on);
          big.setAttribute("aria-pressed", String(on));
          if (on) {
            scroll.tabIndex = 0; scroll.setAttribute("role", "region"); scroll.setAttribute("aria-label", "Mind map, scrolls sideways");
            scroll.scrollLeft = (scroll.scrollWidth - scroll.clientWidth) / 2;
          } else { scroll.removeAttribute("tabindex"); scroll.removeAttribute("role"); scroll.removeAttribute("aria-label"); }
        });
        scroll.appendChild(svgImage(Ai.mindmapSvg(part), mindmapAlt(part), "aic-mindmap-img"));
        return add(box, scroll, big);
      case "quiz": return quizPart(part);
      case "cards": return cardsPart(part);
      case "sound": return soundPart(part, ctx);
      case "image": case "page": case "doc":
        box = el("div", "aic-made");
        var chip = button("aic-madecard");
        add(chip, el("span", "aic-madecard-kind", MADE[part.type]), el("span", "aic-madecard-title", madeTitle(part)), el("span", "aic-madecard-open", "Open"));
        chip.addEventListener("click", function () { ctx.openPanel(part, chip); });
        return add(box, chip, add(el("div", "aic-inline aic-inline--" + part.type), madeView(part)));
      case "code":
        box = el("div", "aic-code");
        var pre = el("pre"), code = el("code");
        pre.tabIndex = 0; pre.setAttribute("aria-label", "Code");
        code.innerHTML = colour(part.text);
        pre.appendChild(code);
        return add(box, el("span", "aic-code-lang", part.lang || "code"), pre);
    }
    return el("p", "aic-p", part.text || "");
  }

  // Shows a reply word by word (at most 1.5 seconds). Words are hidden, not left out, so nothing moves
  function reveal(node, done) {
    if (REDUCED.matches) { done(); return function () {}; }
    var walk = document.createTreeWalker(node, NodeFilter.SHOW_TEXT), texts = [], t, words = [], blocks = [];
    while ((t = walk.nextNode())) { if (t.parentNode.closest(".aic-p, .aic-reply > .aic-list, .aic-reply > .aic-tablewrap")) { texts.push(t); } }
    texts.forEach(function (text) {
      var frag = document.createDocumentFragment();
      String(text.nodeValue).split(/(\s+)/).forEach(function (w) {
        if (!w) { return; }
        if (/^\s+$/.test(w)) { frag.appendChild(document.createTextNode(w)); return; }
        var s = el("span", "aic-word aic-word--off", w);
        words.push(s); frag.appendChild(s);
      });
      text.parentNode.replaceChild(frag, text);
    });
    node.querySelectorAll(".aic-quiz, .aic-cards, .aic-mindmap, .aic-sound, .aic-made, .aic-code").forEach(function (b) { blocks.push(b); b.classList.add("aic-later"); });
    var total = Math.min(1500, Math.max(250, words.length * 40)), start = null, at = 0, raf = 0, over = false, backup = 0;
    function finish() {
      if (over) { return; }
      over = true;
      cancelAnimationFrame(raf); clearTimeout(backup);
      words.forEach(function (w) { w.classList.remove("aic-word--off"); });
      blocks.forEach(function (b) { b.classList.remove("aic-later"); });
      done();
    }
    function step(now) {
      if (start === null) { start = now; }
      var upto = Math.ceil(words.length * Math.min(1, (now - start) / total));
      for (; at < upto; at++) { words[at].classList.remove("aic-word--off"); }
      if (now - start >= total) { finish(); } else { raf = requestAnimationFrame(step); }
    }
    raf = requestAnimationFrame(step);
    backup = setTimeout(finish, total + 200);   // a tab in the background does not run frames
    return finish;
  }

  /* ---------- 5. The chat window ---------- */

  var PART_NAMES = { task: "Task", topic: "Topic", audience: "Audience", format: "Format", length: "Length", tone: "Tone", context: "Context", example: "Example", limits: "Limits" };

  // o: { kit, m() (the machine now), ai, chips, side (chats list and panel), slider, act(name, data, quiet), changed(), say(text, bad) }
  function makeChat(o) {
    var kit = o.kit, ai = o.ai, rulesMode = ai.mode === "rules", id = ++uid;
    var root = el("div", "aic-chat" + (o.side ? " aic-chat--app" : ""));
    var side = el("nav", "aic-side"), main = el("div", "aic-main"), panel = el("section", "aic-panel");
    var scroll = el("div", "aic-scroll"), empty = el("div", "aic-empty"), log = el("div", "aic-log"), live = el("p", "visually-hidden");
    var past = el("div", "aic-past"), back = button("aic-btn", "Back to this chat");
    add(past, el("span", "", "An earlier chat (read only)"), back);
    past.hidden = true;
    var shown = [], viewing = null, finishing = null, nudge = false, panelPart = null, opener = null;

    scroll.tabIndex = 0;
    scroll.setAttribute("role", "region");
    scroll.setAttribute("aria-label", "Messages");
    live.setAttribute("aria-live", "polite");
    add(empty, face("aic-face--big"), el("p", "aic-hello", rulesMode ? "Test your rule bot" : "What can I help you with?"),
      el("p", "aic-hello-sub", rulesMode ? "Send it a message and see which rule answers." : "I am Nibble, a practice AI. I only know a few topics."));
    add(scroll, empty, log);

    /* --- composer --- */
    var form = el("form", "aic-form"), chipBox = el("div", "aic-chips"), box = el("div", "aic-box"), label = el("label", "visually-hidden", rulesMode ? "Message to your bot" : "Message to Nibble");
    var input = el("textarea", "aic-input"), send = button("aic-send py-run", "", "Send");
    send.type = "submit";
    send.appendChild(svg(ICON_SEND, "aic-icon"));
    input.id = "aic-input-" + id; label.htmlFor = input.id; input.rows = 1;
    input.placeholder = rulesMode ? "Message your bot" : "Message Nibble";
    input.setAttribute("enterkeyhint", "send");
    add(box, label, input, send);

    (o.chips || []).forEach(function (line) {
      var c = button("aic-chip", line);
      c.addEventListener("click", function () { pick(line); });
      chipBox.appendChild(c);
    });
    var hasChips = chipBox.childNodes.length > 0;
    if (hasChips) { chipBox.setAttribute("role", "group"); chipBox.setAttribute("aria-label", "Example messages. Tap one to type it"); }

    var meter = null, lights = {};
    if (ai.meter) {
      meter = el("div", "aic-meter");
      var head = el("p", "aic-meter-head", "Prompt parts");
      head.appendChild(el("span", "aic-meter-note", " (practice tool: real chat apps do not have this)"));
      var list = el("ul", "aic-meter-list");
      (Array.isArray(ai.meter) ? ai.meter : Object.keys(PART_NAMES)).forEach(function (k) {
        var li = el("li", "aic-light"), tick = el("span", "aic-light-tick"), state = el("span", "visually-hidden", ": missing");
        tick.setAttribute("aria-hidden", "true");
        add(li, tick, el("span", "", PART_NAMES[k] || k), state);
        lights[k] = { li: li, state: state };
        list.appendChild(li);
      });
      add(meter, head, list);
    }
    function light() {
      if (!meter) { return; }
      var parts = input.value.trim() ? Ai.analyse(input.value).parts : {};
      Object.keys(lights).forEach(function (k) {
        lights[k].li.classList.toggle("is-on", !!parts[k]);
        lights[k].state.textContent = parts[k] ? ": in your message" : ": missing";
      });
    }

    var temp = null, tempOut = null, tempRow = null;
    if (o.slider) {
      temp = el("input", "aic-range");
      temp.type = "range"; temp.min = "0"; temp.max = "2"; temp.step = "0.1"; temp.id = "aic-temp-" + id;
      tempOut = el("output", "aic-temp-out");
      var tl = el("label", "aic-temp-label", "Temperature");
      tl.htmlFor = temp.id;
      temp.addEventListener("input", function () { tempOut.textContent = Number(temp.value).toFixed(1); });
      temp.addEventListener("change", function () { o.act("temp", { value: Number(temp.value) }); });
      tempRow = add(el("div", "aic-temp"), tl, temp, tempOut);
    }
    add(form, hasChips ? chipBox : null, meter, tempRow, box, el("p", "aic-foot", "Practice AI. Nothing you type is sent anywhere."));

    /* --- chats list --- */
    var sideList = el("ul", "aic-side-list");
    function newButton(cls) {
      var b = button(cls);
      add(b, svg(ICON_PLUS, "aic-icon"), el("span", "", "New chat"));
      b.addEventListener("click", function () {
        viewing = null;
        if (o.m().log.length) { closePanel(); o.act("reset"); } else { update(); }
        input.focus({ preventScroll: true });
      });
      return b;
    }
    if (o.side) {
      side.setAttribute("aria-label", "Chats");
      add(side, newButton("aic-new"), el("p", "aic-side-title", "Chats"), sideList);
      add(main, add(el("div", "aic-bar"), newButton("aic-new aic-new--bar")));
    }
    add(main, past, scroll, form, live);

    // The chats before each "New chat" are still in the saved work: replaying up to that point gives them back
    function chatList() {
      var data = JSON.parse(o.m().save())["in"], out = [], title = "";
      data.forEach(function (x, i) {
        if (x[0] === "s" && !title) { title = x[1]; }
        if (x[0] === "a" && x[1] === "reset") { if (title) { out.push({ title: title, upto: i }); } title = ""; }
      });
      return { old: out, now: title };
    }
    function oldLog(upto) {
      var m = Ai.machine(ai), data = JSON.parse(o.m().save());
      data["in"] = data["in"].slice(0, upto);
      m.load(JSON.stringify(data));
      return m.log;
    }
    function drawList() {
      if (!o.side) { return; }
      var c = chatList();
      sideList.textContent = "";
      function item(title, current, go) {
        var b = button("aic-side-item", title);
        if (current) { b.setAttribute("aria-current", "true"); }
        b.addEventListener("click", function () { go(); var now = sideList.querySelector("[aria-current]"); if (now) { now.focus({ preventScroll: true }); } });
        sideList.appendChild(add(el("li"), b));
      }
      item(c.now || "New chat", viewing === null, function () { viewing = null; update(); });
      c.old.slice().reverse().forEach(function (x) { item(x.title, viewing === x.upto, function () { viewing = x.upto; update(); }); });
    }
    back.addEventListener("click", function () { viewing = null; update(); input.focus({ preventScroll: true }); });

    /* --- side panel --- */
    var panelHead = el("div", "aic-panel-head"), panelTitle = el("h3", "aic-panel-title"), panelClose = button("aic-x", "✕", "Close panel"), panelBody = el("div", "aic-panel-body");
    add(panelHead, panelTitle, panelClose);
    add(panel, panelHead, panelBody);
    panel.hidden = true;
    function showPanel(part) {
      if (panelPart !== part) {
        panelPart = part;
        panelTitle.textContent = madeTitle(part);
        panel.setAttribute("aria-label", "Made by Nibble: " + madeTitle(part));
        panelBody.textContent = "";
        panelBody.appendChild(madeView(part));
      }
      panel.hidden = false;
      root.classList.add("has-panel");
    }
    function closePanel() { panel.hidden = true; panelPart = null; root.classList.remove("has-panel"); }
    panelClose.addEventListener("click", function () {
      closePanel();
      if (opener && opener.isConnected) { opener.focus({ preventScroll: true }); } else { input.focus({ preventScroll: true }); }
    });
    panel.addEventListener("keydown", function (e) { if (e.key === "Escape") { e.preventDefault(); e.stopPropagation(); panelClose.click(); } });

    var ctx = {
      act: function (name) { o.act(name, {}, true); },
      say: o.say,
      openPanel: function (part, from) { opener = from; showPanel(part); panelClose.focus({ preventScroll: true }); }
    };

    /* --- messages --- */
    function messageNode(msg) {
      var item = el("div", "aic-msg aic-msg--" + msg.who);
      if (msg.who === "you") { add(item, el("span", "visually-hidden", "You said: "), el("div", "aic-bubble", msg.text)); return item; }
      var body = el("div", "aic-reply"), tools = el("div", "aic-tools");
      if (rulesMode) {
        var rule = /^rule:(\d+)$/.exec(msg.picked || "");
        body.appendChild(el("p", "aic-why", rule ? "Rule " + (Number(rule[1]) + 1) + " matched" : "No rule matched: ELSE reply"));
      }
      (msg.parts || []).forEach(function (p) { body.appendChild(partNode(p, ctx)); });
      var copy = button("aic-tool"), said = swapLabel(copy, "Copy", "Copied");
      copy.addEventListener("click", function () {
        copyText(msg.text).then(function (ok) { said(ok ? "Copied" : "Failed"); ctx.act("copy"); });
      });
      var again = null;
      if (!rulesMode) {
        again = button("aic-tool aic-again", "Try again");
        again.addEventListener("click", function () {
          closePanel(); o.act("again");
          var b = log.querySelector(".aic-msg:last-child .aic-again");
          if (b) { b.focus({ preventScroll: true }); }
        });
      }
      add(tools, copy, again);
      add(item, face("aic-face--small"), el("span", "visually-hidden", "Nibble said: "), add(el("div", "aic-answer"), body, tools));
      return item;
    }

    // A long reply is read from the top, with the learner's message still in view
    function toEnd() {
      var mine = log.querySelector(".aic-msg--you:nth-last-child(2)"), end = scroll.scrollHeight - scroll.clientHeight;
      if (!mine) { scroll.scrollTop = end; return; }
      var top = mine.getBoundingClientRect().top - scroll.getBoundingClientRect().top + scroll.scrollTop - 10;
      scroll.scrollTop = Math.min(end, Math.max(0, top));
    }

    function update(animate) {
      if (finishing) { finishing(); }
      var m = o.m(), msgs = viewing === null ? m.log : oldLog(viewing), i = 0, fresh = null;
      while (i < shown.length && i < msgs.length && shown[i].msg === msgs[i]) { i++; }
      var changed = i < shown.length || i < msgs.length;
      while (shown.length > i) { shown.pop().node.remove(); }
      for (; i < msgs.length; i++) {
        var node = messageNode(msgs[i]);
        log.appendChild(node);
        shown.push({ msg: msgs[i], node: node });
        if (msgs[i].who === "ai") { fresh = { msg: msgs[i], node: node }; }
      }
      shown.forEach(function (s, k) {
        var a = s.node.querySelector(".aic-again");
        if (a) { a.hidden = viewing !== null || k !== shown.length - 1; }
      });
      empty.hidden = msgs.length > 0;
      root.classList.toggle("has-msgs", msgs.length > 0);
      past.hidden = viewing === null;
      form.hidden = viewing !== null;
      if (temp) { temp.value = String(m.temp); tempOut.textContent = Number(m.temp).toFixed(1); }
      drawList();
      if (changed) {
        // the panel follows the newest reply that made something
        var last = msgs[msgs.length - 1], made = last && last.who === "ai" ? (last.parts || []).filter(function (p) { return MADE[p.type]; })[0] : null;
        if (made) { showPanel(made); }
        else if (!msgs.length || panelPart && !msgs.some(function (x) { return (x.parts || []).indexOf(panelPart) !== -1; })) { closePanel(); }
        stopSound();
      }
      if (animate && fresh) {
        live.textContent = "";
        finishing = reveal(fresh.node.querySelector(".aic-reply"), function () {
          finishing = null;
          live.textContent = "Nibble: " + fresh.msg.text;
          if (nudge) { nudge = false; toContinue(); }
        });
        if (REDUCED.matches) { finishing = null; }
      }
      if (changed) { toEnd(); }
    }

    function type(text) {
      input.value = text; grow(); light();
      input.focus({ preventScroll: true });
      input.setSelectionRange(text.length, text.length);
      keepRow();
    }
    // A tapped example: on a phone or tablet the text goes into the box and the keyboard closes (Send is one tap away)
    function pick(line) {
      if (!TOUCH.matches && !kit.PHONE.matches) { type(line); return; }
      input.value = line; grow(); light();
      input.blur();
    }
    function grow() {
      input.style.height = "";
      if (input.value && input.scrollHeight > input.clientHeight) { input.style.height = Math.min(input.scrollHeight, 132) + "px"; }
    }
    function submit() {
      if (!input.value.trim()) { input.focus({ preventScroll: true }); return; }
      viewing = null;
      var text = input.value;
      input.value = ""; grow(); light();
      nudge = !o.isTask;   // a practice window on a learn screen: move on to Continue once the reply is in
      o.m().send(text);
      var typing = kit.keyboardOpen();
      update(true);
      o.changed();
      toTop(typing);
    }
    // Learn screens: a moment after the reply, glide down until Continue shows, but never past the learner's message.
    // Nothing moves if the learner scrolls, taps or types first.
    function toContinue() {
      var events = ["wheel", "touchstart", "keydown", "mousedown"];
      var t = setTimeout(go, 2000);
      function off() { events.forEach(function (n) { window.removeEventListener(n, stop); }); }
      function stop() { clearTimeout(t); off(); }
      events.forEach(function (n) { window.addEventListener(n, stop, { passive: true }); });
      function go() {
        off();
        var btn = document.querySelector(".pc-continue"), head = document.querySelector(".site-header");
        var mine = log.querySelector(".aic-msg--you:nth-last-child(2)") || log;
        if (!btn || btn.disabled || !btn.getClientRects().length || !root.getClientRects().length || root.closest(".hc-full")) { return; }
        var view = window.visualViewport ? window.visualViewport.height : window.innerHeight;
        var move = Math.min(btn.getBoundingClientRect().bottom - view + 16, mine.getBoundingClientRect().top - (head ? head.offsetHeight : 0) - 12);
        if (move > 0) { window.scrollBy({ top: move, behavior: REDUCED.matches ? "auto" : "smooth" }); }
      }
    }
    // After Send: on a phone or tablet the keyboard closes, then the page glides so the top of the chat window is under the header
    function toTop(typing) {
      if (!TOUCH.matches && !kit.PHONE.matches) { return; }
      input.blur();
      if (root.closest(".hc-full")) { return; }
      var go = function () {
        var win = root.closest(".aic-win") || root, head = document.querySelector(".site-header");
        toEnd();
        var y = window.scrollY + win.getBoundingClientRect().top - (head ? head.offsetHeight : 0) - 12;   // the whole header: it slides back in when the page moves up
        window.scrollTo({ top: Math.max(0, y), behavior: REDUCED.matches ? "auto" : "smooth" });
      };
      if (typing) { kit.waitForSettle(go); } else { setTimeout(go, 30); }
    }
    form.addEventListener("submit", function (e) { e.preventDefault(); submit(); });
    // Buttons beside the box must not take the focus, or the phone keyboard closes
    form.addEventListener("mousedown", function (e) { if (e.target.closest("button") && document.activeElement === input) { e.preventDefault(); } });
    input.addEventListener("input", function () { grow(); light(); });
    input.addEventListener("keydown", function (e) {
      if (e.key === "Enter" && !e.shiftKey && !e.isComposing) { e.preventDefault(); if (!e.repeat) { submit(); } }
    });

    /* --- phones: the prompt row stays above the keyboard --- */
    function keepRow() {
      if (!kit.PHONE.matches || document.activeElement !== input || !kit.keyboardOpen()) { return; }
      toEnd();
      var y = kit.scrollFor(box.getBoundingClientRect());
      if (y !== null) { window.scrollTo({ top: y, behavior: "auto" }); }
    }
    input.addEventListener("focus", function () { kit.waitForSettle(keepRow); });

    if (o.side) { add(root, side, main, panel); } else { add(root, main); }
    light();

    return {
      node: root, input: input, update: update, type: type,
      reset: function () { viewing = null; shown.length = 0; log.textContent = ""; input.value = ""; grow(); light(); closePanel(); stopSound(); update(); }
    };
  }

  /* ---------- 6. The labs ---------- */

  // Draws a part of a lab again and keeps the keyboard focus on the same control (data-k)
  function redraw(box, draw) {
    var a = document.activeElement, key = a && box.contains(a) ? a.getAttribute("data-k") : null, top = box.scrollTop;
    box.textContent = "";
    draw();
    box.scrollTop = top;
    if (key !== null) {
      var next = box.querySelector("[data-k=\"" + key.replace(/["\\]/g, "\\$&") + "\"]");
      if (next) { next.focus({ preventScroll: true }); }
    }
  }
  function keyed(node, k) { node.setAttribute("data-k", k); return node; }
  function labBox(title, hint) {
    var box = el("div", "aic-lab");
    var head = el("div", "aic-lab-head");
    add(head, el("h3", "aic-lab-title", title), hint ? el("p", "aic-lab-hint", hint) : null);
    box.appendChild(head);
    return box;
  }
  function field(labelText, cls, max) {
    var wrap = el("label", "aic-field " + (cls || "")), input = el("input", "aic-text");
    input.type = "text"; input.maxLength = max;
    input.setAttribute("autocomplete", "off");
    add(wrap, el("span", "", labelText), input);
    return { node: wrap, input: input };
  }
  // A row of choice buttons: one can be on. Tapping it again takes the choice away
  function choices(names, chosen, groupLabel, key, pick) {
    var row = el("div", "aic-choices");
    row.setAttribute("role", "group");
    row.setAttribute("aria-label", groupLabel);
    names.forEach(function (name) {
      var b = keyed(button("aic-choice"), key + ":" + name);
      add(b, el("span", "aic-choice-tick"), el("span", "", name));
      b.firstChild.setAttribute("aria-hidden", "true");
      b.setAttribute("aria-pressed", String(chosen === name));
      b.addEventListener("click", function () { pick(chosen === name ? "" : name); });
      row.appendChild(b);
    });
    return row;
  }
  function track(pct) {
    var t = el("span", "aic-track"), fill = el("i");
    fill.style.width = pct + "%";
    t.setAttribute("aria-hidden", "true");
    t.appendChild(fill);
    return t;
  }
  function meterBar(name, pct) {
    return add(el("div", "aic-score"), el("span", "aic-score-name", name), track(pct), el("span", "aic-score-pct", pct + "%"));
  }

  function rulesLab(o) {
    var box = labBox("Your rules", "The bot checks the rules from the top. The first rule that fits answers.");
    var list = el("ol", "aic-rules");
    var when = field("IF the message has", "aic-field--when", 100), say = field("THEN say", "aic-field--say", 300);
    var addBtn = button("aic-btn aic-btn--main", "Add rule");
    var form = el("form", "aic-rule-form");
    addBtn.type = "submit";
    when.input.placeholder = "open, hours";
    say.input.placeholder = "We open at 9.";
    add(form, when.node, say.node, addBtn);
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var res = o.act("addRule", { when: when.input.value, say: say.input.value });
      if (res.ok) { when.input.value = ""; say.input.value = ""; when.input.focus({ preventScroll: true }); }
    });
    var other = field("ELSE say (when no rule fits)", "aic-field--say", 300), saveElse = button("aic-btn", "Save");
    var elseForm = el("form", "aic-rule-form aic-rule-form--else");
    saveElse.type = "submit";
    add(elseForm, other.node, saveElse);
    function setElse() { if (other.input.value.trim() !== o.m().elseSay) { o.act("setElse", { say: other.input.value }); } }
    elseForm.addEventListener("submit", function (e) { e.preventDefault(); setElse(); });
    other.input.addEventListener("change", function () { if (other.input.value.trim()) { setElse(); } });
    add(box, list, form, elseForm);
    return {
      node: box,
      update: function () {
        var m = o.m();
        redraw(list, function () {
          m.rules.forEach(function (r, i) {
            var li = el("li", "aic-rule"), text = el("p", "aic-rule-text"), del = keyed(button("aic-x", "✕", "Delete rule " + (i + 1)), "del" + i);
            add(text, el("b", "", "IF "), document.createTextNode("the message has "), el("span", "aic-rule-word", r.when), el("br"), el("b", "", "THEN "), document.createTextNode("say "), el("span", "aic-rule-word", r.say));
            del.addEventListener("click", function () { o.act("delRule", { i: i }); when.input.focus({ preventScroll: true }); });
            add(li, el("span", "aic-rule-no", String(i + 1)), text, del);
            list.appendChild(li);
          });
          if (!m.rules.length) { list.appendChild(el("li", "aic-none", "No rules yet. Add your first rule below.")); }
        });
        if (document.activeElement !== other.input) { other.input.value = m.elseSay; }
      },
      focus: function (quiet) { when.input.focus({ preventScroll: !!quiet }); },
      clear: function () { when.input.value = ""; say.input.value = ""; }
    };
  }

  function trainLab(o) {
    var box = labBox("Train a sorter", "1. Give each example a label. 2. Press Train. 3. Test it on new examples.");
    var grid = el("div", "aic-items"), bar = el("div", "aic-lab-buttons"), result = el("div", "aic-result-box");
    var train = button("aic-btn aic-btn--main py-run", "Train"), test = button("aic-btn", "Test"), state = el("span", "aic-lab-state");
    train.addEventListener("click", function () { o.act("train"); });
    test.addEventListener("click", function () { if (o.act("test").ok) { o.show(result); } });
    add(bar, train, test, state);
    add(box, grid, bar, result);
    return {
      node: box,
      update: function () {
        var m = o.m(), labels = m.ai.labels || [], names = m.ai.features || [];
        redraw(grid, function () {
          m.items.forEach(function (it) {
            var card = el("div", "aic-item" + (it.label ? " is-tagged" : "")), name = it.text || it.pic || String(it.id);
            card.appendChild(el("p", "aic-item-name", name));
            if (names.length) {
              card.appendChild(el("p", "aic-item-facts", (it.features || it.f || []).map(function (v, k) { return names[k] ? names[k] + " " + Math.round(v * 10) + "/10" : ""; }).filter(Boolean).join(" · ")));
            }
            card.appendChild(choices(labels, it.label, "Label for " + name, "tag" + it.id, function (l) { o.act("tag", { id: it.id, label: l }); }));
            grid.appendChild(card);
          });
        });
        var tagged = m.items.filter(function (x) { return x.label; }).length;
        state.textContent = tagged + " of " + m.items.length + " labelled · " + (m.trained ? "trained" : "not trained");
        result.textContent = "";
        var r = m.result;
        result.hidden = !r;
        if (!r) { return; }
        result.appendChild(el("p", "aic-result-head", "Test: " + r.right + " of " + r.total + " right"));
        result.appendChild(meterBar("All", r.pct));
        Object.keys(r.groups || {}).forEach(function (g) { result.appendChild(meterBar(g, r.groups[g])); });
        var list = el("ul", "aic-rows");
        r.rows.forEach(function (row) {
          var li = el("li", row.ok ? "is-right" : "is-wrong"), mark = el("span", "aic-row-mark", row.ok ? "✓" : "✗");
          mark.setAttribute("aria-hidden", "true");
          add(li, mark, el("span", "", (row.text || String(row.id)) + (row.group ? " (" + row.group + ")" : "") + ": " + (row.ok ? "right, " + row.got : "wrong. It said " + row.got + ", it is " + row.want)));
          list.appendChild(li);
        });
        result.appendChild(list);
      },
      focus: function (quiet) { var b = grid.querySelector("button"); if (b) { b.focus({ preventScroll: !!quiet }); } }
    };
  }

  function nextLab(o) {
    var box = labBox("Next-word maker", "It learned which words follow which in one short text.");
    var line = el("p", "aic-line"), lineWrap = el("div", "aic-linebox");
    var bars = el("div", "aic-bars"), temp = el("input", "aic-range"), out = el("output", "aic-temp-out"), id = ++uid;
    var buttons = el("div", "aic-lab-buttons");
    var step = button("aic-btn aic-btn--main py-run", "Add next word"), write = button("aic-btn", "Write 10 words"), reset = button("aic-btn", "Clear sentence");
    lineWrap.tabIndex = 0; lineWrap.setAttribute("role", "region"); lineWrap.setAttribute("aria-label", "The new sentence");
    lineWrap.appendChild(line);
    temp.type = "range"; temp.min = "0"; temp.max = "2"; temp.step = "0.1"; temp.id = "aic-temp-" + id;
    var label = el("label", "aic-temp-label", "Temperature");
    label.htmlFor = temp.id;
    var ends = el("p", "aic-temp-ends");
    ends.setAttribute("aria-hidden", "true");
    add(ends, el("span", "", "0: safe, the same"), el("span", "", "2: surprising"));
    step.addEventListener("click", function () { o.act("step"); });
    write.addEventListener("click", function () { o.act("write", { n: 10 }); });
    reset.addEventListener("click", function () { o.act("reset"); });
    add(buttons, step, write, reset);
    var data = el("details", "aic-data");
    add(data, el("summary", "", "The text it learned from"), el("p", "", String(o.ai.text || "")));
    function drawBars() {
      var m = o.m();
      redraw(bars, function () {
        var opts = m.options();
        opts.slice(0, 6).forEach(function (x, i) {
          var pct = Math.round(x.p * 100), b = keyed(button("aic-bar-row"), "w" + i);
          add(b, el("span", "aic-bar-word", x.word), track(x.p * 100), el("span", "aic-score-pct", pct + "%"));
          b.setAttribute("aria-label", "Add the word " + x.word + ", chance " + pct + "%");
          b.addEventListener("click", function () { o.act("pick", { word: x.word }); });
          bars.appendChild(b);
        });
        bars.appendChild(el("p", "aic-bars-more", opts.length > 6 ? "Not shown: " + (opts.length - 6) + " less likely words." : "Tap a word to add it yourself."));
      });
    }
    // the bars follow the slider while it moves; the change is recorded when it stops
    temp.addEventListener("input", function () { var m = o.m(), was = m.temp; out.textContent = Number(temp.value).toFixed(1); m.temp = Number(temp.value); drawBars(); m.temp = was; });
    temp.addEventListener("change", function () { o.act("temp", { value: Number(temp.value) }); });
    add(box, lineWrap, el("p", "aic-sub", "Chance of each next word"), bars, add(el("div", "aic-temp"), label, temp, out), ends, buttons, data);
    return {
      node: box,
      update: function () {
        var m = o.m();
        line.textContent = m.line();
        var caret = el("span", "aic-caret");
        caret.setAttribute("aria-hidden", "true");
        line.appendChild(caret);
        lineWrap.scrollTop = lineWrap.scrollHeight;
        temp.value = String(m.temp);
        out.textContent = Number(m.temp).toFixed(1);
        drawBars();
      },
      focus: function (quiet) { step.focus({ preventScroll: !!quiet }); }
    };
  }

  function spotLab(o) {
    var box = labBox(o.ai.title || "Check the reply", o.ai.hint || "Tap each sentence that has a problem. Tap it again to take the flag off.");
    var ask = o.ai.prompt ? add(el("div", "aic-msg aic-msg--you"), el("div", "aic-bubble", o.ai.prompt)) : null;
    var reply = el("div", "aic-msg aic-msg--ai"), list = el("ul", "aic-sentences"), count = el("p", "aic-lab-state");
    add(reply, face("aic-face--small"), add(el("div", "aic-answer"), list));
    add(box, ask, reply, count);
    var revealed = false;
    function update() {
      var m = o.m();
      redraw(list, function () {
        m.sentences.forEach(function (s, i) {
          var on = m.flags.indexOf(i) !== -1, b = keyed(button("aic-sentence"), "s" + i), flag = el("span", "aic-flag", "⚑");
          flag.setAttribute("aria-hidden", "true");
          add(b, flag, el("span", "", s.text));
          b.setAttribute("aria-pressed", String(on));
          b.addEventListener("click", function () { o.act(on ? "unflag" : "flag", { i: i }); });
          var li = add(el("li"), b);
          // Try it says why at once; a task only after it is passed
          if (s.why && (revealed || !o.isTask && on)) { li.appendChild(el("p", "aic-sentence-why", s.why)); }
          list.appendChild(li);
        });
      });
      count.textContent = "Flagged: " + m.flags.length + " of " + m.sentences.length + " sentences";
    }
    return {
      node: box, update: update,
      reveal: function (on) { revealed = on; update(); },
      focus: function (quiet) { var b = list.querySelector("button"); if (b) { b.focus({ preventScroll: !!quiet }); } }
    };
  }

  function sortLab(o) {
    var box = labBox(o.ai.title || "Sort the cards", "Choose a box for each card.");
    var grid = el("div", "aic-items"), count = el("p", "aic-lab-state");
    add(box, grid, count);
    return {
      node: box,
      update: function () {
        var m = o.m(), cards = m.ai.cards || [], boxes = m.ai.boxes || [];
        redraw(grid, function () {
          cards.forEach(function (c, k) {
            var id = c.id === undefined ? k : c.id, chosen = m.placed[id] || "", card = el("div", "aic-item" + (chosen ? " is-tagged" : ""));
            card.appendChild(el("p", "aic-item-name", c.text));
            card.appendChild(choices(boxes, chosen, "Box for " + c.text, "put" + id, function (b) { o.act("put", { card: id, box: b }); }));
            grid.appendChild(card);
          });
        });
        count.textContent = "In the boxes: " + boxes.map(function (b) { return b + " " + Object.keys(m.placed).filter(function (k) { return m.placed[k] === b; }).length; }).join(" · ");
      },
      focus: function (quiet) { var b = grid.querySelector("button"); if (b) { b.focus({ preventScroll: !!quiet }); } }
    };
  }

  /* --- Python, run in the page by Skulpt --- */
  var skulpt = null;
  function loadSkulpt() {
    if (skulpt) { return skulpt; }
    function script(name) {
      return new Promise(function (ok, no) {
        var s = document.createElement("script");
        s.src = SCRIPT_BASE + "vendor/" + name;
        s.onload = ok;
        s.onerror = function () { s.remove(); no(new Error("load")); };
        document.head.appendChild(s);
      });
    }
    skulpt = (window.Sk && window.Sk.builtinFiles ? Promise.resolve() : script("skulpt.min.js").then(function () { return script("skulpt-stdlib.js"); }))
      .catch(function (e) { skulpt = null; throw e; });
    return skulpt;
  }

  function pythonLab(o) {
    var box = labBox("Python", "Change the code, then press Run.");
    var id = ++uid, area = el("textarea", "aic-py-area"), label = el("label", "visually-hidden", "Your Python code");
    var buttons = el("div", "aic-lab-buttons"), run = button("aic-btn aic-btn--main py-run", "▶ Run"), indent = button("aic-btn", "Indent", "Indent: add four spaces");
    var out = el("pre", "aic-py-out"), outLabel = el("p", "aic-sub", "Output");
    var running = false, stale = 0, escaped = false;
    area.id = "aic-py-" + id; label.htmlFor = area.id;
    ["autocomplete", "autocapitalize", "autocorrect"].forEach(function (a) { area.setAttribute(a, "off"); });
    area.setAttribute("spellcheck", "false");
    area.setAttribute("wrap", "off");
    out.tabIndex = 0; out.setAttribute("role", "log"); out.setAttribute("aria-label", "Output of your program");
    function size() { area.rows = Math.max(6, Math.min(18, area.value.split("\n").length + 1)); }
    function insert(text) {
      var a = area.selectionStart, b = area.selectionEnd;
      area.value = area.value.slice(0, a) + text + area.value.slice(b);
      area.setSelectionRange(a + text.length, a + text.length);
      edited();
    }
    function edited() { size(); o.draft(area.value); }
    area.addEventListener("input", edited);
    area.addEventListener("keydown", function (e) {
      if (e.key === "Escape") { escaped = true; return; }
      if (e.key === "Tab" && !e.shiftKey && !escaped && !e.ctrlKey && !e.altKey) { e.preventDefault(); insert("    "); }
      else if (e.key === "Enter" && (e.ctrlKey || e.metaKey)) { e.preventDefault(); start(); }
      else if (e.key === "Enter" && !e.isComposing) {
        var before = area.value.slice(0, area.selectionStart), ln = before.slice(before.lastIndexOf("\n") + 1);
        e.preventDefault(); insert("\n" + /^ */.exec(ln)[0] + (/:\s*$/.test(ln) ? "    " : ""));
      }
      if (e.key !== "Shift") { escaped = false; }
    });
    indent.addEventListener("click", function () { insert("    "); area.focus({ preventScroll: true }); });
    indent.addEventListener("mousedown", function (e) { if (document.activeElement === area) { e.preventDefault(); } });

    function write(text) { out.textContent += text; out.scrollTop = out.scrollHeight; }
    // input(): a box under the output to type the answer in
    function ask(prompt, mine) {
      write(prompt);
      return new Promise(function (ok) {
        var form = el("form", "aic-py-ask"), inp = el("input", "aic-text"), enter = button("aic-btn", "Enter");
        inp.type = "text"; inp.setAttribute("aria-label", prompt || "Your answer"); inp.setAttribute("autocomplete", "off");
        enter.type = "submit";
        add(form, inp, enter);
        box.insertBefore(form, out.nextSibling);
        inp.focus({ preventScroll: true });
        form.addEventListener("submit", function (e) {
          e.preventDefault();
          form.remove();
          if (mine !== stale) { return; }
          write(inp.value + "\n");
          window.Sk.execStart = new Date();   // waiting for the learner does not count as running time
          ok(inp.value);
        });
      });
    }
    function cancel() {
      stale++; running = false; run.disabled = false;
      box.querySelectorAll(".aic-py-ask").forEach(function (f) { f.remove(); });
    }
    // Resolves when the run is over and the engine has its result
    function start() {
      if (running) { cancel(); }
      var mine = ++stale, code = area.value, output = "";
      running = true; run.disabled = true;
      out.textContent = "";
      return loadSkulpt().then(function () {
        var Sk = window.Sk;
        Sk.configure({
          output: function (t) { if (mine === stale && output.length < 20000) { output += t; write(t); } },
          read: function (f) { if (!Sk.builtinFiles || Sk.builtinFiles.files[f] === undefined) { throw new Error("File not found: " + f); } return Sk.builtinFiles.files[f]; },
          inputfun: function (p) { return ask(p, mine).then(function (v) { output += p + v + "\n"; return v; }); },
          inputfunTakesPrompt: true,
          __future__: Sk.python3,
          execLimit: 4000,
          yieldLimit: 100
        });
        Sk.execLimit = 4000;
        return Sk.misceval.asyncToPromise(function () { return Sk.importMainWithBody("<stdin>", false, code, true); }).then(function () { return ""; }, function (e) {
          var text = String(e);
          return /TimeLimitError|exceeded/i.test(text) ? "The program ran for too long. Is there a loop that never ends?" : text.replace("<stdin>", "your code");
        });
      }).then(function (error) {
        if (mine !== stale) { return; }
        running = false; run.disabled = false;
        if (error) { write((out.textContent && !/\n$/.test(out.textContent) ? "\n" : "") + error + "\n"); }
        o.act("ran", { code: code, output: output, error: error });
      }, function () {
        if (mine !== stale) { return; }
        running = false; run.disabled = false;
        o.say("Python could not load. Check your connection and press Run again.", true);
      });
    }
    run.addEventListener("click", function () { start().then(function () { if (!box.querySelector(".aic-py-ask")) { o.show(out); } }); });
    add(buttons, run, indent);
    add(box, label, area, el("p", "aic-lab-hint aic-py-tip", "Tab indents. Press Escape, then Tab, to leave the box."), buttons, outLabel, out);
    return {
      node: box, start: start,
      code: function () { return area.value; },
      load: function (code) {
        cancel();
        area.value = code;
        size();
        var m = o.m();
        out.textContent = m.ran ? m.output + (m.error ? m.error + "\n" : "") : "";
      },
      update: function () { /* the code box and output belong to the learner */ },
      focus: function (quiet) { area.focus({ preventScroll: !!quiet }); }
    };
  }

  var LABS = { rules: rulesLab, train: trainLab, next: nextLab, spot: spotLab, sort: sortLab, python: pythonLab };

  /* ---------- 7. The editor ---------- */

  // kit: helpers from js/py-course.js. opts: { code, task, taskId, onPass, ai }
  function makeEditor(mount, opts, kit) {
    var n = ++editorCount, isTask = !!opts.task, task = opts.task || {}, ai = (isTask ? task.ai : opts.ai) || {}, mode = ai.mode || "chat";
    var lines = isTask || mode === "python" ? [] : String(opts.code || "").split("\n").map(function (l) { return l.trim(); }).filter(Boolean);
    var chips = [].concat(ai.chips || lines);
    var root = el("div", "ce pc-editor aic aic--" + mode + (isTask ? " pc-editor--task" : " aic--try"));
    var status = el("p", "pc-status");
    status.setAttribute("role", "status");
    function say(text, bad) { status.textContent = text; status.classList.toggle("ce-bad", !!bad); }

    // Python with no starting code given: the example in the lesson is the start
    var spec = ai;
    if (mode === "python" && ai.start === undefined && !isTask && opts.code) { spec = {}; Object.keys(ai).forEach(function (k) { spec[k] = ai[k]; }); spec.start = String(opts.code).replace(/\n+$/, ""); }
    var m = Ai.machine(spec);
    function machine() { return m; }

    var draftKey = opts.taskId + "|code";
    function keep() {
      if (!isTask) { return; }
      kit.progress.code[opts.taskId] = m.save();
      kit.saveProgress();
    }

    /* --- the window --- */
    var win = el("div", "aic-win"), title = el("div", "aic-title"), bodyBox = el("div", "aic-body");
    win.setAttribute("role", "region");
    win.setAttribute("aria-label", "Nibble, a practice AI");
    add(title, face("aic-face--small"), el("span", "aic-name", "Nibble"), el("span", "aic-badge", "Practice AI"));
    add(win, title, bodyBox);

    var chat = null, lab = null;
    function refresh(animate) {
      if (lab) { lab.update(); }
      if (chat) { chat.update(animate); }
    }
    function act(name, data, quiet) {
      var res = m.act(name, data);
      if (!quiet) {
        showHelp();   // a problem is said once, in the yellow box
        say(res.ok && name !== "reset" && name !== "temp" && name !== "ran" ? res.say : "", false);
        refresh(true);
      }
      keep();
      return res;
    }
    var io = {
      kit: kit, ai: spec, chips: chips, isTask: isTask, m: machine, act: act, say: say,
      show: function (node) { kit.reveal(node, false); },
      side: mode === "chat",
      slider: mode === "chat" && (ai.temp !== undefined || (task.checks || []).some(function (c) { return c.type === "temp"; })),
      changed: function () { showHelp(); say("", false); keep(); },
      draft: function (code) { if (isTask) { kit.progress.code[draftKey] = code; kit.saveProgress(); } }
    };
    if (LABS[mode]) { lab = LABS[mode](io); bodyBox.appendChild(lab.node); }
    if (mode === "chat" || mode === "rules") { chat = makeChat(io); bodyBox.appendChild(chat.node); }

    /* --- "My answer" --- */
    var answer = null, answerBox = null, tally = function () {};
    if (ai.answer) {
      var aLabel = el("label", "aic-answer-label", "My answer"), aId = "aic-answer-" + n, aCount = el("p", "aic-answer-count");
      answerBox = el("div", "aic-answerbox");
      answer = el("textarea", "aic-answer-area");
      answer.id = aId; aLabel.htmlFor = aId; answer.rows = 4; answer.maxLength = 6000;
      tally = function () { var k = answer.value.split(/\s+/).filter(Boolean).length; aCount.textContent = k + (k === 1 ? " word" : " words"); };
      answer.addEventListener("input", function () { m.answer = answer.value; tally(); keep(); });
      add(answerBox, aLabel, el("p", "aic-lab-hint", typeof ai.answer === "string" ? ai.answer : "Write it in your own words."), answer, aCount);
    }

    /* --- The yellow "Fix this" box --- */
    var help = el("div", "py-help pc-help"), helpText = el("p", "lc-help-text");
    help.hidden = true; help.setAttribute("role", "status");
    add(help, el("h3", "py-help-title", "Fix this"), helpText);
    function showHelp() {
      var tip = m.tip;
      help.hidden = !tip;
      if (tip && helpText.textContent !== tip) { helpText.textContent = tip; }
    }

    add(root, win, answerBox);

    /* --- Buttons --- */
    var submitBtn, againBtn, undoBtn, fullBtn, before = null, result = null;
    if (isTask) {
      var bar = el("div", "pc-toolbar");
      submitBtn = button("quiz-button pc-submit", "✓ Submit");
      submitBtn.setAttribute("data-pc-action", "");
      againBtn = button("quiz-button pdf-secondary", "Start again");
      againBtn.title = "Put the task back to how it started";
      undoBtn = button("quiz-button pdf-secondary", "Undo");
      undoBtn.title = "Get your work back";
      undoBtn.disabled = true;
      fullBtn = button("quiz-button pdf-secondary hc-fullbtn", "⛶ Full screen");
      fullBtn.setAttribute("aria-pressed", "false");
      add(bar, submitBtn, againBtn, undoBtn, fullBtn);
      root.appendChild(bar);
    }
    add(root, status, help);
    if (isTask) { result = el("div", "pc-result"); result.hidden = true; result.tabIndex = -1; result.setAttribute("role", "status"); root.appendChild(result); }
    mount.appendChild(root);

    function clearMarks() {
      mount.parentNode.querySelectorAll("[data-pc-check]").forEach(function (li) {
        li.classList.remove("is-pass", "is-fail");
        var old = li.querySelector(".pc-check-msg");
        if (old) { old.remove(); }
      });
      if (result) { result.hidden = true; }
    }

    // saved: the text that machine.save() gave, or "" for a new start. draft: Python code not yet run
    function restore(saved, draft) {
      var next = Ai.machine(spec);
      if (saved) { next.load(saved); }
      m = next;
      if (answer) { answer.value = m.answer; tally(); }
      if (lab) {
        if (lab.load) { lab.load(typeof draft === "string" ? draft : m.code); }
        if (lab.clear) { lab.clear(); }
        if (lab.reveal) { lab.reveal(false); } else { lab.update(); }
      }
      if (chat) { chat.reset(); }
      showHelp();
    }
    function snapshot() { return { saved: m.save(), draft: mode === "python" ? lab.code() : undefined }; }
    function hasWork() { return JSON.parse(m.save())["in"].length > 0 || !!m.answer || mode === "python" && lab.code() !== m.code; }
    function putBack(was) {
      restore(was.saved, was.draft);
      if (mode === "python") { io.draft(lab.code()); }
      keep(); clearMarks();
    }

    /* --- Submit, Start again, Undo, Full screen --- */
    var fullBox = mount.closest("[data-pc-task]") || root;
    function setFull(on) {
      fullBox.classList.toggle("hc-full", on);
      document.documentElement.classList.toggle("hc-full-open", on);
      fullBtn.textContent = on ? "✕ Exit full screen" : "⛶ Full screen";
      fullBtn.setAttribute("aria-pressed", String(on));
      if (!on) { fullBtn.scrollIntoView({ block: "nearest" }); }
    }
    function submit(typing) {
      clearMarks();
      if (answer) { m.act("answer", { text: answer.value }); showHelp(); }
      keep();
      var items = mount.parentNode.querySelectorAll("[data-pc-check]");
      var marks = Ai.mark(task, m), passed = marks.every(function (k) { return k.ok; });
      marks.forEach(function (k, i) {
        if (!items[i]) { return; }
        items[i].classList.add(k.ok ? "is-pass" : "is-fail");
        if (!k.ok) { items[i].appendChild(el("span", "pc-check-msg", k.message)); }
      });
      result.hidden = false;
      result.className = "pc-result " + (passed ? "is-pass" : "is-fail");
      result.innerHTML = passed ? "<p><strong>Great work!</strong> Your work passed every check.</p>"
        : "<p><strong>Not yet.</strong> Read the red notes in the list above" + (help.hidden ? "" : " and the yellow box") + ", change your work, then click Submit again.</p>";
      say("", false);   // the result box says it
      if (passed && lab && lab.reveal) { lab.reveal(true); }
      if (passed && opts.onPass) { opts.onPass(); }
      var go = function () {
        if (fullBox.classList.contains("hc-full")) { result.scrollIntoView({ block: "nearest" }); }
        else if (passed) { kit.resultThenContinue(result); }
        else { kit.reveal(result, false); }
      };
      if (typing) { kit.waitForSettle(go); } else { go(); }
    }
    if (isTask) {
      submitBtn.addEventListener("click", function () {
        var typing = kit.keyboardOpen();
        typing = kit.closeKeyboard() || typing;
        // Python: the code on the screen is what is marked, so it runs first
        if (mode === "python") { submitBtn.disabled = true; lab.start().then(function () { submitBtn.disabled = false; submit(typing); }); } else { submit(typing); }
      });
      // a program that waits at input() must not leave Submit switched off
      if (mode === "python") { root.addEventListener("focusin", function (e) { if (e.target.closest(".aic-py-ask")) { submitBtn.disabled = false; } }); }
      againBtn.addEventListener("click", function () {
        var had = hasWork();
        if (had) { before = snapshot(); undoBtn.disabled = false; }
        putBack({ saved: "" });
        say("The task is back to how it started." + (had ? " Press Undo to get your work back." : ""));
      });
      undoBtn.addEventListener("click", function () {
        if (before === null) { return; }
        putBack(before);
        before = null; undoBtn.disabled = true;
        say("Your work is back.");
        againBtn.focus({ preventScroll: true });
      });
      fullBtn.addEventListener("click", function () {
        var on = !fullBox.classList.contains("hc-full");
        setFull(on);
        if (on && fullBox.requestFullscreen) { fullBox.requestFullscreen().catch(function () { /* the page cover is enough */ }); }
        if (!on && document.fullscreenElement) { document.exitFullscreen().catch(function () { /* already closed */ }); }
      });
      document.addEventListener("fullscreenchange", function () { if (!document.fullscreenElement && fullBox.classList.contains("hc-full")) { setFull(false); } });
    }

    /* --- Start: new, or the saved work --- */
    var saved = "", draft, hadSaved = false;
    if (isTask && opts.code) {
      try { var data = JSON.parse(opts.code); if (Array.isArray(data["in"])) { saved = opts.code; hadSaved = data["in"].length > 0 || !!data.answer; } } catch (e) { saved = ""; }
    }
    if (isTask && mode === "python") { draft = kit.progress.code[draftKey]; }
    restore(saved, draft);
    if (hadSaved || typeof draft === "string") { say("Your work from last time is back."); }

    /* --- The help ladder (js/py-course.js) does the solution with these --- */
    var taskBox = isTask ? mount.closest("[data-pc-task]") : null;
    if (taskBox) {
      taskBox.wdPage = {
        get: function () { return JSON.stringify(snapshot()); },
        set: function (v) { putBack(JSON.parse(v)); },
        solve: function () {   // the text it is given is only for showing: the steps are in task.solution
          restore("");
          Ai.solve(task, m);
          if (answer) { answer.value = m.answer; tally(); }
          if (mode === "python") { lab.load(m.code); io.draft(m.code); if (m.ran) { lab.start(); } }
          else { refresh(false); }
          showHelp(); keep(); clearMarks();
        }
      };
    }

    return {
      focus: function (quiet) {
        if (chat && mode === "chat") { chat.input.focus(quiet ? { preventScroll: true } : undefined); }
        else if (lab) { lab.focus(quiet); }
      }
    };
  }

  G.AiCourse = { colour: colour, editor: makeEditor };
}(typeof window !== "undefined" ? window : globalThis));
