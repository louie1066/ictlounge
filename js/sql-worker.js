/* SQL Basic, SQL Intermediate and SQL Advanced courses: runs SQLite (sql.js, js/vendor/sqljs, WebAssembly) in this Web Worker, so a slow query never freezes the page.
   Each editor has its own database here, made from a copy of a shop file (files/sql-course/<name>.db) and kept between runs until
   Reset database. Nothing is saved or sent anywhere: the databases live only in this worker's memory.
   The page (js/sql-run.js) ends this worker with terminate() on Stop or after its time limit; the page then starts a new one.

   The big data set (shop-large) is not fetched here: the page downloads it once and sends the zipped bytes ({ op: "data" }, no reply)
   before its first request. This worker unzips it, opens one shared copy read only (PRAGMA query_only), and uses that copy for
   every editor and for marking, so a phone holds it in memory once.

   SQL Intermediate adds two kinds of database name:
   - a name ending in -fk ("shop-small-fk") is the same file with foreign keys switched on (learners cannot type PRAGMA)
   - "shop-visits" is not a file: one visits table made here, 1,000,000 rows (the page asks for fewer on phones, "size"). It is made
     on the first run and shared by every editor on the page, so it is in memory once. Marking uses a small copy (MARK_ROWS).

   SQL Advanced teaches recursive queries, and one with no stopping rule never ends. Run keeps only the first rows and stops at the
   time limit. Marking keeps every row, so it stops at MARK_CAP rows, and SQLite itself may use at most HEAP bytes.

   Messages in: { id, op: "run" | "reset" | "schema" | "mark", key, db, sql, cap, solution, checks }. Each gets one reply with the same id. */
importScripts("vendor/sqljs/sql-wasm.js" + self.location.search, "sql-run.js" + self.location.search);
(function () {
  "use strict";
  var MARK_CAP = 250000, HEAP = 268435456;   // rows kept when marking; 256 MB for SQLite (the 1,000,000-row table needs far less)
  var SR = self.SqlRun, ready = null, files = {}, dbs = {}, shared = {}, sharedSchema = {};

  function engine() {
    if (!ready) {
      ready = self.initSqlJs({ locateFile: function (f) { return "vendor/sqljs/" + f + self.location.search; } }).then(function (SQL) {
        var db = new SQL.Database();   // the limit is for the whole engine, not for this one empty database
        db.exec("PRAGMA hard_heap_limit = " + HEAP);
        db.close();
        return SQL;
      });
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
  function isMade(name) { return name === "shop-visits"; }
  var MARK_ROWS = 20000;
  // The visits table: rows worked out from the row number, so it is the same every time. Each customer has 50 visits in 1,000,000.
  function makeVisits(SQL, size) {
    var db = new SQL.Database();
    db.exec("CREATE TABLE visits (visit_id INTEGER PRIMARY KEY, customer_id INTEGER NOT NULL, game_id INTEGER NOT NULL, visit_date TEXT NOT NULL);" +
      "CREATE TEMP TABLE days AS WITH RECURSIVE d(k) AS (SELECT 0 UNION ALL SELECT k + 1 FROM d WHERE k < 1429) SELECT k, date('2023-01-01', '+' || k || ' days') AS day FROM d;" +
      "CREATE UNIQUE INDEX temp.dk ON days(k);" +
      "INSERT INTO visits WITH RECURSIVE n(i) AS (SELECT 1 UNION ALL SELECT i + 1 FROM n WHERE i < " + Math.floor(size) + ") " +
      "SELECT i, (i * 7919) % 20000 + 1, (i * 31) % 1000 + 1, (SELECT day FROM days WHERE k = (i * 37) % 1430) FROM n;" +
      "DROP TABLE days;");
    return db;
  }
  // What the Tables panel shows for the visits table before the first run makes it
  function visitsSchema(size) {
    return { tables: [{ name: "visits", rows: size, columns: [{ name: "visit_id", type: "INTEGER", pk: true }, { name: "customer_id", type: "INTEGER", pk: false },
      { name: "game_id", type: "INTEGER", pk: false }, { name: "visit_date", type: "TEXT", pk: false }] }], views: [], indexes: [], readOnly: false };
  }
  function fresh(name, size) {
    if (isMade(name)) { return engine().then(function (SQL) { return makeVisits(SQL, size || MARK_ROWS); }); }
    var fk = /-fk$/.test(name);
    return Promise.all([engine(), fileBytes(name.replace(/-fk$/, ""))]).then(function (got) {
      var db = new got[0].Database(got[1]);
      if (fk) { db.run("PRAGMA foreign_keys = ON"); }
      return db;
    });
  }
  function dbFor(key, name, size) {
    if (isShared(name)) { return shared[name]; }
    if (isMade(name)) { key = "made:" + name; }
    if (dbs[key] && dbs[key].name === name) { return Promise.resolve(dbs[key].db); }
    return fresh(name, size).then(function (db) {
      if (dbs[key]) { try { dbs[key].db.close(); } catch (e) { /* ignore */ } }
      dbs[key] = { name: name, db: db };
      return db;
    });
  }

  // Runs every statement in sql. Keeps the first "cap" rows of each result table (cap 0: every row, up to MARK_CAP) and the exact row count.
  // Returns { sets: [{ columns, rows, total, at }], changes, error: { message, at } }
  function runAll(db, sql, cap) {
    var sets = [], changes = 0, at = 0, it;
    var word = SR.blocked(sql);
    if (word) { return { sets: sets, changes: 0, error: { kind: "blocked", word: word, message: word + " is switched off" } }; }
    // A transaction left open by the last run ends when new code starts one of its own, so BEGIN can be run again
    if (/^[\s;]*BEGIN\b/i.test(SR.blank(sql))) { try { db.exec("ROLLBACK"); } catch (e) { /* none was open */ } }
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
          if (!cap && total > MARK_CAP) { stmt.free(); return { sets: [], changes: changes, error: { kind: "rows", message: "more than " + MARK_CAP + " rows", at: at } }; }
          if (!cap || rows.length < cap) { rows.push(stmt.get()); }
        }
        if (cols.length) { sets.push({ columns: cols, rows: rows, total: total, at: at }); }
        else if (/^\s*(INSERT|UPDATE|DELETE|REPLACE|WITH)\b/i.test(SR.blank(sql.slice(at, sql.length - it.getRemainingSQL().length)))) { changes += db.getRowsModified(); }
      }
    } catch (e) {
      return { sets: sets, changes: changes, error: { message: String(e && e.message || e), at: at } };
    }
    return { sets: sets, changes: changes, error: null };
  }

  // Is a transaction still open (BEGIN with no COMMIT or ROLLBACK yet)? A second BEGIN is an error only inside one.
  function isOpen(db) {
    try { db.exec("BEGIN"); } catch (e) { return /within a transaction/i.test(String(e && e.message)); }
    db.exec("ROLLBACK");
    return false;
  }

  // Tables and columns (with row counts), views and indexes for the Tables panel and for "did you mean"
  function schemaOf(db, name) {
    if (name && sharedSchema[name]) { return sharedSchema[name]; }   // read only: the tables never change
    var out = { tables: [], views: [], indexes: [] };
    var res = db.exec("SELECT name FROM sqlite_master WHERE type = 'table' AND name NOT LIKE 'sqlite_%' ORDER BY rowid");
    (res[0] ? res[0].values : []).forEach(function (r) {
      var t = r[0], cols = [];
      var info = db.exec("SELECT name, type, pk FROM pragma_table_info(" + quote(t) + ")");
      (info[0] ? info[0].values : []).forEach(function (c) { cols.push({ name: c[0], type: c[1], pk: !!c[2] }); });
      var count = db.exec("SELECT COUNT(*) FROM \"" + t.replace(/"/g, "\"\"") + "\"");
      out.tables.push({ name: t, columns: cols, rows: count[0] ? count[0].values[0][0] : 0 });
    });
    function names(type) { var r = db.exec("SELECT name, tbl_name FROM sqlite_master WHERE type = '" + type + "' AND sql IS NOT NULL ORDER BY rowid"); return r[0] ? r[0].values : []; }
    names("view").forEach(function (r) {
      var cols = [];
      try { var i = db.exec("SELECT name FROM pragma_table_info(" + quote(r[0]) + ")"); (i[0] ? i[0].values : []).forEach(function (c) { cols.push({ name: c[0] }); }); }
      catch (e) { /* a view of a table that was dropped has no columns to show */ }
      out.views.push({ name: r[0], columns: cols });
    });
    names("index").forEach(function (r) {
      var i = db.exec("SELECT name FROM pragma_index_info(" + quote(r[0]) + ")");
      out.indexes.push({ name: r[0], table: r[1], columns: (i[0] ? i[0].values : []).map(function (c) { return c[0]; }) });
    });
    out.readOnly = !!(name && isShared(name));
    if (out.readOnly) { sharedSchema[name] = out; }
    return out;
  }
  function quote(text) { return "'" + String(text).replace(/'/g, "''") + "'"; }

  // Runs one statement and undoes it. Returns the error message, or "" if SQL accepted it
  function tryOne(db, sql) {
    var said = "";
    db.exec("SAVEPOINT try_one");
    try { db.exec(sql); } catch (e) { said = String(e && e.message || e); }
    db.exec("ROLLBACK TO try_one; RELEASE try_one");
    return said;
  }

  // A whole run for marking, on a fresh copy: the last result table (every row), the table_state queries and the tables
  function markRun(name, sql, checks) {
    return (isShared(name) ? shared[name] : fresh(name)).then(function (db) {
      var r = runAll(db, sql, 0), out = { error: r.error, last: r.sets.length ? r.sets[r.sets.length - 1] : null, after: {}, tries: {}, tables: {}, views: {}, indexes: [] };
      if (!r.error) {
        checks.forEach(function (c) {
          if (c.type === "table_state" && !(c.query in out.after)) {
            try {
              var q = db.exec(c.query);
              out.after[c.query] = { rows: q[0] ? q[0].values : [] };
            } catch (e) { out.after[c.query] = { rows: [], error: String(e.message || e) }; }
          }
        });
        checks.forEach(function (c) {   // rules on a table: try each row, note what SQL said, then take it out again
          if (c.type === "refuses") { (c.refuse || []).concat(c.allow || []).forEach(function (q) { out.tries[q] = tryOne(db, q); }); }
        });
        var sch = schemaOf(db, isShared(name) ? name : "");
        var lower = function (c) { return String(c.name || c).toLowerCase(); };
        sch.tables.forEach(function (t) { out.tables[t.name.toLowerCase()] = t.columns.map(lower); });
        sch.views.forEach(function (v) { out.views[v.name.toLowerCase()] = v.columns.map(lower); });
        out.indexes = sch.indexes.map(function (x) { return { name: x.name.toLowerCase(), table: x.table.toLowerCase(), columns: x.columns.map(lower) }; });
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
      dbFor(d.key, d.db, d.size).then(function (db) {
        var t0 = performance.now(), r = runAll(db, String(d.sql || ""), d.cap || SR.CAP);
        r.time = (performance.now() - t0) / 1000;
        r.schema = schemaOf(db, isShared(d.db) ? d.db : "");
        r.open = !isShared(d.db) && isOpen(db);
        reply(r);
      }, fail);
    } else if (d.op === "reset") {
      if (isShared(d.db)) { dbFor(d.key, d.db).then(function (db) { reply({ schema: schemaOf(db, d.db) }); }, fail); return; }
      var k = isMade(d.db) ? "made:" + d.db : d.key;
      if (dbs[k]) { try { dbs[k].db.close(); } catch (x) { /* ignore */ } delete dbs[k]; }
      if (isMade(d.db)) { reply({ schema: visitsSchema(d.size) }); return; }   // made again on the next run
      dbFor(d.key, d.db).then(function (db) { reply({ schema: schemaOf(db) }); }, fail);
    } else if (d.op === "schema") {
      if (isMade(d.db) && !dbs["made:" + d.db]) { reply({ schema: visitsSchema(d.size) }); return; }
      dbFor(d.key, d.db).then(function (db) { reply({ schema: schemaOf(db, isShared(d.db) ? d.db : "") }); }, fail);
    } else if (d.op === "mark") {
      var checks = d.checks || [];
      Promise.all([markRun(d.db, String(d.sql || ""), checks), markRun(d.db, String(d.solution || ""), checks)]).then(function (both) {
        reply({ marks: SR.mark(checks, String(d.sql || ""), both[0], both[1]), error: both[0].error, goalError: both[1].error });
      }, fail);
    }
  };
}());
