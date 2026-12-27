/* Activity "match": put each card in the right box (tap a card then a box, or drag it).
   cfg: {lab:"match", boxes:[{id,label}], cards:[{id,label,box,why}]}. Act put{card,box}.
   State: placed{card:box}, left, done. init and acts use no DOM. Load after js/pc-lab.js. */
(function () {
  "use strict";
  var G = typeof window !== "undefined" ? window : globalThis;
  var Lab = G.PcLab;

  function find(list, id) { for (var i = 0; i < list.length; i++) { if (list[i].id === id) { return list[i]; } } return null; }
  function hash(text) { var h = 2166136261, i; for (i = 0; i < text.length; i++) { h ^= text.charCodeAt(i); h = (h * 16777619) >>> 0; } return h; }
  function mixed(cards) {   // mixed, but the same every time for the same ids
    var salt = cards.map(function (c) { return c.id; }).join("|");
    return cards.slice().sort(function (a, b) { return hash(a.id + salt) - hash(b.id + salt); });
  }

  /* The screen */
  function draw(box, ui) {
    var cfg = ui.cfg, d = box.labMatch = { cards: {}, boxes: {}, picked: null, dragged: false };
    var note = ui.el("p", "lab-intro", "Tap a card, then tap its box. You can also drag a card into a box.");
    var tray = ui.el("div", "lab-cards"), row = ui.el("div", "lab-boxes"), most = 1;
    cfg.boxes.forEach(function (b) {
      most = Math.max(most, cfg.cards.filter(function (c) { return c.box === b.id; }).length);
    });
    row.style.setProperty("--lab-slots", most);

    function pick(id) {
      d.picked = id;
      Object.keys(d.cards).forEach(function (k) { d.cards[k].setAttribute("aria-pressed", k === id ? "true" : "false"); });
    }
    function put(card, to, byKeys) {
      var r = ui.act("put", { card: card, box: to });
      if (r.ok) {
        pick(null);
        if (byKeys) {
          var next = tray.querySelector("button:not(:disabled)");
          if (next) { next.focus(); }
        }
      }
    }
    d.pick = pick;

    mixed(cfg.cards).forEach(function (c) {
      var b = ui.button("lab-card", c.label), ghost = null, from = null;
      b.setAttribute("aria-pressed", "false");
      b.addEventListener("click", function (e) {
        if (d.dragged && e.detail !== 0) { d.dragged = false; return; }
        d.dragged = false;
        pick(d.picked === c.id ? null : c.id);
        ui.say(d.picked ? "You picked up " + c.label + ". Now choose a box." : "");
      });
      b.addEventListener("pointerdown", function (e) {
        if (e.button) { return; }
        d.dragged = false;
        from = { x: e.clientX, y: e.clientY };
        try { b.setPointerCapture(e.pointerId); } catch (err) { /* no capture: tapping still works */ }
      });
      function over(e) {
        var hit = document.elementFromPoint(e.clientX, e.clientY);
        hit = hit && hit.closest(".lab-box");
        return hit && box.contains(hit) ? hit : null;
      }
      function drop() {
        from = null;
        if (ghost) { ghost.remove(); ghost = null; }
        cfg.boxes.forEach(function (x) { d.boxes[x.id].el.classList.remove("is-over"); });
      }
      b.addEventListener("pointermove", function (e) {
        if (!from) { return; }
        if (!ghost) {
          if (Math.abs(e.clientX - from.x) + Math.abs(e.clientY - from.y) < 8) { return; }
          ghost = ui.el("div", "lab-ghost", c.label);
          ghost.setAttribute("aria-hidden", "true");
          box.appendChild(ghost);
          d.dragged = true;
          pick(c.id);
        }
        ghost.style.left = e.clientX + "px";
        ghost.style.top = e.clientY + "px";
        var t = over(e);
        cfg.boxes.forEach(function (x) { d.boxes[x.id].el.classList.toggle("is-over", d.boxes[x.id].el === t); });
      });
      b.addEventListener("pointerup", function (e) {
        var t = ghost ? over(e) : null;
        drop();
        if (t) { put(c.id, t.getAttribute("data-box"), false); }
      });
      b.addEventListener("pointercancel", drop);
      d.cards[c.id] = b;
      tray.appendChild(b);
    });

    cfg.boxes.forEach(function (x) {
      var b = ui.button("lab-box", undefined, function (e) {
        if (!d.picked) { ui.say("First tap a card, then tap a box."); return; }
        put(d.picked, x.id, e.detail === 0);
      });
      b.setAttribute("data-box", x.id);
      var inside = ui.el("span", "lab-box-in");
      b.appendChild(ui.el("span", "lab-box-name", x.label));
      b.appendChild(inside);
      d.boxes[x.id] = { el: b, inside: inside };
      row.appendChild(b);
    });

    d.count = ui.el("p", "lab-count");
    box.appendChild(note); box.appendChild(tray); box.appendChild(row); box.appendChild(d.count);
  }

  function update(box, ui) {
    var d = box.labMatch, s = ui.s;
    Object.keys(d.boxes).forEach(function (k) { d.boxes[k].inside.textContent = ""; });
    mixed(ui.cfg.cards).forEach(function (c) {
      var at = s.placed[c.id], b = d.cards[c.id];
      b.disabled = !!at;
      b.classList.toggle("is-placed", !!at);
      if (at) { d.boxes[at].inside.appendChild(ui.el("span", "lab-chip", "✓ " + c.label)); }
    });
    if (d.picked && s.placed[d.picked]) { d.pick(null); }
    if (!s.log.length && !s.tried.length) { d.pick(null); }
    d.count.textContent = s.done ? "All the cards are in the right boxes." : "Cards still to place: " + s.left;
  }

  Lab.add("match", {
    init: function (cfg) { return { placed: {}, left: cfg.cards.length, done: false }; },
    acts: {
      put: function (s, args, cfg) {
        var card = find(cfg.cards, args.card), to = find(cfg.boxes, args.box);
        if (!card) { Lab.no("There is no card like that."); }
        if (!to) { Lab.no("There is no box like that."); }
        if (s.placed[card.id]) { Lab.no(card.label + " is already in its box."); }
        if (card.box !== to.id) { Lab.no(card.why || card.label + " does not go in " + to.label + ". Try another box."); }
        s.placed[card.id] = to.id;
        s.left -= 1;
        s.done = s.left === 0;
        return s.done ? "Well done. Every card is in the right box." : "Yes, " + card.label + " goes in " + to.label + ".";
      }
    },
    draw: draw,
    update: update
  });
}());
