"""Quiz answer letters as generate.py shows them (md5 of lesson id + step number + option text). Usage: python3 scripts/quiz_slots.py section.json
Shows each quiz's right letter, the counts, and any run of three the same. The rule for the new courses: no run of three, and no letter far from a quarter."""
import hashlib, json, sys
data = json.load(open(sys.argv[1]))
letters, seq = "ABCD", []
for les in data["lessons"]:
    for n, st in enumerate(les["steps"], 1):
        if st["type"] != "quiz":
            continue
        sid = f'{les["id"]}-{n}'
        order = sorted(range(len(st["options"])), key=lambda k: hashlib.md5((sid + st["options"][k]).encode()).hexdigest())
        if sorted(st["options"]) == ["False", "True"]:
            order = sorted(range(2), key=lambda k: st["options"][k] != "True")
        if st.get("pos") is not None and len(st["options"]) == 4:   # "pos": the right answer's letter is chosen (generate.py)
            rest = [k for k in order if k != st["answer"]]
            order = rest[:st["pos"]] + [st["answer"]] + rest[st["pos"]:]
        right = letters[order.index(st["answer"])]
        seq.append(right)
        print(right, sid, st["ask"][:60])
print("".join(seq), {l: seq.count(l) for l in letters})
runs = [i for i in range(len(seq) - 2) if seq[i] == seq[i + 1] == seq[i + 2]]
print("three in a row at", runs if runs else "none")
sys.exit(1 if runs else 0)
