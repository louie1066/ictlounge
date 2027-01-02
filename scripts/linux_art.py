"""The drawing helpers of the Linux course diagrams: the ones of the Command Prompt course, with a Linux terminal.
Each section's diagrams are in linux_art_sN.py: draw() makes the lesson diagrams (640 x 480), and section(s) draws the section picture (480 x 340)."""
from make_cmd_diagrams import CHAR
from make_cmd_diagrams import Art as CmdArt
from section_pics_lib import AMBER, BLUE, GREEN, GREY, INK, LINE, MONO, PURPLE, RED, ROOT, WHITE  # noqa: F401 (used by the sections)
import section_pics_lib as P

OUT = ROOT / "images" / "linux-course"
DARK, DTEXT, PROMPT = "#1b1420", "#e6e1e8", "#8ae234"


class Art(CmdArt):
    """640 x 480 on its own white sheet, so it reads the same in light and dark mode."""

    def save(self, name):
        w, h = self.size
        OUT.mkdir(parents=True, exist_ok=True)
        (OUT / name).write_text(self.svg().replace(f'viewBox="0 0 {P.W} {P.H}" width="{P.W}" height="{P.H}"', f'viewBox="0 0 {w} {h}" width="{w}" height="{h}"'), encoding="utf-8")

    def term(self, x, y, w, h, lines=(), size=18, bar=26, title="Terminal", lh=None):
        """A dark terminal window. A line that starts with "$ " gets a green prompt sign. Returns the y where the black part starts."""
        self.rect(x, y, w, h, (DARK, "#475569"), 8, 3)
        if bar:
            self.raw(f'<path d="M{x + 1.5} {y + bar}V{y + 8}a6.5 6.5 0 0 1 6.5 -6.5H{x + w - 8}a6.5 6.5 0 0 1 6.5 6.5V{y + bar}Z" fill="#332a38"/>')
            if title:
                self.text(x + 12, y + bar - 8, title, 17, anchor="start", fill="#f2f2f2")
        lh = lh or round(size * 1.55)
        for i, ln in enumerate(lines):
            yy = y + bar + size + 10 + i * lh
            if ln.startswith("$ "):
                self.text(x + 14, yy, "$", size, True, mono=True, anchor="start", fill=PROMPT)
                self.text(x + 14 + 2 * CHAR * size, yy, ln[2:], size, mono=True, anchor="start", fill="#ffffff")
            else:
                self.text(x + 14, yy, ln, size, mono=True, anchor="start", fill=DTEXT)
        return y + bar


class Small(Art):
    size = (480, 340)
