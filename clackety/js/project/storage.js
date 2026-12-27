// js/project/storage.js
// Owner: task 10. C.Storage: autosave in the browser (docs/PROJECT-FORMAT.md section 3).
// IndexedDB first, localStorage if that fails, and memory so this visit always works.
(function (C) {
  'use strict';

  const DB = 'clackety';
  const STORE = 'projects';
  const WAIT = 800;
  const PREFIX = 'clackety.';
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

  function succeeded(record) {
    available = true;
    told = null;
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

  async function write(record) {
    memory.set(record.slot, record);
    if (!db) await openDb();
    let problem = null;
    if (db) {
      try {
        await idb('readwrite', function (store) { return store.put(record, record.slot); });
        // The newer copy is in the database, so an older backup only takes up room.
        const backup = parse(lsGet(backupKey(record.slot)));
        if (backup && backup.savedAt <= record.savedAt) lsRemove(backupKey(record.slot));
        return succeeded(record);
      } catch (err) {
        problem = err;
      }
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

  // The newest usable record for a slot, with its project checked. Bad stored data is ignored.
  async function readRecord(slot) {
    const found = [];
    if (memory.has(slot)) found.push(memory.get(slot));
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
    for (const record of found) {
      const checked = C.Validate.project(record.project);
      if (checked.ok) {
        lastStamp = Math.max(lastStamp, record.savedAt);
        return { slot: slot, savedAt: record.savedAt, project: checked.project, unsaved: record.unsaved !== false };
      }
    }
    return null;
  }

  // ---------- autosave ----------

  function makeRecord(slot, project) {
    lastStamp = Math.max(Date.now(), lastStamp + 1);
    return { slot: slot, savedAt: lastStamp, project: C.util.clone(project), unsaved: unsaved };
  }

  function stopTimer() {
    clearTimeout(timer);
    timer = null;
  }

  // Writes what is waiting, now.
  function flush() {
    stopTimer();
    if (!pending) return Promise.resolve(true);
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
    return write(record);
  }

  function saveNow() {
    const project = C.Store.getProject();
    if (!project) return Promise.resolve(false);
    if (pending && pending.slot !== C.Store.slot) flush();
    pending = { slot: C.Store.slot, project: project };
    return flush();
  }

  function changed() {
    unsaved = true;
    pending = { slot: C.Store.slot, project: C.Store.getProject() };
    stopTimer();
    timer = setTimeout(flush, WAIT);
  }

  function loaded(detail) {
    // What was waiting belongs to the project that has just been replaced: keep it, unless
    // the new one goes into the same place.
    if (pending && pending.slot !== detail.slot) flush();
    stopTimer();
    pending = null;
    setPref('lastSlot', detail.slot);
    if (detail.reason === 'restore' || detail.reason === 'learn') {
      // Keep the mark that was stored with this work.
      const before = memory.get(detail.slot);
      unsaved = before ? before.unsaved !== false : false;
    } else {
      unsaved = false;
    }
    if (detail.reason !== 'restore') saveNow();
  }

  // The page is going away: the database may not finish in time, so keep a copy that is written at once.
  function hidden() {
    if (C.Editor && C.Editor.save) {
      try { C.Editor.save(); } catch (err) { console.error(err); }
    }
    if (!pending) return;
    try {
      const record = makeRecord(pending.slot, pending.project);
      writeBackup(record);
      memory.set(record.slot, record);
      stopTimer();
      pending = null;
      write(record);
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
    window.addEventListener('beforeunload', function (event) {
      // With nowhere to save, ask before the work is lost.
      if (!available && unsaved) {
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
