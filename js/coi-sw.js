/* Service worker for the Video Converter only. generate.py copies it to build/tools/coi-sw.js so its scope is /tools/.
   The fast (multi-thread) FFmpeg needs SharedArrayBuffer, which browsers only allow on a "cross-origin isolated" page.
   That needs two response headers, which GitHub Pages cannot send, so this worker adds them to the Video Converter page.
   Every other request passes straight through (no respondWith), so other tool pages are not changed. */
"use strict";
self.addEventListener("install", function () { self.skipWaiting(); });
self.addEventListener("activate", function (e) { e.waitUntil(self.clients.claim()); });
self.addEventListener("fetch", function (e) {
  var req = e.request;
  if (req.mode !== "navigate" || !/\/tools\/video-converter(\.html)?$/.test(new URL(req.url).pathname)) { return; }
  e.respondWith(fetch(req).then(function (res) {
    if (!res.ok) { return res; }
    var headers = new Headers(res.headers);
    headers.set("Cross-Origin-Opener-Policy", "same-origin");
    headers.set("Cross-Origin-Embedder-Policy", "require-corp");
    return new Response(res.body, { status: res.status, statusText: res.statusText, headers: headers });
  }));
});
