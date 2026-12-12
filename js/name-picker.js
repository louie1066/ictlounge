/* Name Picker (Tools menu, Teacher tools). Everything runs in the visitor's browser. Saved classes stay on this device only
   (localStorage, wrapped in try/catch). The box marked data-namepicker starts hidden and this script shows it.

   Parts of this file:
   1. Random choice: a fair random whole number (crypto.getRandomValues when the browser has it)
   2. Names: one name per line; blank lines and repeats are removed
   3. Saved classes: open, save and delete classes in localStorage
   4. Picking: the winner is chosen first, then the names scroll and slow down until they land on it
   5. Start-up */
(function () {
  "use strict";

  var STORE_KEY = "computelounge-name-picker-classes";
  var MAX_NAMES = 200;
  var TOTAL_MS = 4200;      // length of the build-up
  var FAST_MS = 45;         // time between names at the start
  var SLOW_MS = 420;        // time between names at the end

  var root = document.querySelector("[data-namepicker]");
  if (!root) { return; }

  var el = {
    select: root.querySelector("[data-class-select]"),
    className: root.querySelector("[data-class-name]"),
    names: root.querySelector("[data-names]"),
    count: root.querySelector("[data-count]"),
    noRepeat: root.querySelector("[data-no-repeat]"),
    stage: root.querySelector("[data-stage]"),
    stageText: root.querySelector("[data-stage-text]"),
    pick: root.querySelector("[data-pick]"),
    result: root.querySelector("[data-result]"),
    message: root.querySelector("[data-message]"),
    picked: root.querySelector("[data-picked]"),
    load: root.querySelector("[data-load]"),
    save: root.querySelector("[data-save]"),
    remove: root.querySelector("[data-delete]"),
    reset: root.querySelector("[data-reset]")
  };

  var history = [];   // names picked since the list was opened or Reset picks was pressed, in order
  var busy = false;

  /* ---------- 1. Random choice ---------- */

  // Returns a whole number from 0 to n - 1. Every value is equally likely: values that would favour some
  // numbers are thrown away and a new random number is taken.
  function randomIndex(n) {
    if (n <= 1) { return 0; }
    var c = window.crypto || window.msCrypto;
    if (c && c.getRandomValues) {
      var range = 4294967296;               // 2 to the power of 32
      var limit = range - (range % n);
      var buf = new Uint32Array(1);
      do { c.getRandomValues(buf); } while (buf[0] >= limit);
      return buf[0] % n;
    }
    return Math.floor(Math.random() * n);   // older browsers without crypto
  }

  /* ---------- 2. Names ---------- */

  // Splits the text box into names. Names that differ only in capital letters count as repeats.
  function parseNames(text) {
    var seen = {};
    var names = [];
    var removed = 0;
    String(text).split(/\r?\n/).forEach(function (line) {
      var name = line.replace(/\s+/g, " ").trim();
      if (!name) { return; }
      var key = name.toLowerCase();
      if (seen[key]) { removed += 1; return; }
      seen[key] = true;
      names.push(name);
    });
    return { names: names.slice(0, MAX_NAMES), removed: removed };
  }

  function currentNames() {
    return parseNames(el.names.value).names;
  }

  function showCount() {
    var list = currentNames();
    var text = list.length === 1 ? "1 name" : list.length + " names";
    if (el.noRepeat.checked) {
      var left = list.filter(function (n) { return history.indexOf(key(n)) === -1; }).length;
      text += ". " + left + " left to pick.";
    }
    el.count.textContent = text;
  }

  function key(name) { return name.toLowerCase(); }

  function say(text) { el.message.textContent = text; }

  /* ---------- 3. Saved classes ---------- */

  function readClasses() {
    try {
      var data = JSON.parse(window.localStorage.getItem(STORE_KEY) || "[]");
      return Array.isArray(data) ? data : [];
    } catch (e) {
      return [];
    }
  }

  function writeClasses(list) {
    try {
      window.localStorage.setItem(STORE_KEY, JSON.stringify(list));
      return true;
    } catch (e) {
      return false;
    }
  }

  function fillSelect(selectedName) {
    var list = readClasses().slice().sort(function (a, b) { return a.name.localeCompare(b.name); });
    el.select.innerHTML = "";
    var first = document.createElement("option");
    first.value = "";
    first.textContent = list.length ? "Choose a saved class" : "No saved classes yet";
    el.select.appendChild(first);
    list.forEach(function (item) {
      var option = document.createElement("option");
      option.value = item.name;
      option.textContent = item.name + " (" + item.names.length + ")";
      if (item.name === selectedName) { option.selected = true; }
      el.select.appendChild(option);
    });
  }

  function openList(name, names) {
    el.className.value = name;
    el.names.value = names.join("\n");
    history = [];
    el.result.textContent = "";
    renderPicked();
    showCount();
  }

  function saveClass() {
    var name = el.className.value.trim();
    if (!name) { say("Type a class name first, such as Form 2A."); return; }
    var parsed = parseNames(el.names.value);
    if (!parsed.names.length) { say("Type at least one name first."); return; }
    var list = readClasses();
    var found = false;
    list.forEach(function (item) {
      if (item.name.toLowerCase() === name.toLowerCase()) {
        item.name = name;
        item.names = parsed.names;
        found = true;
      }
    });
    if (!found) { list.push({ name: name, names: parsed.names }); }
    if (!writeClasses(list)) {
      say("This browser would not save the class. Check that it allows site data to be stored.");
      return;
    }
    el.names.value = parsed.names.join("\n");
    fillSelect(name);
    showCount();
    var extra = parsed.removed ? " " + parsed.removed + " repeated name" + (parsed.removed === 1 ? " was" : "s were") + " removed." : "";
    say((found ? "Updated " : "Saved ") + name + " with " + parsed.names.length + " names." + extra);
  }

  function openSelected() {
    var name = el.select.value;
    if (!name) { say("Choose a saved class first."); return; }
    var item = readClasses().filter(function (c) { return c.name === name; })[0];
    if (!item) { say("That class is no longer saved."); fillSelect(""); return; }
    openList(item.name, item.names);
    say("Opened " + item.name + ". Picks have been cleared.");
  }

  function deleteSelected() {
    var name = el.select.value;
    if (!name) { say("Choose a saved class to delete."); return; }
    var list = readClasses().filter(function (c) { return c.name !== name; });
    if (!writeClasses(list)) { say("This browser would not change the saved classes."); return; }
    fillSelect("");
    if (el.className.value.trim().toLowerCase() === name.toLowerCase()) { el.className.value = ""; }
    say("Deleted " + name + ".");
  }

  /* ---------- 4. Picking ---------- */

  function renderPicked() {
    el.picked.innerHTML = "";
    history.forEach(function (k) {
      var li = document.createElement("li");
      li.textContent = displayName(k);
      el.picked.appendChild(li);
    });
    if (!history.length) {
      var none = document.createElement("li");
      none.textContent = "No names picked yet.";
      none.className = "np-none";
      el.picked.appendChild(none);
    }
    showCount();
  }

  // The picked list stores lower-case keys, so the list shows the name as it was typed.
  function displayName(k) {
    var match = currentNames().filter(function (n) { return key(n) === k; })[0];
    return match || k;
  }

  function setBusy(state) {
    busy = state;
    el.pick.disabled = state;
    el.stage.classList.toggle("np-stage--busy", state);
  }

  function showStage(text) { el.stageText.textContent = text; }

  // Scrolls through the pool with names that get slower, then lands on the winner.
  // The winner was chosen before this starts, so the scrolling names cannot change the result.
  function runAnimation(pool, winner, done) {
    var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    if (reduce || pool.length === 1) { showStage(winner); done(); return; }
    var startTime = Date.now();

    function tick() {
      var elapsed = Date.now() - startTime;
      if (elapsed >= TOTAL_MS) {
        el.stage.classList.remove("np-stage--slow");
        showStage(winner);
        el.stage.classList.add("np-stage--winner");
        done();
        return;
      }
      var progress = elapsed / TOTAL_MS;
      if (progress > 0.6) { el.stage.classList.add("np-stage--slow"); }
      // The gap grows as the build-up goes on, so the names slow down.
      var gap = FAST_MS + (SLOW_MS - FAST_MS) * progress * progress;
      // The names shown while scrolling are only for effect (Math.random is fine here).
      showStage(pool[Math.floor(Math.random() * pool.length)]);
      setTimeout(tick, gap);
    }
    el.stage.classList.remove("np-stage--winner");
    tick();
  }

  function pickName() {
    if (busy) { return; }
    var list = currentNames();
    if (!list.length) { say("Type or open a class list first."); return; }
    var pool = el.noRepeat.checked
      ? list.filter(function (n) { return history.indexOf(key(n)) === -1; })
      : list;
    if (!pool.length) {
      say("Everyone on this list has been picked. Press Reset picks to start again.");
      return;
    }
    var winner = pool[randomIndex(pool.length)];
    say("");
    el.result.textContent = "";
    el.stage.classList.remove("np-stage--winner");
    setBusy(true);
    runAnimation(pool, winner, function () {
      history.push(key(winner));
      el.result.textContent = "Picked: " + winner;
      setBusy(false);
      renderPicked();
    });
  }

  function resetPicks() {
    if (busy) { return; }
    history = [];
    showStage("Ready");
    el.stage.classList.remove("np-stage--winner");
    el.result.textContent = "Picks have been cleared.";
    renderPicked();
  }

  /* ---------- 5. Start-up ---------- */

  el.names.addEventListener("input", showCount);
  el.noRepeat.addEventListener("change", showCount);
  el.load.addEventListener("click", openSelected);
  el.save.addEventListener("click", saveClass);
  el.remove.addEventListener("click", deleteSelected);
  el.pick.addEventListener("click", pickName);
  el.reset.addEventListener("click", resetPicks);

  fillSelect("");
  renderPicked();
  showCount();
  showStage("Ready");
  root.hidden = false;
})();
