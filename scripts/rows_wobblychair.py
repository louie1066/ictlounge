import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from rowlib import set_row
steps = [
 "Turn the chair upside down on a soft blanket, so you can reach every joint without scratching the chair or the floor.",
 "Hold each leg and rung and push and twist it. Put a piece of tape on any joint that moves. Look for gaps or old cracked glue at each joint.",
 "Tighten every screw and bolt with a screwdriver or Allen key that fits exactly. Turn clockwise until snug, and stop as soon as it feels firm, because too much force strips the thread.",
 "Check the corner braces under the seat. These are small triangular pieces of wood or metal in the inner corners. Make sure their screws are tight and not pulled out of the wood.",
 "Stand the chair on a flat floor and press down on each corner of the seat in turn. If it rocks, one leg is shorter than the others, or it is standing on a bump.",
 "Fix a short leg by sticking a felt pad under it, or by turning the adjustable foot if the leg has one. Test again until the chair no longer rocks.",
 "If a joint still moves when you push it, it needs gluing. Follow the guide on re-gluing a chair joint, and do not sit on the chair until it is repaired.",
 "Sit down gently to test it. Then lean your weight from side to side and back and forwards to check there is no wobble or creaking.",
 "Check the screws again after a week, because new joints can settle and loosen a little.",
]
assert all(len(s) < 230 for s in steps), [(i+1,len(s)) for i,s in enumerate(steps) if len(s)>=230]
set_row("tighten-wobbly-chair", steps,
  tools=["Screwdriver","Allen keys","Felt pads","Wood glue (if a joint is loose)","Old blanket","Tape"],
  safety=["Do not sit on the chair until all its joints are tight. A chair that gives way can cause a bad fall.",
          "Never stand on a chair that is wobbly, damaged or has a cracked leg.",
          "Do not over-tighten screws and bolts. Too much force can split the wood or strip the thread.",
          "Keep children and anyone heavy off the chair if you are unsure it is safe."],
  trouble=[("The screw just keeps spinning.","The thread is stripped. Use a longer screw, or fill the hole with glue and wooden cocktail sticks, let it dry, and refit the screw."),
           ("The chair still rocks.","One leg may be shorter than the others. Stick a felt pad under it, or adjust the foot if it has one."),
           ("A joint still moves when I push it.","The joint needs gluing. Follow the guide on re-gluing a chair joint, and do not sit on the chair until it is repaired."),
           ("It wobbles again after a week.","Check all the screws again, because new joints can settle."),
           ("The chair creaks when I lean.","Look for a joint that moves slightly, and tighten or glue it. A little candle wax rubbed on a rubbing joint can stop a squeak."),
           ("A leg is cracked.","Do not sit on the chair. Ask a furniture repairer, or replace the chair.")],
  time="About 20 minutes", difficulty="Easy",
  images={1:"1",2:"2",3:"3",4:"4",5:"5",6:"6"}, alts_file="wobblychair_alts.json")
