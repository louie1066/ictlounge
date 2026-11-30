import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from rowlib import set_row
steps = [
 "Find which hinge squeaks. Open and close the door slowly and listen at each hinge. Put your hand on the hinge, and you may feel it grind or catch as it moves.",
 "Put old newspaper or a cloth on the floor under the hinge to catch drips of oil.",
 "Wedge the door so it cannot move while you work. Push a wooden wedge or a few folds of stiff card under the door, on the side away from the hinges.",
 "Look at the hinge. The pin is the metal rod down the middle, with a flat head on top. Work on one hinge only, so the door stays held by the others.",
 "Hold a screwdriver under the bottom of the pin and tap its handle upwards with a hammer in short taps. The pin lifts. Pull it out with your fingers or pliers.",
 "Wipe the pin clean with a cloth. If it is rusty, rub it gently with fine sandpaper or wire wool and wipe off the dust.",
 "Put a few drops of oil on the pin, and a few drops inside the hinge where the pin goes. Use light machine oil or a silicone spray, not cooking oil.",
 "Slide the pin back into the hinge from the top, through all three knuckles. Tap it gently down with the hammer until the head sits flat.",
 "Take the wedge away. Open and close the door several times so the oil spreads through the hinge.",
 "Wipe off any extra oil with a cloth so it does not stain the door, the frame or the floor. Tidy up the newspaper.",
 "If the door still squeaks, repeat the same steps with the other hinges, one at a time. The noise can come from a different hinge than you expect.",
]
assert all(len(s) < 230 for s in steps), [(i+1,len(s)) for i,s in enumerate(steps) if len(s)>=230]
set_row("fix-a-squeaky-door-hinge", steps,
  tools=["Light machine oil or silicone spray","Screwdriver","Hammer","Cloth","Old newspaper","Wooden wedge or folded card","Fine sandpaper or wire wool, if the pin is rusty"],
  safety=["Wedge the door so it cannot swing or fall while the pin is out. Never take out more than one hinge pin at a time.",
          "Keep your fingers out from between the door and frame, and away from the hinge when you tap.",
          "Wear safety glasses if you have them, because small bits of rust or paint can fall or flick off.",
          "Oil makes floors slippery. Put newspaper down, wipe up every drop, and keep oil away from carpet and rugs.",
          "Do not leave oily cloths bunched up. Put them in the bin, and keep oil away from heaters and flames."],
  trouble=[("The hinge pin will not move.","Tap it a little harder with the hammer in short taps, working from underneath. If it is stuck with paint, run a craft knife round the head first. Do not force it with the door unsupported."),
           ("The door still squeaks after oiling.","Open and close the door several times to spread the oil. If it is still noisy, oil the other hinges, as the squeak may come from a different one."),
           ("The oil is dripping on the floor.","Wipe it up straight away to avoid slips, and use fewer drops next time."),
           ("The pin will not go back in.","Check the knuckles are lined up, with the door in the same position. Wiggle the door slightly, then push the pin down and tap it gently."),
           ("The door sags or catches on the frame after I put the pin back.","The hinge screws may be loose. Tighten them with a screwdriver, but do not overtighten."),
           ("The squeak is back after a few weeks.","Oil it again. A hinge that dries out quickly may be worn, and may need a new pin or hinge.")],
  time="About 25 minutes", difficulty="Medium",
  images={1:"1",3:"4",5:"5",7:"7",8:"8",9:"9"}, alts_file="hinge_alts.json")
