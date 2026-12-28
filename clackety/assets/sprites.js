/* Built-in sprites, drawn by hand as SVG in a 96 x 96 box, facing right.
   One style: flat colours, a 3-unit ink outline and round joins. */
(function (C) {
  'use strict';

  const INK = '#1B2430';
  const WHITE = '#FFFFFF';

  /* ---------- small drawing helpers ---------- */
  function circle(x, y, r, fill, extra) {
    return '<circle cx="' + x + '" cy="' + y + '" r="' + r + '" fill="' + fill + '"' + (extra || '') + '/>';
  }
  function oval(x, y, rx, ry, fill, extra) {
    return '<ellipse cx="' + x + '" cy="' + y + '" rx="' + rx + '" ry="' + ry + '" fill="' + fill + '"' + (extra || '') + '/>';
  }
  function box(x, y, w, h, r, fill, extra) {
    return '<rect x="' + x + '" y="' + y + '" width="' + w + '" height="' + h + '" rx="' + r + '" fill="' + fill + '"' + (extra || '') + '/>';
  }
  function path(d, fill, extra) {
    return '<path d="' + d + '" fill="' + fill + '"' + (extra || '') + '/>';
  }
  /* a plain ink line */
  function stroke(d, width, colour) {
    return '<path d="' + d + '" fill="none" stroke="' + (colour || INK) + '" stroke-width="' + (width || 3) + '"/>';
  }
  /* an arm, leg or stalk: a thick coloured line with an ink edge */
  function limb(d, width, colour) {
    return stroke(d, width + 6) + stroke(d, width, colour);
  }
  const NONE = ' stroke="none"';
  function eye(x, y, r, px, py) {
    return circle(x, y, r, WHITE, ' stroke-width="2"') +
      circle(x + (px === undefined ? r * 0.3 : px), y + (py || 0), r * 0.55, INK, NONE) +
      circle(x + (px === undefined ? r * 0.3 : px) + r * 0.2, y + (py || 0) - r * 0.22, r * 0.2, WHITE, NONE);
  }
  function svg(body) {
    return '<svg xmlns="http://www.w3.org/2000/svg" width="96" height="96" viewBox="0 0 96 96">' +
      '<g stroke="' + INK + '" stroke-width="3" stroke-linejoin="round" stroke-linecap="round">' +
      body + '</g></svg>';
  }
  function sprite(id, name, costumes) {
    C.Assets.addSprite({
      id: id,
      name: name,
      costumes: costumes.map(function (c) {
        return { id: c[0], name: c[0], svg: svg(c[1]), w: 96, h: 96 };
      })
    });
  }

  /* ---------- Tock: a typewriter key with arms and legs ---------- */
  const RED = '#C2402A';
  const RED_DARK = '#8C2A1B';
  const CREAM = '#FBF0D4';

  function shoe(x, y) {
    return path('M' + (x - 6) + ' ' + (y + 5) + 'V' + (y + 1) + 'q0-6 7-6q10 0 11 8q0 2-3 2h-13q-2 0-2-4Z', RED);
  }
  function hand(x, y) { return circle(x, y, 5, CREAM); }
  function keyHead(dy, face) {
    return '<g transform="translate(0 ' + dy + ')">' +
      circle(45, 38, 29, RED_DARK) +
      circle(50, 36, 28, RED) +
      circle(52, 36, 21, CREAM) +
      stroke('M30 24q6-9 17-12', 3, '#E8765C') +
      face + '</g>';
  }
  const tockFace = eye(48, 31, 5.5) + eye(63, 31, 5) +
    stroke('M49 43q7 7 15 0') + circle(40, 41, 3, '#F0A088', NONE) + circle(69, 40, 2.5, '#F0A088', NONE);
  const tockCheerFace = stroke('M43 31q5-7 10 0') + stroke('M59 31q4.500-7 9 0') +
    path('M47 40h19q-2 11-10 11t-9-11Z', RED_DARK) +
    circle(40, 40, 3, '#F0A088', NONE) + circle(70, 39, 2.5, '#F0A088', NONE);
  const stem = box(43, 61, 12, 14, 3, '#A9B0BC');

  sprite('tock', 'Tock', [
    ['idle',
      limb('M42 71V85', 4, '#A9B0BC') + limb('M57 71V85', 4, '#A9B0BC') + shoe(41, 85) + shoe(57, 85) +
      stem +
      limb('M22 45Q12 50 14 62', 4, CREAM) + hand(14, 63) +
      keyHead(0, tockFace) +
      limb('M73 50Q84 54 82 64', 4, CREAM) + hand(82, 65)],
    ['step',
      limb('M43 70Q37 78 25 80', 4, '#A9B0BC') + limb('M56 70Q64 76 68 85', 4, '#A9B0BC') +
      '<g transform="rotate(20 25 80)">' + shoe(25, 80) + '</g>' + shoe(68, 85) +
      stem +
      limb('M22 45Q13 44 8 52', 4, CREAM) + hand(8, 53) +
      keyHead(-2, tockFace) +
      limb('M73 48Q84 49 89 39', 4, CREAM) + hand(89, 38)],
    ['cheer',
      limb('M43 70L34 85', 4, '#A9B0BC') + limb('M56 70L65 85', 4, '#A9B0BC') + shoe(33, 85) + shoe(65, 85) +
      stem +
      limb('M23 35Q9 31 10 15', 4, CREAM) + hand(10, 14) +
      keyHead(-2, tockCheerFace) +
      limb('M75 33Q87 29 85 14', 4, CREAM) + hand(85, 13)]
  ]);

  /* ---------- Fennel: a slim teal lizard with a leaf tail ---------- */
  const TEAL = '#2BA39A';
  const TEAL_DARK = '#1D7A74';
  const TEAL_LIGHT = '#BFE8D8';
  const LEAF = '#7DBB45';

  function foot(x, y, colour) {
    return path('M' + (x - 5) + ' ' + y + 'q0-5 6-5q5 0 9 3q2 3-2 3h-11q-2 0-2-1Z', colour);
  }
  function fennelLeg(hipX, footX, footY, colour) {
    return limb('M' + hipX + ' 58Q' + ((hipX + footX) / 2 - 5) + ' 66 ' + footX + ' ' + (footY - 3), 5, colour) +
      foot(footX, footY, colour);
  }
  function leafTail(d, turn, x, y) {
    return limb(d, 7, TEAL) +
      '<g transform="translate(' + x + ' ' + y + ') rotate(' + turn + ')">' +
      path('M0 4C-13-2-13-17 1-28C13-17 12-3 0 4Z', LEAF) +
      stroke('M0 3V-18M0-6l-5-5M0-10l5-5', 2, '#3F6E1F') + '</g>';
  }
  const fennelBody =
    path('M31 58C31 45 47 42 59 45C58 33 66 26 76 28C86 30 93 37 92 44C91 50 84 53 74 53C72 64 62 68 49 68C38 68 31 65 31 58Z', TEAL) +
    path('M38 63q14 5 27-4q-4 8-16 8q-7 0-11-4Z', TEAL_LIGHT, NONE) +
    stroke('M76 47q7 1 13-3', 2.5) +
    circle(44, 52, 2.5, TEAL_DARK, NONE) + circle(52, 50, 3, TEAL_DARK, NONE) + circle(59, 54, 2, TEAL_DARK, NONE) +
    eye(73, 37, 6);

  sprite('fennel', 'Fennel', [
    ['walk-1',
      fennelLeg(46, 54, 78, TEAL_DARK) + fennelLeg(66, 58, 78, TEAL_DARK) +
      leafTail('M37 58C24 66 13 62 14 48', -14, 14, 45) +
      fennelBody +
      fennelLeg(41, 26, 82, TEAL) + fennelLeg(63, 80, 82, TEAL)],
    ['walk-2',
      fennelLeg(46, 31, 80, TEAL_DARK) + fennelLeg(66, 80, 80, TEAL_DARK) +
      '<g transform="translate(0 -3)">' + leafTail('M37 58C25 61 17 52 22 40', 12, 22, 37) + fennelBody + '</g>' +
      fennelLeg(42, 49, 82, TEAL) + fennelLeg(62, 57, 82, TEAL)]
  ]);

  /* ---------- Bramble: a hedgehog with pencil spikes ---------- */
  const FUR = '#B98258';
  const FACE = '#F1D2A8';
  const PENCILS = ['#F2B632', '#D9503F', '#3C7DC4', '#5B9E4D'];

  function pencil(x, y, angle, inner, outer, colour) {
    return '<g transform="translate(' + x + ' ' + y + ') rotate(' + angle + ')">' +
      path('M' + inner + '-5H' + (outer - 10) + 'V5H' + inner + 'Z', colour) +
      path('M' + (outer - 10) + '-5L' + outer + ' 0L' + (outer - 10) + ' 5Z', '#F6DDB0') +
      path('M' + (outer - 4) + '-2L' + outer + ' 0L' + (outer - 4) + ' 2Z', INK) + '</g>';
  }
  function fan(x, y, angles, inner, outer) {
    return angles.map(function (angle, i) {
      return pencil(x, y, angle, inner, outer - (i % 2) * 3, PENCILS[i % PENCILS.length]);
    }).join('');
  }
  function paw(x, y) { return oval(x, y, 7, 5, FACE); }

  sprite('bramble', 'Bramble', [
    ['walk',
      paw(30, 79) + paw(64, 79) +
      fan(45, 59, [180, 203, 226, 249, 272, 295], 17, 40) +
      path('M16 70C14 48 29 36 46 36C64 36 72 48 74 60L74 76H24Q16 76 16 70Z', FUR) +
      path('M56 76C52 58 60 46 70 48C78 50 83 59 92 63Q94 68 89 70C81 72 76 77 66 77Z', FACE) +
      circle(61, 49, 6, FUR) + circle(61, 49, 2, FACE, NONE) +
      circle(91, 65, 4, INK) + eye(72, 59, 4.500) +
      stroke('M76 70q4 2 8-1', 2) +
      stroke('M27 57l4-6M38 63l4-6M30 68l3-4', 2.5, '#7A4F30') +
      paw(40, 81) + paw(72, 80)],
    ['curled',
      fan(48, 50, [0, 30, 60, 90, 120, 150, 180, 210, 240, 270, 300, 330], 18, 43) +
      circle(48, 50, 25, FUR) +
      path('M45 60C45 49 57 45 64 51Q71 55 70 60C67 69 49 72 45 60Z', FACE) +
      stroke('M51 57q4 4 8 0', 2.5) + circle(69, 58, 3.800, INK) +
      stroke('M33 43l4-6M45 37l4-6M31 57l3-5M38 68l3-5', 2.5, '#7A4F30')]
  ]);

  /* ---------- Comet: a stubby rocket ---------- */
  const HULL = '#E9EEF4';
  const HULL_SHADE = '#C3CEDB';
  const ORANGE = '#F08B2C';

  const comet =
    path('M42 31L23 12Q18 10 18 17L22 36Z', ORANGE) +
    path('M42 65L23 84Q18 86 18 79L22 60Z', ORANGE) +
    path('M28 34L18 38V58L28 62Z', '#7C8798') +
    path('M26 30H56C74 30 88 40 92 48C88 56 74 66 56 66H26Q22 66 22 60V36Q22 30 26 30Z', HULL) +
    path('M23.500 55H81C74 61 66 64.500 56 64.500H26q-2.500 0-2.500-4Z', HULL_SHADE, NONE) +
    path('M72 34C82 37 89 42 92 48C89 54 82 59 72 62Q77 48 72 34Z', ORANGE) +
    circle(52, 46, 11, '#7C8798') + circle(52, 46, 7, '#8FD0EE', ' stroke-width="2"') +
    stroke('M48 45q1-4 5-4', 2, WHITE) +
    stroke('M34 33V63', 2.5) +
    circle(28.500, 38, 1.800, INK, NONE) + circle(28.500, 48, 1.800, INK, NONE) + circle(28.500, 58, 1.800, INK, NONE);

  sprite('comet', 'Comet', [
    ['idle', comet],
    ['thrust',
      path('M19 38Q9 36 3 40Q9 43 8 45Q4 47 1 48Q4 50 8 51Q9 54 3 57Q9 60 19 58Z', '#F26A2E') +
      path('M19 42Q12 43 8 48Q12 53 19 54Z', '#FFD34D', NONE) +
      comet]
  ]);

  /* ---------- Moth: a big-eyed night moth ---------- */
  const WING = '#A88BD0';
  const WING_FAR = '#76609E';
  const FLUFF = '#F3E6CF';
  const AMBER = '#F5B93B';

  const mothBody =
    oval(39, 60, 21, 13, WING_FAR, ' transform="rotate(-18 39 60)"') +
    stroke('M32 53q4 9 1 18M42 50q4 9 1 18', 2.5) +
    limb('M50 67l-4 11', 2, WING_FAR) + limb('M61 67l3 11', 2, WING_FAR) +
    path('M52 52q6-6 12-2q7 1 7 8q4 6-2 10q-3 7-10 3q-8 3-10-4q-5-5 1-9q-2-4 2-6Z', FLUFF) +
    stroke('M66 36Q64 26 57 20M76 36Q77 26 83 20', 3) +
    path('M58 21C46 22 40 14 41 7C50 6 59 11 58 21Z', AMBER) +
    path('M82 21C80 11 85 5 93 5C95 13 91 21 82 21Z', AMBER) +
    stroke('M56 19L46 11M83 19L90 9', 1.800) +
    circle(71, 48, 16, WING) +
    eye(68, 46, 8, 1.500, 0.500) + eye(83, 46, 5.500, 1.200, 0.500) +
    stroke('M71 58q4 3 8 0', 2.5);

  sprite('moth', 'Moth', [
    ['wings-up',
      path('M50 52C50 30 56 16 68 8C76 16 72 40 58 56Z', WING_FAR) +
      mothBody +
      path('M52 57C34 56 8 40 7 12C26 6 52 28 56 52Q56 57 52 57Z', WING) +
      circle(24, 24, 7, AMBER) + circle(24, 24, 2.500, INK, NONE) +
      stroke('M50 53Q40 42 33 34', 2.5, FLUFF)],
    ['wings-down',
      path('M52 60C62 62 72 74 72 88C60 90 50 78 46 64Z', WING_FAR) +
      mothBody +
      path('M52 55C34 48 6 56 8 84C28 94 52 76 57 60Q57 56 52 55Z', WING) +
      circle(23, 74, 7, AMBER) + circle(23, 74, 2.500, INK, NONE) +
      stroke('M49 59Q38 62 32 68', 2.5, FLUFF)]
  ]);

  /* ---------- Juno: a young inventor ---------- */
  const SKIN = '#C68660';
  const HAIR = '#3B2A2A';
  const SHIRT = '#F2B632';
  const DUNGAREE = '#2F6F8F';
  const BOOT = '#6B432B';
  const BELT = '#8A5A33';

  function boot(x, y) {
    return path('M' + (x - 6) + ' ' + y + 'v-8h10q9 1 9 7q0 3-3 3h-14q-2 0-2-2Z', BOOT);
  }
  function fist(x, y) { return circle(x, y, 4.500, SKIN); }
  function junoBody(backArm, legs, frontArm, mouth) {
    return backArm + legs +
      path('M38 43Q48 39 58 43L61 64H36Z', SHIRT) +
      path('M37 53H59L61 64H36Z', DUNGAREE) +
      stroke('M41 53L40 44M55 53L57 44', 4, DUNGAREE) +
      box(35, 60, 28, 6, 2, BELT) +
      stroke('M55 65v5', 6) + stroke('M55 65v5', 2.5, '#C3CEDB') + circle(55, 72, 3, '#C3CEDB', ' stroke-width="2.500"') +
      box(38, 62, 7, 9, 2, '#B07A48') +
      /* hair bun, head and face */
      circle(27, 19, 9, HAIR) +
      circle(48, 25, 18, SKIN) +
      path('M30 28C25 8 42 2 53 6C62 7 68 14 67 22C58 21 49 17 45 13Q42 21 35 23L34 33Q31 32 30 28Z', HAIR) +
      stroke('M31 16Q47 7 66 16', 4, BELT) +
      circle(49, 12, 6, '#8FD0EE') + circle(62, 14, 5.500, '#8FD0EE') +
      stroke('M46 11q1-3 4-3M59 13q1-3 4-3', 1.500, WHITE) +
      circle(52, 27, 3, INK, NONE) + circle(62, 27, 2.800, INK, NONE) +
      circle(53, 26, 1, WHITE, NONE) + circle(63, 26, 1, WHITE, NONE) +
      mouth + circle(36, 30, 3, SKIN) +
      frontArm;
  }
  const smile = stroke('M52 35q5 4 10 0', 2.5);
  const grin = path('M51 34h12q-1 7-6 7t-6-7Z', '#7A2E22', ' stroke-width="2.500"');

  const standLegs = limb('M42 65L39 83', 6, DUNGAREE) + limb('M55 65L58 83', 6, DUNGAREE) + boot(38, 90) + boot(58, 90);

  sprite('juno', 'Juno', [
    ['stand', junoBody(
      limb('M39 46Q29 50 28 61', 5, SHIRT) + fist(28, 63),
      standLegs,
      limb('M57 46Q69 50 70 60', 5, SHIRT) + fist(70, 62),
      smile)],
    ['walk', junoBody(
      limb('M39 46Q29 46 23 54', 5, SHIRT) + fist(22, 55),
      limb('M43 65Q38 77 27 81', 6, DUNGAREE) + limb('M54 65Q65 73 67 83', 6, DUNGAREE) +
      '<g transform="rotate(30 27 84)">' + boot(26, 88) + '</g>' + boot(68, 90),
      limb('M57 46Q68 50 75 43', 5, SHIRT) + fist(76, 42),
      smile)],
    ['wave', junoBody(
      limb('M39 46Q29 50 28 61', 5, SHIRT) + fist(28, 63),
      standLegs,
      limb('M58 47Q78 47 79 30', 5, SHIRT) + circle(79, 26, 6, SKIN) +
      stroke('M88 18q5 6 3 14M85 10q8 3 9 9', 2.5),
      grin)]
  ]);

  /* ---------- Murk: a grumpy ink blot ---------- */
  const BLOT = '#54468C';
  const BLOT_SHINE = '#9C8CD6';
  const GLARE = '#F6E58D';

  function glare(x, y, r) {
    return circle(x, y, r, GLARE, ' stroke-width="2"') + circle(x + r * 0.3, y + r * 0.15, r * 0.48, INK, NONE);
  }
  const murkFace =
    glare(49, 46, 7) + glare(67, 46, 6) +
    stroke('M39 34L56 42M74 36L62 42', 4.500);
  const murkShine = stroke('M25 46q2-14 16-20', 4, BLOT_SHINE) + circle(24, 55, 2.500, BLOT_SHINE, NONE);

  sprite('murk', 'Murk', [
    ['drip',
      path('M48 14C58 14 60 22 68 22C80 20 84 30 79 38C90 44 90 58 81 63C84 72 79 76 74 72C70 69 68 72 68 80C68 88 58 88 58 80C58 72 52 72 46 74C44 80 34 81 33 73C32 68 27 68 22 71C12 76 6 66 14 60C8 52 10 40 20 37C14 26 24 16 34 22C38 22 40 14 48 14Z', BLOT) +
      murkShine + murkFace +
      stroke('M50 66q9-8 18 0', 3.5) +
      path('M22 78q6 7 0 10q-6-3 0-10Z', BLOT) + circle(85, 78, 4, BLOT)],
    ['grab',
      path('M46 16C56 16 58 24 66 24C76 22 82 30 78 38C84 46 84 60 76 66C78 76 70 82 64 76C58 72 54 78 46 80C38 86 28 82 28 74C22 72 10 80 8 70C8 64 16 64 16 58C8 50 10 40 20 38C14 28 24 18 34 24C38 24 38 16 46 16Z', BLOT) +
      murkShine + murkFace +
      path('M50 60q9-6 19 0q-2 12-10 12t-9-12Z', INK) +
      path('M54 60l4 6l3-6M62 59l3 5l3-4', WHITE, ' stroke-width="1.500"') +
      /* two reaching hands */
      path('M70 36C76 30 78 24 82 22C82 14 87 13 88 20C92 15 96 19 92 24C97 26 94 31 89 29C86 36 82 44 76 45Z', BLOT) +
      path('M70 63C76 62 82 66 85 70C92 68 95 72 89 75C96 78 92 84 86 80C86 87 80 86 80 80C74 78 68 76 66 72Z', BLOT)]
  ]);

  /* ---------- Gem: an eight-sided amber crystal ---------- */
  const OUTER = 'M32 8H64L88 32V64L64 88H32L8 64V32Z';
  function gemShape(top, mid, low, centre) {
    return path(OUTER, mid) +
      path('M32 8H64L60 28H36Z', top, ' stroke-width="1.500"') +
      path('M32 8L36 28L28 36L8 32Z', top, ' stroke-width="1.500"') +
      path('M88 32V64L68 60V36Z', low, ' stroke-width="1.500"') +
      path('M88 64L64 88L60 68L68 60Z', low, ' stroke-width="1.500"') +
      path('M64 88H32L36 68H60Z', low, ' stroke-width="1.500"') +
      path('M36 28H60L68 36V60L60 68H36L28 60V36Z', centre, ' stroke-width="1.500"') +
      path(OUTER, 'none');
  }
  function sparkle(x, y, r) {
    const k = r * 0.22;
    return path('M' + x + ' ' + (y - r) + 'L' + (x + k) + ' ' + (y - k) + 'L' + (x + r) + ' ' + y +
      'L' + (x + k) + ' ' + (y + k) + 'L' + x + ' ' + (y + r) + 'L' + (x - k) + ' ' + (y + k) +
      'L' + (x - r) + ' ' + y + 'L' + (x - k) + ' ' + (y - k) + 'Z', WHITE, ' stroke-width="2"');
  }

  sprite('gem', 'Gem', [
    ['bright',
      gemShape('#FFD166', '#F5A623', '#C9761A', '#FFBE3D') +
      stroke('M36 45V40Q37 36 42 36H50', 4, '#FFF1C9')],
    ['glint',
      gemShape('#FFE29A', '#FFB938', '#DD8A22', '#FFD166') +
      path('M58 28h2l8 8v4L40 68h-4l-4-4Z', '#FFF1C9', NONE) +
      sparkle(68, 24, 17) + sparkle(27, 68, 9)]
  ]);

  /* ---------- Ball ---------- */
  const BLUE = '#3C7DC4';

  sprite('ball', 'Ball', [
    ['round',
      circle(48, 48, 38, BLUE) +
      path('M11 40Q48 56 85 40Q88 50 85 58Q48 76 11 58Q8 50 11 40Z', CREAM) +
      circle(48, 48, 38, 'none') +
      stroke('M22 32q6-11 18-15', 5, '#A9D0F5')],
    ['squashed',
      oval(48, 48, 44, 28, BLUE) +
      path('M5 42Q48 55 91 42Q93 49 91 55Q48 71 5 55Q3 49 5 42Z', CREAM) +
      oval(48, 48, 44, 28, 'none') +
      stroke('M17 37q8-8 23-11', 5, '#A9D0F5')]
  ]);

  /* ---------- Paddle: a flat wooden bar, 90 x 18 ---------- */
  function bar(wood, edge, grain) {
    return box(3, 39, 90, 18, 8, wood) +
      path('M5 50H91q-1 5.500-7 5.500H12q-6 0-7-5.500Z', edge, NONE) +
      stroke('M16 45q12-3 24 0t22 0M54 49q10 2 22-1', 2, grain) +
      box(3, 39, 90, 18, 8, 'none');
  }

  sprite('paddle', 'Paddle', [
    ['plain', bar('#D19A5B', '#A9713A', '#8A5A2B')],
    ['hit',
      bar('#FFD98A', '#E9A93F', '#B9781F') +
      stroke('M48 30V18M30 31L22 21M66 31L74 21M48 66V74M30 65l-6 7M66 65l6 7', 7) +
      stroke('M48 30V18M30 31L22 21M66 31L74 21M48 66V74M30 65l-6 7M66 65l6 7', 3, '#FFD34D')]
  ]);
})(globalThis.Clackety = globalThis.Clackety || {});
