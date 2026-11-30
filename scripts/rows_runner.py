import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from rowlib import set_row
steps = [
 "With the drawer still in, slide it in and out slowly and listen. Rest a hand on the cabinet and feel for scraping. Work out which side or runner makes the noise.",
 "Empty the drawer and pull it fully out. Wooden runners usually lift out. Metal slides have a small lever on each side: press them in turn and the drawer comes free.",
 "Lift the drawer clear of the cabinet and put it somewhere safe, such as on a towel. Keep a hand under it, because it can be heavy.",
 "Clean the dust and grit from the runners with a dry cloth. Use a vacuum cleaner with a nozzle in the corners and along the rails.",
 "Check the screws holding the runners or slides to the cabinet. Tighten any that are loose with a screwdriver that fits. Stop when snug.",
 "On wooden runners, rub a candle along the top and sides of each runner until you see a thin line of wax. Wax makes wood glide.",
 "On metal slides, spray a small amount of silicone spray along the moving parts. Wipe off any extra with a cloth. Do not use oily sprays on wooden runners.",
 "Refit the drawer. Line it up with the runners, with the slides straight, and push it in until the slides click into place.",
 "Open and close the drawer several times to spread the wax or spray. Listen to check the squeak has gone.",
]
assert all(len(s) < 230 for s in steps), [(i+1,len(s)) for i,s in enumerate(steps) if len(s)>=230]
set_row("fix-squeaky-drawer-runner", steps,
  tools=["Wax candle or silicone spray","Dry cloth","Screwdriver","Vacuum cleaner (optional)","Old towel"],
  safety=["Avoid oil-based sprays on wooden runners, as they attract dust.",
          "Drawers can be heavy. Empty the drawer first and keep a hand under it when you lift it out.",
          "Use silicone spray in a ventilated area, and do not spray it near flames. Keep it off floors, because it makes them slippery.",
          "Keep your fingers out of the runner slots and clear of the slides when you push the drawer back in."],
  trouble=[("I cannot get the drawer out.","On metal slides, press the small release lever on each side. Wooden runners usually lift out."),
           ("The drawer still squeaks after waxing.","Clean the dust and grit from the runners again. Check for loose screws and tighten them."),
           ("The drawer will not click back into place.","Line it up with the runners and push it in until the slides click. Check that the runners are not bent."),
           ("The runners are dirty or oily.","Do not use oil on wooden runners, because it attracts dust. Wipe them clean and use a candle."),
           ("The drawer sticks rather than squeaks.","Rub a candle along the runners. If it still sticks, the wood may have swelled, so check for damp and see the guide on sticking drawers."),
           ("A runner or slide is bent or cracked.","Do not force the drawer. A damaged slide needs replacing. Take the old one to a hardware shop to match it.")],
  time="About 20 minutes", difficulty="Easy",
  images={1:"2",2:"1",4:"3",5:"4",6:"5",7:"6",8:"7"}, alts_file="runner_alts.json")
