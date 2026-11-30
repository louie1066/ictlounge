# Fixwise

Free, step-by-step how-to guides for everyday jobs. The site is built as static HTML from a single CSV file and is licensed under Creative Commons Attribution-ShareAlike 4.0 (CC BY-SA 4.0).

## Files
- `guides.csv` is the only place guides are written. One row per guide.
- `pages/` holds the text of the About, Contact, Privacy, Terms and Licence pages.
- `templates/layout.html` is the shared page layout (header, footer, search, placeholders).
- `generate.py` reads the CSV and writes the whole site to `build/`.
- `css/`, `js/` and `images/` are copied into `build/` if they exist here.

## Run
    python3 generate.py

To check drafts before publishing, build a preview that includes them:
    python3 generate.py --preview

The preview goes into `build-preview/`, which is never the live site. Add `build/` and `build-preview/` to `.gitignore`, so generated files are not committed.

## Publishing rules
- Only rows with `status` = `published` are built. Use `draft` while writing.
- Guides in a category listed in `SAFETY_CATEGORIES` must have a `safety` warning and a `safety_checked` entry (who checked it, against which standard, and when). The build stops if either is missing. The site currently has no such categories, since electrics has been removed.
- Images must be listed in `image_alt` and must exist in `images/`.
- Steps and tools are separated by `|`. Do not use `|` inside any text.

## Step diagrams
- `image` and `image_alt` give one main diagram at the top of the guide.
- `step_images` and `step_image_alts` put a diagram under individual steps. Each cell has one slot per step, separated by `|`, in the same order as `steps`. Leave a slot empty for a step with no diagram. A step can have two or more diagrams: separate the file names in its `step_images` slot with `;` and the alt texts in its `step_image_alts` slot with `;;`, in the same order (for example `a.svg;b.svg` and `Alt for a;;Alt for b`).
  Example for a 5-step guide with diagrams on steps 2 and 4: `|guide-step2.svg||guide-step4.svg|` and, in `step_image_alts`, `|Alt text for step 2||Alt text for step 4|`.
- `video_url` and `video_title` (optional) add a "Watch a video" link at the bottom of the guide. `video_url` must be `https://www.youtube.com/watch?v=VIDEO_ID`; `video_title` is the link text and is required when a URL is given. It is a plain link that opens YouTube in a new tab, not an embedded player, so the site loads nothing from YouTube and stays cookie-free. Leave both empty for no video. The videos are by other people: check one still plays and still matches the steps before you publish.
- Every diagram file must exist in `images/` and every diagram needs alt text. The build stops with a list of problems if the slot count is wrong, a file is missing or alt text is empty.
- Name step diagrams `<guide-id>-step<number>.svg`.

## Recipes and photos
A guide with `ingredients` is a recipe. It gets an Ingredients list, a "Serves" line and schema.org `Recipe` markup instead of `HowTo`.
- `servings` (required for a recipe) is free text, such as `4` or `2 (2 eggs each)`.
- `ingredients` are separated by `|`, one per item. Give metric and cups or spoons, for example `300 g (1 1/2 cups) rice`.
- `photo`, `photo_alt` and `photo_credit` (all optional, but all three needed together) add a photo of the finished dish at the top of the page. The build stops if the alt text or credit is missing, or if the file is not at `images/photos/<name>.webp`.
- `photo_credit` is shown under the photo. Use `Own photo`, or the photographer and licence, for example `Jane Doe, CC BY 4.0, via Wikimedia Commons`. Only use photos you took, or whose licence you have checked and recorded here.
- Prepare each photo with `python3 scripts/prepare_photo.py <input file> <name>`. It crops to 3:2, resizes to 1200 x 800, strips camera data and saves `images/photos/<name>.webp`. It needs Pillow (`pip install pillow`).
- Google only shows a recipe result when the page has a photo, so a recipe without one still works but will not get a recipe result.

## Adding a category
Add one line to `CATEGORIES` in `generate.py`, then use that key in the CSV `category` column. Also add the key to one of the groups in `GROUPS` (the header menu is built from the groups). The build stops if a category is missing from `GROUPS` or listed twice.

## Before launch
- Set `SITE_URL` in `generate.py` to your real domain.
- Set `CONTACT_EMAIL` in `generate.py` to your own address.
- If you turn on AdSense, update the privacy page in `pages/privacy.html`, since it currently says the site uses no advertising cookies.
- Check that `css/`, `js/` and `images/` are present, or the pages will be unstyled.

## Licence
The guides, text and diagrams are licensed under CC BY-SA 4.0. See the Licence page on the site for details.
