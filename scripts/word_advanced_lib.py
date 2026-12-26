"""Helpers for the sections of Word for A-Level IT (scripts/make_word_advanced_*.py). They add mail merge to scripts/word_igcse_lib.py.

A text with fields is written with [[ ]]: mm("Dear [[Title]] [[Last_Name]],"). A name alone is a merge field; anything else is a field code, such as [[MERGEFIELD Fee \\\\# "£0.00"]].
Letters for learners have words in CAPITALS where a field goes, so a double-click (or Select word on a phone) selects them."""
import copy
import re
from urllib.parse import quote

import word_igcse_lib as B
from word_igcse_lib import *   # noqa: F401,F403
from make_word_advanced_diagrams import ALT   # after word_igcse_lib, which has an ALT too

WC = B.WC = B.ROOT / "content" / "word-advanced"
WC.mkdir(parents=True, exist_ok=True)
FOLDERS = ["Documents", "Paper 4"]
SAVEBOX = {"folders": FOLDERS, "name": "Letter"}
PIC = "\ufffc"
KINDS = ("MERGEFIELD", "IF", "SKIPIF", "NEXT", "NEXTIF", "FILLIN", "ASK", "REF", "DATE", "DOCPROPERTY", "ADDRESSBLOCK", "GREETINGLINE", "MERGEREC", "=", "LINK", "EMBED", "XREF", "NOTE", "CC")


def img(name):
    return {"src": f"word-advanced/{name}.svg", "alt": ALT[name], "width": 640, "height": 480}


B.img = img


def code(c):
    return c if c.split()[0].rstrip("0123456789.") in KINDS or c.startswith("=") else "MERGEFIELD " + c


def flook(c, l=""):
    """The look of a field, as fieldLook() in js/word-advanced.js."""
    c = code(c)
    n = len(c.split()[1]) + 2 if c.startswith(("MERGEFIELD", "REF")) else 14
    return (l + " " if l else "") + f"p:fd;{max(0.5, min(16, round(n * 2.1) / 10)):g};0.1;line;0,0,0,0;{quote(c, safe='')}"


def mm(t, f="", l="", **more):
    """A paragraph with fields."""
    text, ls = "", []
    for k, bit in enumerate(re.split(r"\[\[(.*?)\]\]", t)):
        if k % 2:
            text += PIC
            ls.append(flook(bit, l))
        else:
            text += bit
            ls += [l] * len(bit)
    return pack(text, ls, f, **more)


def letters(d, *tools, lists=None, linked=None, save=True, **more):
    """A letter for mail merge: d is a list of paragraphs. linked: the list it is linked to from the start."""
    return {"paras": [x if isinstance(x, dict) else mm(x) for x in d], "tools": ["select", "alt", "mail", *tools, *(["save"] if save else [])], "lists": lists, **({"jobs": {"src": linked}} if linked else {}), **({"save": SAVEBOX} if save else {}), **more}


class Merge(Sol):
    def __init__(self, d):
        super().__init__(d)
        j = d.get("jobs")
        if j:
            self.jobs = copy.deepcopy(j)
            if "src" in j:
                self.jobs["list"] = copy.deepcopy(d["lists"][j["src"]])

    def link(self, name):
        self.jobs["src"], self.jobs["list"] = name, copy.deepcopy(self.d["lists"][name])
        self.jobs.pop("rec", None)
        return self.say(f"Click Select Recipients and choose {name}.")

    def field(self, word, c, line=None, how=None):
        """Puts a field in the place of a word."""
        for k, q in enumerate(self.d["paras"]):
            t, i = words_of(q), words_of(q).find(word)
            if i >= 0:
                ls = looks(q)
                self.d["paras"][k] = pack(t[:i] + PIC + t[i + len(word):], ls[:i] + [flook(c, ls[i])] + ls[i + len(word):], "" if isinstance(q, str) else q.get("f", ""), **({"c": q["c"]} if isinstance(q, dict) and q.get("c") else {}))
                name = code(c).split()[1].strip('"') if code(c).startswith("MERGEFIELD") else ""
                return self.say(line if line is not None else f"Select {word}. Click Insert Merge Field and choose {name}.")
        raise KeyError(word)

    def to(self, start, new, line="", f=None):
        """The paragraph that starts with these words becomes this text with fields."""
        k = self.at(start)
        q = self.d["paras"][k]
        self.d["paras"][k] = {**mm(new, (q.get("f", "") if isinstance(q, dict) else "") if f is None else f, (looks(q)[0].split("p:")[0].strip() if looks(q) else "")), **({"c": q["c"]} if isinstance(q, dict) and q.get("c") else {})}
        return self.say(line) if line else self

    def recode(self, old, new, line=""):
        """Changes the code of a field. old: a piece of it."""
        for k, q in enumerate(self.d["paras"]):
            ls = looks(q)
            for n, l in enumerate(ls):
                if PIC == words_of(q)[n] and quote(old, safe="") in l:
                    ls[n] = flook(new, l.split("p:")[0].strip())
                    self.d["paras"][k] = pack(words_of(q), ls, "" if isinstance(q, str) else q.get("f", ""), **({"c": q["c"]} if isinstance(q, dict) and q.get("c") else {}))
                    return self.say(line or f"Click the field, then Edit Field. The code is: {code(new)}")
        raise KeyError(old)

    def rec(self, line, **kw):   # off: row numbers from 0, sort: [[field, 0 or 1]], filter: [[field, sign, value, "and"]]
        self.jobs["rec"] = {**self.jobs.get("rec", {}), **kw}
        return self.say(line)

    def cell(self, row, field, value, line):
        l = self.jobs["list"]
        l["r"][row][l["f"].index(field)] = value
        return self.say(line)

    def rename(self, old, new, line=""):
        l = self.jobs["list"]
        l["f"][l["f"].index(old)] = new
        return self.say(line or f"Click Edit Recipient List, then Edit. Change the field name {old} to {new}. Click OK.")

    def look_at_all(self, n):
        self.jobs["seen"] = list(range(n))
        return self.say("Click Preview Results and use the arrow to look at every letter. Click Preview Results again.")

    def props(self, **kw):
        self.jobs["props"] = kw
        return self

    def merge(self, name=None, folder="Paper 4", answers=None, line=""):
        self.jobs["merged"] = {**({"saved": {"name": name, "folder": folder}} if name else {}), **({"answers": answers} if answers else {})}
        self.say(line or "Click Finish & Merge > Edit Individual Documents, leave All and click OK.")
        return self.say(f"With the finished letters in front, click Save As. File name: {name}. Folder: {folder}.") if name else self

    def master(self, name):
        return self.save(name, folder="Paper 4")


    # Section 5
    def kind(self, k, line=""):
        self.jobs["kind"] = k
        return self.say(line or f"Click Start Mail Merge > {k.capitalize()}.")

    def labels(self, l, line=""):   # l: (name, height, width, across, down)
        self.jobs.update(label_jobs(l))
        self.d["paras"] = sheet(l)
        return self.say(line or f"Click Start Mail Merge > Labels. Choose {l[0]} and click OK.")

    def first(self, t, line, update=True):   # the text of the first label
        l = self.jobs["label"]
        self.d["paras"] = sheet((l["name"], l["h"], l["w"], l["a"], l["d"]), t, update)
        return self.say(line).say("Click Update Labels.") if update else self.say(line)


def label_jobs(l):
    return {"kind": "labels", "label": dict(zip(("name", "h", "w", "a", "d"), l))}


def sheet(l, t="", update=True):
    """A sheet of labels, as sheetOf() and updated() in js/word-advanced.js make it."""
    _, h, w, a, d = l
    k = min(1, 15.6 / (w * a))
    rows = [["" if not (r or c) else PIC for c in range(a)] for r in range(d)]
    out = table(rows, [round(w * k * 10) / 10] * a, head=False, f=f"ls:1 sa:0 rh:{round(h * k * 10) / 10:g}")
    for n, q in enumerate(out):
        out[n] = {**mm(t if not n else "[[NEXT]]" + (t if update else ""), q["f"]), "c": q["c"]}
    return out + [""]


# ---------- checks
def LINKED(name):
    return chk("linked", f"The letter is linked to {name}", "Your letter {got}. Click Select Recipients and choose " + name + ".", is_=name)


def WHO(names, label, fail="Look at your recipients and rules.", **kw):
    return chk("who", label, "Your merge {got}. " + fail, is_=names, **kw)


def LETTER(who, *has, lacks=(), label=None, fail="Click Preview Results and read this letter.", **kw):
    return chk("letter", label or f"The letter for {who} says \u201c{has[0]}\u201d".replace("\n", " / "), f"The letter for {who} {{got}}. {fail}", for_=who, has=list(has), **({"lacks": list(lacks)} if lacks else {}), **kw)


NEAT = chk("neat", "Every letter is neat: no double spaces, gaps or errors", "A letter {got}.")


def CODE(label, fail, *has, **kw):
    return chk("code", label, f"The letter {{got}}. {fail}", has=list(has), **kw)


def LIST(label, fail, **kw):
    return chk("list_is", label, f"The list {{got}}. {fail}", **kw)


def MERGED(name=None, folder="Paper 4", **kw):
    return chk("merged", f"The finished letters are saved as {name} in {folder}" if name else "The finished letters are made", "Your finished letters {got}. Click Finish & Merge > Edit Individual Documents" + (", then Save As." if name else "."), **({"name": name, "folder": folder} if name else {}), **kw)


def MASTER(name):
    return SAVED(name, folder="Paper 4")


def RECIP(kind, label, fail):
    return chk("recip", label, f"The list {{got}}. {fail}", is_=kind)


def SEEN(n):
    return chk("seen", f"You looked at all {n} letters", "The letters {got}. Click Preview Results and use the arrow.", is_=n)


def KIND(k):
    return chk("kind", f"The merge makes {'a directory' if k == 'directory' else k}", "Your merge {got}. Use Start Mail Merge.", is_=k)


def LABEL(label, **is_):
    return chk("label", label, "Your page {got}. Click Start Mail Merge > Labels.", is_=is_)


def RESULT(label, fail, *has, **kw):   # the whole merge. More: lacks, count=[text, how often], docs
    return chk("result", label, f"The finished merge {{got}}. {fail}", has=list(has), **kw)


def data_table(l, n=99, only=None):
    """A list of data as an HTML table."""
    cols = [k for k, f in enumerate(l["f"]) if not only or f in only]
    show = lambda v: f"{int(v[8:])}/{int(v[5:7])}/{v[:4]}" if isinstance(v, str) and re.fullmatch(r"\d{4}-\d\d-\d\d", v) else str(v)   # noqa: E731
    return ('<div class="table-wrap"><table class="lesson-table"><thead><tr>' + "".join(f'<th scope="col">{l["f"][k]}</th>' for k in cols) + "</tr></thead><tbody>"
            + "".join("<tr>" + "".join(f"<td>{show(r[k])}</td>" for k in cols) + "</tr>" for r in l["r"][:n]) + "</tbody></table></div>")


def written(ask, marks, points):
    """A short written question with a model answer, for the theory paper."""
    return (f'<p><strong>Written question ({marks} marks):</strong> {ask}</p><details class="pc-answer"><summary>Show a model answer</summary><ul>' + "".join(f"<li>{x}</li>" for x in points) + "</ul></details>")


# ---------- the list of the lessons
F9 = ["Title", "First_Name", "Last_Name", "Address", "Town", "Postcode", "Course", "Start_Date", "Fee", "Paid", "Level", "Age"]
R9 = [["Ms", "Ana", "Silva", "4 Quay Street", "Otter Bay", "OB1 4QS", "Dinghy Sailing", "2027-04-10", 85, 85, "Beginner", 15],
      ["Mr", "Ben", "Cole", "17 Mill Lane", "Westhaven", "WH2 7ML", "Windsurfing", "2027-04-17", 60, 20, "Improver", 34],
      ["Dr", "Chloe", "Adeyemi", "2 Harbour View", "Otter Bay", "OB1 9HV", "Night Sailing", "2027-05-08", 120, 0, "Expert", 47],
      ["Mrs", "Dina", "Haddad", "31 Hill Road", "Little Marrow", "LM5 3HR", "Dinghy Sailing", "2027-04-10", 85, 40, "Beginner", 52],
      ["Mr", "Eli", "Brandt", "8 Chapel Row", "Westhaven", "WH2 1CR", "Knots and Ropes", "2027-03-20", 25, 25, "Beginner", 12],
      ["Miss", "Fay", "Okafor", "12 Shore Road", "Otter Bay", "OB1 2SR", "Windsurfing", "2027-04-17", 60, 60, "Improver", 16]]


def pick(*fields, rows=None, f=F9, r=R9):
    """A list with only these fields."""
    return {"f": list(fields), "r": [[x[f.index(c)] for c in fields] for k, x in enumerate(r) if rows is None or k in rows]}

F10 = F9 + ["Owed"]
R10 = [[*r, r[8] - r[9]] for r in R9 + [
    ["Mr", "Goran", "Vuk", "6 Ferry Road", "Westhaven", "WH1 6FR", "Night Sailing", "2027-05-08", 120, 120, "Expert", 29], ["Ms", "Hana", "Sato", "22 Cliff Path", "Otter Bay", "OB2 2CP", "Dinghy Sailing", "2027-06-05", 85, 0, "Improver", 18],
    ["Mrs", "Isla", "Reid", "9 Green Lane", "Little Marrow", "LM5 9GL", "Knots and Ropes", "2027-03-20", 25, 0, "Beginner", 61], ["Mr", "Jonas", "Falk", "14 Quay Street", "Otter Bay", "OB1 4QS", "Windsurfing", "2027-04-17", 60, 60, "Beginner", 24]]]


def ten(*fields):
    """The list with ten members, with only these fields."""
    return {"members.xlsx": pick(*fields, f=F10, r=R10)}


# ---------- Sections 6 to 9: pages with headings, notes, comments, changes and form controls. The finished pages are made by js/word-advanced.js itself (Long.js), so the page and its solution always agree
NODE = ('const M=require("./js/word-igcse.js");require("./js/word-advanced.js");const W=require("./js/word-course.js"),D=JSON.parse(require("fs").readFileSync(0)),M_=globalThis.WordMore,K=W.k;let p=W.startParas(D),j=D.jobs||{};'
        'const at=w=>{const i=p.findIndex(q=>!W.isToc(q)&&q.t.split("\\ufffc").join("").startsWith(w));if(i<0)throw Error("no paragraph: "+w);return i;};const style=(w,k)=>{const i=at(w);p=W.giveStyle(p,[p[i]],k);};'
        'const rf=i=>{const o=W.readPara(p[i].f);if(!o.rf){o.rf=String(p.reduce((m,q)=>Math.max(m,+(W.readPara(q.f).rf||0)),0)+1);p[i].f=K.writePara(o);}return o.rf;};'
        'const swapText=(w,word,l)=>{const i=at(w),k=word===""?p[i].t.length:p[i].t.indexOf(word);if(k<0)throw Error(word);const ls=W.unpack(p[i]);p[i].t=p[i].t.slice(0,k)+"\\ufffc"+p[i].t.slice(k+word.length);ls.splice(k,word.length,l);delete p[i].m;const m=K.pack(ls);if(m)p[i].m=m;};'
        'const ref=(w,word,to,kind)=>{const n=rf(at(to)),c=(kind==="page"?"PAGEREF":"REF")+" _Ref"+n+(kind==="num"?" \\\\r":"")+" \\\\h";swapText(w,word,M_.rlook(c,M_.refNow(p,c)));};'
        'const note=(w,after,kind,t)=>{const i=at(w),k=p[i].t.indexOf(after)+after.length,ls=W.unpack(p[i]),id=M_.notesOf(p).reduce((m,x)=>Math.max(m,x.id),0)+1;p[i].t=p[i].t.slice(0,k)+"\\ufffc"+p[i].t.slice(k);ls.splice(k,0,M_.noteLook({kind,id,t}));p[i].m=K.pack(ls);};'
        'const toc=(before,tl)=>{const s=p.findIndex(q=>W.isToc(q));if(s>=0){let n=0;while(p[s+n]&&W.isToc(p[s+n]))n++;p=M_.tocMake(p,s,n,tl);}else p=M_.tocMake(p,at(before),0,tl);};'
        'const edit=(w,after,del,put,by)=>{const i=at(w),k=after===""?0:p[i].t.indexOf(after)+after.length;if(after&&p[i].t.indexOf(after)<0)throw Error(after);if(p[i].t.substr(k,del.length)!==del)throw Error("not here: "+del);const ls=W.unpack(p[i]),L=ls[k]||ls[k-1]||"";for(let n=k;n<k+del.length;n++)ls[n]=W.changeLook(ls[n],{td:by});ls.splice(k+del.length,0,...put.split("").map(()=>W.changeLook(L,{ti:by,td:"",cm:""})));p[i].t=p[i].t.slice(0,k+del.length)+put+p[i].t.slice(k+del.length);delete p[i].m;const m=K.pack(ls);if(m)p[i].m=m;};'
        'const cm=(w,on,by,t,re,done)=>{const i=at(w),k=p[i].t.indexOf(on);if(k<0)throw Error(on);j.cm=j.cm||{};const id=String(Object.keys(j.cm).length+1);j.cm[id]={by,t,re:(re||[]).map(([b,x])=>({by:b,t:x})),done:!!done};const ls=W.unpack(p[i]);for(let n=k;n<k+on.length;n++)ls[n]=W.changeLook(ls[n],{cm:id});p[i].m=K.pack(ls);};'
        'const cmOf=on=>M_.commentsOf(p,j).find(c=>c.on.includes(on)),reply=(on,t)=>cmOf(on).d.re.push({by:"You",t}),resolve=on=>{cmOf(on).d.done=true;},delCm=on=>{const c=cmOf(on);p=W.reshape(p,c.a,c.b,l=>W.changeLook(l,{cm:""}));};'
        'const judge=(t,yes)=>{const c=M_.changesOf(p).find(c=>c.t.trim()===t);if(!c)throw Error("no change: "+t);const s=p.styles;p=M_.decide(p,c,yes);if(s)K.withStyles(p,s);},judgeAll=yes=>{p=M_.decideAll(p,yes);};'
        'const cc=(w,word,k,title,more,val)=>swapText(w,word,M_.ccLook({k,title,more:more||""},val||"")),answer=(title,val)=>{const q=M_.ccsOf(p).find(x=>x.title===title),ls=W.unpack(p[q.i]);ls[q.o]=M_.ccLook(q,val);p[q.i].m=K.pack(ls);},prop=(title,now)=>{const q=M_.ccsOf(p).find(x=>x.title===title),ls=W.unpack(p[q.i]);ls[q.o]=M_.ccLook({k:q.k,title,more:q.more,...now},"");p[q.i].m=K.pack(ls);};'
        'const saveTpl=n=>{j.tpls=j.tpls||{};j.tpls[n]={paras:p.map(q=>{const o={t:q.t};for(const k of ["m","f","c"])if(q[k])o[k]=q[k];return o;}),styles:p.styles||null,folder:"Custom Office Templates"};};'
        'const add=(before,...x)=>{const l=x.map(t=>K.para(t));p.splice(before===null?p.length:at(before),0,...l);};const refs=()=>{p=M_.updateRefs(p).paras;};const page=fn=>{p=W.setPage(p,fn);};')
TPL = "Custom Office Templates"
A5 = {"flow": True, "size": "a5", "margins": [1.8, 1.8, 1.8, 1.8]}


def engine(d, js):
    """Runs JavaScript on the paragraphs p of a page (see NODE), and gives the page back."""
    import subprocess
    r = subprocess.run(["node", "-e", NODE + js + ';const st={...(p.styles||{})},pg=st.page;delete st.page;console.log(JSON.stringify({paras:p.map(q=>{const o={t:q.t};for(const k of ["m","f","c"])if(q[k])o[k]=q[k];return o;}),styles:st,page:pg||null,jobs:j}))'],
                       input=json.dumps({k: d[k] for k in ("paras", "styles", "page", "jobs") if k in d}), text=True, capture_output=True, cwd=B.ROOT)
    if r.returncode:
        raise SystemExit(r.stderr[-1500:] + "\n" + js)
    x = json.loads(r.stdout)
    assert not d.get("page") or x["page"], "the page settings are gone: do not use filter() on p: " + js
    out = {**d, "paras": x["paras"]}
    for k in ("styles", "page"):
        if x[k]:
            out[k] = x[k]
        else:
            out.pop(k, None)
    if x["jobs"]:
        out["jobs"] = x["jobs"]
    return out


HEADS = {"#": ("h1", "s:20 c:teal", "sb:18 sa:4"), "##": ("h2", "s:16 c:teal", "sb:8 sa:4"), "###": ("h3", "s:14 c:teal", "sb:8 sa:4"), "!": ("title", "s:28", "ls:1 sa:4"), "Fig": ("caption", "i s:9 c:darkblue", "ls:1 sa:10")}


def text_doc(*lines, tools=(), page=A5, js="", save=None, **more):
    """A document: "# Heading 1", "## Heading 2", "### Heading 3", "! Title", "Fig words" (a caption), "---" (a page break), "===" (a next page section break). js: changes at the start, such as numbers and old references."""
    ps = []
    for t in lines:
        k, _, r = t.partition(" ") if isinstance(t, str) else ("", "", "")
        if not isinstance(t, str):
            ps.append(t)
        elif k in HEADS and r:
            s, l, f = HEADS[k]
            ps.append(p(r, f"st:{s} {f}", l))
        elif t == "---":
            ps.append("\f")
        elif t == "===":
            ps.append({"t": NEXT, "f": "sx:" + sx(m=(page or {}).get("margins", (2.54,) * 4))})
        else:
            ps.append(t)
    d = {"paras": ps, "tools": ["select", "alt", *tools, *(["save"] if save else [])], **({"page": page} if page else {}), **({"save": save} if save else {}), **more}
    return engine(d, js) if js else d


class Long(Merge):
    def save_template(self, name, *more):
        self.js(f"saveTpl({json.dumps(name)});")
        self.saved = {"name": name, "folder": TPL, "type": "dotx"}
        return self.say(*more, f"Click Save As. File name: {name}. Save as type: Word Template (*.dotx). Folder: {TPL}. Click Save.")

    def new(self, name, templates):
        self.d["paras"] = copy.deepcopy(templates[name]["paras"])
        self.jobs["from"] = name
        return self.say(f"Click New > Personal: {name}.")

    def js(self, code, *lines):
        x = engine({**self.d, "jobs": self.jobs}, code)
        self.jobs = x.pop("jobs", {})
        self.d = x
        return self.say(*lines)


# checks of Section 6 (part 8 of js/word-advanced.js)
def OUTLINE(label, *heads, fail="Click the heading and choose its style with Styles."):   # heads: "# Welcome", "## Shoes"
    return chk("outline", label, f"Your document {{got}}. {fail}", is_=[[len(h.split()[0]), h.split(" ", 1)[1]] for h in heads])


def NUMS(label, fail="Use Multilevel List, and choose the right heading styles.", **is_):
    return chk("numbers", label, f"Your document {{got}}. {fail}", is_={k.replace("_", " "): v for k, v in is_.items()})


def XREF(at, to, kind, label, fail="Click in the right place, then use Cross-reference.", **kw):
    return chk("xref", label, f"The line \u201c{at} ...\u201d {{got}}. {fail}", at=at, to=to, what=kind, **kw)


FRESH = chk("refs_fresh", "All cross-references are up to date", "Your document {got}. Click Update All.")
TOC = chk("contents", "The contents list matches the headings and their pages", "The contents list {got}. Click Update Table and choose Update entire table.")


def NOTE(kind, has, after, label, **kw):
    return chk("note", label, "Your document {got}. " + f"Click right after \u201c{after}\u201d and use Insert {'Footnote' if kind == 'foot' else 'Endnote'}.", what=kind, has=has, after=after, **kw)


def NOTES(kind, n, label):
    return chk("note", label, "Your document {got}.", what=kind, count=n)


def TOCIS(label, fail="Use Table of Contents > Custom Table of Contents.", **kw):
    return chk("toc_is", label, f"The contents list {{got}}. {fail}", **kw)


def HFP(page, on, label, fail, empty=False, **is_):
    return chk("hf_page", label, f"Your document {{got}}. {fail}", page=page, on=on, **({"empty": True} if empty else {"is": is_}))


def LABELS(label, fail="Open the footer on that page. Use Page Number > Format Page Numbers.", **is_):
    return chk("page_label", label, f"Your document {{got}}. {fail}", is_={k.replace("_", " "): v for k, v in is_.items()})


# checks of Section 7 (part 9 of js/word-advanced.js)
def CM(on, label, fail="Look at the comments under the page.", **kw):   # by, has, reply, done, gone
    return chk("comment", label, f"Your document {{got}}. {fail}", on=on, **kw)


def CMS(n, label):
    return chk("comment", label, "Your document {got}.", count=n)


def CLEAN(label, fail, **kw):   # changes, comments
    return chk("clean", label, f"Your document {{got}}. {fail}", **kw)


def READS(label, fail, *has, **kw):   # lacks, was
    return chk("reads", label, f"Your document {{got}}. {fail}", has=list(has), **kw)


def ADDED(t, label=None, by="You"):
    return chk("change", label or f"\u201c{t}\u201d is added as a tracked change", "Your document {got}. Turn Track Changes on, then make the change. If it was off, click Undo first.", what="ins", t=t, by=by)


def DELETED(t, label=None, by="You"):
    return chk("change", label or f"\u201c{t}\u201d is deleted as a tracked change", "Your document {got}. Turn Track Changes on, then make the change. If it was off, click Undo first.", what="del", t=t, by=by)


def TRACK(state, label, fail="Click Track Changes.", **kw):
    return chk("tracking", label, f"Your document {{got}}. {fail}", is_=state, **kw)


def VIEWED(label, *views, **kw):
    return chk("viewed", label, "Your document {got}. Use the menu beside Track Changes.", is_=list(views), **kw)


# checks of Section 8 (part 10 of js/word-advanced.js)
def CTRL(title, label, fail="Use the buttons of Controls, then Properties.", **kw):   # what, at, items, format, value
    return chk("cc", label, f"Your form {{got}}. {fail}", title=title, **kw)


def PROT(k, label, fail="Use Restrict Editing.", **kw):
    return chk("protection", label, f"Your document {{got}}. {fail}", is_=k, **kw)


def TEMPLATE(name, label, fail="Click Save As and choose Word Template.", **kw):   # has, lacks
    return chk("template", label, f"Your template {{got}}. {fail}", name=name, **kw)


def FROM(name):
    return chk("made_from", f"The document is made from the template {name}", "Your document {got}. Click New and choose " + name + ".", is_=name)
