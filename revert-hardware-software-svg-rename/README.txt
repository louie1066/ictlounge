REVERT: Hardware and Software - system software diagram file renamed

The diagram file was renamed to bust the browser cache, so the redrawn disk cleaner picture shows.

1. In content/lessons/body/hardware-and-software.html, replace hardware-and-software-disk-cleaner.svg with hardware-and-software-system-software.svg (two places).
2. Restore content/lessons/images/hardware-and-software-system-software.svg from git (commit 1fa09be) and delete content/lessons/images/hardware-and-software-disk-cleaner.svg.

Then run python3 generate.py and python3 generate.py --preview.
