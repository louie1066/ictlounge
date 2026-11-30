"""v123 batch 8: aquarium guides (6) + remove-mould-window-seal."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from rowlib import set_row


def go(gid, steps, **kw):
    bad = [(i + 1, len(x)) for i, x in enumerate(steps) if len(x) >= 230]
    assert not bad, (gid, bad)
    set_row(gid, steps, **kw)


ELEC = ["Unplug the heater and filter at the socket and dry your hands before you put them in the water.",
        "Keep plugs, sockets and cables dry and above the water level.",
        "Use a socket protected by an RCD, and let each cable hang in a loop below the socket so water cannot run along it to the plug."]
HANDS = ["Wash your hands and arms with soap and water afterwards, and do not put your hands in the tank if you have an open cut."]
HEATER = ["Never run a heater out of the water. Switch it off at the socket and let it cool for 15 to 30 minutes before you lift it out."]

go("do-an-aquarium-water-change", [
 "Get your supplies: a gravel siphon (a tube and hose that pulls water out), a clean bucket used only for the aquarium, water conditioner, a thermometer and towels.",
 "Unplug the heater and filter at the socket and dry your hands. A heater left switched on out of the water can crack.",
 "Fill a clean bucket with tap water at about the same temperature as the tank, within 1 to 2 degrees Celsius. Check it with a thermometer.",
 "Add water conditioner to the new water, using the amount on the label for the volume you are adding. It removes chlorine, which is harmful to fish.",
 "Put a towel on the floor. Put the waste bucket on the floor too, lower than the tank, so the water flows down.",
 "If your siphon has a squeeze bulb or pump, put the gravel tube in the tank and the hose end in the waste bucket. Squeeze the bulb several times until water flows through the hose.",
 "No bulb? Sink the tube and hose in the tank until no air is left, cover the hose end with your thumb, lower it into the bucket and let go. Never start a siphon by sucking on the hose.",
 "Push the gravel tube into the gravel. The dirt is lifted up the tube and the clean gravel falls back. Keep the tube away from the fish.",
 "Clean about a third of the gravel each time, so you keep the helpful bacteria that live in it.",
 "Stop when you have taken out 10 to 25 percent of the water.",
 "Pour the new water in slowly, onto a plate or your hand, so the gravel and plants are not blown around.",
 "Plug the filter and heater back in once the water covers them, and check that the filter is running.",
 "Throw away the waste water. Rinse the bucket with plain water only (no soap) and wash your hands and arms.",
 ],
 tools=["Gravel siphon", "Clean bucket used only for the aquarium", "Water conditioner (dechlorinator)", "Thermometer", "Towels"],
 safety=ELEC + ["Never start a siphon by mouth, because tank water carries bacteria."] + HANDS + ["Never use soap or detergent on anything that goes in the tank."] + HEATER,
 trouble=[("The water is cloudy after the change.", "Stirred-up dirt or tiny bubbles are usually the cause, and the water clears within a day. If it stays cloudy for several days, feed less and test the water."),
          ("The fish hide or breathe fast after the change.", "The new water may have been too warm or too cold, or the conditioner was missed. Check the temperature, test the water, and do smaller changes of about 10 percent until the fish settle."),
          ("A fish or plant was pulled into the siphon.", "Pinch the tube closed to stop the flow. Use a siphon with a guard on the end, and keep it away from the fish."),
          ("The siphon will not start.", "Check that the gravel tube is under the water and the hose end is lower than the tank. Squeeze the bulb again, or fill the tube and hose with water first.")],
 time="About 30 minutes", difficulty="Easy",
 images={2: "2", 3: "4", 6: "6", 7: "7", 8: "8", 11: "10"}, alts_file="waterchange_alts.json")

go("cycle-a-new-aquarium", [
 "Place the tank on a strong, level stand away from direct sunlight. Water weighs about 1 kg per litre, so check that the stand and floor can carry the full weight.",
 "Rinse the gravel and decorations in plain tap water. Do not use soap or detergent.",
 "Put the gravel and decorations in the tank, then fill it with tap water. Pour slowly onto a plate so the gravel stays in place.",
 "Add water conditioner, using the amount on the label for the volume of water in the tank.",
 "Fix the stick filter to the tank side so its outflow ruffles the surface (this adds oxygen). Set the heater to 25 °C. Plug in at a socket high up and away from the tank, with each cable in a loop below the socket.",
 "Cycling means growing helpful bacteria in the filter that break down fish waste. The circle below shows how waste turns into ammonia, then nitrite, then nitrate, and how the cycle repeats.",
 "Wear gloves and eye protection. Add an ammonia source made for fishless cycling, by following its instructions, until your test kit reads about 2 ppm (parts per million).",
 "Do not use household cleaning ammonia. It often contains soap or scent, which is not safe for a tank.",
 "Test ammonia, nitrite and nitrate every two or three days and write the results down.",
 "Expect this pattern: ammonia falls first, then nitrite rises and falls, and nitrate appears.",
 "Each time ammonia drops to 0, add the ammonia source again.",
 "The tank is cycled when, 24 hours after an ammonia dose, ammonia and nitrite both read 0 and nitrate is present. This usually takes 4 to 6 weeks.",
 "If nitrate is above about 40 ppm, do a large water change (about half) with conditioned water.",
 "Add your first fish, only a few at a time.",
 ],
 tools=["Liquid test kit (ammonia, nitrite, nitrate)", "Water conditioner (dechlorinator)", "Ammonia product made for fishless cycling", "Thermometer", "Gloves and eye protection"],
 safety=ELEC + ["Never lift or move a tank with water in it."] + HANDS + HEATER
        + ["Fishless-cycling ammonia is a chemical. Wear gloves and eye protection, keep it away from children and pets, and never mix it with bleach or cleaners.",
           "Use only a product made for aquariums, with no soap, perfume or colour added."],
 trouble=[("Nothing seems to change after two weeks.", "Check that the water is about 25 degrees Celsius and the filter runs all the time. Cycling is slower in cool water. Make sure your test kit has not expired."),
          ("The water turns cloudy white in the first week.", "This is usually a harmless bloom of bacteria and it clears by itself. Do not add fish yet."),
          ("Green algae grows quickly.", "Keep the tank out of direct sunlight and limit the light to 6 to 8 hours a day.")],
 time="4 to 6 weeks, with a few minutes of testing every two or three days", difficulty="Medium",
 images={1: "1", 3: "3", 5: "5;5b", 6: "6", 10: "9", 12: "11"}, alts_file="cycle_alts.json")

go("test-aquarium-water", [
 "Check the expiry date on the kit. Old test liquids give wrong readings. The pictures in this guide are based on the API liquid test kit; other kits use different colours and drop counts.",
 "Rinse the test tube with tank water.",
 "Take a water sample from the middle of the tank, away from the filter outlet, and fill the tube to the line.",
 "Shake the bottles first if the instructions say so. Hold each bottle upside down and straight up and down, so every drop is the same size.",
 "Add the number of drops shown in the instructions.",
 "Put the cap on the tube, mix as the instructions say and wait for the exact time shown.",
 "Hold the tube against white paper in daylight and match it to the chart. Ammonia or nitrite above 0 is harmful. Colours shown are for the API kit; other kits differ, so use your own chart.",
 "Write down each result and the date.",
 "Compare your results. Ammonia and nitrite should read 0. Nitrate should be below about 40 ppm.",
 "The pH shows how acidic or alkaline the water is. A pH of about 7 suits most freshwater fish and plants. Keep it steady, because sudden changes stress fish.",
 "Rinse the tube with plain water, put the kit away from children and wash your hands.",
 ],
 tools=["Liquid test kit (ammonia, nitrite, nitrate, pH)", "Pen and paper"],
 safety=["Test liquids can irritate skin and eyes. Keep them away from children, do not swallow them, and wash your hands after using them.", "Follow the safety notes on your kit."],
 trouble=[("Ammonia or nitrite is above 0.", "Do a water change of 25 to 50 percent with conditioned water, feed less, and check that the filter is running. Test again the next day."),
          ("Nitrate is high.", "Do water changes more often, feed less and clean the gravel. Do not keep more fish than the tank can hold."),
          ("The pH is different from what you expected.", "Do not use chemicals to chase a number, because sudden changes stress fish. Check what pH your fish need and ask a fish shop for advice."),
          ("The colour sits between two squares on the chart.", "Take the nearer colour and test again with a fresh sample.")],
 time="About 10 minutes", difficulty="Easy",
 images={3: "3", 4: "4", 5: "5", 6: "6", 7: "7", 9: "9", 10: "10"}, alts_file="testwater_alts.json")

def ensure_row(gid, after, title, summary):
    import csv, io
    from rowlib import CSV
    raw = CSV.read_bytes().decode("utf-8")
    rows = list(csv.reader(io.StringIO(raw, newline="")))
    h = rows[0]; ix = {k: i for i, k in enumerate(h)}
    if any(x and x[0] == gid for x in rows):
        return
    pos = next(i for i, x in enumerate(rows) if x and x[0] == after)
    nr = list(rows[pos]); nr += [""] * (len(h) - len(nr))
    for k in ("video_url", "video_title", "safety_checked", "photo", "photo_alt", "photo_credit", "servings", "ingredients"):
        nr[ix[k]] = ""
    nr[ix["id"]] = gid; nr[ix["title"]] = title; nr[ix["summary"]] = summary; nr[ix["status"]] = "published"
    rows.insert(pos + 1, nr)
    out = io.StringIO(); csv.writer(out, lineterminator="\r\n").writerows(rows)
    CSV.write_bytes(out.getvalue().encode("utf-8"))
    print("added row", gid)


go("add-new-fish-to-aquarium", [
 "Check which kind of fish you have. This guide suits hardy fish. For sensitive fish, or if you are not sure, use the guide \"How to drip acclimate sensitive fish\" instead.",
 "Before you buy, check that the tank is cycled (ammonia and nitrite both read 0) and that the new fish suit your tank size and the fish already in it. Ask the shop if you are not sure.",
 "Buy only a few small fish at a time, a week or two apart, so the helpful bacteria in the filter can keep up.",
 "Take the fish straight home in a shaded bag or box, so they do not get too hot or too cold.",
 "Switch off the tank light, or dim the room, to keep the fish calm.",
 "Float the sealed bag in the tank for 15 to 20 minutes, so the water in the bag reaches the same temperature as the tank.",
 "Put a clean bucket (used only for the aquarium) beside the tank. Open the bag and gently tip the fish and their shop water into the bucket.",
 "Scoop one small cup of tank water and pour it gently into the bucket. Wait 10 minutes.",
 "Repeat the cup of tank water three or four times. If the bucket gets too full, pour some of the water away first.",
 "Use a net to move the fish gently into the tank. Throw the bucket water away. Do not tip it into the tank, because it can carry disease.",
 "Leave the light off for a few hours and do not feed the fish until the next day.",
 "Watch the fish over the next days and test ammonia and nitrite each day for a few days.",
 ],
 tools=["Clean bucket used only for the aquarium", "Small cup or jug used only for the aquarium", "Fish net", "Thermometer", "Liquid test kit"],
 safety=ELEC[:2] + HANDS,
 trouble=[("The new fish hide.", "This is normal for a few days. Keep the lights dim and give them plants or decorations to hide in. Feed small amounts."),
          ("The fish look stressed, gasp or lie still after the move.", "They may be sensitive fish. Next time use the drip method in \"How to drip acclimate sensitive fish\". For now keep the light off and test ammonia and nitrite."),
          ("The other fish chase or bully a new fish.", "Move the decorations around to break up territories. If it carries on, take the new fish back to the shop or move it to a separate tank."),
          ("A fish has white spots or looks ill.", "Many fish illnesses spread to other fish. Move the fish to a separate tank if you can, and ask a fish shop or vet for advice. Next time, keep new fish in a separate tank for 2 to 4 weeks first.")],
 time="About 1 hour, plus a few days of watching", difficulty="Easy",
 summary="Bring hardy fish home and introduce them to the tank gently with small cups of tank water, so they are not shocked by the change.",
 images={6: "6", 8: "8", 10: "10"}, alts_file="newfish_alts.json",
 extra={"related": "drip-acclimate-sensitive-fish::For sensitive fish, or if you are not sure, use this gentler drip method instead."})

ensure_row("drip-acclimate-sensitive-fish", "add-new-fish-to-aquarium", "How to drip acclimate sensitive fish",
           "Slowly mix tank water into the bag water with a thin airline, so sensitive fish get used to their new tank without a shock.")
go("drip-acclimate-sensitive-fish", [
 "Check that the tank is cycled (ammonia and nitrite both read 0) and that the new fish suit your tank. Use this guide for sensitive fish, or when you are not sure how hardy your fish are.",
 "Take the fish straight home in a shaded bag or box, so they do not get too hot or too cold.",
 "Switch off the tank light, or dim the room, to keep the fish calm.",
 "Float the sealed bag in the tank for 15 to 20 minutes, so the water in the bag reaches the same temperature as the tank.",
 "Put a clean bucket (used only for the aquarium) on the floor, lower than the tank. Open the bag and gently tip the fish and their shop water into the bucket.",
 "Take a piece of rubber airline (thin aquarium air tubing) long enough to reach from the tank to the bucket, and tie one loose knot in it. Pulling the knot tighter slows the drip.",
 "Sink the whole airline in the tank until it is full of water. Wait until no more air bubbles come out of it.",
 "Hold one end under the water with an airline clip, or tape it to the tank rim. Pinch the other end shut with your finger and thumb.",
 "Lower the pinched end into the bucket, which must be lower than the tank, then let go. Water now flows to the bucket. Never start it by sucking on the tube.",
 "Tighten or loosen the knot until the tank water drips into the bucket at about 2 to 4 drips per second, slowly and steadily.",
 "Let it drip for 1 to 2 hours, or longer for sensitive fish. This slowly gets the fish used to the temperature and water of their new tank.",
 "When the water in the bucket has doubled, pour half of it away (down the sink, not into the tank) and let the drip carry on.",
 "Use a net to move the fish gently into the tank. Throw the bucket water away. Do not tip it into the tank, because it can carry disease.",
 "Leave the light off for a few hours and do not feed the fish until the next day.",
 "Watch the fish over the next days and test ammonia and nitrite each day for a few days.",
 ],
 tools=["Rubber airline tubing", "Airline clip or tape", "Clean bucket used only for the aquarium", "Fish net", "Thermometer", "Liquid test kit"],
 safety=ELEC[:2] + ["Never start the drip by sucking on the airline, because tank water carries bacteria."] + HANDS,
 trouble=[("The drip is too fast or has stopped.", "Tighten or loosen the knot until you see about 2 to 4 drips per second. Check that the tank end is under the water and the bucket end is lower than the tank. If air has got in, fill the airline again."),
          ("The new fish hide.", "This is normal for a few days. Keep the lights dim and give them plants or decorations to hide in. Feed small amounts."),
          ("The other fish chase or bully a new fish.", "Move the decorations around to break up territories. If it carries on, take the new fish back to the shop or move it to a separate tank."),
          ("A fish has white spots or looks ill.", "Many fish illnesses spread to other fish. Move the fish to a separate tank if you can, and ask a fish shop or vet for advice. Next time, keep new fish in a separate tank for 2 to 4 weeks first.")],
 time="About 2 to 3 hours, plus a few days of watching", difficulty="Medium",
 images={4: "4", 6: "6", 7: "7", 9: "9", 11: "11", 13: "13"}, alts_file="drip_alts.json", extra={"image": "drip-acclimate-sensitive-fish.svg", "related": "add-new-fish-to-aquarium::For hardy fish, a simpler method using small cups of tank water is in this guide."})

go("clean-aquarium-glass-algae", [
 "Check what the tank is made of. Glass can take a scraper, but acrylic scratches easily and needs a soft pad or a cleaner made for acrylic.",
 "Unplug the heater and filter at the socket and dry your hands.",
 "Put a towel on the floor in front of the tank.",
 "Use only tools kept for the aquarium. Never use soap, sprays or household cleaners on a tank, because they poison fish.",
 "Wipe or scrape the glass in overlapping strokes. If you use a magnetic cleaner, keep it above the gravel, because a grain of gravel trapped under it will scratch the glass.",
 "For hard spots on glass only, use an aquarium razor scraper at a shallow angle. Never use a blade on acrylic or on the silicone seals.",
 "Remove the loose algae with a net or during a water change.",
 "Wipe the outside of the glass with a cloth wet with plain water. Do not spray cleaner near the tank.",
 "Plug the filter and heater back in.",
 "Slow the algae down: keep the light on for 6 to 8 hours a day, keep the tank out of direct sunlight, feed less, and do regular water changes.",
 ],
 tools=["Algae scraper or magnetic algae cleaner", "Soft sponge used only for the aquarium", "Towels", "Clean bucket used only for the aquarium"],
 safety=ELEC[:2] + ["A razor scraper is very sharp: cut away from you, keep it covered when not in use and keep it away from children.", "Do not press hard on the glass."] + HANDS,
 trouble=[("The algae comes back within days.", "Use a timer to limit the light to 6 to 8 hours a day, move the tank away from windows, feed less and do regular water changes."),
          ("There are scratches on the glass.", "Grit or gravel was trapped under the scraper or pad. Rinse the tool in tank water before use and keep it above the gravel. Scratches cannot be removed."),
          ("Hard green spots will not come off.", "On glass, use a razor scraper at a shallow angle. On acrylic, soak a soft pad in tank water and rub gently.")],
 time="About 15 minutes", difficulty="Easy",
 images={1: "1", 5: "5", 6: "6", 10: "10"}, alts_file="glassalgae_alts.json")

go("clean-aquarium-filter-sponge", [
 "Do this at the same time as a water change. Keep a bucket of old tank water to one side.",
 "This guide is for sponge filters and internal filters. For a canister filter, follow the maker's instructions, because it has taps to close first.",
 "Unplug the filter at the socket and dry your hands. Work quickly, because the helpful bacteria need water flowing over them.",
 "Lift the filter out of the tank and take out the sponge. The picture at the top shows the parts.",
 "Gently squeeze the sponge in the bucket of old tank water until the water coming out looks cleaner. Do not scrub it hard and never use soap.",
 "Never rinse the sponge under the tap, because chlorine in tap water kills the helpful bacteria.",
 "If the intake or the impeller (the small spinning part) is clogged, clean it in the bucket water with a soft brush.",
 "Put the sponge and the filter back together, and put the filter back in the tank. Replace the sponge only if it is falling apart, and never replace all the filter parts at once.",
 "Plug the filter back in and check that water is flowing. If it rattles, tilt the filter under the water to let the air out.",
 "Pour the dirty bucket water down the drain or onto garden plants, and wash your hands and arms.",
 ],
 tools=["Clean bucket used only for the aquarium", "Old tank water from a water change", "Soft brush used only for the aquarium", "Towels"],
 safety=ELEC[:2] + ["Never open the motor housing of a filter, and never run a filter out of the water. If a cable is cracked or damaged, replace the filter."] + HANDS,
 trouble=[("The flow is still weak after cleaning.", "Check for a blocked intake, a kinked hose or a worn impeller, and replace worn parts by following the maker's instructions."),
          ("The tank gets cloudy a few days after cleaning.", "You may have removed too many bacteria. Feed less for a few days and test ammonia and nitrite. Next time, squeeze more gently."),
          ("The filter is noisy.", "There may be air in the housing, or the impeller is dirty. Let the air out under the water and clean the impeller.")],
 time="About 20 minutes", difficulty="Easy",
 images={5: "4", 6: "5", 7: "6"}, alts_file="filtersponge_alts.json")

go("remove-mould-window-seal", [
 "Open a window for fresh air and put on rubber gloves.",
 "Check how much mould there is. This guide is for small patches. If it covers more than about one square metre, or keeps coming back, there is probably damp or a leak, so tell the building owner or landlord.",
 "Choose one cleaner: a mould remover, used as the label says, or warm water with washing-up liquid. Never mix cleaning products.",
 "Wipe off loose dust and mould with a damp cloth first. Do not brush it dry, because that spreads the spores into the air.",
 "Apply the cleaner along the mouldy seal and leave it for the time on the label.",
 "Scrub gently along the seal with an old toothbrush.",
 "Rinse the area with clean water and wipe it with a clean cloth.",
 "Dry the seal completely with a dry towel and keep the window open until it is dry.",
 "If dark stains stay deep inside the seal, or the seal is peeling, the seal needs replacing with new sealant.",
 "To stop mould coming back, wipe off condensation and open a window after showers.",
 ],
 tools=["Rubber gloves", "Mould remover or washing-up liquid", "Old toothbrush", "Soft cloths", "Dry towel"],
 safety=["Open a window and wear rubber gloves.",
         "Never mix cleaning products, especially bleach with other cleaners, because fumes can be toxic.",
         "If you have asthma or an allergy, ask someone else to do this."],
 trouble=[("The mould is still there after cleaning.", "Repeat with the cleaner and leave it for the time on the label. Deep dark stains mean the seal needs replacing with new sealant."),
          ("The mould keeps coming back.", "There is probably damp or a leak. Wipe off condensation, open a window after showers and tell the building owner or landlord."),
          ("The patch covers more than about one square metre.", "Do not clean it yourself. Tell the building owner or landlord."),
          ("The seal is peeling.", "It needs replacing with new sealant. Cleaning will not fix it.")],
 time="About 45 minutes, plus drying time", difficulty="Medium",
 images={3: "3", 6: "6", 8: "8"}, alts_file="mould_alts.json")
