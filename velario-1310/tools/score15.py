# v15 "THE $49 SECRET" score: sectioned by act, one 120 BPM grid. Cold open: drone + heartbeat, a sub hit on every
# slammed word. Board: ticking clock, pins, stamps. Cover-up: hushed groove. Tape: static. Slip: the groove starts, then
# a record scratch and dead air on OOPS. Leak: four-on-the-floor drive. Paper: whoosh + impact. Lab: pulse, scanner
# beeps, stamp. Receipt: printer, rip, kaching on $49. Verdict: full beat with pad. Case closed: stamp, then the end
# card sustain with a kaching on $129. Narrator and creators ride ~10 dB over the bed; -14 LUFS.
# Usage: score15.py 60|90 out.wav MG FG
import numpy as np, subprocess, json, os, sys
from scipy.signal import butter, sosfilt
V = sys.argv[1]; OUT = sys.argv[2]; MG = float(sys.argv[3]); FG = float(sys.argv[4])
SR = 48000; D = f"/tmp/claude-0/s/698467489436/scratchpad/v15{V}/"
R = "/home/user/aq/velario-1310/"; FX9 = R + "reel-src/sfx9/"; FX10 = R + "reel-src/sfx10/"
TL = json.load(open(D + "timeline.json")); PL = TL["plan"]; END = TL["END"]; END_T = TL["END_T"]
BT = 0.5; rng = np.random.default_rng(15)
N = int(END * SR); B = np.zeros((N, 2)); FXB = np.zeros((N, 2)); VO = np.zeros(N)
def put(buf, t, x, g=1.0):
    i = int(round(t * SR))
    if i < 0: x = x[-i:]; i = 0
    if i >= N: return
    j = min(N, i + len(x)); buf[i:j] += x[:j - i] * g
_c = {}
def wav(p, ch=2):
    if p not in _c:
        raw = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-ac", str(ch), "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout
        a = np.frombuffer(raw, np.float32).astype(np.float64); _c[p] = a.reshape(-1, ch) if ch == 2 else a
    return _c[p]
tt = lambda n: np.arange(n) / SR
st2 = lambda y, w=1.0: np.stack([y, y * w], 1)
mf = lambda m: 440 * 2 ** ((m - 69) / 12)
lp = lambda y, f: sosfilt(butter(2, f, fs=SR, output="sos"), y)
def stomp(g=1.0):
    t = tt(int(0.45 * SR)); f = 42 + 120 * np.exp(-t * 30); y = np.tanh(3.0 * np.sin(2 * np.pi * np.cumsum(f) / SR)) * np.exp(-t * 6)
    n = rng.standard_normal(len(t)) * np.exp(-t * 40); y += 0.35 * sosfilt(butter(2, [150, 900], btype="band", fs=SR, output="sos"), n); return st2(y) * g
def heart(g=1.0):
    t = tt(int(0.3 * SR)); y = np.sin(2 * np.pi * (48 + 30 * np.exp(-t * 25)) * t) * np.exp(-t * 14); return st2(lp(y, 300)) * g
def clap(g=1.0, room=1.0):
    n = int(0.4 * SR); t = tt(n); y = np.zeros(n)
    for d in (0, 0.011, 0.022, 0.033): k = int(d * SR); y[k:] += rng.standard_normal(n - k) * np.exp(-t[:n - k] * (55 if d < 0.033 else 9 / room))
    y = sosfilt(butter(2, [800, 3200], btype="band", fs=SR, output="sos"), y); return np.stack([y, y * 0.85], 1) * g
def hat(g=1.0):
    n = int(0.05 * SR); y = sosfilt(butter(4, 8000, "hp", fs=SR, output="sos"), rng.standard_normal(n)) * np.exp(-tt(n) * 100); return np.stack([y * 0.8, y], 1) * g
def sub(f, dur, g=1.0):
    t = tt(int(dur * SR)); y = np.tanh(1.6 * np.sin(2 * np.pi * f * t)) * np.minimum(1, t / 0.01) * np.exp(-t * 1.4)
    fo = int(0.03 * SR); y[-fo:] *= np.linspace(1, 0, fo); return st2(y) * g
def boom(g=1.0):                                    # trailer hit: sub drop + noise burst
    t = tt(int(1.6 * SR)); y = np.sin(2 * np.pi * np.cumsum(30 + 90 * np.exp(-t * 6)) / SR) * np.exp(-t * 2.2)
    y += 0.4 * lp(rng.standard_normal(len(t)), 1200) * np.exp(-t * 9); return st2(np.tanh(1.4 * y)) * g
def brass(midis, dur=0.42, g=1.0):
    n = int(dur * SR); t = tt(n); y = np.zeros(n)
    for m in midis:
        for dt in (-0.08, 0, 0.08): y += ((t * mf(m) * 2 ** (dt / 12)) % 1 * 2 - 1)
    out = np.zeros(n); cut = 700 + 4200 * np.minimum(1, t / 0.04) * np.exp(-t * 5)
    for k in range(0, n, 256): out[k:k + 256] = sosfilt(butter(2, min(cut[k], 20000), fs=SR, output="sos"), y[k:k + 256])
    out *= np.minimum(1, t / 0.006) * np.exp(-t * 4); return np.stack([out, out * 0.92], 1) * g / len(midis)
def pad(midis, dur, g=1.0):
    n = int(dur * SR); t = tt(n); y = np.zeros(n)
    for m in midis:
        for dt in (-0.18, -0.07, 0.05, 0.16): y += np.sin(2 * np.pi * mf(m) * 2 ** (dt / 12) * t) + 0.3 * np.sin(4 * np.pi * mf(m) * 2 ** (dt / 12) * t)
    y = lp(y, 2200) * np.minimum(1, t / 0.35) * np.minimum(1, (dur - t) / 0.4)
    return np.stack([y, np.roll(y, 300)], 1) * g / (len(midis) * 4)
def riser(dur, g=1.0):
    n = int(dur * SR); t = tt(n); y = rng.standard_normal(n); out = np.zeros(n)
    for k in range(0, n, 512):
        fc = 400 + 9000 * (k / n) ** 2; out[k:k + 512] = sosfilt(butter(2, [fc, min(fc * 1.6, 22000)], btype="band", fs=SR, output="sos"), y[k:k + 512])
    return st2(out * (t / dur) ** 2) * g
def pluck(m, dur, g=1.0, bright=1.0):
    n = int(dur * SR); t = tt(n); y = np.zeros(n)
    for dt in (-0.06, 0.06): y += (t * mf(m) * 2 ** (dt / 12)) % 1 * 2 - 1
    y += 0.5 * np.sin(2 * np.pi * mf(m - 12) * t)
    out = np.zeros(n); cut = 500 + 5500 * bright * np.exp(-t * 14)
    for k in range(0, n, 256): out[k:k + 256] = sosfilt(butter(2, min(cut[k], 20000), fs=SR, output="sos"), y[k:k + 256])
    out *= np.minimum(1, t / 0.003) * np.exp(-t * 5); return np.stack([out, np.roll(out, 240)], 1) * g
def blip(f0, f1, dur, g=1.0):
    t = tt(int(dur * SR)); f = f0 + (f1 - f0) * np.minimum(1, t / dur); y = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 22) * np.minimum(1, t / 0.002)
    return st2(y) * g
def tick(g=1.0):
    n = int(0.012 * SR); y = sosfilt(butter(2, [2500, 6000], btype="band", fs=SR, output="sos"), rng.standard_normal(n)) * np.exp(-tt(n) * 300); return st2(y) * g
def tock(g=1.0):
    n = int(0.03 * SR); y = sosfilt(butter(2, [900, 2200], btype="band", fs=SR, output="sos"), rng.standard_normal(n)) * np.exp(-tt(n) * 160); return st2(y) * g
def glitch(g=1.0):
    n = int(0.16 * SR); t = tt(n); y = rng.standard_normal(n); y = np.round(y * 3) / 3
    y = sosfilt(butter(2, [300, 5000], btype="band", fs=SR, output="sos"), y) * (np.sin(2 * np.pi * 37 * t) > 0) * np.exp(-t * 18)
    return np.stack([y, np.roll(y, 90)], 1) * g
def static(dur, g=1.0):
    n = int(dur * SR); y = sosfilt(butter(2, [1500, 9000], btype="band", fs=SR, output="sos"), rng.standard_normal(n)) * (0.6 + 0.4 * (rng.random(n // 800 + 1).repeat(800)[:n]))
    f = int(0.03 * SR); y[:f] *= np.linspace(0, 1, f); y[-f:] *= np.linspace(1, 0, f); return np.stack([y, np.roll(y, 50)], 1) * g
def drone(midis, dur, g=1.0):
    n = int(dur * SR); t = tt(n); y = np.zeros(n)
    for m in midis:
        for dt in (-0.1, 0.1): y += (t * mf(m) * 2 ** (dt / 12)) % 1 * 2 - 1
    y = lp(y, 600) * (0.75 + 0.25 * np.sin(2 * np.pi * 0.4 * t))
    y *= np.minimum(1, t / 0.6) * np.minimum(1, (dur - t) / 0.5); return np.stack([y, np.roll(y, 400)], 1) * g / (2 * len(midis))
def bleep(dur):
    t = tt(int(dur * SR)); y = 0.5 * np.sin(2 * np.pi * 1000 * t); f = int(0.005 * SR); y[:f] *= np.linspace(0, 1, f); y[-f:] *= np.linspace(1, 0, f); return y
def fx(name, t, g=1.0):
    p = FX9 + name + ".mp3" if os.path.exists(FX9 + name + ".mp3") else FX10 + name + ".mp3"; put(FXB, t, wav(p), g)
CHD = [[41, 48, 53], [37, 44, 49], [39, 46, 51], [36, 43, 48]]; RT = [29, 25, 27, 24]
# act windows: each act runs from its first item to the next act's first item
acts = []
for p in PL:
    if not acts or acts[-1][0] != p["act"]: acts.append([p["act"], p["s0"], None])
for a, b in zip(acts, acts[1:]): a[2] = b[1]
acts[-1][2] = END_T
def grid(t0, t1): k = int(np.ceil(t0 / BT - 1e-6)); return [(j, j * BT) for j in range(k, int(t1 / BT + 1e-6)) if j * BT < t1 - 0.02]
by = {p["act"]: p for p in PL}
for act, t0, t1 in acts:
    dur = t1 - t0
    if act == "cold":
        put(B, t0, drone([29, 36, 41], dur + 0.3, 1.0)); put(B, t1 - 1.6, riser(1.6, 0.5))
        for k in np.arange(t0 + 0.06, t1 - 0.2, 0.92): put(B, k, heart(0.9)); put(B, k + 0.22, heart(0.6))
        offs = {21: (0.0, 1.78, 2.36, 3.42, 3.98), 25: (0.0, 1.47, 2.29, 2.58, 3.09)}.get(PL[0]["n"], (0.06, 1.66, 3.98, 4.42))
        for o in offs: put(B, t0 + o, sub(mf(29), 1.0, 0.9)); put(FXB, t0 + o, glitch(0.3))
        put(B, t0, boom(1.0)); fx("impact", t0, 1.0); fx("impact", t0 + offs[2], 0.8); fx("impact", t0 + offs[3], 0.8)
        if PL[0]["n"] in (21, 25):                         # alarm: two-tone siren under the first two seconds
            ts_ = np.arange(int(2.2 * SR)) / SR; f = np.where((ts_ * 4).astype(int) % 2 == 0, 880, 660)
            sir = 0.12 * np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * np.exp(-ts_ * 0.6); sir = lp(sir, 3000)
            put(FXB, t0, np.stack([sir, sir], 1))
    elif act == "suspect":
        put(B, t0, drone([29, 36, 41], dur + 0.3, 0.9)); put(B, t0, brass([41, 48, 53], 0.8, 0.7))
        for k, t in grid(t0, t1): put(B, t, tick(0.25))
        fx("shutter", t0, 1.0); fx("shutter", t0 + 2.72, 1.0); fx("whoosh", t0 + 0.25, 0.5); put(B, t0 + 3.45, sub(mf(29), 1.0, 0.8)); fx("stamp", t0 + 3.45, 0.8)
    elif act in ("board", "board2", "title"):
        put(B, t0, drone([25, 32, 37] if act != "title" else [29, 36, 41], dur + 0.3, 0.9))
        for k, t in grid(t0, t1): put(B, t, tock(0.5) if k % 2 == 0 else tick(0.4))
        if act == "title": fx("impact", t0 + 0.2, 1.0); put(B, t0 + 0.2, boom(0.8))
        if act == by.get("board", by["board2"])["act"]:
            for j in range(6): fx("tap", t0 + 0.05 + j * (0.16), 0.5)
            put(FXB, t0 + (0.9 if act == "board2" else 1.5), riser(0.5, 0.25))
        if act == "board2":
            for j in range(6): fx("stamp", t0 + 2.05 + j * 0.1, 0.35)
    elif act == "coverup":                           # hushed groove
        for k, t in grid(t0, t1):
            beat = k % 4; bar = k // 4; c = CHD[bar % 4]
            if beat in (0, 2): put(B, t, stomp(0.5))
            put(B, t + BT / 2, hat(0.1))
            if beat == 0: put(B, t, drone(c, BT * 4, 0.7)); put(B, t, sub(mf(RT[bar % 4] + 12), BT * 3.8, 0.35))
            put(B, t + BT / 2, pluck(c[(k * 2 + 1) % 3] + 24, BT * 0.5, 0.1, 0.5))
    elif act == "tape":
        put(B, t0, static(dur, 0.35)); put(B, t0, drone([29, 36], dur, 0.6)); fx("tap", t0 + 0.2, 0.5); put(FXB, t0 + 0.76, glitch(0.7))
    elif act == "meet":
        put(B, t0, boom(0.8)); fx("impact", t0 + 0.15, 0.9); put(B, t0, drone([29, 36, 41], dur + 0.1, 0.8))
    elif act == "role":                              # freeze-frame intro: hit + stamp, music holds
        put(B, t0, sub(mf(29), 0.6, 0.9)); fx("shutter", t0, 1.0); fx("stamp", t0 + 0.22, 0.9); put(FXB, t0, glitch(0.4))
    elif act == "target":
        put(B, t0, drone([25, 32, 37], dur + 0.2, 1.0)); fx("whoosh", t0, 0.7); put(B, t0 + 1.08, boom(0.8)); fx("impact", t0 + 1.08, 0.8)
        for k in np.arange(t0 + 0.1, t1 - 0.1, 0.25): put(FXB, k, tick(0.35))
    elif act == "plan":
        put(B, t0, drone([29, 36, 41], dur + 0.2, 0.8))
        for k, t in grid(t0, t1): put(B, t, tock(0.5) if k % 2 == 0 else tick(0.4))
        fx("stamp", t0 + 0.9, 0.6); fx("stamp", t0 + 2.2, 0.6); fx("rip", t0 + 2.75, 0.6)
    elif act == "vault":
        put(B, t0, drone([25, 32, 37, 44], dur + 0.1, 1.0)); put(B, t0, riser(1.2, 0.7)); put(B, t0 + 1.2, boom(1.1)); fx("impact", t0 + 1.2, 1.1); fx("stamp", t0 + 1.2, 0.8)
    elif act == "take":
        put(B, t0, drone([29, 36, 41], dur + 0.2, 0.7))
        for k, t in grid(t0, t1): put(B, t, sub(mf(29), BT * 0.45, 0.5)); put(B, t + BT / 2, hat(0.1))
        for dt in (0.75, 1.25, 2.25): fx("kaching", t0 + dt, 0.6); put(B, t0 + dt, stomp(0.8))
    elif act == "getaway":
        put(B, t0, drone([29, 36], dur + 0.2, 0.7)); fx("stamp", t0 + 0.15, 0.6); fx("whoosh", t0 + 1.1, 0.6)
        fx("kaching", t0 + 1.24, 1.0); put(B, t0 + 1.24, boom(0.7))
    elif act == "exhibit":
        put(B, t0, boom(0.9)); fx("impact", t0 + 0.1, 0.9); put(B, t0, drone([25, 32, 37], dur + 0.2, 1.0)); put(B, t1 - 1.2, riser(1.2, 0.6)); fx("stamp", t0 + 0.1, 0.8)
    elif act == "reveal":
        put(B, t0, drone([25, 32, 37, 44], dur + 0.1, 1.0)); put(B, t0, riser(dur, 0.8))
        for k in np.arange(t0, t1 - 0.1, 0.46): put(B, k, heart(0.9))
    elif act == "reveal2":
        put(B, t0, boom(1.2)); fx("impact", t0, 1.2); put(B, t0, brass([41, 48, 53, 60], 1.0, 0.9)); fx("rip", t0 + 0.03, 0.8)
    elif act in ("leak1", "leak", "another", "money", "evidence", "crew", "proof"):   # the drive
        for k, t in grid(t0, t1):
            beat = k % 4; bar = k // 4; c = CHD[bar % 4]
            put(B, t, stomp(0.8))
            if beat in (1, 3): put(B, t, clap(0.55))
            for j in range(2): put(B, t + j * BT / 2, hat(0.18 if j == 0 else 0.11))
            if beat == 0: put(B, t, drone(c, BT * 4, 0.8)); put(B, t, sub(mf(RT[bar % 4] + 12), BT * 3.8, 0.55))
        if act == "another":
            fx("shutter", t0, 0.9); fx("shutter", t0 + 0.98, 0.9); fx("stamp", t0 + 0.35, 0.6); fx("stamp", t0 + 1.3, 0.6)
    elif act == "oops":                              # music dies: scratch, stamp, a single boom
        fx("scratch", t0 - 0.05, 1.2); fx("stamp", t0 + 0.02, 0.9); put(B, t0 + 0.12, boom(0.7))
    elif act == "paper":
        fx("whoosh", t0, 0.9); fx("impact", t0 + 0.55, 1.0); put(B, t0 + 0.55, boom(0.8)); put(B, t0, drone([29, 36, 41], dur + 0.2, 0.7))
    elif act in ("lab", "labclip", "legit", "legit2", "legit3"):
        for k, t in grid(t0, t1):
            put(B, t, sub(mf(29 + (5 if (k // 8) % 2 else 0)), BT * 0.45, 0.45)); put(B, t + BT / 2, sub(mf(41), BT * 0.3, 0.2))
            if k % 2 == 0: put(B, t, hat(0.08))
            if k % 8 == 0: put(B, t, drone([29, 36, 41], BT * 8, 0.6))
        if act == "lab":
            for j in range(6): put(FXB, t0 + 0.15 + j * 0.18, blip(1800, 1900, 0.06, 0.25))
        if act == "legit":
            for j in range(4): put(FXB, t0 + 0.45 + j * 0.75, blip(1200, 2400, 0.12, 0.4))
            fx("stamp", t0 + 4.62, 1.1); put(B, t0 + 4.62, boom(0.7))
        if act in ("legit2", "legit3"): put(FXB, t0 + 0.1, blip(900, 1800, 0.15, 0.45))
    elif act == "who":
        put(B, t0, drone([25, 32, 37], dur + 0.2, 0.9))
        for j in range(3): put(B, t0 + 0.05 + j * 0.15, brass([[41, 48], [44, 51], [48, 55]][j], 0.35, 0.5)); fx("whoosh", t0 + 0.05 + j * 0.15, 0.3)
    elif act == "receipt":
        put(B, t0, drone([29, 36], dur + 0.2, 0.6)); fx("printer", t0 + 0.02, 0.9); fx("rip", t0 + 1.28, 1.1)
        fx("kaching", t0 + 1.42, 1.0); put(B, t0 + 1.42, boom(0.6)); put(B, t1 - 1.0, riser(1.0, 0.6))
    elif act in ("verdict", "praise"):                           # full beat
        for k, t in grid(t0, t1):
            beat = k % 4; bar = k // 4; c = CHD[bar % 4]
            put(B, t, stomp(0.95))
            if beat in (1, 3): put(B, t, clap(0.75, 1.4))
            for j in range(4): put(B, t + j * BT / 4, hat(0.2 if j % 2 == 0 else 0.12))
            if beat == 0: put(B, t, pad([m + 24 for m in c], BT * 4, 0.55)); put(B, t, drone(c, BT * 4, 0.7)); put(B, t, sub(mf(RT[bar % 4] + 12), BT * 3.8, 0.7))
            put(B, t + BT / 2, pluck(c[(k * 2 + 1) % 3] + 24, BT * 0.5, 0.16, 0.7))
    elif act in ("closed", "closed2"):
        put(B, t0, drone([29, 36, 41], dur + 0.2, 0.8))
        for k, t in grid(t0, t1): put(B, t, tock(0.4))
        if act == "closed2": fx("stamp", t0 + 0.05, 1.3); put(B, t0 + 0.05, boom(0.8))
put(B, END_T, sub(mf(41), 1.4, 0.8)); put(B, END_T, brass([65, 68, 72, 77], dur=1.2, g=0.7)); put(B, END_T, drone(CHD[0], END - END_T - 0.05, 0.8))
put(B, END_T, pad([65, 68, 72], END - END_T - 0.05, 0.5)); fx("kaching", END_T + 0.5, 0.9)
# shutter on every witness, glitch on every tear into footage
for i, p in enumerate(PL):
    if p["kind"] in "rs":
        fx("shutter", p["s0"], 0.45)
        if i and PL[i - 1]["kind"] not in "rs": put(FXB, p["s0"] - 0.03, glitch(0.5))
        if p.get("src") == "l08": put(B, p["s0"] + 0.45, stomp(0.9)); put(B, p["s0"] + 0.8, stomp(1.0))
        if p["act"] == "leak": fx("stamp", p["s0"] + 0.25, 0.5)
# voices
for p in PL:
    if p["kind"] in ("t", "f"): continue
    y = wav(D + p["id"] + ".wav", 1).copy(); f = int(0.008 * SR); y[:f] *= np.linspace(0, 1, f); y[-f:] *= np.linspace(1, 0, f)
    put(VO, p["s0"], y * (1.0 if p["kind"] == "n" else 1.0))
put(VO, TL["endvo"], wav(D + "endvo.wav", 1))
BL = np.zeros(N)
for p in PL:
    for a, b in p["bleeps"]:
        i, j = int(a * SR), int(b * SR); VO[i:j] = 0; bb = bleep((j - i) / SR)[:j - i]; BL[i:i + len(bb)] += bb
VO = VO + 0.12 * lp(VO, 200) + 0.25 * sosfilt(butter(2, [2200, 5500], btype="band", fs=SR, output="sos"), VO)
e = np.sqrt(np.convolve(VO ** 2, np.ones(int(0.05 * SR)) / int(0.05 * SR), "same")) + 1e-6; ref = np.percentile(e[e > 0.01], 70); VO = VO * np.clip((ref / e) ** 0.4, 0.7, 2.0)
SPK = VO + BL
env = np.convolve(np.abs(SPK), np.ones(int(0.03 * SR)) / int(0.03 * SR), "same")
duck = 1 / (1 + (env / 0.012) ** 1.2 * 0.8); duck = np.convolve(duck, np.ones(int(0.1 * SR)) / int(0.1 * SR), "same"); duck = np.clip(duck, 0.38, 1)
def norm(x): return x / (np.sqrt(np.mean(x[np.abs(x).sum(1) > 1e-4] ** 2)) + 1e-9)
BED = norm(B) * MG * duck[:, None] + norm(FXB) * FG * np.clip(duck, 0.6, 1)[:, None]
sp = np.convolve(np.abs(VO), np.ones(int(0.03 * SR)) / int(0.03 * SR), "same") > 0.02
print("speech-to-bed dB:", round(20 * np.log10(np.sqrt(np.mean(VO[sp] ** 2)) / np.sqrt(np.mean(BED[sp] ** 2))), 1))
BL = BL * np.sqrt(np.mean(VO[sp] ** 2)) / (np.sqrt(np.mean(BL[np.abs(BL) > 1e-3] ** 2)) + 1e-9) * 0.7 if np.any(BL) else BL
mix = BED + (VO + BL)[:, None]; raw = OUT + ".raw.wav"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f64le", "-ar", str(SR), "-ac", "2", "-i", "-", "-c:a", "pcm_s24le", raw], input=mix.tobytes(), check=True)
r = subprocess.run(["ffmpeg", "-hide_banner", "-i", raw, "-af", "loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"], capture_output=True, text=True).stderr
j = json.loads(r[r.rindex("{"):r.rindex("}") + 1])
ln = f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true,aresample=192000,alimiter=limit=0.81:level=false:attack=1:release=60,aresample=48000"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", raw, "-af", ln, "-c:a", "pcm_s16le", OUT], check=True); os.remove(raw); print("ok", END)
