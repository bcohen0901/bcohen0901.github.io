"""Draw the banner art from landmark templates of AVERAGE faces (no individual's face).
Run: python3 banner-art/make_banners.py   (writes images/banner-*.svg)"""
from pathlib import Path
import numpy as np
from scipy.spatial import Delaunay

SRC = Path.home() / "Desktop/Avg faces"
OUT = Path(__file__).resolve().parent.parent / "images"
W, H = 900, 420
LINE, GOLD = "#d5e6df", "#e0c37a"

def load(name):
    L = (SRC / name).read_text().split("\n")
    n = int(L[0]); pts = np.array([[float(v) for v in l.split()[:2]] for l in L[1:n+1]])
    m = int(L[n+1]); lines = []; i = n + 2
    for _ in range(m):
        lines.append([int(v) for v in L[i+2].split()]); i += 3
    return pts, lines

def fit(pts, cx, cy, h, ref=None):
    lo, hi = pts.min(0), pts.max(0)
    return (pts - (lo + hi) / 2) * (h / (hi[1] - lo[1])) + [cx, cy]

def smooth(p):
    """Catmull-Rom path through points."""
    if len(p) < 3: return "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in p)
    closed = np.allclose(p[0], p[-1]); d = f"M{p[0][0]:.1f},{p[0][1]:.1f}"
    for i in range(len(p) - 1):
        a = p[i-1] if i else (p[-2] if closed else p[0]); b, c = p[i], p[i+1]
        e = p[i+2] if i + 2 < len(p) else (p[1] if closed else p[-1])
        q, r = b + (c - a) / 6, c - (e - b) / 6
        d += f" C{q[0]:.1f},{q[1]:.1f} {r[0]:.1f},{r[1]:.1f} {c[0]:.1f},{c[1]:.1f}"
    return d

def curves(p, lines, o=.9, w=1.6, col=LINE):
    d = " ".join(smooth(p[l]) for l in lines if len(l) > 2)
    return f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-opacity="{o}" stroke-linecap="round"/>'

def mesh(p, o=.3, w=.7, col=LINE):
    e = set()
    for t in Delaunay(p).simplices:
        for a, b in ((0,1),(1,2),(2,0)): e.add(tuple(sorted((t[a], t[b]))))
    d = " ".join(f"M{p[a][0]:.1f},{p[a][1]:.1f}L{p[b][0]:.1f},{p[b][1]:.1f}" for a, b in sorted(e))
    return f'<path d="{d}" stroke="{col}" stroke-width="{w}" stroke-opacity="{o}" fill="none"/>'

def dots(p, o=.9, r=1.9, col=GOLD):
    return f'<g fill="{col}" fill-opacity="{o}">' + "".join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}"/>' for x, y in p) + "</g>"

def save(name, *parts):
    (OUT / f"banner-{name}.svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}">' + "".join(parts) + "</svg>")

if __name__ == "__main__":
    allf, L = load("AVG_All.tem")
    # Home: one average face going from landmarks, to outline, to full mesh
    a, b, c = (fit(allf, x, 215, 370) for x in (150, 440, 730))
    save("home", dots(a, .75), curves(b, L, .8), dots(b, .5, 1.5), mesh(c, .45), curves(c, L, 1, 1.9), dots(c, 1))
    # Research: averages of different groups laid over each other
    names = ["CFD-AF-AVG.tem", "CFD-BM-AVG.tem", "CFD-LF-AVG.tem", "CFD-WM-AVG.tem"]
    save("research", *[curves(fit(load(n)[0], 330 + 120*i, 215, 370), L, .5 + .14*i, 1.5, GOLD if i == 3 else LINE) for i, n in enumerate(names)])
    # Publications: a row of small faces
    save("publications", *[curves(fit(load(n)[0], 130 + 210*i, 215, 235), L, .85, 1.3) + dots(fit(load(n)[0], 130 + 210*i, 215, 235), .55, 1.1) for i, n in enumerate(names)])
    # Software: wireframe only, cropped in close
    p = fit(allf, 560, 230, 640); save("software", mesh(p, .5, 1), dots(p, 1, 2.8))
    # Teaching: landmarks beside the finished outline
    a, b = fit(allf, 330, 215, 370), fit(allf, 690, 215, 370)
    save("teaching", mesh(a, .4), dots(a, .9), curves(b, L, .95, 1.9))
    # CV: a single quiet outline
    p = fit(allf, 700, 215, 370); save("cv", curves(p, L, .85, 1.7), dots(p, .8, 1.6))
