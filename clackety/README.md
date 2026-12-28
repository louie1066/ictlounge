# Clackety

Clackety is a block programming tool for ages 10 and up. Learners snap coloured blocks together to move sprites around a stage, and they can read the same program as Python.

It also has challenges that check the answer automatically, bug hunts and three example projects. A finished project can be exported as a web page that plays on its own. It runs in the browser, and nothing leaves the browser.

## Try it on your computer

1. Copy the whole folder to your computer, and keep its folders as they are.
2. Open `index.html` in Chrome. It runs straight from the folder, with no server and no install. (Right-click the file, choose "Open with", then Google Chrome.)

## Host it

Upload the whole folder to any static host, such as GitHub Pages, Netlify or your school's web space. A sub-folder is fine, for example `https://example.com/computing/clackety/`. All the links are relative.

There is no build step and no server code. Upload `index.html`, `css/`, `js/`, `assets/`, `content/` and `vendor/`. You do not need `tests/`, `docs/` or `node_modules/` to run the site.

## Export as a web page

The Project menu has "Export as web page". It saves one HTML file that plays the project as it is at that moment: the stage, the Go and Stop buttons, and the sprites and backdrops the project uses. The page has no editor, and it blocks all network requests. Dragging sprites before Go is off. Share the file, or upload it to a web host like any other page.

Limits:

- It was tested in Google Chrome only.
- An exported page cannot be reopened in Clackety. To change the project later, also use "Save to a file" in the Project menu, and open that copy with "Open…".

### For developers: rebuild the player bundle

The exported page carries a copy of the runtime and the stage, kept in `js/export/player-bundle.js`. After changing any file listed in `scripts/build-player-bundle.js`, or `css/base.css`, the stage part of `css/layout.css` or `css/export-player.css`, run:

```
node scripts/build-player-bundle.js
```

Then commit the new bundle. A new runtime or block file must be added to the list in that script. The test in `tests/unit/t26-export.test.js` fails until the bundle matches its sources.

## Where things are

| Folder or file | What is in it |
|---|---|
| `index.html` | The page, and the list of script files in the order they load. New files are added here. |
| `js/blocks/` | Block definitions, one file per category: what each block looks like. |
| `js/runtime/actions/` | What each block does when it runs. |
| `js/learn/python-templates.js` | The Python text for each block. |
| `js/export/` | "Export as web page", and the player bundle that the exported page uses. |
| `scripts/build-player-bundle.js` | Rebuilds the player bundle. See "Export as a web page". |
| `content/challenges/`, `content/bug-hunts/`, `content/examples/` | Challenges, bug hunts and examples. |
| `docs/BLOCKS.md` | The full list of blocks, for developers. |
| `tests/` | Automated tests. |

## Add a block

This example adds a Looks block, "say … in capitals". A block needs three parts: a definition, what it does when it runs, and its Python line.

**1. Define it.** In `js/blocks/looks.js`, paste this between the `lo_say` block and the `lo_say_for` block:

```js
  C.Blocks.define({
    type: 'lo_say_caps', cat: 'looks', shape: 'stack', stage: false,
    rows: ['say {TEXT} in capitals'],
    args: { TEXT: { kind: 'text', value: 'Good day!' } },
    tip: 'Shows a speech bubble with the words in capital letters.'
  });
```

The `type` starts with the short name of its category (`lo_` for Looks). Every `{TEXT}` in `rows` needs a matching entry in `args`.

**2. Make it do something.** In `js/runtime/actions/looks.js`, paste this just before the line `A.statement('lo_say_for', function* (ctx) {`:

```js
  // Like "say", but the words are in capital letters.
  A.statement('lo_say_caps', ctx => {
    const me = ctx.target;
    if (me.isStage) return;
    const text = ctx.text('TEXT').toUpperCase().slice(0, MAX_BUBBLE);
    me.say = text ? { text, kind: 'say' } : null;
    if (text) ctx.rt.record('says', { spriteId: me.spriteId, text, kind: 'say', t: ctx.rt.time });
    changed(ctx, me);
  });
```

**3. Show it in Python.** In `js/learn/python-templates.js`, paste this on the line after `call('lo_say', 'say', ['TEXT', 'text']);`:

```js
  def('lo_say_caps', (g, node) => 'say(' + g.text(node, 'TEXT', P.ATOM) + '.upper())');
```

**4. Reload the page and try it.** Tock needs a start block first: in the Events tab, drag "when Go is pressed" onto the workspace. Then open the Looks tab. The new block sits between "say … in a bubble" and "say … and hold for … sec". Drag it out and drop it just under the start block, so that the two join. Press Go: Tock says "GOOD DAY!". The Python tab, at the bottom, shows the same program with the line `say("Good day!".upper())`.

Then update the tests, as described in "After you add a block or a challenge" below.

## Add a challenge

This example adds challenge 9, "Say it in capitals". It needs a file, one script tag, and checks. The checks are inside the file.

**1. Create the file** `content/challenges/09.js` with this content:

```js
/* Challenge 9: say in capitals. Level 4, because the tests check that levels never go down along the list. */
(function (C) {
  'use strict';
  C.Content.add('challenge', () => {
    const B = C.Build;
    return {
      format: 'clackety-challenge', version: 1, id: 'say-in-capitals', kind: 'challenge',
      title: 'Say it in capitals', level: 4, concepts: ['sequence'],
      goal: 'Make Tock say HELLO in capital letters when Go is pressed.\nPress Go to try your blocks, then press Check my work.',
      hints: [
        'Tock needs a block that says words in capital letters. Which block is it?',
        'Put a “when Go is pressed” block at the top, then a “say … in capitals” block under it.',
        'Type hello in the “say” block. The capitals block shows it as HELLO.'
      ],
      allowed: ['ev_go', 'lo_say_caps', 'op_join'],
      starter: B.project({
        title: 'Say it in capitals', backdrop: 'plain',
        sprites: [
          B.sprite({ name: 'Tock', asset: 'tock', scripts: [[B.b('ev_go')]] })
        ]
      }),
      runs: [{ seconds: 3, checks: [
        { type: 'says', text: 'HELLO', match: 'is',
          pass: 'Tock said HELLO.',
          fail: 'Tock has not said HELLO yet.' }
      ] }],
      checks: [
        { type: 'uses', blocks: ['lo_say_caps'], min: 1,
          fail: 'Use the “say … in capitals” block, so the letters come out as capitals.' }
      ],
      success: 'Tock shouted HELLO! The capitals block turns the words into capital letters before Tock says them.'
    };
  });
})(globalThis.Clackety = globalThis.Clackety || {});
```

The checks do the marking. `runs` holds checks on what happens while the program runs. `says` looks at what a sprite said, but it ignores capitals, so `checks` also uses `uses` to make sure the learner used the new block. Other check types are listed in `docs/PROJECT-FORMAT.md`, section 4.

**2. Add the script tag.** In `index.html`, paste this on the line after the one for `content/challenges/08.js`:

```html
  <script data-node src="content/challenges/09.js"></script>
```

**3. Reload the page and open the challenge.** Press the Learn button and choose "Say it in capitals". Press "Check my work" first: it says "Tock has not said HELLO yet." Then build the same script as in the block example, change its text to hello, and press "Check my work" again. It passes.

## Add an example or a bug hunt

- **Example:** copy a file in `content/examples/`, change its `id`, `title`, `about`, `how` and `project`, then add its script tag to `index.html`.
- **Bug hunt:** copy a file in `content/bug-hunts/`, change the same kind of fields, add a `symptom` line that says what goes wrong, then add its script tag.

## After you add a block or a challenge

The tests check the built-in lists, so `npm test` reports failures until these match. For the two examples above:

- **Block (`lo_say_caps`):**
  - `docs/BLOCKS.md`: add the row below to the Looks table, after `lo_say` († means it is not offered for the stage). Change `## Looks (21)` to `## Looks (22)`, and change the total to 137 in the bold "Total" line and its sum.

    ```
    | `lo_say_caps` † | say {TEXT} in capitals | stack | TEXT text="Good day!" | Like `lo_say`, in capital letters. | `say(«TEXT».upper())` |
    ```

  - `tests/unit/t04-blocks.test.js`, `tests/unit/t08-actions.test.js`, `tests/unit/t14-python.test.js` and `tests/browser/t04-blocks.test.js`: change 136 to 137 in each of the seven places where it appears.
  - `tests/unit/t14-python.test.js`: add `lo_say_caps: /^say\(/,` to the `FIRST` list, after `lo_say: /^say\(/,`.
  - `tests/unit/t08-actions.test.js`: add this test just before `test('looks: say, think, say and hold'`:

    ```js
    test('say in capitals: capitals, cut to 200, and empty text takes the bubble away', () => {
      assert.equal(at([go(b('lo_say_caps', { TEXT: 'hello' }))]).say.text, 'HELLO');
      assert.equal(at([go(b('lo_say_caps', { TEXT: 'x'.repeat(300) }))]).say.text.length, 200);
      assert.equal(at([go(b('lo_say_caps', { TEXT: 'a' }), b('lo_say_caps', { TEXT: '' }))]).say, null);
    });
    ```

- **Challenge (`say-in-capitals`):**
  - `tests/unit/t16-challenges.test.js`: change "eight" to "nine" in the test name, and change the two 8s in `challenges.length, 8` and `.size, 8` to 9.
  - `tests/browser/t16-challenges.test.js`: change the 8 in `.learn-item').count(), 8` to 9.
  - Create `tests/solutions/challenge-09.js`, with two solutions and two wrong attempts:

    ```js
    'use strict';
    // Say it in capitals: one typed word, or two pieces joined. Wrong: no block, or a plain "say".
    const { learner } = require('./challenge-helper');

    module.exports = (C, challenge) => {
      const B = C.Build;
      const go = (...blocks) => learner(C, challenge, { Tock: [[B.b('ev_go'), ...blocks]] });
      return {
        starterFails: true,
        solutions: [
          go(B.b('lo_say_caps', { TEXT: 'hello' })),
          go(B.b('lo_say_caps', { TEXT: B.b('op_join', { A: 'he', B: 'llo' }) }))
        ],
        wrong: [
          { project: go(), message: /has not said HELLO/ },
          { project: go(B.b('lo_say', { TEXT: 'hello' })), message: /Use the/ }
        ]
      };
    };
    ```

- **Bug hunt or example:** the tests also count them. `tests/unit/t18-bug-hunts.test.js` expects 4 bug hunts and `tests/unit/t19-examples.test.js` expects 3 examples.

## Run the tests

You need Node 22, Google Chrome and Python 3 (it checks the Python view).

```
npm install
npm test
npm run test:browser
```

`npm test` checks the logic without a browser. `npm run test:browser` opens Chrome to check the screen. If Chrome is not at `/usr/bin/google-chrome`, set the `CHROME` environment variable to its path first.

## Browser support

Clackety is tested in Chrome on a computer only. Other browsers have not been tested, so they may not work.

## What was tested, and known limits

Automated tests in Google Chrome cover every block, a small program for each block category, the examples, challenges and bug hunts, saving and opening, the web page export, Teacher tools, dragging by mouse and by touch, and screen widths from 320 to 1440 pixels. They also check the main controls by keyboard, and text contrast in light and dark. A separate run-through of the buttons, menus and dialogs, also in Chrome, found some problems, which were fixed.

Known limits:

- **Not tested on real devices.** Touch was tested by imitating it in Chrome, not on a real phone, tablet or Chromebook. Safari, Firefox and screen readers were not tested. Try your own devices before a lesson.
- **Sounds** were checked by measuring them, not by listening.
- **The microphone** was tested with a made-up sound stream, not a real microphone.
- **Phones** can open and run projects. Building on a small screen is possible, but it is cramped.
- **Challenge links** suit challenges made of blocks. Drawn or uploaded pictures make a link too long: share those as a file.
- **The Python view is for reading.** It does not run in ordinary Python without changes.
- **One script** can be up to 1,200 blocks long. Clackety says so if a join would go past that. Scripts of several hundred blocks take a few seconds to open.
- **Very heavy projects** slow down. Thirty-one endless scripts that all clone, stamp and fill lists ran at about 6 frames a second, and Stop took over a second.
- **Two tabs** with the same project: Clackety asks which one to keep. It does not join the two together.
- **Undo** starts afresh for each sprite when you switch to it.
- **Work is saved in one browser on one computer.** Clearing the browser's data deletes it, so save anything important to a file.

## Privacy

Nothing leaves the browser. There are no accounts, no cookies, no tracking and no network requests: the site loads only its own files. Projects are saved in the browser's own storage on that computer. To keep a copy, use "Save to a file" in the Project menu.

The microphone is used only if a running project uses the "microphone loudness" block. The browser asks first, the level is measured on the computer, nothing is recorded or sent, and the microphone is let go when the program stops or finishes.

## Credits

Clackety uses Blockly 13.5.1 and @blockly/field-colour 13.5.1, made by the Blockly team, and lz-string 1.5.0, made by pieroxy. The art, sounds and block wording are original to Clackety. The licences and the texts are in `LICENSES.md`.

## Licence

Not chosen yet.
