import numpy as np
from PIL import Image, ImageFilter, ImageFont, ImageDraw

W, H = 1080, 1920
FPS = 24
F = '/tmp/claude-0/s/242261611449/scratchpad/fonts/'
CINZEL = F + 'CinzelSite.ttf'
GLACIAL = F + 'Glacial.ttf'

def hexc(h):
    h = h.lstrip('#'); return np.array([int(h[i:i+2], 16) for i in (0, 2, 4)], np.float32) / 255.0

OBS = hexc('07060A'); GOLD = hexc('D4AF37'); AMB = hexc('C8781E'); IVO = hexc('F4EEE4')
HOT = hexc('FFE7B0')

rng = np.random.default_rng(7)

def ease(t):  # easeInOutCubic
    t = np.clip(t, 0, 1); return np.where(t < .5, 4*t**3, 1-(-2*t+2)**3/2)
def eout(t, p=3):
    t = np.clip(t, 0, 1); return 1-(1-t)**p
def ein(t, p=3):
    t = np.clip(t, 0, 1); return t**p

def splat(buf, x, y, w, col, r=1.0):
    """additive gaussian-ish splat of points (x,y px) weight w (N,), col (3,) or (N,3). r in px."""
    x = np.asarray(x); y = np.asarray(y); w = np.asarray(w, np.float32)
    col = np.asarray(col, np.float32)
    if col.ndim == 1: col = np.broadcast_to(col, (len(x), 3))
    k = max(1, int(np.ceil(r*2)))
    xi = np.floor(x).astype(int); yi = np.floor(y).astype(int)
    for dy in range(-k, k+1):
        for dx in range(-k, k+1):
            xx = xi+dx; yy = yi+dy
            d2 = (xx+.5-x)**2+(yy+.5-y)**2
            g = np.exp(-d2/(2*r*r))*w
            m = (xx >= 0) & (xx < buf.shape[1]) & (yy >= 0) & (yy < buf.shape[0]) & (g > 1e-4)
            for c in range(3):
                np.add.at(buf[..., c], (yy[m], xx[m]), g[m]*col[m, c])
    return buf

def _box1(a, k, axis):
    if k < 1: return a
    pad = [(0, 0)]*a.ndim; pad[axis] = (k+1, k)
    p = np.pad(a, pad, mode='edge')
    c = np.cumsum(p, axis=axis, dtype=np.float64)
    n = a.shape[axis]
    hi = np.take(c, np.arange(2*k+1, 2*k+1+n), axis=axis)
    lo = np.take(c, np.arange(0, n), axis=axis)
    return ((hi-lo)/(2*k+1)).astype(np.float32)

def blur(arr, r):
    """approx gaussian sigma r via 3 box passes"""
    k = max(0, int(round((np.sqrt(12*r*r/3+1)-1)/2)))
    out = arr.astype(np.float32)
    for _ in range(3):
        out = _box1(out, k, 0); out = _box1(out, k, 1)
    return out

def bloom(img, strength=0.8, radii=(6, 24, 70), thresh=0.55):
    hi = np.clip(img-thresh, 0, None)
    small = hi[::4, ::4]
    acc = np.zeros_like(small)
    for r in radii:
        acc += blur(small, r/4)
    acc_full = np.repeat(np.repeat(acc, 4, 0), 4, 1)[:img.shape[0], :img.shape[1]]
    return img+acc_full*strength/len(radii)

_grain = rng.normal(0, 1, (8, H, W)).astype(np.float32)
_yy, _xx = np.mgrid[0:H, 0:W].astype(np.float32)
_vig = 1-0.55*(((_xx-W/2)/(W*0.72))**2+((_yy-H/2)/(H*0.62))**2)
_vig = np.clip(_vig, 0, 1)**1.2

def finish(img, f, grain=0.035, vig=True, base=OBS):
    if vig:
        img = base+(img-base)*_vig[..., None]
    img = img+_grain[f % 8][..., None]*grain*(0.4+0.6*np.clip(img.mean(-1, keepdims=True)*2, 0, 1))
    # soft filmic shoulder
    img = 1-np.exp(-np.clip(img, 0, None)*1.15)
    img = img/(1-np.exp(-1.15))
    return np.clip(img, 0, 1)

def save(img, path):
    Image.fromarray((img*255+0.5).astype(np.uint8)).save(path)

def text_mask(txt, font, size, tracking=0.0, stroke=0):
    fnt = ImageFont.truetype(font, size)
    # per-letter layout with tracking
    widths = [fnt.getbbox(ch)[2]-fnt.getbbox(ch)[0] if ch != ' ' else size*0.3 for ch in txt]
    adv = [fnt.getlength(ch) for ch in txt]
    total = sum(adv)+tracking*size*(len(txt)-1)
    asc, desc = fnt.getmetrics()
    im = Image.new('L', (int(total+4*size), asc+desc+2*size), 0)
    d = ImageDraw.Draw(im)
    x = size; boxes = []
    for ch, a in zip(txt, adv):
        d.text((x, size), ch, font=fnt, fill=255, stroke_width=stroke, stroke_fill=255)
        boxes.append((x, a)); x += a+tracking*size
    bb = im.getbbox()
    im = im.crop(bb)
    boxes = [(bx-bb[0], a) for bx, a in boxes]
    return np.asarray(im, np.float32)/255.0, boxes
