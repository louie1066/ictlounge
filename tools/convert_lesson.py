#!/usr/bin/env python3
"""Convert one old teaching-site lesson page into a Fixwise lesson body fragment.

Usage (run from the Fixwise folder):
    python3 tools/convert_lesson.py <old-site-root> <lesson-id> <path/to/index.html, relative to old-site-root>

Writes:
    content/lessons/body/<lesson-id>.html   the cleaned body (sections, images, lists, tables)
    content/lessons/images/<file>           every image the body uses, copied from the old site
and prints the title, lead, key words and date to copy into content/lessons/lessons.json.

Old share buttons, quick-link and advert columns, pop-up wrappers, scripts and the old
navigation are removed. Videos are replaced by a TODO note, since the video link is needed.
"""
import re
import shutil
import sys
from pathlib import Path

from bs4 import BeautifulSoup, Tag

ROOT = Path(__file__).resolve().parent.parent
LESSON_DIR = ROOT / "content" / "lessons"
SOCIAL_HOSTS = ("facebook.com", "twitter.com", "google.com", "plus.google", "amazon.", "kahoot.it")
REMOVE_CLASSES = ("w3-social-links", "w3-link-map", "w3-modal", "g-plusone", "fb-like", "fb-share-button")
REMOVE_TAGS = ("script", "style", "button", "form", "iframe", "hr", "noscript")


def body_region(raw):
    m = re.search(r'InstanceBeginEditable name="Body Content"(.*?)InstanceEndEditable', raw, re.S)
    if not m:
        sys.exit("No Body Content region found")
    return m.group(1)


def text_of(tag):
    return re.sub(r"\s+", " ", tag.get_text(" ", strip=True)).strip() if tag else ""


def convert(old_root, lesson_id, rel_path):
    src = old_root / rel_path
    raw = src.read_text(encoding="utf-8", errors="replace")
    soup = BeautifulSoup(body_region(raw), "lxml")

    # Keep only the left (main) column; the right column holds quick links and adverts.
    main = soup.find("div", class_="w3-threequarter") or soup
    meta = {"title": "", "lead": "", "keywords": "", "updated": ""}

    h1 = main.find("h1")
    if h1:
        meta["title"] = text_of(h1)
        lead = h1.find_next("p")
        if lead and lead.find_parent(class_="w3-panel-green") is None:
            meta["lead"] = text_of(lead)
            lead.decompose()  # shown as the page summary, so not repeated in the body

    author = main.find(class_="w3-author")
    if author:
        m = re.search(r"Last updated:\s*(.+)$", text_of(author))
        if m:
            meta["updated"] = m.group(1).strip().rstrip(".")
        author.decompose()

    green = main.find(class_="w3-panel-green")
    if green:
        meta["keywords"] = re.sub(r"^Key Words:\s*", "", text_of(green.find("p")))
        green.decompose()

    for node in main.find_all(True, class_=lambda c: c and any(k in c for k in REMOVE_CLASSES)):
        node.decompose()
    for name in REMOVE_TAGS:
        for node in main.find_all(name):
            node.decompose()
    for node in main.find_all("a", href=True):
        href = node["href"]
        if any(h in href for h in SOCIAL_HOSTS):
            node.decompose()
    for node in main.find_all("video"):
        node.replace_with(BeautifulSoup(
            '<p class="todo">TODO: video "%s" needs a YouTube link before it can be added.</p>'
            % (node.find("source")["src"].rsplit("/", 1)[-1] if node.find("source") else "video"),
            "lxml").body.p)

    # Headings: the page title is shown by the template, so other h1s become h2.
    if h1:
        h1.decompose()
    for node in main.find_all("h1"):
        node.name = "h2"
    for node in main.find_all(["h4", "h5", "h6"]):
        node.name = "h3"
    for node in main.find_all("font"):
        node.unwrap()
    for node in main.find_all("br"):
        node.decompose()  # line breaks are spacing from the old layout; paragraphs do the job
    for node in main.find_all(["h2", "h3"]):
        for strong in node.find_all(["b", "strong"]):
            strong.unwrap()  # headings are already bold
    for node in main.find_all("b"):
        node.name = "strong"
    for node in main.find_all("i"):
        if "fa" in (node.get("class") or []):
            node.decompose()
        else:
            node.name = "em"

    # Panels (quote, notes) become callouts.
    for node in main.find_all(class_=lambda c: c and c.startswith("w3-panel")):
        colour = next((k[len("w3-panel-"):] for k in node.get("class", []) if k.startswith("w3-panel-")), "blue")
        node.name = "aside"
        node["class"] = ["callout", f"callout-{colour}"]

    for node in main.find_all(True):
        if node.name in ("div", "span", "center", "section", "p") and not node.get_text(strip=True) \
                and not node.find("img") and not node.find("table"):
            node.decompose()
    for node in main.find_all(["div", "span", "center", "section"]):
        node.unwrap()

    # Images with a caption heading directly after them become figures.
    for img in main.find_all("img"):
        caption = img.find_next_sibling()
        figure = soup.new_tag("figure")
        figure["class"] = ["lesson-figure"]
        img.insert_before(figure)
        figure.append(img.extract())
        if caption and caption.name in ("h3", "h5", "h6"):
            figcap = soup.new_tag("figcaption")
            figcap.string = text_of(caption).replace("(click to zoom)", "").strip()
            figure.append(figcap)
            caption.decompose()


    # Links: keep external ones only; old-site links are dead outside the upload.
    for node in main.find_all("a"):
        href = node.get("href", "")
        if href.startswith("http") and not any(h in href for h in SOCIAL_HOSTS):
            node.attrs = {"href": href, "rel": "noopener"}
        else:
            node.unwrap()

    # Tables scroll on phones.
    for table in main.find_all("table"):
        table.attrs = {"class": ["lesson-table"]}
        wrapper = soup.new_tag("div")
        wrapper["class"] = ["table-wrap"]
        table.insert_before(wrapper)
        wrapper.append(table.extract())

    # Images: copy from the old site, point at the new folder, keep alt text.
    images_out = LESSON_DIR / "images"
    missing = []
    for img in main.find_all("img"):
        name = img.get("src", "").rsplit("/", 1)[-1]
        found = (src.parent / img.get("src", "")).resolve()
        if not found.exists():
            missing.append(img.get("src", ""))
            img.decompose()
            continue
        shutil.copy2(found, images_out / name)
        alt = img.get("alt", "").strip()
        img.attrs = {"src": "{{root}}images/lessons/" + name, "alt": alt, "loading": "lazy"}
    for img in main.find_all("img"):
        if not img.get("alt"):
            img["alt"] = "TODO: describe this image"

    # Remaining attributes go; keep table spans only.
    for node in main.find_all(True):
        if node.name in ("td", "th"):
            node.attrs = {k: v for k, v in node.attrs.items() if k in ("colspan", "rowspan")}
        elif node.name == "figure":
            node.attrs = {"class": ["lesson-figure"]}
        elif node.name == "aside":
            node.attrs = {"class": node.get("class", [])}
        elif node.name not in ("img", "a", "table"):
            node.attrs = {}
    body_lines = []
    for child in main.children:
        if isinstance(child, Tag):
            html = str(child).strip()
            if html:
                body_lines.append(html)
    out = LESSON_DIR / "body" / f"{lesson_id}.html"
    out.write_text("\n".join(body_lines) + "\n", encoding="utf-8")

    sections = [text_of(h) for h in main.find_all("h2")]
    todos = len(re.findall(r'class="todo"', out.read_text(encoding="utf-8")))
    print(f"lesson: {lesson_id}")
    print(f"  title:    {meta['title']}")
    print(f"  lead:     {meta['lead']}")
    print(f"  keywords: {meta['keywords']}")
    print(f"  updated:  {meta['updated']}")
    print(f"  sections: {sections}")
    print(f"  images:   {len(main.find_all('img'))} ({len(missing)} missing: {missing})")
    print(f"  todos:    {todos}")
    print(f"  wrote:    {out.relative_to(ROOT)}")


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    old_root = Path(sys.argv[1]).resolve()
    lesson_id, rel = sys.argv[2], sys.argv[3]
    convert(old_root, lesson_id, rel)
