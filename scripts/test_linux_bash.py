"""Compares the practice computer of the Linux courses (js/linux-run.js) with the real Bash of this computer: the same files, the same
command lines, and then the two outputs side by side. Needs Linux, and root to make the user robin. It makes /home/robin new each time,
so run it only on a throw-away computer. Run: python3 scripts/test_linux_bash.py [word]   (only the lines with this word)
Or on another computer, such as Ubuntu 26.04 in WSL: --make writes ubuntu-check.sh, which works only in its own new folder under /tmp, needs no
root, and writes ubuntu-results.txt. Then: python3 scripts/test_linux_bash.py --results ubuntu-results.txt
(With the language C.UTF-8 two lines about the order of names differ. That is right.)
Dates, inode numbers and the order that find gives are left out of the comparison. Expected: 0 different."""
import json, os, pathlib, re, subprocess, sys, tempfile
ROOT = pathlib.Path(__file__).resolve().parent.parent
LINES = pathlib.Path(__file__).with_name("linux_bash_lines.txt").read_text(encoding="utf-8")
NODE = r"""
const L=require(process.argv[1]);const q=JSON.parse(require('fs').readFileSync(0,'utf8'));const out=[];
if(q.files){const m=L.machine(),r=[];const walk=(p,n)=>{for(const k of Object.keys(n.c)){const c=n.c[k],f=p+'/'+k;if(c.t==='d'){r.push([f,'d']);walk(f,c)}else r.push([f,'f',c.s===undefined?c.d:null,c.s,c.mode])}};walk('',m.node('/home/robin'));process.stdout.write(JSON.stringify(r));process.exit()}
for(const c of q.cases){const m=L.machine({start:'~/station'});m.sh.interactive=false;let b='';const io={in:{s:'',p:0},out:t=>{b+=t},err:t=>{b+=t}};m.count=0;m.current={line:c,ok:true};
try{const g=m.script({t:'f',mode:0o755,u:'robin',g:'robin',d:c},'bash',[],io,{});let n=0,r=g.next();while(!r.done&&n++<50){r=g.next(r.value.type==='line'?null:'')}b+='[exit '+r.value+']'}catch(e){b+='THROW '+(e&&e.stack||JSON.stringify(e))}out.push(b)}
process.stdout.write(JSON.stringify(out));"""
def node(q): return json.loads(subprocess.run(["node", "-e", NODE, str(ROOT / "js/linux-run.js")], input=json.dumps(q), capture_output=True, text=True, check=True).stdout)
FILES = node({"files": 1})
def fresh():
    subprocess.run("rm -rf /home/robin; mkdir -p /home/robin; chmod 750 /home/robin", shell=True)
    for f in FILES:
        p = "/home/robin" + f[0]
        if f[1] == "d": os.makedirs(p, 0o775, exist_ok=True); os.chmod(p, 0o775)
        else:
            with open(p, "wb") as h: h.write(f[2].encode() if f[2] is not None else os.urandom(f[3]))
            os.chmod(p, f[4])
    subprocess.run("chown -R robin:robin /home/robin", shell=True)
def real(c):
    with tempfile.NamedTemporaryFile("w", suffix=".sh", delete=False) as h: h.write(c)
    os.chmod(h.name, 0o644)
    env = {"HOME": "/home/robin", "USER": "robin", "LOGNAME": "robin", "SHELL": "/bin/bash", "PATH": "/usr/local/bin:/usr/bin:/bin", "LC_ALL": "en_US.UTF-8", "TERM": "xterm"}
    r = subprocess.run(["setpriv", "--reuid=robin", "--regid=robin", "--init-groups", "bash", "-c", f"umask 0002; cd ~/station; exec bash -c \"$(cat {h.name})\" bash"], env=env, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=20)
    os.unlink(h.name); return r.stdout.decode("utf-8", "replace") + f"[exit {r.returncode}]"
def norm(t, c):
    t = re.sub(r"[A-Z][a-z]{2} [ \d]\d (?:\d\d:\d\d| \d{4})", "DATE", t); t = re.sub(r"\d{4}-\d\d-\d\d[ T]\d\d:\d\d(:[\d.]+ [-+]\d{4})?", "DATE", t); t = re.sub(r"[‘’]", "'", t)
    t = re.sub(r"(syntax error near unexpected token.*)\n.*`.*'\n", r"\1\n", t); t = re.sub(r"bash: -c: ", "bash: ", t); t = re.sub(r"^bash: line \d+: ", "bash: ", t, flags=re.M)
    if re.search(r"\bfind\b|grep -\w*[rl]|for \(b in|\bdiff -r|\btar |\bzip ", c): t = "\n".join(sorted(t.split("\n")))
    return t.strip()
SAFE = lambda c: not re.search(r"/home|/root|~robin|sudo|\bkill|/etc/sh", c)   # lines that depend on the user robin stay out
def make():
    import base64
    b64 = lambda t: base64.b64encode(t.encode()).decode()
    out = ["#!/bin/bash", "# Checks how this Ubuntu answers the commands of the Linux courses. It works only in a new folder under /tmp and changes nothing else.",
           "# Run: bash ubuntu-check.sh    Then send the file ubuntu-results.txt", 'OUT="$PWD/ubuntu-results.txt"', 'T=$(mktemp -d /tmp/ubuntu-check.XXXXXX) || exit 1', 'trap \'chmod -R u+rwX "$T"; rm -rf "$T"\' EXIT',
           'grep PRETTY /etc/os-release > "$OUT"; ls --version 2>&1 | head -n 1 >> "$OUT"; bash --version | head -n 1 >> "$OUT"', "LC=$(locale -a | grep -im1 '^en_US.utf' || echo C.UTF-8); echo \"$LC\" >> \"$OUT\"", "fresh() {", '  cd /; chmod -R u+rwX "$T"; rm -rf "$T/h"; mkdir -m 750 "$T/h"; cd "$T/h" || exit 1']
    for f in FILES:
        q = "'" + f[0][1:] + "'"
        out.append(f"  mkdir {q}; chmod 775 {q}" if f[1] == "d" else (f"  echo '{b64(f[2])}' | base64 -d > {q}; chmod {f[4]:o} {q}" if f[2] is not None else f"  head -c {f[3]} /dev/urandom > {q}; chmod {f[4]:o} {q}"))
    out += ["}", "t() {", '  fresh; C=$(echo "$1" | base64 -d)', '  R=$(cd "$T/h/station" && umask 0002 && HOME="$T/h" USER=robin LC_ALL=$LC TERM=xterm timeout 20 bash -c "$C" bash < /dev/null 2>&1; echo "[exit $?]")', '  printf "%s %s\\n" "$1" "$(printf "%s" "$R" | sed "s#$T/h#/home/robin#g" | base64 -w0)" >> "$OUT"', '  printf .', "}", "umask 0002"]
    out += [f"t '{b64(c)}'" for c in cases if SAFE(c)] + ["echo", 'echo "Done. Please send this file: $OUT"']
    pathlib.Path("ubuntu-check.sh").write_text("\n".join(out) + "\n", encoding="utf-8"); print("ubuntu-check.sh:", sum(map(SAFE, cases)), "command lines")
def results(f):
    import base64
    d = lambda t: base64.b64decode(t).decode("utf-8", "replace"); rows = pathlib.Path(f).read_text(encoding="utf-8").split("\n"); print("\n".join(rows[:4])); rows = [r.split(" ") for r in rows[4:] if " " in r]; bad = 0
    for (c, r), o in zip(rows, node({"cases": [d(r[0]) for r in rows]})):
        me = re.search(r"^[-dl][rwxst-]{9} +\d+ (\S+) (\S+)", d(r), re.M); a, b = norm(o, d(c)), norm(re.sub(r"\b%s\b" % re.escape(me.group(1)), "robin", d(r)) if me else d(r), d(c))
        if re.sub(r"\s+", " ", a) != re.sub(r"\s+", " ", b): bad += 1; print("DIFFERENT $", d(c), "\n--- practice\n" + a[:900], "\n--- this Ubuntu\n" + b[:900] + "\n")
    print(len(rows), "command lines,", bad, "different")
subprocess.run("id robin >/dev/null 2>&1 || useradd -m -s /bin/bash robin", shell=True)
cases = [b.strip("\n") for b in re.split(r"\n(?=\S)", LINES) if b.strip() and not b.startswith("#")]
cases = [re.sub(r"\n    ", "\n", c) for c in cases if len(sys.argv) < 2 or sys.argv[1].startswith("--") or sys.argv[1] in c]
if sys.argv[1:2] == ["--make"]: make(); sys.exit()
if sys.argv[1:2] == ["--results"]: results(sys.argv[2]); sys.exit()
ours, bad = node({"cases": cases}), 0
for c, o in zip(cases, ours):
    fresh(); r = real(c); a, b = norm(o, c), norm(r, c)
    if a != b: bad += 1; print("DIFFERENT $", c, "\n--- practice\n" + a[:900], "\n--- real\n" + b[:900] + "\n")
print(len(cases), "command lines,", bad, "different")
sys.exit(1 if bad else 0)
