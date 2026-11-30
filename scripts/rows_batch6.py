"""v121 batch 6: rewrite five bike rows in guides.csv (adjust-bike-brakes, adjust-bike-gears, lubricate-bike-chain, change-bike-inner-tube, lock-bike-securely)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from rowlib import set_row


def go(gid, steps, **kw):
    bad = [(i + 1, len(x)) for i, x in enumerate(steps) if len(x) >= 230]
    assert not bad, (gid, bad)
    set_row(gid, steps, **kw)


# ---- adjust-bike-brakes
go("adjust-bike-brakes", [
 "Find out which brakes you have. Rim brakes have two rubber pads that squeeze the metal rim of the wheel. Disc brakes have a metal disc near the wheel centre. These steps cover rim brakes only. For disc brakes, see a bike shop.",
 "Turn the bike upside down, resting on its saddle and handlebars, or use a bike stand. This lets you spin the wheels and see the brakes clearly.",
 "Look at the brake pads. Each pad has thin grooves cut into the rubber. These wear grooves show how much rubber is left.",
 "If the grooves are worn away, or a pad is hard, cracked or has grit stuck in it, replace the pads before doing anything else. If you are not sure how, ask a bike shop.",
 "Wipe the braking surface of each rim, the flat metal side where the pads squeeze, with a clean cloth. Oil or grease on the rim stops the brakes working.",
 "Squeeze the brake lever gently and look at where the pad meets the rim. The whole pad should hit the metal rim, not the tyre above it and not below the rim.",
 "Squeeze the lever and see how close it gets to the handlebar. If it comes close before the brakes grip, there is slack in the cable.",
 "Take up the slack with the barrel adjuster, the small ribbed barrel where the cable leaves the lever. Turn it a quarter turn anticlockwise.",
 "Squeeze the lever again after each quarter turn. Stop turning as soon as the lever grips firmly with a clear gap left between it and the handlebar.",
 "Spin the wheel and check that neither pad rubs the rim. If one pad touches, turn the small centring screw on the brake, if it has one, a quarter turn at a time until both pads sit evenly either side of the rim.",
 "If a pad needs moving, loosen its pad bolt with an Allen key just enough for the pad to move. Do not loosen the cable clamp bolt for this.",
 "Move the pad so it sits about 1 to 2 mm from the rim, with its whole face on the metal. Turn it slightly toed in, so its front edge touches the rim a moment before the back edge.",
 "Hold the pad in position, by hand or with a helper squeezing the lever, and tighten the pad bolt firmly. Check that the pad has not moved.",
 "If the lever still pulls too far, loosen the cable clamp bolt. Pull the cable through a little with pliers while the pads are close to the rim, then tighten the bolt firmly.",
 "Squeeze each lever hard with the bike stationary. The lever must stop well before it touches the handlebar. Spin each wheel to check nothing rubs, then test both brakes at low speed somewhere safe before riding.",
 ],
 tools=["Allen keys", "Screwdriver", "Clean cloth", "Pliers (to pull the cable through)"],
 safety=["Do not ride until both brakes stop the bike evenly. Check both brakes, not only the one you adjusted.",
         "Replace worn pads. Do not ride on pads with no grooves left.",
         "Make sure the pad bolts are fully tight, because a loose pad can slip onto the tyre.",
         "Keep oil, grease and lubricant off the rims and pads, or the brakes will not grip.",
         "These steps are for rim brakes. If your bike has disc brakes, or you are unsure, take it to a bike shop."],
 trouble=[("The lever still pulls too far.", "Turn the barrel adjuster a quarter turn at a time. If that is not enough, loosen the cable clamp bolt, pull the cable through a little and tighten it firmly."),
          ("A pad rubs on the rim or the tyre.", "Loosen the pad bolt just enough to move the pad, set it 1 to 2 mm from the rim, and tighten the bolt firmly. Do not ride until it is tight."),
          ("The brakes squeal or do not grip.", "Wipe the rims with a clean cloth. Oil or grease stops the brakes working. Replace pads that are worn, hard or cracked."),
          ("One pad touches the rim all the time.", "Turn the small centring screw a quarter turn at a time until both pads sit evenly, and spin the wheel to check."),
          ("The pad hits the tyre or sits below the rim.", "Loosen the pad bolt, move the pad so the whole pad meets the metal rim, then tighten the bolt firmly."),
          ("My bike has disc brakes.", "These steps are for rim brakes. Take the bike to a bike shop.")],
 time="About 30 minutes", difficulty="Hard",
 images={1: "1", 3: "3", 6: "6", 8: "7", 10: "9", 12: "11", 14: "13"}, alts_file="brakes_alts.json")

# ---- adjust-bike-gears
go("adjust-bike-gears", [
 "Check before you adjust. The rear wheel must be fitted straight, the chain clean and oiled, and the gear cable not frayed or kinked.",
 "Look at the derailleur, the mechanism at the back wheel that moves the chain between the sprockets. The picture at the top of this guide shows where it is. If it looks bent, stop and take the bike to a bike shop.",
 "Lift the rear wheel off the ground, using a bike stand or by turning the bike upside down on its saddle and handlebars. You need to turn the pedals by hand while changing gear.",
 "Using the right-hand shifter, change gear while turning the pedals until the chain is on the smallest rear sprocket, the smallest of the toothed wheels on the back wheel. Listen for rubbing or a noisy chain.",
 "Shift up one gear, to the next bigger sprocket, while turning the pedals. If the chain is slow to move, or does not move, the cable is too loose.",
 "If the chain moves but then rattles or jumps toward the next sprocket, the cable is too tight.",
 "Turn the barrel adjuster, the small ribbed barrel where the gear cable meets the derailleur or the shifter, a quarter turn anticlockwise to tighten the cable, or clockwise to loosen it. Turn it only a quarter turn at a time.",
 "Shift slowly through all the gears and back again after each turn. Each shift should be quick and quiet, with no rubbing or skipping. Repeat steps 5 to 7 until it does.",
 "Only if the chain can fall off the smallest sprocket or the biggest sprocket, set the limit screws on the derailleur, marked H and L. Turn the one for that side clockwise a quarter turn at a time. If unsure, ask a bike shop.",
 "If the barrel adjuster runs out of range, set it back to about the middle of its range, then do the next steps.",
 "Shift to the smallest sprocket, then loosen the cable clamp bolt on the derailleur with an Allen key.",
 "Pull the gear cable taut by hand, then tighten the cable clamp bolt firmly. Fine-tune with the barrel adjuster, as in steps 4 to 8.",
 "Put the wheel back on the ground and ride slowly somewhere safe. Change gear while pedalling lightly, and check every gear works before you go any further.",
 ],
 tools=["Allen keys", "Small screwdriver (for the limit screws)", "Clean cloth"],
 safety=["Make small adjustments, a quarter turn at a time.",
         "Set the H and L limit screws before riding if the chain can fall off the smallest or biggest sprocket. A chain in the spokes can lock the wheel and throw you off.",
         "Keep fingers away from the chain and sprockets when turning the pedals.",
         "If the derailleur is bent or the cable is frayed, do not ride. Take the bike to a bike shop."],
 trouble=[("The chain is slow to move to a bigger sprocket.", "The cable is too loose. Turn the barrel adjuster a quarter turn anticlockwise and test again."),
          ("The chain rattles or jumps towards the next sprocket.", "The cable is too tight. Turn the barrel adjuster a quarter turn clockwise and test again."),
          ("The chain can fall off the smallest or biggest sprocket.", "Set the H and L limit screws a quarter turn at a time before you ride. A chain in the spokes can lock the wheel."),
          ("The barrel adjuster has run out of range.", "Set it back to about the middle, loosen the cable clamp bolt, pull the cable taut, tighten the bolt, then fine-tune with the barrel adjuster."),
          ("The derailleur looks bent or the cable is frayed.", "Stop and take the bike to a bike shop. Do not ride it until it is fixed.")],
 time="About 30 minutes", difficulty="Hard",
 images={4: "4", 7: "6", 9: "9", 12: "12"}, alts_file="gears_alts.json")

# ---- lubricate-bike-chain
go("lubricate-bike-chain", [
 "Get your supplies: bike chain lubricant, clean rags and, if the chain is very dirty, degreaser. Wear disposable gloves, because degreaser and lubricant can irritate skin.",
 "Lift the rear wheel off the ground with a bike stand, or lean the bike so the pedals turn freely.",
 "Shift onto the smallest rear sprocket, the outermost of the toothed wheels on the back wheel. Turn the pedals forwards and change gear with the right-hand shifter.",
 "Hold a clean rag around the chain and turn the pedals backwards. This wipes off loose dirt.",
 "If the chain is very dirty or sticky, clean it with degreaser, following the label, then wipe it and let it dry.",
 "Choose a lubricant made for bike chains. Do not use general-purpose oil. Use a thicker \"wet\" lubricant for damp or wet weather and a lighter \"dry\" lubricant for dry weather.",
 "Before you start, keep lubricant away from the brake pads, rims, tyres and any disc brake rotors. They must stay clean and dry.",
 "Apply one drop of lubricant to each roller, the small wheel inside each link, while turning the pedals slowly backwards.",
 "Keep going until you have been once all the way round the chain, so every roller has a drop.",
 "Let the lubricant soak in for about 5 minutes.",
 "Hold a clean rag round the chain and turn the pedals backwards to wipe off the excess. The outside of the chain should feel almost dry, because extra lubricant only collects dirt.",
 "Shift through the gears to check the chain runs smoothly and quietly. Repeat every few weeks, and after riding in the wet.",
 ],
 tools=["Bike chain lubricant", "Clean rags", "Degreaser (if the chain is very dirty)", "Disposable gloves"],
 safety=["Keep loose clothing, laces and fingers clear of the chain and sprockets when turning the pedals.",
         "Keep lubricant off brake pads, rims, tyres and disc rotors, or the brakes will not work properly.",
         "Degreaser and chain lubricant can irritate skin. Read the label, wear gloves and keep them away from children."],
 trouble=[("The chain is still noisy.", "Wipe it clean and lubricate it again. If it is very dirty, clean it with degreaser first."),
          ("The chain is black and sticky.", "There was too much lubricant. Wipe off the excess and clean the chain with degreaser."),
          ("I got lubricant on the brakes.", "Wipe it off straight away with degreaser. Check that the brakes grip well before you ride, and replace the pads if they are contaminated."),
          ("The gears skip or jump.", "The chain may be worn or the gears may need adjusting. Ask a bike shop to check.")],
 time="About 15 minutes, plus 5 minutes soaking", difficulty="Easy",
 images={3: "2", 4: "3", 7: "10", 8: "6"}, alts_file="chain_alts.json")

# ---- change-bike-inner-tube
go("change-bike-inner-tube", [
 "Check the size printed on the side of the tyre, such as 700 x 25c, and look at your valve. A thin valve with a small nut at the tip is Presta. A wide valve like a car tyre valve is Schrader. Buy a spare tube that matches both.",
 "Collect your tools: the new tube, 2 or 3 tyre levers, a pump, a rag or gloves, and a spanner or Allen key if the wheel is held by nuts.",
 "Turn the bike upside down, resting on the saddle and handlebars, or use a stand.",
 "Release the brake so the tyre can pass between the pads. Most rim brakes have a small release lever on the brake arm, and some have one at the brake lever.",
 "For a rear wheel, shift the chain onto the smallest rear sprocket first. Turn the pedals while changing gear.",
 "Open the quick-release lever, or loosen the nuts with a spanner. If the wheel will not drop out, unscrew the small nut on the other side of the quick-release a little.",
 "Lift the wheel out of the frame. For a rear wheel, the chain slips off the sprocket and rests on the frame, so do not force it.",
 "Let all the air out of the tube. For a Presta valve, unscrew the small nut at the tip and press it. Unscrew the locking ring too if the valve has one.",
 "Push the tyre edge in towards the middle of the rim all round to loosen it. Then hook a tyre lever under the edge of the tyre and lever it over the rim by pushing the handle down.",
 "Hook a second lever a few centimetres away and lever it over the rim. Then slide it round until one side of the tyre is off the rim.",
 "Pull out the old tube, starting away from the valve. Push the valve out of its hole last.",
 "Find what caused the puncture. Run your fingers carefully round the inside of the tyre for thorns or glass, and check the outside. Check the rim tape, the strip covering the spoke holes, is in place.",
 "Put a little air in the new tube, just enough to give it shape. This helps stop it twisting.",
 "Push the valve through the hole in the rim first. Then tuck the tube inside the tyre all the way round.",
 "Push the tyre edge back onto the rim with your thumbs, starting at the valve and working both ways. Finish opposite the valve. Do not use a lever, which can pinch the tube.",
 "Check that no tube is trapped under the tyre edge. Push the valve gently up into the tyre, and look all the way round both sides of the rim.",
 "Pump the tyre to the pressure printed on its side. Check the tyre sits evenly all the way round the rim.",
 "Refit the wheel, with the chain on the smallest sprocket for a rear wheel. Tighten the nuts or close the quick-release lever firmly.",
 "Close the brake release.",
 "Spin the wheel to check it runs straight. Squeeze the brakes to check they work, and test with a short, slow ride.",
 ],
 tools=["Spare inner tube of the right size and valve type", "Tyre levers (2 or 3)", "Pump", "Spanner or Allen key if the wheel has nuts", "Rag or gloves"],
 safety=["A loose wheel or faulty brakes can cause a crash. Before you ride, check the wheel is fully tight in the frame, the brakes are working and the tyre pressure is right.",
         "Do not pump above the maximum pressure printed on the tyre.",
         "Keep fingers away from the chain and sprockets, and take care with sharp thorns or glass inside the tyre.",
         "If you are not sure, have a bike shop check it."],
 trouble=[("The tyre will not come off the rim.", "Push the tyre edge in towards the middle of the rim all round first. Then hook a tyre lever under the edge, lift it over the rim, and slide a second lever a few centimetres along."),
          ("The new tube is pinched under the tyre.", "Let the air out and push the tyre edge back with your thumbs, then check that no tube is trapped. Do not use a lever to finish."),
          ("The new tube goes flat quickly.", "Something may still be in the tyre. Check the inside of the tyre and the rim tape for thorns or glass."),
          ("The wheel does not run straight.", "Take it out and refit it, with the chain on the smallest sprocket for a rear wheel. Do not ride until the wheel is tight and the brakes work."),
          ("The tube will not fit the valve hole.", "Check the valve type matches the hole. A Presta valve is thin and a Schrader valve is wide.")],
 time="About 30 minutes", difficulty="Hard",
 images={1: "1", 4: "4", 6: "6", 9: "9", 12: "12", 14: "14", 16: "16"}, alts_file="tube_alts.json")

# ---- lock-bike-securely
go("lock-bike-securely", [
 "Buy a good lock. A solid D-lock or a heavy chain lock is much stronger than a thin cable lock. As a rule of thumb, a good lock costs about a tenth of what the bike is worth.",
 "Choose a busy, well-lit place that people walk past.",
 "Pick a fixed object, such as a welded bike stand or a strong railing. Avoid poles with removable tops, or small posts the bike could be lifted over.",
 "Stand the bike close to the fixed object, so the frame and the back wheel are next to it and it cannot be pushed or lifted away.",
 "Pass the lock through the back wheel and the frame, and around the fixed object. Fit the lock closely so there is little space for tools.",
 "Keep the lock off the ground, with the keyhole facing down so it is hard to attack. Make sure the lock is fully closed.",
 "Protect the front wheel. Use a second lock, or take the front wheel off and lock it with the frame, if it comes off easily.",
 "Take lights, the saddle bag, a bell and anything else loose with you.",
 "Give the bike a firm tug to check it cannot be lifted or pulled free.",
 "Record the frame number, which is usually stamped under the pedals, and take a photo of the bike. Keep them somewhere safe.",
 "If the bike is stolen, report it to the police straight away with the frame number and photo. Many places have a register for bikes.",
 ],
 tools=["A good D-lock or heavy chain lock", "A second lock for the front wheel (optional)", "Phone for photos"],
 safety=["Do not leave your bike locked in a quiet, dark place overnight if you can avoid it.",
         "Take lights, a bag and anything else loose with you.",
         "Keep the key and any spare keys somewhere safe, away from the bike."],
 trouble=[("The lock does not fit round the frame and the fixed object.", "Choose a thinner object, or a longer lock. Keep the lock close so there is little space for tools."),
          ("I am not sure where to lock the bike.", "Choose a busy, well-lit place and a fixed object such as a welded bike stand."),
          ("The front wheel can be taken.", "Use a second lock, or take the front wheel off and lock it with the frame."),
          ("My bike has been stolen.", "Report it to the police straight away with the frame number and the photo."),
          ("I cannot find the frame number.", "Look on the underside of the frame where the pedals meet it. Check the bike's paperwork or shop receipt if it is not there.")],
 time="About 5 minutes", difficulty="Easy",
 images={3: "3", 5: "5", 6: "6", 7: "7", 10: "9"}, alts_file="lock_alts.json")
