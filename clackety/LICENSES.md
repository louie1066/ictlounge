# Licences

## Clackety's own code

Licence: not chosen yet.

## Third-party code in vendor/

The files in `vendor/` are unmodified copies of the released packages. They are byte-for-byte the same as the files in the npm packages blockly 13.5.1, @blockly/field-colour 13.5.1 and lz-string 1.5.0.

| Part | Version | Licence | Who made it | Licence text |
|---|---|---|---|---|
| Blockly (`vendor/blockly/`) | 13.5.1 | Apache License 2.0 | The Blockly team. The package lists Neil Fraser as author. The LICENSE file names no copyright holder. | `vendor/blockly/LICENSE` |
| @blockly/field-colour (`vendor/field-colour/`) | 13.5.1 | Apache License 2.0 | The Blockly team | `vendor/field-colour/LICENSE` |
| lz-string (`vendor/lz-string/`) | 1.5.0 | MIT License | Copyright (c) 2013 pieroxy | `vendor/lz-string/LICENSE` |

Keep `vendor/blockly/LICENSE` and `vendor/field-colour/LICENSE` in their folders when you copy or host the site.

## Original work

These parts were made for Clackety and are not copied from another product:

- the art: the sprites and backdrops, drawn by hand as SVG in `assets/`, and the icons in `js/ui/icons.js`;
- the sounds: made in code from layer recipes in `assets/sounds.js`, with no sound files;
- the block names, labels and tips, and the Python text for each block;
- the challenges, bug hunts and examples in `content/`.
