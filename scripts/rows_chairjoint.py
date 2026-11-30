import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from rowlib import set_row
steps = [
 "Put the chair upside down on a soft blanket. Hold the legs and rungs one at a time and try to rock each one. The part that moves at its joint is the loose one.",
 "Mark how the parts fit together. Draw a pencil line across the leg and the rung, so you can line them up again the same way round.",
 "Rock the joint gently from side to side and pull the parts apart. If it is stiff, tap it with a rubber mallet. Do not force it, or you may split the wood.",
 "Scrape the old glue off both parts with a scraper or sandpaper until you see bare wood. Wipe away the dust, and make sure both parts are dry.",
 "Fit the joint together without glue. It should be snug and line up with your pencil marks. If it rattles or has a gap, stop and see \"If it did not work\" before gluing.",
 "Apply a thin, even layer of wood glue to both parts of the joint, the peg-shaped end and inside the hole. Too much glue makes the joint hard to close.",
 "Push the joint together, lining up the pencil marks. Wipe off any glue that squeezes out with a damp cloth before it dries.",
 "Clamp the joint firmly, with a scrap of wood between the clamp and the chair so it does not dent. Tighten gently until the joint is closed.",
 "Check the chair is square while the glue is still wet. Measure both diagonals of the seat frame. They should be the same length. Adjust the clamps if not.",
 "Leave the glue to dry fully, for the time given on the packet. Do not sit on the chair until then.",
 "Remove the clamps and rub off any dried glue. Push and rock the joint to check it does not move before you use the chair.",
]
assert all(len(s) < 230 for s in steps), [(i+1,len(s)) for i,s in enumerate(steps) if len(s)>=230]
set_row("re-glue-chair-joint", steps,
  tools=["Wood glue","Clamps","Scraper or sandpaper","Rubber mallet","Damp cloth","Pencil","Old blanket","Tape measure (to check the chair is square)"],
  safety=["Do not sit on the chair until the glue has dried and the joint feels firm. A weak joint can collapse and injure you.",
          "Keep glue away from children, and wash it off your skin. Ventilate the room while you work.",
          "Keep your fingers clear of the clamp jaws when you tighten them.",
          "Do not force joints apart, because wood can split and leave sharp splinters. Wear gloves if the wood is rough."],
  trouble=[("The joint will not come apart.","Rock it gently side to side. If it is stiff, tap it with a rubber mallet, but do not force it or you may split the wood."),
           ("The joint is too loose after cleaning.","Do not just add more glue. Wrap a thin strip of wood veneer round the peg, glue it on, and let it dry, or take the chair to a furniture repairer."),
           ("The chair is not square after clamping.","Check it while the glue is still wet and adjust the clamps. Both diagonals of the seat frame should be the same length."),
           ("Glue has squeezed out of the joint.","Wipe it off straight away with a damp cloth. Dried glue can stop stain or varnish from taking."),
           ("The joint works loose again.","The peg or hole is probably worn. Take the chair apart and try a tighter fit, or ask a repairer."),
           ("There is a crack in the wood.","Do not sit on the chair. Glue the crack, clamp it and leave it to dry. If it is a leg or a back post, ask a repairer.")],
  time="About 30 minutes, plus glue drying time", difficulty="Medium",
  images={1:"1",2:"2",3:"3",4:"4",5:"5",6:"6",8:"8",9:"7"}, alts_file="chairjoint_alts.json")
