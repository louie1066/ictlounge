/* Play Chess Against Deep Blue: two players on two devices (window.DeepBlueOnline).
   It talks to the game server (worker/chess-room.js). This browser tab keeps its seat, so a reload can rejoin. */
(function () {
  "use strict";

  var SEAT = "computelounge-deep-blue-online";

  function keep(value) {
    try {
      if (value) { window.sessionStorage.setItem(SEAT, JSON.stringify(value)); }
      else { window.sessionStorage.removeItem(SEAT); }
    } catch (e) { /* the game still works, but a reload cannot rejoin */ }
  }
  function kept() {
    try { return JSON.parse(window.sessionStorage.getItem(SEAT)); } catch (e) { return null; }
  }

  // Joins the game with this code. handlers.state(state) after every change, handlers.lost() while reconnecting,
  // handlers.gone(why) when there is no way back ("full", "nogame", "moved" or "network").
  function connect(code, token, handlers) {
    var socket = null, ping = null, retry = null, tries = 0, done = false;

    function finish() {
      done = true;
      clearInterval(ping);
      clearTimeout(retry);
      if (socket) { socket.close(); }
    }

    function open() {
      socket = new WebSocket((location.protocol === "https:" ? "wss://" : "ws://") + location.host + "/api/chess/" + code + "/ws");
      socket.onopen = function () {
        socket.send(JSON.stringify({ t: "join", token: token }));
        ping = setInterval(function () { if (socket.readyState === 1) { socket.send("ping"); } }, 25000);
      };
      socket.onmessage = function (event) {
        if (done || event.data === "pong") { return; }
        var m = JSON.parse(event.data);
        if (m.t === "bye") {
          finish();
          if (m.why !== "moved") { keep(null); }
          handlers.gone(m.why);
          return;
        }
        tries = 0;
        token = m.token;
        keep({ code: code, token: token });
        handlers.state(m);
      };
      socket.onclose = function () {
        clearInterval(ping);
        if (done) { return; }
        tries += 1;
        if (tries > 8) { finish(); handlers.gone("network"); return; }
        handlers.lost();
        retry = setTimeout(open, Math.min(8000, 1000 * tries));
      };
    }
    open();

    function send(message) {
      if (socket && socket.readyState === 1) { socket.send(JSON.stringify(message)); return true; }
      return false;
    }

    return {
      code: code,
      move: function (n, uci) { return send({ t: "move", n: n, uci: uci }); },
      resign: function () { send({ t: "resign" }); },
      again: function () { send({ t: "again" }); },
      leave: function () {
        send({ t: "leave" });
        keep(null);
        finish();
      }
    };
  }

  window.DeepBlueOnline = {
    connect: connect,
    saved: kept,
    // Makes a new game on the server. done(code, token) or done(null).
    create: function (colour, done) {
      fetch("/api/chess?colour=" + colour, { method: "POST" })
        .then(function (r) { return r.ok ? r.json() : Promise.reject(new Error("no game")); })
        .then(function (data) { done(data.code, data.token); }, function () { done(null); });
    }
  };
}());
