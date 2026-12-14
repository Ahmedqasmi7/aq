# Shared cutter for the real-review reels (v12 Anthem, v13 Verdict): speech bounds, crop windows that push burned
# captions / watermarks / designer imagery out of frame, delogo for what remains, bottle-centred crops for match cuts.
import json, subprocess, numpy as np, glob
U = "/root/.claude/uploads/b54a303e-e667-5ec6-9bfd-ebf9e791857f/"
R = "/home/user/aq/velario-1310/"
SR = 48000
W = json.load(open(R + "reel-src/ugc/words.json"))
src = lambda k: glob.glob(U + k + "*")[0]
_a = {}; _d = {}
def A(k):
    if k not in _a:
        raw = subprocess.run(["ffmpeg", "-v", "error", "-i", src(k), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout
        _a[k] = np.frombuffer(raw, np.float32).astype(np.float64)
    return _a[k]
def dims(k):
    if k not in _d:
        _d[k] = tuple(map(int, subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "stream=width,height", "-of", "csv=p=0", src(k)],
                                              capture_output=True, text=True).stdout.strip().split(",")))
    return _d[k]
def nextword(k, t):
    for w, s in W[k]:
        if s > t + 0.02: return s
    return t + 1.5
def bounds(k, t0, cap):
    """speech from just before the ASR onset t0 to where the energy dies, never past cap (next word)."""
    a = A(k); w = int(0.02 * SR)
    e = np.sqrt(np.convolve(a ** 2, np.ones(w) / w, "same"))
    seg = e[int(max(0, t0 - 3) * SR): int((cap + 0.5) * SR)]
    floor = np.percentile(seg, 15); peak = np.percentile(seg, 95); th = floor + 0.08 * (peak - floor)
    i0 = int(t0 * SR); st = i0
    while st > i0 - int(0.08 * SR) and e[st] > th: st -= int(0.005 * SR)
    c = min(len(e) - 1, int((cap - 0.02) * SR)); en = c
    while en > i0 + int(0.15 * SR) and e[en] < th: en -= int(0.005 * SR)
    en = min(c, en + int(0.07 * SR))
    return max(0, st - int(0.02 * SR)) / SR, en / SR
def crop_box(k, z=1.0, y0=0.0, xc=0.5, bottle=None, tw=0.66, ty=0.46):
    w, h = dims(k)
    if bottle:                                   # (cx, cy, label_w) in source fractions: label centred at (0.5, ty), tw of frame width
        cx, cy, lw = bottle; cw = min(w, lw * w / tw); ch = cw * 16 / 9
        if ch > h: ch = h; cw = ch * 9 / 16
        x = cx * w - cw / 2; y = cy * h - ch * ty
    else:
        ch = h / z; cw = ch * 9 / 16
        if cw > w: cw = w; ch = w * 16 / 9
        x = xc * w - cw / 2; y = y0 * h
    x = min(max(0, x), w - cw); y = min(max(0, y), h - ch)
    return int(cw) // 2 * 2, int(ch) // 2 * 2, int(x), int(y)
def render(out, k, ss, dur, spd=1.0, dl=(), vstop=None, **cb):
    cw, ch, x, y = crop_box(k, **cb)
    d = dur * spd; pad = None
    if vstop and ss + d > vstop: pad = (ss + d - vstop) / spd + 0.1; d = vstop - ss
    f = [f"setpts=PTS/{spd}"] + [f"delogo=x={max(1,a)}:y={max(1,b)}:w={c}:h={e}" for (a, b, c, e) in dl]
    f += [f"crop={cw}:{ch}:{x}:{y}", "scale=1080:1920:flags=lanczos", "fps=30", "setsar=1"]
    if pad: f.append(f"tpad=stop_mode=clone:stop_duration={pad:.3f}")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{ss:.3f}", "-t", f"{d + 0.05:.3f}", "-i", src(k), "-vf", ",".join(f), "-an",
                    "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", "-t", f"{dur:.3f}", out], check=True)
def speech(out, k, a, b, spd=1.0, lufs=-16):
    y = A(k)[int(a * SR): int(b * SR)].copy()
    af = (f"atempo={spd}," if spd != 1.0 else "") + f"highpass=f=80,afftdn=nf=-30,loudnorm=I={lufs}:TP=-2:LRA=7"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f64le", "-ar", str(SR), "-ac", "1", "-i", "-", "-af", af, "-ar", str(SR), out], input=y.tobytes(), check=True)
