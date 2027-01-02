"""Draws the two great white shark pictures for Archery Quiz (images/archery-shark.webp and images/archery-shark-open.webp).
A simple 3D model of a shark facing the camera, lit from above through water. Our own model: no photo is used.
Run: python3 scripts/draw_shark.py   (needs numpy, scipy and Pillow)"""
import os, sys
import numpy as np
from PIL import Image
from scipy.interpolate import PchipInterpolator
from scipy.ndimage import gaussian_filter, distance_transform_edt

W, H, SS = 900, 660, 2
w, h = W * SS, H * SS
CAM = np.array([0.0, -0.42, 3.3])
T = np.array([0, .03, .1, .25, .5, .9, 1.4, 2.0, 2.8, 3.7, 4.7, 5.6, 6.3, 6.8])   # distance behind the nose
R = np.array([.0, .17, .31, .48, .66, .84, .98, 1.05, 1.02, .84, .55, .28, .15, .1])   # half width of the body there
fine = np.linspace(0, 6.8, 6000); rad = PchipInterpolator(np.sqrt(T), R)(np.sqrt(fine)); rad = np.where(fine < .25, rad, gaussian_filter(rad, 60, mode="nearest")); slope = np.minimum(np.hypot(1, np.gradient(rad, fine)), 2.5)
JAW = [0.0]   # how far the lower jaw hangs down
mid = lambda t: (-0.080 * np.maximum(t - .6, 0) ** 2, 0.05 * np.minimum(t, 3) - .02 * t)
unit = lambda v: np.array(v, float) / np.linalg.norm(v)

def blade(p, root, tip, chord, c, k, sweep, power=.75):
    """A fin: a flat shape from root to tip. c: half its length at the root. k: half its thickness."""
    root, tip = np.array(root, float), np.array(tip, float); s = tip - root; L = np.linalg.norm(s); s /= L
    n = unit(np.cross(s, chord)); ch = np.cross(n, s); q = p - root
    u = q @ s / L; uc = np.clip(u, 0, 1); cc = c * (1 - uc) ** power + .012; kk = k * (1 - uc) + .012
    a, b = q @ ch - sweep * uc ** 2, q @ n
    return np.maximum((np.sqrt((a / cc) ** 2 + (b / kk) ** 2) - 1) * kk, (np.abs(u - .5) - .5) * L)

def body(p):
    t = np.clip(-p[:, 2], 0, 6.8); x, y = mid(t); r = np.interp(t, fine, rad); low = .88 + JAW[0] * np.exp(-((t - .5) / .9) ** 2)
    dx, dy = (p[:, 0] - x) / 1.06, (p[:, 1] - y) / np.where(p[:, 1] > y, .90, low); d = (np.hypot(dx, dy) - r) / np.interp(t, fine, slope); out = np.maximum(np.maximum(p[:, 2], -6.8 - p[:, 2]), 0)
    return np.where(out > 0, np.hypot(np.maximum(d, 0), out), d)

def scene(p):
    def at(t): return mid(np.array(t))
    x2, y2 = at(2.1); x3, _ = at(3.1); x6, y6 = at(6.5)
    d = [body(p),
         blade(p, (x2 + .72, -.42, -1.9), (2.75, -1.32, -2.9), (.1, .3, -1), .62, .13, -.0),
         blade(p, (x2 - .72, -.42, -1.9), (-2.85, -1.25, -2.9), (-.1, .3, -1), .62, .13, .0),
         blade(p, (x2 - .02, .78, -2.2), (x3 - .30, 2.35, -3.3), (-.42, 0, -1), .68, .11, .0),
         blade(p, (x6, y6, -6.4), (x6 - .55, 2.5, -7.6), (-.75, 0, -1), .55, .08, .0),
         blade(p, (x6, y6, -6.4), (x6 - .5, -2.1, -7.4), (-.75, 0, -1), .5, .08, .0)]
    d = np.array(d); k = .13; e = np.exp(-np.clip(d, -2, 4) / k)   # joins the parts with a soft edge
    return -k * np.log(e.sum(0) + 1e-30), d.argmin(0)

def draw(opening, path):
    JAW[0] = opening * 2.1
    yy, xx = np.mgrid[0:h, 0:w]; sx, sy = (xx - w * .5) / (w * .5), -(yy - h * .5) / (w * .5)
    D = np.stack([sx * .60, sy * .60 + .03, -np.ones_like(sx)], -1).reshape(-1, 3); D /= np.linalg.norm(D, axis=1)[:, None]
    n = len(D); dist = np.full(n, 2.6); live = np.arange(n); hit = np.zeros(n, bool); part = np.zeros(n, int); near = np.full(n, 9.)
    for _ in range(150):
        d, k = scene(CAM + D[live] * dist[live, None]); near[live] = np.minimum(near[live], d); ok = d < .004
        hit[live[ok]] = True; part[live[ok]] = k[ok]; dist[live] += np.where(ok, 0, np.clip(d * .55, .002, .5)); live = live[~ok & (dist[live] < 13)]
        if not len(live): break
    I = np.where(hit)[0]; P = CAM + D[I] * dist[I, None]; e = .006
    N = np.stack([scene(P + e * v)[0] - scene(P - e * v)[0] for v in np.eye(3)], -1); N /= np.linalg.norm(N, axis=1)[:, None] + 1e-9
    grid = lambda v, fill=0.: (lambda a: (a.__setitem__(I, v), a.reshape(h, w))[1])(np.full(n, fill))
    rng = np.random.default_rng(7); noise = lambda s: (lambda a: a / a.std())(gaussian_filter(rng.standard_normal((h, w)), s * SS))
    px, py, pz = P.T; t = np.clip(-pz, 0, 6.8); cy = mid(t)[1]; rel = (py - cy) / (np.interp(t, fine, rad) + .05)
    pat = (noise(9) * .5 + noise(3) * .3 + noise(1.2) * .2).reshape(-1)[I]; fleck = noise(.7).reshape(-1)[I]
    edge = -.34 + .07 * pat + .10 * np.cos(px * 5) * (t < 1.5); up = 1 / (1 + np.exp(-(rel - edge) / .045)); up = np.where(part[I] == 0, up, np.where(N[:, 1] > -.25, 1, .55))
    alb = np.outer(up, [.17, .245, .285]) + np.outer(1 - up, [.66, .74, .75]); alb *= (1 + .10 * pat + .05 * fleck)[:, None]
    web = np.abs(noise(11).reshape(-1)[I]); ray = np.clip(1 - web * 2.4, 0, 1) ** 2 * np.clip(N[:, 1], 0, 1)   # bright lines of light from the waves above
    top = np.clip(N @ unit([.12, 1, .28]), 0, 1); front = np.clip(N @ unit([.1, .25, 1]), 0, 1); half = unit([.1, .9, .9])
    shine = np.clip(N @ half, 0, 1) ** 26 * .42 * (1 + .25 * pat)
    col = alb * (np.outer(top ** 1.15, [1.15, 1.42, 1.48]) + np.outer(front ** 1.6, [.20, .30, .34]) + np.array([.03, .075, .105]) + np.outer(1 - up, [.10, .16, .19])) + np.outer(shine, [.75, .95, 1]) + np.outer(ray * .34, [.7, .95, 1])
    rim = (1 - np.clip(-(N * D[I]).sum(1), 0, 1)) ** 3; col += np.outer(rim * np.clip(N[:, 1] + .2, 0, 1), [.10, .24, .30])
    C = np.zeros((n, 3)); C[I] = col; C = C.reshape(h, w, 3); M = hit.reshape(h, w)
    # the face is painted on, in picture units: u across from the nose, v up
    u, v = sx * .79 + .015, sy * .79 - .105; head = M & (grid(t, 9.) < 2.4)
    def dark(m, amount, tint=(.01, .025, .035)): C[:] = C * (1 - (m * amount * head)[..., None]) + np.array(tint) * (m * amount * head)[..., None]
    soft = lambda m, s: gaussian_filter(m.astype(float), s * SS)
    a = np.abs(u); wide = .232
    q = np.clip(a / wide, 0, 1); lipU = -.135 - .078 * q ** 2 + .006 * noise(7) * .3; gap = opening * np.sqrt(np.clip(1 - q ** 2.3, 0, 1)); lipL = lipU - gap
    mouth = (a < wide) & (v < lipU) & (v > lipL)
    dark(soft(mouth, 9), .75); dark(soft((np.abs(a - wide - .012) < .012) & (np.abs(v + .222 + (a - wide) * 1.2) < .045), 3), .8)   # folds at the corners
    deep = np.clip((lipU - v) / (gap + 1e-6), 0, 1); gum = np.exp(-((lipU - v) / .012) ** 2) + np.exp(-((v - lipL) / .012) ** 2)
    inside = np.stack([.022 + .16 * gum + .03 * deep, .006 + .05 * gum + .006 * deep, .010 + .055 * gum + .008 * deep], -1); C = np.where((mouth & M)[..., None], inside, C)
    def teeth(lip, sign, count, tall, seed, back):
        r = np.random.default_rng(seed); ed = np.linspace(-wide * .93, wide * .93, count + 1)
        for i in range(count):
            c, half_w = (ed[i] + ed[i + 1]) / 2, (ed[1] - ed[0]) * .5 * r.uniform(.86, 1.02); f = 1 - .62 * (abs(c) / wide) ** 1.7; L = tall * f * r.uniform(.72, 1.1); lean = c * .10 + r.uniform(-.004, .004)
            down = (lip - v) * sign; f2 = np.clip(down / L, 0, 1); inn = (down > -.004) & (down < L) & (np.abs(u - c - lean * f2) < half_w * (1 - f2) ** .82)
            s = (u - c - lean * f2) / (half_w * (1 - f2) + 1e-4); lit = (.60 + .26 * (1 - s ** 2) - .22 * (s > .25) * s) * (.55 + .45 * np.clip(down / .018, 0, 1)) * back * (.9 + .05 * noise(2))
            m = gaussian_filter((inn & M).astype(float), .5)[..., None]; C[:] = C * (1 - m) + np.stack([lit * .90, lit * .97, lit * .93], -1) * m
    teeth(lipU - .004, 1, 13, .026 + opening * .19, 3, .62); teeth(lipL + .002, -1, 13, .020 + opening * .15, 5, .68); teeth(lipU, 1, 12, .029 + opening * .27, 11, 1.05)
    for s in (-1, 1):
        ex, ey = s * .205, .006; r2 = ((u - ex) / .021) ** 2 + ((v - ey) / .019) ** 2
        dark(soft(((u - ex) / .046) ** 2 + ((v - ey - .004) / .034) ** 2 < 1, 6), .8); dark(soft(r2 < 1, .8), 1, (.003, .005, .008))
        g = soft(((u - ex + .006) / .0042) ** 2 + ((v - ey - .008) / .0036) ** 2 < 1, .9); C += (g * .55 * head)[..., None] * np.array([.8, 1, 1])
        nx = u * s - .088; dark(soft((np.abs(v + .072 - nx * 1.1 - 6 * nx ** 2) < .0055) & (np.abs(nx) < .024), 1.6), .92)
    spots = np.zeros((h, w)); r = np.random.default_rng(2)   # the tiny pits on the snout
    for _ in range(90):
        a1, b1 = r.normal(0, .075), r.normal(-.065, .035); spots = np.maximum(spots, ((u - a1) ** 2 + (v - b1) ** 2 < r.uniform(.0014, .0027) ** 2) * r.uniform(.3, .75))
    dark(gaussian_filter(spots, .8 * SS), .9)
    for x0, y0, x1, y1 in ((.05, .09, .125, .045), (.065, .105, .13, .068), (-.03, .13, -.085, .095)):   # old scars
        f = np.clip(((u - x0) * (x1 - x0) + (v - y0) * (y1 - y0)) / ((x1 - x0) ** 2 + (y1 - y0) ** 2), 0, 1); g = np.exp(-(((u - x0 - f * (x1 - x0)) ** 2 + (v - y0 - f * (y1 - y0)) ** 2) / .0000045)) * np.sin(np.pi * np.clip(f, .03, .97)); C += (g * .20 * head)[..., None]
    fog = 1 - np.exp(-.21 * np.clip(grid(dist[I]) - 3.5, 0, None)); C = C * (1 - fog[..., None]) + np.array([.012, .125, .20]) * fog[..., None]
    C = np.clip(C, 0, None); C = .80 * C / (1 + .30 * C); rgb = np.clip(C, 0, 1) ** (1 / 1.9)
    al = M * (1 - .45 * np.clip(fog * 1.25 - .35, 0, 1)); pre = np.concatenate([rgb * al[..., None], al[..., None]], -1).reshape(H, SS, W, SS, 4).mean((1, 3))
    out = np.where(pre[..., 3:] > 0, pre[..., :3] / np.maximum(pre[..., 3:], 1e-4), 0); im = np.concatenate([out, pre[..., 3:]], -1)
    Image.fromarray((np.clip(im, 0, 1) * 255).astype("uint8"), "RGBA").crop((60, 10, 840, 500)).save(path, quality=80, method=6)

if __name__ == "__main__":
    here = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "images")
    draw(.035, os.path.join(here, "archery-shark.webp")); draw(.17, os.path.join(here, "archery-shark-open.webp"))
