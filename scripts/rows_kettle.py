import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from rowlib import set_row
steps = [
 "Unplug the kettle at the wall and take it off its base. Wait until the outside feels cold to the touch. Empty out any water.",
 "Look inside with the lid open. The white or grey crust, mostly on the bottom around the heating element, is limescale. It is hard water leaving a deposit.",
 "Check the instruction booklet or the maker's website. Some makers say not to use vinegar and suggest citric acid instead. If yours does, use the citric acid and follow their quantities.",
 "Pour in white vinegar and the same amount of cold water, about 1 part to 1 part. Fill to about half way and never above the MAX line.",
 "Put the kettle back on its base, plug it in and switch it on. Let it boil, then switch it off at the wall. Open a window, because the vinegar smell is strong.",
 "Unplug the kettle again. Leave the hot mixture inside for about 1 hour. The acid slowly softens the limescale.",
 "Pour the mixture down the sink slowly, with the spout pointing away from you. It is still warm, so keep your hands clear of the spout.",
 "Look at the bottom. Wipe off any remaining crust gently with a soft cloth or a soft brush. Do not use anything metal on the heating element, because it can damage it.",
 "If the spout has a removable filter, lift it out and scrub it with an old toothbrush. Rinse it, then push it back in.",
 "Fill the kettle to the MAX line with fresh cold water, boil it and pour the water away. Do this twice to get rid of the vinegar smell and taste.",
 "Wipe the outside and the lid with a damp, soft cloth. Do not let water run onto the base, the plug or the cord. Dry the kettle with a cloth.",
 "Repeat every 1 to 3 months if you live in a hard-water area. You will know it is time when you see flakes in your tea or the water takes longer to boil.",
]
assert all(len(s) < 230 for s in steps), [(i+1,len(s)) for i,s in enumerate(steps) if len(s)>=230]
set_row("descale-kettle", steps,
  tools=["White vinegar","Water","Soft cloth","Soft brush or old toothbrush"],
  safety=["Unplug the kettle before you clean it, and let it cool completely before you start.",
          "Keep the base, plug and cord dry. Never put the kettle or its base in water.",
          "Never switch the kettle on with nothing in it, and never fill it above the MAX line.",
          "Take care when you empty hot vinegar water. Pour slowly, away from you, and keep your face back from the steam.",
          "Do not mix vinegar with other cleaning products, especially bleach, because they can give off harmful fumes.",
          "Follow the maker's advice if it says not to use vinegar. Citric acid is a common alternative."],
  trouble=[("The kettle still tastes of vinegar.","Fill it with fresh water, boil it and throw the water away. Repeat once more. Leave the lid open to air afterwards."),
           ("There is still scale after the soak.","Repeat the whole process, then loosen the scale with a soft cloth or brush. Do not use anything metal on the element."),
           ("The maker says not to use vinegar.","Use citric acid instead, following the maker's instructions, or use a descaler made for kettles."),
           ("The spout filter is blocked.","Take it out and clean it with an old toothbrush under running water."),
           ("The kettle has a hidden heating element and I cannot see the bottom.","Follow the same steps. The vinegar mixture still reaches it. Wipe the visible walls only and rinse twice."),
           ("The kettle smells strange after the rinse.","Boil fresh water once more, leave it to cool, throw it away and leave the lid open for an hour to dry.")],
  time="About 1 hour and 30 minutes, mostly waiting", difficulty="Easy",
  images={1:"1",2:"2",4:"4",5:"5",6:"6",7:"7",8:"8",9:"9",10:"10",11:"11"}, alts_file="kettle_alts.json")
