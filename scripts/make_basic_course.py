"""Writes content/basic-course/course.json (Code Like It's 1982). Run: python3 scripts/make_basic_course.py, then scripts/make_basic_diagrams.py.
New section: add its number to BUILT. Plan: claude/spectrum-basic-course-plan.md."""
import json
from pathlib import Path

BC = Path(__file__).resolve().parent.parent / "content" / "basic-course"
BUILT = (1, 2, 3, 4, 5, 6, 7, 8, 9)
SECTIONS = [   # title, summary
    ("Meet BASIC", "Find out where BASIC came from, run a program from 1964, and write your own programs with PRINT, RUN, LIST, REM and CLS."),
    ("Talk to the Computer", "Store numbers and words, ask the player a question, make decisions and use random numbers. Ends with a guessing game."),
    ("Repeat, Colour and Sound", "Repeat lines, change the colours, place text anywhere on the screen and play notes. Ends with a moving title screen."),
    ("Draw Your Ship", "Draw your own pictures on a grid of 8 x 8 pixels, and print them like letters. Ends with the ship, meteor, alien and astronaut of Star Rescue."),
    ("Move and Fire", "Read the keys, move the ship left and right, keep it on the screen and fire a laser."),
    ("Things That Fall", "Use an array to move several meteors, aliens and astronauts at the same time."),
    ("Hit or Catch", "Check what the laser and the ship touch, catch the astronauts and count the lives."),
    ("Score, Sound and Power-ups", "Add a score, explosions, a double laser and a shield, and keep the program tidy with GO SUB."),
    ("Waves and the Boss", "Add faster waves, a boss ship and a game over screen. Test the game, change it to make it yours, and print your certificate."),
]
course = {
    "title": "Code Like It's 1982: Build an 8-bit Game in BASIC",
    "page_title": "Learn BASIC: Build an 8-bit Space Game Online",
    "intro": "Learn BASIC, the language of 1980s home computers, and use it to build your own space shooter. "
             "Every program runs here in your browser, on a screen like the ones people had in 1982. You need no old computer and no coding experience.",
    "description": "A free BASIC course for beginners aged 12 and up. Learn the language of 1980s home computers step by step in your browser, and build an 8-bit space shooter.",
    "level": "Beginner",
    "teaches": "BASIC as used on 1980s home computers: PRINT, line numbers, variables, INPUT, IF, loops, colour, sound, user-defined graphics, arrays, subroutines and game design",
    "before": "You do not need to know any coding. If you can type, you can start.",
    "how": [
        "<strong>Learn:</strong> each lesson explains one idea in short steps. Click <strong>Try it</strong> to open the example and run it.",
        "<strong>Check:</strong> answer quick quiz questions, predict what a program will show, spot the bug and fill in the gaps as you go.",
        "<strong>Code:</strong> type your program and press <strong>▶ Run</strong>. The screen shows what it does, and <strong>Stop</strong> always ends it. "
        "<strong>Submit</strong> checks your program, and the yellow <strong>Fix this</strong> box explains any mistake and its line.",
        "<strong>Build:</strong> Sections 1 to 3 teach the commands. Sections 4 to 9 use them to build Star Rescue, one part at a time.",
        "<strong>Save:</strong> your progress and your programs are kept in this browser (see <a href=\"#your-progress\">Your progress</a> below). "
        "<strong>Save</strong> downloads a program as a .bas file, and <strong>Upload</strong> opens it again. <strong>Reset code</strong> brings back the starter code.",
    ],
    "game": {
        "title": "Play the finished game",
        "text": "This is <strong>Star Rescue</strong>, the game you will build. It is written only in BASIC. Shoot the meteors and aliens, but catch the astronauts!",
        "keys": ["<strong>Computer:</strong> use the left and right arrow keys to move, and the space bar to fire. Esc stops the game.",
                 "<strong>Phone or tablet:</strong> use the buttons under the picture. <strong>Full screen</strong> makes them bigger."],
        "file": "star-rescue.bas",
    },
    "trademark": "ZX80, ZX81 and ZX Spectrum are the names of computers made by Sinclair Research. Compute Lounge is not connected with the owners of these names.",
    "next_course": {"href": "../python-course/index.html", "label": "Next: Python Basic"},
    "sections": [{"number": n, "title": t, "summary": s, **({"file": f"section-{n}.json", "notes": f"notes-{n}.json"} if n in BUILT else {})}
                 for n, (t, s) in enumerate(SECTIONS, 1)],
}

if __name__ == "__main__":
    old = json.loads((BC / "course.json").read_text(encoding="utf-8")) if (BC / "course.json").exists() else {"sections": []}
    pics = {s["number"]: s["picture"] for s in old["sections"] if s.get("picture")}   # keep the pictures added by the picture script
    for s in course["sections"]:
        if s["number"] in pics:
            s["picture"] = pics[s["number"]]
    (BC / "course.json").write_text(json.dumps(course, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print("course.json:", len(BUILT), "of", len(SECTIONS), "sections built")
