/* Passes a 3D model from one tool page to the 3D CAD Designer without a download. The STL file waits in this browser's own
   storage (IndexedDB) and is deleted as soon as the CAD page has read it. Nothing is sent over the internet.
   CadHandoff.put(name, buffer) and CadHandoff.take() both return promises; take() gives { name, buffer } or undefined. */
window.CadHandoff = (function () {
  "use strict";
  function store(work) {
    return new Promise(function (done, fail) {
      const open = indexedDB.open("computelounge-cad", 1);
      open.onupgradeneeded = function () { open.result.createObjectStore("waiting"); };
      open.onerror = function () { fail(open.error); };
      open.onsuccess = function () {
        const db = open.result, job = db.transaction("waiting", "readwrite"), ask = work(job.objectStore("waiting"));
        job.oncomplete = function () { db.close(); done(ask.result); };
        job.onerror = job.onabort = function () { db.close(); fail(job.error); };
      };
    });
  }
  return {
    HASH: "#from-image-to-stl",
    put: function (name, buffer) { return store(function (s) { return s.put({ name: name, buffer: buffer }, "model"); }); },
    take: function () { return store(function (s) { const ask = s.get("model"); s.delete("model"); return ask; }); }
  };
}());
