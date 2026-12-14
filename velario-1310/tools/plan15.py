# v15 "THE $49 SECRET": true-crime investigation cut that sets out to expose Velario and ends up proving it. Narrator lines (ElevenLabs, split to n00..n11) carry the story
# over designed scenes; real creator lines are the witnesses. Two cuts from one plan: "60" (tight) and "90" (extended,
# a second wave of witnesses in every act, a held title card, longer freeze). Usage: plan15.py 60|90
# Item kinds: n (narrator line over a scene), r (clean v12b creator line), s (seg13 segment), f (freeze on the last
# frame of the clip before it), t (silent title card). Times are absolute seconds in the film.
import json, os, sys, math, shutil, subprocess
sys.path.insert(0, os.path.dirname(__file__)); import ugclib as U, seg13
V = sys.argv[1]
S = "/tmp/claude-0/s/698467489436/scratchpad/"
D12 = S + "v12b/"; NAR = S + "v15/"
T12 = json.load(open(D12 + "timeline.json")); L12 = {p["id"]: p for p in T12["plan"] if p["kind"] == "line"}
NTXT = ["This is the biggest scam of 2026.", "A $49 Extrait de Parfum... that smells like $400.", "Impossible. Unless... somebody knew.",
        "For months, influencers kept the same secret.", "Then... one of them slipped.", "And then another. And another.", "The secret was out.",
        "We sent it to the lab.", "Results... suspiciously legit.", "So who's really scamming who?", "The real scam... was never $49.", "Case closed."]
NTXT += ["Beware. There's a new $49 scam in the market. Watch this till the end... so you don't fall for it.",
         "We investigated. And investigated. And unfortunately... it's true.", "Ten hours. From a $49 bottle.", "Because it's 35% perfume oil.",
         "Don't believe us? Try them yourself.", "Your favorite niche and designer scents... inspired. $49."]
NTXT += ["Exhibit A. The designer bottles... they didn't want you to see.", "The verdict... is in.",
         "$49 fragrances. Inspired by your favorite niche and designer scents... as extraits."]
NTXT += ["There's a fragrance brand... that's been scamming influencers. Watch till the end... to see what we found out.",
         "Designer brands... don't want you to find out about this brand.", "The brand behind it all...", "Velario."]
NTXT += ["Nineteen influencers... just pulled off the biggest heist in fragrance history.", "Meet the crew.",
         "The target... a $400 designer scent.", "The plan... walk out with the luxury. Leave the price tag behind.",
         "Then... they hit the vault.", "The take? 35% perfume oil. Ten hours on skin.", "The getaway price... $49.",
         "And the getaway car...", "Velario."]
HF = {21: "h_cold", 22: "h02", 23: "h03", 24: "h04", **{25 + j: f"z{j:02d}" for j in range(9)}}   # third session: the brand stays hidden until the reveal
HIDES = {"fivebottles": {"masks": [(0.0, 0.6, 0.34, 1.0)], "strips": [(0.0, 0.455, 1.0, 0.535)]},   # segments: Velario bottle + burned caption
         "lv500": {"masks": [(0.62, 0.7, 1.0, 1.0)]}}
NF = lambda i: f"{NAR}{HF[i]}.wav" if i in HF else (f"{NAR}n{i:02d}.wav" if i < 12 else (f"{NAR}m{i - 12:02d}.wav" if i < 18 else f"{NAR}k{i - 18:02d}.wav"))   # m00..m05: the second session (the user's hook and notes)
NLEN = {i: float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", NF(i)], capture_output=True, text=True).stdout) for i in range(34)}
ENDVO = 20 if V in ("f", "h") else 17                                            # "Your favorite niche and designer scents... inspired. $49." plays over the end card
# The arc: an expose of Velario that proves itself wrong. (kind, ref, scene/act, tag)
P60 = [
 ("n", 12, "cold"), ("n", 1, "suspect"), ("n", 3, "board2"),
 ("r", "l01", "coverup"), ("s", "rougeon", "coverup"),
 ("n", 4, "tape"), ("s", "cannotbeat", "leak1"), ("f", 1.0, "oops"), ("s", "underfifty", "leak"),
 ("n", 6, "paper"),
 ("n", 7, "lab"), ("r", "l07", "labclip", "35% PERFUME OIL"), ("r", "l09", "labclip", "10+ HOURS"), ("r", "l08", "labclip", "OIL: FELT"),
 ("n", 13, "legit"),
 ("n", 9, "who"), ("r", "l02", "money"),
 ("n", 10, "receipt"),
 ("r", "l18", "verdict"), ("r", "l17", "verdict"), ("r", "l24", "verdict"),
 ("n", 16, "closed"), ("n", 11, "closed2"),
]
P90 = [
 ("n", 12, "cold"), ("n", 1, "suspect"), ("n", 2, "board"), ("t", 1.5, "title"), ("n", 3, "board2"),
 ("r", "l00", "coverup"), ("r", "l01", "coverup"), ("s", "smelllike", "coverup"), ("s", "hefty", "coverup"), ("s", "rougeon", "coverup"),
 ("s", "takeon", "coverup"), ("r", "l10", "coverup"),
 ("n", 4, "tape"), ("s", "cannotbeat", "leak1"), ("f", 1.5, "oops"),
 ("s", "underfifty", "leak"),
 ("n", 6, "paper"),
 ("n", 7, "lab"), ("r", "l07", "labclip", "35% PERFUME OIL"), ("r", "l09", "labclip", "10+ HOURS"), ("r", "l08", "labclip", "OIL: FELT"),
 ("n", 13, "legit"), ("n", 15, "legit3"),
 ("n", 9, "who"), ("r", "l02", "money"), ("s", "stop300", "money"), ("s", "fivehundred", "money"),
 ("n", 10, "receipt"),
 ("r", "l18", "verdict"), ("r", "l17", "verdict"), ("r", "l20", "verdict"), ("r", "l24", "verdict"),
 ("n", 16, "closed"), ("n", 11, "closed2"),
]
# FINAL (v16): the 90s, faster. Designer-bottle evidence (light blur), then the leak, the lab, the twist, and a fast-cut
# praise montage of every witness before the case closes.
PF = [
 ("n", 21, "cold"), ("n", 1, "suspect"), ("n", 3, "board2"),
 ("n", 22, "exhibit"), ("s", "seebottle", "evidence"), ("s", "fourhundred", "evidence"), ("s", "creed400", "evidence"), ("s", "smelllike", "evidence"),
 ("s", "shy295", "evidence"), ("s", "hefty", "evidence"),
 ("n", 4, "tape"), ("s", "cannotbeat", "leak1"), ("f", 1.1, "oops"), ("s", "underfifty", "leak"),
 ("n", 6, "paper"),
 ("n", 7, "lab"), ("r", "l07", "labclip", "35% PERFUME OIL"), ("r", "l09", "labclip", "10+ HOURS"),
 ("n", 13, "legit"),
 ("n", 9, "who"), ("r", "l02", "money"),
 ("n", 10, "receipt"),
 ("n", 23, "reveal"), ("n", 24, "reveal2"),
 ("r", "l16", "praise"), ("s", "nose", "praise"), ("r", "l15", "praise"), ("r", "l18", "praise"), ("r", "l13", "praise"), ("r", "l12", "praise"),
 ("r", "l08", "praise"), ("r", "l10", "praise"), ("r", "l04", "praise"), ("r", "l17", "praise"),
 ("r", "l20", "praise"), ("r", "l22", "praise"), ("r", "l24", "praise"),
 ("n", 16, "closed"), ("n", 11, "closed2"),
]
# THE HEIST (60s): the crew roll-call (freeze + role card), the target vault, the plan, the take, the getaway, the reveal.
PH = [
 ("n", 25, "cold"), ("n", 26, "meet"),
 ("s", "nose", "crew"), ("f", 0.6, "role", "THE NOSE"), ("r", "l07", "crew"), ("f", 0.6, "role", "THE CHEMIST"),
 ("r", "l02", "crew"), ("f", 0.6, "role", "THE INSIDE MAN"), ("s", "fivebottles", "crew"), ("f", 0.6, "role", "THE ACCOUNTANT"),
 ("r", "l10", "crew"), ("f", 0.6, "role", "THE MUSCLE"), ("r", "l24", "crew"), ("f", 0.6, "role", "THE CLOSER"),
 ("n", 27, "target"), ("s", "fourhundred", "evidence"), ("s", "lv500", "evidence"),
 ("n", 28, "plan"),
 ("n", 29, "vault"), ("r", "l06", "proof"), ("r", "l11", "proof"), ("r", "l14", "proof"), ("r", "l09", "proof"),
 ("n", 30, "take"),
 ("n", 31, "getaway"),
 ("n", 32, "reveal"), ("n", 33, "reveal2"),
 ("r", "l18", "praise"), ("r", "l16", "praise"), ("r", "l17", "praise"), ("r", "l22", "praise"),
]
PLAN = {"60": P60, "90": P90, "f": PF, "h": PH}[V]
SPD = {"60": 1.12, "90": 1.05, "f": 1.12, "h": 1.12}[V]
ASPD = {"praise": 1.2, "proof": 1.15} if V in ("f", "h") else {}           # the praise montage cuts faster still
NSPD = 1.1 if V in ("f", "h") else 1.0                      # narrator pace
BLUR = 4 if V in ("f", "h") else 9                          # designer bottles: light enough to recognise                      # creator lines play a touch faster in the tight cut
GAP = {"60": 0.03, "90": 0.08, "f": 0.02, "h": 0.02}[V]                     # air between two creator lines
ENDD = {"60": 4.3, "90": 5.0, "f": 5.0, "h": 5.0}[V]                      # end card hold
BT = 0.5                                              # 120 BPM grid for the montages
OUT = U.R + f"film-hf/assets/e15{V}/"; os.makedirs(OUT, exist_ok=True)
AUD = S + f"v15{V}/"; os.makedirs(AUD, exist_ok=True)
up = lambda t, g: math.ceil(t / g - 1e-6) * g
def ff(*a): subprocess.run(["ffmpeg", "-v", "error", "-y", *a], check=True)
plan = []; T = 0.0; n = 0
for e in PLAN:
    kind, ref, act = e[0], e[1], e[2]; tag = e[3] if len(e) > 3 else None
    idn = f"x{n:02d}"; n += 1
    prev = plan[-1] if plan else None
    if kind in ("r", "s") and prev and prev["kind"] in ("r", "s"):
        T += GAP
        if V != "60" and act in ("coverup", "verdict", "praise"): T = up(T, BT / 4 if act == "praise" else BT / 2)       # montage cuts land on the half-beat
    s0 = round(T, 3)
    if kind == "n":
        d = NLEN[ref] / NSPD + (0.7 if act == "reveal2" else 0); ff("-i", NF(ref), "-af", f"atempo={NSPD}" if NSPD != 1 else "anull", AUD + idn + ".wav")
        plan.append(dict(id=idn, kind="n", act=act, n=ref, txt=NTXT[ref], s0=s0, s1=round(s0 + d, 3), words=[], bleeps=[]))
    elif kind in ("t", "f"):
        d = ref; plan.append(dict(id=idn, kind=kind, act=act, tag=tag, s0=s0, s1=round(s0 + d, 3), words=[], bleeps=[]))
    elif kind == "r":
        sp = ASPD.get(act, SPD); p = L12[ref]; d = (p["s1"] - p["s0"]) / sp
        ff("-i", D12 + p["id"] + ".wav", "-af", f"atempo={sp}" if sp != 1 else "anull", AUD + idn + ".wav")
        words = [[w, round(s0 + (wt - p["s0"]) / sp, 3), False] for w, wt in p["words"]]
        plan.append(dict(id=idn, kind="r", act=act, tag=tag, src=ref, k=p["k"], spd=sp, s0=s0, s1=round(s0 + d, 3), words=words, bleeps=[], strips=[], masks=[]))
    else:
        s = seg13.S[ref]; k = s["k"]; ws = [w for w in U.W[k] if w[1] >= s["t0"] - 0.02][:s["n"]]
        last = ws[-1][1]; cap = min(U.nextword(k, last), last + 1.2, s.get("stop", 1e9))
        sp = ASPD.get(act, SPD); a, b = U.bounds(k, s["t0"], cap); d = (b - a) / sp
        U.speech(AUD + idn + ".wav", k, a, b, spd=sp)
        fx = s.get("fix", {}); bl = set(round(x, 2) for x in s.get("bleep", [])); rt = lambda t_, a=a, s0=s0, sp=sp: round(s0 + (t_ - a) / sp, 3)
        words = [[fx.get(w, w), rt(max(a, wt)), round(wt, 2) in bl] for w, wt in ws]
        bleeps = []
        for j, (w, wt) in enumerate(ws):
            if round(wt, 2) in bl:
                e_ = ws[j + 1][1] if j + 1 < len(ws) else b
                x_ = [rt(wt - 0.03), rt(min(e_, wt + 1.0) - 0.02)]
                if bleeps and x_[0] - bleeps[-1][1] < 0.06: bleeps[-1][1] = x_[1]
                else: bleeps.append(x_)
        bars = [dict(kf=[[round(s0 + (t - a) / sp, 3), x0, y0, x1, y1] for t, x0, y0, x1, y1 in tr]) for tr in s.get("bars", [])]
        plan.append(dict(id=idn, kind="s", act=act, tag=tag, seg=ref, k=k, a=a, spd=sp, s0=s0, s1=round(s0 + d, 3), words=words, bleeps=bleeps,
                         strips=s.get("strips", []) + (HIDES.get(ref, {}).get("strips", []) if V in ("f", "h") else []),
                         masks=s.get("masks", []) + (HIDES.get(ref, {}).get("masks", []) if V in ("f", "h") else []), capy=s.get("capy"), bars=bars))
    T = plan[-1]["s1"]
END_T = round(T + 0.15, 3); EV = 1.04 if V in ("f", "h") else 1.0
END = round(END_T + max(ENDD, 0.35 + NLEN[ENDVO] / EV + 0.3), 3)
ff("-i", NF(ENDVO), "-af", f"atempo={EV}" if EV != 1 else "anull", AUD + "endvo.wav")
# no black covers: designer bottles get a light blur (the shape still reads, the name does not), burned-in captions a heavy one.
# Regions are output-frame fractions; a moving bar track is blurred over the union of its keyframes.
HIDE = {"l09": [(0.33, 0.55, 1.0, 1.0)]}            # pre-reveal creator lines whose bottle label reads VELARIO
def blurpost(path, regions):
    if not regions: return
    tmp = path + ".tmp.mp4"; os.replace(path, tmp); fc = ["[0:v]null[v0]"]; cur = "v0"
    for j, (x0, y0, x1, y1, st) in enumerate(regions):
        X, Y = int(x0 * 1080) // 2 * 2, int(y0 * 1920) // 2 * 2; Wd, H = max(16, int((x1 - x0) * 1080) // 2 * 2), max(16, int((y1 - y0) * 1920) // 2 * 2)
        fc.append(f"[{cur}]split[a{j}][b{j}];[b{j}]crop={Wd}:{H}:{X}:{Y},boxblur={st}:2[c{j}];[a{j}][c{j}]overlay={X}:{Y}[v{j + 1}]"); cur = f"v{j + 1}"
    ff("-i", tmp, "-filter_complex", ";".join(fc), "-map", f"[{cur}]", "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", path); os.remove(tmp)
def regions(p):
    r = []; m = 0.025
    for b in p.get("bars", []):
        xs = [f[1] for f in b["kf"]] + [f[3] for f in b["kf"]]; ys = [f[2] for f in b["kf"]] + [f[4] for f in b["kf"]]
        r.append((max(0, min(xs) - m), max(0, min(ys) - m), min(1, max(xs) + m), min(1, max(ys) + m), BLUR))
    for x0, y0, x1, y1 in p.get("strips", []) + p.get("masks", []): r.append((x0, y0, x1, y1, 22))
    return r
# video: each creator slot runs until the next item starts (held on its last frame), freezes are a graded still
for i, p in enumerate(plan):
    nxt = plan[i + 1]["s0"] if i + 1 < len(plan) else END_T
    p["vd"] = round(nxt - p["s0"], 3)
    if p["kind"] == "r":
        ff("-i", U.R + f"film-hf/assets/b12/{p['src']}.mp4", "-vf", f"setpts=PTS/{p['spd']},tpad=stop_mode=clone:stop_duration=1.5", "-an",
           "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", "-t", f"{p['vd'] + 0.1:.3f}", OUT + p["id"] + ".mp4")
        if V in ("f", "h") and p["src"] in HIDE and p["act"] != "praise":   # brand stays hidden until the reveal: blur the label
            blurpost(OUT + p["id"] + ".mp4", [(*r_, 22) for r_ in HIDE[p["src"]]])
    elif p["kind"] == "s":
        U.render(OUT + p["id"] + ".mp4", p["k"], p["a"], p["vd"] + 0.05, spd=p["spd"], vstop=seg13.S[p["seg"]].get("vstop"), z=1.0, y0=0.0, xc=0.5)
        p["blurred"] = regions(p); blurpost(OUT + p["id"] + ".mp4", p["blurred"]); p["bars"] = []; p["strips"] = []; p["masks"] = []
    elif p["kind"] == "f":
        src = OUT + plan[i - 1]["id"] + ".mp4"
        ff("-sseof", "-0.15", "-i", src, "-frames:v", "1", "-vf", "hue=s=0,eq=contrast=1.35:brightness=-0.04", OUT + p["id"] + ".jpg")
# grayscale witness stills for the board / cold open flashes (graded in ffmpeg, never CSS filters)
for f in sorted(os.listdir(U.R + "film-hf/assets/c14")):
    if f.endswith(".jpg") and f[:3] not in ("l05", "l23"):
        ff("-i", U.R + "film-hf/assets/c14/" + f, "-vf", "hue=s=0,eq=contrast=1.2:brightness=-0.03,scale=540:-2", OUT + "g_" + f)
ev = [p for p in plan if p["act"] == "evidence"]
if ev: ff("-ss", "0.4", "-i", OUT + ev[0]["id"] + ".mp4", "-frames:v", "1", "-vf", "crop=1080:1080:0:300,scale=600:600", OUT + "exhibit.jpg")
# evidence-board polaroids: face crops from the graded stills
for f, y in (("l04", 150), ("l09", 170), ("l07", 200), ("l14", 170), ("l08", 160), ("l12", 220)):
    ff("-i", OUT + f"g_{f}.jpg", "-vf", f"crop=540:620:0:{y},scale=300:-2", OUT + f"pf_{f}.jpg")
U.render(OUT + "broll.mp4", "b0ecd922", 9.0, END - END_T + 0.05, dl=[(426, 700, 146, 80), (380, 790, 194, 110)], bottle=(0.5, 0.42, 0.6))
TL = dict(name="THE HEIST" if V == "h" else "THE $49 SECRET", V=V, nspd=NSPD, endvo=round(END_T + 0.35, 3), plan=plan, END_T=END_T, END=END, BT=BT, dir=f"e15{V}", audio=f"v15_{V}_mix.wav")
json.dump(TL, open(AUD + "timeline.json", "w"), indent=1); json.dump(TL, open(U.R + f"reel-src/ugc/timeline15_{V}.json", "w"), indent=1)
for p in plan:
    print(p["id"], f"{p['s0']:6.2f}-{p['s1']:6.2f}", p["kind"], p["act"], p.get("txt") or " ".join(w for w, _, _ in p["words"]))
print("END_T", END_T, "END", END, "creator lines", sum(1 for p in plan if p["kind"] in "rs"), "creators", len(set(p["k"] for p in plan if p.get("k"))))
