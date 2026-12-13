# v11 score: original 120 BPM F-minor club bed under real creator speech (all synthesized), SFX on the edit's actions.
# Hook: impact + filtered groove. Cart line: groove stops dead on a record scratch, "DON'T CHECK OUT" stamp.
# Drop on the next creator, full groove through the proof run, riser into the offer, cash hit on "$109",
# stop + one chord ring under the end card. Speech is levelled per segment and kept ~10-11 dB over the bed.
import numpy as np, subprocess, json, os, sys
from scipy.signal import butter, sosfilt
SR = 48000; D = "/tmp/claude-0/s/698467489436/scratchpad/v11/"
R = "/home/user/aq/velario-1310/"; FX = R + "reel-src/sfx10/"; FX9 = R + "reel-src/sfx9/"
OUT = sys.argv[1]; MG = float(sys.argv[2]) if len(sys.argv) > 2 else 0.05; FG = float(sys.argv[3]) if len(sys.argv) > 3 else 0.05
TL = json.load(open(D + "timeline.json")); P = TL["plan"]; END = TL["END"]; END_T = TL["END_T"]
BT = 60 / TL["BPM"]; G = np.arange(0, END + 1, BT); rng = np.random.default_rng(11)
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
def kick(g=1.0):
    t = tt(int(0.32 * SR)); f = 46 + 150 * np.exp(-t * 42); y = np.tanh(2.6 * np.sin(2 * np.pi * np.cumsum(f) / SR)) * np.exp(-t * 8); y[:160] += np.linspace(0.7, 0, 160); return st2(y) * g
def sub(f, dur, g=1.0):
    t = tt(int(dur * SR)); y = np.tanh(1.8 * np.sin(2 * np.pi * f * t)) * np.minimum(1, t / 0.01) * np.exp(-t * 1.6)
    fo = int(0.03 * SR); y[-fo:] *= np.linspace(1, 0, fo); return st2(y) * g
HP = butter(4, 8000, "hp", fs=SR, output="sos"); BP = butter(2, [900, 2500], btype="band", fs=SR, output="sos")
def hat(g=1.0, dec=110):
    n = int(0.05 * SR); y = sosfilt(HP, rng.standard_normal(n)) * np.exp(-tt(n) * dec); return np.stack([y * 0.8, y], 1) * g
def ohat(g=1.0):
    n = int(0.22 * SR); y = sosfilt(HP, rng.standard_normal(n)) * np.exp(-tt(n) * 16); return np.stack([y, y * 0.8], 1) * g
def clap(g=1.0):
    n = int(0.22 * SR); t = tt(n); y = np.zeros(n)
    for d in (0, 0.009, 0.018, 0.027): k = int(d * SR); y[k:] += rng.standard_normal(n - k) * np.exp(-t[:n - k] * (60 if d < 0.027 else 18))
    y = sosfilt(BP, y); return np.stack([y, y * 0.9], 1) * g
def stab(midis, dur=0.22, g=1.0, cut0=5200):
    n = int(dur * SR); t = tt(n); y = np.zeros(n)
    for m in midis:
        f = 440 * 2 ** ((m - 69) / 12)
        for dt in (-0.1, 0, 0.1): y += ((t * f * 2 ** (dt / 12)) % 1 * 2 - 1)
    out = np.zeros(n); cut = 500 + cut0 * np.exp(-t * 16)
    for k in range(0, n, 256): out[k:k + 256] = sosfilt(butter(2, min(cut[k], 20000), fs=SR, output="sos"), y[k:k + 256])
    out *= np.exp(-t * 8) * np.minimum(1, t / 0.003); return np.stack([out * 0.9, out], 1) * g / len(midis)
def bell(m, g=1.0):
    n = int(1.2 * SR); t = tt(n); f = 440 * 2 ** ((m - 69) / 12); y = np.sin(2 * np.pi * f * t + 2.0 * np.exp(-t * 6) * np.sin(2 * np.pi * f * 3.5 * t)) * np.exp(-t * 3.5); return st2(y) * g
def riser(dur, g=1.0):
    n = int(dur * SR); t = tt(n); y = rng.standard_normal(n); out = np.zeros(n)
    for k in range(0, n, 512):
        fc = 400 + 9000 * (k / n) ** 2; out[k:k + 512] = sosfilt(butter(2, [fc, min(fc * 1.6, 22000)], btype="band", fs=SR, output="sos"), y[k:k + 512])
    return st2(out * (t / dur) ** 2) * g
CH = [[65, 68, 72], [63, 68, 72], [61, 65, 68], [60, 64, 67]]; RT = [41, 44, 37, 36]   # Fm Ab/Eb Db C ; sub roots
t_stop = P[1]["sp"]; t_drop = P[2]["t"]; t_offer = P[9]["t"]; t_end = END_T
for k, t0 in enumerate(G):
    if t0 >= t_end - 0.02: break
    beat = k % 4; bar = k // 4; c = CH[bar % 4]
    if t_stop - 0.02 <= t0 < t_drop - 0.02: continue                 # dead stop for the stamp
    hook = t0 < t_stop - 0.02
    if beat == 0: put(B, t0, sub(440 * 2 ** ((RT[bar % 4] - 69) / 12), BT * 3.8, 0.55 if hook else 0.8))
    put(B, t0, kick(0.8 if hook else 1.0))
    if not hook:
        if beat in (1, 3): put(B, t0, clap(0.85))
        put(B, t0 + BT / 2, ohat(0.35))
        for j in range(4): put(B, t0 + j * BT / 4, hat(0.4 if j % 2 == 0 else 0.22))
        put(B, t0 + BT / 2, stab(c, g=0.5)); put(B, t0 + BT * 0.75, stab(c, g=0.3))
        if beat == 0 and bar % 2 == 0: put(B, t0, bell(c[2] + 12, 0.22))
    else:
        put(B, t0 + BT / 2, stab(c, g=0.35, cut0=1600))
        for j in range(2): put(B, t0 + j * BT / 2, hat(0.25))
put(B, t_offer - BT * 2, riser(BT * 2, 0.8))
put(B, t_end, sub(440 * 2 ** ((41 - 69) / 12), 2.6, 0.8)); put(B, t_end, stab([65, 68, 72, 77], dur=1.8, g=0.8, cut0=3000)); put(B, t_end, bell(84, 0.4))
def fx(name, t, g=1.0, lib=FX): put(FXB, t, wav(lib + name + ".mp3"), g)
fx("impact", 0.0, 0.9, FX9)
fx("scratch", t_stop - 0.03, 1.1)
fx("stamp", t_stop + 0.12, 1.1, FX9)               # stamp lands
fx("impact", t_drop, 1.0, FX9)
for p in P[3:9]: fx("whoosh", p["t"] - 0.12, 0.35, FX9)
for w, t in P[4]["words"]:
    if w.startswith("35%"): fx("tick", t, 0.6)
for w, t in P[5]["words"]:
    if w == "10": fx("tick", t, 0.6)
for w, t in P[8]["words"]:
    if w.startswith("triples"): fx("pop", t, 0.7)
for w, t in P[9]["words"]:
    if w.startswith("$109"): fx("kaching", t, 1.0, FX9)
fx("impact", t_end, 0.9, FX9); fx("sparkle", t_end + 0.3, 1.6)
for p in P:
    y = wav(D + f"s{p['i']:02d}.wav", 1).copy(); f = int(0.01 * SR); y[:f] *= np.linspace(0, 1, f); y[-f:] *= np.linspace(1, 0, f)
    y = y[: int((p["end"] - p["t"]) * SR)]; put(VO, p["t"], y)
VO = VO + 0.12 * sosfilt(butter(2, 200, fs=SR, output="sos"), VO) + 0.3 * sosfilt(butter(2, [2200, 5500], btype="band", fs=SR, output="sos"), VO)
e = np.sqrt(np.convolve(VO ** 2, np.ones(int(0.05 * SR)) / int(0.05 * SR), "same")) + 1e-6; ref = np.percentile(e[e > 0.01], 70); VO = VO * np.clip((ref / e) ** 0.4, 0.7, 2.0)
env = np.convolve(np.abs(VO), np.ones(int(0.03 * SR)) / int(0.03 * SR), "same")
duck = 1 / (1 + (env / 0.012) ** 1.2 * 0.8); duck = np.convolve(duck, np.ones(int(0.12 * SR)) / int(0.12 * SR), "same"); duck = np.clip(duck, 0.32, 1)
def norm(x): return x / (np.sqrt(np.mean(x[np.abs(x).sum(1) > 1e-4] ** 2)) + 1e-9)
BED = norm(B) * MG * duck[:, None] + norm(FXB) * FG * np.clip(duck, 0.6, 1)[:, None]
sp = env > 0.02; print("speech-to-bed dB:", round(20 * np.log10(np.sqrt(np.mean(VO[sp] ** 2)) / np.sqrt(np.mean(BED[sp] ** 2))), 1))
mix = BED + VO[:, None]; raw = OUT + ".raw.wav"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f64le", "-ar", str(SR), "-ac", "2", "-i", "-", "-c:a", "pcm_s24le", raw], input=mix.tobytes(), check=True)
r = subprocess.run(["ffmpeg", "-hide_banner", "-i", raw, "-af", "loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"], capture_output=True, text=True).stderr
j = json.loads(r[r.rindex("{"):r.rindex("}") + 1])
ln = f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true,aresample=192000,alimiter=limit=0.81:level=false:attack=1:release=60,aresample=48000"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", raw, "-af", ln, "-c:a", "pcm_s16le", OUT], check=True); os.remove(raw); print("ok", END)
