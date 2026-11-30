import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from rowlib import set_row
steps = [
 "Weigh the picture, framed and ready to hang. Stand on bathroom scales holding it, then subtract your own weight. Heavy glass frames and mirrors weigh far more than you expect.",
 "Choose a picture hook that says it holds MORE than the picture weighs. The pack shows the limit, for example 10 kg. If in doubt, pick the next size up.",
 "Check the wall first. Cables and pipes often run straight up or down from sockets and switches. Do not hammer in the strip above or below them, or within about 15 cm either side.",
 "If you own a cable and pipe detector, slide it over your chosen spot and follow its instructions. If it beeps or flashes, move to another spot. A detector is not a guarantee, so keep away from sockets anyway.",
 "Pick the height. Aim for the centre of the picture at about eye level, 145 to 150 cm above the floor. Over a sofa or table, leave 15 to 25 cm between the furniture and the bottom of the frame.",
 "Lay the picture face down. Hook a finger under the wire and pull it tight upwards, as it would be when hanging. Measure from the top edge of the frame to the highest point of the wire. Call this A.",
 "On the wall, make a light pencil line where the TOP of the frame will go. Use a spirit level, or a level app on your phone, so the line is flat. Add a few light marks if it helps you see it.",
 "Measure straight down from the middle of that line by distance A. Put a small pencil mark there. This mark is exactly where the hook will go.",
 "Stick a short piece of masking tape over the mark and draw a cross on the tape where you measured. The tape stops the wall chipping and makes the cross easy to see.",
 "Hold the hook on the cross, with the nail slanting down into the wall. Hold the nail with pliers or a folded strip of tape, so you cannot hit your fingers. Tap it in gently with the hammer until the hook sits flat.",
 "Peel off the tape and tug the hook firmly downwards. It should hardly move. If it wobbles, or the nail bends, pull it out and try a slightly different spot.",
 "Hang the picture by lifting it up with both hands and letting the wire settle onto the hook. Keep one hand under the frame until you are sure it is secure.",
 "Put a spirit level on top of the frame and nudge the picture until the bubble sits between the two lines. Step back and check by eye. If it keeps tilting, add a small piece of sticky putty to the lower corner.",
]
assert all(len(s) < 230 for s in steps), [len(s) for s in steps]
images = {1:"1",3:"2",5:"3",6:"4",7:"5",8:"6",9:"7",10:"8",11:"9",12:"10",13:"11"}
set_row("hang-picture-straight", steps,
  tools=["Hammer","Picture hook and nail, rated for more weight than the picture","Pencil","Tape measure","Spirit level or a level app on your phone","Masking tape","Pliers (to hold the nail)","Bathroom scales","Stable steps, if you cannot reach comfortably"],
  safety=["Do not hammer or drill above, below or beside light switches and sockets, or where you know pipes or cables run, because you could hit them. If you are not sure, choose a different spot or use a hook that needs no nail.",
          "Hold the nail with pliers or a strip of folded tape, so you cannot hit your fingers.",
          "Use proper stable steps if you cannot reach comfortably. Never stand on a chair, a box or a wobbly table.",
          "Heavy pictures and mirrors need two people to lift. Very heavy ones need screws and wall plugs that suit your wall, so ask at a hardware shop.",
          "Check the hook pack says it suits your wall type, such as plaster, plasterboard or brick."],
  trouble=[("The picture keeps tilting.","Put a small piece of sticky putty on the lower corner, then check again with the spirit level."),
           ("The hook pulls out of the wall.","It is not strong enough for the weight or the wall. Use a stronger hook or a fixing that suits your wall type, and fill the old hole later."),
           ("I am not sure what is behind the wall.","Do not hammer near switches, sockets or where pipes or cables might run. Use a different spot, a cable and pipe detector, or a hook that needs no nail."),
           ("The picture is at the wrong height.","Take it down and measure again. Check A is from the top of the frame to the highest point of the wire when it is pulled tight."),
           ("The nail bends when I tap it.","Pull it out and start a new hole nearby. Tap lightly and keep the nail slanted the way the hook is made."),
           ("The wire slips off or the picture swings.","Check the wire sits in the middle of the hook. Add a second hook at the same height if the frame is wide.")],
  time="About 25 minutes", difficulty="Easy", images=images, alts_file="picture_alts.json")
