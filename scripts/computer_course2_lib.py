"""Shared helpers for Computer Basics Intermediate (/computer-course-2/). Everything comes from computer_course_lib.py; only the
folders differ: content/computer-course-2 (or WIN_OUT) and images/computer-course-2/.

A section script:  from computer_course2_lib import *   then  L = [lesson(...), ...]  and  if __name__ == "__main__": write(N, L)
Change the words in those scripts and run them again (or run make_computer_course2.py for all of them). Never edit the JSON."""
import functools
import os
import pathlib

import computer_course_lib
from computer_course_lib import *   # noqa: F401,F403  (term, cheat, learn, quiz, fill, task, check, steps, bullets, table, lesson, wrong, warn, ROOT)

OUT = pathlib.Path(os.environ.get("WIN_OUT", ROOT / "content" / "computer-course-2"))
pic = functools.partial(computer_course_lib.pic, folder="computer-course-2")   # pic(name, alt): a picture in images/computer-course-2/
write = functools.partial(computer_course_lib.write, out=OUT)                  # write(number, lessons): content/computer-course-2/section-N.json
