"""Linux course, Section 1: diagrams. See linux_art.py."""
from linux_art import *


def draw():
    a = Art("The terminal is the window, the shell reads your line, and Linux does the job")
    a.term(20, 60, 190, 150, ["$ date"], 24, 30)
    a.text(115, 250, "Terminal", 26, True); a.text(115, 282, "the window", 21)
    a.arrow("M218 135H252")
    a.rect(260, 60, 140, 150, GREEN, 14); a.text(330, 146, "Bash", 32, True)
    a.text(330, 250, "Shell", 26, True); a.text(330, 282, "reads your line", 21)
    a.arrow("M408 135H442")
    a.rect(450, 60, 170, 150, AMBER, 14); a.text(535, 146, "Linux", 32, True)
    a.text(535, 250, "System", 26, True); a.text(535, 282, "does the job", 21)
    a.arrow("M535 300V372H125V316", "#1d4ed8")
    a.text(330, 358, "the answer comes back", 24, True, fill="#1d4ed8")
    a.term(170, 400, 320, 56, ["Mon Jun 14"], 22, 0)
    a.save("terminal-shell-linux.svg")

    a = Art("The parts of the prompt robin@puffin:~$")
    a.text(320, 62, "What the prompt tells you", 28, True)
    size, cw = 44, CHAR * 44
    x0 = 320 - 15 * cw / 2
    a.term(30, 92, 580, 100, bar=0)
    for i, word, col, l1, l2, cx in ((0, "robin", BLUE, "who", "you are", 92), (6, "puffin", GREEN, "which", "computer", 250), (13, "~", AMBER, "which", "folder", 408), (14, "$", PURPLE, "ready for", "a normal user", 552)):
        x = x0 + i * cw
        a.rect(x - 1, 116, len(word) * cw + 2, 56, col, 6)
        a.text(x, 160, word, size, True, mono=True, anchor="start")
        mx = x + len(word) * cw / 2
        a.arrow(f"M{mx:.0f} 200L{cx} 292")
        a.rect(cx - 74, 300, 148, 84, col, 10); a.text(cx, 334, l1, 21, True); a.text(cx, 364, l2, 21, True)
    a.text(x0 + 5 * cw, 160, "@", size, True, mono=True, anchor="start", fill=DTEXT); a.text(x0 + 12 * cw, 160, ":", size, True, mono=True, anchor="start", fill=DTEXT)
    a.text(320, 436, "You type after the $ sign", 25, True)
    a.save("prompt-parts.svg")

    a = Art("The parts of the command ls -l photos")
    a.text(320, 62, "One command, three parts", 28, True)
    a.term(40, 96, 560, 110, bar=0)
    start = 320 - 12 * cw / 2
    for i, word, col, lab, t, cx in ((0, "ls", BLUE, "command", "what to do", 120), (3, "-l", AMBER, "option", "how to do it", 320), (6, "photos", GREEN, "argument", "what to use", 520)):
        x = start + i * cw
        a.rect(x - 7, 122, len(word) * cw + 14, 60, col, 8); a.text(x, 167, word, size, True, mono=True, anchor="start")
        a.arrow(f"M{x + len(word) * cw / 2:.0f} 188L{cx} 290")
        a.rect(cx - 88, 298, 176, 62, col, 10); a.text(cx, 338, lab, 26, True); a.text(cx, 398, t, 22)
    a.text(320, 450, "A space goes between the parts", 24, True)
    a.save("command-parts.svg")

    a = Art("How to read the error message: who speaks, and what is wrong")
    a.term(40, 50, 560, 150, ["$ hostnam", "hostnam: command not found"], 29, 0, lh=56)
    a.arrow("M130 206L150 292", "#1d4ed8"); a.arrow("M390 206L440 292", "#b91c1c")
    a.rect(40, 300, 230, 92, BLUE, 12); a.text(155, 338, "the word", 24, True); a.text(155, 370, "with the problem", 24, True)
    a.rect(310, 300, 290, 92, RED, 12); a.text(455, 338, "what is wrong:", 24, True); a.text(455, 370, "no such command", 24, True)
    a.text(320, 444, "So check the spelling of that word", 25, True)
    a.save("read-an-error.svg")

    a = Art("Four safe ways to get Linux")
    for x, y, col, t, l1, l2 in ((20, 20, BLUE, "Windows", "WSL: Linux", "inside Windows"), (330, 20, GREEN, "Mac", "its Terminal", "is very similar"), (20, 250, AMBER, "Virtual machine", "a pretend computer", "in a window"), (330, 250, PURPLE, "Live USB", "starts from a stick,", "changes nothing")):
        a.rect(x, y, 290, 210, col, 16); a.text(x + 145, y + 46, t, 28, True)
        a.text(x + 145, y + 164, l1, 23); a.text(x + 145, y + 192, l2, 23)
    a.lwin(96, 78, 138, 62, bar=16); a.term(128, 100, 74, 32, ["$ ls"], 15, 0)
    a.term(406, 78, 138, 62, ["% ls"], 20, 16, title=None)
    a.pc(112, 306, .62); a.term(128, 316, 44, 26, bar=0); a.arrow("M190 342h26"); a.rect(222, 312, 64, 54, (DARK, "#475569"), 6)
    a.rect(430, 320, 84, 36, GREY, 6); a.rect(514, 327, 30, 22, WHITE, 2)
    a.save("ways-to-get-linux.svg")


def section(s):
    """Meet the Terminal: a terminal with a first command, and a puffin-coloured keyboard below."""
    s.term(60, 16, 360, 190, ["$ echo Hello", "Hello"], 26, 32, lh=48)
    s.rect(60, 224, 360, 104, GREY, 12)
    for r, (n, off) in enumerate(((10, 0), (9, 16))):
        for i in range(n):
            s.rect(78 + off + i * 33, 238 + r * 28, 27, 22, ("#ffffff", "#475569"), 4, 2)
    s.rect(150, 294, 180, 22, ("#ffffff", "#475569"), 4, 2)


TITLE = "A Linux terminal with the command echo Hello and its answer, and a keyboard below it"
NAME = "section-1-meet-the-terminal.svg"
