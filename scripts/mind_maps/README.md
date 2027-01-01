# IGCSE ICT mind maps: how to edit them

`python3 scripts/mind_maps/build.py OUT_FOLDER [units]` builds the old table-style PDFs from `unit-NN.txt`, and checks them:
no overlaps, nothing cut off, and every lesson item in `unit-NN.items.txt` is really on the map.

## unit-NN.txt

    unit: 4
    title: Networks and the effects of using them
    size: A3                          (or A4)
    === page                          starts a page; each page has its own centre oval
    # 4.1a Network types | blue       a branch: label, then colour (blue green purple orange crimson slate teal olive brown plum navy)
    ## Card title                     a full-width card;  "## < Title" and "## > Title" are half-width cards, left and right
    plain line, **bold**, //italic//, [+] = added from the syllabus
    - bullet          -- sub-bullet
    | Head | Head                     table: first row is the heading row, first column is tinted ("|= Head | Head" = no tinted column; also starts a second heading row inside a table)
    | {mouse}**Mouse** | one ;; two   {name} = icon from art.json;  " ;; " splits a cell into bullets; "Name ::: one ;; two" = plain first line, then bullets
    !how-work                         a diagram from art.json (several names = side by side)

Each page needs at least 3 and at most about 6 branches. The program arranges them in reading order: left column, one above the oval,
one below it, right column. `=== page 1 / 1 ^ 1 / 2` fixes that (left / above ^ below / right).

## unit-NN.items.txt

    lesson item :: words on the map + more words on the map

## Standard branching maps (all units, published)

These are the maps on the site. `build.py` and `unit-NN.txt` are the old table style, no longer published.

`python3 scripts/mind_maps/branch.py OUT [units]` builds `branch-NN.txt` on A3: centre, curved branches, no tables.
`# heading | colour | R or L` starts a main branch on the right or left; `-`, `--` go deeper; `{name}` = icon; `=== page` starts another page.
The text is made as large as fits (8 pt at least); `problems` must be 0. Lesson items it lists as missing need a check by eye.
`python3 scripts/mind_maps/install.py OUT` then puts all 10 on the site (run `generate.py` and `check.py` after).
