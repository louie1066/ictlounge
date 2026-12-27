/* Play Against Deep Blue: the board (window.DeepBlueBoard).
   A flat version of the wooden board in the 1997 TV broadcast. It only shows a position and reports the move the
   player wants; the rules of chess stay with the caller (opts.legalMoves and opts.onMove).
   Three ways to move: tap a piece then a square, drag it, or use the arrow keys and Enter.
   The six pieces are our own SVG drawings. All colours and highlights are in css/deep-blue.css. */
(function () {
  "use strict";

  var FILES = "abcdefgh";
  var NAMES = { P: "pawn", N: "knight", B: "bishop", R: "rook", Q: "queen", K: "king" };
  var COLOURS = { w: "white", b: "black" };
  var PROMOTIONS = ["q", "r", "b", "n"];
  var DRAG_START = 6;        // pixels the pointer moves before a press becomes a drag
  var SLIDE_MS = 180;
  var uid = 0;               // keeps the gradient ids of every drawing apart

  // ---------- The pieces ----------
  // Side views of turned wooden pieces in a 100 x 100 box, standing on y = 95.

  function disc(w) {         // the heavy round base and the bead above it
    var l = 50 - w, r = 50 + w;
    return [
      "M" + l + " 89Q" + l + " 83 " + (l + 7) + " 82H" + (r - 7) + "Q" + r + " 83 " + r + " 89Q" + r + " 95 " + (r - 5) + " 95H" + (l + 5) + "Q" + l + " 95 " + l + " 89Z",
      bar(l + 4, 75.5, 2 * w - 8, 7.5)
    ];
  }
  function bar(x, y, w, h) { // a collar: a flat ring with rounded ends
    var r = h / 2;
    return "M" + (x + r) + " " + y + "H" + (x + w - r) + "A" + r + " " + r + " 0 0 1 " + (x + w - r) + " " + (y + h) +
      "H" + (x + r) + "A" + r + " " + r + " 0 0 1 " + (x + r) + " " + y + "Z";
  }
  function ball(x, y, r) {
    return "M" + (x - r) + " " + y + "a" + r + " " + r + " 0 1 0 " + 2 * r + " 0a" + r + " " + r + " 0 1 0 " + (-2 * r) + " 0Z";
  }

  // Each piece: half width of the base, the parts from the bottom up, spheres, and lines carved into the wood.
  var SHAPES = {
    P: {
      w: 25,
      parts: ["M33 77C42 70 43 61 43 53H57C57 61 58 70 67 77Z", bar(33, 47, 34, 8)],
      balls: [ball(50, 35, 14.5)]
    },
    R: {
      w: 29,
      parts: ["M29 77C35 70 35 60 35 46H65C65 60 65 70 71 77Z", bar(29, 40, 42, 8),
        "M27 42L25 19H35V26H43V19H57V26H65V19H75L73 42Z"],
      lines: ["M29 34H71"]
    },
    N: {
      w: 29,
      parts: ["M30 77C30 68 38 62 44 55C46 52 46 50 44 49C39 49 35 52 30 55C24 58 17 54 17 48C17 43 22 40 27 35" +
        "C31 30 34 25 40 21L43 8L50 17L57 8L59 20C71 26 76 39 75 51C74 62 69 68 70 77Z"],
      lines: ["M57 22C66 30 69 43 66 55C65 61 63 66 63 71", "M44 49C49 47 52 43 52 39", "M20 49L28 47"],
      eye: [40, 30]
    },
    B: {
      w: 27,
      parts: ["M32 77C43 70 44 62 44 55H56C56 62 57 70 68 77Z", bar(32, 50, 36, 7.5),
        "M41 51C32 43 34 31 42 23C45 20 48 17 50 14C52 17 55 20 58 23C66 31 68 43 59 51Z"],
      balls: [ball(50, 12, 5.5)],
      slot: "M59 25L45 40"
    },
    Q: {
      w: 29,
      parts: ["M30 77C42 68 43 56 43 43H57C57 56 58 68 70 77Z", bar(30, 40, 40, 7), bar(36, 34.5, 28, 6),
        "M39 36L23 16L37 25L38 11L46 24L50 9L54 24L62 11L63 25L77 16L61 36Z"],
      balls: [ball(23, 16, 4), ball(38, 11, 4), ball(50, 8, 4.5), ball(62, 11, 4), ball(77, 16, 4)]
    },
    K: {
      w: 30,
      parts: ["M29 77C41 68 42 57 42 46H58C58 57 59 68 71 77Z", bar(29, 43, 42, 7), bar(35, 37.5, 30, 6),
        "M39 39C36 31 30 29 29 24C38 19 62 19 71 24C70 29 64 31 61 39Z",
        "M46 22V15.5H37.5V8.5H46V2H54V8.5H62.5V15.5H54V22Z"],
      lines: ["M31 26C42 22.5 58 22.5 69 26"]
    }
  };

  var WOOD = {
    w: {
      stops: [[0, "#96591f"], [0.16, "#c58538"], [0.33, "#f7d294"], [0.55, "#d99c4f"], [0.82, "#ac6c2c"], [1, "#80491a"]],
      knob: ["#fbe0ae", "#d79a4e", "#94581f"], rim: "#633812", rimOpacity: 1, seam: "#7a4a1c", shine: "#fff0cf", slot: "#5d3511"
    },
    b: {
      stops: [[0, "#120e0c"], [0.3, "#66544a"], [0.5, "#2c231f"], [0.8, "#1d1714"], [1, "#0c0908"]],
      knob: ["#7d695d", "#231c18", "#0c0908"], rim: "#f0e2d2", rimOpacity: 0.62, seam: "#8a7468", shine: "#b9a598", slot: "#e9d9c8"
    }
  };

  function pieceSVG(code) {
    var colour = code.charAt(0) === "b" ? "b" : "w";
    var shape = SHAPES[code.charAt(1)];
    if (!shape) { return ""; }
    var wood = WOOD[colour];
    var id = "db-g" + (++uid);
    var parts = disc(shape.w).concat(shape.parts);
    var balls = shape.balls || [];
    var all = parts.concat(balls);
    var s = '<svg class="db-svg db-svg--' + colour + '" viewBox="0 0 100 100" aria-hidden="true" focusable="false"><defs>' +
      '<linearGradient id="' + id + '" gradientUnits="userSpaceOnUse" x1="21" y1="0" x2="79" y2="0">';
    wood.stops.forEach(function (st) { s += '<stop offset="' + st[0] + '" stop-color="' + st[1] + '"/>'; });
    s += '</linearGradient><radialGradient id="' + id + 'k" cx="0.36" cy="0.32" r="0.75">' +
      '<stop offset="0" stop-color="' + wood.knob[0] + '"/><stop offset="0.5" stop-color="' + wood.knob[1] + '"/>' +
      '<stop offset="1" stop-color="' + wood.knob[2] + '"/></radialGradient></defs>';
    // Soft shadow on the board, then one outline round the whole piece so it stands out from any square.
    s += '<ellipse cx="53" cy="94" rx="' + (shape.w + 6) + '" ry="5" fill="#1a0803" opacity="0.3"/>';
    s += '<g fill="' + wood.rim + '" stroke="' + wood.rim + '" stroke-width="4.6" stroke-linejoin="round" opacity="' + wood.rimOpacity + '">';
    all.forEach(function (d) { s += '<path d="' + d + '"/>'; });
    s += '</g><g stroke="' + wood.seam + '" stroke-width="1.1" stroke-linejoin="round">';
    parts.forEach(function (d) { s += '<path fill="url(#' + id + ')" d="' + d + '"/>'; });
    balls.forEach(function (d) { s += '<path fill="url(#' + id + 'k)" d="' + d + '"/>'; });
    s += "</g>";
    (shape.lines || []).forEach(function (d) {
      s += '<path d="' + d + '" fill="none" stroke="' + wood.seam + '" stroke-width="2.2" stroke-linecap="round"/>';
    });
    if (shape.slot) { s += '<path d="' + shape.slot + '" fill="none" stroke="' + wood.slot + '" stroke-width="4.5" stroke-linecap="round"/>'; }
    if (shape.eye) { s += '<circle cx="' + shape.eye[0] + '" cy="' + shape.eye[1] + '" r="3.2" fill="' + wood.slot + '"/>'; }
    // The polish: a light streak on the base and a glint on the bead.
    s += '<path d="M' + (57 - shape.w) + ' 86Q' + (50 - shape.w / 2) + ' 84.5 46 85M' + (59 - shape.w) + ' 79H42" fill="none" stroke="' +
      wood.shine + '" stroke-width="1.8" stroke-linecap="round" opacity="0.75"/></svg>';
    return s;
  }

  // ---------- Helpers ----------

  function make(tag, className, parent) {
    var el = document.createElement(tag);
    if (className) { el.className = className; }
    if (parent) { parent.appendChild(el); }
    return el;
  }
  function reducedMotion() {
    return !!(window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches);
  }
  function isDark(name) { return (FILES.indexOf(name.charAt(0)) + Number(name.charAt(1))) % 2 === 1; }
  function samePieces(a, b) {
    var keys = Object.keys(a);
    return keys.length === Object.keys(b).length && keys.every(function (k) { return a[k] === b[k]; });
  }

  // ---------- One board ----------

  function create(el, opts) {
    opts = opts || {};
    var readOnly = !!opts.readOnly;
    var pieces = {};
    var side = "w";       // the colour the player may move
    var view = "w";       // the colour at the bottom
    var enabled = !readOnly;
    var lastMove = null;
    var check = null;
    var hint = null;
    var selected = null;
    var targets = {};            // square -> legal move from the selected piece
    var focusIndex = 52;         // the one square that Tab reaches
    var drag = null;
    var chooser = null;
    var eatClick = false;        // set after a drag, so the click that follows it does nothing
    var cells = [];              // 64 squares, in screen order (top left first)

    el.textContent = "";
    el.classList.add("db-board");
    var grid = make("div", "db-grid", el);
    var fileLabels = null, rankLabels = null;

    if (readOnly) {
      el.classList.add("db-board--ro");
      el.setAttribute("role", "img");
      el.setAttribute("aria-label", opts.label || "Chess position");
    } else {
      grid.setAttribute("role", "grid");
      grid.setAttribute("aria-label", "Chess board. Arrow keys move, Enter selects, Escape cancels.");
      fileLabels = make("div", "db-files", el);
      rankLabels = make("div", "db-ranks", el);
      fileLabels.setAttribute("aria-hidden", "true");
      rankLabels.setAttribute("aria-hidden", "true");
    }

    for (var row = 0; row < 8; row++) {
      var rowEl = make("div", "db-row", grid);
      if (!readOnly) { rowEl.setAttribute("role", "row"); }
      for (var col = 0; col < 8; col++) {
        var button = make(readOnly ? "div" : "button", "db-sq", rowEl);
        if (!readOnly) {
          button.type = "button";
          button.setAttribute("role", "gridcell");
          button.setAttribute("data-index", String(row * 8 + col));
        }
        make("span", "db-hl", button);
        var holder = make("span", "db-piece", button);
        make("span", "db-mark", button);
        cells.push({ el: button, holder: holder, name: "", code: "" });
      }
    }

    function nameAt(index) {
      var r = Math.floor(index / 8), c = index % 8;
      return view === "w" ? FILES.charAt(c) + (8 - r) : FILES.charAt(7 - c) + (r + 1);
    }
    function indexOf(name) {
      var c = FILES.indexOf(name.charAt(0)), r = Number(name.charAt(1)) - 1;
      return view === "w" ? (7 - r) * 8 + c : r * 8 + (7 - c);
    }
    function cellOf(name) { return cells[indexOf(name)]; }

    function label(name) {
      var code = pieces[name];
      var text = name + ", " + (code ? COLOURS[code.charAt(0)] + " " + NAMES[code.charAt(1)] : "empty");
      if (name === selected) { text += ", selected"; }
      if (targets[name]) { text += targets[name].capture ? ", you can capture here" : ", you can move here"; }
      if (lastMove && (name === lastMove.from || name === lastMove.to)) { text += ", last move"; }
      if (name === check) { text += ", in check"; }
      if (hint && name === hint.from) { text += ", hint: move from here"; }
      if (hint && name === hint.to) { text += ", hint: move to here"; }
      return text;
    }

    function render() {
      cells.forEach(function (cell, index) {
        var name = nameAt(index);
        var code = pieces[name] || "";
        var target = targets[name];
        var cls = "db-sq db-sq--" + (isDark(name) ? "dark" : "light");
        if (cell.name !== name) {
          cell.name = name;
          cell.el.setAttribute("data-square", name);
          // Each dark square shows its own part of the grain picture, so neighbours never match.
          var f = FILES.indexOf(name.charAt(0)), r = Number(name.charAt(1));
          cell.el.style.setProperty("--db-gx", ((f * 37 + r * 23) % 101) + "%");
          cell.el.style.setProperty("--db-gy", ((f * 19 + r * 41) % 97) + "%");
        }
        if (cell.code !== code) {
          cell.code = code;
          cell.holder.innerHTML = code ? pieceSVG(code) : "";
        }
        if (lastMove && (name === lastMove.from || name === lastMove.to)) { cls += " db-sq--last"; }
        if (name === check) { cls += " db-sq--check"; }
        if (name === selected) { cls += " db-sq--selected"; }
        if (target) { cls += target.capture ? " db-sq--capture" : " db-sq--target"; }
        if (hint && name === hint.from) { cls += " db-sq--hintfrom"; }
        if (hint && name === hint.to) { cls += " db-sq--hintto"; }
        if (drag && drag.moving && name === drag.from) { cls += " db-sq--lifted"; }
        if (code && !readOnly && enabled && code.charAt(0) === side) { cls += " db-sq--mine"; }
        cell.el.className = cls;
        if (!readOnly) {
          cell.el.setAttribute("aria-label", label(name));
          cell.el.setAttribute("aria-selected", name === selected ? "true" : "false");
          cell.el.tabIndex = index === focusIndex ? 0 : -1;
        }
      });
    }

    function renderLabels() {
      if (readOnly) { return; }
      fileLabels.textContent = "";
      rankLabels.textContent = "";
      for (var i = 0; i < 8; i++) {
        make("span", "", fileLabels).textContent = FILES.charAt(view === "w" ? i : 7 - i);
        make("span", "", rankLabels).textContent = String(view === "w" ? 8 - i : i + 1);
      }
    }

    // ---------- Choosing and moving ----------

    function mayPick(name) {
      var code = pieces[name];
      return enabled && !chooser && !!code && code.charAt(0) === side;
    }

    function deselect() {
      selected = null;
      targets = {};
    }

    function select(name) {
      deselect();
      selected = name;
      var list = (opts.legalMoves && opts.legalMoves(name)) || [];
      list.forEach(function (move) { targets[move.to] = move; });
    }

    function tryMove(to) {
      var from = selected, move = targets[to];
      if (!from || !move) { return false; }
      if (move.promotion) {
        openChooser(from, to);
        return true;
      }
      finish(from, to, "");
      return true;
    }

    function finish(from, to, promotion) {
      deselect();
      render();
      if (opts.onMove) { opts.onMove(from, to, promotion); }
    }

    function activate(name) {
      if (!enabled || chooser) { return; }
      if (name === selected) {
        deselect();
      } else if (selected && targets[name]) {
        tryMove(name);
        return;
      } else if (mayPick(name)) {
        select(name);
      } else {
        deselect();
      }
      render();
    }

    // ---------- Promotion chooser ----------

    function openChooser(from, to) {
      var box = make("div", "db-promo", el);
      var panel = make("div", "db-promo-panel", box);
      panel.setAttribute("role", "dialog");
      panel.setAttribute("aria-label", "Choose a new piece for your pawn");
      make("p", "db-promo-title", panel).textContent = "Promote to";
      var buttons = [];
      PROMOTIONS.forEach(function (p) {
        var b = make("button", "db-promo-btn", panel);
        b.type = "button";
        b.setAttribute("data-promo", p);
        b.innerHTML = pieceSVG(side + p.toUpperCase());
        make("span", "", b).textContent = NAMES[p.toUpperCase()].replace(/^./, function (ch) { return ch.toUpperCase(); });
        b.addEventListener("click", function () {
          closeChooser(to);
          finish(from, to, p);
        });
        buttons.push(b);
      });
      var cancel = make("button", "db-promo-cancel", panel);
      cancel.type = "button";
      cancel.textContent = "Cancel";
      cancel.addEventListener("click", function () { cancelChooser(from); });
      buttons.push(cancel);
      box.addEventListener("click", function (event) {
        if (event.target === box) { cancelChooser(from); }
      });
      box.addEventListener("keydown", function (event) {
        var at = buttons.indexOf(document.activeElement);
        var step = 0;
        if (event.key === "Escape" || event.key === "Esc") {
          event.preventDefault();
          event.stopPropagation();   // so Escape does not also leave full screen
          cancelChooser(from);
          return;
        }
        if (event.key === "ArrowRight" || event.key === "ArrowDown") { step = 1; }
        if (event.key === "ArrowLeft" || event.key === "ArrowUp") { step = -1; }
        if (event.key === "Tab") { step = event.shiftKey ? -1 : 1; }
        if (step) {
          event.preventDefault();
          buttons[(at + step + buttons.length) % buttons.length].focus();
        }
      });
      chooser = box;
      buttons[0].focus();
    }

    function closeChooser(focusSquare) {
      if (!chooser) { return; }
      var hadFocus = chooser.contains(document.activeElement);
      el.removeChild(chooser);
      chooser = null;
      if (hadFocus && focusSquare) { focusCell(indexOf(focusSquare)); }
    }

    function cancelChooser(from) {
      closeChooser(from);
      deselect();
      render();
    }

    // ---------- Keyboard ----------

    function focusCell(index) {
      cells[focusIndex].el.tabIndex = -1;
      focusIndex = index;
      cells[index].el.tabIndex = 0;
      cells[index].el.focus();
    }

    function onKey(event) {
      var index = Number(event.target.getAttribute("data-index"));
      if (!event.target.hasAttribute("data-index") || event.altKey || event.ctrlKey || event.metaKey) { return; }
      var r = Math.floor(index / 8), c = index % 8, key = event.key;
      if (key === "ArrowUp") { r = Math.max(0, r - 1); }
      else if (key === "ArrowDown") { r = Math.min(7, r + 1); }
      else if (key === "ArrowLeft") { c = Math.max(0, c - 1); }
      else if (key === "ArrowRight") { c = Math.min(7, c + 1); }
      else if (key === "Home") { c = 0; }
      else if (key === "End") { c = 7; }
      else if ((key === "Escape" || key === "Esc") && selected) {
        event.preventDefault();
        event.stopPropagation();
        deselect();
        render();
        return;
      } else { return; }
      event.preventDefault();
      focusCell(r * 8 + c);
    }

    function onClick(event) {
      var target = event.target.closest(".db-sq");
      if (!target) { return; }
      if (eatClick) { eatClick = false; return; }
      var index = Number(target.getAttribute("data-index"));
      focusCell(index);
      activate(cells[index].name);
    }

    // ---------- Dragging ----------

    function squareAt(x, y) {
      var box = grid.getBoundingClientRect();
      var c = Math.floor((x - box.left) / box.width * 8);
      var r = Math.floor((y - box.top) / box.height * 8);
      return c >= 0 && c < 8 && r >= 0 && r < 8 ? nameAt(r * 8 + c) : null;
    }

    function moveGhost(x, y) {
      var box = el.getBoundingClientRect();
      var size = grid.getBoundingClientRect().width / 8;
      var lift = drag.touch ? size * 0.75 : size * 0.5;      // a finger would hide the piece, so lift it higher
      drag.ghost.style.width = drag.ghost.style.height = size * (drag.touch ? 1.35 : 1.1) + "px";
      var w = parseFloat(drag.ghost.style.width);
      drag.ghost.style.transform = "translate(" + (x - box.left - el.clientLeft - w / 2) + "px," + (y - box.top - el.clientTop - lift - (w - size) / 2) + "px)";
    }

    function setOver(name) {
      if (drag.over === name) { return; }
      if (drag.over) { cellOf(drag.over).el.classList.remove("db-sq--over"); }
      drag.over = name;
      if (name && targets[name]) { cellOf(name).el.classList.add("db-sq--over"); }
    }

    function onPointerDown(event) {
      var target = event.target.closest(".db-sq");
      eatClick = false;
      if (!target || drag || event.button > 0 || event.isPrimary === false) { return; }
      var name = cells[Number(target.getAttribute("data-index"))].name;
      if (!mayPick(name)) { return; }
      drag = { id: event.pointerId, from: name, x: event.clientX, y: event.clientY, touch: event.pointerType === "touch", moving: false, ghost: null, over: null };
      document.addEventListener("pointermove", onPointerMove);
      document.addEventListener("pointerup", onPointerUp);
      document.addEventListener("pointercancel", onPointerCancel);
    }

    function onPointerMove(event) {
      if (!drag || event.pointerId !== drag.id) { return; }
      if (!drag.moving) {
        if (Math.abs(event.clientX - drag.x) < DRAG_START && Math.abs(event.clientY - drag.y) < DRAG_START) { return; }
        drag.moving = true;
        select(drag.from);
        drag.ghost = make("div", "db-ghost", el);
        drag.ghost.setAttribute("aria-hidden", "true");
        drag.ghost.innerHTML = pieceSVG(pieces[drag.from]);
        render();
      }
      event.preventDefault();
      moveGhost(event.clientX, event.clientY);
      setOver(squareAt(event.clientX, event.clientY));
    }

    function endDrag() {
      if (!drag) { return; }
      document.removeEventListener("pointermove", onPointerMove);
      document.removeEventListener("pointerup", onPointerUp);
      document.removeEventListener("pointercancel", onPointerCancel);
      if (drag.ghost) { el.removeChild(drag.ghost); }
      if (drag.over) { cellOf(drag.over).el.classList.remove("db-sq--over"); }
      drag = null;
    }

    function onPointerUp(event) {
      if (!drag || event.pointerId !== drag.id) { return; }
      var moving = drag.moving, from = drag.from;
      var to = moving ? squareAt(event.clientX, event.clientY) : null;
      endDrag();
      if (!moving) { return; }                 // a tap: the click event does the work
      eatClick = true;
      setTimeout(function () { eatClick = false; }, 50);
      if (to && targets[to]) {
        dropped = from + to;                   // the piece is already there, so set() must not slide it again
        focusIndex = indexOf(to);
        tryMove(to);
      } else {
        if (to !== from) { deselect(); }       // illegal drop: the piece goes back
        render();
      }
    }

    function onPointerCancel(event) {
      if (!drag || event.pointerId !== drag.id) { return; }
      endDrag();
      deselect();
      render();
    }

    var dropped = "";

    function slide(from, to) {
      var cell = cellOf(to);
      if (!cell.holder.animate || reducedMotion()) { return; }
      var a = indexOf(from), b = indexOf(to);
      var dx = (a % 8 - b % 8) * 100, dy = (Math.floor(a / 8) - Math.floor(b / 8)) * 100;
      cell.el.classList.add("db-sq--sliding");
      var animation = cell.holder.animate(
        [{ transform: "translate(" + dx + "%," + dy + "%)" }, { transform: "translate(0,0)" }],
        { duration: SLIDE_MS, easing: "ease-out" });
      animation.onfinish = animation.oncancel = function () { cell.el.classList.remove("db-sq--sliding"); };
    }

    if (!readOnly) {
      grid.addEventListener("click", onClick);
      grid.addEventListener("keydown", onKey);
      grid.addEventListener("pointerdown", onPointerDown);
      grid.addEventListener("dragstart", function (event) { event.preventDefault(); });
      grid.addEventListener("contextmenu", function (event) { if (drag) { event.preventDefault(); } });
    }

    renderLabels();
    render();

    return {
      set: function (newPieces, state) {
        state = state || {};
        var changed = !samePieces(pieces, newPieces || {});
        pieces = {};
        Object.keys(newPieces || {}).forEach(function (k) { pieces[k] = newPieces[k]; });
        lastMove = state.lastMove || null;
        check = state.check || null;
        if (changed) {
          endDrag();
          closeChooser(lastMove && lastMove.to);
          deselect();
          hint = null;
        }
        render();
        if (changed && state.animate && lastMove && pieces[lastMove.to] && dropped !== lastMove.from + lastMove.to) {
          slide(lastMove.from, lastMove.to);
        }
        if (changed) { dropped = ""; }
      },
      // The colour the player moves, and shown at the bottom. setView turns the board without changing who moves.
      setSide: function (colour) {
        side = colour === "b" ? "b" : "w";
        this.setView(side);
      },
      setView: function (colour) {
        var next = colour === "b" ? "b" : "w";
        if (next === view) { render(); return; }
        var focused = cells[focusIndex].name;
        var hadFocus = !readOnly && grid.contains(document.activeElement);
        endDrag();
        closeChooser();
        deselect();
        view = next;
        focusIndex = indexOf(focused);
        renderLabels();
        render();
        if (hadFocus) { cells[focusIndex].el.focus(); }
      },
      setEnabled: function (on) {
        enabled = !readOnly && !!on;
        if (!readOnly) { grid.setAttribute("aria-disabled", enabled ? "false" : "true"); }
        if (!enabled) {
          endDrag();
          closeChooser();
          deselect();
        }
        render();
      },
      hint: function (from, to) {
        hint = { from: from, to: to };
        render();
      },
      clearHint: function () {
        hint = null;
        render();
      }
    };
  }

  window.DeepBlueBoard = { create: create, pieceSVG: pieceSVG };
})();
