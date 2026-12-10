/* Site-wide search. The search button in the header opens a panel that searches every lesson, unit
   overview, course page and information page. The index (js/search-index.js, written by generate.py)
   is loaded the first time the panel opens, so ordinary page views do not download it. */
// One search panel is wired up per search box by setupSearch(cfg). cfg holds the element ids:
// the header search and the phone menu search each have their own box, panel and results.
function setupSearch(cfg) {
  var toggle = document.getElementById(cfg.toggle);
  var panel = document.getElementById(cfg.panel);
  var input = document.getElementById(cfg.input);
  var list = document.getElementById(cfg.list);
  var statusEl = document.getElementById(cfg.status);
  var box = document.getElementById(cfg.box);
  if (!toggle || !panel || !input || !list || !statusEl || !box) return;

  var root = document.body.getAttribute("data-root") || "";
  var index = [];          // filled by loadIndex() the first time search opens
  var indexState = "idle"; // idle, loading, ready or failed

  function loadIndex() {
    if (indexState !== "idle") return;
    if (window.FIXWISE_SEARCH) { index = window.FIXWISE_SEARCH; indexState = "ready"; buildFilters(); return; }
    indexState = "loading";
    var script = document.createElement("script");
    script.src = root + "js/search-index.js";
    script.onload = function () {
      index = window.FIXWISE_SEARCH || [];
      indexState = "ready";
      buildFilters();
      render();
    };
    script.onerror = function () { indexState = "failed"; render(); };
    document.head.appendChild(script);
  }

  // A dark layer over the page while search is open, so the results stand out. It sits just below the
  // header (the header and the search panel stay bright). Clicking it closes search.
  var backdrop = document.createElement("div");
  backdrop.className = "search-backdrop";
  backdrop.hidden = true;
  document.body.appendChild(backdrop);
  backdrop.addEventListener("click", function () { close(false); });

  // Keep the results list inside the part of the screen that is actually visible. On a phone the on-screen
  // keyboard covers the bottom half, so the list shrinks to fit above it and scrolls inside itself.
  function sizeResults() {
    // The menu search has no fixed height: the whole menu scrolls instead.
    if (panel.hidden || cfg.inDrawer) return;
    var vv = window.visualViewport;
    var bottom = vv ? vv.offsetTop + vv.height : window.innerHeight;
    var top = list.getBoundingClientRect().top;
    var room = bottom - top - 28;  // 28px = panel padding and a little space
    list.style.maxHeight = Math.max(110, Math.round(room)) + "px";
    // If the filters are open and everything still does not fit, the whole panel scrolls instead of running
    // off the bottom of the screen.
    panel.style.maxHeight = Math.max(160, Math.round(bottom - panel.getBoundingClientRect().top)) + "px";
    panel.style.overflowY = "auto";
  }
  if (window.visualViewport) {
    window.visualViewport.addEventListener("resize", sizeResults);
    window.visualViewport.addEventListener("scroll", sizeResults);
  }
  window.addEventListener("resize", sizeResults);

  function open() {
    box.classList.add("is-open");
    panel.hidden = false;
    backdrop.hidden = false;
    toggle.setAttribute("aria-expanded", "true");
    input.focus();
    loadIndex();
    render();
  }

  function close(returnFocus) {
    box.classList.remove("is-open");
    panel.hidden = true;
    backdrop.hidden = true;
    toggle.setAttribute("aria-expanded", "false");
    if (returnFocus) toggle.focus();
  }

  // Filters: three drop-down lists above the results. Course narrows the Unit list to that course's units;
  // Type picks lessons, unit overviews or the other pages. They work with the typed words, and on their own
  // too, so a visitor can browse "all lessons in Storage Devices" without typing anything.
  var filters = { course: "", unit: "", type: "" };
  var updateFilterButton = function () {};  // replaced when the filters are built
  var TYPE_CHOICES = [["Lesson", "Lessons"], ["Unit overview", "Unit overviews"], ["Test", "Multiple choice tests"], ["Other", "Courses and other pages"]];
  var unitSelect = null;
  var filtersBuilt = false;

  function typeOf(entry) {
    return entry.type === "Lesson" || entry.type === "Unit overview" || entry.type === "Test" ? entry.type : "Other";
  }

  // Fill the Unit list with the units of the chosen course (or of every course), in the order they first appear.
  function fillUnits() {
    if (!unitSelect) return;
    var seen = [];
    index.forEach(function (e) {
      if (e.unit && (!filters.course || e.course === filters.course) && seen.indexOf(e.unit) === -1) seen.push(e.unit);
    });
    unitSelect.textContent = "";
    unitSelect.appendChild(new Option("All units", ""));
    seen.forEach(function (u) { unitSelect.appendChild(new Option(u, u)); });
    if (seen.indexOf(filters.unit) === -1) filters.unit = "";
    unitSelect.value = filters.unit;
  }

  function buildFilters() {
    if (filtersBuilt) return;
    filtersBuilt = true;
    var courses = [];
    index.forEach(function (e) { if (e.course && courses.indexOf(e.course) === -1) courses.push(e.course); });
    var wrap = document.createElement("div");
    wrap.className = "search-filters";
    wrap.id = "search-filters";
    // On phones the lists are hidden behind a "Filters" button (the CSS shows the button only on small
    // screens), so the results keep the room above the keyboard.
    var filterBtn = document.createElement("button");
    filterBtn.type = "button";
    filterBtn.className = "search-filters-toggle";
    filterBtn.setAttribute("aria-expanded", "false");
    filterBtn.setAttribute("aria-controls", "search-filters");
    filterBtn.textContent = "Filters";
    filterBtn.addEventListener("click", function () {
      var openNow = wrap.classList.toggle("is-open");
      filterBtn.setAttribute("aria-expanded", openNow ? "true" : "false");
      requestAnimationFrame(sizeResults);
    });
    var clear = document.createElement("button");
    clear.type = "button";
    clear.className = "search-filters-clear";
    clear.textContent = "Clear filters";
    clear.hidden = true;
    updateFilterButton = function () {
      var n = (filters.course ? 1 : 0) + (filters.unit ? 1 : 0) + (filters.type ? 1 : 0);
      filterBtn.textContent = n ? "Filters (" + n + " on)" : "Filters";
      clear.hidden = !n;
    };
    function makeSelect(key, label, allText, options) {
      var field = document.createElement("label");
      var name = document.createElement("span");
      var select = document.createElement("select");
      name.textContent = label;
      select.appendChild(new Option(allText, ""));
      options.forEach(function (o) {
        select.appendChild(typeof o === "string" ? new Option(o, o) : new Option(o[1], o[0]));
      });
      select.addEventListener("change", function () {
        filters[key] = select.value;
        if (key === "course") fillUnits();
        updateFilterButton();
        render();
      });
      field.appendChild(name);
      field.appendChild(select);
      wrap.appendChild(field);
      return select;
    }
    makeSelect("course", "Course", "All courses", courses);
    unitSelect = makeSelect("unit", "Unit", "All units", []);
    makeSelect("type", "Type", "All types", TYPE_CHOICES);
    fillUnits();
    clear.addEventListener("click", function () {
      filters.course = filters.unit = filters.type = "";
      wrap.querySelectorAll("select").forEach(function (sel) { sel.value = ""; });
      fillUnits();
      updateFilterButton();
      render();
    });
    wrap.appendChild(clear);
    statusEl.parentNode.insertBefore(filterBtn, statusEl);
    statusEl.parentNode.insertBefore(wrap, statusEl);
  }

  function passesFilters(entry) {
    return (!filters.course || entry.course === filters.course) &&
           (!filters.unit || entry.unit === filters.unit) &&
           (!filters.type || typeOf(entry) === filters.type);
  }

  // How matching works:
  //  1. Whole words only, with plurals and a few common pairs matching each other ("cpu" finds processor).
  //     Every word typed must be found. Where it is found sets the score: title first, then headings, key words, unit
  //     name, course, summary and finally the lesson text. (A heading is a whole section on the topic, so it
  //     counts more than the key words list.) A typed phrase found in the title or in
  //     a heading scores extra, so "operating systems" ranks the lesson of that name first.
  //  2. If nothing has every word, the typed letters are treated as the start of a word, so a half-typed
  //     word still finds things ("netw" finds network).
  //  3. If still nothing, pages with some of the words are listed, the ones with most words first.
  var SYNONYMS = {
    pc: ["computer"], computer: ["pc"], laptop: ["notebook"], notebook: ["laptop"], cpu: ["processor"],
    processor: ["cpu"], ram: ["memory"], memory: ["ram"], ssd: ["solid"], hdd: ["hard"], wifi: ["wireless"],
    wireless: ["wifi"], email: ["mail"], mail: ["email"], web: ["internet", "website"], internet: ["web"],
    website: ["web"], db: ["database"], database: ["db"], virus: ["malware"], malware: ["virus"],
    password: ["authentication"], authentication: ["password"], lan: ["network"], wan: ["network"],
    phone: ["mobile", "smartphone"], mobile: ["phone"], smartphone: ["phone"], printer: ["printing"],
    ict: ["computing"], os: ["operating"]
  };
  // The typed words plus their synonyms, so a result that matches \"cpu\" can open at \"processor\" on the page.
  function withSynonyms(terms) {
    var all = terms.slice();
    terms.forEach(function (t) { (SYNONYMS[t] || []).forEach(function (s) { if (all.indexOf(s) === -1) all.push(s); }); });
    return all;
  }
  // The words to highlight on the page: each typed word, completed to the whole word written on the page
  // ("netw" becomes "network"). If a typed word is not on the page, its synonym as written there is used.
  // Only words the visitor typed (or their synonyms) are highlighted, never other words of a heading.
  function pageWords(entry, terms) {
    var text = entry.text || "";
    var out = [];
    function whole(term) {
      var m = new RegExp("\\b" + term.replace(/[^a-z0-9]/g, "") + "[a-z0-9]*", "i").exec(text);
      return m ? m[0] : "";
    }
    terms.forEach(function (t) {
      if (t.length < 2) return;
      var w = whole(t);
      if (!w) { var syn = SYNONYMS[t] || []; for (var i = 0; i < syn.length && !w; i++) w = whole(syn[i]); }
      w = w || t;
      if (out.indexOf(w) === -1) out.push(w);
    });
    return out.slice(0, 4).join(" ");
  }
  var FIELD_WEIGHTS = [["title", 10], ["headings", 7], ["keywords", 6], ["unit", 5], ["course", 3], ["summary", 3], ["text", 1]];

  function wordsOf(text) {
    var plain = String(text).toLowerCase();
    if (plain.normalize) plain = plain.normalize("NFD").replace(/[\u0300-\u036f]/g, "");
    return plain.match(/[a-z0-9]+/g) || [];
  }

  // The same word, allowing a plural on either side: tyre / tyres, box / boxes, battery / batteries.
  function sameWord(a, b) {
    if (a === b) return true;
    var longer = a.length > b.length ? a : b;
    var shorter = a.length > b.length ? b : a;
    if (shorter.length < 3) return false;
    return longer === shorter + "s" || longer === shorter + "es" ||
           (/y$/.test(shorter) && longer === shorter.slice(0, -1) + "ies");
  }

  // The words of each record, split by field (done once per record, the first time it is needed).
  function fieldsOf(entry) {
    if (!entry._words) {
      var words = {};
      FIELD_WEIGHTS.forEach(function (fw) {
        var value = entry[fw[0]];
        words[fw[0]] = wordsOf(Array.isArray(value) ? value.join(" ") : value || "");
      });
      entry._words = words;
      entry._flat = {};
      entry._flat.title = words.title.join(" ");
      entry._flat.headings = words.headings.join(" ");
    }
    return entry._words;
  }

  // How well one typed word matches a record: 0 means no match.
  function termScore(entry, term, allowPrefix) {
    var fields = fieldsOf(entry);
    var options = [term].concat(SYNONYMS[term] || []);
    var best = 0;
    FIELD_WEIGHTS.forEach(function (fw) {
      var words = fields[fw[0]];
      for (var w = 0; w < words.length; w++) {
        for (var n = 0; n < options.length; n++) {
          var weight = n === 0 ? fw[1] : fw[1] * 0.6;       // a synonym counts a little less
          if (sameWord(words[w], options[n])) {
            if (weight > best) best = weight;
          } else if (allowPrefix && options[n].length >= 2 && words[w].indexOf(options[n]) === 0) {
            if (weight * 0.3 > best) best = weight * 0.3;
          }
        }
        if (best >= fw[1]) break;   // cannot do better inside this field
      }
    });
    // A word used often in the lesson text suggests the lesson is about it: a small bonus, so pages that tie
    // on where the word is found are ordered by how much they say about it.
    if (best) {
      var used = 0, text = fields.text;
      for (var k = 0; k < text.length && used < 20; k++) {
        for (var m = 0; m < options.length; m++) { if (sameWord(text[k], options[m])) { used++; break; } }
      }
      best += Math.min(used, 20) * 0.3;
    }
    return best;
  }

  // Extra points when the typed words appear next to each other, in the title or in a heading.
  function phraseBonus(entry, terms) {
    if (terms.length < 2) return 0;
    fieldsOf(entry);
    var phrase = terms.join(" ");
    return (entry._flat.title.indexOf(phrase) !== -1 ? 15 : 0) + (entry._flat.headings.indexOf(phrase) !== -1 ? 6 : 0);
  }

  // The records that match the typed text, best first. "pool" is the list to search (all records by default).
  // Sets lastMode to "all" (every word found) or "some" (only some words found).
  var lastMode = "all";
  function search(query, pool) {
    var terms = wordsOf(query);
    if (!terms.length) return [];
    pool = pool || index;
    for (var pass = 0; pass < 3; pass++) {
      var results = [];
      pool.forEach(function (entry, position) {
        var total = 0, hits = 0;
        for (var i = 0; i < terms.length; i++) {
          var score = termScore(entry, terms[i], pass >= 1);
          if (score) { total += score; hits++; }
          else if (pass < 2) return;
        }
        if (!hits) return;
        total += phraseBonus(entry, terms);
        if (pass === 2) total += hits * 20;   // most words found comes first
        results.push({ entry: entry, score: total, position: position });
      });
      if (results.length) {
        lastMode = pass === 2 ? "some" : "all";
        results.sort(function (a, b) { return b.score - a.score || a.position - b.position; });
        return results.map(function (r) { return r.entry; });
      }
    }
    return [];
  }

  // Search log: records what visitors search for (the words only) in GoatCounter, a free,
  // cookie-free counter. Stays off until enabled is true and code is your GoatCounter site code.
  var LOG = {
    enabled: false,        // change to true after creating a GoatCounter site
    code: "your-site-code", // the name in https://your-site-code.goatcounter.com
    waitMs: 1500            // wait this long after typing stops, so "pl", "plu", "plug" count once
  };
  var logTimer = null;
  var lastLogged = "";

  function cleanQuery(query) {
    var q = query.trim().toLowerCase().replace(/\s+/g, " ").slice(0, 60);
    // Never log anything that looks like personal data (an email address or a long number).
    if (q.length < 3 || /@/.test(q) || /\d{5,}/.test(q)) return "";
    return q;
  }

  function sendLog(query, count) {
    var q = cleanQuery(query);
    if (!q || q === lastLogged) return;
    lastLogged = q;
    var event = { path: (count ? "search/" : "search-none/") + q, title: "Search: " + q, event: true };
    if (window.goatcounter && window.goatcounter.count) {
      window.goatcounter.count(event);
      return;
    }
    // Load the counter script once, then send the first search when it is ready.
    var s = document.createElement("script");
    s.async = true;
    s.src = "https://gc.zgo.at/count.js";
    s.setAttribute("data-goatcounter", "https://" + LOG.code + ".goatcounter.com/count");
    s.setAttribute("data-goatcounter-settings", JSON.stringify({ no_onload: true }));
    s.onload = function () { window.goatcounter.count(event); };
    document.head.appendChild(s);
  }

  // Call with the visitor's text and how many guides matched. Sends after typing pauses.
  function logSearch(query, count, now) {
    if (!LOG.enabled) return;
    clearTimeout(logTimer);
    if (now) { sendLog(query, count); return; }
    logTimer = setTimeout(function () { sendLog(query, count); }, LOG.waitMs);
  }

  // The phone menu (js/main.js) has its own search box and uses this to look guides up.
  if (!cfg.inDrawer) window.FixwiseSearch = {
    log: logSearch,
    find: function (query) {
      return search(query);
    },
    total: function () {
      return index.length;
    },
  };

  // Put text in an element, wrapping the typed words in <mark> so the visitor sees why a page matched.
  function highlight(el, text, terms) {
    var safe = terms.filter(function (t) { return t.length >= 2; })
      .map(function (t) { return t.replace(/[.*+?^${}()|[\]\\]/g, "\\$&"); });
    if (!safe.length) { el.textContent = text; return; }
    var re = new RegExp("(" + safe.map(function (t) { return t + "(?:e?s)?"; }).join("|") + ")", "ig");  // a plural ending is part of the match
    text.split(re).forEach(function (part, n) {
      if (n % 2) {
        var mark = document.createElement("mark");
        mark.textContent = part;
        el.appendChild(mark);
      } else if (part) {
        el.appendChild(document.createTextNode(part));
      }
    });
  }

  // A short piece of text around the first place a typed word is found: the lesson text first (where the page
  // will open), then the summary.
  // Returns { text: the snippet, word: the whole word as written on the page, or "" if none was found }.
  function snippetOf(entry, terms) {
    var text = entry.text || "";
    var low = text.toLowerCase();
    // A heading with a typed word in it comes first (that is where the page opens): the snippet starts at the
    // heading and shows what follows it. Otherwise the first place a typed word is found in the lesson text,
    // then in the summary.
    var heads = entry.headings || [];
    for (var h = 0; h < heads.length; h++) {
      var headLow = heads[h].toLowerCase();
      for (var ht = 0; ht < terms.length; ht++) {
        if (terms[ht].length >= 2 && headLow.indexOf(terms[ht]) !== -1) {
          var headAt = low.indexOf(headLow);
          if (headAt !== -1) {
            return { text: text.substr(headAt, 90) + (headAt + 90 < text.length ? "\u2026" : ""), word: heads[h] };
          }
        }
      }
    }
    var sources = [text, entry.summary || ""];
    for (var s = 0; s < sources.length; s++) {
      var lowSource = sources[s].toLowerCase();
      for (var t = 0; t < terms.length; t++) {
        var at = terms[t].length >= 2 ? lowSource.indexOf(terms[t]) : -1;
        if (at !== -1) {
          // The whole word around the match, as written.
          var start = at, end = at + terms[t].length;
          while (start > 0 && /[A-Za-z0-9]/.test(sources[s].charAt(start - 1))) start--;
          while (end < sources[s].length && /[A-Za-z0-9]/.test(sources[s].charAt(end))) end++;
          var from = Math.max(0, at - 28);
          var cut = sources[s].substr(from, 90);
          return { text: (from > 0 ? "\u2026" : "") + cut + (from + 90 < sources[s].length ? "\u2026" : ""),
                   word: sources[s].slice(start, end) };
        }
      }
    }
    var summary = entry.summary || "";
    return { text: summary.length > 90 ? summary.slice(0, 90) + "\u2026" : summary, word: "" };
  }

  var MAX_SHOWN = 40;

  function render() {
    var terms = wordsOf(input.value);
    list.textContent = "";
    requestAnimationFrame(sizeResults);

    if (indexState === "loading" || indexState === "idle") { statusEl.textContent = "Loading search\u2026"; return; }
    if (indexState === "failed") { statusEl.textContent = "Search could not be loaded. Please try again later."; return; }

    var filtering = !!(filters.course || filters.unit || filters.type);
    if (!terms.length && !filtering) {
      statusEl.textContent = "Type to search " + index.length + " pages, or use the filters to browse by course, unit or type.";
      return;
    }

    var allowed = index.filter(passesFilters);
    var found = terms.length ? search(input.value, allowed) : allowed;

    if (terms.length) logSearch(input.value, found.length);

    if (!found.length) {
      statusEl.textContent = filtering
        ? "Nothing found. Try a shorter word, or clear the filters."
        : "Nothing found. Try a shorter or different word.";
      return;
    }

    var shown = found.slice(0, MAX_SHOWN);
    var count = found.length + (found.length === 1 ? " result" : " results");
    statusEl.textContent = (terms.length && lastMode === "some" ? "No page has every word. Showing pages with some of them: " : "") +
      count + (found.length > shown.length ? " (showing the best " + shown.length + ")" : "");

    shown.forEach(function (entry) {
      var li = document.createElement("li");
      var a = document.createElement("a");
      var title = document.createElement("strong");
      var where = document.createElement("small");
      var snippet = document.createElement("span");

      a.href = root + entry.href;
      highlight(title, entry.title, terms);
      where.textContent = [entry.type === "Unit overview" ? "Unit overview" : entry.type === "Lesson" ? "Lesson" : entry.type === "Test" ? "Multiple choice test" : "",
                           entry.course, entry.unit && entry.unit !== entry.title ? entry.unit : ""]
        .filter(Boolean).join(" \u203a ");
      snippet.className = "search-snippet";
      var found = snippetOf(entry, withSynonyms(terms));
      var text = found.text;
      highlight(snippet, text, terms);
      // Open the lesson at the word: js/main.js reads ?find=, skips the summary and key words at the top of
      // the page, highlights the word in the lesson text and scrolls to the first one.
      if (found.word && (entry.type === "Lesson" || entry.type === "Unit overview")) {
        // Open at the word as it is written on the page (for example 'network' when 'netw' was typed).
        a.href += "?find=" + encodeURIComponent(pageWords(entry, terms));
      }

      a.appendChild(title);
      a.appendChild(document.createElement("br"));
      a.appendChild(where);
      if (text) { a.appendChild(snippet); }
      li.appendChild(a);
      list.appendChild(li);
    });
  }

  toggle.addEventListener("click", function () {
    if (panel.hidden) {
      open();
    } else {
      close(true);
    }
  });

  input.addEventListener("input", render);

  input.addEventListener("keydown", function (event) {
    if (event.key === "Escape") {
      close(true);
    } else if (event.key === "Enter") {
      var first = list.querySelector("a");
      if (first) window.location.href = first.href;
    } else if (event.key === "ArrowDown") {
      var link = list.querySelector("a");
      if (link) {
        event.preventDefault();
        link.focus();
      }
    }
  });

  // Arrow keys move between results; Up from the first result returns to the search field.
  list.addEventListener("keydown", function (event) {
    var link = event.target.closest("a");
    if (!link) return;
    var items = Array.prototype.slice.call(list.querySelectorAll("a"));
    var at = items.indexOf(link);
    if (event.key === "ArrowDown" && items[at + 1]) { event.preventDefault(); items[at + 1].focus(); }
    else if (event.key === "ArrowUp") { event.preventDefault(); (items[at - 1] || input).focus(); }
  });

  // Click anywhere outside the header closes the panel.
  document.addEventListener("click", function (event) {
    if (!panel.hidden && !event.target.closest(cfg.scope)) {
      close(false);
    }
  });

  // The phone menu button closes an open search panel as it opens the menu. (The menu's own code
  // in main.js runs on the same click; this only closes the search.)
  var menuButton = document.getElementById("menuToggle");
  if (menuButton && !cfg.inDrawer) {
    menuButton.addEventListener("click", function () {
      if (!panel.hidden) close(false);
    });
  }
}

setupSearch({ toggle: "searchToggle", panel: "site-search", input: "site-search-input",
  list: "site-search-results", status: "site-search-status", box: "site-search-box", scope: ".site-header" });
