/* Random Data Generator, part 2: the page (tools/random-data-generator.html). The records come from js/random-data-sets.js.
   Choose a data set and a size, press Make the data, then download the CSV file. The table shows the first 10 records of that same file.
   Records are made a few thousand at a time, so the page does not freeze and the bar shows real progress. */
(function () {
  "use strict";
  var R = window.RandomData, SLICE = 2500, PREVIEW = 10, MIN_SHOW = 2400;   // the animation plays one full turn even when the data is ready in a blink

  // One small line icon for each data set (24 x 24)
  var ICONS = {
    "students": "M2 9l10-5 10 5-10 5zM6 11.5v5c3 3 9 3 12 0v-5M22 9v6",
    "shop-sales": "M3 4h3l2.5 11h10L21 7H7M9.5 19.5h.01M17.5 19.5h.01",
    "staff": "M3 8h18v12H3zM9 8V4h6v4M3 13h18M12 12v2",
    "stock": "M12 3l9 4.5v9L12 21l-9-4.5v-9zM3 7.5l9 4.5 9-4.5M12 12v9",
    "library-loans": "M12 6c-3-2-6-2-9-1v14c3-1 6-1 9 1 3-2 6-2 9-1V5c-3-1-6-1-9 1zM12 6v14",
    "hotel-bookings": "M3 5v14M3 16h18v3M21 16v-3a3 3 0 0 0-3-3h-7v6M7 10.5a1.5 1.5 0 1 0 .01 0z",
    "clinic-appointments": "M4 5h16v16H4zM4 9h16M8 3v4M16 3v4M12 11.5v7M8.5 15h7",
    "bank-transactions": "M3 9l9-5 9 5zM5 9v8M10 9v8M14 9v8M19 9v8M3 20h18",
    "weather-readings": "M8 4v2M3 9h1.5M4.5 5.5l1 1M11.5 5.5l-1 1M6 11a3 3 0 1 1 5-2.5M8 19a4 4 0 0 1 .5-8 5 5 0 0 1 9.5 1.5 3.300 3.300 0 0 1-.5 6.5z",
    "website-visits": "M3 4h18v16H3zM3 8h18M10 11l7 3-3 1-1 3z",
    "game-scores": "M7 7h10a5 5 0 0 1 4 8c-1 3-3 3-5 0H8c-2 3-4 3-5 0a5 5 0 0 1 4-8zM8 9.5v4M6 11.5h4M15 10.5h.01M17.5 12.5h.01",
    "screen-time-survey": "M5 4h14v17H5zM9 2.5h6v3H9zM8 10l1 1 2-2M13 10h3M8 15.5l1 1 2-2M13 15.5h3"
  };

  function commas(n) { return n.toLocaleString("en-GB"); }
  function size(bytes) { return bytes < 1048576 ? Math.max(1, Math.round(bytes / 1024)) + " KB" : (bytes / 1048576).toFixed(1) + " MB"; }
  function wait(ms) { return new Promise(function (done) { setTimeout(done, Math.max(0, ms)); }); }
  function newSeed() { var a = new Uint32Array(1); window.crypto.getRandomValues(a); return a[0]; }
  function today() { var d = new Date(); return R.dayOf(d.getFullYear(), d.getMonth() + 1, d.getDate()); }   // the day on the visitor's own clock

  function start(box) {
    var $ = function (sel) { return box.querySelector(sel); };
    var cards = $("[data-sets]"), columns = $("[data-columns]"), big = $("[data-big]"), make = $("[data-make]"), status = $("[data-status]"), form = $("[data-form]");
    var panel = $("[data-progress]"), track = $(".pdf-bar"), bar = $("[data-bar]"), label = $("[data-progress-text]");
    var done = $("[data-done]"), made = $("[data-made]"), link = $("[data-download]"), table = $("[data-table]"), urls = [];
    var extra = $("[data-messy]"), cleanLink = $("[data-clean]"), answersLink = $("[data-answers]"), counts = $("[data-counts]");

    // The picture cards, one radio button each
    R.sets.forEach(function (set, i) {
      var card = document.createElement("label");
      card.className = "bk-type rd-set";
      card.innerHTML = '<input type="radio" name="rd-set"><svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="' + ICONS[set.id] + '"/></svg><span class="bk-type-text"><strong></strong><span></span></span>';
      card.querySelector("input").value = set.id;
      card.querySelector("input").checked = i === 0;
      card.querySelector("strong").textContent = set.name;
      card.querySelector(".bk-type-text span").textContent = set.about;
      cards.appendChild(card);
    });

    function chosen(name) { return box.querySelector('input[name="' + name + '"]:checked').value; }
    function glide(el, block) { el.scrollIntoView({ block: block, behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth" }); }
    function forget() { urls.forEach(function (u) { URL.revokeObjectURL(u); }); urls = []; done.hidden = true; status.textContent = ""; }   // an old file never sits beside new choices
    function showColumns() {
      var set = R.find(chosen("rd-set"));
      columns.textContent = set.headers.length + " columns: " + set.headers.join(", ").replace(/_/g, " ") + ".";
    }
    // A note for the largest sizes. The file size is worked out from 200 sample records.
    function showBig() {
      var count = Number(chosen("rd-size")), set = chosen("rd-set"), bytes = 0;
      big.hidden = count < 250000;
      if (big.hidden) { return; }
      for (var data = R.make(set, count, 1, today()), i = 0; i < 200; i++) { bytes += R.line(data.next()).length; }
      big.textContent = "This makes a file of about " + Math.round(bytes / 200 * count / 1048576) + " MB, so use a computer, not a phone. " +
        (count > 500000 ? "It only just fits in Excel, and Google Sheets may not open it. Python or a database is a better choice." : "Excel can open it, but it may be slow.");
    }
    function progress(part, text) {
      var pct = Math.round(part * 100);
      bar.style.width = pct + "%"; track.setAttribute("aria-valuenow", String(pct)); label.textContent = text;
    }
    function row(values, tag) {
      var tr = document.createElement("tr");
      values.forEach(function (v) { var cell = document.createElement(tag); if (tag === "th") { cell.scope = "col"; } cell.textContent = v; tr.appendChild(cell); });
      return tr;
    }

    // Puts a finished CSV file behind a download link and returns its size
    function offer(a, name, parts) {
      var file = new Blob(parts, { type: "text/csv;charset=utf-8" }), url = URL.createObjectURL(file);
      urls.push(url); a.href = url; a.download = name + ".csv";
      return file.size;
    }
    // Messy data only: how many of each mistake, the clean copy and the list of mistakes
    function showMistakes(data, name, clean, left) {
      var tally = {};
      data.answers.forEach(function (a) { tally[a[3]] = (tally[a[3]] || 0) + 1; });
      counts.replaceChildren.apply(counts, Object.keys(tally).sort().map(function (kind) { return row([kind, commas(tally[kind])], "td"); }));
      $("[data-total]").textContent = "This file has " + commas(data.answers.length) + " mistakes to find. The clean copy has " + commas(left) + " records, because the repeated ones are left out.";
      offer(cleanLink, name + "-clean-copy", clean);
      offer(answersLink, name + "-mistakes", [R.line(data.answerHeaders)].concat(data.answers.map(R.line)));
    }

    async function run() {
      var set = R.find(chosen("rd-set")), count = Number(chosen("rd-size")), messy = chosen("rd-state") === "messy", began = Date.now();
      forget(); form.hidden = true; panel.hidden = false; progress(0, "Making " + commas(count) + " records"); glide(panel, "center");
      try {
        // The bar never runs ahead of the animation, so both end together
        var show = function (ready) {
          var n = Math.min(ready, Math.round(count * Math.min(1, (Date.now() - began) / MIN_SHOW)));
          progress(n / count, commas(n) + " of " + commas(count) + " records made");
        };
        var data = (messy ? R.makeMessy : R.make)(set.id, count, newSeed(), today()), parts = [R.line(data.headers)], clean = parts.slice(), left = 0, first = [];
        for (var i = 0; i < count;) {
          var text = "", cleanText = "";
          for (var end = Math.min(count, i + SLICE); i < end; i++) {
            var values = data.next();
            if (messy) { if (values.clean) { cleanText += R.line(values.clean); left++; } values = values.values; }
            if (i < PREVIEW) { first.push(values); } text += R.line(values);
          }
          parts.push(text); clean.push(cleanText);
          show(i);
          await wait(0);   // lets the browser draw the bar and answer clicks
        }
        while (Date.now() - began < MIN_SHOW) { show(count); await wait(100); }
        show(count);
        var name = set.id + "-" + count + "-records", bytes = offer(link, name + (messy ? "-messy" : ""), parts);
        link.textContent = messy ? "Download messy CSV" : "Download CSV";
        extra.hidden = !messy;
        if (messy) { showMistakes(data, name, clean, left); }
        made.textContent = link.download + " has " + commas(count) + " records and " + set.headers.length + " columns (" + size(bytes) + ").";
        table.tHead.replaceChildren(row(data.headers, "th"));
        table.tBodies[0].replaceChildren.apply(table.tBodies[0], first.map(function (v) { return row(v, "td"); }));
        done.hidden = false;
      } catch (err) {
        status.textContent = "The data could not be made. Try a smaller size, or close some other tabs first.";
      }
      panel.hidden = true; form.hidden = false;
      glide(done.hidden ? status : done, "start");
      if (!done.hidden) { link.focus({ preventScroll: true }); }
    }

    form.addEventListener("change", function () { forget(); showColumns(); showBig(); });
    make.addEventListener("click", run);
    $("[data-again]").addEventListener("click", run);
    showColumns(); showBig();   // the browser may bring back an earlier choice after a reload
    box.hidden = false;
  }

  Array.prototype.forEach.call(document.querySelectorAll("[data-random-data]"), start);
})();
