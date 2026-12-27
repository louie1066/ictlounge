# Game Vault (content/games)

The Game Vault keeps open source games playable in the browser. The section name, address and introduction are set once
in `generate.py` (`GAME_VAULT_NAME`, `GAME_VAULT_DIR`, `GAME_VAULT_INTRO`), so renaming the section means changing those.

- `games.json` lists the games (id, title, menu blurb, summary, search description, scripts to load).
- `<id>.html` is the page body for each game: the information, the player markup and the licence.
- `colossal-cave-source/` holds the Colossal Cave sources: `adventure.yaml` and `COPYING` from Open Adventure
  (BSD 2-clause) and `engine.src.js`, the JavaScript port of the game engine.
- `python3 scripts/build_colossal_cave.py` turns the YAML and `engine.src.js` into `js/colossal-cave.js`. Run it after
  changing either, and commit the result. `js/game-vault.js` is the player that runs any game that offers `createGame(io)`.

- `zork-1-source/` holds Zork I: `zork1.z3` (the original Infocom story file) and `LICENSE` (MIT, Microsoft 2025) from
  historicalsource/zork1, `jszm.js` (JSZM by zzo38, public domain, github.com/DLehenbauer/jszm, unchanged) and
  `adapter.src.js`, which connects JSZM to the player. `python3 scripts/build_zork_1.py` builds `js/zork-1.js` from them.
- The player block's `data-gv` names the engine (default `ColossalCave`), `data-save` sets the saved-game key and
  `data-join="off"` is for games that do not wrap their own text. A `data-status` line (two spans) shows place, score and moves.

- `play-against-deep-blue` is a chess game against a computer at about Deep Blue's strength. Its files are
  `js/deep-blue-engine.js` (engine wrapper), `js/deep-blue-board.js` (board), `js/deep-blue-game.js` (controller),
  `css/deep-blue.css` (styles), `js/vendor/stockfish/` (the Stockfish engine, unmodified, GPL v3) and `js/vendor/chess-js/`
  (chess rules). A game lists its stylesheets under the `"styles"` key in `games.json`; `generate.py` loads them before the scripts.
  Test with `python3 scripts/test_deep_blue_engine.py` and `python3 scripts/test_deep_blue_game.py`.

To add a game: add an entry to `games.json`, write `<id>.html`, and add its engine script to `js/`.
The games pages are built by `generate.py` into `games/`.
