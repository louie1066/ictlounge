import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from rowlib import set_row
steps = [
 "Stand the table on a flat floor and push the top gently from side to side. Watch each leg to see which one moves at the joint. That is the leg you will fix.",
 "Empty the table. Turn it upside down on a soft blanket, so you can reach the leg joint without scratching the top. Ask someone to help if it is heavy.",
 "Look at how the leg is fixed. It may be held by a metal bracket or a bolt, or it may be joined straight to the table with a glued wooden dowel, a small round peg.",
 "If there is a bracket or bolt, tighten its screws or bolt clockwise with a screwdriver or spanner that fits. Stop when snug. If the leg is now firm, you are finished.",
 "If a screw just spins, the wood is worn. Dip wooden cocktail sticks in glue and push them into the hole. Let it dry, snip them flush, and fit the screw into the solid wood.",
 "For a glued joint, mark the leg and the table with matching pencil lines across the joint. This lets you put the leg back the same way round.",
 "Twist the leg gently and ease it out of the table. Do not force it. If it will not move, look for a hidden bolt or bracket that you missed and remove that first.",
 "Scrape the old glue off both surfaces with a scraper or a screwdriver blade until you see clean wood. Brush off the dust, and clean the dowel hole too.",
 "Fit the leg back in without glue. It should slide in snugly and line up with your pencil marks. If it is very loose, see \"If it did not work\" before you glue.",
 "Put a thin, even layer of wood glue on both surfaces, and a little inside the dowel hole. Push the leg in, lining up the pencil marks.",
 "Clamp the joint, with a scrap of wood between the clamp and the leg so it does not dent. Tighten until a little glue squeezes out, and wipe that off with a damp cloth.",
 "Leave the glue to dry for the time printed on the packet. Do not stand the table up, or put any weight on it, until then.",
 "For extra strength, screw a metal corner brace across the joint, between the leg and the underside of the table top. Then stand the table up and test it.",
]
assert all(len(s) < 230 for s in steps), [(i+1,len(s)) for i,s in enumerate(steps) if len(s)>=230]
set_row("fix-loose-table-leg", steps,
  tools=["Screwdriver","Wood glue","Clamps","Pencil","Scraper","Damp cloth","Wooden cocktail sticks (for worn screw holes)","Old blanket","Corner brace (optional)"],
  safety=["Lift and turn a heavy table with a helper, and lift with your legs, not your back.",
          "Keep the table on a stable floor while the glue dries, and do not put weight on it.",
          "Wood glue can irritate eyes and skin. Keep it away from children, wash it off your skin, and ventilate the room.",
          "Keep your fingers clear of the clamp jaws when you tighten them.",
          "Do not use a table with a loose or cracked leg, because it can collapse."],
  trouble=[("The screws or bolts just spin.","The wood is worn. Repair the holes with glue and wooden cocktail sticks or a dowel, then refit the screws."),
           ("The leg will not come out.","Do not force it. Check whether a bracket or bolt is holding it, and take that off first."),
           ("The leg is still wobbly after gluing.","The glue may not have been clamped long enough. Check the packet for the drying time and add a corner brace for extra support."),
           ("Glue has squeezed out onto the table.","Wipe it away straight away with a damp cloth, before it dries."),
           ("The leg is very loose in the hole.","Do not glue it yet. The hole is worn, so a thin strip of wood or veneer glued round the dowel may help, or take it to a furniture repairer."),
           ("The table is not level after the repair.","Check the leg was put back the same way round, lined up with your pencil marks, before the glue sets.")],
  time="About 40 minutes, plus glue drying time", difficulty="Medium",
  images={1:"1",2:"2",3:"3",4:"4",5:"5",6:"6",7:"7",8:"8",10:"9",11:"10",13:"11"}, alts_file="tableleg_alts.json")
