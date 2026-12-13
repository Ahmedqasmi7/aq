# Leak variants (v13a RAPID FIRE, v13b THE DEPOSITION, v13c THE BLEEP BEAT): one cutter, three edits. Pulls segments from
# seg13 (designer names bleeped, designer bottles under keyframed REDACTED bars) plus clean v12b verdict lines.
# RAPID: 128 BPM, one short line per cut, starts on the grid. DEPOSITION: 84 BPM, long testimony, typed Q cards.
# BLEEP BEAT: 96 BPM, every clip placed so its first bleep lands on a snare (beats 2 and 4). Usage: plan13v.py a|b|c
import json, os, sys, math, shutil
sys.path.insert(0, os.path.dirname(__file__)); import ugclib as U, seg13
V = sys.argv[1]
D12 = "/tmp/claude-0/s/698467489436/scratchpad/v12b/"
T12 = json.load(open(D12 + "timeline.json")); L12 = {p["k"]: p for p in T12["plan"] if p["kind"] == "line"}
CFG = {
 "a": dict(name="RAPID FIRE", BPM=128, SPD=1.12, grid=0.25, gap=0.0, plan=[
   ("s", "robbing", "EXHIBIT 01", "THE MARKUP"), ("s", "fourhundred"), ("s", "lv500"), ("s", "paying300"), ("s", "creed400"),
   ("s", "notsell", "EXHIBIT 02", "THE [REDACTED]"), ("s", "shouldbe"), ("s", "pineapple"), ("s", "obviously"), ("s", "seebottle"), ("s", "getout"),
   ("s", "spend49", "EXHIBIT 03", "THE $49 SECRET"), ("s", "cannotbeat"), ("s", "underfifty"),
   ("s", "apart", "EXHIBIT 04", "THE VERDICT"), ("s", "nose"), ("r", "c2276d57"), ("r", "04cee639"), ("r", "44a7c07d"), ("r", "7b013f10")]),
 "b": dict(name="THE DEPOSITION", BPM=84, SPD=1.0, grid=0.5, gap=0.15, plan=[
   ("s", "advice"), ("q", "STATE THE PROBLEM."), ("s", "robbing"), ("s", "luxury"),
   ("q", "WHAT WERE THEY SELLING YOU?"), ("s", "iconic"), ("s", "hardearned"),
   ("q", "AND WHAT DOES IT COST NOW?"), ("s", "inspired49"), ("s", "only4999l"),
   ("q", "YOUR VERDICT?"), ("s", "flex"), ("r", "3c04e35e"), ("r", "1249314f"), ("r", "44a7c07d")]),
 "c": dict(name="THE BLEEP BEAT", BPM=96, SPD=1.06, grid=None, gap=0.0, plan=[
   ("s", "hardearned", "TRACK 01", "THE CONFESSION"), ("s", "takeon"), ("s", "pineapple"), ("s", "smelllike"), ("s", "lv500"),
   ("s", "loveex", "TRACK 02", "THE [REDACTED] TAPES"), ("s", "obviously"), ("s", "rougeon"),
   ("s", "shy295", "TRACK 03", "THE $49 SECRET"), ("s", "only4999"), ("s", "inspired49"),
   ("r", "45b04b7e", "TRACK 04", "THE VERDICT"), ("r", "04cee639"), ("r", "44a7c07d")]),
}[V]
OUT = U.R + f"film-hf/assets/d13{V}/"; os.makedirs(OUT, exist_ok=True)
AUD = f"/tmp/claude-0/s/698467489436/scratchpad/v13{V}/"; os.makedirs(AUD, exist_ok=True)
BPM = CFG["BPM"]; BT = 60 / BPM; SPD = CFG["SPD"]
up = lambda t, g: math.ceil(t / g - 1e-6) * g
QD = 2.2                                                    # deposition question card length
pre = []
for e in CFG["plan"]:                                       # cut audio first (durations), place, then render video to fill each slot
    kind = e[0]; ch = e[2] if len(e) > 2 else None; cht = e[3] if len(e) > 3 else None
    if kind == "q": pre.append(dict(kind="q", txt=e[1], d=QD)); continue
    if kind == "r":
        p = L12[e[1]]; pre.append(dict(kind="r", k=e[1], p=p, d=p["s1"] - p["s0"], ch=ch, cht=cht)); continue
    s = seg13.S[e[1]]; k = s["k"]; ws = [w for w in U.W[k] if w[1] >= s["t0"] - 0.02][:s["n"]]
    last = ws[-1][1]; cap = min(U.nextword(k, last), last + 1.2, s.get("stop", 1e9))
    a, b = U.bounds(k, s["t0"], cap)
    pre.append(dict(kind="s", name=e[1], s=s, k=k, ws=ws, a=a, b=b, d=(b - a) / SPD, ch=ch, cht=cht))
plan = []; T = 0.0; n = 0
for it in pre:
    idn = f"x{n:02d}"; n += 1
    if it["kind"] == "q":
        plan.append(dict(id=idn, kind="q", txt=it["txt"], s0=round(T, 3), s1=round(T + QD, 3), k=None, words=[], bars=[], strips=[], bleeps=[]))
        T = T + QD; continue
    if CFG["grid"] is None and it["kind"] == "s" and it["s"].get("bleep"):     # bleep beat: first bleep on a snare
        rel = (it["s"]["bleep"][0] - it["a"]) / SPD
        snare = up(T + rel, 2 * BT) + BT
        if snare - 2 * BT >= T + rel - 1e-6: snare -= 2 * BT
        T = snare - rel
    elif CFG["grid"] is None:
        T = up(T, BT / 2)
    s0 = round(T, 3)
    if it["kind"] == "r":
        p = it["p"]; shutil.copy(D12 + p["id"] + ".wav", AUD + idn + ".wav")
        words = [[w, round(s0 + (wt - p["s0"]), 3), False] for w, wt in p["words"]]
        plan.append(dict(id=idn, kind="r", src=p["id"], s0=s0, s1=round(s0 + it["d"], 3), k=it["k"], words=words, bars=[], strips=[], bleeps=[], ch=it["ch"], cht=it["cht"]))
    else:
        s = it["s"]; a = it["a"]; k = it["k"]
        U.speech(AUD + idn + ".wav", k, a, it["b"], spd=SPD)
        rt = lambda t, a=a, s0=s0: round(s0 + (t - a) / SPD, 3)
        bl = set(round(x, 2) for x in s.get("bleep", [])); fx = s.get("fix", {})
        words = [[fx.get(w, w), rt(max(a, wt)), round(wt, 2) in bl] for w, wt in it["ws"]]
        bleeps = []
        for i, (w, wt) in enumerate(it["ws"]):
            if round(wt, 2) in bl:
                e_ = it["ws"][i + 1][1] if i + 1 < len(it["ws"]) else it["b"]
                bleeps.append([rt(wt - 0.03), rt(min(e_, wt + 1.0) - 0.02)])
        mb = []                                              # merge touching bleeps into one long tone
        for x in bleeps:
            if mb and x[0] - mb[-1][1] < 0.06: mb[-1][1] = x[1]
            else: mb.append(list(x))
        bars = [dict(kf=[[rt(t), x0, y0, x1, y1] for t, x0, y0, x1, y1 in tr], until=rt(s["baruntil"]) if "baruntil" in s else None) for tr in s.get("bars", [])]
        plan.append(dict(id=idn, kind="s", seg=it["name"], s0=s0, s1=round(s0 + it["d"], 3), k=k, a=a, words=words, bars=bars, strips=s.get("strips", []), bleeps=mb,
                         ch=it["ch"], cht=it["cht"]))
    T = s0 + it["d"] + CFG["gap"]
    if CFG["grid"]: T = up(T + 0.03, CFG["grid"] * BT)
END_T = up(T + 0.1, BT); END = round(END_T + 4 * BT * max(1, round(3.6 / (4 * BT))), 3)
# render each slot's video to run until the next slot starts
for i, p in enumerate(plan):
    nxt = plan[i + 1]["s0"] if i + 1 < len(plan) else END_T
    if p["kind"] == "q": continue
    if p["kind"] == "r":
        shutil.copy(U.R + f"film-hf/assets/b12/{p['src']}.mp4", OUT + p["id"] + ".mp4")
        if nxt - p["s0"] > p["s1"] - p["s0"] + 0.25: p["hold"] = True
        continue
    U.render(OUT + p["id"] + ".mp4", p["k"], p["a"], nxt - p["s0"] + 0.05, spd=SPD, z=1.0, y0=0.0, xc=0.5)
U.render(OUT + "broll.mp4", "b0ecd922", 9.0, END - END_T + 0.05, dl=[(426, 700, 146, 80), (380, 790, 194, 110)], bottle=(0.5, 0.42, 0.6))
TL = dict(name=CFG["name"], V=V, plan=plan, END_T=END_T, END=END, BPM=BPM, dir=f"d13{V}", audio=f"v13{V}_mix.wav")
json.dump(TL, open(AUD + "timeline.json", "w"), indent=1); json.dump(TL, open(U.R + f"reel-src/ugc/timeline13{V}.json", "w"), indent=1)
for p in plan:
    print(p["id"], f"{p['s0']:6.2f}-{p['s1']:6.2f}", p["kind"], p.get("seg") or p.get("k") or "", " ".join(("[BLEEP]" if f else w) for w, _, f in p["words"]) or p.get("txt", ""))
print("END_T", END_T, "END", END, "clips", sum(1 for p in plan if p["kind"] != "q"), "creators", len(set(p["k"] for p in plan if p["k"])))
