Revert: Computer Components diagrams (NIC card slide 29, input and output devices slide 34)

WHAT CHANGED
- content/lessons/body/computer-components.html: the two diagrams under "6. Network interface card (NIC)" and "Input and output devices" now use new drawn SVGs, with new alt text. Captions unchanged.
- New files: content/lessons/images/nic-network-card-2.svg (NIC card inside a computer, cable and Wi-Fi to a drawn switch) and content/lessons/images/input-output-devices-2.svg (drawn keyboard, mouse, camera, scanner, monitor, printer, speakers, projector). Both 4:3 (480x360).
- The old nic-network-card.svg and input-output-devices.svg are kept. hardware-and-software.html still uses input-output-devices.svg, so it is not changed.

BACKUP (original before this change, in backup/)
- content/lessons/body/computer-components.html

RESTORE (from the repo root)
  cp revert-computer-components-diagrams/backup/content/lessons/body/computer-components.html content/lessons/body/computer-components.html
  rm -f content/lessons/images/nic-network-card-2.svg content/lessons/images/input-output-devices-2.svg

ADDED: slide 13 / "Cycles and Instructions Per Second" wording (same backup file, taken before all edits)
- computer-components.html: "A CPU's Hertz speed" -> "A CPU's clock rate (in hertz)"; "Hertz x Instructions Per Cycle" -> "Clock rate (Hz) x Instructions Per Cycle"; "16 billion IPS:" -> "16 billion IPS if all four cores are used:". Restored by the same cp command above.
