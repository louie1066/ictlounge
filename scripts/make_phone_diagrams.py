"""Draw the menu-path and swipe diagrams used by the phones guides.

Run from the project root:  python3 -I scripts/make_phone_diagrams.py

Each diagram is a plain SVG with a white background, like the other step images.
Edit the DIAGRAMS list below and run the script again to change one.
"""
import sys
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "images"
W = 520
TEAL = "#0f6b6b"
FONT = 'font-family="sans-serif"'

MARKER = (
    '<defs><marker id="arrow" markerWidth="18" markerHeight="18" refX="14" refY="9" '
    'orient="auto" markerUnits="userSpaceOnUse"><path d="M2 2 L15 9 L2 16" fill="none" '
    f'stroke="{TEAL}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></marker></defs>'
)


def text(x, y, s, size=13, anchor="start", bold=False, fill="#333"):
    weight = ' font-weight="bold"' if bold else ""
    return (f'<text x="{x}" y="{y}" text-anchor="{anchor}" {FONT} '
            f'font-size="{size}" fill="{fill}"{weight}>{escape(s)}</text>')


def chip_width(label):
    return int(16 + 7.4 * len(label))


def frame(slug, title, desc, height, body):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {height}" role="img" '
        f'aria-labelledby="{slug}-t {slug}-d">\n'
        f'  <title id="{slug}-t">{escape(title)}</title>\n'
        f'  <desc id="{slug}-d">{escape(desc)}</desc>\n'
        f'  {MARKER}\n'
        f'  <rect width="{W}" height="{height}" fill="#ffffff"/>\n'
        f'  {body}\n</svg>\n'
    )


def path_diagram(slug, title, desc, heading, rows, note=None):
    """rows: list of (label, [chip, chip, ...]). The last chip is the one to tap."""
    parts = [text(W // 2, 30, heading, size=16, anchor="middle")]
    y = 56
    for idx, (label, chips) in enumerate(rows):
        if idx:
            parts.append(f'<line x1="20" y1="{y - 12}" x2="{W - 20}" y2="{y - 12}" stroke="#d1d5db" stroke-width="1"/>')
        parts.append(text(20, y + 8, label, size=14, bold=True))
        y += 20
        x = 20
        for n, chip in enumerate(chips):
            w = chip_width(chip)
            if x + w + (18 if n else 0) > W - 20:   # wrap onto a new line
                x = 20
                y += 40
            if n:                                    # arrow goes before the chip, so it never dangles
                parts.append(text(x + 9, y + 21, "›", size=20, anchor="middle", fill=TEAL, bold=True))
                x += 18
            last = n == len(chips) - 1
            fill = TEAL if last else "#e6f2f2"
            ink = "#ffffff" if last else "#1f2937"
            parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="30" rx="8" fill="{fill}" stroke="{TEAL}" stroke-width="2"/>')
            parts.append(text(x + w // 2, y + 20, chip, size=13, anchor="middle", bold=last, fill=ink))
            x += w
        y += 52
    if note:
        parts.append(text(W // 2, y + 4, note, size=13, anchor="middle"))
        y += 24
    height = y + 10
    return frame(slug, title, desc, height, "\n  ".join(parts))


def phone(x, y, w, h):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="16" fill="#1f2937" stroke="#374151" stroke-width="3"/>'
            f'<rect x="{x + 8}" y="{y + 16}" width="{w - 16}" height="{h - 32}" rx="6" fill="#f9fafb"/>')


def swipe_diagram(slug, title, desc, heading, left, right):
    """left/right: (label, caption lines) for an iPhone-style and an Android-style swipe."""
    parts = [text(W // 2, 30, heading, size=16, anchor="middle")]
    # iPhone: swipe down from the top-right corner
    parts.append(phone(70, 50, 130, 210))
    parts.append(f'<circle cx="170" cy="76" r="12" fill="none" stroke="{TEAL}" stroke-width="3"/>')
    parts.append(f'<line x1="170" y1="92" x2="170" y2="170" stroke="{TEAL}" stroke-width="5" stroke-linecap="round" marker-end="url(#arrow)"/>')
    parts.append(text(135, 282, left[0], size=14, anchor="middle", bold=True))
    for i, line in enumerate(left[1]):
        parts.append(text(135, 300 + 17 * i, line, size=12, anchor="middle"))
    # Android: swipe down from the top edge, twice
    parts.append(phone(320, 50, 130, 210))
    parts.append(f'<circle cx="385" cy="76" r="12" fill="none" stroke="{TEAL}" stroke-width="3"/>')
    parts.append(f'<line x1="385" y1="92" x2="385" y2="150" stroke="{TEAL}" stroke-width="5" stroke-linecap="round" marker-end="url(#arrow)"/>')
    parts.append(f'<line x1="385" y1="160" x2="385" y2="215" stroke="{TEAL}" stroke-width="5" stroke-linecap="round" stroke-dasharray="2 9" marker-end="url(#arrow)"/>')
    parts.append(text(385, 282, right[0], size=14, anchor="middle", bold=True))
    for i, line in enumerate(right[1]):
        parts.append(text(385, 300 + 17 * i, line, size=12, anchor="middle"))
    height = 300 + 17 * max(len(left[1]), len(right[1])) + 6
    return frame(slug, title, desc, height, "\n  ".join(parts))


DIAGRAMS = []


def add(kind, name, *args, **kw):
    DIAGRAMS.append((kind, name, args, kw))


add("path", "free-up-phone-storage-path.svg",
    "Where to find the storage screen",
    "Menu paths to the storage screen: on an iPhone Settings, General, iPhone Storage. On an Android phone Settings, Storage. On a Samsung phone Settings, Battery and device care, Storage.",
    "Open the storage screen",
    [("iPhone", ["Settings", "General", "iPhone Storage"]),
     ("Android phone", ["Settings", "Storage"]),
     ("Samsung phone", ["Settings", "Battery and device care", "Storage"])])

add("path", "back-up-phone-to-cloud-path.svg",
    "Where to find the backup settings",
    "Menu paths to the backup settings: on an iPhone Settings, your name, iCloud, iCloud Backup. On an Android phone Settings, Google, Backup.",
    "Open the backup settings",
    [("iPhone", ["Settings", "Your name", "iCloud", "iCloud Backup"]),
     ("Android phone", ["Settings", "Google", "Backup"])],
    note="On some Android phones: Settings, System, Backup.")

add("path", "set-up-screen-lock-find-my-phone-path.svg",
    "Where to find the screen lock settings",
    "Menu paths to the screen lock: on an iPhone Settings, Face ID and Passcode. On an Android phone Settings, Security and privacy, Device unlock, Screen lock. On a Samsung phone Settings, Lock screen and AOD, Screen lock type.",
    "Open the screen lock settings",
    [("iPhone", ["Settings", "Face ID & Passcode"]),
     ("Android phone", ["Settings", "Security & privacy", "Device unlock", "Screen lock"]),
     ("Samsung phone", ["Settings", "Lock screen and AOD", "Screen lock type"])],
    note="iPhone with a Home button: Touch ID & Passcode.")

add("path", "set-up-screen-lock-find-my-phone-find.svg",
    "Where to switch on Find My",
    "Menu paths to the tracking feature: on an iPhone Settings, your name, Find My, Find My iPhone. On an Android phone Settings, Security and privacy, Device finders, Find Hub.",
    "Switch on the tracking feature",
    [("iPhone", ["Settings", "Your name", "Find My", "Find My iPhone"]),
     ("Android phone", ["Settings", "Security & privacy", "Device finders", "Find Hub"])],
    note="Cannot find it? Type Find in the search box at the top of Settings.")

add("path", "pair-bluetooth-device-path.svg",
    "Where to find Bluetooth on a phone",
    "Menu paths to Bluetooth: on an iPhone Settings, Bluetooth. On an Android phone Settings, Connected devices, Pair new device. On a Samsung phone Settings, Connections, Bluetooth.",
    "Open the Bluetooth settings",
    [("iPhone", ["Settings", "Bluetooth"]),
     ("Android phone", ["Settings", "Connected devices", "Pair new device"]),
     ("Samsung phone", ["Settings", "Connections", "Bluetooth"])])

add("path", "set-up-phone-hotspot-path.svg",
    "Where to find the hotspot setting",
    "Menu paths to the hotspot: on an iPhone Settings, Personal Hotspot. On an Android phone Settings, Network and internet, Hotspot and tethering, Wi-Fi hotspot. On a Samsung phone Settings, Connections, Mobile Hotspot and Tethering, Mobile Hotspot.",
    "Open the hotspot settings",
    [("iPhone", ["Settings", "Personal Hotspot"]),
     ("Android phone", ["Settings", "Network & internet", "Hotspot & tethering", "Wi-Fi hotspot"]),
     ("Samsung phone", ["Settings", "Connections", "Mobile Hotspot and Tethering", "Mobile Hotspot"])])

add("path", "check-phone-battery-usage-path.svg",
    "Where to find the battery usage list",
    "Menu paths to battery usage: on an iPhone Settings, Battery. On an Android phone Settings, Battery, Battery usage. On a Samsung phone Settings, Battery, Battery usage.",
    "Open the battery usage list",
    [("iPhone", ["Settings", "Battery"]),
     ("Android phone", ["Settings", "Battery", "Battery usage"]),
     ("Samsung phone", ["Settings", "Battery", "Battery usage"])],
    note="On an iPhone, scroll down to see the apps listed by use.")

add("swipe", "record-your-screen-swipe.svg",
    "How to open Control Center or Quick Settings",
    "Two phones. On the left an iPhone with an arrow swiping down from the top-right corner to open Control Center. On the right an Android phone with arrows swiping down from the top edge, twice, to open Quick Settings.",
    "Swipe down to find the Screen record button",
    ("iPhone", ["Swipe down from the", "top-right corner"]),
    ("Android phone", ["Swipe down from the top,", "twice, to open Quick Settings"]))

add("path", "set-up-do-not-disturb-path.svg",
    "Where to find Do Not Disturb",
    "Menu paths to Do Not Disturb: on an iPhone Settings, Focus, Do Not Disturb. On a Pixel or other Android phone Settings, Sound and vibration, Do Not Disturb. On a Samsung phone Settings, Notifications, Do not disturb.",
    "Open Do Not Disturb",
    [("iPhone", ["Settings", "Focus", "Do Not Disturb"]),
     ("Pixel or other Android phone", ["Settings", "Sound & vibration", "Do Not Disturb"]),
     ("Samsung phone", ["Settings", "Notifications", "Do not disturb"])])

add("path", "turn-off-unneeded-notifications-path.svg",
    "Where to find notification settings",
    "Menu paths to notification settings: on an iPhone Settings, Notifications. On an Android phone Settings, Notifications, App notifications. On a Samsung phone Settings, Notifications, App notifications.",
    "Open the notification settings",
    [("iPhone", ["Settings", "Notifications"]),
     ("Android phone", ["Settings", "Notifications", "App notifications"]),
     ("Samsung phone", ["Settings", "Notifications", "App notifications"])])

add("path", "use-accessibility-shortcut-step2.svg",
    "Where to set the accessibility shortcut",
    "Menu paths to the shortcut: on an iPhone Settings, Accessibility, then scroll to the bottom and tap Accessibility Shortcut, then tick Magnifier, Zoom or Voice Control. On an Android phone Settings, Accessibility, choose a feature such as Magnification, then tap Shortcut.",
    "Choose the feature for the shortcut",
    [("iPhone", ["Settings", "Accessibility", "Accessibility Shortcut"]),
     ("Android phone", ["Settings", "Accessibility", "Magnification", "Shortcut"])],
    note="iPhone: tick Magnifier, Zoom or Voice Control.")

add("path", "set-up-emergency-contact-medical-id-path.svg",
    "Where to find Medical ID and emergency information",
    "Menu paths: on an iPhone open the Health app, tap your picture, then Medical ID. On an Android phone Settings, Safety and emergency, Medical information. On a Samsung phone Settings, Safety and emergency, Medical info.",
    "Open your emergency details",
    [("iPhone", ["Health app", "Your picture", "Medical ID"]),
     ("Android phone", ["Settings", "Safety & emergency", "Medical information"]),
     ("Samsung phone", ["Settings", "Safety and emergency", "Medical info"])])

add("path", "turn-on-battery-saver-path.svg",
    "Where to find Low Power Mode and Battery Saver",
    "Menu paths: on an iPhone Settings, Battery, Low Power Mode. On a Pixel or other Android phone Settings, Battery, Battery Saver. On a Samsung phone Settings, Battery, Power saving.",
    "Find the battery saving switch",
    [("iPhone", ["Settings", "Battery", "Low Power Mode"]),
     ("Pixel or other Android phone", ["Settings", "Battery", "Battery Saver"]),
     ("Samsung phone", ["Settings", "Battery", "Power saving"])])


def main():
    for kind, name, args, kw in DIAGRAMS:
        slug = name[:-4]
        svg = (path_diagram if kind == "path" else swipe_diagram)(slug, *args, **kw)
        (OUT / name).write_text(svg, encoding="utf-8")
        print("wrote", name)


if __name__ == "__main__":
    sys.exit(main())
