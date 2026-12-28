#!/usr/bin/env bash
# Refreshes clackety/ (the Clackety Block Coding app, served at /clackety/) from the app's own project folder.
# Only the files the web page needs are copied: no tests, docs, node_modules or package files.
# Use:  scripts/sync_clackety.sh /path/to/clackety     then  python3 generate.py
# Do not edit files in clackety/ by hand: change them in the app's project and run this again.
set -euo pipefail

src="${1:?usage: scripts/sync_clackety.sh <clackety source folder>}"
src="$(cd "$src" && pwd)"
dest="$(cd "$(dirname "$0")/.." && pwd)/clackety"
need=(index.html css js content assets vendor)

[ "$src" != "$dest" ] || { echo "The source must not be the site's own clackety/ folder." >&2; exit 1; }
for item in "${need[@]}"; do
  [ -e "$src/$item" ] || { echo "Missing in $src: $item" >&2; exit 1; }
done

# "Code with Clackety" (/clackety-course/) opens the app with ?course, so that lessons never touch a learner's own saved project (28 Dec 2026).
for item in js/project/storage.js js/ui/shell.js js/ui/theme.js; do
  grep -q "clackety-course" "$src/$item" || { echo "$src/$item is without the ?course change that /clackety-course/ needs. Copy it from $dest/$item first." >&2; exit 1; }
done

rm -rf "$dest"
mkdir "$dest"
for item in "${need[@]}" README.md LICENSES.md; do
  if [ -e "$src/$item" ]; then cp -R "$src/$item" "$dest/"; fi
done
echo "Copied $(find "$dest" -type f | wc -l) files to clackety/"
