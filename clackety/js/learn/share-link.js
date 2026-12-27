// js/learn/share-link.js
// Owner: task 17. C.ShareLink: a challenge packed into the part of the address after '#', which is never sent
// to a server (docs/PROJECT-FORMAT.md section 5). A link can come from anyone, so it is unpacked with a size
// limit and then checked exactly like a file. Headless: only openFromLocation and listen touch the page.
(function (C) {
  'use strict';

  const PREFIX = '#c=1.';
  const LONG = 8000;                     // characters of address: longer may be cut by some apps
  const MAX_TEXT = 2 * 1024 * 1024;      // unpacked
  const MAX_PACKED = 1024 * 1024;
  const TINY_PICTURE = 200;              // the see-through or grey stand-in, not someone's picture
  const ALPHABET = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+-$';

  const BROKEN = 'This challenge link is damaged or was cut short. Ask for the link again, or for the file.';
  const LONG_MESSAGE = 'This link is long and some apps may cut it. Sharing the file is safer.';
  const PICTURES_MESSAGE = 'This challenge has your own pictures in it, so share it as a file.';

  function encode(challenge) {
    return PREFIX + globalThis.LZString.compressToEncodedURIComponent(JSON.stringify(challenge));
  }

  // LZString's own unpacking, but it gives up (null) once the text passes `limit`: a short hostile link
  // could otherwise unpack into gigabytes and freeze the page.
  function unpack(packed, limit) {
    let index = 0;
    let value = 0;
    let mask = 0;
    function bits(count) {
      let out = 0;
      for (let i = 0; i < count; i++) {
        if (!mask) {
          if (index >= packed.length) throw new Error('cut short');
          value = ALPHABET.indexOf(packed.charAt(index++));
          if (value < 0) throw new Error('not ours');
          mask = 32;
        }
        if (value & mask) out |= 1 << i;
        mask >>= 1;
      }
      return out;
    }
    const words = [null, null, null];
    const out = [];
    let width = 2;
    let room = 1;                        // new words until codes get one bit wider
    let before = '';
    let length = 0;
    const grow = function () {
      if (--room === 0) { room = 2 ** width; width++; }
      if (width > 24) throw new Error('too big');
    };
    for (;;) {
      let code = bits(width);
      if (code === 2) return out.join('');
      if (code === 0 || code === 1) {    // a character not seen before
        words.push(String.fromCharCode(bits(code ? 16 : 8)));
        code = words.length - 1;
        // The very first character neither counts towards the width nor makes a new word.
        if (before) grow();
      }
      let word = words[code];
      if (typeof word !== 'string') {
        if (code !== words.length || !before) return null;
        word = before + before.charAt(0);
      }
      length += word.length;
      if (length > limit) return null;
      out.push(word);
      if (before) {
        words.push(before + word.charAt(0));
        grow();
      } else {
        width = 3;
        room = 4;
      }
      before = word;
    }
  }

  // Words the file checker uses that would be odd for a link.
  function forLink(message) {
    const m = C.Validate.messages;
    return message === m.damaged || message === m.missing ? BROKEN : message;
  }

  function decode(hash) {
    try {
      let text = String(hash || '').trim();
      if (text.charAt(0) !== '#') text = '#' + text;
      if (text.indexOf(PREFIX) !== 0) return { error: BROKEN };
      let packed = text.slice(PREFIX.length);
      if (!packed || packed.length > MAX_PACKED) return { error: BROKEN };
      // Some apps rewrite + and $ as %2B and %24, or turn + into a space.
      if (packed.indexOf('%') >= 0) packed = decodeURIComponent(packed);
      const json = unpack(packed.replace(/ /g, '+'), MAX_TEXT);
      if (!json) return { error: BROKEN };
      const data = JSON.parse(json);
      const result = C.Validate.challenge(typeof data === 'string' ? null : data);
      if (!result.ok) return { error: forLink(result.message) };
      return { challenge: result.challenge, notes: result.notes };
    } catch (err) {
      return { error: BROKEN };
    }
  }

  function hasOwnPictures(challenge) {
    const sprites = (challenge && challenge.starter && challenge.starter.sprites) || [];
    return sprites.some(s => (s.costumes || []).some(c =>
      typeof c.src === 'string' && c.src.indexOf('data:') === 0 && c.src.length > TINY_PICTURE));
  }

  // {url, message}: url is null when a link cannot be made; message is a warning or the reason.
  function urlFor(challenge, base) {
    if (hasOwnPictures(challenge)) return { url: null, message: PICTURES_MESSAGE };
    const page = base !== undefined ? base : (globalThis.location ? globalThis.location.href : '');
    const url = String(page).split('#')[0] + encode(challenge);
    if (url.length > MAX_PACKED) return { url: null, message: 'This challenge is too big for a link, so share it as a file.' };
    return { url: url, message: url.length > LONG ? LONG_MESSAGE : null };
  }

  // A link must not take over a built-in challenge's saved work and tick by using its id.
  function ownId(challenge) {
    const built = C.Content.get(challenge.id);
    if (!built || !built.starter) return challenge;
    const text = JSON.stringify(challenge);
    let sum = 0;
    for (let i = 0; i < text.length; i++) sum = (Math.imul(sum, 31) + text.charCodeAt(i)) >>> 0;
    return Object.assign({}, challenge, { id: 'my-' + sum.toString(36) });
  }

  async function openFromLocation() {
    const hash = globalThis.location ? globalThis.location.hash : '';
    if (hash.indexOf('#c=') !== 0) return false;
    // Taken off the address at once, so that a refresh does not open it again.
    globalThis.history.replaceState(null, '', globalThis.location.pathname + globalThis.location.search);
    const found = decode(hash);
    if (found.error) {
      C.Dialogs.alert(found.error, 'Challenge link');       // not waited for: the app carries on behind it
      return false;
    }
    const challenge = ownId(found.challenge);
    const open = C.ChallengePanel.current;
    // The panel keeps the challenge it has when the id is the same, so a changed one is closed first.
    if (open && open.id === challenge.id && JSON.stringify(open) !== JSON.stringify(challenge)) {
      await C.ChallengePanel.close();
    }
    const done = await C.ChallengePanel.open(challenge);
    if (done && found.notes.length) {
      C.Dialogs.alert(['The challenge opened, but some parts were repaired:'].concat(found.notes).join('\n'), 'Challenge link');
    }
    return done;
  }

  let listening = false;
  function listen() {
    if (listening) return;
    listening = true;
    window.addEventListener('hashchange', function () {
      openFromLocation().catch(function (err) { console.error('Clackety: could not open a link', err); });
    });
  }

  C.ShareLink = {
    encode: encode,
    decode: decode,
    urlFor: urlFor,
    openFromLocation: openFromLocation,
    listen: listen,
    hasOwnPictures: hasOwnPictures,
    longAt: LONG,
    messages: { broken: BROKEN, long: LONG_MESSAGE, pictures: PICTURES_MESSAGE }
  };
})(globalThis.Clackety = globalThis.Clackety || {});
