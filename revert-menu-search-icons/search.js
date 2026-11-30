/* Site-wide search. The search button in the header opens a panel that searches every guide.
   Needs js/search-index.js (written by generate.py) to be loaded first. */
(function () {
  var toggle = document.getElementById("searchToggle");
  var panel = document.getElementById("site-search");
  var input = document.getElementById("site-search-input");
  var list = document.getElementById("site-search-results");
  var statusEl = document.getElementById("site-search-status");
  var box = document.getElementById("site-search-box");
  if (!toggle || !panel || !input || !list || !statusEl || !box) return;

  var root = document.body.getAttribute("data-root") || "";
  var index = window.FIXWISE_SEARCH || [];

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
    if (panel.hidden) return;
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
    render();
  }

  function close(returnFocus) {
    box.classList.remove("is-open");
    panel.hidden = true;
    backdrop.hidden = true;
    toggle.setAttribute("aria-expanded", "false");
    if (returnFocus) toggle.focus();
  }

  // Filters: two drop-down lists above the results (category and difficulty). They work with the typed
  // words, and on their own too, so a visitor can browse "Easy guides in Cooking" without typing.
  // Built here from the search index, so the page template does not change.
  var filters = { category: "", difficulty: "", time: "" };
  var updateFilterButton = function () {};  // replaced when the filters are built
  // Time choices: the value is the longest a guide may take, in minutes ("over" means more than an hour).
  var TIME_CHOICES = [["5", "Up to 5 minutes"], ["15", "Up to 15 minutes"], ["30", "Up to 30 minutes"],
                      ["60", "Up to 1 hour"], ["over", "Over 1 hour"]];
  (function buildFilters() {
    var categories = [];
    index.forEach(function (e) { if (categories.indexOf(e.category) === -1) categories.push(e.category); });
    categories.sort();
    var levels = ["Easy", "Medium", "Hard"].filter(function (d) {
      return index.some(function (e) { return e.difficulty === d; });
    });
    var wrap = document.createElement("div");
    wrap.className = "search-filters";
    wrap.id = "search-filters";
    // On phones the three lists are hidden behind a "Filters" button (the CSS shows the button only on
    // small screens), so the results keep the room above the keyboard.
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
    updateFilterButton = function () {
      var n = (filters.category ? 1 : 0) + (filters.difficulty ? 1 : 0) + (filters.time ? 1 : 0);
      filterBtn.textContent = n ? "Filters (" + n + " on)" : "Filters";
    };
    function makeSelect(key, label, allText, options) {
      var field = document.createElement("label");
      var name = document.createElement("span");
      var select = document.createElement("select");
      name.textContent = label;
      select.appendChild(new Option(allText, ""));
      options.forEach(function (o) {
        // An option is either a plain word, or a [value, label] pair.
        select.appendChild(typeof o === "string" ? new Option(o, o) : new Option(o[1], o[0]));
      });
      select.addEventListener("change", function () {
        filters[key] = select.value;
        updateFilterButton();
        render();
      });
      field.appendChild(name);
      field.appendChild(select);
      wrap.appendChild(field);
    }
    makeSelect("category", "Category", "All categories", categories);
    if (levels.length) makeSelect("difficulty", "Difficulty", "Any difficulty", levels);
    if (index.some(function (e) { return typeof e.minutes === "number"; })) {
      makeSelect("time", "Time", "Any time", TIME_CHOICES);
    }
    statusEl.parentNode.insertBefore(filterBtn, statusEl);
    statusEl.parentNode.insertBefore(wrap, statusEl);
  })();

  function passesTime(entry) {
    if (!filters.time) return true;
    if (typeof entry.minutes !== "number") return false;  // no time recorded: not shown under a time filter
    return filters.time === "over" ? entry.minutes > 60 : entry.minutes <= Number(filters.time);
  }

  function passesFilters(entry) {
    return (!filters.category || entry.category === filters.category) &&
           (!filters.difficulty || entry.difficulty === filters.difficulty) &&
           passesTime(entry);
  }

  // Every word typed must appear somewhere in the guide's text.
  function matches(entry, terms) {
    var text = (entry.title + " " + entry.summary + " " + entry.category + " " + entry.tools.join(" ") + " " + (entry.ingredients || []).join(" ")).toLowerCase();
    return terms.every(function (term) {
      return text.indexOf(term) !== -1;
    });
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
  window.FixwiseSearch = {
    log: logSearch,
    find: function (query) {
      var terms = query.trim().toLowerCase().split(/\s+/).filter(Boolean);
      return terms.length ? index.filter(function (entry) { return matches(entry, terms); }) : [];
    },
    total: function () {
      return index.length;
    },
  };

  function render() {
    var terms = input.value.trim().toLowerCase().split(/\s+/).filter(Boolean);
    list.textContent = "";
    requestAnimationFrame(sizeResults);

    var filtering = !!(filters.category || filters.difficulty || filters.time);
    if (!terms.length && !filtering) {
      statusEl.textContent = "Type to search " + index.length + " guides, or pick a category, difficulty or time.";
      return;
    }

    var found = index.filter(function (entry) {
      return passesFilters(entry) && matches(entry, terms);
    });

    if (terms.length) logSearch(input.value, found.length);

    if (!found.length) {
      statusEl.textContent = filtering
        ? "No guides match. Try a shorter word, or set a filter back to All."
        : "No guides match. Try a shorter or different word.";
      return;
    }

    statusEl.textContent = found.length + (found.length === 1 ? " guide found" : " guides found");

    found.forEach(function (entry) {
      var li = document.createElement("li");
      var a = document.createElement("a");
      var title = document.createElement("strong");
      var category = document.createElement("small");

      a.href = root + entry.href;
      title.textContent = entry.title;
      category.textContent = entry.category + (entry.difficulty ? " · " + entry.difficulty : "");

      a.appendChild(title);
      a.appendChild(document.createElement("br"));
      a.appendChild(category);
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

  // Click anywhere outside the header closes the panel.
  document.addEventListener("click", function (event) {
    if (!panel.hidden && !event.target.closest(".site-header")) {
      close(false);
    }
  });
})();
