import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from rowlib import set_row
steps = [
 "Clear a space on the floor and lay down a blanket or flat cardboard, to protect the parts and the floor. Ask someone to help you if the unit is tall.",
 "Unpack the parts and check them against the parts list. Sort the screws, dowels, cam locks and other fixings into bowls or cups and count them. Tell the shop if any are missing.",
 "Read all the instructions once before you start. Note which way each panel faces, which holes line up, and which edges are the front.",
 "Follow the steps in order. Tap the dowels, which are small wooden pegs, into the holes with a rubber mallet. Fit screws only loosely for now.",
 "Fit the cam locks as shown. A cam lock is a round metal fixing in one panel that grips a bolt in the other. Turn it with a screwdriver until its arrow points at the bolt.",
 "Build the frame and measure corner to corner both ways. Both diagonals should be the same length. If not, loosen the screws a little and push the frame square.",
 "When the frame is square, tighten all the screws fully. Check that every cam lock arrow points at its bolt, and do not turn them further.",
 "Fit the back panel, if there is one, with the nails or screws supplied at even spacing. The back panel helps keep the unit square.",
 "Stand the unit up, with help if it is tall. Put it where you want it, and put the spirit level on a shelf. Adjust the feet, or add shims, until the bubble sits in the middle.",
 "Before you drill, check the wall with a cable and pipe detector, if you have one. Do not drill if it beeps or flashes, or if you are not sure what is behind the wall.",
 "Fix the unit to the wall with the anti-tip bracket supplied. Use wall plugs and screws that suit your wall type. This stops tall shelves tipping onto someone.",
 "Load the shelves with the heaviest things at the bottom. Do not overload the shelves, and check the weight limit in the instructions.",
]
assert all(len(s) < 230 for s in steps), [(i+1,len(s)) for i,s in enumerate(steps) if len(s)>=230]
set_row("assemble-flat-pack-shelves", steps,
  tools=["Screwdriver","Rubber mallet","Spirit level","Tape measure","Wall plugs and screws that suit your wall","Drill (for fixing to the wall)","Cable and pipe detector","Blanket or cardboard","Small bowls or cups"],
  safety=["Fix tall shelves to the wall to prevent them tipping over, especially if children are around. Check the instructions for your model.",
          "Before you drill into a wall, check for pipes and cables, with a pipe and cable detector if you have one. If you are not sure, do not drill. Do not drill above, below or beside sockets and switches.",
          "Wear eye protection and a dust mask when drilling.",
          "Do not climb on the unit, and do not overload the shelves. Put heavy things at the bottom.",
          "Ask someone to help you lift and stand up a tall unit, so it cannot fall on you.",
          "Keep small parts such as screws, dowels and cam locks away from young children and pets."],
  trouble=[("The frame is not square.","Measure both diagonals. They should be the same length. Loosen the screws a little and adjust."),
           ("A screw or dowel does not fit.","Do not force it. Check the instructions to see whether the panel is the wrong way round or the wrong way up."),
           ("The unit wobbles on the floor.","Check it with a spirit level and adjust the feet, or add shims until it is level."),
           ("The wall plugs do not hold.","Use wall plugs and screws that suit your wall type, and always fix tall shelves to the wall."),
           ("A cam lock will not turn or does not grip.","Check the bolt is screwed in fully and the arrow is facing the bolt hole before you turn it. Do not force it."),
           ("I have a part left over or one is missing.","Do not use the unit until you know where the part belongs. Check the parts list and contact the shop for a replacement.")],
  time="About 1 to 2 hours", difficulty="Medium",
  images={1:"1",2:"2",4:"3",5:"4",6:"5",8:"6",9:"7",10:"8",11:"9"}, alts_file="shelves_alts.json")
