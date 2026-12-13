# v12b VELARIO: THE SONG score. 128 BPM F minor (Fm Db Ab Eb), original synth pluck riff that repeats every bar
# (quiet in verses, full in choruses), four-on-floor, choruses: brass + creators chanting VELARIO on beats 1,3,5,7.
import numpy as np, subprocess, json, os, sys
from scipy.signal import butter, sosfilt
SR = 48000; D = "/tmp/claude-0/s/698467489436/scratchpad/v12b/"
R = "/home/user/aq/velario-1310/"; FX = R + "reel-src/sfx10/"; FX9 = R + "reel-src/sfx9/"
OUT = sys.argv[1]; MG = float(sys.argv[2]); FG = float(sys.argv[3])
TL = json.load(open(D + "timeline.json")); PL = TL["plan"]; END = TL["END"]; END_T = TL["END_T"]
BT = 60 / TL["BPM"]; G = np.arange(0, END + 1, BT); rng = np.random.default_rng(12)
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
def stomp(g=1.0):                                  # big boomy kick + body thump
    t = tt(int(0.45 * SR)); f = 42 + 120 * np.exp(-t * 30); y = np.tanh(3.0 * np.sin(2 * np.pi * np.cumsum(f) / SR)) * np.exp(-t * 6)
    n = rng.standard_normal(len(t)) * np.exp(-t * 40); y += 0.35 * sosfilt(butter(2, [150, 900], btype="band", fs=SR, output="sos"), n); return st2(y) * g
def clap(g=1.0, room=1.0):
    n = int(0.4 * SR); t = tt(n); y = np.zeros(n)
    for d in (0, 0.011, 0.022, 0.033): k = int(d * SR); y[k:] += rng.standard_normal(n - k) * np.exp(-t[:n - k] * (55 if d < 0.033 else 9 / room))
    y = sosfilt(butter(2, [800, 3200], btype="band", fs=SR, output="sos"), y); return np.stack([y, y * 0.85], 1) * g
def hat(g=1.0):
    n = int(0.05 * SR); y = sosfilt(butter(4, 8000, "hp", fs=SR, output="sos"), rng.standard_normal(n)) * np.exp(-tt(n) * 100); return np.stack([y * 0.8, y], 1) * g
def sub(f, dur, g=1.0):
    t = tt(int(dur * SR)); y = np.tanh(1.6 * np.sin(2 * np.pi * f * t)) * np.minimum(1, t / 0.01) * np.exp(-t * 1.4)
    fo = int(0.03 * SR); y[-fo:] *= np.linspace(1, 0, fo); return st2(y) * g
def brass(midis, dur=0.42, g=1.0):                 # saw stack with a fast filter swell: a stadium "HEY" stab
    n = int(dur * SR); t = tt(n); y = np.zeros(n)
    for m in midis:
        for dt in (-0.08, 0, 0.08): y += ((t * mf(m) * 2 ** (dt / 12)) % 1 * 2 - 1)
    out = np.zeros(n); cut = 700 + 4200 * np.minimum(1, t / 0.04) * np.exp(-t * 5)
    for k in range(0, n, 256): out[k:k + 256] = sosfilt(butter(2, min(cut[k], 20000), fs=SR, output="sos"), y[k:k + 256])
    out *= np.minimum(1, t / 0.006) * np.exp(-t * 4); return np.stack([out, out * 0.92], 1) * g / len(midis)
def pad(midis, dur, g=1.0):                        # choir-ish: many detuned saws, low-passed, slow attack
    n = int(dur * SR); t = tt(n); y = np.zeros(n)
    for m in midis:
        for dt in (-0.18, -0.07, 0.05, 0.16): y += np.sin(2 * np.pi * mf(m) * 2 ** (dt / 12) * t) + 0.3 * np.sin(4 * np.pi * mf(m) * 2 ** (dt / 12) * t)
    y = sosfilt(butter(2, 2200, fs=SR, output="sos"), y) * np.minimum(1, t / 0.35) * np.minimum(1, (dur - t) / 0.4)
    return np.stack([y, np.roll(y, 300)], 1) * g / (len(midis) * 4)
def riser(dur, g=1.0):
    n = int(dur * SR); t = tt(n); y = rng.standard_normal(n); out = np.zeros(n)
    for k in range(0, n, 512):
        fc = 400 + 9000 * (k / n) ** 2; out[k:k + 512] = sosfilt(butter(2, [fc, min(fc * 1.6, 22000)], btype="band", fs=SR, output="sos"), y[k:k + 512])
    return st2(out * (t / dur) ** 2) * g

def pluck(m, dur, g=1.0, bright=1.0):              # the hook riff voice: plucky detuned saw, fast filter decay
    n = int(dur * SR); t = tt(n); y = np.zeros(n)
    for dt in (-0.06, 0.06): y += (t * mf(m) * 2 ** (dt / 12)) % 1 * 2 - 1
    y += 0.5 * np.sin(2 * np.pi * mf(m - 12) * t)
    out = np.zeros(n); cut = 500 + 5500 * bright * np.exp(-t * 14)
    for k in range(0, n, 256): out[k:k + 256] = sosfilt(butter(2, min(cut[k], 20000), fs=SR, output="sos"), y[k:k + 256])
    out *= np.minimum(1, t / 0.003) * np.exp(-t * 5); return np.stack([out, np.roll(out, 240)], 1) * g
CHD = [[65, 68, 72], [61, 65, 68], [68, 72, 75], [63, 67, 70]]      # Fm Db Ab Eb
RT = [41, 37, 44, 39]
RIFF = [[77, 80, 84, 80, 87, 84, 80, 79], [77, 80, 84, 80, 85, 84, 80, 77], [80, 84, 87, 84, 89, 87, 84, 80], [79, 82, 87, 82, 84, 82, 79, 75]]
CHO = [p for p in PL if p["kind"] == "chorus"]
inch = lambda t: any(c["s0"] - 0.02 <= t < c["s1"] - 0.02 for c in CHO)
for k, t0 in enumerate(G):
    if t0 >= END - 1.2: break
    beat = k % 4; bar = k // 4; c = CHD[bar % 4]; ch = inch(t0)
    pre = any(abs(t0 - (cc["s0"] - BT)) < 0.02 for cc in CHO[1:])      # one-beat stop before choruses 2 and 3
    if pre: continue
    put(B, t0, stomp(1.0 if ch else 0.85))
    if beat in (1, 3): put(B, t0, clap(1.0 if ch else 0.7))
    for j in range(4 if ch else 2): put(B, t0 + j * BT / (4 if ch else 2), hat((0.3 if j % 2 == 0 else 0.18) * (1 if ch else 0.8)))
    if beat == 0:
        put(B, t0, sub(mf(RT[bar % 4]), BT * 3.8, 0.8))
        if ch: put(B, t0, pad(c, BT * 4, 0.6))
    for j in range(2):                                   # riff: 8ths, soft + dark under verses, full in choruses
        m = RIFF[bar % 4][beat * 2 + j]; put(B, t0 + j * BT / 2, pluck(m, BT * 0.6, 0.55 if ch else 0.22, 1.0 if ch else 0.35))
for cc in CHO:
    put(B, cc["s0"] - BT * 4, riser(BT * 4, 0.7))
    for t in cc["chant"]: put(B, t, brass([n + 12 for n in CHD[int(round(t / BT)) // 4 % 4]], g=0.6))
    put(B, cc["slam"], brass([65, 68, 72, 77], dur=0.5, g=0.9))
t_end = CHO[-1]["s1"]; put(B, t_end, sub(mf(41), 1.2, 0.8)); put(B, t_end, pad(CHD[0], END - t_end - 0.05, 0.55)); put(B, t_end, pad([m + 12 for m in CHD[0]], END - t_end - 0.05, 0.25)); put(B, t_end, brass([65, 68, 72, 77], dur=1.2, g=0.8))
def fx(name, t, g=1.0, lib=FX): put(FXB, t, wav(lib + name + ".mp3"), g)
for i, cc in enumerate(CHO):
    fx("impact", cc["s0"], 1.0, FX9)
    if i == 2: fx("sparkle", cc["slam"], 1.2)
fx("kaching", [p for p in PL if p["kind"] == "line" and "$109" in p["txt"]][0]["words"][-1][1], 0.9, FX9)
for p in PL:
    if p["kind"] == "line":
        y = wav(D + p["id"] + ".wav", 1).copy(); f = int(0.008 * SR); y[:f] *= np.linspace(0, 1, f); y[-f:] *= np.linspace(1, 0, f); put(VO, p["s0"], y)
CHB = np.zeros(N)                                        # chant bus: rides with the music, not ducked
for i, cc in enumerate(CHO):
    for j, t in enumerate(cc["chant"]):
        for v in (range(4) if i == 2 else [j]):
            k_, off, ln_ = TL["chant"][v]; y = wav(D + f"chant{v}.wav", 1).copy(); f = int(0.006 * SR); y[:f] *= np.linspace(0, 1, f); y[-f:] *= np.linspace(1, 0, f)
            put(CHB, t - off - 0.02, y, 0.75 if i == 2 else 1.0)
VO = VO + 0.12 * sosfilt(butter(2, 200, fs=SR, output="sos"), VO) + 0.3 * sosfilt(butter(2, [2200, 5500], btype="band", fs=SR, output="sos"), VO)
e = np.sqrt(np.convolve(VO ** 2, np.ones(int(0.05 * SR)) / int(0.05 * SR), "same")) + 1e-6; ref = np.percentile(e[e > 0.01], 70); VO = VO * np.clip((ref / e) ** 0.4, 0.7, 2.0)
env = np.convolve(np.abs(VO), np.ones(int(0.03 * SR)) / int(0.03 * SR), "same")
duck = 1 / (1 + (env / 0.012) ** 1.2 * 0.8); duck = np.convolve(duck, np.ones(int(0.1 * SR)) / int(0.1 * SR), "same"); duck = np.clip(duck, 0.38, 1)
def norm(x): return x / (np.sqrt(np.mean(x[np.abs(x).sum(1) > 1e-4] ** 2)) + 1e-9)
BED = norm(B) * MG * duck[:, None] + norm(FXB) * FG * np.clip(duck, 0.6, 1)[:, None]
sp = env > 0.02; print("speech-to-bed dB:", round(20 * np.log10(np.sqrt(np.mean(VO[sp] ** 2)) / np.sqrt(np.mean(BED[sp] ** 2))), 1))
CHB = CHB / (np.sqrt(np.mean(CHB[np.abs(CHB) > 1e-3] ** 2)) + 1e-9) * np.sqrt(np.mean(VO[sp] ** 2)) * 0.95
mix = BED + VO[:, None] + np.stack([CHB, CHB], 1); raw = OUT + ".raw.wav"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f64le", "-ar", str(SR), "-ac", "2", "-i", "-", "-c:a", "pcm_s24le", raw], input=mix.tobytes(), check=True)
r = subprocess.run(["ffmpeg", "-hide_banner", "-i", raw, "-af", "loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"], capture_output=True, text=True).stderr
j = json.loads(r[r.rindex("{"):r.rindex("}") + 1])
ln = f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true,aresample=192000,alimiter=limit=0.81:level=false:attack=1:release=60,aresample=48000"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", raw, "-af", ln, "-c:a", "pcm_s16le", OUT], check=True); os.remove(raw); print("ok", END)
