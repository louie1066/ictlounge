# Layout map: old teaching site to Fixwise body

Status: draft from the old upload. Decisions so far are in the project memory file.

## Decisions
- One Fixwise page per old lesson ("part" pages), grouped by unit in the menu.
- Videos and iframes become "Watch a video" links (no embeds). Fixwise pattern.
- Remove Facebook and Twitter share buttons and Amazon affiliate boxes.
- Keep the old images for now. Plan to redraw our own and publish under our own licence later.
- Fixwise sizes apply (1100px box, 16px / 24px padding). Old CSS is reference only.
- Colours stay Fixwise for now.

## Old page types (141 pages)
| Type | Count | Fixwise mapping |
|---|---|---|
| Lesson "part" pages | 41 | one guide page each, body template `lesson` |
| Unit gallery | 10 | body template `gallery` (image grid) |
| Assessment info | 4 | `lesson` (text + links) |
| Objectives | 8 | `lesson` (short list) |
| Topic / unit index pages | about 78 | category or unit page (`category` template) |

## Body parts from the old lesson screenshots
| Old | Fixwise body |
|---|---|
| Left topic menu (unit topics) | unit menu in the body, collapses on phone |
| Breadcrumb | breadcrumb line above title |
| Title, intro, author and date line | title, summary, updated date |
| Key words box | "Key words" box (new body component) |
| Section heading with text and side image | section with image beside text; stacks on phone |
| Right column: quick links | dropped on phone; sidebar only at 1024px and up, if needed |

## Content blocks to port
- Text sections and bullet lists: as HTML in the body.
- Tables (32 pages): keep as HTML tables, make them scroll on phone.
- Image pop-ups (27 pages): plain images, no pop-up.
- Accordions and tabs (32 pages): use plain sections (no JavaScript).
- Flash (.swf, 1 file): not ported.

## Known gaps in the upload
- Video files in `files/` not uploaded (about 8 videos).
- `hacker.jpg` referenced 12 times but not uploaded.
- Dead side-menu links to old `.asp` pages on every page: not ported.
- 110 images not used by any page: review before deciding.
