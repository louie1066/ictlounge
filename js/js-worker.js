/* JavaScript Basic course, console mode: runs one program in this Web Worker, then is ended by the page (js/js-run.js runConsole).
   A worker has no web page, no localStorage and no cookies. Before the learner's code runs, every way to reach the network or
   the site's storage is deleted, so the code can only work things out and write to the console.
   The page ends this worker with terminate() after 3 seconds or when Stop is pressed: code cannot block that. */
importScripts("js-run.js" + self.location.search);
(function () {
  "use strict";
  var post = self.postMessage.bind(self), setT = self.setTimeout.bind(self), started = false;
  var GONE = ["fetch", "XMLHttpRequest", "WebSocket", "WebSocketStream", "EventSource", "WebTransport", "indexedDB", "caches",
    "cookieStore", "importScripts", "Worker", "SharedWorker", "BroadcastChannel", "Request", "Response", "postMessage",
    "requestFileSystem", "webkitRequestFileSystem", "storageFoundation"];
  function remove(name) {
    for (var o = self; o; o = Object.getPrototypeOf(o)) {
      try { delete o[name]; } catch (e) { /* keep going */ }
    }
    try { if (name in self) { Object.defineProperty(self, name, { value: undefined, writable: false, configurable: false }); } } catch (e) { /* keep going */ }
  }
  self.onmessage = function (e) {
    if (started) { return; }   // one program per worker
    started = true;
    var d = e.data || {};
    var rt = self.JsRun.runtime(self, { limit: d.limit || 2000, maxLines: 500, send: function (msg) { post(msg); } });
    GONE.forEach(remove);
    self.onmessage = null;
    rt.run(String(d.code || ""));
    if (rt.stopped()) { return; }
    (function wait() {   // timers still to run (setTimeout): finish once they have run; the page's 3 second limit ends the rest
      if (rt.pending() > 0) { setT(wait, 30); return; }
      post({ type: "done" });
    }());
  };
}());
