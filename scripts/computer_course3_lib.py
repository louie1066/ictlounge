"""Shared helpers for Computer Basics Advanced (/computer-course-3/). Everything comes from computer_course_lib.py; only the
folders differ: content/computer-course-3 (or WIN_OUT) and images/computer-course-3/.

A section script:  from computer_course3_lib import *   then  L = [lesson(...), ...]  and  if __name__ == "__main__": write(N, L)
Change the words in those scripts and run them again (or run make_computer_course3.py for all of them). Never edit the JSON."""
import functools
import os
import pathlib

import computer_course_lib
from computer_course_lib import *   # noqa: F401,F403  (term, cheat, learn, quiz, fill, task, check, steps, bullets, table, lesson, wrong, warn, ROOT)

OUT = pathlib.Path(os.environ.get("WIN_OUT", ROOT / "content" / "computer-course-3"))
pic = functools.partial(computer_course_lib.pic, folder="computer-course-3")   # pic(name, alt): a picture in images/computer-course-3/
write = functools.partial(computer_course_lib.write, out=OUT)                  # write(number, lessons): content/computer-course-3/section-N.json
