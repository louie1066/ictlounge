/* 3D Designer: the flat picture shapes (puppy, Santa, shark), drawn for this site. Used by js/cad-shapes.js.
   Each picture is a list of parts: [name, colour, bottom, thickness, outlines]. Bottom and thickness are in mm for a picture that is
   "width" mm wide. An outline is an SVG path (M, L, Q, C, Z with full coordinates, y goes down) or "E cx cy rx ry" for an oval.
   Raised parts start inside the part below them, so the printed picture is one solid piece. */
(function () {
  "use strict";
  const DARK = "#2b2f36", WHITE = "#f1f3f5";
  window.CadArt = {
    puppy: { label: "Puppy", width: 45, parts: [
      ["Head", "#d9a066", 0, 3, ["M50 13C74 13 84 32 82 54C80 78 66 91 50 91C34 91 20 78 18 54C16 32 26 13 50 13Z"]],
      ["Ears", "#8d5524", 0, 4.2, ["M34 15C16 8 2 24 4 48C5 65 14 74 21 67C29 58 25 38 37 24Z", "M66 15C84 8 98 24 96 48C95 65 86 74 79 67C71 58 75 38 63 24Z"]],
      ["Eye patch", "#8d5524", 1, 2.8, ["E 63 45 10.5 12.5"]],
      ["Muzzle", "#f6e3c5", 1, 3.2, ["E 50 69 20 15.5"]],
      ["Eyes", DARK, 1, 4, ["E 37 46 4.8 6", "E 63 46 4.8 6"]],
      ["Tongue", "#d6336c", 1, 4, ["M44 75L56 75C57 84 54 88 50 88C46 88 43 84 44 75Z"]],
      ["Mouth", DARK, 1, 4.4, ["M48.8 64L51.2 64L51.2 71C54 75 59 75 62 71L64 73C60 79 53 79 50 75C47 79 40 79 36 73L38 71C41 75 46 75 48.8 71Z"]],
      ["Nose", DARK, 1, 5, ["M41 57C45 54 55 54 59 57C60 62 54 67 50 67C46 67 40 62 41 57Z"]]] },
    santa: { label: "Santa", width: 45, parts: [
      ["Beard", WHITE, 0, 3, ["M20 42L80 42C88 52 86 62 82 67C84 76 77 82 71 82C69 91 60 93 56 91C54 97 46 97 44 91C40 93 31 91 29 82C23 82 16 76 18 67C14 62 12 52 20 42Z"]],
      ["Hat", "#e03131", 0, 3, ["M20 40C20 18 38 2 58 4C78 6 90 18 91 34L82 36C80 28 77 24 73 22C78 28 80 34 80 40Z"]],
      ["Bobble", WHITE, 0, 4.4, ["E 87 38 8.5 8.5"]],
      ["Face", "#f2c19b", 1, 3, ["M27 44L73 44C75 58 66 70 50 70C34 70 25 58 27 44Z"]],
      ["Hat band", WHITE, 0, 4.6, ["M20 34L80 34C88 34 88 46 80 46L20 46C12 46 12 34 20 34Z"]],
      ["Eyes", DARK, 1, 3.8, ["E 40 53 2.8 3.6", "E 60 53 2.8 3.6"]],
      ["Mouth", "#c92a2a", 1, 3.2, ["M42 71C45 80 55 80 58 71Z"]],
      ["Moustache", WHITE, 1, 4.2, ["M50 63C56 59 65 62 71 68C73 71 76 71 77 69C77 76 68 79 60 76C55 75 52 72 50 70C48 72 45 75 40 76C32 79 23 76 23 69C24 71 27 71 29 68C35 62 44 59 50 63Z"]],
      ["Nose", "#e8895c", 1, 5, ["E 50 60 5.6 4.8"]]] },
    shark: { label: "Shark", width: 60, parts: [
      ["Body", "#5c7c99", 0, 3, ["M3 51C12 39 28 33 43 32C47 21 54 12 63 8C61 18 62 27 67 34C75 37 81 40 86 43C89 33 93 25 99 19C99 31 97 40 94 47C97 54 98 62 98 70C92 65 88 59 85 53C76 61 64 67 51 69C49 79 42 87 33 91C35 83 35 76 33 69C20 67 9 61 3 51Z"]],
      ["Belly", WHITE, 1, 2.8, ["M6.5 54C22 58 52 59 76 55.5C68 61 59 65 49 66.5C41 67.5 35 67 30 66C20 64.5 12 60.5 6.5 54Z"]],
      ["Mouth", DARK, 1, 3.6, ["M10 55C16 57.5 23 58 29 56C27 63 16 63.5 10 55Z"]],
      ["Teeth", WHITE, 1, 4.2, ["M12.2 55.6L16 57L15 60.2Z", "M16.4 57L20.4 57.4L18.8 61Z", "M20.8 57.4L24.8 57L23.2 60.6Z"]],
      ["Eye", DARK, 1, 3.4, ["E 20 46 2.4 2.6"]],
      ["Gills", DARK, 1, 3, ["M33 43C36 47 36 52 33.5 56L35.4 56C38 52 38 47 35.2 43Z", "M38 42.5C41 46.5 41 52 38.5 56L40.4 56C43 52 43 46.5 40.2 42.5Z", "M43 42C46 46 46 52 43.5 56L45.4 56C48 52 48 46 45.2 42Z"]]] }
  };
}());
