"""Linux course, Section 11: diagrams. See linux_art.py."""
from linux_art import *


def draw():
    a = Art("apt update fetches the list, and apt upgrade installs new versions")
    a.rect(140, 30, 360, 90, PURPLE, 16); a.text(320, 70, "Repository", 30, True); a.text(320, 104, "packages on the internet", 22)
    a.rect(140, 370, 360, 80, BLUE, 16); a.text(320, 420, "Your computer", 30, True)
    a.arrow("M200 128V362"); a.arrow("M440 128V362")
    a.term(20, 196, 160, 60, ["update"], 24, 0); a.text(100, 292, "a new list", 23, True)
    a.term(460, 196, 160, 60, ["upgrade"], 24, 0); a.text(540, 292, "new versions", 23, True)
    a.text(320, 250, "sudo apt", 26, True, mono=True)
    a.save("apt-update-upgrade.svg")

    a = Art("puffin and lighthouse connect through the router to the internet")
    for x, col, t, ip in ((20, BLUE, "puffin", "192.168.1.24"), (370, GREEN, "lighthouse", "192.168.1.40")):
        a.rect(x, 340, 250, 100, col, 14); a.text(x + 125, 382, t, 28, True); a.text(x + 125, 418, ip, 24, mono=True)
    a.rect(195, 186, 250, 90, AMBER, 14); a.text(320, 224, "router", 28, True); a.text(320, 258, "192.168.1.1", 24, mono=True)
    a.rect(195, 30, 250, 84, PURPLE, 40); a.text(320, 82, "internet", 30, True)
    a.arrow("M320 180V122", both=True)
    a.arrow("M145 334L230 282", both=True); a.arrow("M495 334L410 282", both=True)
    a.text(100, 210, "your own", 23, True); a.text(100, 240, "network", 23, True)
    a.save("home-network.svg")

    a = Art("The numbered doors of a computer: ports 22, 53, 80 and 8080")
    a.text(320, 60, "One computer, many numbered doors", 27, True)
    a.rect(20, 90, 600, 340, GREY, 14); a.text(320, 132, "puffin", 28, True)
    for i, (n, t, col) in enumerate((("22", "ssh", BLUE), ("53", "names", PURPLE), ("80", "web", GREEN), ("8080", "camera", AMBER))):
        x = 40 + i * 145
        a.rect(x, 156, 125, 230, col, 10); a.text(x + 62, 214, n, 32, True, mono=True); a.text(x + 62, 352, t, 24, True)
        a.rect(x + 96, 268, 14, 14, WHITE, 7)
    a.text(320, 466, "A port is a door for visitors", 25, True)
    a.save("ports-doors.svg")

    a = Art("The private key stays on puffin, and the public key goes to lighthouse")
    a.term(190, 24, 260, 60, ["$ ssh-keygen"], 24, 0)
    a.arrow("M240 92L175 150"); a.arrow("M400 92L465 150")
    a.rect(30, 158, 270, 100, RED, 14); a.text(165, 198, "private key", 28, True); a.text(165, 234, "id_ed25519", 23, mono=True)
    a.rect(340, 158, 270, 100, GREEN, 14); a.text(475, 198, "public key", 28, True); a.text(475, 234, "id_ed25519.pub", 22, mono=True)
    a.text(165, 304, "stays on puffin", 24, True); a.text(165, 336, "never share it", 24, True)
    a.arrow("M475 266V356")
    a.rect(340, 364, 270, 80, BLUE, 14); a.text(475, 414, "lighthouse", 28, True)
    a.term(20, 378, 290, 54, ["ssh-copy-id"], 24, 0)
    a.save("ssh-keys-pair.svg")

    a = Art("Four checks when a website does not open: router, name, port and page")
    a.text(320, 52, "A website does not open", 28, True)
    for i, (n, t, c, col) in enumerate((("1", "Router", "ping -c 1", BLUE), ("2", "Name", "dig +short", PURPLE), ("3", "Port", "ss -tln", GREEN), ("4", "Page", "curl -I", AMBER))):
        y = 78 + i * 92
        a.rect(40, y, 250, 64, col, 12); a.text(165, y + 42, n + ". " + t, 27, True)
        a.term(350, y, 250, 64, [c], 24, 0)
        a.arrow(f"M296 {y + 32}H342")
        if i < 3:
            a.arrow(f"M165 {y + 68}V{y + 88}")
    a.text(320, 466, "Fix the first check that fails", 25, True)
    a.save("four-network-checks.svg")


def section(s):
    """Software and Networks: a package box on the left, a computer linked to it."""
    s.rect(44, 60, 130, 110, AMBER, 10); s.rect(96, 60, 26, 110, WHITE, 2)
    s.text(109, 220, "package", 26, True)
    s.arrow("M186 115H240")
    s.term(250, 50, 190, 130, ["$ ping", "$ ssh"], 25, 28, lh=42)
    s.rect(120, 262, 240, 48, GREY, 12); s.text(240, 296, "network", 26, True)
    s.arrow("M345 188V236H240V254", both=False)


TITLE = "A software package goes to a terminal that is linked to a network"
NAME = "section-11-software-and-networks.svg"
