"""Helpers for the sections of Word Expert (scripts/make_word_expert_section*.py). They add the tools of js/word-expert.js to scripts/word_advanced_lib.py.
Finished pages are made by the page's own JavaScript (Exp.js, see NODE in word_advanced_lib.py): X is MORE.X, the open functions of js/word-expert.js, and j the jobs."""
import word_advanced_lib as A
from word_advanced_lib import *   # noqa: F401,F403
from make_word_expert_diagrams import ALT

B = A.B
WC = B.WC = B.ROOT / "content" / "word-expert"
WC.mkdir(parents=True, exist_ok=True)
A.NODE = A.NODE.replace('require("./js/word-advanced.js");', 'require("./js/word-advanced.js");require("./js/word-expert.js");require("./js/word-vba.js");') + (
    'const X=M_.X,lk=(w,words,set)=>{const i=at(w),k=p[i].t.indexOf(words);if(k<0)throw Error("not in the line: "+words);const ls=W.unpack(p[i]);for(let n=k;n<k+words.length;n++)ls[n]=W.changeLook(ls[n],set);delete p[i].m;const m=K.pack(ls);if(m)p[i].m=m;},'
    'pf=(w,set)=>{(Array.isArray(w)?w:[w]).forEach(x=>{const i=at(x);p[i].f=W.changePara(p[i].f||"",set);});},txt=(w,t)=>{const i=at(w),l=W.unpack(p[i])[0]||"";p[i].t=t;delete p[i].m;if(l)p[i].m=[[t.length,l]];},go=q=>{if(!q)throw Error("no page");const s=q.styles||p.styles;p=q;if(s)K.withStyles(p,s);};')
FOLDERS = ["Documents", "Shared"]


def img(name):
    return {"src": f"word-expert/{name}.svg", "alt": ALT[name], "width": 640, "height": 480}


B.img = A.img = img


def sv(name="Document1"):
    return {"folders": FOLDERS, "name": name}


class Exp(Long):
    def set(self, line, **kw):   # settings, kept in the jobs
        for k, v in kw.items():
            if v is None:
                self.jobs.pop(k, None)
            else:
                self.jobs[k] = v
        return self.say(line) if line else self

    def fx(self, f, r="", w=False, ff="", rf="", m=False, note=""):
        """Find and Replace > Replace All. The box remembers what was used (jobs.fx)."""
        names = {"b": "Bold", "nb": "Not Bold", "i": "Italic", "ni": "Not Italic", "u": "Underline", "c:red": "Font colour: Red", "c:darkblue": "Font colour: Dark Blue", "h:yellow": "Highlight", "st:h1": "Style: Heading 1", "st:h2": "Style: Heading 2", "st:h3": "Style: Heading 3", "st:normal": "Style: Normal"}
        o = json.dumps({"f": f, "r": r, "w": w, "ff": ff, "rf": rf, "m": m})
        show = lambda t: t.replace(" ", "\u00a0") if t.strip() != t or "  " in t else t   # noqa: E731
        parts = [f"Find what: {show(f)}" + (" (a space)" if f.startswith(" ") else "") if f else "Leave Find what empty", *([f"Format to find: {names.get(ff, ff)}"] if ff else []), f"Replace with: {show(r) if r else '(empty)'}" if r or not rf else "Leave Replace with empty", *([f"New format: {names.get(rf, rf)}"] if rf else []), *(["Tick Use wildcards"] if w else []), *(["Tick Match case"] if m else [])]
        return self.js(f"{{const s=X.replaceX(p,{o});if(s.bad||!s.n)throw Error((s.bad||'nothing found')+' '+{json.dumps(f)});go(s.paras);j.fx=(j.fx||[]).concat([{{f:{json.dumps(f)},r:{json.dumps(r)},w:{json.dumps(w)},n:s.n}}]);}}", "Click Find and Replace. " + ". ".join(parts) + ". Click Replace All." + (" " + note if note else ""))


def LINES(*l, label="Every line is right", fail="Compare your page with the task, letter by letter."):
    return C("lines", label, fail, is_=list(l))


def ST(k, label, fail, **kw):   # any setting in the jobs: is_, has, lacks, says
    return chk("state", label, f"Your page {{got}}. {fail}", k=k, **kw)


def C(kind_, label, fail, **kw):   # a check of js/word-expert.js
    return {**chk(kind_, label, f"Your document {{got}}. {fail}"), **{k.rstrip("_"): v for k, v in kw.items()}}


def KEEPS(*has, label="The other text did not change", fail="Click Undo until the text is right again.", **kw):
    return READS(label, fail, *has, **kw)


def intro(title, html, terms, image, word=None, **kw):
    """The first step of a lesson. The key word cards come after the text."""
    return learn(title, html + "<!--term-->" * len(terms), terms=terms, image=img(image), **({"word": word} if word else {}), **kw)


def ol(*items):
    return "<ol>" + "".join(f"<li>{x}</li>" for x in items) + "</ol>"


def ul(*items):
    return "<ul>" + "".join(f"<li>{x}</li>" for x in items) + "</ul>"


BEYOND = "<p><strong>Beyond the exam.</strong> The MO-111 exam does not ask for this, but it helps you at work.</p>"


def real(ask, options, explain):
    """The optional question after work in real Word: the learner types or chooses what Word showed."""
    return quiz(ask, options, explain)


def inword(title, html, steps, see):
    """A step for real Word. It is optional: the page never sees the file."""
    return learn(title, html + "<p><strong>Do you have Word?</strong> Then try this now. If not, read the steps and go on.</p>" + ol(*steps) + f"<p><strong>You should see:</strong> {see}</p>")


def note(cid, title, text, terms, steps, word, images, example, mistakes, practice, rem):
    """One part of a notes page. example: (title, intro, doc, explain). practice: (title, task, doc, Exp)"""
    return concept(cid, title, text, terms, steps, word, images, example, mistakes, [("Easy", *practice, "")], rem)
