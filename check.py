#!/usr/bin/env python3
"""Fixwise content checker. Run before every build:  python3 check.py

Reads guides.csv (drafts included) and reports problems the build would not catch:
  ERROR   something is broken (missing file, wrong slot count, bad SVG, tool icon file missing)
  WARNING worth a look (tool with no icon, very long step, risky category with no safety note, short alt text)
Exit code is 1 if there are any errors, so it can also run in an automatic check.
Use:  python3 check.py --drafts-only   to look at unpublished guides only.
"""
import re
import sys
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
import generate as G  # noqa: E402
IMAGES = ROOT / "images"
RISKY = {"cars", "sports", "home-repairs", "bikes", "furniture"}   # categories where a safety note is expected
LONG_STEP = 230        # characters; longer steps are hard to follow on a phone
MIN_ALT = 25           # characters; shorter alt text rarely describes a diagram


def svg_problem(name):
    path = IMAGES / name
    if not path.exists():
        return "file not found"
    if path.suffix != ".svg":
        return None
    try:
        ET.parse(path)
    except ET.ParseError as exc:
        return f"not valid SVG ({exc})"
    return None


def main():
    drafts_only = "--drafts-only" in sys.argv
    guides, errors = G.read_guides(include_drafts=True)
    errors = list(errors)        # the generator's own checks come first
    warnings = []
    try:                         # blog articles: the loader stops with a message on any rule break
        blog_posts = G.load_blog()
        warnings += G.blog_picture_warnings(blog_posts)
    except SystemExit as e:
        errors.append(f"blog: {e}")
    # "At a glance" facts must be a bulleted list with bold labels (Mark's rule, 9 Dec 2026), not a definition list.
    for post in sorted((ROOT / "content" / "blog").rglob("*.html")):
        text = post.read_text(encoding="utf-8")
        if re.search(r'<dl[^>]*class="[^"]*blog-facts', text):
            errors.append(f"{post.relative_to(ROOT)}: 'at a glance' facts must be a bulleted list (<ul class=\"blog-facts\">), not a definition list")
    for folder in ("python-course", "python-course-2", "html-course", "css-course", "html-course-2", "markdown-course", "js-course", "php-course", "php-course-2", "cmd-course", "windows-course", "computer-course", "computer-course-2", "ai-course", "logo-course", "logo-course-2", "excel-course", "excel-igcse", "excel-advanced", "excel-expert", "word-course", "word-igcse", "word-advanced", "word-expert", "powerpoint-course", "powerpoint-igcse", "powerpoint-advanced", "powerpoint-expert", "access-course", "basic-course", "logic-course", "logic-course-2", "flowchart-course", "flowchart-course-2", "cad-course", "clackety-course", "clackety-course-2", "clackety-course-3", "data-course", "data-course-2"):   # Python Courses 1 and 2, HTML Course 1, Logo Courses 1 and 2 and Excel Basic: every step and check must be one the course script understands
        try:
            G.load_pycourse(folder)
        except SystemExit as e:
            errors.append(f"{folder}: {e}")
    for folder in ("blocks-course", "blocks-course-2", "blocks-course-3", "blocks-course-4"):   # the four Tobbo courses: every solution works, no starter does
        try:
            G.load_blocks_course(folder)
        except SystemExit as e:
            errors.append(f"{folder}: {e}")
    used_images = set()
    status = Counter()

    for g in guides:
        gid = g["id"]
        published = g.get("status", "").lower() == "published"
        if drafts_only and published:
            continue
        status["published" if published else "draft"] += 1
        steps = G.split_list(g.get("steps"))

        # Images: main image, step images, alt text.
        for name in [g.get("image", "")] + [f for slot in G.split_slots(g.get("step_images")) for f in G.slot_files(slot)]:
            if name:
                used_images.add(name)
                problem = svg_problem(name)
                if problem:
                    errors.append(f"{gid}: images/{name}: {problem}")
        alts = [g.get("image_alt", "")] + [a for slot in G.split_slots(g.get("step_image_alts")) for a in G.slot_alts(slot)]
        for alt in alts:
            if alt and len(alt) < MIN_ALT:
                warnings.append(f"{gid}: very short alt text: '{alt}'")
        step_images = G.split_slots(g.get("step_images"))
        if step_images and not any(step_images):
            warnings.append(f"{gid}: step_images is set but every slot is empty")

        # Tools: every tool should have an icon, and the icon file must exist.
        for tool in G.split_list(g.get("tools")):
            icon = G.tool_icon(tool)
            if not icon:
                if tool.lower().strip() not in G.NO_TOOLS:
                    warnings.append(f"{gid}: tool has no icon: '{tool}'")
            elif not (IMAGES / "tools" / f"{icon}.svg").exists():
                errors.append(f"{gid}: tool '{tool}' uses icon '{icon}' but images/tools/{icon}.svg does not exist")

        # Steps: a very long step is hard to follow.
        for number, step in enumerate(steps, start=1):
            if len(step) > LONG_STEP:
                warnings.append(f"{gid}: step {number} is {len(step)} characters; consider splitting it")
        if len(steps) < 3:
            warnings.append(f"{gid}: only {len(steps)} steps")

        # Safety.
        if g["category"] in RISKY and not g.get("safety"):
            warnings.append(f"{gid}: category '{g['category']}' normally needs a safety note, and this guide has none")
        if published and g["category"] in RISKY and not g.get("safety_checked"):
            warnings.append(f"{gid}: published in a risky category with no safety_checked")

    # Pictures nobody uses (safe to delete, or a guide forgot to point at them).
    on_disk = {p.name for p in IMAGES.glob("*.svg")}
    unused = sorted(on_disk - used_images)
    if unused and not drafts_only:
        warnings.append(f"{len(unused)} SVG files in images/ are not used by any guide (first few: {', '.join(unused[:5])})")

    print(f"Checked {sum(status.values())} guides ({status['published']} published, {status['draft']} draft).")
    for item in errors:
        print(f"ERROR: {item}")
    # Warnings are grouped by kind, and only the first few of each kind are shown unless --all is given.
    kinds = {}
    for item in warnings:
        key = ("long step" if "consider splitting" in item else "tool has no icon" if "no icon" in item
               else "short alt text" if "short alt" in item else "other")
        kinds.setdefault(key, []).append(item)
    limit = None if "--all" in sys.argv else 6
    for key, items in kinds.items():
        print(f"\n-- {key}: {len(items)} --")
        for item in items[:limit]:
            print(f"WARNING: {item}")
        if limit and len(items) > limit:
            print(f"   ... {len(items) - limit} more (run with --all to see them)")
    print(f"{len(errors)} errors, {len(warnings)} warnings.")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
