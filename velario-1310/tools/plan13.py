# v13 "LEAKED: THE UNCENSORED DIRECTOR'S CUT". Creators name the designer bottles they stopped buying; every designer
# name is BLEEPED and every designer bottle / burned-in designer caption sits under a REDACTED bar (compliance as the joke).
# Exhibit 01 the price, Exhibit 02 the [redacted], Exhibit 03 the verdict (reuses v12b clean cuts). Full-frame crops (z=1)
# for redaction shots so bar keyframes map 1:1 from source fractions. Usage: plan13.py
import json, os, sys, math, shutil
sys.path.insert(0, os.path.dirname(__file__)); import ugclib as U
OUT = U.R + "film-hf/assets/d13/"; os.makedirs(OUT, exist_ok=True)
AUD = "/tmp/claude-0/s/698467489436/scratchpad/v13/"; D12 = "/tmp/claude-0/s/698467489436/scratchpad/v12b/"
BPM = 100; BT = 60 / BPM; G = BT / 4; SPD = 1.06
T12 = json.load(open(D12 + "timeline.json")); L12 = {p["k"]: p for p in T12["plan"] if p["kind"] == "line"}
# bars: list of keyframe tracks [[src_t, x0, y0, x1, y1], ...] in source fractions; strips: static [x0, y0, x1, y1];
# bleep: words (by ASR start time) to bleep
S = [
 dict(ch="EXHIBIT 01", cht="THE PRICE TAG", k="13da8647", t0=0.16, n=13, bleep=[0.64],
      bars=[[[0.0, 0.0, 0.08, 0.31, 0.5], [3.0, 0.0, 0.08, 0.31, 0.5]]], strips=[]),
 dict(k="90cb8bc0", t0=9.36, n=10, bleep=[11.20],
      bars=[[[9.3, 0.03, 0.28, 0.46, 0.75], [13.8, 0.03, 0.28, 0.46, 0.75]]], strips=[[0.0, 0.665, 1.0, 0.75]]),
 dict(k="1249314f", t0=11.12, n=4, bleep=[], bars=[], strips=[[0.0, 0.655, 1.0, 0.74]]),
 dict(ch="EXHIBIT 02", cht="THE [REDACTED]", k="44a7c07d", t0=0.16, n=10, bleep=[],
      bars=[[[0.0, 0.12, 0.42, 0.58, 0.8], [0.5, 0.18, 0.4, 0.7, 0.8], [1.0, 0.1, 0.4, 0.66, 0.8], [1.5, 0.24, 0.3, 0.8, 0.7],
             [2.0, 0.24, 0.26, 0.86, 0.74], [2.5, 0.0, 0.44, 0.48, 0.8], [2.8, 0.0, 0.44, 0.42, 0.8]]], strips=[], stop=2.62),
 dict(k="44a7c07d", t0=4.24, n=6, bleep=[], bars=[], strips=[], tag="b"),
 dict(k="75b37066", t0=10.32, n=14, fix={"per": "for"}, bleep=[], bars=[[[10.2, 0.2, 0.0, 0.84, 0.56], [13.6, 0.2, 0.0, 0.84, 0.56]]], strips=[]),
 dict(k="7b013f10", t0=2.40, n=10, bleep=[2.80],
      bars=[[[2.3, 0.0, 0.22, 0.42, 0.62], [3.1, 0.0, 0.25, 0.4, 0.6], [3.7, 0.0, 0.3, 0.36, 0.6]]], strips=[[0.0, 0.655, 1.0, 0.76]], baruntil=3.8),
 dict(k="9701771d", t0=3.20, n=12, fix={"Valeria": "Velario"}, bleep=[4.48, 5.44], bars=[], strips=[[0.0, 0.67, 1.0, 0.83]]),
 dict(k="3bccbda5", t0=31.60, n=8, bleep=[],
      bars=[[[31.4, 0.14, 0.36, 0.44, 0.66], [31.8, 0.34, 0.5, 0.62, 0.76], [32.2, 0.3, 0.52, 0.6, 0.78], [32.6, 0.28, 0.56, 0.56, 0.82],
             [33.0, 0.3, 0.58, 0.58, 0.88], [33.4, 0.4, 0.46, 0.72, 0.74], [33.8, 0.22, 0.44, 0.56, 0.74], [34.2, 0.3, 0.66, 0.62, 0.94], [34.6, 0.3, 0.66, 0.62, 0.94]]], strips=[]),
 dict(ch="EXHIBIT 03", cht="THE VERDICT", reuse="b0ecd922"), dict(reuse="00f82194"), dict(reuse="c2276d57"),
 dict(reuse="04cee639"), dict(reuse="45b04b7e"), dict(reuse="44a7c07d"),
]
up = lambda t, g: math.ceil(t / g - 1e-6) * g
T = up(2.4, BT); plan = []; n = 0
for s in S:
    idn = f"x{n:02d}"; n += 1
    if "reuse" in s:
        p = L12[s["reuse"]]; d = p["s1"] - p["s0"]
        shutil.copy(D12 + p["id"] + ".wav", AUD + idn + ".wav"); shutil.copy(U.R + f"film-hf/assets/b12/{p['id']}.mp4", OUT + idn + ".mp4")
        words = [[w, round(T + (wt - p["s0"]), 3), False] for w, wt in p["words"]]
        plan.append(dict(id=idn, s0=round(T, 4), s1=round(T + d, 4), words=words, bars=[], strips=[], bleeps=[], ch=s.get("ch"), cht=s.get("cht"), k=s["reuse"]))
        print(idn, f"{T:6.2f}-{T+d:6.2f} reuse {s['reuse']} {p['txt']}"); T = up(T + d, G); continue
    k = s["k"]; ws = [w for w in U.W[k] if w[1] >= s["t0"] - 0.02][:s["n"]]
    last = ws[-1][1]; cap = min(U.nextword(k, last), last + 1.2, s.get("stop", 1e9))
    a, b = U.bounds(k, s["t0"], cap); d = (b - a) / SPD
    U.speech(AUD + idn + ".wav", k, a, b, spd=SPD)
    s1 = up(T + d + 0.05, G)
    U.render(OUT + idn + ".mp4", k, a, s1 - T + 0.05, spd=SPD, z=1.0, y0=0.0, xc=0.5)
    rt = lambda t: round(T + (t - a) / SPD, 3)
    bl = set(round(x, 2) for x in s["bleep"])
    fx = s.get("fix", {}); words = [[fx.get(w, w), rt(max(a, wt)), round(wt, 2) in bl] for w, wt in ws]
    bleeps = []
    for i, (w, wt) in enumerate(ws):
        if round(wt, 2) in bl:
            e = ws[i + 1][1] if i + 1 < len(ws) else b
            bleeps.append([rt(wt - 0.03), rt(min(e, wt + 1.0) - 0.02)])
    bars = []
    for tr in s["bars"]:
        kf = [[rt(t), x0, y0, x1, y1] for t, x0, y0, x1, y1 in tr]
        bars.append(dict(kf=kf, until=rt(s["baruntil"]) if "baruntil" in s else None))
    plan.append(dict(id=idn, s0=round(T, 4), s1=round(s1, 4), words=words, bars=bars, strips=s["strips"], bleeps=bleeps, ch=s.get("ch"), cht=s.get("cht"), k=k))
    print(idn, f"{T:6.2f}-{s1:6.2f} ({d:.2f}s) {k} {' '.join(('[BLEEP]' if f else w) for w, _, f in words)}")
    T = s1
END_T = up(T, BT); END = round(END_T + 3.6, 3)
U.render(OUT + "broll.mp4", "b0ecd922", 9.0, END - END_T + 0.05, dl=[(426, 700, 146, 80), (380, 790, 194, 110)], bottle=(0.5, 0.42, 0.6))
TL = dict(plan=plan, END_T=END_T, END=END, BPM=BPM)
json.dump(TL, open(AUD + "timeline.json", "w"), indent=1); json.dump(TL, open(U.R + "reel-src/ugc/timeline13.json", "w"), indent=1)
print("END_T", END_T, "END", END)
