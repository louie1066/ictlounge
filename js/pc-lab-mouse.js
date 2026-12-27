/* Activity "mouse": short garden drills for the mouse, touchpad, touch screen and keyboard.
   cfg: {lab:"mouse", drills:["move","click","double","right","drag","scroll"]}. Act finish{drill}; act slow{} turns on the double-click help.
   State: at (drills finished), done, slow. init and acts use no DOM. */
(function () {
  "use strict";
  var G = typeof window !== "undefined" ? window : globalThis;
  var Lab = G.PcLab;

  var DOUBLE = 700, REST = 450, PRESS = 550;
  var DRILLS = {
    move: { name: "Move the pointer", light: "", say: "Move the pointer onto each thing and rest there for a moment. On a touch screen, tap it.", done: "You can move the pointer." },
    click: { name: "Click", light: "left", say: "Click each watering can once with the left button, or tap it.", done: "You can click." },
    double: { name: "Double-click", light: "left", say: "Open each seed box: click it twice, quickly, with the left button. On a touch screen, tap twice.", done: "You can double-click." },
    right: { name: "Right click", light: "right", say: "Right click a plant, then choose Water. On a touch screen, press and hold. On a keyboard, press Shift and F10.", done: "You can right click." },
    drag: { name: "Drag and drop", light: "left", say: "Hold the left button on a pot, move it to the flower bed, then let go. On a keyboard: Enter picks up, Tab or arrows move, Enter drops.", done: "You can drag and drop." },
    scroll: { name: "Scroll", light: "wheel", say: "Scroll down the garden path and tap or click all three flowers. Use the wheel, two fingers, a swipe or the arrow keys.", done: "You can scroll." }
  };
  var HELP = "Two quick clicks are needed. Keep the mouse still and press, press, like a knock on a door. On a keyboard, pressing Enter once also opens the box.";

  /* ---------- Small pictures ---------- */

  function svg(box, body) { return '<svg viewBox="' + box + '" aria-hidden="true" focusable="false">' + body + "</svg>"; }
  function mousePicture(light) {
    var on = "#f59e0b", off = "#e2e8f0";
    return svg("0 0 60 88",
      '<path d="M30 14Q30 4 40 1" fill="none" stroke="#64748b" stroke-width="3"/>' +
      '<rect x="6" y="14" width="48" height="70" rx="24" fill="#f8fafc" stroke="#334155" stroke-width="2.5"/>' +
      '<path d="M30 15C16 15 7 25 7 40v4h23z" fill="' + (light === "left" ? on : off) + '" stroke="#334155" stroke-width="2"/>' +
      '<path d="M30 15c14 0 23 10 23 25v4H30z" fill="' + (light === "right" ? on : off) + '" stroke="#334155" stroke-width="2"/>' +
      '<rect x="25.5" y="22" width="9" height="17" rx="4.5" fill="' + (light === "wheel" ? on : "#475569") + '" stroke="#1e293b" stroke-width="1.5"/>');
  }
  var CAN = '<path d="M22 27q0-17 14-17t14 17" fill="none" stroke="#075985" stroke-width="4"/><path d="M19 40L7 24" fill="none" stroke="#075985" stroke-width="7" stroke-linecap="round"/><path d="M19 40L7 24" fill="none" stroke="#38bdf8" stroke-width="3" stroke-linecap="round"/><path d="M2 27l9-10 3 3-9 10z" fill="#bae6fd" stroke="#075985" stroke-width="2"/><path d="M18 26h36l-2 29q0 4-5 4H25q-5 0-5-4z" fill="#38bdf8" stroke="#075985" stroke-width="2"/><path d="M24 32l1 20" stroke="#e0f2fe" stroke-width="3" stroke-linecap="round"/>';
  var PACKET = '<rect x="14" y="8" width="36" height="50" rx="4" fill="#fef3c7" stroke="#92400e" stroke-width="2"/><path d="M14 18h36" stroke="#92400e" stroke-width="2"/><circle cx="32" cy="34" r="7" fill="#f97316"/><path d="M32 42v10M32 48q-8 0-9-7 8 0 9 7" fill="none" stroke="#15803d" stroke-width="3"/>';
  var POT = '<path d="M20 38h26l-4 22H24z" fill="#ea7a4b" stroke="#9a3412" stroke-width="2"/><rect x="17" y="33" width="32" height="8" rx="2" fill="#f59a6c" stroke="#9a3412" stroke-width="2"/><path d="M33 33V18M33 26q-14 0-15-12 13 0 15 12M33 22q13 0 14-12-12 0-14 12" fill="#4ade80" stroke="#15803d" stroke-width="2.5"/>';
  var SEEDBOX = '<rect x="10" y="26" width="44" height="32" rx="3" fill="#d6a46c" stroke="#7c4a1e" stroke-width="2"/><rect x="7" y="17" width="50" height="12" rx="3" fill="#e9bd86" stroke="#7c4a1e" stroke-width="2"/><path d="M14 40h36M14 49h36" stroke="#7c4a1e" stroke-width="1.5"/>';
  var OPENBOX = '<rect x="10" y="30" width="44" height="28" rx="3" fill="#d6a46c" stroke="#7c4a1e" stroke-width="2"/><path d="M10 30L6 12l44-6 4 18" fill="#e9bd86" stroke="#7c4a1e" stroke-width="2"/><circle cx="22" cy="31" r="5" fill="#92400e"/><circle cx="33" cy="28" r="5" fill="#a16207"/><circle cx="44" cy="31" r="5" fill="#92400e"/>';
  function flower(col) { return '<path d="M32 36v26M32 52q-12 0-13-10 11 0 13 10" fill="#4ade80" stroke="#15803d" stroke-width="3"/>' + [0, 60, 120, 180, 240, 300].map(function (r) { return '<ellipse cx="32" cy="12" rx="8" ry="11" fill="' + col + '" transform="rotate(' + r + ' 32 24)"/>'; }).join("") + '<circle cx="32" cy="24" r="8" fill="#fbbf24"/>'; }
  var BED = '<path d="M6 34h128l-6 30H12z" fill="#8b5a2b" stroke="#5b3716" stroke-width="3"/><path d="M12 34q14-12 28 0t28 0 30 0 30 0" fill="#6b4423"/>';
  function pic(body, view) { return svg(view || "0 0 64 66", body); }

  /* ---------- The screen ---------- */

  function draw(box, ui) {
    var d = box.labMouse = { at: -1, last: null, timers: [] };
    d.top = ui.el("p", "lab-count");
    var head = ui.el("div", "lab-mhead");
    d.mouse = ui.el("div", "lab-mouse-pic");
    d.ask = ui.el("p", "lab-ask");
    head.appendChild(d.mouse); head.appendChild(d.ask);
    d.arena = ui.el("div", "lab-garden");
    d.arena.addEventListener("contextmenu", function (e) { e.preventDefault(); });
    d.got = ui.el("p", "lab-count");
    box.appendChild(d.top); box.appendChild(head); box.appendChild(d.arena); box.appendChild(d.got);
  }

  function stop(d) { d.timers.forEach(function (t) { G.clearTimeout(t); }); d.timers = []; }

  function start(box, ui, drill) {
    var d = box.labMouse, arena = d.arena, got = 0;
    var hadFocus = arena.contains(document.activeElement);
    stop(d);
    arena.textContent = "";
    arena.className = "lab-garden" + (drill ? " lab-garden--" + drill : " lab-garden--done");
    function later(fn, ms) { var t = G.setTimeout(fn, ms); d.timers.push(t); return t; }
    function tally() { d.got.textContent = drill ? got + " of 3 done" : ""; }
    function win(el) {
      if (el.classList.contains("is-done")) { return; }
      el.classList.add("is-done");
      el.setAttribute("aria-label", el.getAttribute("aria-label") + ", done");
      got += 1;
      tally();
      if (got === 3) { later(function () { ui.act("finish", { drill: drill }); }, 350); }
    }
    function thing(cls, label, body, x, y) {
      var b = ui.button("lab-thing " + cls);
      b.innerHTML = pic(body);
      b.setAttribute("aria-label", label);
      b.style.left = x + "%"; b.style.top = y + "%";
      arena.appendChild(b);
      return b;
    }
    var at = [[18, 30], [50, 70], [82, 32]];
    tally();
    if (!drill) {
      arena.innerHTML = '<div class="lab-flowers">' + pic(flower("#f472b6")) + pic(flower("#a78bfa")) + pic(flower("#fb7185")) + "</div>";
      return;
    }

    if (drill === "move") {
      [["watering can", CAN], ["seed packet", PACKET], ["flower pot", POT]].forEach(function (t, i) {
        var b = thing("", t[0], t[1], at[i][0], at[i][1]), timer = null;
        b.addEventListener("pointerenter", function (e) { if (e.pointerType !== "touch") { timer = later(function () { win(b); }, REST); } });
        b.addEventListener("pointerleave", function () { G.clearTimeout(timer); });
        b.addEventListener("click", function () { win(b); });
      });
    } else if (drill === "click") {
      [1, 2, 3].forEach(function (n, i) {
        var b = thing("", "watering can " + n, CAN, at[i][0], at[i][1]);
        b.addEventListener("click", function () { win(b); });
      });
    } else if (drill === "double") {
      var slow = 0, help = ui.el("p", "lab-help", HELP);
      help.hidden = !ui.s.slow;
      [1, 2, 3].forEach(function (n, i) {
        var b = thing("", "seed box " + n, SEEDBOX, at[i][0], [36, 56, 36][i]), last = 0;
        b.addEventListener("click", function (e) {
          if (b.classList.contains("is-done")) { return; }
          var now = Date.now();
          if (e.detail === 0 || (last && now - last <= DOUBLE)) { b.innerHTML = pic(OPENBOX); win(b); return; }
          if (last) {
            slow += 1;
            ui.say("That was two slow clicks. Try them closer together.", true);
            if (slow >= 3) { help.hidden = false; if (!ui.s.slow) { ui.act("slow", {}); ui.say(HELP); } }
          }
          last = now;
        });
      });
      arena.appendChild(help);
    } else if (drill === "right") {
      var menu = null, owner = null;
      var close = function (back) {
        if (!menu) { return; }
        menu.remove(); menu = null;
        if (back && owner) { owner.focus(); }
      };
      var open = function (b) {
        if (b.classList.contains("is-done")) { return; }
        close(false);
        owner = b;
        menu = ui.el("div", "lab-menu");
        menu.setAttribute("role", "menu");
        menu.style.left = "clamp(4.2rem, " + b.style.left + ", calc(100% - 4.2rem))";   // never cut off at an edge
        ["Water", "Look", "Close"].forEach(function (name) {
          var m = ui.button("lab-menu-item", name, function () {
            if (name === "Water") { close(true); win(b); ui.say("You watered the plant."); }
            else if (name === "Look") { close(true); ui.say("The plant looks thirsty. Choose Water."); }
            else { close(true); }
          });
          m.setAttribute("role", "menuitem");
          menu.appendChild(m);
        });
        menu.addEventListener("keydown", function (e) {
          var items = [].slice.call(menu.children), k = items.indexOf(document.activeElement);
          if (e.key === "Escape") { e.preventDefault(); close(true); }
          else if (e.key === "ArrowDown" || e.key === "ArrowUp") { e.preventDefault(); items[(k + (e.key === "ArrowDown" ? 1 : 2)) % 3].focus(); }
        });
        arena.appendChild(menu);
        menu.firstChild.focus({ preventScroll: true });
      };
      [1, 2, 3].forEach(function (n, i) {
        var b = thing("", "plant " + n, POT, [18, 50, 82][i], 28), hold = null, held = false, down = null;
        b.addEventListener("contextmenu", function (e) { e.preventDefault(); G.clearTimeout(hold); open(b); });
        b.addEventListener("keydown", function (e) { if (e.key === "ContextMenu" || (e.shiftKey && e.key === "F10")) { e.preventDefault(); open(b); } });
        b.addEventListener("pointerdown", function (e) {
          held = false; down = { x: e.clientX, y: e.clientY };
          if (e.pointerType !== "mouse") { hold = later(function () { held = true; open(b); }, PRESS); }
        });
        b.addEventListener("pointermove", function (e) { if (down && Math.abs(e.clientX - down.x) + Math.abs(e.clientY - down.y) > 14) { G.clearTimeout(hold); } });
        b.addEventListener("pointerup", function () { G.clearTimeout(hold); });
        b.addEventListener("pointercancel", function () { G.clearTimeout(hold); });
        b.addEventListener("click", function () {
          if (held) { held = false; return; }
          if (!b.classList.contains("is-done")) { ui.say("That was a normal click. Use the right button, or press and hold."); }
        });
      });
    } else if (drill === "drag") {
      var bed = ui.button("lab-bed");
      bed.innerHTML = pic(BED, "0 0 140 68");
      bed.setAttribute("aria-label", "flower bed");
      var carried = null;
      var centre = function (el) { var r = el.getBoundingClientRect(); return { x: r.left + r.width / 2, y: r.top + r.height / 2 }; };
      var onBed = function (pt) { var r = bed.getBoundingClientRect(); return pt.x >= r.left && pt.x <= r.right && pt.y >= r.top - 10 && pt.y <= r.bottom; };
      var letGo = function (b, planted) {
        b.classList.remove("is-held");
        b.setAttribute("aria-pressed", "false");
        carried = null;
        if (planted) {
          b.style.left = b.labPlace + "%"; b.style.top = "76%";
          win(b);
          ui.say("Planted.");
        } else { b.style.left = b.labHome + "%"; b.style.top = "24%"; }
      };
      bed.addEventListener("click", function () {
        if (carried) { var b = carried; letGo(b, true); var next = arena.querySelector(".lab-thing:not(.is-done)"); if (next) { next.focus(); } }
        else { ui.say("First pick up a pot."); }
      });
      [1, 2, 3].forEach(function (n, i) {
        var b = thing("lab-pot", "pot " + n, POT, [18, 50, 82][i], 24), from = null, moved = false, dragged = false;
        b.labHome = [18, 50, 82][i]; b.labPlace = [30, 50, 70][i];
        b.setAttribute("aria-pressed", "false");
        b.addEventListener("pointerdown", function (e) {
          if (e.button || b.classList.contains("is-done")) { return; }
          from = { x: e.clientX, y: e.clientY, l: b.offsetLeft, t: b.offsetTop };
          moved = false; dragged = false;
          try { b.setPointerCapture(e.pointerId); } catch (err) { /* keys still work */ }
        });
        b.addEventListener("pointermove", function (e) {
          if (!from) { return; }
          var dx = e.clientX - from.x, dy = e.clientY - from.y;
          if (!moved && Math.abs(dx) + Math.abs(dy) < 5) { return; }
          moved = dragged = true;
          b.classList.add("is-held");
          b.style.left = Math.max(32, Math.min(arena.clientWidth - 32, from.l + dx)) + "px";
          b.style.top = Math.max(32, Math.min(arena.clientHeight - 32, from.t + dy)) + "px";
        });
        var up = function (e) {
          if (!from) { return; }
          from = null;
          if (!moved) { return; }
          var planted = e.type === "pointerup" && onBed(centre(b));
          letGo(b, planted);
          if (!planted) { ui.say("Keep holding until the pot is over the flower bed, then let go."); }
        };
        b.addEventListener("pointerup", up);
        b.addEventListener("pointercancel", up);
        b.addEventListener("click", function (e) {
          if (b.classList.contains("is-done")) { return; }
          if (e.detail !== 0) { if (!dragged) { ui.say("Hold the button down while you move the pot."); } return; }
          if (carried === b) { letGo(b, onBed(centre(b))); return; }
          if (carried) { letGo(carried, false); }
          carried = b;
          b.classList.add("is-held");
          b.setAttribute("aria-pressed", "true");
          ui.say("You picked up the pot. Tab to the flower bed, or move it with the arrow keys, then press Enter.");
        });
        b.addEventListener("keydown", function (e) {
          var step = { ArrowLeft: [-24, 0], ArrowRight: [24, 0], ArrowUp: [0, -24], ArrowDown: [0, 24] }[e.key];
          if (carried !== b) { return; }
          if (e.key === "Escape") { e.preventDefault(); letGo(b, false); ui.say("You put the pot back."); return; }
          if (!step) { return; }
          e.preventDefault();
          b.style.left = Math.max(32, Math.min(arena.clientWidth - 32, b.offsetLeft + step[0])) + "px";
          b.style.top = Math.max(32, Math.min(arena.clientHeight - 32, b.offsetTop + step[1])) + "px";
        });
      });
      arena.appendChild(bed);
    } else if (drill === "scroll") {
      var path = ui.el("div", "lab-scroll"), long = ui.el("div", "lab-path");
      path.tabIndex = 0;
      path.setAttribute("role", "group");
      path.setAttribute("aria-label", "Garden path, scroll down");
      long.appendChild(ui.el("p", "lab-sign", "Scroll down ↓"));
      [["pink flower", "#f472b6", 32, 260], ["purple flower", "#a78bfa", 68, 480], ["red flower", "#fb7185", 50, 700]].forEach(function (f) {
        var b = ui.button("lab-thing");
        b.innerHTML = pic(flower(f[1]));
        b.setAttribute("aria-label", f[0]);
        b.style.left = f[2] + "%"; b.style.top = f[3] + "px";
        b.addEventListener("click", function () { win(b); });
        long.appendChild(b);
      });
      path.appendChild(long);
      arena.appendChild(path);
    }
    if (hadFocus) { var first = arena.querySelector("button, .lab-scroll"); if (first) { first.focus({ preventScroll: true }); } }
  }

  function update(box, ui) {
    var d = box.labMouse, s = ui.s, drills = ui.cfg.drills, fresh = !s.log.length && !s.tried.length && d.last !== s;
    d.last = s;
    if (d.at === s.at && !fresh) { return; }
    d.at = s.at;
    var drill = s.done ? null : drills[s.at], info = drill && DRILLS[drill];
    d.top.textContent = info ? "Practice " + (s.at + 1) + " of " + drills.length + ": " + info.name : "All practice finished";
    d.mouse.innerHTML = mousePicture(info ? info.light : "");
    d.ask.textContent = info ? info.say : "Well done. Your garden is in flower.";
    start(box, ui, drill);
  }

  Lab.add("mouse", {
    init: function (cfg) {
      (cfg.drills || []).forEach(function (id) { if (!DRILLS[id]) { throw new Error("There is no mouse drill called " + id); } });
      return { at: 0, done: !(cfg.drills || []).length, slow: false };
    },
    acts: {
      finish: function (s, args, cfg) {
        if (s.done) { Lab.no("You have finished all the practice."); }
        if (args.drill !== cfg.drills[s.at]) { Lab.no("Do this one first: " + DRILLS[cfg.drills[s.at]].name + "."); }
        s.at += 1;
        s.done = s.at === cfg.drills.length;
        return DRILLS[args.drill].done + (s.done ? " All the practice is finished." : "");
      },
      slow: function (s) { s.slow = true; }
    },
    draw: draw,
    update: update
  });
}());
