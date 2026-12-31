import sys, os, numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(__file__))
from mdlib import *
out = sys.argv[1]; os.makedirs(out, exist_ok=True)
N = 40; SS = 2
sp = 24
gx, gy = np.meshgrid(np.arange(sp/2, W, sp), np.arange(sp/2, H, sp))
px = gx.ravel().astype(np.float32); py = gy.ravel().astype(np.float32)
n = len(px)
cx, cy = W/2, H*0.46
# infinity targets
a = 400
M = 2200
t = np.linspace(0, 2*np.pi, M, endpoint=False)
den = 1+np.sin(t)**2
tx = cx+a*np.cos(t)/den; ty = cy+a*np.sin(t)*np.cos(t)/den
# slight thickness jitter so stroke reads as tapered calligraphic line
off = rng.normal(0, 1, M)*(5+5*np.abs(np.cos(t)))
nx = -np.gradient(ty); ny = np.gradient(tx); nn = np.hypot(nx, ny)+1e-6
tx += off*nx/nn; ty += off*ny/nn
# choose dots closest to centre for the curve
d = np.hypot(px-cx, (py-cy)*0.8)
p = np.exp(-(d/520)**2)+0.02; p/=p.sum()
sel = rng.choice(n, M, replace=False, p=p)
ang_d = np.arctan2(py[sel]-cy, px[sel]-cx)
ang_t = np.arctan2(ty-cy, tx-cx)
order_d = sel[np.argsort(ang_d)]; order_t = np.argsort(ang_t)
target = {int(i): int(j) for i, j in zip(order_d, order_t)}
is_sel = np.zeros(n, bool); is_sel[sel] = True
tgt_x = px.copy(); tgt_y = py.copy(); tparam = np.zeros(n)
for i, j in target.items():
    tgt_x[i] = tx[j]; tgt_y[i] = ty[j]; tparam[i] = t[j]
delay = rng.uniform(0, 0.35, n)
swirl = rng.uniform(0.6, 1.4, n)*np.sign(rng.normal(size=n))
for f in range(N):
    T = f/(N-1)
    # camera dolly: slow push 1.0 -> 1.12 around centre
    z = 1.0+0.12*ease(T)
    # halftone light field: warm beam sweeping diagonally (sunrise echo)
    beam_pos = -0.4+1.6*T
    u = (px/W*0.8+py/H*0.6)
    field = np.exp(-((u-beam_pos)**2)/0.06)*1.0+0.30+0.12*np.sin(px*0.013+py*0.009+T*6)
    r_half = np.clip(field, 0, 1)*sp*0.46
    # morph progress per dot
    m = ease((T-0.22-delay*0.5)/0.5)
    m = np.where(is_sel, m, 0)
    # curved path: lerp + perpendicular swirl
    lx = px+(tgt_x-px)*m; ly = py+(tgt_y-py)*m
    dxv = tgt_x-px; dyv = tgt_y-py
    sw = np.sin(np.pi*m)*0.22*swirl
    lx += -dyv*sw; ly += dxv*sw
    r_inf = 3.0
    r = r_half*(1-m)+r_inf*m
    # non-selected dots fade + shrink after T>0.3
    fade = 1-ease((T-0.3-delay*0.4)/0.45)
    alpha = np.where(is_sel, 1.0, fade)
    # non-selected dots drift outward (depth parallax) as they fade
    drift = ein((T-0.25-delay*0.3)/0.6, 2)*260
    rad = np.hypot(px-cx, py-cy)+1e-3
    lx = np.where(is_sel, lx, lx+(px-cx)/rad*drift)
    ly = np.where(is_sel, ly, ly+(py-cy)/rad*drift)
    r = np.where(is_sel, r, r*(0.3+0.7*fade))
    # glint travelling along infinity once formed
    gl = np.zeros(n)
    if T > 0.62:
        gp = ((T-0.62)/0.38)*2*np.pi*1.0 - np.pi/2
        dd = np.angle(np.exp(1j*(tparam-gp)))
        gl = np.where(is_sel, np.exp(-dd**2/0.08)*ease((T-0.62)/0.1), 0)
    # project camera
    X = (lx-cx)*z+cx; Y = (ly-cy)*z+cy
    im = Image.new('F', (W*SS, H*SS), 0.0)
    gim = Image.new('F', (W*SS, H*SS), 0.0)
    dr = ImageDraw.Draw(im); dg = ImageDraw.Draw(gim)
    vis = (alpha > 0.02) & (r*z > 0.3) & (X > -20) & (X < W+20) & (Y > -20) & (Y < H+20)
    for x, y, rr, al, g in zip(X[vis], Y[vis], (r*z)[vis], alpha[vis], gl[vis]):
        rr *= SS; x *= SS; y *= SS
        dr.ellipse((x-rr, y-rr, x+rr, y+rr), fill=float(al))
        if g > 0.01: dg.ellipse((x-rr, y-rr, x+rr, y+rr), fill=float(g))
    core = ease((T-0.6)/0.3)
    if core > 0:
        tt = np.linspace(0, 2*np.pi, 1200); dd2 = 1+np.sin(tt)**2
        lxs = cx+a*np.cos(tt)/dd2; lys = cy+a*np.sin(tt)*np.cos(tt)/dd2
        pts = [(((x-cx)*z+cx)*SS, ((y-cy)*z+cy)*SS) for x, y in zip(lxs, lys)]
        dr.line(pts+[pts[0]], fill=float(0.55*core), width=int(3*SS))
    L = np.asarray(im.resize((W, H), Image.BOX))
    G = np.asarray(gim.resize((W, H), Image.BOX))
    # colour: halftone gold, deepen to amber where light weak; glint hot
    warm = np.clip(field.mean(), 0, 1)
    col = GOLD*0.92
    img = OBS[None, None, :]+L[..., None]*col[None, None, :]*1.0
    img += G[..., None]*HOT*2.2
    # once formed the infinity glows
    img = bloom(img, strength=0.9+1.2*ease((T-0.55)/0.4), thresh=0.45)
    img = finish(img, f, grain=0.03)
    save(img, f'{out}/{f+1:03d}.png')
    print(f, flush=True)
