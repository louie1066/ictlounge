/* SQL Basic course: runs SQLite (sql.js, js/vendor/sqljs, WebAssembly) in this Web Worker, so a slow query never freezes the page.
   Each editor has its own database here, made from a copy of a shop file (files/sql-course/<name>.db) and kept between runs until
   Reset database. Nothing is saved or sent anywhere: the databases live only in this worker's memory.
   The page (js/sql-run.js) ends this worker with terminate() on Stop or after its time limit; the page then starts a new one.

   The big data set (shop-large) is not fetched here: the page downloads it once and sends the zipped bytes ({ op: "data" }, no reply)
   before its first request. This worker unzips it, opens one shared copy read only (PRAGMA query_only), and uses that copy for
   every editor and for marking, so a phone holds it in memory once.

   Messages in: { id, op: "run" | "reset" | "schema" | "mark", key, db, sql, cap, solution, checks }. Each gets one reply with the same id. */
importScripts("vendor/sqljs/sql-wasm.js" + self.location.search, "sql-run.js" + self.location.search);
(function () {
  "use strict";
  var SR = self.SqlRun, ready = null, files = {}, dbs = {}, shared = {}, sharedSchema = {};

  function engine() {
    if (!ready) {
      ready = self.initSqlJs({ locateFile: function (f) { return "vendor/sqljs/" + f + self.location.search; } });
    }
    return ready;
  }
  // The bytes of a shop file, fetched once
  function fileBytes(name) {
    if (!/^[a-z0-9-]+$/.test(String(name))) { return Promise.reject(new Error("Unknown database " + name)); }
    if (!files[name]) {
      files[name] = fetch(new URL("../files/sql-course/" + name + ".db" + self.location.search, self.location.href)).then(function (r) {
        if (!r.ok) { throw new Error("The shop data could not be loaded (" + r.status + ")."); }
        return r.arrayBuffer();
      }).then(function (b) { return new Uint8Array(b); });
      files[name].catch(function () { delete files[name]; });
    }
    return files[name];
  }
  // The big data set's zipped bytes, from the page: unzipped here (DecompressionStream). If the server already unzipped the
  // file on the way (a .gz sent with Content-Encoding), the bytes are the database itself and are used as they are.
  function unzip(bytes) {
    var gz = bytes[0] === 0x1f && bytes[1] === 0x8b;
    if (!gz) { return Promise.resolve(bytes); }
    if (typeof DecompressionStream === "undefined") {
      return Promise.reject(new Error("This browser is too old to open the data set. Update it, or try another browser."));
    }
    return new Response(new Blob([bytes]).stream().pipeThrough(new DecompressionStream("gzip"))).arrayBuffer()
      .then(function (b) { return new Uint8Array(b); });
  }
  function isShared(name) { return name in shared; }
  function fresh(name) {
    return Promise.all([engine(), fileBytes(name)]).then(function (got) { return new got[0].Database(got[1]); });
  }
  function dbFor(key, name) {
    if (isShared(name)) { return shared[name]; }
    if (dbs[key] && dbs[key].name === name) { return Promise.resolve(dbs[key].db); }
    return fresh(name).then(function (db) {
      if (dbs[key]) { try { dbs[key].db.close(); } catch (e) { /* ignore */ } }
      dbs[key] = { name: name, db: db };
      return db;
    });
  }

  // Runs every statement in sql. Keeps the first "cap" rows of each result table (cap 0: every row) and the exact row count.
  // Returns { sets: [{ columns, rows, total, at }], changes, error: { message, at } }
  function runAll(db, sql, cap) {
    var sets = [], changes = 0, at = 0, it;
    var word = SR.blocked(sql);
    if (word) { return { sets: sets, changes: 0, error: { kind: "blocked", word: word, message: word + " is switched off" } }; }
    try {
      it = db.iterateStatements(sql);
      for (;;) {
        var left = it.getRemainingSQL();
        at = sql.length - left.length + (left.length - left.replace(/^\s+/, "").length);
        var step = it.next();
        if (step.done) { break; }
        var stmt = step.value, cols = stmt.getColumnNames(), rows = [], total = 0;
        while (stmt.step()) {
          total++;
          if (!cap || rows.length < cap) { rows.push(stmt.get()); }
        }
        if (cols.length) { sets.push({ columns: cols, rows: rows, total: total, at: at }); }
        else { changes += db.getRowsModified(); }
      }
    } catch (e) {
      return { sets: sets, changes: changes, error: { message: String(e && e.message || e), at: at } };
    }
    return { sets: sets, changes: changes, error: null };
  }

  // Tables and columns (with row counts) for the Tables panel and for "did you mean"
  function schemaOf(db, name) {
    if (name && sharedSchema[name]) { return sharedSchema[name]; }   // read only: the tables never change
    var out = { tables: [] };
    var res = db.exec("SELECT name FROM sqlite_master WHERE type = 'table' AND name NOT LIKE 'sqlite_%' ORDER BY rowid");
    (res[0] ? res[0].values : []).forEach(function (r) {
      var t = r[0], cols = [];
      var info = db.exec("SELECT name, type, pk FROM pragma_table_info(" + quote(t) + ")");
      (info[0] ? info[0].values : []).forEach(function (c) { cols.push({ name: c[0], type: c[1], pk: !!c[2] }); });
      var count = db.exec("SELECT COUNT(*) FROM \"" + t.replace(/"/g, "\"\"") + "\"");
      out.tables.push({ name: t, columns: cols, rows: count[0] ? count[0].values[0][0] : 0 });
    });
    out.readOnly = !!(name && isShared(name));
    if (out.readOnly) { sharedSchema[name] = out; }
    return out;
  }
  function quote(text) { return "'" + String(text).replace(/'/g, "''") + "'"; }

  // A whole run for marking, on a fresh copy: the last result table (every row), the table_state queries and the tables
  function markRun(name, sql, checks) {
    return (isShared(name) ? shared[name] : fresh(name)).then(function (db) {
      var r = runAll(db, sql, 0), out = { error: r.error, last: r.sets.length ? r.sets[r.sets.length - 1] : null, after: {}, tables: {} };
      if (!r.error) {
        checks.forEach(function (c) {
          if (c.type === "table_state" && !(c.query in out.after)) {
            try {
              var q = db.exec(c.query);
              out.after[c.query] = { rows: q[0] ? q[0].values : [] };
            } catch (e) { out.after[c.query] = { rows: [], error: String(e.message || e) }; }
          }
        });
        schemaOf(db, isShared(name) ? name : "").tables.forEach(function (t) { out.tables[t.name.toLowerCase()] = t.columns.map(function (c) { return c.name.toLowerCase(); }); });
      }
      if (!isShared(name)) { db.close(); }
      return out;
    });
  }

  self.onmessage = function (e) {
    var d = e.data || {};
    function reply(msg) { msg.id = d.id; self.postMessage(msg); }
    function fail(err) { reply({ error: { kind: "load", message: String(err && err.message || err) } }); }
    if (d.op === "data") {   // the big data set: opened once, read only, shared by every editor (no reply)
      if (!/^[a-z0-9-]+$/.test(String(d.name)) || isShared(d.name)) { return; }
      shared[d.name] = Promise.all([engine(), unzip(new Uint8Array(d.bytes))]).then(function (got) {
        var head = String.fromCharCode.apply(null, got[1].subarray(0, 15));
        if (head !== "SQLite format 3") { throw new Error("The data set file is damaged. Reload the page and try again."); }
        var db = new got[0].Database(got[1]);
        db.run("PRAGMA query_only = 1");
        return db;
      });
      shared[d.name].catch(function () { /* each request that uses it reports the error */ });
      return;
    }
    if (d.op === "run") {
      dbFor(d.key, d.db).then(function (db) {
        var t0 = performance.now(), r = runAll(db, String(d.sql || ""), d.cap || SR.CAP);
        r.time = (performance.now() - t0) / 1000;
        r.schema = schemaOf(db, isShared(d.db) ? d.db : "");
        reply(r);
      }, fail);
    } else if (d.op === "reset") {
      if (isShared(d.db)) { dbFor(d.key, d.db).then(function (db) { reply({ schema: schemaOf(db, d.db) }); }, fail); return; }
      if (dbs[d.key]) { try { dbs[d.key].db.close(); } catch (x) { /* ignore */ } delete dbs[d.key]; }
      dbFor(d.key, d.db).then(function (db) { reply({ schema: schemaOf(db) }); }, fail);
    } else if (d.op === "schema") {
      dbFor(d.key, d.db).then(function (db) { reply({ schema: schemaOf(db, isShared(d.db) ? d.db : "") }); }, fail);
    } else if (d.op === "mark") {
      var checks = d.checks || [];
      Promise.all([markRun(d.db, String(d.sql || ""), checks), markRun(d.db, String(d.solution || ""), checks)]).then(function (both) {
        reply({ marks: SR.mark(checks, String(d.sql || ""), both[0], both[1]), error: both[0].error, goalError: both[1].error });
      }, fail);
    }
  };
}());
