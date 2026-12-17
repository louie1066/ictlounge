/* Zork I for the Game Vault player (js/game-vault.js).
   JSZM (above) runs the original Zork I story file (Release 119, serial 880429, MIT licence, (c) 2025 Microsoft).
   This part connects JSZM to the player: it offers Zork1.createGame(io) with the same shape as ColossalCave.createGame,
   so game-vault.js can run either game. Saved games are kept in this browser with io.saveState and io.loadState. */
(function () {
  "use strict";

  function storyBytes() {
    var bin = window.atob(STORY), out = new Uint8Array(bin.length);
    for (var i = 0; i < bin.length; i++) { out[i] = bin.charCodeAt(i); }
    return out;
  }
  function toText(bytes) {
    var s = "";
    for (var i = 0; i < bytes.length; i++) { s += String.fromCharCode(bytes[i]); }
    return window.btoa(s);
  }
  function fromText(text) {
    var bin = window.atob(text), out = new Uint8Array(bin.length);
    for (var i = 0; i < bin.length; i++) { out[i] = bin.charCodeAt(i); }
    return out;
  }

  // JSZM is written as generator functions. The only things that wait are the reads, which yield a promise:
  // drive() runs the generator, waits for each promise, and passes the typed line back in.
  function drive(gen) {
    return new Promise(function (resolve, reject) {
      function step(method, value) {
        var r;
        try { r = gen[method](value); } catch (err) { reject(err); return; }
        if (r.done) { resolve(r.value); return; }
        Promise.resolve(r.value).then(function (v) { step("next", v); }, function (e) { step("throw", e); });
      }
      step("next");
    });
  }

  function createGame(io) {
    var vm = new JSZM(storyBytes());
    vm.print = function* (text) { io.print(text); };
    vm.highlight = function* () {};
    vm.restarted = function* () {};
    vm.read = function* () {
      var line = yield io.readline();
      line = String(line || "").replace(/[^\x20-\x7e]/g, " ").replace(/\s+/g, " ").trim();
      io.print(" " + line + "\n");                 // the player shows typed commands as "> command"
      return line;
    };
    vm.save = function* (bytes) { return !!io.saveState(toText(bytes)); };
    vm.restore = function* () {
      var text = io.loadState();
      if (!text) { return null; }
      try { return fromText(text); } catch (err) { return null; }
    };
    vm.updateStatusLine = function* (room, moves, score) {   // JSZM passes global 18 (moves) before global 17 (score)
      if (io.status) { io.status(room, score, moves); }
    };
    return { run: function () { return drive(vm.run()).then(function () { return "quit"; }); } };
  }

  window.Zork1 = { createGame: createGame };
})();
