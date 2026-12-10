/* Site-wide search. The search button in the header opens a panel that searches every lesson, unit overview,
   test, news week, blog article and information page. The index (js/search-index.js, written by generate.py) is
   loaded the first time the panel opens, so ordinary page views do not download it.

   Each page in the index is split into sections (heading level, heading, text). A match in the page title (its
   h1) counts most, then an h2, then an h3, then key words and the summary, then the text. Each result links to the
   best matching section: the page opens there with the searched words highlighted (js/main.js reads ?find= and
   &sec=). Buttons above the results narrow them to one part of the site. */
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
    if (window.FIXWISE_SEARCH) { ready(window.FIXWISE_SEARCH); return; }
    indexState = "loading";
    var script = document.createElement("script");
    // ?v= changes whenever the site's content changes, so an old cached copy of the search data is never used.
    var version = document.body.getAttribute("data-search-v");
    script.src = root + "js/search-index.js" + (version ? "?v=" + version : "");
    script.onload = function () { ready(window.FIXWISE_SEARCH || []); render(); };
    script.onerror = function () { indexState = "failed"; render(); };
    document.head.appendChild(script);
  }

  function ready(data) {
    index = data;
    index.forEach(prepare);
    indexState = "ready";
    buildFilters();
  }

  // ---------- Opening, closing and sizing ----------

  // A dark layer over the page while search is open, so the results stand out. It sits just below the
  // header (the header and the search panel stay bright). Clicking it closes search.
  var backdrop = document.createElement("div");
  backdrop.className = "search-backdrop";
  backdrop.hidden = true;
  document.body.appendChild(backdrop);
  backdrop.addEventListener("click", function () { close(false); });

  // Keep the panel inside the part of the screen that is actually visible. On a phone the on-screen keyboard
  // covers the bottom half, so the results list shrinks to end GAP pixels above it and scrolls inside itself.
  var GAP = 16;
  function sizeResults() {
    if (panel.hidden) return;
    var vv = window.visualViewport;
    var bottom = (vv ? vv.offsetTop + vv.height : window.innerHeight) - GAP;
    var panelTop = panel.getBoundingClientRect().top;
    var listTop = list.getBoundingClientRect().top;
    // 18px = the panel's bottom padding (16px) and border (2px).
    list.style.maxHeight = Math.max(120, Math.round(bottom - listTop - 18)) + "px";
    panel.style.maxHeight = Math.max(180, Math.round(bottom - panelTop)) + "px";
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

  // ---------- Filters: one row of buttons, one per part of the site ----------
  // "All" plus Lessons, Tests, each news section and the Blog. Information pages (About us, Contact us and so on)
  // are still found by name under All, but have no button of their own. When Lessons, Tests or Blog is chosen,
  // one list appears for narrowing to a unit (or a blog category). Each button shows how many results it has.

  var filters = { area: "all", unit: "" };
  var FIXED_LABELS = { lessons: "Lessons", tests: "Tests", blog: "Blog" };
  var AREA_ORDER = ["lessons", "tests"];   // then the news sections, then the blog
  var areas = [];          // [{ key, label, button, count }]
  var chipRow = null, unitWrap = null, unitSelect = null, filtersBuilt = false;

  function areaLabel(key) {
    if (FIXED_LABELS[key]) return FIXED_LABELS[key];
    for (var i = 0; i < index.length; i++) {
      if (index[i].href === key + "/index.html") return index[i].title;   // the news section's own name
    }
    return key;
  }

  function buildFilters() {
    if (filtersBuilt) return;
    filtersBuilt = true;
    var keys = [];
    index.forEach(function (e) { if (e.area !== "pages" && keys.indexOf(e.area) === -1) keys.push(e.area); });
    keys.sort(function (a, b) {
      function rank(k) { var i = AREA_ORDER.indexOf(k); return i !== -1 ? i : k === "blog" ? 99 : 50; }
      return rank(a) - rank(b);
    });

    chipRow = document.createElement("div");
    chipRow.className = "search-chips";
    chipRow.setAttribute("role", "group");
    chipRow.setAttribute("aria-label", "Show results from");
    [{ key: "all", label: "All" }].concat(keys.map(function (k) { return { key: k, label: areaLabel(k) }; }))
      .forEach(function (area) {
        var btn = document.createElement("button");
        btn.type = "button";
        btn.className = "search-chip";
        btn.setAttribute("aria-pressed", area.key === filters.area ? "true" : "false");
        var name = document.createElement("span");
        name.textContent = area.label;
        var count = document.createElement("span");
        count.className = "search-chip-count";
        btn.appendChild(name);
        btn.appendChild(count);
        btn.addEventListener("click", function () {
          filters.area = area.key;
          filters.unit = "";
          areas.forEach(function (a) { a.button.setAttribute("aria-pressed", a.key === area.key ? "true" : "false"); });
          fillUnits();
          render();
          btn.scrollIntoView({ block: "nearest", inline: "nearest" });
        });
        area.button = btn;
        area.count = count;
        areas.push(area);
        chipRow.appendChild(btn);
      });

    unitWrap = document.createElement("label");
    unitWrap.className = "search-unit";
    unitWrap.hidden = true;
    var unitName = document.createElement("span");
    unitName.className = "visually-hidden";
    unitName.textContent = "Narrow to";
    unitSelect = document.createElement("select");
    unitSelect.addEventListener("change", function () { filters.unit = unitSelect.value; render(); });
    unitWrap.appendChild(unitName);
    unitWrap.appendChild(unitSelect);

    statusEl.parentNode.insertBefore(chipRow, statusEl);
    statusEl.parentNode.insertBefore(unitWrap, statusEl);
  }

  // The unit list for the chosen part of the site, grouped by course, in menu order.
  function fillUnits() {
    if (!unitSelect) return;
    var groups = {}, order = [];
    index.forEach(function (e) {
      if (e.area !== filters.area || !e.unit) return;
      var g = e.course || "";
      if (!groups[g]) { groups[g] = []; order.push(g); }
      if (groups[g].indexOf(e.unit) === -1) groups[g].push(e.unit);
    });
    unitSelect.textContent = "";
    var units = order.reduce(function (n, g) { return n + groups[g].length; }, 0);
    unitWrap.hidden = filters.area === "all" || units < 2;
    if (unitWrap.hidden) return;
    unitSelect.appendChild(new Option(filters.area === "blog" ? "All categories" : "All units", ""));
    order.forEach(function (g) {
      var parent = unitSelect;
      if (g && order.length > 1) { parent = document.createElement("optgroup"); parent.label = g; unitSelect.appendChild(parent); }
      groups[g].forEach(function (u) { parent.appendChild(new Option(u, u)); });
    });
    unitSelect.value = filters.unit;
  }

  function inArea(entry) { return filters.area === "all" || entry.area === filters.area; }
  function passesFilters(entry) { return inArea(entry) && (!filters.unit || entry.unit === filters.unit); }

  // ---------- Matching and ranking ----------
  //  Whole words, with plurals and a few common pairs matching each other ("cpu" finds processor). Every typed
  //  word must be found, and the last word may be half typed ("netw" finds network). If nothing matches, each
  //  word may be a start of a word, then a one-letter typo is corrected from the site's own words, and only then
  //  are pages with some of the words listed.
  var SYNONYMS = {
    pc: ["computer"], computer: ["pc"], laptop: ["notebook"], notebook: ["laptop"], cpu: ["processor"],
    processor: ["cpu"], ram: ["memory"], memory: ["ram"], ssd: ["solid"], hdd: ["hard"], wifi: ["wireless"],
    wireless: ["wifi"], email: ["mail"], mail: ["email"], web: ["internet", "website"], internet: ["web"],
    website: ["web"], db: ["database"], database: ["db"], virus: ["malware"], malware: ["virus"],
    password: ["authentication"], authentication: ["password"], lan: ["network"], wan: ["network"],
    phone: ["mobile", "smartphone"], mobile: ["phone"], smartphone: ["phone"], printer: ["printing"],
    ict: ["computing"], os: ["operating"], ai: ["artificial"], game: ["gaming"], gaming: ["game"],
    console: ["consoles"], arcade: ["arcades"]
  };
  // Where a word is found, and what it is worth. The title is the page's h1.
  var W = { title: 12, h2: 8, h3: 6, keywords: 6, unit: 4, summary: 3, course: 2, text: 1 };

  function wordsOf(text) {
    var plain = String(text || "").toLowerCase();
    if (plain.normalize) plain = plain.normalize("NFD").replace(/[̀-ͯ]/g, "");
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

  // Split each record into word lists once, when the index loads. Each section remembers its heading words, its
  // text words, the nearest h2 above it (so an h3 such as "What happened" can be shown with its story) and how
  // many earlier sections share its heading (so the page can open at the right one of several).
  var vocabulary = {};
  function prepare(e) {
    e._title = wordsOf(e.title);
    e._keywords = wordsOf(e.keywords);
    e._unit = wordsOf(e.unit);
    e._summary = wordsOf(e.summary);
    e._course = wordsOf(e.course);
    var seen = {}, parent = "";
    e._secs = (e.s || []).map(function (sec) {
      var head = sec[1] || "";
      if (sec[0] === 2) parent = head;
      var key = head.toLowerCase();
      var n = seen[key] || 0;
      seen[key] = n + 1;
      var item = { level: sec[0], head: head, text: sec[2] || "", parent: sec[0] === 3 ? parent : "",
                   n: n, hw: wordsOf(head), tw: wordsOf(sec[2]) };
      item.hw.concat(item.tw).forEach(function (w) { vocabulary[w] = 1; });
      return item;
    });
    e._title.concat(e._keywords, e._summary).forEach(function (w) { vocabulary[w] = 1; });
  }

  // How a typed word (with its stand-ins) matches one word on the page: 0 means no match.
  // options: [{ w: word, f: factor, prefix: true when a half-typed word may match the start of a word }]
  function matchWord(word, options) {
    var best = 0;
    for (var i = 0; i < options.length; i++) {
      var o = options[i];
      if (sameWord(word, o.w)) { if (o.f > best) best = o.f; }
      else if (o.prefix && o.w.length >= 2 && word.lastIndexOf(o.w, 0) === 0) { if (o.f * 0.45 > best) best = o.f * 0.45; }
    }
    return best;
  }
  function bestIn(words, options) {
    var best = 0;
    for (var i = 0; i < words.length && best < 1; i++) { var m = matchWord(words[i], options); if (m > best) best = m; }
    return best;
  }
  function countIn(words, options) {
    var n = 0;
    for (var i = 0; i < words.length; i++) if (matchWord(words[i], options)) n++;
    return n;
  }

  // Up to two of the site's own words one letter away from a typed word (a typo), for the third pass.
  function nearWords(term) {
    if (term.length < 4) return [];
    var out = [];
    for (var w in vocabulary) {
      if (Math.abs(w.length - term.length) > 1 || w === term) continue;
      if (oneEdit(term, w)) { out.push(w); if (out.length >= 2) break; }
    }
    return out;
  }
  function oneEdit(a, b) {
    if (a.length > b.length) { var t = a; a = b; b = t; }
    var i = 0, j = 0, edits = 0;
    while (i < a.length && j < b.length) {
      if (a[i] === b[j]) { i++; j++; continue; }
      if (++edits > 1) return false;
      if (a.length === b.length) {
        if (a[i + 1] === b[j] && a[i] === b[j + 1]) { i += 2; j += 2; continue; }   // swapped letters
        i++; j++;
      } else { j++; }
    }
    return edits + (b.length - j) + (a.length - i) <= 1;
  }

  // The stand-ins for each typed word on a given pass:
  //  pass 0: the word, its synonyms (worth a little less) and, for the last word only, a half-typed start
  //  pass 1: every word may be a half-typed start
  //  pass 2: also one-letter typo corrections
  var corrections = {};
  function optionsFor(terms, pass) {
    return terms.map(function (t, i) {
      var prefix = pass >= 1 || i === terms.length - 1;
      var opts = [{ w: t, f: 1, prefix: prefix }];
      (SYNONYMS[t] || []).forEach(function (s) { opts.push({ w: s, f: 0.6, prefix: false }); });
      if (pass >= 2) {
        if (!(t in corrections)) corrections[t] = nearWords(t);
        corrections[t].forEach(function (s) { opts.push({ w: s, f: 0.5, prefix: false }); });
      }
      return opts;
    });
  }

  // Score one record. Returns null if a typed word is missing (unless some words are enough), otherwise
  // { score, hits, section } where section is the best place on the page to open.
  function scoreEntry(e, terms, opts, needAll) {
    var total = 0, hits = 0;
    for (var t = 0; t < opts.length; t++) {
      var o = opts[t];
      var best = Math.max(W.title * bestIn(e._title, o), W.keywords * bestIn(e._keywords, o),
                          W.unit * bestIn(e._unit, o), W.summary * bestIn(e._summary, o), W.course * bestIn(e._course, o));
      var used = 0;
      for (var s = 0; s < e._secs.length; s++) {
        var sec = e._secs[s];
        if (best < W.h2) {
          var h = bestIn(sec.hw, o);
          if (h) best = Math.max(best, (sec.level === 2 ? W.h2 : W.h3) * h);
        }
        if (used < 12) used += countIn(sec.tw, o);
      }
      if (!best && used) best = W.text;
      if (!best) { if (needAll) return null; continue; }
      hits++;
      // A word used often suggests the page is about it: a small bonus (at most 3, less than the gap between two
      // places a word can be found), so pages that tie on where the word is found are ordered by how much they say.
      total += best + Math.min(used, 12) * 0.25;
    }
    if (!hits) return null;
    var phrase = terms.length > 1 ? terms.join(" ") : "";
    if (phrase) {
      if (e._title.join(" ").indexOf(phrase) !== -1) total += 18;
      else if (e._secs.some(function (sec) { return sec.hw.join(" ").indexOf(phrase) !== -1; })) total += 9;
    }
    var titleText = e._title.join(" "), typed = terms.join(" ");
    if (titleText === typed) total += 20;                          // the page is called exactly what was typed
    else if (titleText.lastIndexOf(typed + " ", 0) === 0) total += 10;   // the title starts with it
    // A page whose title (its h1) has every typed word is about them, so it opens at the top, at the title.
    var inTitle = opts.every(function (o) { return bestIn(e._title, o) > 0; });
    return { score: total, hits: hits, section: inTitle ? null : bestSection(e, opts, phrase) };
  }

  // The section to open the page at, in a strict order: an h2 whose heading has the words beats any h3 whose
  // heading has them, which beats any section that only mentions them in its text. Within the same rank, a section
  // with every word beats one with some, then a phrase match, then more mentions, then the earlier section.
  // Null if the words are only in the title or summary, so the page opens at the top.
  function bestSection(e, opts, phrase) {
    var best = null, bestScore = 0;
    for (var s = 0; s < e._secs.length; s++) {
      var sec = e._secs[s], inHead = 0, found = 0, mentions = 0;
      for (var t = 0; t < opts.length; t++) {
        var h = bestIn(sec.hw, opts[t]);
        var n = countIn(sec.tw, opts[t]);
        if (h) inHead++;
        if (h || n) found++;
        mentions += Math.min(n, 8);
      }
      if (!found) continue;
      var rank = inHead && sec.level === 2 ? 3 : inHead && sec.level === 3 ? 2 : 1;
      var score = rank * 10000 + inHead * 1000 + (found === opts.length ? 500 : found * 50) +
                  (phrase && (sec.head + " " + sec.text).toLowerCase().indexOf(phrase) !== -1 ? 100 : 0) + mentions;
      if (score > bestScore) { bestScore = score; best = sec; }
    }
    return best;
  }

  // The records that match the typed text, best first. Sets lastMode: "all", "prefix", "typo" or "some".
  var lastMode = "all";
  var STOP = ["a", "an", "the", "and", "or", "of", "to", "in", "on", "for", "is", "are", "was", "it", "its",
              "what", "how", "why", "when", "who", "with", "by", "at", "from", "do", "does"];
  function termsOf(query) {
    var all = wordsOf(query);
    var kept = all.filter(function (t) { return STOP.indexOf(t) === -1; });
    return kept.length ? kept : all;
  }
  function search(query, pool) {
    var terms = termsOf(query);
    if (!terms.length) return [];
    pool = pool || index;
    for (var pass = 0; pass < 4; pass++) {
      var opts = optionsFor(terms, Math.min(pass, 2));
      var results = [];
      pool.forEach(function (entry, position) {
        var r = scoreEntry(entry, terms, opts, pass < 3);
        if (!r) return;
        if (pass === 3) r.score += r.hits * 25;   // most words found comes first
        r.entry = entry;
        r.position = position;
        results.push(r);
      });
      if (results.length) {
        lastMode = ["all", "prefix", "typo", "some"][pass];
        results.sort(function (a, b) { return b.score - a.score || a.position - b.position; });
        return results;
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

  // The phone menu (js/main.js) uses this to log its own searches.
  window.FixwiseSearch = {
    log: logSearch,
    find: function (query) { return search(query).map(function (r) { return r.entry; }); },
    total: function () { return index.length; }
  };

  // ---------- Showing the results ----------

  // Put text in an element, wrapping the matched words in <mark> so the visitor sees why a page matched.
  // Whole words (and their plurals) only, except the half-typed last word, which may be the start of a word.
  var prefixWord = "";
  function highlight(el, text, words) {
    var safe = words.filter(function (t) { return t.length >= 2 && /^[a-z0-9]+$/.test(t); });
    if (!safe.length) { el.textContent = text; return; }
    var re = new RegExp("\\b(" + safe.map(function (t) {
      return t === prefixWord || prefixWord === "*" ? t + "[a-z0-9]*" : t + "(?:e?s)?\\b";
    }).join("|") + ")", "ig");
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

  // The words to highlight: the typed words, their synonyms and any typo corrections.
  function markWords(terms) {
    var out = [];
    terms.forEach(function (t) {
      [t].concat(SYNONYMS[t] || [], lastMode === "typo" ? corrections[t] || [] : []).forEach(function (w) {
        if (out.indexOf(w) === -1) out.push(w);
      });
    });
    return out;
  }

  // The words the page should highlight, as written on the page ("netw" becomes "network").
  function pageWords(section, entry, words) {
    var text = section ? section.head + " " + section.text : entry.title + " " + (entry.summary || "");
    var out = [];
    words.forEach(function (t) {
      if (t.length < 2) return;
      var m = new RegExp("\\b" + t + "[a-z0-9]*", "i").exec(text);
      if (!m) return;
      var w = m[0].toLowerCase();
      // The page highlights a word with or without a plural ending, so "networks" is sent as "network" when the
      // section uses the singular too (otherwise the singular would not be highlighted).
      var single = w.replace(/e?s$/, "");
      if (single !== w && single.length >= 3 && new RegExp("\\b" + single + "\\b", "i").test(text)) w = single;
      if (out.indexOf(w) === -1) out.push(w);
    });
    return out.slice(0, 4).join(" ");
  }

  // About 150 characters of the section around the first matched word, cut at word boundaries.
  function snippetOf(entry, section, words) {
    var text = section ? section.text : "";
    if (!text) text = entry.summary || "";
    var low = text.toLowerCase(), at = -1;
    words.forEach(function (w) {
      var m = new RegExp("\\b" + w).exec(low);
      if (m && (at === -1 || m.index < at)) at = m.index;
    });
    if (at === -1) at = 0;
    var from = Math.max(0, at - 50);
    if (from > 0) { var sp = text.indexOf(" ", from); from = sp !== -1 && sp < at ? sp + 1 : from; }
    var to = Math.min(text.length, from + 160);
    if (to < text.length) { var sp2 = text.lastIndexOf(" ", to); if (sp2 > at) to = sp2; }
    return (from > 0 ? "…" : "") + text.slice(from, to) + (to < text.length ? "…" : "");
  }

  var TYPE_NAMES = { "Lesson": "Lesson", "Unit overview": "Unit overview", "Test": "Multiple choice test",
                     "Course": "Course", "News": "News", "Blog": "Blog", "Page": "Page", "Guide": "Guide" };

  function metaOf(entry) {
    var name = entry.type === "News" ? areaLabel(entry.area) : TYPE_NAMES[entry.type] || entry.type;
    var parts = [name];
    if (entry.course && entry.course !== entry.title) parts.push(entry.course);
    if (entry.unit && entry.unit !== entry.title) parts.push(entry.unit);
    return parts.join(" › ");
  }

  // Recent searches (this browser only), shown when the box is empty. Storage can be missing or blocked.
  var RECENT_KEY = "cl-recent-searches";
  function recent() {
    try { return JSON.parse(localStorage.getItem(RECENT_KEY) || "[]"); } catch (e) { return []; }
  }
  function remember(query) {
    var q = query.trim().replace(/\s+/g, " ").slice(0, 60);
    if (q.length < 2 || /@/.test(q) || /\d{5,}/.test(q)) return;
    var items = recent().filter(function (r) { return r.toLowerCase() !== q.toLowerCase(); });
    items.unshift(q);
    try { localStorage.setItem(RECENT_KEY, JSON.stringify(items.slice(0, 5))); } catch (e) {}
  }

  var MAX_SHOWN = 40;

  function updateCounts(counts) {
    areas.forEach(function (a) {
      var n = counts ? (a.key === "all" ? counts.all : counts[a.key] || 0) : null;
      a.count.textContent = n === null ? "" : String(n);
      a.button.classList.toggle("is-empty", n === 0);
    });
  }

  function render() {
    var terms = termsOf(input.value);
    list.textContent = "";
    requestAnimationFrame(sizeResults);

    if (indexState === "loading" || indexState === "idle") { statusEl.textContent = "Loading search…"; return; }
    if (indexState === "failed") { statusEl.textContent = "Search could not be loaded. Please try again later."; return; }

    // Nothing typed: browse the chosen part of the site, or show recent searches.
    if (!terms.length) {
      updateCounts(null);
      if (filters.area === "all") {
        statusEl.textContent = "Search " + index.length + " pages: lessons, tests, news and blog articles.";
        var past = recent();
        if (past.length) {
          var li = document.createElement("li");
          li.className = "search-recent";
          var label = document.createElement("span");
          label.textContent = "Recent searches";
          li.appendChild(label);
          past.forEach(function (q) {
            var b = document.createElement("button");
            b.type = "button";
            b.textContent = q;
            b.addEventListener("click", function () { input.value = q; render(); input.focus(); });
            li.appendChild(b);
          });
          list.appendChild(li);
        }
        return;
      }
      var browse = index.filter(passesFilters);
      statusEl.textContent = browse.length + (browse.length === 1 ? " page" : " pages") + ". Type to search them.";
      browse.slice(0, MAX_SHOWN).forEach(function (entry) { list.appendChild(resultItem({ entry: entry, section: null }, [])); });
      return;
    }

    // Count every part of the site from one search, so each button shows its number.
    var all = search(input.value, index);
    var counts = { all: all.length };
    all.forEach(function (r) { counts[r.entry.area] = (counts[r.entry.area] || 0) + 1; });
    updateCounts(counts);
    var found = all.filter(function (r) { return passesFilters(r.entry); });

    logSearch(input.value, found.length);

    if (!found.length) {
      statusEl.textContent = all.length
        ? "Nothing in this part of the site. Choose All to see " + all.length + (all.length === 1 ? " result." : " results.")
        : "Nothing found. Try a shorter or different word.";
      return;
    }

    var shown = found.slice(0, MAX_SHOWN);
    var words = markWords(terms);
    // The last word may still be half typed, and every word may be after a "starts with" match.
    prefixWord = lastMode === "prefix" || lastMode === "some" ? "*" : terms[terms.length - 1];
    var note = "";
    if (lastMode === "some") note = "No page has every word. Showing pages with some of them. ";
    if (lastMode === "typo") {
      var fixed = terms.map(function (t) { return (corrections[t] || [])[0] || t; }).join(" ");
      note = "Showing results for “" + fixed + "”. ";
    }
    statusEl.textContent = note + found.length + (found.length === 1 ? " result" : " results") +
      (found.length > shown.length ? " (showing the best " + shown.length + ")" : "");

    shown.forEach(function (r) { list.appendChild(resultItem(r, words)); });
  }

  // One result: what and where it is, its title, the section it opens at, and the text around the match.
  function resultItem(r, words) {
    var entry = r.entry, section = r.section;
    var li = document.createElement("li");
    var a = document.createElement("a");
    var where = document.createElement("small");
    var title = document.createElement("strong");
    a.href = root + entry.href;
    where.className = "search-meta";
    where.textContent = metaOf(entry);
    highlight(title, entry.title, words);
    a.appendChild(where);
    a.appendChild(title);

    if (words.length) {
      if (section && section.head) {
        var sec = document.createElement("span");
        sec.className = "search-section";
        highlight(sec, (section.parent ? section.parent + " › " : "") + section.head, words);
        a.appendChild(sec);
      }
      var snippet = document.createElement("span");
      snippet.className = "search-snippet";
      highlight(snippet, snippetOf(entry, section, words), words);
      a.appendChild(snippet);
      // Open the page at the section, with the words highlighted (js/main.js reads find, sec, n and parent).
      // A page whose title matched opens at the top (top=1), with the words still highlighted.
      if (!section && entry.type !== "Test" && entry.s && entry.s.length) {
        a.href += "?find=" + encodeURIComponent(pageWords(null, entry, words) || words.join(" ")) + "&top=1";
      } else if (section && entry.type !== "Test") {
        var params = "?find=" + encodeURIComponent(pageWords(section, entry, words) || words.join(" "));
        if (section.head) {
          params += "&sec=" + encodeURIComponent(section.head);
          if (section.n) params += "&n=" + section.n;
          if (section.parent) params += "&parent=" + encodeURIComponent(section.parent);
        }
        a.href += params;
      }
      a.addEventListener("click", function () { remember(input.value); });
    } else if (entry.summary) {
      var summary = document.createElement("span");
      summary.className = "search-snippet";
      summary.textContent = entry.summary;
      a.appendChild(summary);
    }
    li.appendChild(a);
    return li;
  }

  // ---------- Keyboard and clicks ----------

  toggle.addEventListener("click", function () {
    if (panel.hidden) open(); else close(true);
  });

  var pending = false;
  input.addEventListener("input", function () {
    if (pending) return;
    pending = true;
    requestAnimationFrame(function () { pending = false; render(); });
  });

  input.addEventListener("keydown", function (event) {
    if (event.key === "Escape") {
      close(true);
    } else if (event.key === "Enter") {
      var first = list.querySelector("a");
      if (first) { remember(input.value); window.location.href = first.href; }
    } else if (event.key === "ArrowDown") {
      var link = list.querySelector("a, button");
      if (link) { event.preventDefault(); link.focus(); }
    }
  });

  // Arrow keys move between results; Up from the first result returns to the search field.
  list.addEventListener("keydown", function (event) {
    var item = event.target.closest("a, button");
    if (!item) return;
    var items = Array.prototype.slice.call(list.querySelectorAll("a, button"));
    var at = items.indexOf(item);
    if (event.key === "ArrowDown" && items[at + 1]) { event.preventDefault(); items[at + 1].focus(); }
    else if (event.key === "ArrowUp") { event.preventDefault(); (items[at - 1] || input).focus(); }
    else if (event.key === "Escape") { close(true); }
  });

  // "/" or Ctrl+K (Cmd+K on a Mac) opens search from anywhere on the page.
  document.addEventListener("keydown", function (event) {
    var typing = event.target && event.target.closest && event.target.closest("input, textarea, select, [contenteditable='true']");
    var key = (event.key || "").toLowerCase();
    if ((key === "/" && !typing && !event.ctrlKey && !event.metaKey) || (key === "k" && (event.ctrlKey || event.metaKey))) {
      event.preventDefault();
      if (panel.hidden) open(); else input.focus();
    }
  });

  // Click anywhere outside the header closes the panel.
  document.addEventListener("click", function (event) {
    if (!panel.hidden && !event.target.closest(cfg.scope)) close(false);
  });

  // The phone menu button closes an open search panel as it opens the menu. (The menu's own code
  // in main.js runs on the same click; this only closes the search.)
  var menuButton = document.getElementById("menuToggle");
  if (menuButton) {
    menuButton.addEventListener("click", function () { if (!panel.hidden) close(false); });
  }
}

setupSearch({ toggle: "searchToggle", panel: "site-search", input: "site-search-input",
  list: "site-search-results", status: "site-search-status", box: "site-search-box", scope: ".site-header" });
