"""Makes the PowerPoint for IGCSE ICT practice files, files to import and model answers in files/powerpoint-igcse/. Run: python3 scripts/make_powerpoint_igcse_practice.py 1
Give the section number, so files of older sections are not written again. Needs python-pptx. The blank presentation and its layouts come from scripts/make_powerpoint_practice.py."""
import sys
from pathlib import Path

import make_powerpoint_practice as basic
from make_powerpoint_practice import CONTENT, TITLE, add, new_deck

OUT = Path(__file__).resolve().parent.parent / "files" / "powerpoint-igcse"
OUT.mkdir(parents=True, exist_ok=True)
basic.OUT = OUT   # save() writes there


def rtf(name, paras):
    """A real .rtf file: [(style: 1, 2 or 3 for Heading 1 to 3, or 0 for Normal, words)]. The heading styles have the look that Word gives them (dark blue, Aptos Display)."""
    esc = lambda t: "".join(c if ord(c) < 128 and c not in "\\{}" else "\\" + c if c in "\\{}" else f"\\u{ord(c)}?" for c in t)   # noqa: E731
    looks = {0: r"\pard\plain\s0\sa160\f0\fs24", 1: r"\pard\plain\s1\keepn\sb360\sa80\outlinelevel0\f1\fs40\cf1", 2: r"\pard\plain\s2\keepn\sb160\sa80\outlinelevel1\f1\fs32\cf1", 3: r"\pard\plain\s3\keepn\sb160\sa80\outlinelevel2\f0\fs28\cf1"}
    sheet = "".join("{" + looks[k].replace(r"\pard\plain", "") + (r"\sbasedon0\snext0 " if k else r"\snext0 ") + n + ";}" for k, n in enumerate(("Normal", "heading 1", "heading 2", "heading 3")))
    out = (r"{\rtf1\ansi\ansicpg1252\deff0{\fonttbl{\f0\fswiss Aptos;}{\f1\fswiss Aptos Display;}}{\colortbl;\red15\green71\blue97;}{\stylesheet" + sheet + "}\n"
           + "\n".join(f"{looks[k]} {esc(t)}\\par" for k, t in paras) + "\n}\n")
    (OUT / name).write_text(out, encoding="ascii", newline="\r\n")


def txt(f):   # f: a file from a section script. Windows line ends, as in Notepad, and no empty line at the end
    (OUT / f["name"]).write_text(f["text"], encoding="ascii", newline="\r\n")


def sub(s, *rows):   # these lines (from 0) are sub-bullets
    for r in rows:
        s.placeholders[1].text_frame.paragraphs[r].level = 1


TOYS = [("What is a toy swap?", ["You bring toys you do not play with", "You choose others to take home", "Nobody pays"]),
        ("What to bring", ["Up to five toys", "Wash them first", "A bag for your new toys"]),
        ("On the day", ["Doors open at 10", "Put your toys on the long table", "Swapping starts at 11"]),
        ("Two simple rules", ["Take only as many toys as you brought", "Toys must not be broken"])]
END = ("How to find us", ["The old boat house, River Street", "Bus 14 stops outside", "Look for the red door"])


def section_1():
    """A toy swap: the first and last slide are there, toy-swap.rtf has the four in the middle. Also the source file of the exam task in the lesson."""
    from make_powerpoint_igcse_section1 import CLUB
    txt(CLUB)
    rtf("toy-swap.rtf", [x for t, points in TOYS for x in [(1, t)] + [(2, p) for p in points]])
    for name, title, done in (("section-1-practice.pptx", "Toy swap (practice)", False), ("section-1-model-answer.pptx", "Toy swap (model answer)", True)):
        d = new_deck(title)
        add(d, TITLE, "Riverside Toy Swap", ["Old toys, new friends"])
        for t, points in TOYS if done else []:
            s = add(d, CONTENT, t, points)
            if t == "What to bring":
                sub(s, 1)
        s = add(d, CONTENT, *END)
        if done:
            sub(s, 1)
        basic.save(d, name)


if __name__ == "__main__":
    for n in sys.argv[1:]:
        globals()[f"section_{n}"]()
