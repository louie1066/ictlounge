#!/usr/bin/env python3
"""Build js/colossal-cave.js, the browser version of Colossal Cave Adventure (Open Adventure).

Inputs (both in content/games/colossal-cave-source/):
  adventure.yaml   the game data from Open Adventure
  engine.src.js    the game engine, ported to JavaScript from the Open Adventure C source

Output: js/colossal-cave.js (generated; edit the two inputs, then run this script again).

The data tables are produced the same way as upstream's make_dungeon.py (the travel table
compiler in buildtravel() follows it step by step), but write JavaScript instead of C.

Copyright (c) 1977, 2005 by Will Crowther and Don Woods
Copyright (c) 2017 by Eric S. Raymond
SPDX-License-Identifier: BSD-2-clause
"""
import json
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "content" / "games" / "colossal-cave-source"
OUT = ROOT / "js" / "colossal-cave.js"

COND_BITS = {"LIT": 0, "OILY": 1, "FLUID": 2, "NOARRR": 3, "NOBACK": 4, "ABOVE": 5, "DEEP": 6, "FOREST": 7, "FORCED": 8,
             "HBASE": 10, "HCAVE": 11, "HBIRD": 12, "HSNAKE": 13, "HMAZE": 14, "HDARK": 15, "HWITT": 16, "HCLIFF": 17,
             "HWOODS": 18, "HOGRE": 19, "HJADE": 20}


def c_text(value):
    """The game text uses C escapes written as backslash-n and backslash-t. Turn them into real characters."""
    if isinstance(value, str):
        return value.replace("\\n", "\n").replace("\\t", "\t")
    if isinstance(value, list):
        return [c_text(v) for v in value]
    if isinstance(value, dict):
        return {k: c_text(v) for k, v in value.items()}
    return value


def js(value):
    return json.dumps(c_text(value), ensure_ascii=False)


def build_travel(db, locnames, msgnames, objnames, motionnames):
    """Compile the YAML movement rules into the flat travel table and the per-location key table."""
    locs, objs = db["locations"], db["objects"]
    verbmap = {}
    for i, motion in enumerate(db["motions"]):
        for word in (motion[1]["words"] or []):
            verbmap[word.upper()] = i

    def dencode(action):
        if action[0] == "goto":
            return locnames.index(action[1])
        if action[0] == "special":
            return 300 + action[1]
        if action[0] == "speak":
            return 500 + msgnames.index(action[1])
        raise ValueError(action)

    def cencode(cond):
        if cond is None:
            return 0
        if cond == ["nodwarves"]:
            return 100
        if cond[0] == "pct":
            return cond[1]
        if cond[0] == "carry":
            return 100 + objnames.index(cond[1])
        if cond[0] == "with":
            return 200 + objnames.index(cond[1])
        if cond[0] == "not":
            obj = objnames.index(cond[1])
            if isinstance(cond[2], int):
                state = cond[2]
            elif cond[2] in objs[obj][1].get("states", []):
                state = objs[obj][1]["states"].index(cond[2])
            else:
                state = None
                for i, clause in enumerate(objs[obj][1]["descriptions"]):
                    if isinstance(clause, list) and clause[0] == cond[2]:
                        state = i
                        break
                if state is None:
                    sys.exit(f"unmatched state symbol {cond[2]}")
            return 300 + obj + 100 * state
        raise ValueError(cond)

    ltravel = []
    for i, (name, loc) in enumerate(locs):
        for rule in loc.get("travel", []):
            tt = [i, dencode(rule["action"]) + 1000 * cencode(rule.get("cond"))]
            tt += [verbmap[e] for e in rule["verbs"]]
            if not rule["verbs"]:
                tt.append(1)  # magic dummy entry for null rules
            ltravel.append(tt)

    # entry: [motion, condtype, condarg1, condarg2, desttype, destval, nodwarves, stop]
    travel = [[0, "cond_goto", 0, 0, "dest_goto", 0, False, False]]
    tkey = [0]
    oldloc = 0
    for rule in ltravel:
        rule = list(rule)
        loc = rule.pop(0)
        newloc = rule.pop(0)
        if loc != oldloc:
            tkey.append(len(travel))
            oldloc = loc
        elif travel:
            travel[-1][-1] = not travel[-1][-1]
        while rule:
            cond = newloc // 1000
            nodwarves = cond == 100
            if cond == 0:
                condtype, a1, a2 = "cond_goto", 0, 0
            elif cond < 100:
                condtype, a1, a2 = "cond_pct", cond, 0
            elif cond == 100:
                condtype, a1, a2 = "cond_goto", 100, 0
            elif cond <= 200:
                condtype, a1, a2 = "cond_carry", cond - 100, 0
            elif cond <= 300:
                condtype, a1, a2 = "cond_with", cond - 200, 0
            else:
                condtype, a1, a2 = "cond_not", cond % 100, (cond - 300) // 100
            dest = newloc % 1000
            if dest <= 300:
                desttype, destval = "dest_goto", dest
            elif dest > 500:
                desttype, destval = "dest_speak", dest - 500
            else:
                desttype, destval = "dest_special", dest - 300
            travel.append([rule.pop(0), condtype, a1, a2, desttype, destval, nodwarves, False])
        travel[-1][-1] = True
    return travel, tkey


def main():
    db = yaml.safe_load((SRC / "adventure.yaml").read_text(encoding="utf-8"))
    locnames = [x[0] for x in db["locations"]]
    msgnames = [x[0] for x in db["arbitrary_messages"]]
    objnames = [x[0] for x in db["objects"]]
    motionnames = [x[0] for x in db["motions"]]
    actionnames = [x[0] for x in db["actions"]]

    consts = {}

    def define(group, names):
        for i, name in enumerate(names):
            if name in consts and consts[name] != i:
                sys.exit(f"name clash: {name} ({group})")
            consts[name] = i

    define("arbitrary messages", msgnames)
    define("locations", locnames)
    define("objects", objnames)
    define("motions", motionnames)
    define("actions", actionnames)
    for name, bit in COND_BITS.items():
        consts["COND_" + name] = bit
    consts["SILENT"] = -1

    # State labels (LAMP_BRIGHT and so on): the position of each label in its object's "states" list.
    for name, attr in db["objects"]:
        if attr.get("descriptions") is not None:
            for n, label in enumerate(attr.get("states", [])):
                if label in consts and consts[label] != n:
                    sys.exit(f"state label clash: {label}")
                consts[label] = n

    def lookup(value):
        if isinstance(value, int):
            return value
        return consts[value]

    travel, tkey = build_travel(db, locnames, msgnames, objnames, motionnames)

    # Data tables.
    arbitrary = [m[1] for m in db["arbitrary_messages"]]
    classes = [{"threshold": c["threshold"], "message": c["message"]} for c in db["classes"]]
    thresholds = [{"threshold": t["threshold"], "point_loss": t["point_loss"], "message": t["message"]} for t in db["turn_thresholds"]]
    locations = []
    conditions = []
    for name, loc in db["locations"]:
        sound = loc.get("sound", "SILENT")
        locations.append({"small": loc["description"]["short"], "big": loc["description"]["long"],
                          "sound": lookup(sound), "loud": bool(loc.get("loud"))})
        bits = 0
        for flag, on in (loc.get("conditions") or {}).items():
            if on:
                bits |= 1 << COND_BITS[flag]
        for hint in (loc.get("hints") or []):
            bits |= 1 << COND_BITS["H" + hint["name"]]
        conditions.append(bits)
    objects = []
    for name, attr in db["objects"]:
        locs = attr.get("locations", ["LOC_NOWHERE", "LOC_NOWHERE"])
        if isinstance(locs, str):
            locs = [locs, -1 if attr.get("immovable", False) else 0]
        def listof(key, desc=False):
            v = attr.get(key)
            return [None] if v is None else v
        objects.append({"words": attr.get("words", []), "inventory": attr["inventory"],
                        "plac": lookup(locs[0]), "fixd": lookup(locs[1]), "is_treasure": bool(attr.get("treasure")),
                        "descriptions": listof("descriptions"), "sounds": listof("sounds"),
                        "texts": listof("texts"), "changes": listof("changes")})
    obituaries = [{"query": o["query"], "yes_response": o["yes_response"]} for o in db["obituaries"]]
    hints = []
    for member in db["hints"]:
        h = member["hint"]
        hints.append({"number": h["number"], "penalty": h["penalty"], "turns": h["turns"],
                      "question": h["question"], "hint": h["hint"]})
    motions = [{"words": m[1]["words"] or []} for m in db["motions"]]
    actions = [{"words": a[1]["words"] or [], "message": a[1]["message"], "noaction": a[1].get("noaction") is not None}
               for a in db["actions"]]
    bird_endstate = len(dict(db["objects"])["BIRD"]["sounds"]) - 1

    sizes = {"NLOCATIONS": len(db["locations"]) - 1, "NOBJECTS": len(db["objects"]) - 1, "NHINTS": len(db["hints"]),
             "NCLASSES": len(db["classes"]) - 1, "NDEATHS": len(db["obituaries"]), "NTHRESHOLDS": len(db["turn_thresholds"]),
             "NMOTIONS": len(db["motions"]), "NACTIONS": len(db["actions"]), "BIRD_ENDSTATE": bird_endstate}

    lines = []
    lines.append("/* Generated by scripts/build_colossal_cave.py from content/games/colossal-cave-source/adventure.yaml and engine.src.js. Do not edit by hand. */")
    lines.append("")
    lines.append("/*")
    lines.append(" * Colossal Cave Adventure, from Open Adventure (the 430-point Adventure 2.5), ported to JavaScript.")
    lines.append(" *")
    lines.append(" * Copyright (c) 1977, 2005 by Will Crowther and Don Woods")
    lines.append(" * Copyright (c) 2017 by Eric S. Raymond")
    lines.append(" * SPDX-License-Identifier: BSD-2-clause")
    lines.append(" * The full licence text is in content/games/colossal-cave-source/COPYING and on the game page.")
    lines.append(" */")
    lines.append("(function () {")
    lines.append('"use strict";')
    for name, value in {**sizes, **consts}.items():
        lines.append(f"const {name} = {value};")
    lines.append(f"const arbitrary_messages = {js(arbitrary)};")
    lines.append(f"const classes = {js(classes)};")
    lines.append(f"const turn_thresholds = {js(thresholds)};")
    lines.append(f"const locations = {js(locations)};")
    lines.append(f"const objects = {js(objects)};")
    lines.append(f"const obituaries = {js(obituaries)};")
    lines.append(f"const hints = {js(hints)};")
    lines.append(f"const conditions_init = {js(conditions)};")
    lines.append(f"const motions = {js(motions)};")
    lines.append(f"const actions = {js(actions)};")
    lines.append(f"const tkey = {js(tkey)};")
    keys = ("motion", "condtype", "condarg1", "condarg2", "desttype", "destval", "nodwarves", "stop")
    lines.append("const travel = " + js([dict(zip(keys, row)) for row in travel]) + ";")
    lines.append((SRC / "engine.src.js").read_text(encoding="utf-8"))
    lines.append("})();")
    OUT.write_text("\n".join(lines), encoding="utf-8")
    print(f"wrote {OUT.relative_to(ROOT)}: {OUT.stat().st_size // 1024} KB, {len(consts)} names, {len(travel)} travel rows")


if __name__ == "__main__":
    main()
