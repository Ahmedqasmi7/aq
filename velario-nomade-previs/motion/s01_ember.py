# f1-6: ember streak crosses frame on a curved path w/ motion-blurred sparks, f6 = white-gold burst flash
import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from mdlib import *
from mdlib import _xx, _yy
out = sys.argv[1]; os.makedirs(out, exist_ok=True)
N = 6
P = 1200
sx = rng.uniform(-1, 1, P); sv = rng.normal(0, 1, (P, 2)); life = rng.uniform(0.3, 1, P); birth = rng.uniform(0, 1, P)
def path(u):  # u 0..1 across, gentle S curve, lower-left to upper-right
    x = -120+u*(W+240); y = H*0.66-u*H*0.30+np.sin(u*np.pi*1.5)*90
    return x, y
for f in range(N):
    img = np.zeros((H, W, 3), np.float32)+OBS
    acc = np.zeros((H, W, 3), np.float32)
    if f < 5:
        sub = 24
        for s in range(sub):
            u = (f+s/sub)/5.0
            u = ein(u, 1.6)*0.85+0.08
            hx, hy = path(u)
            # head core
            splat(acc, [hx], [hy], [5.0/sub*6], HOT, r=10)
            # trail
            for k in range(1, 45):
                tx, ty = path(max(0, u-k*0.006))
                splat(acc, [tx], [ty], [(1-k/45)**2*0.9/sub*6], AMB+GOLD*0.3, r=4+k*0.15)
        # sparks shed from trail
        for i in range(0, P, 1):
            ub = birth[i]*min(1, (f+1)/5)*0.85+0.08
            if ub > ein((f+1)/5, 1.6)*0.85+0.08: continue
            age = ((f+1)/5*0.93-ub)/life[i]
            if age < 0 or age > 1: continue
            bx, by = path(ub)
            x = bx+sv[i, 0]*age*120; y = by+sv[i, 1]*age*120+age*age*80
            splat(acc, [x], [y], [1.8*(1-age)], GOLD*0.8+HOT*0.2*(1-age), r=1.7)
        img = img+acc
        img = bloom(img, strength=1.6, thresh=0.3, radii=(8, 30, 90))
    else:
        # burst flash frame: overexposed warm-white with radial falloff from ember end
        hx, hy = path(0.93)
        d = np.hypot(_xx-hx, _yy-hy)
        img = OBS+(HOT*1.4)*np.exp(-d/900)[..., None]+IVO*0.25
    img = finish(img, f, grain=0.04)
    save(img, f'{out}/{f+1:03d}.png')
print('ok')
