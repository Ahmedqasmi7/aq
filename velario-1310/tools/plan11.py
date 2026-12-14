# v11 "DON'T CHECK OUT (REAL REVIEWS)": cut real creator lines into one sales argument.
# For each line: find tight speech bounds (ASR word starts + energy tail, hard-capped before the next word),
# place it on a 120 BPM 8th-note grid so every cut lands on the beat grid, then render each segment's
# picture (crop window chosen to push burned captions / watermarks / designer imagery out of frame,
# delogo for what remains) at 1080x1920 30fps, and its speech as a mono wav.
import json, subprocess, numpy as np, os, glob
U = "/root/.claude/uploads/b54a303e-e667-5ec6-9bfd-ebf9e791857f/"
R = "/home/user/aq/velario-1310/"
OUT = R + "film-hf/assets/ugc/"; os.makedirs(OUT, exist_ok=True)
AUD = "/tmp/claude-0/s/698467489436/scratchpad/v11/"; os.makedirs(AUD, exist_ok=True)
W = json.load(open(R + "reel-src/ugc/words.json"))
SR = 48000; SPD = 1.08; BPM = 120; E8 = 60 / BPM / 2
src = lambda k: glob.glob(U + k + "*")[0]

# key, first word index text, last word text, caption text (spelling fixed), crop z, y0 frac, x-center frac,
# delogo rects (source px), video hard-stop (source s, clone-pad after), gap after (8ths, extra), tag
SEG = [
 dict(k="55c8f4de", t0=0.24, last=2.32, nxt=2.72, txt="The perfume houses are robbing us.", z=1.5, y0=0.0, xc=0.5, dl=[(4, 462, 245, 76)]),
 dict(k="483548cc", t0=25.04, last=26.56, nxt=26.72, txt="And I know you're checking that cart right now", z=1.25, y0=0.02, xc=0.55,
      dl=[(410, 655, 165, 70)], gap=2, tag="stamp"),
 dict(k="131b3479", t0=10.24, last=12.56, nxt=13.44, txt="You don't need to spend hundreds of dollars to smell expensive.", z=1.52, y0=0.0, xc=0.5, vstop=12.80),
 dict(k="55c8f4de", t0=10.32, last=12.56, nxt=13.28, txt="And my nose cannot tell a difference.", z=1.5, y0=0.0, xc=0.5),
 dict(k="483548cc", t0=11.2, last=14.0, nxt=14.4, txt="35% oil concentrate, which means it's gonna last longer.", z=1.25, y0=0.02, xc=0.55, dl=[(410, 655, 165, 70)]),
 dict(k="9701771d", t0=28.40, last=30.24, nxt=30.72, txt="Tried and tested, it will last 10 hours plus.", z=1.45, y0=0.0, xc=0.5),
 dict(k="96a2c14a", t0=23.68, last=26.16, nxt=26.56, txt="This is not giving weak body spray kind of energy.", z=1.45, y0=0.0, xc=0.5, dl=[(168, 70, 40, 150)]),
 dict(k="9701771d", t0=8.56, last=9.84, nxt=10.08, txt="And I've been getting so many compliments on it.", z=1.45, y0=0.0, xc=0.5),
 dict(k="04cee639", t0=28.64, last=30.0, nxt=30.48, txt="Forget buying doubles, buy triples.", z=1.65, y0=0.175, xc=0.5),
 dict(k="901cfb07", t0=7.68, last=8.56, nxt=9.76, txt="3 for the price of $109", z=1.0, y0=0.0, xc=0.5, nocap=True, tag="offer"),
 dict(k="45b04b7e", t0=43.44, last=44.88, nxt=45.6, txt="Where's my wallet? Take my money.", z=1.0, y0=0.0, xc=0.5, dl=[(105, 510, 262, 46)]),
]
BROLL = dict(k="cb7c564a", s=8.3, dur=3.4, z=1.5, y0=0.0, xc=0.5)   # Galaxy + Imagine close-ups under the end card

def pcm(k):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", src(k), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout
    return np.frombuffer(raw, np.float32).astype(np.float64)
_c = {}
def A(k):
    if k not in _c: _c[k] = pcm(k)
    return _c[k]

def bounds(s):
    a = A(s["k"]); w = int(0.02 * SR)
    e = np.sqrt(np.convolve(a ** 2, np.ones(w) / w, "same"))
    i0 = int(s["t0"] * SR); i1 = int(s["last"] * SR); cap = int((s["nxt"] - 0.03) * SR)
    seg = e[int(max(0, s["t0"] - 3) * SR): int((s["nxt"] + 0.5) * SR)]
    floor = np.percentile(seg, 15); peak = np.percentile(seg, 95); th = floor + 0.08 * (peak - floor)
    st = i0
    while st > i0 - int(0.12 * SR) and e[st] > th: st -= int(0.005 * SR)       # catch the attack before the ASR stamp
    en = i1 + int(0.15 * SR)
    while en < cap and e[en] > th: en += int(0.005 * SR)
    en = min(cap, en + int(0.06 * SR))
    return max(0, st - int(0.03 * SR)) / SR, en / SR

grid = lambda t: np.ceil(t / E8 - 1e-6) * E8
T = 0.0; plan = []
for i, s in enumerate(SEG):
    a, b = bounds(s)
    st = T; sp_end = st + (b - a) / SPD
    nxt = grid(sp_end + 0.02) + s.get("gap", 0) * E8
    plan.append(dict(i=i, k=s["k"], a=round(a, 3), b=round(b, 3), t=round(st, 3), sp=round(sp_end, 3), end=round(nxt, 3),
                     txt=s["txt"], nocap=s.get("nocap", False), tag=s.get("tag", "")))
    T = nxt
END_T = T; END = round(END_T + BROLL["dur"], 3)
for p in plan: print(f'{p["i"]:2d} {p["t"]:6.2f}-{p["end"]:6.2f} speech {(p["b"]-p["a"])/SPD:.2f}s  {p["txt"]}')
print("end card", END_T, "->", END)

def vf(s, dl, vstop_pad=None):
    w, h = map(int, subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "stream=width,height", "-of", "csv=p=0", src(s["k"])],
                                   capture_output=True, text=True).stdout.strip().split(","))
    ch = h / s["z"]; cw = ch * 9 / 16
    if cw > w: cw = w; ch = w * 16 / 9
    x = min(max(0, s["xc"] * w - cw / 2), w - cw); y = min(max(0, s["y0"] * h), h - ch)
    f = [f"delogo=x={x0}:y={y0}:w={ww}:h={hh}" for (x0, y0, ww, hh) in dl]
    f = ["setpts=PTS/%s" % SPD] + f
    f += [f"crop={int(cw)//2*2}:{int(ch)//2*2}:{int(x)}:{int(y)}", "scale=1080:1920:flags=lanczos", "fps=30", "setsar=1"]
    if vstop_pad: f.append(f"tpad=stop_mode=clone:stop_duration={vstop_pad:.3f}")
    return ",".join(f)

def render(name, s, ss, dur, dl=(), vstop=None):
    pad = None; d = dur * SPD
    if vstop and ss + d > vstop: pad = (ss + d - vstop) / SPD + 0.1; d = vstop - ss
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{ss:.3f}", "-t", f"{d:.3f}", "-i", src(s["k"]), "-vf", vf(s, dl, pad), "-an",
                    "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", "-t", f"{dur:.3f}", OUT + name], check=True)

for p, s in zip(plan, SEG):
    pre = 0.0   # picture starts with the speech
    render(f"s{p['i']:02d}.mp4", s, p["a"] - pre, p["end"] - p["t"] + 0.1, s.get("dl", ()), s.get("vstop"))
    y = A(s["k"])[int(p["a"] * SR): int(p["b"] * SR)].copy()
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f64le", "-ar", str(SR), "-ac", "1", "-i", "-", "-af",
                    f"atempo={SPD},highpass=f=80,afftdn=nf=-30,loudnorm=I=-16:TP=-2:LRA=7", "-ar", str(SR), AUD + f"s{p['i']:02d}.wav"], input=y.tobytes(), check=True)
render("broll.mp4", BROLL, BROLL["s"], BROLL["dur"] + 0.1)  # (sped like the rest: a touch more energy)

# per-word caption timing on the reel clock (ASR word starts mapped into each segment)
for p, s in zip(plan, SEG):
    ws = [w for w in W[s["k"]] if p["a"] - 0.05 <= w[1] <= s["last"] + 0.01]
    toks = s["txt"].split()
    if len(ws) != len(toks): print("word count mismatch", p["i"], len(ws), len(toks), [w[0] for w in ws])
    p["words"] = [[tok, round(p["t"] + (ws[min(j, len(ws) - 1)][1] - p["a"]) / SPD, 3)] for j, tok in enumerate(toks)]
json.dump(dict(plan=plan, END_T=END_T, END=END, BPM=BPM, E8=E8), open(AUD + "timeline.json", "w"), indent=1)
json.dump(dict(plan=plan, END_T=END_T, END=END, BPM=BPM), open(R + "reel-src/ugc/timeline11.json", "w"), indent=1)
print("ok", END)
