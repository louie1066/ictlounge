import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from rowlib import set_row
steps = [
 "Open a window and put on rubber gloves. Silicone and methylated spirits can irritate skin, and the room needs fresh air. Put an old towel under your knees so you can kneel comfortably.",
 "Fill the bath with cold water, about as full as it would be for a bath. The weight opens the gap to its widest. Keep it full until the sealant has set, so the new seal is never stretched.",
 "Cut along both edges of the old sealant, once against the wall and once against the bath, using a craft knife. Keep the blade pointing away from your body and hands, and do not scratch the bath or tiles.",
 "Peel the old sealant out in strips. Rub off any bits left behind with a plastic scraper or an old plastic card. Metal scrapers can scratch the bath.",
 "Wipe the joint with a cloth and a little methylated spirits to remove soap and grease. Keep it away from flames, heaters and cigarettes. Then leave it until the joint is completely dry.",
 "Run masking tape along the wall and along the bath rim, so the bare joint is about 5 mm wide in the middle. Press the tape down well, so no silicone can creep under it.",
 "Cut the tip of the nozzle at an angle, so the hole is about as wide as the gap. Make it small, because you can always cut more off. Load the cartridge into the sealant gun.",
 "Hold the gun at an angle and squeeze a steady bead along the joint in one pass, moving at an even speed. Fill the gap fully, without stopping in the middle.",
 "Smooth the bead straight away. Wipe a wet gloved finger or a smoothing tool once along it with light pressure, so it forms a neat curve. Wipe off any extra silicone with a cloth.",
 "Pull the tape off slowly while the silicone is still wet, pulling it away from the bead at an angle. If the silicone has started to skin over, cut gently along the tape edge first.",
 "Leave the bath full and untouched until the sealant has set, for the time printed on the cartridge, often 24 hours. Do not use the bath or shower, and keep the room ventilated.",
 "Let the water out slowly. Check the seal all the way along. It should be smooth, joined to both the wall and the bath, with no gaps or bubbles. Redo any bad part.",
]
assert all(len(s) < 230 for s in steps), [(i+1,len(s)) for i,s in enumerate(steps) if len(s)>=230]
set_row("seal-bath-with-silicone", steps,
  tools=["Mould-resistant silicone sealant","Sealant gun","Craft knife","Masking tape","Silicone smoothing tool","Methylated spirits","Cloth","Rubber gloves","Plastic scraper or old plastic card","Old towel"],
  safety=["Ventilate the room by opening a window. Silicone and methylated spirits give off fumes.",
          "Wear rubber gloves, because silicone and methylated spirits can irritate skin. Wash off any silicone that gets on your skin.",
          "Methylated spirits is flammable. Keep it away from flames, heaters and cigarettes, and close the bottle after use.",
          "Craft knife blades are very sharp. Cut away from your body and hands, and retract or cover the blade after use.",
          "Keep the bath filled until the sealant has cured so the seal is not stretched.",
          "Do not use the bath or shower until the sealant has cured for the time printed on the cartridge, often 24 hours."],
  trouble=[("The old sealant will not come off.","Cut along both edges again with the craft knife and peel it away in strips. Clean off any residue with methylated spirits."),
           ("The bead is lumpy or uneven.","Smooth it straight away with a wet gloved finger or a smoothing tool. Peel the tape off before the silicone starts to skin over."),
           ("The new sealant has gaps or comes away.","The joint was probably damp or dirty. Cut it out and start again, making sure it is clean and fully dry."),
           ("There are signs of mould under the sealant.","Cut out the sealant and clean the joint well. Let it dry fully before you seal it again."),
           ("Silicone has smeared on the bath or tiles.","Wipe it off at once with a dry cloth. If it has dried, rub it off with a plastic scraper and methylated spirits."),
           ("The sealant skinned over before I smoothed it.","Do not rework it. Let it set, cut it out and start that section again with a smaller length at a time.")],
  time="About 1 hour, plus 24 hours to set", difficulty="Hard",
  images={2:"2",3:"3",5:"5",6:"6",7:"7",8:"8",9:"9",10:"10",11:"11",12:"12"}, alts_file="bath_alts.json")
