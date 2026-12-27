/* Built-in backdrops, 640 x 400. Quiet colours so that sprites stand out. */
(function (C) {
  'use strict';

  function rect(x, y, w, h, fill, extra) {
    return '<rect x="' + x + '" y="' + y + '" width="' + w + '" height="' + h + '" fill="' + fill + '"' + (extra || '') + '/>';
  }
  function circle(x, y, r, fill, extra) {
    return '<circle cx="' + x + '" cy="' + y + '" r="' + r + '" fill="' + fill + '"' + (extra || '') + '/>';
  }
  function path(d, fill, extra) {
    return '<path d="' + d + '" fill="' + fill + '"' + (extra || '') + '/>';
  }
  function line(d, colour, width) {
    return '<path d="' + d + '" fill="none" stroke="' + colour + '" stroke-width="' + width +
      '" stroke-linecap="round" stroke-linejoin="round"/>';
  }
  function backdrop(id, name, body) {
    C.Assets.addBackdrop({
      id: id,
      name: name,
      svg: '<svg xmlns="http://www.w3.org/2000/svg" width="640" height="400" viewBox="0 0 640 400">' + body + '</svg>'
    });
  }

  /* ---------- Plain paper ---------- */
  backdrop('plain', 'Plain paper', rect(0, 0, 640, 400, '#FFFDF8'));

  /* ---------- Number grid ---------- */
  /* Figures are drawn as lines so that no font is needed. Each is 4 wide, 7 tall. */
  const FIGURES = {
    '0': 'M0 0H4V7H0Z', '1': 'M1 1L3 0V7', '2': 'M0 0H4V3.500H0V7H4', '3': 'M0 0H4V7H0M1 3.500H4',
    '5': 'M4 0H0V3.500H4V7H0', '-': 'M0 3.500H3'
  };
  function number(value, x, y, anchor) {
    const text = String(value);
    const width = text.length * 6 - 2;
    const left = x - (anchor === 'end' ? width : anchor === 'middle' ? width / 2 : 0);
    let out = '';
    for (let i = 0; i < text.length; i++) {
      out += '<path transform="translate(' + (left + i * 6) + ' ' + y + ')" d="' + FIGURES[text[i]] + '"/>';
    }
    return out;
  }
  let fine = '';
  let labels = '';
  for (let v = -300; v <= 300; v += 50) {
    fine += 'M' + (320 + v) + ' 0V400';
    if (v !== 0) labels += number(v, 320 + v, 205, 'middle');
  }
  for (let v = -150; v <= 150; v += 50) {
    fine += 'M0 ' + (200 - v) + 'H640';
    if (v !== 0) labels += number(v, 315, 200 - v - 3.5, 'end');
  }
  labels += number(0, 315, 205, 'end');
  backdrop('grid', 'Number grid',
    rect(0, 0, 640, 400, '#FFFDF8') +
    line(fine, '#C9D6E3', 1) +
    line('M320 0V400M0 200H640', '#6C7F95', 2) +
    '<g fill="none" stroke="#4F6075" stroke-width="1.200" stroke-linecap="round" stroke-linejoin="round">' + labels + '</g>');

  /* ---------- Desk ---------- */
  backdrop('desk', 'Desk',
    rect(0, 0, 640, 400, '#E9E2D2') +
    /* window */
    rect(236, 40, 168, 126, '#D5E5EA', ' stroke="#C4B79F" stroke-width="8"') +
    line('M320 40V166M236 103H404', '#C4B79F', 5) +
    /* shelf */
    rect(458, 96, 160, 9, '#C4A882') +
    rect(474, 52, 16, 44, '#A9BFB4') + rect(492, 60, 13, 36, '#D3AE9C') + rect(507, 48, 18, 48, '#B5B5CC') +
    path('M532 96L551 55L564 61L545 96Z', '#D8C58E') +
    /* desk top */
    rect(0, 300, 640, 100, '#C9A57A') + rect(0, 300, 640, 9, '#B28D61') +
    line('M20 338q90-10 180 0t200-2M300 374q100 8 190-4t140 2M40 382q60-6 130 0', '#B89266', 3) +
    /* lamp */
    path('M40 300q0-16 30-16t30 16Z', '#7F9B98') +
    line('M70 286L44 214L92 164', '#7F9B98', 9) +
    circle(44, 214, 8, '#66817E') +
    path('M76 148q28-20 52 6l8 28l-62-6Z', '#8FACA8') +
    path('M75 178L135 184L190 300H64Z', '#FFF3C4', ' opacity="0.350"') +
    /* mug and paper */
    rect(556, 252, 42, 50, '#C98F7E', ' rx="7"') + line('M598 264q18 0 14 14t-16 12', '#C98F7E', 7) +
    line('M568 242q-8-10 0-18M584 242q-8-10 0-18', '#CFC6B4', 3) +
    path('M392 316L488 310L500 364L400 372Z', '#F6F0E2') +
    line('M412 330l60-4M414 342l66-4M417 354l44-3', '#C9C0AC', 3));

  /* ---------- Meadow ---------- */
  function cloud(x, y, s) {
    return '<g transform="translate(' + x + ' ' + y + ') scale(' + s + ')">' +
      path('M0 30q-2-18 18-18q6-18 28-13q18-3 22 15q22-2 20 16Z', '#FFFFFF') + '</g>';
  }
  function flower(x, y, colour) {
    return circle(x - 5, y, 4, colour) + circle(x + 5, y, 4, colour) + circle(x, y - 5, 4, colour) +
      circle(x, y + 5, 4, colour) + circle(x, y, 3, '#E5C15C');
  }
  function tuft(x, y) {
    return line('M' + x + ' ' + y + 'l-6-12M' + x + ' ' + y + 'v-15M' + x + ' ' + y + 'l7-11', '#8DB274', 3);
  }
  backdrop('meadow', 'Meadow',
    rect(0, 0, 640, 400, '#D6ECF3') +
    circle(556, 66, 30, '#FBE9AE') +
    cloud(70, 44, 1.2) + cloud(330, 78, 0.8) +
    path('M0 252Q110 186 240 236Q330 268 420 232Q540 186 640 240V400H0Z', '#C3DDB0') +
    path('M0 296Q150 250 320 292Q470 328 640 276V400H0Z', '#AFCF95') +
    rect(84, 236, 12, 40, '#B39A78') + circle(90, 222, 32, '#9DC187') + circle(68, 238, 20, '#9DC187') +
    circle(112, 238, 20, '#9DC187') +
    tuft(40, 368) + tuft(190, 340) + tuft(300, 384) + tuft(452, 352) + tuft(600, 372) +
    flower(110, 344, '#FFFFFF') + flower(236, 372, '#EFC3CF') + flower(392, 340, '#FFFFFF') +
    flower(524, 380, '#D9CBEA') + flower(570, 326, '#EFC3CF'));

  /* ---------- Night sky ---------- */
  let stars = '';
  [[34, 40, 2], [92, 112, 1.4], [150, 34, 1.6], [196, 158, 1.2], [244, 78, 2.2], [300, 26, 1.3],
    [352, 130, 1.5], [398, 54, 1.8], [452, 172, 1.2], [552, 148, 2], [606, 46, 1.5], [620, 220, 1.3],
    [62, 214, 1.3], [128, 252, 1.8], [330, 230, 1.2], [506, 250, 1.6], [270, 184, 1], [584, 276, 1],
    [28, 160, 1], [420, 108, 1], [170, 92, 1], [478, 28, 1.1]].forEach(function (s) {
    stars += circle(s[0], s[1], s[2], '#DCE3F5');
  });
  function twinkle(x, y, r) {
    return path('M' + x + ' ' + (y - r) + 'q1.500 ' + (r - 1.5) + ' ' + r + ' ' + r + 'q-' + (r - 1.5) + ' 1.500-' + r + ' ' + r +
      'q-1.500-' + (r - 1.5) + '-' + r + '-' + r + 'q' + (r - 1.5) + '-1.500 ' + r + '-' + r + 'Z', '#F4EBC2');
  }
  backdrop('night', 'Night sky',
    rect(0, 0, 640, 400, '#2D3A61') +
    path('M0 210Q200 170 400 220T640 200V400H0Z', '#35456F') +
    stars + twinkle(118, 66, 8) + twinkle(372, 190, 6) + twinkle(590, 102, 7) +
    circle(522, 78, 34, '#F3EBCB') + circle(510, 68, 7, '#E2D8B4') + circle(534, 90, 9, '#E2D8B4') +
    circle(536, 64, 4, '#E2D8B4') +
    path('M0 334Q120 282 260 326Q360 356 470 318Q560 290 640 322V400H0Z', '#223052') +
    path('M0 372Q170 340 330 372T640 362V400H0Z', '#1C2845'));

  /* ---------- Sea bed ---------- */
  function weed(x, height, colour) {
    const y = 372;
    return line('M' + x + ' ' + y + 'q-16-' + (height / 4) + ' 0-' + (height / 2) + 't0-' + (height / 2), colour, 9);
  }
  function bubble(x, y, r) {
    return circle(x, y, r, 'none', ' stroke="#E6F6F8" stroke-width="2.500"');
  }
  backdrop('seabed', 'Sea bed',
    rect(0, 0, 640, 400, '#A9D6DD') +
    rect(0, 130, 640, 270, '#99CBD6') + rect(0, 240, 640, 160, '#8ABFCD') +
    path('M80 0L150 0L90 250L20 250ZM260 0L300 0L280 220L220 220ZM460 0L540 0L520 260L430 260Z', '#FFFFFF', ' opacity="0.160"') +
    path('M0 330Q50 278 110 322Q150 300 190 340H0Z', '#7FAAB5') +
    path('M430 346Q470 286 530 318Q580 262 640 306V346Z', '#7FAAB5') +
    weed(46, 118, '#6FA58C') + weed(72, 78, '#85B79A') + weed(566, 130, '#6FA58C') + weed(598, 86, '#85B79A') +
    path('M0 352Q110 320 250 348Q390 378 520 342Q590 326 640 340V400H0Z', '#E4D3A8') +
    path('M350 358q10-24 26-2q14-30 26 0Z', '#D3A79B') +
    path('M132 368q4-18 22-18t22 18Z', '#A9A7A0') + path('M168 372q4-12 15-12t15 12Z', '#BDBAB0') +
    circle(62, 382, 4, '#CDB985') + circle(286, 374, 3, '#CDB985') + circle(470, 384, 5, '#CDB985') +
    bubble(112, 196, 8) + bubble(126, 166, 5) + bubble(116, 140, 3) + bubble(512, 142, 7) + bubble(500, 112, 4));

  /* ---------- City roofs ---------- */
  function windows(x, y, cols, rows, lit) {
    let out = '';
    for (let c = 0; c < cols; c++) {
      for (let r = 0; r < rows; r++) {
        out += rect(x + c * 24, y + r * 26, 11, 14, (c * 3 + r * 5) % 4 === 0 ? '#F3E4B8' : lit);
      }
    }
    return out;
  }
  backdrop('city', 'City roofs',
    rect(0, 0, 640, 400, '#E3DCEA') +
    rect(0, 150, 640, 250, '#EBDDE2') + rect(0, 230, 640, 170, '#F2E2D8') +
    circle(118, 92, 28, '#FBEBC4') +
    /* far buildings */
    path('M0 290V232H46V206H92V250H150V190H200V262H262V218H318V244H372V180H384V166H390V180H414V256H478V212H540V236H584V198H640V290Z', '#D5CEDE') +
    /* near roofs */
    path('M0 310L60 270L120 310V400H0Z', '#CDB8B7') + path('M-4 312L60 268L124 312', 'none', ' stroke="#B39DA0" stroke-width="7"') +
    rect(28, 262, 16, 32, '#B39DA0') +
    rect(120, 300, 130, 100, '#C0BBCC') + rect(114, 292, 142, 12, '#ABA6BA') +
    rect(196, 262, 34, 30, '#ABA6BA') + path('M192 262l21-16l21 16Z', '#9C97AE') +
    path('M250 330L330 284L410 330V400H250Z', '#D3BFB1') + path('M246 332L330 282L414 332', 'none', ' stroke="#BBA498" stroke-width="7"') +
    rect(366, 280, 18, 30, '#BBA498') +
    rect(410, 312, 120, 88, '#BAC3CE') + rect(404, 304, 132, 12, '#9DA9B6') +
    line('M452 304V258M438 268H466M442 280H462', '#9DA9B6', 3) +
    path('M530 322L585 286L644 322V400H530Z', '#CDB8B7') + path('M526 324L585 284L648 324', 'none', ' stroke="#B39DA0" stroke-width="7"') +
    windows(22, 330, 4, 2, '#E0D5D9') + windows(138, 320, 5, 3, '#CFCBDA') + windows(276, 346, 5, 2, '#E3D2C6') +
    windows(424, 332, 4, 2, '#CDD5DE') + windows(548, 342, 4, 2, '#E0D5D9'));
})(globalThis.Clackety = globalThis.Clackety || {});
