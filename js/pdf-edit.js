/* Edit PDF (tools/edit-pdf.html). Adds text, pictures, drawings, a signature, highlights, white-out, shapes, ticks and crosses
   on top of the pages of a PDF, in the visitor's browser. Nothing is uploaded.

   How it works
   - PDF.js (js/vendor/pdfjs-6.5.438/) draws one page at a time on a <canvas>. It is loaded only when a file is chosen.
   - Everything the visitor adds is an "item" in a list for that page. Items are kept in page units (PDF points, measured from
     the top-left corner of the page as it is shown), so they keep their place when the page is drawn bigger or smaller.
   - Each item is shown as an element in a layer over the canvas (div.pe-item), so it can be selected, moved and resized.
   - Save PDF writes the items into the original file with pdf-lib (js/vendor/pdf-lib.min.js), as real text, shapes and pictures.

   This file registers the "edit" starter in window.PdfToolStarters; js/pdf-tools.js (loaded after it) shows the tool box and
   starts it, passing its shared helpers (progress panel, file reading). */
(function () {
  "use strict";
  var me = document.currentScript;
  var PDFJS = new URL("vendor/pdfjs-6.5.438/", me ? me.src : location.href).href;   // folder of the PDF.js files

  var FONT_CSS = { sans: "Helvetica, Arial, 'Liberation Sans', sans-serif", serif: "'Times New Roman', Times, 'Liberation Serif', serif",
                   mono: "'Courier New', Courier, 'Liberation Mono', monospace" };
  // Where the first baseline sits below the top of a text box, in ems, for a line height of 1.2 (from each font's ascent and descent).
  var BASELINE = { sans: 0.947, serif: 0.938, mono: 0.867 };
  var LINE = 1.2;
  var PDF_FONT = { sans: ["Helvetica", "HelveticaBold"], serif: ["TimesRoman", "TimesRomanBold"], mono: ["Courier", "CourierBold"] };

  // Settings for each kind of item. The options row shows the ones that apply and changes the selected item too.
  var PALETTES = { normal: ["#000000", "#1d4ed8", "#dc2626", "#15803d"], highlight: ["#fde047", "#86efac", "#93c5fd", "#f9a8d4"],
                   whiteout: ["#ffffff", "#000000"] };
  var SETTINGS = {
    text: { color: "#000000", size: 14, font: "sans", bold: false },
    draw: { color: "#1d4ed8", size: 2 },
    sign: { color: "#000000" },
    highlight: { color: "#fde047" },
    whiteout: { color: "#ffffff" },
    shape: { color: "#dc2626", size: 2 },
    tick: { color: "#15803d", size: 24 },
    cross: { color: "#dc2626", size: 24 }
  };
  var SIZE_LISTS = { text: [8, 10, 11, 12, 14, 16, 18, 24, 32, 48], line: [1, 2, 3, 5, 8], mark: [12, 16, 24, 32, 48] };
  // Which settings each mode, or each type of item, uses; and which options it shows.
  var KEY_OF = { text: "text", draw: "draw", path: "draw", sign: "sign", highlight: "highlight", whiteout: "whiteout", box: "shape",
                 ellipse: "shape", line: "shape", arrow: "shape", tick: "tick", cross: "cross" };
  var OPTS_OF = { text: ["color", "size", "font", "bold"], draw: ["color", "size"], sign: ["color"], highlight: ["color"],
                  whiteout: ["color"], shape: ["color", "size"], tick: ["color", "size"], cross: ["color", "size"] };
  var HINTS = {
    select: "Click something you have added to select it. Drag it to move it, or drag the small square to resize it.",
    text: "Click on the page where you want the text, then type. Click text you have added to change it.",
    draw: "Hold down and drag to draw.",
    highlight: "Drag across the words you want to highlight.",
    whiteout: "Drag over the part of the page you want to cover.",
    box: "Drag to draw a box.", ellipse: "Drag to draw a circle or oval.",
    line: "Drag from where the line starts to where it ends.", arrow: "Drag from the start of the arrow to its point.",
    tick: "Click to add a tick. Click again to add more.", cross: "Click to add a cross. Click again to add more."
  };
  var DRAG_MODES = { draw: 1, highlight: 1, whiteout: 1, box: 1, ellipse: 1, line: 1, arrow: 1 };  // pressing the page starts a new item
  var RECT_TYPES = { highlight: 1, whiteout: 1, box: 1, ellipse: 1, image: 1 };

  window.PdfToolStarters = window.PdfToolStarters || {};
  window.PdfToolStarters.edit = start;

  var pdfjsPromise = null;
  function loadPdfJs() {
    if (!pdfjsPromise) {
      pdfjsPromise = import(PDFJS + "pdf.min.mjs").then(function (lib) {
        lib.GlobalWorkerOptions.workerSrc = PDFJS + "pdf.worker.min.mjs";
        return lib;
      });
      pdfjsPromise.catch(function () { pdfjsPromise = null; });   // allow another try after a network problem
    }
    return pdfjsPromise;
  }

  function start(box, h) {
    var $ = function (sel) { return box.querySelector(sel); };
    var input = $("[data-input]"), pick = $("[data-pick]"), drop = $("[data-drop]");
    var editor = $("[data-editor]"), toolBar = $("[data-tools]"), optionsRow = $("[data-options]");
    var swatchBox = $("[data-swatches]"), colourInput = $("[data-colour]"), sizeSelect = $("[data-size]");
    var fontSelect = $("[data-font]"), boldBox = $("[data-bold]"), undoBtn = $("[data-undo]"), deleteBtn = $("[data-delete]");
    var hint = $("[data-hint]"), prevBtn = $("[data-prev]"), nextBtn = $("[data-next]"), pageNoText = $("[data-page-no]");
    var stage = $("[data-stage]"), pageEl = $("[data-page]"), canvas = $("[data-canvas]"), layer = $("[data-layer]");
    var imageInput = $("[data-image-input]"), run = $("[data-run]"), clear = $("[data-clear]");
    var status = $("[data-status]"), result = $("[data-result]"), link = $("[data-download]");
    var dialog = $("[data-sign-dialog]"), pad = $("[data-sign-pad]");
    var progress = h.makeProgress(box);

    var fileName = "", pdfBytes = null, pdfDoc = null, pageCount = 0, pageNo = 0;
    var pages = [];        // pages[n] = list of items on page n
    var sizes = [];        // sizes[n] = { w, h } of page n in page units
    var images = {};       // picture id -> { kind: "png"|"jpg", bytes, url, w, h }
    var history = [];      // earlier states of `pages`, as JSON, for Undo
    var scale = 1, mode = "select", selected = null, editing = null, editBefore = null;
    var drag = null, nextId = 1, busy = false, dirty = false, downloadUrl = null, renderTask = null, renderToken = 0;

    // ---------- small helpers ----------
    function snapshot() { return JSON.stringify(pages); }
    function pushHistory(state) {
      history.push(state || snapshot());
      if (history.length > 60) history.shift();
      changed();
    }
    function changed() {
      dirty = true;
      hideResult();
      undoBtn.disabled = !history.length;
    }
    function items() { return pages[pageNo]; }
    function findItem(id) {
      var list = items();
      for (var i = 0; i < list.length; i++) if (String(list[i].id) === String(id)) return list[i];
      return null;
    }
    function hexToRgb(hex) {
      var n = parseInt(hex.slice(1), 16);
      return PDFLib.rgb(((n >> 16) & 255) / 255, ((n >> 8) & 255) / 255, (n & 255) / 255);
    }
    function toPage(e) {   // pointer position in page units
      var r = layer.getBoundingClientRect();
      return { x: (e.clientX - r.left) / scale, y: (e.clientY - r.top) / scale };
    }
    function settingsKey(m) { return KEY_OF[m] || null; }
    function hideResult() {
      result.hidden = true;
      if (downloadUrl) { URL.revokeObjectURL(downloadUrl); downloadUrl = null; }
    }

    // ---------- shapes as SVG path data (used on screen and in the saved PDF) ----------
    function arrowPath(it) {
      var a = Math.atan2(it.y2 - it.y1, it.x2 - it.x1), len = Math.max(8, it.size * 4);
      var p1 = [it.x2 - len * Math.cos(a - 0.45), it.y2 - len * Math.sin(a - 0.45)];
      var p2 = [it.x2 - len * Math.cos(a + 0.45), it.y2 - len * Math.sin(a + 0.45)];
      return "M" + it.x1 + " " + it.y1 + "L" + it.x2 + " " + it.y2 + "M" + p1[0] + " " + p1[1] + "L" + it.x2 + " " + it.y2 + "L" + p2[0] + " " + p2[1];
    }
    function markPath(it) {
      var s = it.size, x = it.x, y = it.y;
      if (it.type === "tick") return "M" + (x + 0.12 * s) + " " + (y + 0.55 * s) + "L" + (x + 0.4 * s) + " " + (y + 0.82 * s) + "L" + (x + 0.9 * s) + " " + (y + 0.18 * s);
      return "M" + (x + 0.18 * s) + " " + (y + 0.18 * s) + "L" + (x + 0.82 * s) + " " + (y + 0.82 * s) + "M" + (x + 0.82 * s) + " " + (y + 0.18 * s) + "L" + (x + 0.18 * s) + " " + (y + 0.82 * s);
    }
    function linePath(points) {
      return points.map(function (p, i) { return (i ? "L" : "M") + p[0] + " " + p[1]; }).join("");
    }
    // The box an item covers, in page units (with room for its line width).
    function bounds(it) {
      if (it.type === "text") return { x: it.x, y: it.y, w: it.w || 0, h: it.h || 0 };
      if (RECT_TYPES[it.type]) return { x: it.x, y: it.y, w: it.w, h: it.h };
      if (it.type === "tick" || it.type === "cross") return { x: it.x, y: it.y, w: it.size, h: it.size };
      var pts = it.type === "path" ? it.points : [[it.x1, it.y1], [it.x2, it.y2]];
      var xs = pts.map(function (p) { return p[0]; }), ys = pts.map(function (p) { return p[1]; });
      var pad = it.type === "arrow" ? Math.max(8, it.size * 4) : it.size / 2 + 1;
      var x = Math.min.apply(null, xs) - pad, y = Math.min.apply(null, ys) - pad;
      return { x: x, y: y, w: Math.max.apply(null, xs) + pad - x, h: Math.max.apply(null, ys) + pad - y };
    }

    // ---------- drawing items on screen ----------
    var SVGNS = "http://www.w3.org/2000/svg";
    function svgEl(name, attrs) {
      var el = document.createElementNS(SVGNS, name);
      Object.keys(attrs).forEach(function (k) { el.setAttribute(k, attrs[k]); });
      return el;
    }
    function elFor(it) { return layer.querySelector('.pe-item[data-id="' + it.id + '"]'); }

    function drawItem(it) {
      var el = elFor(it);
      if (!el) {
        el = document.createElement("div");
        el.className = "pe-item pe-item--" + it.type;
        el.setAttribute("data-id", it.id);
        layer.appendChild(el);
      }
      var s = scale;
      if (it.type === "text") {
        var span = el.firstChild;
        if (!span) {
          span = document.createElement("span");
          span.className = "pe-text";
          span.setAttribute("role", "textbox");
          span.setAttribute("aria-label", "Text on the page");
          span.setAttribute("aria-multiline", "true");
          span.textContent = it.text;
          el.appendChild(span);
        }
        if (editing !== it && span.textContent !== it.text) span.textContent = it.text;
        el.style.left = it.x * s + "px"; el.style.top = it.y * s + "px";
        span.style.fontFamily = FONT_CSS[it.font];
        span.style.fontWeight = it.bold ? "700" : "400";
        span.style.fontSize = it.size * s + "px";
        span.style.color = it.color;
        it.w = span.offsetWidth / s;   // measured, so the saved text and the selection box use the size shown
        it.h = span.offsetHeight / s;
      } else {
        var b = bounds(it);
        el.style.left = b.x * s + "px"; el.style.top = b.y * s + "px";
        el.style.width = b.w * s + "px"; el.style.height = b.h * s + "px";
        if (it.type === "image") {
          if (!el.firstChild) {
            var img = document.createElement("img");
            img.alt = "";
            img.draggable = false;
            img.src = images[it.img].url;
            el.appendChild(img);
          }
        } else if (it.type === "highlight" || it.type === "whiteout") {
          el.style.background = it.color;
        } else {
          el.textContent = "";
          var svg = svgEl("svg", { viewBox: b.x + " " + b.y + " " + b.w + " " + b.h, "aria-hidden": "true" });
          var common = { fill: "none", stroke: it.color, "stroke-width": it.size, "stroke-linecap": "round", "stroke-linejoin": "round" };
          var shape;
          if (it.type === "box") {
            shape = svgEl("rect", { x: it.x, y: it.y, width: it.w, height: it.h });
          } else if (it.type === "ellipse") {
            shape = svgEl("ellipse", { cx: it.x + it.w / 2, cy: it.y + it.h / 2, rx: it.w / 2, ry: it.h / 2 });
          } else {
            var d = it.type === "path" ? linePath(it.points) : it.type === "arrow" ? arrowPath(it)
              : it.type === "line" ? "M" + it.x1 + " " + it.y1 + "L" + it.x2 + " " + it.y2 : markPath(it);
            if (it.type === "tick" || it.type === "cross") common["stroke-width"] = it.size * 0.12;
            shape = svgEl("path", { d: d });
            // A wider see-through copy of thin lines, so they are easy to press.
            if (it.type !== "tick" && it.type !== "cross") {
              svg.appendChild(svgEl("path", { d: d, class: "pe-hit", fill: "none", stroke: "transparent", "stroke-width": it.size + 14 / s }));
            }
          }
          Object.keys(common).forEach(function (k) { shape.setAttribute(k, common[k]); });
          svg.insertBefore(shape, svg.firstChild);
          el.appendChild(svg);
        }
      }
      el.classList.toggle("is-selected", selected === it);
    }

    function drawAll() {
      layer.textContent = "";
      items().forEach(drawItem);
      drawHandles();
    }

    // The small squares for resizing the selected item.
    function drawHandles() {
      Array.prototype.forEach.call(layer.querySelectorAll(".pe-handle"), function (n) { n.remove(); });
      Array.prototype.forEach.call(layer.querySelectorAll(".pe-item.is-selected"), function (n) { n.classList.remove("is-selected"); });
      if (!selected) return;
      var el = elFor(selected);
      if (el) el.classList.add("is-selected");
      var spots = [];
      if (selected.type === "line" || selected.type === "arrow") {
        spots = [["p1", selected.x1, selected.y1], ["p2", selected.x2, selected.y2]];
      } else if (selected.type !== "text") {
        var b = bounds(selected);
        spots = [["se", b.x + b.w, b.y + b.h]];
      }
      spots.forEach(function (sp) {
        var hd = document.createElement("span");
        hd.className = "pe-handle";
        hd.setAttribute("data-handle", sp[0]);
        hd.style.left = sp[1] * scale + "px";
        hd.style.top = sp[2] * scale + "px";
        layer.appendChild(hd);
      });
    }

    function select(it) {
      if (editing && editing !== it) stopEditing();
      selected = it;
      deleteBtn.disabled = !it;
      drawHandles();
      updateOptions();
    }

    // ---------- text editing ----------
    function startEditing(it, atEnd) {
      var el = elFor(it), span = el && el.firstChild;
      if (!span) return;
      if (editing !== it) {
        if (editing) stopEditing();
        editing = it;
        if (!editBefore) editBefore = { state: snapshot(), text: it.text };
        try { span.contentEditable = "plaintext-only"; } catch (err) { /* older browsers */ }
        if (span.contentEditable !== "plaintext-only") span.contentEditable = "true";
        el.classList.add("is-editing");
      }
      span.focus();
      if (atEnd) {
        var range = document.createRange();
        range.selectNodeContents(span);
        range.collapse(false);
        var sel = window.getSelection();
        sel.removeAllRanges();
        sel.addRange(range);
      }
    }
    function stopEditing() {
      var it = editing;
      if (!it) return;
      editing = null;
      var el = elFor(it), span = el && el.firstChild;
      if (span) { span.contentEditable = "false"; el.classList.remove("is-editing"); }
      var before = editBefore;
      editBefore = null;
      if (!it.text.trim()) {   // empty text is removed
        pages[pageNo] = items().filter(function (x) { return x !== it; });
        if (el) el.remove();
        if (selected === it) select(null);
        if (!before.isNew) pushHistory(before.state);
        return;
      }
      if (before.isNew || before.text !== it.text) pushHistory(before.state);
    }
    layer.addEventListener("input", function (e) {
      if (!editing) return;
      var span = e.target.closest(".pe-text");
      if (!span) return;
      editing.text = span.innerText.replace(/\r/g, "").replace(/\t/g, "    ").replace(/\n$/, "");
      editing.w = span.offsetWidth / scale;
      editing.h = span.offsetHeight / scale;
      hideResult();
    });
    layer.addEventListener("focusout", function (e) {
      if (editing && e.target.closest && e.target.closest(".pe-text")) setTimeout(function () {
        if (editing && !layer.contains(document.activeElement)) stopEditing();
      }, 0);
    });

    // ---------- pointer: add, select, move and resize ----------
    function addItem(it) {
      it.id = nextId++;
      items().push(it);
      drawItem(it);
      return it;
    }

    layer.addEventListener("pointerdown", function (e) {
      if (busy || (e.pointerType === "mouse" && e.button !== 0)) return;
      var pt = toPage(e);
      var handle = e.target.closest("[data-handle]");
      var el = e.target.closest(".pe-item");
      var it = el && findItem(el.getAttribute("data-id"));
      if (it && editing === it) return;   // clicking inside the text being edited moves the caret
      if (handle && selected) {
        drag = { kind: "resize", handle: handle.getAttribute("data-handle"), start: pt, orig: JSON.parse(JSON.stringify(selected)),
                 before: snapshot(), moved: false };
      } else if (it && !DRAG_MODES[mode]) {
        select(it);
        drag = { kind: "move", start: pt, orig: JSON.parse(JSON.stringify(it)), before: snapshot(), moved: false, x0: e.clientX, y0: e.clientY };
      } else if (mode === "text") {
        if (editing) { stopEditing(); }
        var before = snapshot();
        var st = SETTINGS.text;
        var t = addItem({ type: "text", x: pt.x, y: pt.y - st.size * 0.6, text: "", size: st.size, font: st.font, bold: st.bold, color: st.color });
        editBefore = { state: before, text: "", isNew: true };
        select(t);
        e.preventDefault();
        startEditing(t, true);
        return;
      } else if (mode === "tick" || mode === "cross") {
        var ms = SETTINGS[mode];
        pushHistory();
        select(addItem({ type: mode, x: pt.x - ms.size / 2, y: pt.y - ms.size / 2, size: ms.size, color: ms.color }));
        e.preventDefault();
        return;
      } else if (DRAG_MODES[mode]) {
        var key = settingsKey(mode), set = SETTINGS[key], created;
        if (mode === "draw") created = { type: "path", points: [[pt.x, pt.y]], color: set.color, size: set.size };
        else if (mode === "line" || mode === "arrow") created = { type: mode, x1: pt.x, y1: pt.y, x2: pt.x, y2: pt.y, color: set.color, size: set.size };
        else created = { type: mode, x: pt.x, y: pt.y, w: 0, h: 0, color: set.color, size: set.size || 0 };
        if (selected) select(null);
        drag = { kind: "create", start: pt, before: snapshot(), item: addItem(created) };
      } else {
        if (editing) stopEditing();
        if (selected) select(null);
        return;   // pressing an empty part of the page in Select mode: let the page scroll on touch screens
      }
      e.preventDefault();
      try { layer.setPointerCapture(e.pointerId); } catch (err) { /* ignore */ }
    });

    layer.addEventListener("pointermove", function (e) {
      if (!drag) return;
      var pt = toPage(e), dx = pt.x - drag.start.x, dy = pt.y - drag.start.y;
      var it, o = drag.orig;
      if (drag.kind === "create") {
        it = drag.item;
        if (it.type === "path") {
          var last = it.points[it.points.length - 1];
          if (Math.abs(pt.x - last[0]) + Math.abs(pt.y - last[1]) < 1.5 / scale) return;
          it.points.push([Math.round(pt.x * 100) / 100, Math.round(pt.y * 100) / 100]);
        } else if (it.type === "line" || it.type === "arrow") {
          it.x2 = pt.x; it.y2 = pt.y;
        } else {
          it.x = Math.min(pt.x, drag.start.x); it.y = Math.min(pt.y, drag.start.y);
          it.w = Math.abs(dx); it.h = Math.abs(dy);
        }
        drawItem(it);
        return;
      }
      it = selected;
      if (!it) return;
      if (drag.kind === "move") {
        if (!drag.moved && Math.abs(e.clientX - drag.x0) + Math.abs(e.clientY - drag.y0) < 4) return;   // a click, not a drag yet
        drag.moved = true;
        moveTo(it, o, dx, dy);
      } else {
        drag.moved = true;
        resize(it, o, drag.handle, dx, dy);
      }
      drawItem(it);
      drawHandles();
    });

    function moveTo(it, o, dx, dy) {
      if (it.type === "path") it.points = o.points.map(function (p) { return [p[0] + dx, p[1] + dy]; });
      else if (it.type === "line" || it.type === "arrow") { it.x1 = o.x1 + dx; it.y1 = o.y1 + dy; it.x2 = o.x2 + dx; it.y2 = o.y2 + dy; }
      else { it.x = o.x + dx; it.y = o.y + dy; }
    }
    function resize(it, o, handle, dx, dy) {
      if (handle === "p1") { it.x1 = o.x1 + dx; it.y1 = o.y1 + dy; return; }
      if (handle === "p2") { it.x2 = o.x2 + dx; it.y2 = o.y2 + dy; return; }
      if (it.type === "tick" || it.type === "cross") { it.size = Math.max(8, o.size + Math.max(dx, dy)); return; }
      if (it.type === "path") {
        var b = bounds(o), sx = Math.max(0.1, (b.w + dx) / b.w), sy = Math.max(0.1, (b.h + dy) / b.h);
        it.points = o.points.map(function (p) { return [b.x + (p[0] - b.x) * sx, b.y + (p[1] - b.y) * sy]; });
        return;
      }
      it.w = Math.max(4, o.w + dx);
      it.h = it.type === "image" ? it.w * o.h / o.w : Math.max(4, o.h + dy);   // pictures keep their shape
    }

    function endDrag() {
      var d = drag;
      drag = null;
      if (!d) return;
      if (d.kind === "create") {
        var it = d.item, tiny;
        if (it.type === "path") { if (it.points.length === 1) it.points.push([it.points[0][0] + 0.01, it.points[0][1]]); }   // a dot
        else if (it.type === "line" || it.type === "arrow") tiny = Math.abs(it.x2 - it.x1) + Math.abs(it.y2 - it.y1) < 3;
        else tiny = it.w < 3 || it.h < 3;
        if (tiny) {   // a click with no drag: nothing is added
          pages[pageNo] = items().filter(function (x) { return x !== it; });
          var el = elFor(it);
          if (el) el.remove();
          return;
        }
        pushHistory(d.before);
        drawItem(it);
        return;
      }
      if (d.moved) { pushHistory(d.before); return; }
      if (d.kind === "move" && selected && selected.type === "text") startEditing(selected, true);   // a click on text: edit it
    }
    layer.addEventListener("pointerup", endDrag);
    layer.addEventListener("pointercancel", endDrag);
    layer.addEventListener("lostpointercapture", function () { if (drag) endDrag(); });

    // ---------- toolbar and options ----------
    function setMode(m) {
      if (editing) stopEditing();
      if (m === "sign") { openSignature(); m = "select"; }
      else if (m === "image") { imageInput.value = ""; imageInput.click(); m = "select"; }
      mode = m;
      Array.prototype.forEach.call(toolBar.querySelectorAll("[data-mode]"), function (b) {
        b.setAttribute("aria-pressed", b.getAttribute("data-mode") === m ? "true" : "false");
      });
      if (DRAG_MODES[m] || m === "text" || m === "tick" || m === "cross") select(null);
      layer.setAttribute("data-mode", m);
      hint.textContent = HINTS[m] || "";
      updateOptions();
    }
    toolBar.addEventListener("click", function (e) {
      var b = e.target.closest("[data-mode]");
      if (b && !busy) setMode(b.getAttribute("data-mode"));
    });

    // The options row shows the settings of the selected item, or of the tool in use.
    function context() {
      if (selected && selected.type !== "image") return { key: KEY_OF[selected.type], item: selected };
      if (mode !== "select") return { key: settingsKey(mode), item: null };
      return { key: null, item: null };
    }
    function updateOptions() {
      var c = context(), shown = c.key ? OPTS_OF[c.key] : [];
      var values = c.item || (c.key && SETTINGS[c.key]) || {};
      Array.prototype.forEach.call(optionsRow.querySelectorAll("[data-opt]"), function (o) {
        o.hidden = shown.indexOf(o.getAttribute("data-opt")) < 0;
      });
      if (!c.key) return;
      var palette = PALETTES[c.key] || PALETTES.normal;
      swatchBox.textContent = "";
      palette.forEach(function (col) {
        var b = document.createElement("button");
        b.type = "button";
        b.className = "pe-swatch";
        b.style.background = col;
        b.setAttribute("data-colour", col);
        b.setAttribute("aria-label", "Colour " + col);
        b.setAttribute("aria-pressed", values.color === col ? "true" : "false");
        swatchBox.appendChild(b);
      });
      colourInput.value = values.color || "#000000";
      if (shown.indexOf("size") >= 0) {
        var list = c.key === "text" ? SIZE_LISTS.text : (c.key === "tick" || c.key === "cross") ? SIZE_LISTS.mark : SIZE_LISTS.line;
        var size = Math.round(values.size * 10) / 10;
        if (list.indexOf(size) < 0) list = list.concat([size]).sort(function (a, b) { return a - b; });
        sizeSelect.textContent = "";
        list.forEach(function (n) {
          var op = document.createElement("option");
          op.value = n;
          op.textContent = c.key === "text" ? n + " pt" : (c.key === "tick" || c.key === "cross") ? n + " pt" : n + " pt line";
          sizeSelect.appendChild(op);
        });
        sizeSelect.value = String(size);
      }
      if (shown.indexOf("font") >= 0) fontSelect.value = values.font;
      if (shown.indexOf("bold") >= 0) boldBox.checked = !!values.bold;
    }
    // Change a setting: it is kept for the next item, and the selected item changes too.
    function applyOption(name, value) {
      var c = context();
      if (!c.key) return;
      SETTINGS[c.key][name] = value;
      if (c.item) {
        if (c.item[name] === value) return;
        var keepEditing = editing === c.item;
        pushHistory();
        c.item[name] = value;
        drawItem(c.item);
        drawHandles();
        if (keepEditing) startEditing(c.item, false);
      }
      updateOptions();
    }
    swatchBox.addEventListener("click", function (e) {
      var b = e.target.closest("[data-colour]");
      if (b) applyOption("color", b.getAttribute("data-colour"));
    });
    colourInput.addEventListener("change", function () { applyOption("color", colourInput.value); });
    sizeSelect.addEventListener("change", function () { applyOption("size", parseFloat(sizeSelect.value)); });
    fontSelect.addEventListener("change", function () { applyOption("font", fontSelect.value); });
    boldBox.addEventListener("change", function () { applyOption("bold", boldBox.checked); });
    // Pressing an option button must not end text editing first (the text keeps the focus where it can).
    optionsRow.addEventListener("pointerdown", function (e) {
      if (editing && e.target.closest(".pe-swatch")) e.preventDefault();
    });

    function deleteSelected() {
      if (!selected) return;
      var it = selected;
      if (editing === it) { editing = null; editBefore = null; }
      pushHistory();
      pages[pageNo] = items().filter(function (x) { return x !== it; });
      select(null);
      drawAll();
    }
    deleteBtn.addEventListener("click", deleteSelected);

    function undo() {
      if (!history.length) return;
      if (editing) stopEditing();
      pages = JSON.parse(history.pop());
      selected = null;
      deleteBtn.disabled = true;
      undoBtn.disabled = !history.length;
      hideResult();
      drawAll();
      updateOptions();
    }
    undoBtn.addEventListener("click", undo);

    document.addEventListener("keydown", function (e) {
      if (editor.hidden || busy || (dialog && dialog.open)) return;
      var tag = e.target.tagName;
      var typing = editing || tag === "INPUT" || tag === "SELECT" || tag === "TEXTAREA" || e.target.isContentEditable;
      if ((e.ctrlKey || e.metaKey) && !e.shiftKey && e.key.toLowerCase() === "z" && !typing) { e.preventDefault(); undo(); return; }
      if (e.key === "Escape") {
        if (editing) { stopEditing(); return; }
        if (selected) select(null);
        return;
      }
      if (typing || !selected) return;
      if (e.key === "Delete" || e.key === "Backspace") { e.preventDefault(); deleteSelected(); return; }
      var step = e.shiftKey ? 10 : 1, move = { ArrowLeft: [-step, 0], ArrowRight: [step, 0], ArrowUp: [0, -step], ArrowDown: [0, step] }[e.key];
      if (move) {
        e.preventDefault();
        pushHistory();
        moveTo(selected, JSON.parse(JSON.stringify(selected)), move[0], move[1]);
        drawItem(selected);
        drawHandles();
      }
    });

    // ---------- pages ----------
    function fitScale(w) {
      var cs = window.getComputedStyle(stage);
      var room = (stage.clientWidth - parseFloat(cs.paddingLeft) - parseFloat(cs.paddingRight)) || 600;   // inside the grey border
      return Math.min(room / w, 1.75);
    }
    function showPage(n) {
      if (editing) stopEditing();
      selected = null;
      deleteBtn.disabled = true;
      pageNo = n;
      prevBtn.disabled = n === 0;
      nextBtn.disabled = n >= pageCount - 1;
      pageNoText.textContent = "Page " + (n + 1) + " of " + pageCount;
      return renderPage();
    }
    function renderPage() {
      var token = ++renderToken;
      return pdfDoc.getPage(pageNo + 1).then(function (page) {
        if (token !== renderToken) return;
        var base = page.getViewport({ scale: 1 });
        sizes[pageNo] = { w: base.width, h: base.height };
        scale = fitScale(base.width);
        var ratio = Math.min(window.devicePixelRatio || 1, 2);
        var vp = page.getViewport({ scale: scale * ratio });
        if (renderTask) renderTask.cancel();
        canvas.width = Math.floor(vp.width);
        canvas.height = Math.floor(vp.height);
        pageEl.style.width = base.width * scale + "px";
        pageEl.style.height = base.height * scale + "px";
        drawAll();
        updateOptions();
        renderTask = page.render({ canvas: canvas, canvasContext: canvas.getContext("2d"), viewport: vp });
        return renderTask.promise.catch(function (err) {
          if (!err || err.name !== "RenderingCancelledException") status.textContent = "This page could not be shown.";
        });
      });
    }
    prevBtn.addEventListener("click", function () { if (pageNo > 0) showPage(pageNo - 1); });
    nextBtn.addEventListener("click", function () { if (pageNo < pageCount - 1) showPage(pageNo + 1); });
    var resizeTimer = null, lastWidth = 0;
    window.addEventListener("resize", function () {
      if (!pdfDoc || editor.hidden) return;
      clearTimeout(resizeTimer);
      resizeTimer = setTimeout(function () {
        if (stage.clientWidth !== lastWidth) { lastWidth = stage.clientWidth; renderPage(); }
      }, 200);
    });

    // Where to put a new picture or signature: the middle of the part of the page that is on screen.
    function visibleCentre() {
      var r = pageEl.getBoundingClientRect(), sz = sizes[pageNo];
      var top = Math.max(r.top, 0), bottom = Math.min(r.bottom, window.innerHeight);
      var cy = bottom > top ? ((top + bottom) / 2 - r.top) / scale : sz.h / 2;
      return { x: sz.w / 2, y: Math.min(Math.max(cy, 0), sz.h) };
    }
    function placePicture(id, widthPt) {
      var pic = images[id], sz = sizes[pageNo];
      var w = Math.min(widthPt, sz.w * 0.6), hgt = w * pic.h / pic.w;
      if (hgt > sz.h * 0.6) { hgt = sz.h * 0.6; w = hgt * pic.w / pic.h; }
      var c = visibleCentre();
      pushHistory();
      setMode("select");
      select(addItem({ type: "image", img: id, x: c.x - w / 2, y: Math.max(0, c.y - hgt / 2), w: w, h: hgt }));
    }

    // ---------- pictures ----------
    var imageCount = 0;
    function addPicture(bytes, kind, url, w, hgt, widthPt) {
      var id = "img" + (++imageCount);
      images[id] = { kind: kind, bytes: bytes, url: url, w: w, h: hgt };
      placePicture(id, widthPt);
    }
    function loadImage(url) {
      return new Promise(function (resolve, reject) {
        var img = new Image();
        img.onload = function () { resolve(img); };
        img.onerror = reject;
        img.src = url;
      });
    }
    function canvasToPng(c) {
      return new Promise(function (resolve) { c.toBlob(resolve, "image/png"); }).then(function (blob) {
        return blob.arrayBuffer().then(function (buf) { return { bytes: new Uint8Array(buf), url: URL.createObjectURL(blob) }; });
      });
    }
    imageInput.addEventListener("change", function () {
      var file = imageInput.files && imageInput.files[0];
      if (!file) return;
      var url = URL.createObjectURL(file);
      loadImage(url).then(function (img) {
        var kind = file.type === "image/png" ? "png" : file.type === "image/jpeg" ? "jpg" : null;
        if (kind) {
          return h.readBytes(file).then(function (buf) {
            addPicture(new Uint8Array(buf), kind, url, img.naturalWidth, img.naturalHeight, img.naturalWidth * 0.75);
          });
        }
        // WebP and GIF pictures are turned into PNG, which every PDF reader can show.
        var c = document.createElement("canvas");
        c.width = img.naturalWidth; c.height = img.naturalHeight;
        c.getContext("2d").drawImage(img, 0, 0);
        URL.revokeObjectURL(url);
        return canvasToPng(c).then(function (png) { addPicture(png.bytes, "png", png.url, c.width, c.height, c.width * 0.75); });
      }).catch(function () {
        status.textContent = file.name + " could not be opened as a picture.";
      });
    });

    // ---------- signature ----------
    var padCtx = pad.getContext("2d"), padDrawing = false, padInk = false, padLast = null;
    function padPoint(e) {
      var r = pad.getBoundingClientRect();
      return [(e.clientX - r.left) * pad.width / r.width, (e.clientY - r.top) * pad.height / r.height];
    }
    function clearPad() { padCtx.clearRect(0, 0, pad.width, pad.height); padInk = false; }
    pad.addEventListener("pointerdown", function (e) {
      e.preventDefault();
      padDrawing = true;
      padLast = padPoint(e);
      padCtx.strokeStyle = SETTINGS.sign.color;
      padCtx.lineWidth = 4;
      padCtx.lineCap = "round";
      padCtx.lineJoin = "round";
      padCtx.beginPath();
      padCtx.arc(padLast[0], padLast[1], 2, 0, Math.PI * 2);
      padCtx.fillStyle = SETTINGS.sign.color;
      padCtx.fill();
      padInk = true;
      try { pad.setPointerCapture(e.pointerId); } catch (err) { /* ignore */ }
    });
    pad.addEventListener("pointermove", function (e) {
      if (!padDrawing) return;
      var p = padPoint(e);
      padCtx.beginPath();
      padCtx.moveTo(padLast[0], padLast[1]);
      padCtx.lineTo(p[0], p[1]);
      padCtx.stroke();
      padLast = p;
    });
    ["pointerup", "pointercancel"].forEach(function (n) { pad.addEventListener(n, function () { padDrawing = false; }); });
    function openSignature() {
      if (!dialog.showModal) { status.textContent = "Your browser cannot show the signature box. Use the Draw tool to sign instead."; return; }
      dialog.showModal();
    }
    // Ink colour: changing it recolours what is already drawn.
    function setInk(col) {
      SETTINGS.sign.color = col;
      Array.prototype.forEach.call(dialog.querySelectorAll("[data-ink]"), function (b) {
        b.setAttribute("aria-pressed", b.getAttribute("data-ink") === col ? "true" : "false");
      });
      padCtx.save();
      padCtx.globalCompositeOperation = "source-in";
      padCtx.fillStyle = col;
      padCtx.fillRect(0, 0, pad.width, pad.height);
      padCtx.restore();
    }
    dialog.addEventListener("click", function (e) {
      var b = e.target.closest("[data-ink]");
      if (b) setInk(b.getAttribute("data-ink"));
    });
    $("[data-sign-clear]").addEventListener("click", clearPad);
    $("[data-sign-cancel]").addEventListener("click", function () { dialog.close(); });
    $("[data-sign-use]").addEventListener("click", function () {
      if (!padInk) { dialog.close(); return; }
      // Cut the signature down to the part with ink in it.
      var data = padCtx.getImageData(0, 0, pad.width, pad.height).data, x0 = pad.width, y0 = pad.height, x1 = 0, y1 = 0;
      for (var y = 0; y < pad.height; y++) for (var x = 0; x < pad.width; x++) {
        if (data[(y * pad.width + x) * 4 + 3] > 10) { if (x < x0) x0 = x; if (x > x1) x1 = x; if (y < y0) y0 = y; if (y > y1) y1 = y; }
      }
      x0 = Math.max(0, x0 - 4); y0 = Math.max(0, y0 - 4); x1 = Math.min(pad.width - 1, x1 + 4); y1 = Math.min(pad.height - 1, y1 + 4);
      var c = document.createElement("canvas");
      c.width = x1 - x0 + 1; c.height = y1 - y0 + 1;
      c.getContext("2d").drawImage(pad, x0, y0, c.width, c.height, 0, 0, c.width, c.height);
      dialog.close();
      canvasToPng(c).then(function (png) { addPicture(png.bytes, "png", png.url, c.width, c.height, Math.min(170, c.width * 0.45)); });
    });

    // ---------- saving ----------
    function invert(m) {
      var det = m[0] * m[3] - m[1] * m[2];
      return [m[3] / det, -m[1] / det, -m[2] / det, m[0] / det, (m[2] * m[5] - m[3] * m[4]) / det, (m[1] * m[4] - m[0] * m[5]) / det];
    }
    function rasterText(it) {   // text the standard PDF fonts cannot write (for example Chinese) is added as a picture of the words
      var k = 4, c = document.createElement("canvas");
      c.width = Math.max(1, Math.ceil(it.w * k)); c.height = Math.max(1, Math.ceil(it.h * k));
      var ctx = c.getContext("2d");
      ctx.scale(k, k);
      ctx.font = (it.bold ? "bold " : "") + it.size + "px " + FONT_CSS[it.font];
      ctx.fillStyle = it.color;
      it.text.split("\n").forEach(function (line, i) { ctx.fillText(line, 0, (BASELINE[it.font] + i * LINE) * it.size); });
      return canvasToPng(c).then(function (png) { URL.revokeObjectURL(png.url); return png.bytes; });
    }

    async function writeItems(doc, page, list, H, cache) {
      for (var i = 0; i < list.length; i++) {
        var it = list[i], col = hexToRgb(it.color || "#000000");
        if (it.type === "text") {
          var names = PDF_FONT[it.font], fname = names[it.bold ? 1 : 0];
          if (!cache[fname]) cache[fname] = await doc.embedFont(PDFLib.StandardFonts[fname]);
          var font = cache[fname], fits = true;
          try { font.widthOfTextAtSize(it.text.replace(/\n/g, ""), it.size); } catch (err) { fits = false; }
          if (fits) {
            it.text.split("\n").forEach(function (line, n) {
              if (line) page.drawText(line, { x: it.x, y: H - (it.y + (BASELINE[it.font] + n * LINE) * it.size), size: it.size, font: font, color: col });
            });
          } else {
            var png = await doc.embedPng(await rasterText(it));
            page.drawImage(png, { x: it.x, y: H - it.y - it.h, width: it.w, height: it.h });
          }
        } else if (it.type === "image") {
          var pic = images[it.img];
          if (!cache[it.img]) cache[it.img] = pic.kind === "jpg" ? await doc.embedJpg(pic.bytes) : await doc.embedPng(pic.bytes);
          page.drawImage(cache[it.img], { x: it.x, y: H - it.y - it.h, width: it.w, height: it.h });
        } else if (it.type === "highlight") {
          page.drawRectangle({ x: it.x, y: H - it.y - it.h, width: it.w, height: it.h, color: col, opacity: 0.4, blendMode: PDFLib.BlendMode.Multiply });
        } else if (it.type === "whiteout") {
          page.drawRectangle({ x: it.x, y: H - it.y - it.h, width: it.w, height: it.h, color: col });
        } else if (it.type === "box") {
          page.drawRectangle({ x: it.x, y: H - it.y - it.h, width: it.w, height: it.h, borderColor: col, borderWidth: it.size });
        } else if (it.type === "ellipse") {
          page.drawEllipse({ x: it.x + it.w / 2, y: H - it.y - it.h / 2, xScale: it.w / 2, yScale: it.h / 2, borderColor: col, borderWidth: it.size });
        } else {
          // Lines, arrows, drawings, ticks and crosses: SVG path data in page units. drawSvgPath turns the y axis the right way up.
          var d = it.type === "path" ? linePath(it.points) : it.type === "arrow" ? arrowPath(it)
            : it.type === "line" ? "M" + it.x1 + " " + it.y1 + "L" + it.x2 + " " + it.y2 : markPath(it);
          var width = (it.type === "tick" || it.type === "cross") ? it.size * 0.12 : it.size;
          page.drawSvgPath(d, { x: 0, y: H, borderColor: col, borderWidth: width, borderLineCap: PDFLib.LineCapStyle.Round });
        }
      }
    }

    async function save() {
      if (busy || !pdfDoc) return;
      if (editing) stopEditing();
      busy = true;
      run.disabled = true;
      hideResult();
      status.textContent = "Saving…";
      var started = Date.now();
      progress.show("load", "Adding your changes to the PDF…");
      try {
        var doc = await PDFLib.PDFDocument.load(pdfBytes);
        var cache = {}, used = [];
        pages.forEach(function (list, n) { if (list.length) used.push(n); });
        for (var u = 0; u < used.length; u++) {
          var n = used[u], page = doc.getPage(n);
          var vp = (await pdfDoc.getPage(n + 1)).getViewport({ scale: 1 }), t = vp.transform, H = vp.height;
          // PDF.js maps PDF points to the page as shown (turned, cropped, y downwards). The items are drawn with y upwards
          // in that shown page, so this matrix takes them back to the page's own PDF coordinates.
          var m = invert([t[0], -t[1], t[2], -t[3], t[4], H - t[5]]);
          page.pushOperators(PDFLib.pushGraphicsState(), PDFLib.concatTransformationMatrix(m[0], m[1], m[2], m[3], m[4], m[5]));
          await writeItems(doc, page, pages[n], H, cache);
          page.pushOperators(PDFLib.popGraphicsState());
          progress.set((u + 1) / (used.length + 1), "Page " + (n + 1) + " done");
        }
        var bytes = await doc.save();
        await progress.finish(started);
        progress.hide();
        if (downloadUrl) URL.revokeObjectURL(downloadUrl);
        downloadUrl = URL.createObjectURL(new Blob([bytes], { type: "application/pdf" }));
        var name = fileName.replace(/\.pdf$/i, "") + "-edited.pdf";
        link.href = downloadUrl;
        link.download = name;
        link.textContent = "Download " + name;
        result.hidden = false;
        dirty = false;
        status.textContent = "Your PDF is ready (" + h.formatSize(bytes.length) + ").";
      } catch (err) {
        progress.hide();
        status.textContent = "The PDF could not be saved. " + (err && err.message ? "(" + err.message + ")" : "");
      }
      busy = false;
      run.disabled = false;
    }
    run.addEventListener("click", save);

    // ---------- opening a file ----------
    function reset() {
      if (pdfDoc) pdfDoc.loadingTask.destroy();   // PDF.js 6: the document is closed through its loading task
      pdfDoc = null; pdfBytes = null; pages = []; sizes = []; history = []; selected = null; editing = null; editBefore = null;
      Object.keys(images).forEach(function (k) { URL.revokeObjectURL(images[k].url); });
      images = {};
      dirty = false;
      layer.textContent = "";
      editor.hidden = true;
      run.hidden = true;
      clear.hidden = true;
      drop.hidden = false;
      undoBtn.disabled = true;
      deleteBtn.disabled = true;
      hideResult();
    }
    function loadFile(file) {
      if (busy) return;
      if (!h.isPdf(file)) { status.textContent = file.name + " is not a PDF file."; return; }
      reset();
      busy = true;
      status.textContent = "Opening " + file.name + "…";
      var started = Date.now();
      progress.show("load", "Loading into your browser…");
      h.readBytes(file, function (loaded) { progress.set(0.7 * loaded / (file.size || 1)); }).then(function (buf) {
        pdfBytes = new Uint8Array(buf);
        return PDFLib.PDFDocument.load(pdfBytes);   // checks now that the file can be saved later (not protected)
      }).then(function () {
        progress.set(0.8, "Preparing the pages…");
        return loadPdfJs();
      }).then(function (lib) {
        return lib.getDocument({ data: pdfBytes.slice(), cMapUrl: PDFJS + "cmaps/", cMapPacked: true, standardFontDataUrl: PDFJS + "standard_fonts/",
                                 wasmUrl: PDFJS + "wasm/", iccUrl: PDFJS + "iccs/", isEvalSupported: false, enableXfa: false }).promise;
      }).then(function (doc) {
        pdfDoc = doc;
        pageCount = doc.numPages;
        for (var i = 0; i < pageCount; i++) pages.push([]);
        fileName = file.name;
        return progress.finish(started);
      }).then(function () {
        progress.hide();
        busy = false;
        drop.hidden = true;
        editor.hidden = false;
        run.hidden = false;
        run.disabled = false;
        clear.hidden = false;
        status.textContent = fileName + ": " + h.plural(pageCount, "page") + ".";
        lastWidth = stage.clientWidth;
        setMode("select");
        return showPage(0);
      }).catch(function (err) {
        progress.hide();
        busy = false;
        var text = String((err && err.name) || "") + " " + String((err && err.message) || "");
        var reason = " could not be opened as a PDF.";
        if (/encrypt|password/i.test(text)) reason = " is protected with a password, so it cannot be edited.";
        else if (/import|module|fetch|network/i.test(text)) reason = ": the page viewer could not be loaded. Check your connection and try again.";
        reset();
        status.textContent = file.name + reason;
      });
    }
    pick.addEventListener("click", function () { input.value = ""; input.click(); });
    input.addEventListener("change", function () { if (input.files && input.files[0]) loadFile(input.files[0]); });
    drop.addEventListener("dragover", function (e) { e.preventDefault(); drop.classList.add("is-over"); });
    drop.addEventListener("dragleave", function () { drop.classList.remove("is-over"); });
    drop.addEventListener("drop", function (e) {
      e.preventDefault();
      drop.classList.remove("is-over");
      if (e.dataTransfer && e.dataTransfer.files.length) loadFile(e.dataTransfer.files[0]);
    });
    clear.addEventListener("click", function () {
      if (busy) return;
      function choose() {
        reset();
        status.textContent = "";
        pick.focus();
      }
      if (!dirty) { choose(); return; }
      window.siteConfirm({ title: "Choose a different file?", message: "Your changes have not been saved. If you choose a different file, they will be lost.", confirmText: "Yes, choose a different file" })
        .then(function (ok) { if (ok) { choose(); } });
    });
    window.addEventListener("beforeunload", function (e) {
      if (dirty) { e.preventDefault(); e.returnValue = ""; }
    });
    // Start PDF.js loading in the background once the page is idle, so opening the first file is quicker.
    setTimeout(function () { loadPdfJs().catch(function () { /* tried again when a file is chosen */ }); }, 1500);
  }
})();
