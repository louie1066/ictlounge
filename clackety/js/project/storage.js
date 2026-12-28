// js/project/storage.js
// C.Storage: autosave in the browser (docs/PROJECT-FORMAT.md section 3).
// IndexedDB first, localStorage if that fails, and memory so this visit always works.
(function (C) {
  'use strict';

  // clackety/?course is Clackety inside a course lesson: it saves in a place of its own, so the learner's own project is never touched.
  const HOME = /[?&]course\b/.test(window.location.search) ? 'clackety-course' : 'clackety';
  const DB = HOME;
  const STORE = 'projects';
  const WAIT = 800;       // quiet time before a save
  const LONGEST = 3000;   // but never leave changes unsaved longer than this
  const PREFIX = HOME + '.';
  const NO_STORE = 'This browser is not letting Clackety save. Use Save to keep your work in a file.';
  const NO_ROOM = 'There is no room to autosave. Save your project as a file.';

  const memory = new Map(); // slot -> the newest record of this visit
  let dbPromise = null;
  let db = null;
  let available = true;
  let started = false;
  let pending = null;        // { slot, project } changed but not written yet
  let timer = null;
  let unsaved = false;       // changes since the project was new, opened or saved to a file
  let lastStamp = 0;
  let told = null;           // the failure message already shown

  // Two tabs can have the same project open. Each knows the newest save it has seen for a slot; a save made
  // by another tab after that one is never written over without asking.
  const TAB = C.util.uid('t');
  const seen = new Map();    // slot -> savedAt of the newest copy this tab has read or written
  let clash = null;          // the slot whose question is open or still to be answered: nothing is saved there
  const NEWS = PREFIX + 'news.'; // + slot: tells the other tabs about a save

  // ---------- localStorage ----------

  function lsGet(key) {
    try { return window.localStorage.getItem(key); } catch (err) { return null; }
  }

  function lsRemove(key) {
    try { window.localStorage.removeItem(key); } catch (err) { /* blocked: nothing to remove */ }
  }

  function prefKey(key) {
    return String(key).indexOf(PREFIX) === 0 ? String(key) : PREFIX + key;
  }

  function getPref(key, fallback) {
    const text = lsGet(prefKey(key));
    if (text === null) return fallback;
    try { return JSON.parse(text); } catch (err) { return fallback; }
  }

  function setPref(key, value) {
    try {
      window.localStorage.setItem(prefKey(key), JSON.stringify(value));
      return true;
    } catch (err) {
      return false;
    }
  }

  // ---------- IndexedDB ----------

  function openDb() {
    if (dbPromise) return dbPromise;
    dbPromise = new Promise(function (resolve) {
      let settled = false;
      const done = function (value) {
        if (settled) { if (value) value.close(); return; }
        settled = true;
        clearTimeout(limit);
        db = value;
        resolve(value);
      };
      const limit = setTimeout(function () { done(null); }, 3000);
      try {
        const request = window.indexedDB.open(DB, 1);
        request.onupgradeneeded = function () {
          if (!request.result.objectStoreNames.contains(STORE)) request.result.createObjectStore(STORE);
        };
        request.onsuccess = function () {
          request.result.onversionchange = function () { request.result.close(); db = null; dbPromise = null; };
          done(request.result);
        };
        request.onerror = function (event) { event.preventDefault(); done(null); };
      } catch (err) {
        done(null);
      }
    });
    return dbPromise;
  }

  // Puts a record in its slot, unless another tab has saved there since. Resolves to false if it has.
  function putRecord(record, force) {
    return new Promise(function (resolve, reject) {
      try {
        const tx = db.transaction(STORE, 'readwrite');
        const store = tx.objectStore(STORE);
        let done = true;
        let problem = null;
        const look = store.get(record.slot);
        const put = function () {
          try { store.put(record, record.slot); } catch (err) { problem = err; tx.abort(); }
        };
        look.onsuccess = function () {
          if (!force && isNews(look.result, record.slot) && look.result.text !== record.text) done = false;
          else put();
        };
        look.onerror = function (event) { event.preventDefault(); put(); }; // the old copy cannot be read
        tx.oncomplete = function () { resolve(done); };
        tx.onabort = function () { reject(problem || tx.error || new Error('not saved')); };
        tx.onerror = function (event) { event.preventDefault(); };
      } catch (err) {
        reject(err);
      }
    });
  }

  // One request in its own transaction. Rejects when IndexedDB will not do it.
  function idb(mode, act) {
    return new Promise(function (resolve, reject) {
      try {
        const tx = db.transaction(STORE, mode);
        const request = act(tx.objectStore(STORE));
        tx.oncomplete = function () { resolve(request.result); };
        tx.onabort = function () { reject(tx.error || request.error || new Error('not saved')); };
        tx.onerror = function (event) { event.preventDefault(); };
      } catch (err) {
        reject(err);
      }
    });
  }

  // ---------- records ----------

  function fail(message) {
    C.Bus.emit('storage:error', { message: message });
    if (told === message) return;
    told = message;
    if (C.Dialogs && C.Dialogs.toast) C.Dialogs.toast(message, { kind: 'error' });
  }

  function isFull(err) {
    return !!err && (err.name === 'QuotaExceededError' || err.code === 22 || err.name === 'NS_ERROR_DOM_QUOTA_REACHED');
  }

  function isNews(record, slot) {
    return !!record && record.tab !== TAB && record.savedAt > (seen.get(slot) || 0);
  }

  function saw(slot, savedAt) {
    seen.set(slot, Math.max(seen.get(slot) || 0, savedAt));
    lastStamp = Math.max(lastStamp, savedAt);
  }

  function succeeded(record) {
    available = true;
    told = null;
    saw(record.slot, record.savedAt);
    try {
      window.localStorage.setItem(NEWS + record.slot, JSON.stringify({ tab: TAB, savedAt: record.savedAt }));
    } catch (err) { /* blocked: the check in putRecord is still there */ }
    C.Bus.emit('storage:saved', { at: record.savedAt });
    return true;
  }

  function backupKey(slot) { return PREFIX + 'project.' + slot; }

  // Writes the localStorage copy. Returns null, or the error.
  function writeBackup(record) {
    try {
      window.localStorage.setItem(backupKey(record.slot), JSON.stringify(record));
      return null;
    } catch (err) {
      return err;
    }
  }

  async function write(record, force) {
    if (clash === record.slot && !force) return false;
    memory.set(record.slot, record);
    if (!db) await openDb();
    let problem = null;
    if (db) {
      try {
        if (!(await putRecord(record, force))) { askWhich(record.slot); return false; }
        // The newer copy is in the database, so an older backup only takes up room.
        const backup = parse(lsGet(backupKey(record.slot)));
        if (backup && backup.savedAt <= record.savedAt) lsRemove(backupKey(record.slot));
        return succeeded(record);
      } catch (err) {
        problem = err;
      }
    }
    if (!db && !force && isNews(parse(lsGet(backupKey(record.slot))), record.slot)) {
      askWhich(record.slot);
      return false;
    }
    const second = writeBackup(record);
    if (!second) return succeeded(record);
    if (isFull(problem) || (isFull(second) && db)) {
      fail(NO_ROOM);
    } else {
      available = false;
      fail(NO_STORE);
    }
    return false;
  }

  function parse(text) {
    if (!text) return null;
    try {
      const record = JSON.parse(text);
      return record && typeof record === 'object' && typeof record.savedAt === 'number' ? record : null;
    } catch (err) {
      return null;
    }
  }

  // The project in a record. It is kept as text: Chrome's database gives back null for a very deep object.
  function projectOf(record) {
    if (typeof record.text !== 'string') return record.project;
    try { return JSON.parse(record.text); } catch (err) { return record.text; }
  }

  // Bad stored data is put aside, not thrown away, and the learner is offered it as a file.
  async function keepAside(slot, records) {
    const raw = records.map(function (record) {
      return typeof record.text === 'string' ? record.text : C.util.toJson(record.project === undefined ? null : record.project);
    }).join('\n');
    const key = 'kept:' + slot + ':' + records[0].savedAt;
    try {
      if (db) await idb('readwrite', function (store) { return store.put({ slot: key, savedAt: Date.now(), text: raw }, key); });
      else window.localStorage.setItem(PREFIX + key, raw);
    } catch (err) {
      console.error('Clackety: could not put the damaged copy aside', err);
    }
    return raw;
  }

  // True the first time for each saved copy, so that one problem is told once a visit.
  const toldAbout = new Set();
  function firstTime(slot, savedAt) {
    const key = slot + ' ' + savedAt;
    if (toldAbout.has(key)) return false;
    toldAbout.add(key);
    return true;
  }

  function tellDamaged(raw, usedOlder) {
    C.Dialogs.confirm({
      title: 'Your saved project could not be opened',
      message: (usedOlder ? 'Clackety opened an older copy of it instead. ' : '') +
        'The saved copy is damaged. It has been put aside, not deleted.\nSave it as a file now, so that someone can try to mend it.',
      ok: 'Save it as a file', cancel: 'Not now'
    }).then(function (yes) { if (yes) C.Files.download('damaged-project.txt', raw, 'text/plain'); });
  }

  // The newest usable record for a slot, with its project checked.
  async function readRecord(slot) {
    const found = [];
    const backup = parse(lsGet(backupKey(slot)));
    if (backup) found.push(backup);
    await openDb();
    if (db) {
      try {
        const stored = await idb('readonly', function (store) { return store.get(slot); });
        if (stored && typeof stored.savedAt === 'number') found.push(stored);
      } catch (err) {
        // Unreadable: use the other copies.
      }
    }
    found.sort(function (a, b) { return b.savedAt - a.savedAt; });
    // This visit's own copy, unless another tab has saved something newer.
    const mine = memory.get(slot);
    if (mine) {
      const at = found.findIndex(function (record) { return record.savedAt <= mine.savedAt; });
      if (at < 0) found.push(mine);
      else found.splice(at, found[at].savedAt === mine.savedAt ? 1 : 0, mine);
    }
    const bad = [];
    let good = null;
    for (const record of found) {
      saw(slot, record.savedAt);
      const checked = C.Validate.project(projectOf(record));
      if (checked.ok) {
        good = { slot: slot, savedAt: record.savedAt, project: checked.project, unsaved: record.unsaved !== false };
        if (checked.notes.length && firstTime(slot, record.savedAt)) {
          await keepAside(slot, [record]);
          C.Dialogs.alert(['Your saved project opened, but some parts were repaired:'].concat(checked.notes).join('\n'),
            'Your saved project');
        }
        break;
      }
      bad.push(record);
    }
    if (bad.length && firstTime(slot, bad[0].savedAt)) tellDamaged(await keepAside(slot, bad), !!good);
    return good;
  }

  // ---------- autosave ----------

  function makeRecord(slot, project) {
    lastStamp = Math.max(Date.now(), lastStamp + 1);
    return { slot: slot, savedAt: lastStamp, text: C.util.toJson(project), unsaved: unsaved, tab: TAB };
  }

  function stopTimer() {
    clearTimeout(timer);
    timer = null;
  }

  // Writes what is waiting, now.
  function flush(force) {
    stopTimer();
    if (!pending) return Promise.resolve(true);
    if (clash === pending.slot && force !== true) return Promise.resolve(false); // still waiting for an answer
    const job = pending;
    pending = null;
    let record;
    try {
      record = makeRecord(job.slot, job.project);
    } catch (err) {
      console.error('Clackety: could not copy the project to save it', err);
      fail(NO_ROOM);
      return Promise.resolve(false);
    }
    return track(record, force === true);
  }

  function track(record, force) {
    writing = record;
    return write(record, force).then(function (ok) {
      if (writing === record) writing = null;
      return ok;
    });
  }

  function saveNow(force) {
    const project = C.Store.getProject();
    if (!project) return Promise.resolve(false);
    if (pending && pending.slot !== C.Store.slot) flush();
    pending = { slot: C.Store.slot, project: project };
    return flush(force === true);
  }

  let waitingSince = 0;
  let writing = null; // a save still on its way to the database

  function changed() {
    unsaved = true;
    const now = Date.now();
    if (!pending) waitingSince = now; // the first change not yet saved
    pending = { slot: C.Store.slot, project: C.Store.getProject() };
    stopTimer();
    // Each change restarts the quiet time, so steady editing needs an upper limit too.
    timer = setTimeout(flush, Math.max(0, Math.min(WAIT, waitingSince + LONGEST - now)));
  }

  function loaded(detail) {
    // What was waiting belongs to the project that has just been replaced: keep it, unless
    // the new one goes into the same place.
    if (pending && pending.slot !== detail.slot) flush();
    stopTimer();
    pending = null;
    if (clash === detail.slot) clash = null; // what was in question has been replaced on purpose
    setPref('lastSlot', detail.slot);
    if (detail.reason === 'restore' || detail.reason === 'learn') {
      // Keep the mark that was stored with this work.
      const before = memory.get(detail.slot);
      unsaved = before ? before.unsaved !== false : false;
    } else {
      unsaved = false;
    }
    // New, Open and the examples have already asked before replacing what was there.
    if (detail.reason !== 'restore') saveNow(detail.reason !== 'learn');
  }

  // ---------- the same project in two tabs ----------

  // Another tab has saved this project since this one last looked: the learner chooses.
  async function askWhich(slot) {
    if (clash === slot) return;
    clash = slot;
    memory.delete(slot); // what is in the browser now is wanted below, not this tab's own copy
    if (slot !== C.Store.slot) {
      // Not on the screen any more: the newer copy in the browser stays.
      clash = null;
      return;
    }
    const latest = await readRecord(slot);
    if (clash !== slot) return;
    if (latest && C.util.toJson(latest.project) === C.util.toJson(C.Store.getProject())) { clash = null; return; }
    let choice = null;
    while (choice === null && clash === slot) {
      choice = await C.Dialogs.open({
        title: 'This project is open in two tabs',
        body: C.util.el('div', {}, [
          C.util.el('p', { text: 'It was changed in another tab, so the two are not the same now. Which one do you want to keep?' }),
          C.util.el('p', { text: 'The other one will be replaced. If you need both, save this one as a file first.' })
        ]),
        buttons: [
          { label: 'Save this one as a file', value: 'file' },
          { label: 'Keep this one', value: 'mine' },
          { label: 'Open the one from the other tab', value: 'theirs' }
        ]
      }).closed;
      if (choice === 'file') {
        const text = C.util.toJson(C.Store.getProject());
        C.Files.download(C.Files.fileName(C.Store.getProject().title, '.clackety.json'), text);
        choice = null;
      }
    }
    if (clash !== slot) return;
    if (C.Editor && C.Editor.save) C.Editor.save();
    clash = null;
    if (choice === 'mine') { saveNow(true); return; }
    stopTimer();
    pending = null;
    const record = await readRecord(slot);
    if (!record) { saveNow(true); return; }
    memory.set(slot, record);
    if (C.Player && C.Player.stop) C.Player.stop();
    C.Store.setProject(record.project, { slot: slot, reason: 'restore' });
  }

  function heard(event) {
    if (!event.key || event.key.indexOf(NEWS) !== 0) return;
    const slot = event.key.slice(NEWS.length);
    if (slot === C.Store.slot && C.ready && isNews(parse(event.newValue), slot)) askWhich(slot);
  }

  // The page is going away: the database may not finish in time, so keep a copy that is written at once.
  function hidden() {
    if (C.Editor && C.Editor.save) {
      try { C.Editor.save(); } catch (err) { console.error(err); }
    }
    if (!pending) {
      // A save cut off half way would be lost, so keep a copy of it too.
      if (writing && clash !== writing.slot) writeBackup(writing);
      return;
    }
    if (clash === pending.slot) return;
    try {
      const record = makeRecord(pending.slot, pending.project);
      writeBackup(record);
      memory.set(record.slot, record);
      stopTimer();
      pending = null;
      track(record, false);
    } catch (err) {
      console.error('Clackety: could not save before leaving', err);
    }
  }

  function listen() {
    if (started) return;
    started = true;
    C.Bus.on('project:changed', changed);
    C.Bus.on('project:loaded', loaded);
    // A teacher's own challenge is kept, so that a refresh can open it again.
    C.Bus.on('learn:opened', function (detail) {
      const challenge = detail && detail.challenge;
      if (challenge && !C.Content.get(challenge.id)) setPref('challenge', challenge);
    });
    document.addEventListener('visibilitychange', function () {
      if (document.visibilityState === 'hidden') hidden();
    });
    window.addEventListener('pagehide', hidden);
    window.addEventListener('storage', heard);
    window.addEventListener('beforeunload', function (event) {
      // With nowhere to save, or two tabs to choose between, ask before the work is lost.
      if ((!available && unsaved) || clash === C.Store.slot) {
        event.preventDefault();
        event.returnValue = '';
      }
    });
  }

  function challengeFor(id) {
    const built = C.Content.get(id);
    if (built && built.starter) return built;
    const own = getPref('challenge', null);
    if (!own) return null;
    const checked = C.Validate.challenge(own);
    return checked.ok && checked.challenge.id === id ? checked.challenge : null;
  }

  // Opens what was being worked on last. True when something was put back.
  async function restore() {
    listen();
    await openDb();
    if (!db) {
      try {
        window.localStorage.setItem(PREFIX + 'test', '1');
        window.localStorage.removeItem(PREFIX + 'test');
      } catch (err) {
        available = false;
        fail(NO_STORE);
      }
    }
    let slot = getPref('lastSlot', 'free');
    if (typeof slot !== 'string') slot = 'free';
    let challenge = null;
    if (slot.indexOf('learn:') === 0) {
      challenge = challengeFor(slot.slice(6));
      if (!challenge) slot = 'free';
    } else {
      slot = 'free';
    }
    const record = await readRecord(slot);
    if (record) memory.set(slot, record);
    if (challenge && C.ChallengePanel && C.ChallengePanel.open) {
      await C.ChallengePanel.open(challenge);
      if (C.Store.slot === slot) return true;
    }
    if (!record && !challenge) return false;
    C.Store.setProject(record ? record.project : challenge.starter, { slot: slot, reason: 'restore' });
    return true;
  }

  async function load(slot) {
    if (pending && pending.slot === slot) await flush();
    const record = await readRecord(slot);
    if (!record) return null;
    memory.set(slot, record);
    return C.util.clone(record.project);
  }

  async function remove(slot) {
    if (pending && pending.slot === slot) { stopTimer(); pending = null; }
    memory.delete(slot);
    lsRemove(backupKey(slot));
    await openDb();
    if (db) {
      try { await idb('readwrite', function (store) { return store.delete(slot); }); } catch (err) { /* blocked */ }
    }
  }

  // Would starting something new in the free place lose work that is not in a file?
  async function hasUnsaved() {
    if (C.Editor && C.Editor.save) C.Editor.save();
    if (C.Store.slot === 'free') return unsaved;
    if (!available && unsaved) return true;
    const record = await readRecord('free');
    return record ? record.unsaved : false;
  }

  // Called after the project has gone into a file.
  function markSaved() {
    unsaved = false;
    return saveNow();
  }

  C.Storage = {
    restore: restore,
    saveNow: saveNow,
    load: load,
    remove: remove,
    getPref: getPref,
    setPref: setPref,
    hasUnsaved: hasUnsaved,
    markSaved: markSaved,
    get available() { return available; }
  };
})(globalThis.Clackety = globalThis.Clackety || {});
