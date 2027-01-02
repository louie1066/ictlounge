"""Draws the swimming shark for Archery Quiz: images/archery-shark-front.webp, -slant.webp and -side.webp. Each is a sheet of 16 pictures
(4 across, 4 down), one for each step of a tail beat. js/archery-sea.js plays them. In -slant and -side the shark swims to the right.
A simple 3D model lit from above through water. Our own model: no photo is used.
Run: python3 scripts/draw_shark.py   (about 5 minutes; needs numpy, scipy and Pillow)"""
import os, sys
from multiprocessing import Pool
import numpy as np
from PIL import Image
from scipy.interpolate import PchipInterpolator
from scipy.ndimage import gaussian_filter, distance_transform_edt

W, H, SS = 900, 660, 1
CELL = (560, 352)   # the size of one picture on the sheet
w, h = W * SS, H * SS
CAM = np.array([0.0, -0.42, 3.3])   # the camera in front of the shark. The face is always painted on from here
# name: (turned how far, how far away, how wide the view is, the point it looks at)
VIEWS = {"front": (0, 0, .60, None), "slant": (42, 7.6, .66, (0, .2, -2.9)), "side": (80, 10.5, .50, (0, .28, -4.1))}
T = np.array([0, .03, .1, .25, .5, .9, 1.4, 2.0, 2.8, 3.7, 4.7, 5.6, 6.3, 6.8])   # distance behind the nose
R = np.array([.0, .17, .31, .48, .66, .84, .98, 1.05, 1.02, .84, .55, .28, .15, .1])   # half width of the body there
fine = np.linspace(0, 6.8, 6000); rad = PchipInterpolator(np.sqrt(T), R)(np.sqrt(fine)); rad = np.where(fine < .25, rad, gaussian_filter(rad, 60, mode="nearest")); slope = np.minimum(np.hypot(1, np.gradient(rad, fine)), 2.5)
FRAMES = 16   # pictures in one tail beat
SWEEP = [.094]   # how far the tail swings. Less when seen from the side, where a wide swing would hide the tail
PH = [0.0]   # where the shark is in the beat, 0 to 2 pi
def mid(t):
    """The middle of the body at a distance behind the nose. A wave runs from head to tail and grows on the way, which is how a shark swims."""
    return SWEEP[0] * np.maximum(t - .9, 0) ** 2 * np.sin(PH[0] - .32 * t) - .085 * np.sin(PH[0] - .2) * np.exp(-t / 1.6), 0.05 * np.minimum(t, 3) - .02 * t
def lean(t): return float(mid(np.array(t + .05))[0] - mid(np.array(t - .05))[0]) / .1   # how much the body turns sideways there
unit = lambda v: np.array(v, float) / np.linalg.norm(v)

def blade(p, root, tip, chord, c, k, sweep, power=.75):
    """A fin: a flat shape from root to tip. c: half its length at the root. k: half its thickness."""
    root, tip = np.array(root, float), np.array(tip, float); s = tip - root; L = np.linalg.norm(s); s /= L
    n = unit(np.cross(s, chord)); ch = np.cross(n, s); q = p - root
    u = q @ s / L; uc = np.clip(u, 0, 1); cc = c * (1 - uc) ** power + .012; kk = k * (1 - uc) + .012
    a, b = q @ ch - sweep * uc ** 2, q @ n
    return np.maximum((np.sqrt((a / cc) ** 2 + (b / kk) ** 2) - 1) * kk, (np.abs(u - .5) - .5) * L)

def body(p):
    t = np.clip(-p[:, 2], 0, 6.8); x, y = mid(t); r = np.interp(t, fine, rad); low = .88
    dx, dy = (p[:, 0] - x) / 1.06, (p[:, 1] - y) / np.where(p[:, 1] > y, .90, low); d = (np.hypot(dx, dy) - r) / np.interp(t, fine, slope); out = np.maximum(np.maximum(p[:, 2], -6.8 - p[:, 2]), 0)
    return np.where(out > 0, np.hypot(np.maximum(d, 0), out), d)

def scene(p):
    def at(t): return mid(np.array(t))
    x2, y2 = at(2.1); x6, y6 = at(6.5); m2, m6 = lean(2.6), lean(6.5); tilt = .20 * np.sin(PH[0] - 1.1); drop = .07 * np.sin(PH[0] * 2)
    d = [body(p),
         blade(p, (x2 + .45, -.34, -1.75), (x2 + 2.8, -1.28 + tilt + drop, -2.9), (.1, .3, -1), .62, .13, .0),
         blade(p, (x2 - .45, -.34, -1.75), (x2 - 2.8, -1.28 - tilt + drop, -2.9), (-.1, .3, -1), .62, .13, .0),
         blade(p, (x2, .48, -2.1), (x2 + m2 * 1.1 - .12, 2.35, -3.3), (m2 - .12, 0, -1), .68, .11, .0),
         blade(p, (x6, y6, -6.4), (x6 + m6 * .7, 2.5, -7.6), (m6, 0, -1), .55, .08, .0),
         blade(p, (x6, y6, -6.4), (x6 + m6 * .6, -2.1, -7.4), (m6, 0, -1), .5, .08, .0)]
    d = np.array(d); k = .13; e = np.exp(-np.clip(d, -2, 4) / k)   # joins the parts with a soft edge
    return -k * np.log(e.sum(0) + 1e-30), d.argmin(0)

def draw(job):
    view, step = job; turn, away, width, aim = VIEWS[view]
    SWEEP[0] = .040 if turn else .094; PH[0] = step * 2 * np.pi / FRAMES; side = float(mid(np.array(.4))[0]) / (3.7 * .60)   # side: how far the head has moved across the picture
    yy, xx = np.mgrid[0:h, 0:w]; sx, sy = (xx - w * .5) / (w * .5), -(yy - h * .5) / (w * .5)
    if turn:
        a = np.radians(turn); back = np.array([-np.sin(a), .06, np.cos(a)]); back /= np.linalg.norm(back); eye = np.array(aim) + back * away; right = unit(np.cross([0, 1, 0], back)); upward = np.cross(back, right)
    else: eye, back, right, upward = CAM, np.array([0, 0, 1.]), np.array([1., 0, 0]), np.array([0, 1., 0]); sy = sy + .05
    D = ((sx * width)[..., None] * right + (sy * width)[..., None] * upward - back).reshape(-1, 3); D /= np.linalg.norm(D, axis=1)[:, None]
    n = len(D); dist = np.full(n, 2.6 if not turn else away - 5); live = np.arange(n); hit = np.zeros(n, bool); part = np.zeros(n, int); near = np.full(n, 9.)
    for _ in range(280):
        d, k = scene(eye + D[live] * dist[live, None]); near[live] = np.minimum(near[live], d); ok = d < .004
        hit[live[ok]] = True; part[live[ok]] = k[ok]; dist[live] += np.where(ok, 0, np.clip(d * .55, .002, .5)); live = live[~ok & (dist[live] < (13 if not turn else away + 6))]
        if not len(live): break
    I = np.where(hit)[0]; P = eye + D[I] * dist[I, None]; e = .006
    N = np.stack([scene(P + e * v)[0] - scene(P - e * v)[0] for v in np.eye(3)], -1); N /= np.linalg.norm(N, axis=1)[:, None] + 1e-9
    grid = lambda v, fill=0.: (lambda a: (a.__setitem__(I, v), a.reshape(h, w))[1])(np.full(n, fill))
    rng = np.random.default_rng(7); noise = lambda s: (lambda a: np.roll(a / a.std(), round(side * w / 2), 1))(gaussian_filter(rng.standard_normal((h, w)), s * SS, mode="wrap"))   # the skin pattern moves with the head
    px, py, pz = P.T; t = np.clip(-pz, 0, 6.8); cy = mid(t)[1]; rel = (py - cy) / (np.interp(t, fine, rad) + .05)
    pat = (noise(9) * .5 + noise(3) * .3 + noise(1.2) * .2).reshape(-1)[I]; fleck = noise(.7).reshape(-1)[I]
    edge = -.24 + .07 * pat + .10 * np.cos((px - side * 2.2) * 5) * (t < 1.5); up = 1 / (1 + np.exp(-(rel - edge) / .045)); up = np.where(part[I] == 0, up, np.where(N[:, 1] > -.25, 1, .55))
    alb = np.outer(up, [.27, .38, .43]) + np.outer(1 - up, [.80, .88, .88]); alb *= (1 + .10 * pat + .05 * fleck)[:, None]
    web = np.abs(noise(11).reshape(-1)[I]); ray = np.clip(1 - web * 2.4, 0, 1) ** 2 * np.clip(N[:, 1], 0, 1)   # bright lines of light from the waves above
    top = np.clip(N @ unit([.12, 1, .28]), 0, 1); front = np.clip(N @ unit(back + [.1, .25, 0]), 0, 1); half = unit(back * .9 + [.1, .9, 0])
    shine = np.clip(N @ half, 0, 1) ** 26 * .42 * (1 + .25 * pat)
    col = alb * (np.outer(top ** 1.15, [1.15, 1.42, 1.48]) + np.outer(front ** 1.6, [.20, .30, .34]) + np.array([.03, .075, .105]) + np.outer(1 - up, [.10, .16, .19])) + np.outer(shine, [.75, .95, 1]) + np.outer(ray * .34, [.7, .95, 1])
    rim = (1 - np.clip(-(N * D[I]).sum(1), 0, 1)) ** 3; col += np.outer(rim * np.clip(N[:, 1] + .2, 0, 1), [.10, .24, .30])
    C = np.zeros((n, 3)); C[I] = col; C = C.reshape(h, w, 3); M = hit.reshape(h, w)
    # the face is painted on, in picture units: u across from the nose, v up
    fx, fy = px / ((CAM[2] - pz) * .60), ((py - CAM[1]) / (CAM[2] - pz) - .03) / .60; u, v = grid((fx - side) * .79, 9.), grid(fy * .79 - .105, 9.); head = M & (grid(t, 9.) < 1.25)
    def dark(m, amount, tint=(.01, .025, .035)): C[:] = C * (1 - (m * amount * head)[..., None]) + np.array(tint) * (m * amount * head)[..., None]
    soft = lambda m, s: gaussian_filter(m.astype(float), s * SS)
    # a wide grin that turns up at the corners, with neat white teeth
    a = np.abs(u); wide = .242; q = np.clip(a / wide, 0, 1); lip = -.164 + .052 * q ** 2; gap = .050 * np.sqrt(np.clip(1 - q ** 2.4, 0, 1)); low = lip - gap
    mouth = (a < wide) & (v < lip) & (v > low); m = gaussian_filter((mouth & head).astype(float), .7)[..., None]
    dark(soft((a < wide + .006) & (v < lip + .006) & (v > low - .006), 2), .55); C[:] = C * (1 - m) + np.array([.085, .018, .026]) * m
    def teeth(edge, sign, count, tall):
        for i in range(count):
            c, half_w = ((i + .5) / count * 2 - 1) * wide * .95, wide * .95 / count * .96; L = tall * (1 - .62 * (abs(c) / wide) ** 2); down = (edge - v) * sign; f = np.clip(down / L, 0, 1)
            m = gaussian_filter(((down > -.002) & (down < L) & (np.abs(u - c) < half_w * (1 - f) ** .75) & mouth & head).astype(float), .6)[..., None]; lit = .98 - .16 * np.clip((u - c) / half_w, 0, 1) - .10 * f; C[:] = C * (1 - m) + np.stack([lit, lit, lit * .96], -1) * m
    teeth(low, -1, 16, .017); teeth(lip, 1, 15, .034)
    for s in (-1, 1): dark(soft(((u * s - wide - .005) / .010) ** 2 + ((v + .108) / .015) ** 2 < 1, 3), .45)   # small dimples at the corners
    X3, Y3, Z3 = grid(px - mid(t)[0], 9.), grid(py - cy, 9.), grid(pz, 9.); face = np.stack([X3, Y3, Z3], -1)
    for s in (-1, 1):   # the eyes are placed on the body itself, so they stay round from every side
        near_eye = M & (X3 * s > .2); spot = np.array([s * .600, .06, -.38]); off = face - spot; r2 = np.linalg.norm(off, axis=-1)
        ring = lambda size, blur: soft(near_eye & (r2 < size), blur)
        dark(ring(.115, 2), .45); dark(ring(.088, .9), 1, (.006, .012, .018))
        shine_at = spot + back * .030 + upward * .034 - right * .026; C += (soft(near_eye & (np.linalg.norm(face - shine_at, axis=-1) < .034), .9) * .9 * head)[..., None] * np.array([.85, 1, 1])
        dark(soft(((u - s * .070) / .0085) ** 2 + ((v + .078) / .0055) ** 2 < 1, 1.4), .8)   # nostrils
        for k in range(4):   # gills
            z0 = -1.42 - .15 * k; m = soft((X3 * s > .3) & (np.abs(Z3 - z0 - .10 * Y3) < .017) & (np.abs(Y3 + .12) < .34), 1.2); C[:] = C * (1 - .55 * m[..., None])
    spots = np.zeros((h, w)); r = np.random.default_rng(2)   # the tiny pits on the snout
    for _ in range(45):
        a1, b1 = r.normal(0, .075), r.normal(-.065, .035); spots = np.maximum(spots, ((u - a1) ** 2 + (v - b1) ** 2 < r.uniform(.0014, .0027) ** 2) * r.uniform(.2, .45))
    dark(gaussian_filter(spots, .8 * SS), .9)
    fog = 1 - np.exp(-(.21 if not turn else .07) * np.clip(grid(dist[I]) - (3.5 if not turn else away), 0, None)); C = C * (1 - fog[..., None]) + np.array([.012, .125, .20]) * fog[..., None]
    C = np.clip(C, 0, None); C = .92 * C / (1 + .28 * C); rgb = np.clip(C, 0, 1) ** (1 / 1.9)
    al = M * (1 - .45 * np.clip(fog * 1.05 - .40, 0, 1)); pre = np.concatenate([rgb * al[..., None], al[..., None]], -1).reshape(H, SS, W, SS, 4).mean((1, 3))
    out = np.where(pre[..., 3:] > 0, pre[..., :3] / np.maximum(pre[..., 3:], 1e-4), 0); im = np.concatenate([out, pre[..., 3:]], -1)
    return Image.fromarray((np.clip(im, 0, 1) * 255).astype("uint8"), "RGBA").crop((60, 12, 840, 502) if not turn else (0, 47, 900, 613)).resize(CELL, Image.LANCZOS)

if __name__ == "__main__":
    here = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "images")
    jobs = [(v, k) for v in VIEWS for k in range(FRAMES)]
    with Pool() as pool: pics = dict(zip(jobs, pool.map(draw, jobs, 1)))
    for v in VIEWS:
        sheet = Image.new("RGBA", (CELL[0] * 4, CELL[1] * 4))
        for k in range(FRAMES): sheet.paste(pics[v, k], (k % 4 * CELL[0], k // 4 * CELL[1]))
        sheet.save(os.path.join(here, "archery-shark-%s.webp" % v), quality=80, method=6)
        sheet.resize((384 * 4, 240 * 4), Image.LANCZOS).save(os.path.join(here, "archery-shark-%s-small.webp" % v), quality=80, method=6)   # for phones
