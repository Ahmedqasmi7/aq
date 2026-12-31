"""NOMADE Origin of a Scent - full 296f compositor. Usage: python3 comp.py outdir [first last]"""
import sys, os, subprocess, functools, numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(__file__))
from mdlib import *
from mdlib import _xx, _yy

S = '/tmp/claude-0/s/242261611449/scratchpad/'
ST = S + 'stock/v/'; SH = S + 'shopclips/'; MD = S + 'md/'
out = sys.argv[1]; os.makedirs(out, exist_ok=True)
F0, F1 = (int(sys.argv[2]), int(sys.argv[3])) if len(sys.argv) > 3 else (1, 296)

@functools.lru_cache(maxsize=40)
def clip(path, t0, n, speed=1.0, w=None):
    """n frames at 24fps from t0 seconds, playback speed. returns float array (n,h,w,3)"""
    src_fps = 24*speed
    vf = f"fps={src_fps}"
    if w: vf += f",scale={w}:-2:flags=lanczos"
    cmd = ['ffmpeg', '-v', 'error', '-ss', str(t0), '-i', path, '-vf', vf, '-frames:v', str(n), '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-']
    raw = subprocess.run(cmd, capture_output=True, check=True).stdout
    pr = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries', 'stream=width,height', '-of', 'csv=p=0', path], capture_output=True, text=True).stdout.split(',')
    sw, shh = int(pr[0]), int(pr[1])
    if w: sw, shh = w, int(round(shh*w/sw/2))*2
    a = np.frombuffer(raw, np.uint8).reshape(-1, shh, sw, 3).astype(np.float32)/255
    if len(a) < n: a = np.concatenate([a, np.repeat(a[-1:], n-len(a), 0)])
    return a

def srgb2lin(a): return a**2.2
def cover(fr, zoom=1.0, cx=0.5, cy=0.5, rot=0.0, ow=W, oh=H):
    """crop source to fill ow x oh with zoom, centre cx,cy (0..1 of source)"""
    sh, sw = fr.shape[:2]
    s = max(ow/sw, oh/sh)*zoom
    cw, chh = ow/s, oh/s
    x0 = np.clip(cx*sw-cw/2, 0, sw-cw); y0 = np.clip(cy*sh-chh/2, 0, sh-chh)
    im = Image.fromarray((np.clip(fr, 0, 1)*255).astype(np.uint8))
    if rot:
        im = im.rotate(rot, resample=Image.BICUBIC, center=(x0+cw/2, y0+chh/2))
    im = im.resize((ow, oh), Image.LANCZOS, box=(x0, y0, x0+cw, y0+chh))
    return np.asarray(im, np.float32)/255

def deblack(img, region=1.0):
    """label contrast curve: crushes the grey sheen on the black label, keeps white/ivory type bright.
    only low-saturation pixels (gold type and amber glass are left alone)."""
    l = img.mean(2); sat = img.max(2)-img.min(2)
    lc = np.clip((l-0.15)/(0.58-0.15), 0, None)*0.72
    lc = np.where(l > 0.58, l*0.72/0.58*0+np.maximum(l, 0.72), lc)
    ratio = np.where(l > 1e-4, lc/np.maximum(l, 1e-4), 1.0)
    w = region*np.clip((0.17-sat)/0.07, 0, 1)
    return img*(1+w*(ratio-1))[..., None]

def grade(img, warm=0.6, contrast=1.15, sat=0.85, lift=True):
    l = img.mean(-1, keepdims=True)
    img = l+(img-l)*sat
    tint = np.array([1.06, 0.97, 0.84], np.float32)
    img = img*(1+(tint-1)*warm)
    img = np.clip((img-0.5)*contrast+0.5, 0, None)
    # shadows to obsidian, highlights toward warm gold
    lum = img.mean(-1, keepdims=True)
    img = img+(HOT-img)*np.clip(lum-0.82, 0, 1)*0.4
    if lift: img = np.maximum(img, OBS*0.9)
    return img

def sharpen(img, amt=0.6, r=1.2):
    return img+(img-blur(img, r))*amt

def circle_mask(cx, cy, r, feather=2.0):
    d = np.hypot(_xx-cx, _yy-cy)
    return np.clip((r-d)/feather+0.5, 0, 1)[..., None]

def flare(img, x, y, k=1.0, streak=True):
    d = np.hypot(_xx-x, _yy-y)
    img = img+HOT*np.exp(-d/90)[..., None]*1.2*k+AMB*np.exp(-d/420)[..., None]*0.5*k
    if streak:
        img = img+HOT*(np.exp(-np.abs(_yy-y)/5)*np.exp(-np.abs(_xx-x)/700))[..., None]*0.9*k
    return img

def smear(a, b, t, horizontal=True):
    """luma-led directional smear wipe from a to b"""
    lum = b.mean(-1, keepdims=True)
    pos = (_xx/W if horizontal else _yy/H)[..., None]
    m = np.clip((t*1.6-pos-lum*0.4)/0.25+0.5, 0, 1)
    mixed = a*(1-m)+b*m
    # streak blur along axis proportional to edge
    edge = 4*m*(1-m)
    bl = blur(mixed, 18)
    return mixed*(1-edge)+bl*edge

EC = MD+'outEC/'; I23 = MD+'out23/'; E01 = MD+'out01/'
def png(p): return np.asarray(Image.open(p).convert('RGB'), np.float32)/255
def pnga(p):
    a = np.asarray(Image.open(p), np.float32)/255; return a[..., :3], a[..., 3:4]

BD = S + 'bottle/D_'
def bot(shot, i):
    return png(f'{BD}{shot}/{i:03d}.png')

def bottle_pending(f, label):
    """placeholder ONLY for internal layout; never ships"""
    img = np.zeros((H, W, 3), np.float32)+OBS
    return flare(img, W/2, H*0.5, 0.25, False)

_r = np.random.default_rng(21)
DUST = np.column_stack([_r.uniform(200, W+300, 2500), _r.uniform(300, H-200, 2500), _r.uniform(-260, -90, 2500), _r.uniform(-60, 10, 2500), _r.uniform(0, 6.28, 2500), _r.uniform(0.15, 0.9, 2500)**2])

def frame(f):
    # ---------- 01-02 ember + burst ----------
    if f <= 6:
        return None, png(f'{E01}{f:03d}.png')
    # ---------- 03 profile 7-12: silhouette profile, warm key from right, slow push ----------
    if f <= 12:
        k = f-7
        fr = clip(ST+'597.mp4', 15.0, 6)[k]
        img = cover(fr, 1.45+0.03*k, 0.57, 0.42)
        img = grade(img, 0.9, 1.45, 0.7)
        img = flare(img, W*0.08, H*0.36, 0.35, False)
        return None, img
    # ---------- 04 3x3 grid -> CT disc 13-15 ----------
    if f <= 15:
        k = f-13
        srcs = ['46225', '7304', '597', '34627', '29344', '2205', '4149', '171', '7320']
        img = np.zeros((H, W, 3), np.float32)+OBS
        gap = 10; cw = (W-gap*4)/3; chh = (H-gap*4)/3
        col = ease(k/2)
        for i, s in enumerate(srcs):
            r, c = divmod(i, 3)
            fr = clip(ST+s+'.mp4', 1.0, 3, 1.0, 640)[k]
            tile = cover(fr, 1.0, ow=int(cw), oh=int(chh))
            tile = grade(tile, 0.7)
            x = int(gap+c*(cw+gap)); y = int(gap+r*(chh+gap))
            # collapse toward centre
            cx0, cy0 = x+cw/2, y+chh/2
            x = int(cx0+(W/2-cx0)*col-cw/2); y = int(cy0+(H/2-cy0)*col-chh/2)
            x0, y0 = max(0, x), max(0, y); x1, y1 = min(W, x+int(cw)), min(H, y+int(chh))
            img[y0:y1, x0:x1] = tile[y0-y:y1-y, x0-x:x1-x]
        if k == 2:  # CT disc: radial scan ring over centre
            d = np.hypot(_xx-W/2, _yy-H/2)
            ring = np.exp(-((d-330)**2)/60)+np.exp(-((d-250)**2)/30)*0.5
            img = img*circle_mask(W/2, H/2, 340, 3)+OBS*(1-circle_mask(W/2, H/2, 340, 3))
            img = img+GOLD*ring[..., None]*1.3
        return None, img
    # ---------- 05 whip 16 ----------
    if f == 16:
        a = cover(clip(ST+'46225.mp4', 1.0, 1, 1.0, 640)[0], 1.2)
        img = grade(a, 0.8)
        img = blur(img, 6)
        acc = np.zeros_like(img)
        for s in range(-12, 13):
            acc += np.roll(img, s*14, axis=1)
        return None, acc/25
    # ---------- B1 agarwood 17-35: incense smoke + embers on twos, push-in ----------
    if f <= 35:
        k = f-17
        on = (k//2) % 2 == 0
        if on:
            fr = clip(ST+'50951.mp4', 4.0, 19)[k]
            img = cover(fr, 1.15+0.012*k, 0.55, 0.5)
            img = img*np.array([1.0, 0.72, 0.38])
            img = grade(img, 0.6, 1.3, 1.0)
        else:
            fr = clip(ST+'1962.mp4', 2.0, 19)[k]
            img = cover(fr, 1.3+0.01*k, 0.4, 0.55)*np.array([1.0, 0.7, 0.36])
            img = grade(img, 0.6, 1.35, 1.0)
        img = sharpen(img, 0.4)
        return 'B1', img
    # ---------- 07 smear 36-38 ----------
    if f <= 38:
        t = (f-35)/3
        a = grade(cover(clip(ST+'50951.mp4', 4.8, 1)[0]*np.array([1.0, 0.72, 0.38]), 1.35, 0.55, 0.5), 0.6, 1.3, 1.0)
        b = grade(cover(clip(ST+'7320.mp4', 1.0, 1)[0], 1.0, 0.47, 0.5), 0.9, 1.25, 0.8)
        return None, smear(a, b, t)
    # ---------- B2 nomad 39-52: robed figure walking dunes, low push ----------
    if f <= 52:
        k = f-39
        fr = clip(ST+'7320.mp4', 1.0+k/24, 1)[0]
        img = cover(fr, 1.0+0.012*k, 0.47+0.004*k, 0.5)
        img = grade(img*np.array([1.0, 0.86, 0.62]), 0.9, 1.3, 0.8)
        if k in (6, 7):  # beat flash frames (obsidian/ivory punctuation)
            img = img*0.25+IVO*0.75 if k == 6 else img*0.35
        return 'B2', sharpen(img, 0.5)
    # ---------- 09 smear 53 ----------
    if f == 53:
        a = grade(cover(clip(ST+'7320.mp4', 1.6, 1)[0]*np.array([1.0, 0.86, 0.62]), 1.17, 0.53, 0.5), 0.9, 1.3, 0.8)
        b = grade(cover(clip(ST+'597.mp4', 0.0, 1)[0], 1.0, 0.62, 0.5), 0.8, 1.2, 0.8)
        return None, smear(a, b, 0.5, False)
    # ---------- B3 sunrise 54-76: silhouette against sun, anamorphic flare, flicker ----------
    if f <= 76:
        k = f-54
        fr = clip(ST+'597.mp4', 0.0+k/24, 1)[0]
        img = cover(fr, 1.0+0.008*k, 0.48, 0.5)
        img = grade(img, 0.85, 1.3, 0.8)
        img = sharpen(img, 0.4)
        fl = 0.7+0.3*np.sin(k*1.7)+(0.5 if k in (0, 11) else 0)
        img = flare(img, W*0.17, H*0.40, fl)
        return 'B3', img
    # ---------- 11 crocus 77-84 / 12 rose 85-90: plate inside circle on obsidian ----------
    if f <= 90:
        crocus = f <= 84
        k = f-(77 if crocus else 85)
        src = ST+('34627.mp4' if crocus else '29344.mp4')
        fr = clip(src, 3.0 if crocus else 1.0, 8)[k]
        r = 300+18*k
        plate = grade(cover(fr, 1.45, 0.52, 0.42 if crocus else 0.45), 0.4 if crocus else 0.55, 1.2, 0.95)
        m = circle_mask(W/2, H/2, r, 2)
        img = OBS*(1-m)+plate*m
        d = np.hypot(_xx-W/2, _yy-H/2)
        img = img+GOLD*np.exp(-((d-r-14)**2)/3)[..., None]*0.9  # hairline ring
        return None, img
    # ---------- B4 circles 91-102: iris match-cut zoom-through ----------
    if f <= 102:
        k = f-91
        z = 1.0+ein(k/11, 2)*5.0
        fr = clip(ST+'29344.mp4', 1.3, 12)[k]
        plate = grade(cover(fr, 1.45*z, 0.52, 0.45), 0.55, 1.2, 0.95)
        r = (300+18*6)*z
        m = circle_mask(W/2, H/2, r, 2)
        nxt = grade(cover(clip(SH+'hd-spiral.mp4', 1.0, 12)[k], 1.0+0.1*k/11), 0.4, 1.15, 0.9)
        img = nxt*(1-m)+plate*m if k > 7 else OBS*(1-m)+plate*m
        d = np.hypot(_xx-W/2, _yy-H/2)
        img = img+GOLD*np.exp(-((d-r-14)**2)/3)[..., None]*0.9
        return None, img
    # ---------- 14 radiograph 103-114: BOTTLE (Gemini) ----------
    if f <= 114:
        k = f-103
        x = bot('xray', k+1)
        lum = x.mean(axis=2, keepdims=True)
        lum = np.clip((lum-0.18)/0.8, 0, 1)**2.6
        sy = H*(0.08+0.84*eout((k+1)/12, 2))
        rev = np.clip((sy-_yy)/90+0.5, 0, 1)[..., None]
        edge = np.exp(-((_yy-sy)/10)**2)[..., None]
        img = OBS + lum*rev*(IVO*0.55+GOLD*0.45)
        img = img + (GOLD*0.9+HOT*0.3)*edge*(0.25+lum*3.0)
        img = img + bloom(lum*rev*GOLD*0.6, 0.8, thresh=0.0, radii=(6, 24))*0.6
        return 'BOTTLE-radiograph', img
    # ---------- 15 flash 115 ----------
    if f == 115:
        return None, np.zeros((H, W, 3), np.float32)+IVO*1.1
    # ---------- 16 amber flood 116-128: macro bubbles, rack focus ----------
    if f <= 128:
        k = f-116
        fr = clip(SH+'hd-bubbles.mp4', 1.0, 13)[k]
        img = cover(fr, 1.05+0.01*k)
        bl = max(0, 6-k)*1.5
        if bl: img = blur(img, bl)
        return None, grade(img, 0.5, 1.2, 1.0)
    # ---------- 17 hero 129-144, 18 atomizer 145-151: BOTTLE ----------
    if f <= 151:
        k = f-129
        img = grade(bot('hero', k+1) if k < 16 else bot('macro', k-15), 0.25, 1.05, 1.0, lift=False)
        if k < 16:  # deepen the label black (same treatment as the end card)
            img = deblack(img)
        return 'BOTTLE-hero', img
    # ---------- 19 black 152-155 ----------
    if f <= 155:
        return None, np.zeros((H, W, 3), np.float32)+OBS*0.6
    # ---------- 20 nebula 156-171: gold vortex pull-through ----------
    if f <= 171:
        k = f-156
        fr = clip(SH+'hd-spiral.mp4', 3.0, 16)[k]
        img = grade(cover(fr, 1.0+0.25*ein(k/15, 2)), 0.5, 1.2, 1.0)
        if k < 6:  # grow out of a single point of light, as the reference does
            rr = 30+(H*0.75)*eout(k/6, 3)
            d = np.sqrt((_xx-W/2)**2+(_yy-H*0.5)**2)
            m = np.clip((rr-d)/(rr*0.35+1), 0, 1)[..., None]
            core = np.exp(-(d/(18+20*k))**2)[..., None]*(1.4-0.2*k)
            img = img*m+OBS*0.6*(1-m)+(HOT*0.6+GOLD*0.4)*core
        return None, img
    # ---------- 21 profile gold mist 172-196: profile silhouette, gold dust drift, burns to ivory ----------
    if f <= 196:
        k = f-172
        fr = clip(ST+'597.mp4', 16.4, 25)[k]
        img = cover(fr, 1.2+0.01*k, 0.56, 0.42)
        img = grade(img*np.array([1.0, 0.84, 0.6]), 0.9, 1.45, 0.9)
        acc = np.zeros((H, W, 3), np.float32)
        t = k/24
        px = DUST[:, 0]+DUST[:, 2]*t; py = DUST[:, 1]+DUST[:, 3]*t+np.sin(DUST[:, 4]+t*3)*12
        band = H*0.40+(px-W/2)*0.35
        wgt = DUST[:, 5]*np.exp(-((py-band)/170)**2)*2.2
        splat(acc, px, py, wgt, GOLD*0.7+HOT*0.3, r=1.4+DUST[:, 5].mean()*2)
        mist = np.exp(-((_yy-(H*0.40+(_xx-W/2)*0.35))/260)**2)*(0.55+0.45*np.sin(_xx/140+t*2.5))
        acc += (GOLD*0.18)*mist[..., None]
        img = img+bloom(acc, 1.2, thresh=0.0, radii=(4, 16))*1.0
        burn = ein((k-17)/7, 2)
        img = img*(1-burn)+IVO*burn
        return None, img
    # ---------- 22 ivory 197-202 ----------
    if f <= 202:
        return None, np.zeros((H, W, 3), np.float32)+IVO
    # ---------- 23 halftone -> infinity 203-242 ----------
    if f <= 242:
        return None, png(f'{I23}{f-202:03d}.png')
    # ---------- EC 243-290: bottle plate (Gemini) under kinetic type ----------
    if f <= 290:
        k = f-243
        base = grade(bot('ec', k+1), 0.2, 1.05, 1.0, lift=False)
        # deepen the label black to match the Shopify label (gold/white type is saturated or bright, so it is spared)
        box = (np.clip((_xx-300)/40, 0, 1)*np.clip((780-_xx)/40, 0, 1)*np.clip((_yy-760)/40, 0, 1)*np.clip((1300-_yy)/40, 0, 1))
        base = deblack(base, box)
        # pull the floor down so the stat line and URL read
        fl = 1-0.62*np.clip((_yy-1290)/330, 0, 1)**0.8
        side = 1-0.35*np.clip(np.abs(_xx-W/2)/(W/2), 0, 1)**2*np.clip((_yy-1290)/200, 0, 1)
        base = base*(fl*side)[..., None]
        if k < 18:
            lv = clip(S+'lv/lv_C3pwDbZoSE5.mp4', 29.2, 18)[k]
            sc_ = 0.78+0.004*k
            lw_, lh_ = int(W*sc_), int(H*sc_)
            small = np.asarray(Image.fromarray((np.clip(cover(lv),0,1)*255).astype(np.uint8)).resize((lw_, lh_), Image.LANCZOS), np.float32)/255
            can = np.zeros((H, W, 3), np.float32)+OBS; am = np.zeros((H, W, 1), np.float32)
            ox, oy = (W-lw_)//2, 430-int(40*k/17)
            ys, ye = oy, min(H, oy+lh_)
            can[ys:ye, ox:ox+lw_] = small[:ye-ys]; am[ys:ye, ox:ox+lw_] = 1
            am = blur(np.repeat(am, 3, 2), 150)[..., :1]
            lv = blur(can*am+OBS*(1-am), 15)
            lv = grade(lv*0.62, 0.4, 1.1, 0.9)
            mix = ease(np.clip((k-11)/6, 0, 1))
            base = lv*(1-mix)+base*mix
        rgb, a = pnga(f'{EC}{f-242:03d}.png')
        return 'BOTTLE-ec', base*(1-a)+rgb*a
    # ---------- 24 strobe 291-296 ----------
    pat = 'WWBBWB'[f-291]
    base = IVO if pat == 'W' else OBS*0.5
    return None, np.zeros((H, W, 3), np.float32)+base


for f in range(F0, F1+1):
    tag, img = frame(f)
    if f > 6 and not (203 <= f <= 242):
        img = finish(img, f, grain=0.04)
    save(np.clip(img, 0, 1), f'{out}/{f:03d}.png')
    print(f, tag or '', flush=True)
