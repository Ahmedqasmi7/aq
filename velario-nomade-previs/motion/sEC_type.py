import sys, os, numpy as np
from PIL import Image, ImageFont, ImageDraw
sys.path.insert(0, os.path.dirname(__file__))
from mdlib import *
out = sys.argv[1]; os.makedirs(out, exist_ok=True)
N = 48
def letters(txt, font, size, track):
    fnt = ImageFont.truetype(font, size)
    asc, desc = fnt.getmetrics()
    res = []
    for ch in txt:
        adv = fnt.getlength(ch)
        im = Image.new('L', (int(adv+size), asc+desc+size), 0)
        ImageDraw.Draw(im).text((size//2, size//2), ch, font=fnt, fill=255)
        res.append((np.asarray(im, np.float32)/255, adv))
    return res, asc+desc
def gold_fill(h, w, y0, spec_x):
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    g = np.clip((yy-y0)/max(h, 1), 0, 1)[..., None]
    col = HOT*(1-g)*0.35+GOLD*(1-abs(g-0.5)*1.2)+AMB*g*0.35
    sp = np.exp(-((xx+yy*0.35-spec_x)**2)/(2*30**2))[..., None]
    return np.clip(col+sp*HOT*0.45, 0, 2)
def place(canvas, alpha, mask, col, x, y):
    h, w = mask.shape
    x = int(round(x)); y = int(round(y))
    x0, y0 = max(0, x), max(0, y); x1, y1 = min(W, x+w), min(H, y+h)
    if x1 <= x0 or y1 <= y0: return
    m = mask[y0-y:y1-y, x0-x:x1-x][..., None]
    c = col[y0-y:y1-y, x0-x:x1-x] if col.ndim == 3 else col
    canvas[y0:y1, x0:x1] = canvas[y0:y1, x0:x1]*(1-m)+c*m
    alpha[y0:y1, x0:x1] = np.maximum(alpha[y0:y1, x0:x1], m[..., 0])
def line_layout(lts, track, size):
    advs = [a for _, a in lts]; total = sum(advs)+track*size*(len(lts)-1)
    xs = []; x = W/2-total/2
    for a in advs: xs.append(x); x += a+track*size
    return xs
NOM, nh = letters('NOMADE', CINZEL, 150, 0)
INS, ih = letters('INSPIRED BY LOUIS VUITTON OMBRÉ NOMADE', GLACIAL, 30, 0)
STAT, sh = letters('35% OIL  •  10+ HRS', GLACIAL, 40, 0)
PRICE, ph = letters('$49', CINZEL, 150, 0)
URL, uh = letters('wearvelario.com', GLACIAL, 38, 0)
for f in range(N):
    T = f
    canvas = np.zeros((H, W, 3), np.float32); alpha = np.zeros((H, W), np.float32)
    # 1. inspired line: tracking settles 0.6->0.28, fade, f0-14
    k = eout(f/14)
    tr = 0.6-0.32*k
    xs = line_layout(INS, tr, 30)
    for (m, a), x in zip(INS, xs):
        place(canvas, alpha, m*k*0.85, IVO*0.9, x-15, 250-15)
    # 2. NOMADE letters: blur-in + rise, stagger 2f starting f3
    tr = 0.26-0.10*eout((f-3)/22)
    xs = line_layout(NOM, tr, 150)
    spec = -300+(f-10)*55
    for i, ((m, a), x) in enumerate(zip(NOM, xs)):
        p = (f-3-i*2)/9
        if p <= 0: continue
        e = eout(p)
        bl = (1-e)*14
        mm = blur(m[..., None], bl)[..., 0] if bl > 0.5 else m
        col = gold_fill(m.shape[0], m.shape[1], 40, spec-x+40)
        place(canvas, alpha, mm*e, col, x-75, 320-75+(1-e)*60)
    # 3. hairline from centre out f12-24
    hl = eout((f-12)/12)
    if hl > 0:
        half = 260*hl
        y = 560
        canvas[y:y+2, int(W/2-half):int(W/2+half)] = GOLD*1.1
        alpha[y:y+2, int(W/2-half):int(W/2+half)] = 1
    # 4. bottom block: stats wipe f18-30, price snap f24, url f30-40
    wp = eout((f-18)/12)
    xs = line_layout(STAT, 0.22, 40)
    x_end = xs[0]-80+(xs[-1]-xs[0]+200)*wp
    for (m, a), x in zip(STAT, xs):
        if x > x_end: continue
        ed = np.clip((x_end-x)/80, 0, 1)
        place(canvas, alpha, m*ed, IVO, x-20, 1400-20)
    ps = (f-24)
    if ps >= 0:
        sc = 1+0.22*np.exp(-ps/2.2)*np.cos(ps*0.9)  # overshoot snap
        xs = line_layout(PRICE, 0.05, 150)
        flash = np.exp(-ps/2.0)
        for (m, a), x in zip(PRICE, xs):
            im = Image.fromarray((m*255).astype(np.uint8))
            nw, nhh = int(m.shape[1]*sc), int(m.shape[0]*sc)
            ms = np.asarray(im.resize((nw, nhh), Image.LANCZOS), np.float32)/255
            cxl = x-75+m.shape[1]/2; cyl = 1480-75+m.shape[0]/2
            col = gold_fill(nhh, nw, 30, 1e9)+HOT*flash*0.8
            place(canvas, alpha, ms, col, cxl-nw/2, cyl-nhh/2)
    uk = eout((f-30)/10)
    if uk > 0:
        xs = line_layout(URL, 0.12+0.2*(1-uk), 38)
        for (m, a), x in zip(URL, xs):
            place(canvas, alpha, m*uk*0.9, IVO*0.85, x-19, 1650-19+(1-uk)*14)
    rgba = np.dstack([np.clip(canvas, 0, 1), alpha])
    Image.fromarray((rgba*255+0.5).astype(np.uint8), 'RGBA').save(f'{out}/{f+1:03d}.png')
print('done')
