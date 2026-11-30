import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from rowlib import set_row
steps = [
 "Keep the door open. Hold the handle and wiggle it, to see which way it moves. It may move up and down, or the whole handle may be loose on the door.",
 "Look closely at the handle. There are two common fixings: a tiny hole in the neck of the handle, which holds a grub screw, or a round cover plate behind the handle, which hides two screws.",
 "For a grub screw, choose an Allen key, a small L-shaped hex key, that fits the hole snugly. If it is loose in the socket, try the next size up or down. A wrong size can round off the screw.",
 "Push the key fully in and turn it clockwise until the handle stops wobbling. It should feel firm, not forced. Stop as soon as it is firm, because too much force can strip the screw.",
 "If there is no grub screw, look at the round cover plate. Gently twist it anticlockwise, or lever it off at its small notch with a thin screwdriver. Do not force it.",
 "With the plate off, you can see two screws. Tighten each one a little at a time, switching between them, until the handle is firm. Use a screwdriver that fits the screw head exactly.",
 "Push the cover plate back over the screws until it sits flat on the door. Twist it clockwise if it screws on.",
 "Test the handle. With the door still open, press it down several times. It should spring back by itself. Then close the door and check the latch clicks and the door opens smoothly.",
 "If a screw just spins, its thread is worn. Replace it with a new screw of the same size, or a slightly longer one if the hole is worn. Take the old screw to a hardware shop to match it.",
]
assert all(len(s) < 230 for s in steps), [(i+1,len(s)) for i,s in enumerate(steps) if len(s)>=230]
set_row("tighten-a-loose-door-handle", steps,
  tools=["Screwdriver or Allen key","Small spare screws","Thin flat screwdriver, for levering off a cover plate"],
  safety=["Keep the door open while you work and test, so you cannot lock yourself in or out. Do not test a door with a lock while the door is shut and someone is on the other side.",
          "Do not over-tighten. Too much force can strip the screw or crack the handle.",
          "Check the door still latches properly before you leave it.",
          "Grub screws are tiny. Keep them safe, and out of reach of small children and pets."],
  trouble=[("I cannot see any screws.","Look for a small grub screw on the side of the handle, or a cover plate that pulls or unscrews off to show the fixing screws."),
           ("The screw just keeps spinning.","The thread is stripped. Replace it with a new screw of the same size, and a slightly longer one if the hole is worn."),
           ("The handle is tight but the latch sticks.","Loosen the screws a little, check the handle sits straight, then tighten again and test the door several times."),
           ("The handle will not spring back up.","The spring inside may be worn or the handle is too tight on its fixing. Loosen the screws slightly and test. If it still droops, replace the handle."),
           ("The Allen key slips in the screw.","It is the wrong size. Try one size larger or smaller, or use a better-fitting key. A worn screw may need replacing."),
           ("The handle keeps working loose.","Tighten again and check the screws are the right length. A little thread-locking fluid, from a hardware shop, can help.")],
  time="About 15 minutes", difficulty="Easy",
  images={1:"1",2:"2",4:"3",5:"6",6:"7"}, alts_file="handle_alts.json")
