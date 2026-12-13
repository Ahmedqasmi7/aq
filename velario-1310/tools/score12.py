# v12 ANTHEM score: original 120 BPM D-minor stadium stomp (all synthesized). Hook: sub + filtered pulse, a riser and
# a stop under "Velario". Drop at the roll call: stomp-kick on every beat, claps 2 & 4, a brass stab ON every "Velario",
# choir pad. 35% chant: same groove + rising tick. Verdicts: half-time hits. Offer: break + cash hit. End: chord ring.
import numpy as np, subprocess, json, os, sys
from scipy.signal import butter, sosfilt
SR = 48000; D = "/tmp/claude-0/s/698467489436/scratchpad/v12/"
R = "/home/user/aq/velario-1310/"; FX = R + "reel-src/sfx10/"; FX9 = R + "reel-src/sfx9/"
OUT = sys.argv[1]; MG = float(sys.argv[2]); FG = float(sys.argv[3])
TL = json.load(open(D + "timeline.json")); P = {p["id"]: p for p in TL["plan"]}; PL = TL["plan"]; END = TL["END"]; END_T = TL["END_T"]
BT = 0.5; G = np.arange(0, END + 1, BT); rng = np.random.default_rng(12)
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
CH = [[62, 65, 69], [58, 62, 65], [60, 64, 67], [57, 61, 64]]   # Dm Bb C A
RT = [38, 34, 36, 33]
t_drop = P["r1"]["s0"]; t_pct = P["p1"]["s0"]; t_ver = P["v1"]["s0"]; t_off = P["o1"]["s0"]; t_end = END_T
for k, t0 in enumerate(G):
    if t0 >= t_end - 0.02: break
    beat = k % 4; bar = k // 4; c = CH[bar % 4]
    if t0 < t_drop - 0.02:                                    # hook: pulse only, stop for the last beat
        if t0 < t_drop - BT - 0.02:
            put(B, t0, sub(mf(38), BT * 0.9, 0.5)); put(B, t0 + BT / 2, hat(0.25))
        continue
    if t_off - 0.02 <= t0 < t_off + 1.0 - 0.02:               # break into the offer
        continue
    half = t_ver - 0.02 <= t0 < t_off - 0.02
    if not half or beat in (0, 2): put(B, t0, stomp(1.0))
    if beat in (1, 3): put(B, t0, clap(0.9 if not half else 1.1, 1.0 if not half else 1.6))
    for j in range(2): put(B, t0 + j * BT / 2, hat(0.35 if j == 0 else 0.22))
    if beat == 0: put(B, t0, sub(mf(RT[bar % 4]), BT * 3.8, 0.75)); put(B, t0, pad(c, BT * 4, 0.55))
put(B, t_drop - BT * 3, riser(BT * 3, 0.9))
for p in PL:                                                  # brass on every roll-call "Velario" and every 35%
    if p["id"].startswith("r") or p["id"].startswith("p"): put(B, p["beat"], brass([c + 12 for c in CH[int(p["beat"] / 2) % 4]], g=0.75))
put(B, t_off - BT * 2, riser(BT * 2, 0.7))
put(B, t_end, sub(mf(38), 3.0, 0.8)); put(B, t_end, brass([62, 65, 69, 74], dur=1.6, g=0.9)); put(B, t_end, pad([62, 65, 69], 3.0, 0.7))
def fx(name, t, g=1.0, lib=FX): put(FXB, t, wav(lib + name + ".mp3"), g)
fx("impact", t_drop, 1.1, FX9)
for p in PL:
    if p["id"].startswith("p"): fx("tick", p["beat"], 0.6)
    if p["id"].startswith("v"): fx("whoosh", p["s0"] - 0.1, 0.35, FX9)
fx("impact", t_ver, 0.8, FX9)
fx("kaching", P["o1"]["beat"], 1.0, FX9)
fx("impact", t_end, 1.0, FX9); fx("sparkle", t_end + 0.3, 1.5)
for p in PL:
    y = wav(D + p["id"] + ".wav", 1).copy(); f = int(0.008 * SR); y[:f] *= np.linspace(0, 1, f); y[-f:] *= np.linspace(1, 0, f); put(VO, p["at"], y)
VO = VO + 0.12 * sosfilt(butter(2, 200, fs=SR, output="sos"), VO) + 0.3 * sosfilt(butter(2, [2200, 5500], btype="band", fs=SR, output="sos"), VO)
e = np.sqrt(np.convolve(VO ** 2, np.ones(int(0.05 * SR)) / int(0.05 * SR), "same")) + 1e-6; ref = np.percentile(e[e > 0.01], 70); VO = VO * np.clip((ref / e) ** 0.4, 0.7, 2.0)
env = np.convolve(np.abs(VO), np.ones(int(0.03 * SR)) / int(0.03 * SR), "same")
duck = 1 / (1 + (env / 0.012) ** 1.2 * 0.8); duck = np.convolve(duck, np.ones(int(0.1 * SR)) / int(0.1 * SR), "same"); duck = np.clip(duck, 0.38, 1)
def norm(x): return x / (np.sqrt(np.mean(x[np.abs(x).sum(1) > 1e-4] ** 2)) + 1e-9)
BED = norm(B) * MG * duck[:, None] + norm(FXB) * FG * np.clip(duck, 0.6, 1)[:, None]
sp = env > 0.02; print("speech-to-bed dB:", round(20 * np.log10(np.sqrt(np.mean(VO[sp] ** 2)) / np.sqrt(np.mean(BED[sp] ** 2))), 1))
mix = BED + VO[:, None]; raw = OUT + ".raw.wav"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f64le", "-ar", str(SR), "-ac", "2", "-i", "-", "-c:a", "pcm_s24le", raw], input=mix.tobytes(), check=True)
r = subprocess.run(["ffmpeg", "-hide_banner", "-i", raw, "-af", "loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"], capture_output=True, text=True).stderr
j = json.loads(r[r.rindex("{"):r.rindex("}") + 1])
ln = f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true,aresample=192000,alimiter=limit=0.81:level=false:attack=1:release=60,aresample=48000"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", raw, "-af", ln, "-c:a", "pcm_s16le", OUT], check=True); os.remove(raw); print("ok", END)
