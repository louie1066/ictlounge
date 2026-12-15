/* PDF Booklet Maker (tools/booklet-pdf.html). The visitor chooses a PDF, then the type of booklet, the paper, the reading direction
   and how the printer turns the paper over. The tool puts the pages on wide (landscape) sheets in the order a printer needs, and gives
   a new PDF to download. Everything runs in the browser. Nothing is uploaded.

   Booklet types ("type"):
   - folded: two pages on each side of a sheet. The sheets are folded in half and stapled, so the pages read in order.
   - series: the same, but the file is cut into several small booklets (a set number of sheets each).
   - twoup:  two pages side by side in normal order, nothing to fold.
   - mini:   eight small pages on one side of one sheet (4 across, 2 down). The top row is upside down. One cut and a fold make a booklet.

   How it works:
   - makePlan() works out, for every side of every sheet, which page goes in which cell (and whether the cell is turned upside down).
     Page number 0 means a blank page. The plan is also used for the small preview, so what the visitor sees is what is built.
   - build() draws the pages with pdf-lib. Each source page is embedded once and placed (scaled to fit its cell, centred) with drawPage().
     A source page that has /Rotate set is placed the way a viewer shows it.
   - Printing on the long edge: the back of each sheet is given /Rotate 180, so it prints the right way up on a printer that
     turns the paper over its long edge. (A wide sheet turned over its short edge, like a book page, needs no change.)

   Registers the "booklet" starter in window.PdfToolStarters; js/pdf-tools.js (loaded after this file) starts it. */
(function () {
  "use strict";
  var MM = 72 / 25.4;   // points in a millimetre
  // Wide (landscape) sheet sizes in points
  var PAPER = {
    a4: { w: 841.89, h: 595.28, name: "A4" },
    a3: { w: 1190.55, h: 841.89, name: "A3" },
    letter: { w: 792, h: 612, name: "Letter" },
    tabloid: { w: 1224, h: 792, name: "Tabloid" }
  };
  var MARGIN = { none: 0, small: 5 * MM, large: 10 * MM };
  var SHOW_SIDES = { folded: 4, series: 4, twoup: 4, mini: 2 };   // how many sheet sides the preview shows

  window.PdfToolStarters = window.PdfToolStarters || {};
  window.PdfToolStarters.booklet = start;

  // ---------- The plan ----------
  function range(from, to) {
    var list = [];
    for (var n = from; n <= to; n++) list.push(n);
    return list;
  }

  // Adds blank pages (0) so the list length is a multiple of `multiple`. With keepCover the last page stays last and the blanks go before it.
  function pad(nums, multiple, keepCover) {
    var list = nums.slice();
    var extra = (multiple - (list.length % multiple)) % multiple;
    if (!extra) return list;
    var blanks = [];
    for (var i = 0; i < extra; i++) blanks.push(0);
    if (keepCover && list.length > 1) {
      var last = list.pop();
      return list.concat(blanks, [last]);
    }
    return list.concat(blanks);
  }

  // Two pages side by side. Right to left puts the first one on the right.
  function pairSide(first, second, rtl, label) {
    var cells = rtl ? [{ c: 0, r: 0, page: second, turn: 0 }, { c: 1, r: 0, page: first, turn: 0 }]
                    : [{ c: 0, r: 0, page: first, turn: 0 }, { c: 1, r: 0, page: second, turn: 0 }];
    return { cols: 2, rows: 1, cells: cells, label: label };
  }

  // o: { type, sheets (per small booklet), rtl, cover }. Returns { sides: [{ cols, rows, cells, label }], blanks, booklets }.
  function makePlan(n, o) {
    var sides = [], blanks = 0, booklets = 1;
    var all = range(1, n);
    var type = o.type;
    if (type === "folded" || type === "series") {
      var per = type === "series" ? 4 * o.sheets : Math.ceil(n / 4) * 4;
      booklets = Math.ceil(n / per);
      for (var b = 0; b < booklets; b++) {
        var chunk = all.slice(b * per, (b + 1) * per);
        var last = b === booklets - 1;
        var list = pad(chunk, 4, o.cover && last);
        blanks += list.length - chunk.length;
        var m = list.length;
        var prefix = booklets > 1 ? "Booklet " + (b + 1) + ", sheet " : "Sheet ";
        for (var k = 0; k < m / 4; k++) {
          sides.push(pairSide(list[m - 1 - 2 * k], list[2 * k], o.rtl, prefix + (k + 1) + ", front"));
          sides.push(pairSide(list[2 * k + 1], list[m - 2 - 2 * k], o.rtl, prefix + (k + 1) + ", back"));
        }
      }
    } else if (type === "twoup") {
      var two = pad(all, 2, o.cover);
      blanks = two.length - n;
      for (var i = 0; i < two.length; i += 2) sides.push(pairSide(two[i], two[i + 1], o.rtl, "Side " + (i / 2 + 1)));
    } else {   // mini: 8 pages on one side of a sheet. The top row is upside down.
      booklets = Math.ceil(n / 8);
      for (var s = 0; s < booklets; s++) {
        var part = all.slice(s * 8, (s + 1) * 8);
        var eight = pad(part, 8, o.cover && s === booklets - 1);
        blanks += eight.length - part.length;
        var top = [eight[4], eight[3], eight[2], eight[1]];
        var bottom = [eight[5], eight[6], eight[7], eight[0]];
        var cells = [];
        for (var c = 0; c < 4; c++) {
          var col = o.rtl ? 3 - c : c;
          cells.push({ c: col, r: 0, page: top[c], turn: 180 });
          cells.push({ c: col, r: 1, page: bottom[c], turn: 0 });
        }
        sides.push({ cols: 4, rows: 2, cells: cells, label: booklets > 1 ? "Mini booklet " + (s + 1) : "The sheet" });
      }
    }
    return { sides: sides, blanks: blanks, booklets: booklets };
  }

  function plural(n, word) {
    return n + " " + word + (n === 1 ? "" : "s");
  }

  // ---------- The tool ----------
  function start(box, h) {
    var $ = function (sel) { return box.querySelector(sel); };
    var input = $("[data-input]"), pick = $("[data-pick]"), drop = $("[data-drop]");
    var summary = $("[data-summary]"), optionsBox = $("[data-options]");
    var paperSel = $("[data-paper]"), sheetsSel = $("[data-sheets]"), dirSel = $("[data-dir]");
    var flipSel = $("[data-flip]"), marginSel = $("[data-margin]");
    var coverBox = $("[data-cover]"), guidesBox = $("[data-guides]");
    var rowSheets = $("[data-row-sheets]"), rowFlip = $("[data-row-flip]"), flipHint = $("[data-flip-hint]");
    var planText = $("[data-plan-text]"), planNote = $("[data-plan-note]"), preview = $("[data-preview]");
    var run = $("[data-run]"), clear = $("[data-clear]"), status = $("[data-status]");
    var result = $("[data-result]"), link = $("[data-download]");
    var printBox = $("[data-print]"), printList = $("[data-print-list]");
    var progress = h.makeProgress(box);

    var current = null;   // { name, size, bytes, pages }
    var busy = false, downloadUrl = null;

    function typeValue() {
      return box.querySelector('input[name="bk-type"]:checked').value;
    }

    function options() {
      return {
        type: typeValue(),
        sheets: Number(sheetsSel.value) || 4,
        paper: paperSel.value,
        rtl: dirSel.value === "rtl",
        flip: flipSel.value,
        margin: marginSel.value,
        cover: coverBox.checked,
        guides: guidesBox.checked
      };
    }

    function hideResult() {
      result.hidden = true;
      printBox.hidden = true;
      if (downloadUrl) { URL.revokeObjectURL(downloadUrl); downloadUrl = null; }
    }

    // ----- text under the options, and the small preview of the sheets -----
    function describe(o, plan) {
      var n = current.pages, paper = PAPER[o.paper].name, sides = plan.sides.length;
      var text, note = "";
      if (o.type === "mini") {
        text = "Your file has " + plural(n, "page") + ". It makes " + plural(plan.booklets, "mini booklet") +
          (plan.booklets > 1 ? ", each printed on one side of a sheet of " : ", printed on one side of a sheet of ") + paper + ".";
        if (plan.booklets > 1) note = "Every 8 pages make a mini booklet of their own.";
      } else if (o.type === "twoup") {
        var sheets = Math.ceil(sides / 2);
        text = "Your file has " + plural(n, "page") + ". It fits on " + plural(sides, "side") + " of " + paper + " paper (" + plural(sheets, "sheet") + " if you print on both sides).";
      } else {
        var total = sides * 2;
        text = "Your file has " + plural(n, "page") + ". The booklet has " + plural(total, "page") +
          (plan.blanks ? " (" + plural(plan.blanks, "blank page") + " added)" : "") + " and uses " + plural(sides / 2, "sheet") + " of " + paper + ", printed on both sides.";
        if (o.type === "series") text += " That makes " + plural(plan.booklets, "small booklet") + ".";
        else if (sides / 2 > 5) note = "That is a lot of sheets to fold together. Several small booklets may be easier to make.";
      }
      return { text: text, note: note };
    }

    function drawPreview(plan, o) {
      preview.textContent = "";
      var shown = Math.min(plan.sides.length, SHOW_SIDES[o.type]);
      for (var i = 0; i < shown; i++) {
        var side = plan.sides[i];
        var fig = document.createElement("figure");
        fig.className = "bk-sheet" + (side.cols === 4 ? " bk-sheet--mini" : "");
        var grid = document.createElement("div");
        grid.className = "bk-sheet-grid" + (side.cols === 4 ? " bk-sheet-grid--mini" : "");
        grid.style.gridTemplateColumns = "repeat(" + side.cols + ", 1fr)";
        side.cells.slice().sort(function (a, b) { return a.r - b.r || a.c - b.c; }).forEach(function (cell) {
          var square = document.createElement("span");
          square.className = "bk-cell" + (cell.page ? "" : " is-blank") + (cell.turn ? " is-turned" : "");
          var label = document.createElement("span");
          label.textContent = cell.page ? String(cell.page) : "blank";
          square.appendChild(label);
          grid.appendChild(square);
        });
        var caption = document.createElement("figcaption");
        caption.textContent = side.label;
        fig.appendChild(grid);
        fig.appendChild(caption);
        preview.appendChild(fig);
      }
      return shown;
    }

    function refresh() {
      var o = options();
      optionsBox.hidden = !current || busy;   // the animation takes the options' place while it runs
      clear.hidden = !current;
      run.disabled = busy || !current;
      clear.disabled = busy;
      rowSheets.hidden = o.type !== "series";
      rowFlip.hidden = o.type === "mini";
      flipHint.hidden = o.type === "mini";
      summary.textContent = current ? current.name + ": " + plural(current.pages, "page") + ", " + h.formatSize(current.size) + "." : "";
      if (!current) return;
      var plan = makePlan(current.pages, o);
      var d = describe(o, plan);
      planText.textContent = d.text;
      var shown = drawPreview(plan, o);
      var where = plan.sides.length > shown ? "Where each page goes (the first " + shown + " of " + plan.sides.length + " sides):" : "Where each page goes:";
      planNote.textContent = (d.note + " " + where).trim();
    }

    // ----- reading the file -----
    function loadFile(file) {
      if (!h.isPdf(file)) { status.textContent = file.name + " is not a PDF."; return; }
      hideResult();
      status.textContent = "Reading file…";
      var started = Date.now();
      busy = true;
      refresh();
      progress.show("load", "Loading " + file.name + " into your browser…");
      h.readBytes(file, function (loaded) { progress.set(loaded / (file.size || 1)); }).then(function (bytes) {
        return PDFLib.PDFDocument.load(bytes).then(function (doc) {
          return progress.finish(started).then(function () {
            progress.hide();
            busy = false;
            current = { name: file.name, size: file.size, bytes: bytes, pages: doc.getPageCount() };
            status.textContent = "";
            refresh();
            var radio = box.querySelector('input[name="bk-type"]:checked');
            if (radio) radio.focus();
          });
        });
      }).catch(function (err) {
        progress.hide();
        busy = false;
        refresh();
        var locked = err && /encrypt/i.test(String(err.name || "") + " " + String(err.message || ""));
        status.textContent = file.name + (locked ? " is protected with a password, so it cannot be used." : " could not be read as a PDF.");
      });
    }

    // ----- building the booklet -----
    function drawSide(out, side, index, embedded, infos, o) {
      var paper = PAPER[o.paper], W = paper.w, H = paper.h, m = MARGIN[o.margin];
      var page = out.addPage([W, H]);
      var cw = W / side.cols, ch = H / side.rows;
      side.cells.forEach(function (cell) {
        if (!cell.page) return;
        var info = infos[cell.page - 1];
        var x0 = cell.c * cw + m, y0 = (side.rows - 1 - cell.r) * ch + m;   // the cell's lower left corner (row 0 is the top row)
        var bw = cw - 2 * m, bh = ch - 2 * m;
        // The page as a viewer shows it (a page with /Rotate 90 or 270 is on its side), then the turn this cell asks for.
        var sideways = info.rot % 180 !== 0;
        var vw = sideways ? info.h : info.w, vh = sideways ? info.w : info.h;
        var s = Math.min(bw / vw, bh / vh);
        var dw = vw * s, dh = vh * s;
        var bx = x0 + (bw - dw) / 2, by = y0 + (bh - dh) / 2;
        // pdf-lib turns a page anticlockwise round the point it is placed at, so move that point to the right corner.
        var turn = (((cell.turn - info.rot) % 360) + 360) % 360;
        var px = bx, py = by;
        if (turn === 90) px = bx + dw;
        else if (turn === 180) { px = bx + dw; py = by + dh; }
        else if (turn === 270) py = by + dh;
        page.drawPage(embedded[cell.page - 1], { x: px, y: py, xScale: s, yScale: s, rotate: PDFLib.degrees(turn) });
      });
      if (o.guides) {
        var grey = PDFLib.rgb(0.62, 0.62, 0.62);
        if (o.type === "mini") {   // the cut: along the middle crease, across the two middle pages
          page.drawLine({ start: { x: W / 4, y: H / 2 }, end: { x: W * 3 / 4, y: H / 2 }, thickness: 0.75, color: PDFLib.rgb(0.35, 0.35, 0.35), dashArray: [4, 3] });
        } else {   // the fold (or the place to cut in half)
          page.drawLine({ start: { x: W / 2, y: 0 }, end: { x: W / 2, y: H }, thickness: 0.5, color: grey, dashArray: [3, 3] });
        }
      }
      // Printing on the long edge: turn the back of each sheet round so it prints the right way up.
      if (o.flip === "long" && o.type !== "mini" && index % 2 === 1) page.setRotation(PDFLib.degrees(180));
    }

    function build(plan, o, base) {
      var out, embedded, infos;
      return PDFLib.PDFDocument.load(current.bytes).then(function (src) {
        var pages = src.getPages();
        infos = pages.map(function (pg) {
          var box = pg.getCropBox();
          return { w: box.width, h: box.height, rot: ((pg.getRotation().angle % 360) + 360) % 360, box: box };
        });
        return PDFLib.PDFDocument.create().then(function (doc) {
          out = doc;
          progress.set(0.05, "Getting the pages ready…");
          return out.embedPages(pages, infos.map(function (i) {
            return { left: i.box.x, bottom: i.box.y, right: i.box.x + i.box.width, top: i.box.y + i.box.height };
          }));
        });
      }).then(function (list) {
        embedded = list;
        var index = 0;
        function next() {
          if (index >= plan.sides.length) return Promise.resolve();
          var stop = Math.min(plan.sides.length, index + 8);
          for (; index < stop; index++) drawSide(out, plan.sides[index], index, embedded, infos, o);
          progress.set(0.1 + 0.85 * index / plan.sides.length, "Placing the pages on the sheets…");
          return h.wait(0).then(next);   // lets the bar and the picture move on a long file
        }
        return next();
      }).then(function () {
        out.setTitle(base + " (booklet)");
        return out.save();
      });
    }

    // ----- how to print it (shown under the download button) -----
    function printSteps(o, plan) {
      var paper = PAPER[o.paper].name;
      var edge = o.flip === "long" ? "long edge" : "short edge";
      var sides = plan.sides.length;
      var steps = ["Open the downloaded PDF and press **Print**.",
        "Choose the paper size **" + paper + "**. The sheets are wide, so the page orientation is **Landscape** (most programs pick this on their own). Set the print size to **Actual size** or **100%**, not “Fit to page”."];
      if (o.type === "mini") {
        steps.push("Print on **one side** only.");
        steps.push("Fold the sheet in half the long way, then open it. Fold it in half the other way, then in half again, then open it flat. The creases show the 8 pages.");
        steps.push("Cut along the middle crease, across the two middle pages only." + (o.guides ? " The dashed line on the sheet shows where." : "") + " Stop at the end of the cut.");
        steps.push("Fold the sheet in half the long way again, with the cut along the top fold. Hold both ends and push them towards each other. The cut opens into a diamond.");
        steps.push("Press the pages flat into a booklet. Page 1 is the front cover." + (plan.booklets > 1 ? " Do the same with each of the other " + plural(plan.booklets - 1, "sheet") + "." : ""));
      } else if (o.type === "twoup") {
        steps.push("To print on both sides, choose **two-sided** (duplex) printing and flip on the **" + edge + "**. You can also print on one side only.");
        steps.push("Print all " + plural(sides, "side") + ". Put the sheets in order. If you want separate pages, cut each sheet in half down the middle.");
      } else {
        steps.push("Choose **two-sided** (duplex) printing and flip on the **" + edge + "**." + (o.flip === "long" ? " The back pages in this PDF are turned upside down on purpose, so they print the right way up." : ""));
        steps.push("Print all " + plural(sides, "side") + " (" + plural(sides / 2, "sheet") + "). Print one sheet first to check that the back is the right way up.");
        if (o.type === "series") {
          steps.push("Keep the sheets in the order they come out. The first small booklet prints first, then the next. Fold and staple each small booklet on its own.");
          steps.push("Put the small booklets in order and sew or glue them together along the spine.");
        } else {
          steps.push("Keep the sheets in the order they come out, with sheet 1 on top. Fold the whole pile in half and staple along the fold.");
        }
      }
      return steps;
    }

    // "**word**" becomes bold text
    function addRich(li, text) {
      text.split("**").forEach(function (part, i) {
        if (!part) return;
        if (i % 2) { var strong = document.createElement("strong"); strong.textContent = part; li.appendChild(strong); }
        else li.appendChild(document.createTextNode(part));
      });
    }

    function finish(blob, filename, message, steps) {
      downloadUrl = URL.createObjectURL(blob);
      link.href = downloadUrl;
      link.setAttribute("download", filename);
      link.textContent = "Download " + filename;
      status.textContent = message;
      printList.textContent = "";
      steps.forEach(function (step) { var li = document.createElement("li"); addRich(li, step); printList.appendChild(li); });
      result.hidden = false;
      printBox.hidden = false;
      busy = false;
      refresh();
      link.focus();
    }

    function make() {
      if (busy || !current) return;
      var o = options();
      var plan = makePlan(current.pages, o);
      var base = current.name.replace(/\.pdf$/i, "");
      busy = true;
      hideResult();
      refresh();
      status.textContent = "Making your booklet…";
      // The picture takes about 3 seconds to show the whole fold, so a quick job still lasts that long.
      var started = Date.now() + 1300;
      progress.show("booklet", "Making your booklet…");
      build(plan, o, base).then(function (bytes) {
        return progress.finish(started).then(function () { return bytes; });
      }).then(function (bytes) {
        progress.hide();
        var sides = plan.sides.length;
        var message = "Done. Your booklet PDF has " + plural(sides, "page") + " to print on " + PAPER[o.paper].name + " paper (" + h.formatSize(bytes.length) + ").";
        finish(new Blob([bytes], { type: "application/pdf" }), base + "-booklet.pdf", message, printSteps(o, plan));
      }).catch(function () {
        progress.hide();
        busy = false;
        status.textContent = "Something went wrong while making the booklet. Check that the file opens in a PDF viewer, then try again.";
        refresh();
      });
    }

    // ----- events -----
    pick.addEventListener("click", function () { input.click(); });
    input.addEventListener("change", function () {
      if (input.files && input.files.length) loadFile(input.files[0]);
      input.value = "";
    });
    ["dragenter", "dragover"].forEach(function (name) {
      drop.addEventListener(name, function (e) { e.preventDefault(); drop.classList.add("is-over"); });
    });
    ["dragleave", "drop"].forEach(function (name) {
      drop.addEventListener(name, function (e) { e.preventDefault(); drop.classList.remove("is-over"); });
    });
    drop.addEventListener("drop", function (e) {
      if (e.dataTransfer && e.dataTransfer.files.length) loadFile(e.dataTransfer.files[0]);
    });
    function changed() { hideResult(); status.textContent = ""; refresh(); }
    Array.prototype.forEach.call(box.querySelectorAll('input[name="bk-type"]'), function (radio) {
      radio.addEventListener("change", function () {
        guidesBox.checked = radio.value === "mini";   // the mini booklet needs its cut line; the others do not
        changed();
      });
    });
    [paperSel, sheetsSel, dirSel, flipSel, marginSel, coverBox, guidesBox].forEach(function (el) {
      el.addEventListener("change", changed);
    });
    clear.addEventListener("click", function () {
      if (busy) return;
      current = null;
      hideResult();
      status.textContent = "";
      planText.textContent = "";
      planNote.textContent = "";
      preview.textContent = "";
      refresh();
      pick.focus();
    });
    run.addEventListener("click", make);
    refresh();
  }
})();
