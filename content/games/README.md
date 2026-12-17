# Game Vault (content/games)

The Game Vault keeps open source games playable in the browser. The section name, address and introduction are set once
in `generate.py` (`GAME_VAULT_NAME`, `GAME_VAULT_DIR`, `GAME_VAULT_INTRO`), so renaming the section means changing those.

- `games.json` lists the games (id, title, menu blurb, summary, search description, scripts to load).
- `<id>.html` is the page body for each game: the information, the player markup and the licence.
- `colossal-cave-source/` holds the Colossal Cave sources: `adventure.yaml` and `COPYING` from Open Adventure
  (BSD 2-clause) and `engine.src.js`, the JavaScript port of the game engine.
- `python3 scripts/build_colossal_cave.py` turns the YAML and `engine.src.js` into `js/colossal-cave.js`. Run it after
  changing either, and commit the result. `js/game-vault.js` is the player that runs any game that offers `createGame(io)`.

To add a game: add an entry to `games.json`, write `<id>.html`, and add its engine script to `js/`.
The games pages are built by `generate.py` into `games/`.
