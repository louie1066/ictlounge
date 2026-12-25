#!/usr/bin/env python3
"""Section pictures for PHP Basic (images/php-course/section-N-*.svg). Edit and re-run; never hand-edit the SVGs. Add one for each new section."""
from section_pics_lib import *

c = Course("php-course")

# 1 Meet PHP
p = Pic("A server holds a file with PHP code. It sends a finished page to a browser, which shows Hello!")
p.rect(20, 70, 200, 170, BLUE, 10); p.text(120, 54, "server", 22, True)
p.code(34, 92, 172, ["<?php", 'echo "Hello!";'], 18)
for k in range(3):
    p.circle(48 + k * 24, 212, 6, GREEN, 2)
p.line("M226 155H268")
p.text(370, 54, "browser", 22, True); top = p.window(274, 70, 190, 170); p.text(369, top + 86, "Hello!", 34, True)
p.text(240, 296, "PHP builds the page", 24, True, fill=LINE)
c.add(1, "section-1-meet-php.svg", p)

if __name__ == "__main__":
    c.patch()
