REVERT: v163 unit icons (course page cards)

Changed file (backed up in this folder):
  generate.py   unit_icon() drew inline outline SVGs from ICON_PATHS and UNIT_ICONS; it now outputs an <img>
                that points to images/units/<unit slug>.svg

New files in v163 (did not exist in v162, so the revert deletes them):
  images/units/   44 pixel-art SVG icons (43 units + document.svg, the fallback)
  scripts/make_unit_icons.py   draws them (reuses the Icon class and palette from scripts/make_icons.py)

Not changed: css/styles.css, templates, content, check.py.

Restore:
  cp revert-unit-icons/generate.py generate.py
  rm -r images/units
  rm scripts/make_unit_icons.py
  python3 generate.py

Changes in v163:
  1. 43 unit icons, one per unit slug, in the same style as the Fixwise category icons: 16 x 16 pixel grid,
     shape-rendering="crispEdges", teal tile #0f6b6b, flat shaded colours, no outlines.
  2. unit_icon(unit_slug, root="../") now returns
       <img class="unit-icon-svg" src="../images/units/<slug>.svg" alt="" width="40" height="40">
     If images/units/<slug>.svg does not exist it uses images/units/document.svg instead.
  3. ICON_PATHS (40 line drawings) and UNIT_ICONS (slug -> drawing name) were deleted: file names are the slugs,
     so no lookup table is needed. unit_card() is unchanged; <span class="unit-icon"> still wraps the icon.
  4. The class name unit-icon-svg is kept, so the existing CSS (40 x 40, display: block) still applies.

To change an icon later: edit its block in scripts/make_unit_icons.py, run python3 scripts/make_unit_icons.py,
then python3 generate.py.
