// js/export/export.js
// C.Export: makes one self-contained web page that plays the project, with no editor and no network.
// html() is headless; save() is the menu item.
(function (C) {
  'use strict';

  // Nothing in the page may be fetched from anywhere: all it needs is inside it.
  const POLICY = "default-src 'none'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; " +
    "img-src data: blob:; media-src data: blob: mediastream:; base-uri 'none'; form-action 'none'";

  const ENTITIES = { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' };

  function escapeHtml(text) {
    return String(text).replace(/[&<>"']/g, function (ch) { return ENTITIES[ch]; });
  }

  // The library pictures the project uses, and no others.
  function usedAssets(project) {
    const wanted = new Set();
    project.sprites.forEach(function (sprite) {
      (sprite.costumes || []).forEach(function (c) { wanted.add(c.src); });
    });
    const sprites = [];
    C.Assets.sprites().forEach(function (sprite) {
      const costumes = sprite.costumes.filter(function (c) { return wanted.has('asset:' + sprite.id + '/' + c.id); });
      if (costumes.length) sprites.push({ id: sprite.id, name: sprite.name, costumes: costumes });
    });
    const backdrops = C.Assets.backdrops().filter(function (b) { return wanted.has('asset:backdrop/' + b.id); });
    return { sprites: sprites, backdrops: backdrops };
  }

  // The whole page as text. Every "<" in the data is written as \u003c, so nothing a person typed can
  // end the element it is in or start another.
  function html(project) {
    const data = C.util.toJson({ project: project, assets: usedAssets(project) }).replace(/</g, '\\u003c');
    const title = escapeHtml(project.title);
    return [
      '<!DOCTYPE html>',
      '<html lang="en-GB">',
      '<head>',
      '<meta charset="utf-8">',
      '<meta http-equiv="Content-Security-Policy" content="' + POLICY + '">',
      '<meta name="viewport" content="width=device-width, initial-scale=1">',
      '<title>' + title + '</title>',
      '<link rel="icon" href="data:,">',
      '<style>',
      C.PlayerBundle.css,
      '</style>',
      '</head>',
      '<body>',
      '<main id="player">',
      '<h1 id="project-name">' + title + '</h1>',
      '<noscript><p>Turn on JavaScript to play this.</p></noscript>',
      '<section id="stage-panel" aria-label="Stage">',
      '<div id="stage-frame"><div id="stage-wrap">',
      '<canvas id="stage-canvas" width="640" height="400" tabindex="0" role="img" aria-label="Stage"></canvas>',
      '<div id="stage-monitors"></div><div id="stage-bubbles"></div><div id="stage-ask"></div>',
      '</div></div>',
      '<div id="stage-controls">',
      '<button type="button" id="btn-go" class="key key-go" data-icon="go"><span class="label">Go</span></button>',
      '<button type="button" id="btn-stop" class="key key-stop" data-icon="stop" disabled><span class="label">Stop</span></button>',
      '<output id="stage-coords" aria-hidden="true"></output>',
      '<button type="button" id="btn-keypad" class="key" data-icon="keys" title="On-screen keys" aria-pressed="false" hidden><span class="label">Keys</span></button>',
      '<button type="button" id="btn-fullscreen" class="key key-icon" data-icon="fullscreen" aria-label="Full screen" title="Full screen" aria-pressed="false"></button>',
      '</div>',
      '<div id="stage-keypad"></div>',
      '</section>',
      '</main>',
      '<div id="live" class="visually-hidden" aria-live="polite"></div>',
      '<script type="application/json" id="project-data">' + data + '</script>',
      '<script>',
      C.PlayerBundle.js,
      '</script>',
      '</body>',
      '</html>',
      ''
    ].join('\n');
  }

  // Text still being typed in a box counts too: leaving the box stores it.
  function save() {
    const active = document.activeElement;
    if (active && active.tagName === 'INPUT' && active.type !== 'file') active.blur();
    if (C.Editor && C.Editor.save) C.Editor.save();
    const project = C.Store.getProject();
    if (!project) return false;
    const name = C.Files.fileName(project.title, '.html');
    try {
      C.Files.download(name, html(project), 'text/html;charset=utf-8');
    } catch (err) {
      console.error('Clackety: could not make the web page', err);
      C.Dialogs.toast('The web page could not be made. Your project has not changed.', { kind: 'error' });
      return false;
    }
    C.Dialogs.toast('Saved a web page called ' + name + '. It plays your project. To change the project later, ' +
      'use “Save to a file” too.', { kind: 'ok' });
    return true;
  }

  C.Export = { html: html, save: save };
})(globalThis.Clackety = globalThis.Clackety || {});
