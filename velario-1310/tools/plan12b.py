# v12b "VELARIO ANTHEM" rebuild: one complete short line per creator (no single-word fragments), 128 BPM,
# lines packed back to back on the 16th grid, 8-beat bottle ROLL CALL after the problem, every line captioned
# word by word from ASR timings. Usage: plan12b.py
import json, os, sys, math
sys.path.insert(0, os.path.dirname(__file__)); import ugclib as U
OUT = U.R + "film-hf/assets/b12/"; os.makedirs(OUT, exist_ok=True)
AUD = "/tmp/claude-0/s/698467489436/scratchpad/v12b/"; os.makedirs(AUD, exist_ok=True)
BPM = 128; BT = 60 / BPM; G = BT / 4; SPD = 1.12
WM = (426, 700, 146, 80)
# k, first word onset t0, n words, display words (same count), crop, delogo
L = [
 ("ffd64b03", 0.64, 4, "You are not ready", dict(z=1.9, y0=0.0, xc=0.65), []),
 ("f58eba25", 12.48, 5, "Better quit sleeping on Velario", dict(z=1.5, y0=0.2, xc=0.5), [(330, 698, 245, 92)]),
 ("55c8f4de", 0.24, 6, "The perfume houses are robbing us.", dict(z=1.5, y0=0.0, xc=0.5), [(4, 462, 245, 76)]),
 ("c7650a79", 0.16, 7, "Why are people still paying over $300?", dict(z=1.3, y0=0.05, xc=0.55), []),
 ("CHORUS",),
 ("90cb8bc0", 1.28, 4, "The sexiest men's fragrance.", dict(z=1.8, y0=0.0, xc=0.5), []),
 ("7a428f27", 0.80, 6, "This is not a paid sponsorship.", dict(z=1.7, y0=0.05, xc=0.5), []),
 ("b0ecd922", 17.04, 6, "They're strong, they project, they last.", dict(z=1.5, y0=0.0, xc=0.5), []),
 ("75b37066", 5.68, 3, "35% oil concentration", dict(z=1.6, y0=0.0, xc=0.5), []),
 ("00f82194", 66.48, 6, "Holy mackerel, I feel the oil.", dict(z=1.4, y0=0.2, xc=0.5), [(440, 880, 250, 110)]),
 ("9701771d", 29.20, 6, "It will last 10 hours plus.", dict(z=1.45, y0=0.0, xc=0.5), []),
 ("c2276d57", 28.72, 2, "Beast mode.", dict(z=1.25, y0=0.0, xc=0.5), [(392, 708, 182, 90)]),
 ("96a2c14a", 32.32, 2, "Seriously addictive.", dict(z=1.45, y0=0.08, xc=0.55), [(168, 70, 40, 150), (352, 708, 220, 90)]),
 ("33b87533", 56.48, 4, "So decadent and rich.", dict(z=1.25, y0=0.15, xc=0.55), []),
 ("CHORUS",),
 ("8710f56c", 26.56, 5, "It just smells so clean.", dict(z=1.6, y0=0.15, xc=0.5), []),
 ("bd13121a", 47.68, 5, "Without smelling rough or cheap.", dict(z=1.3, y0=0.1, xc=0.45), []),
 ("ba665670", 40.64, 5, "Same scent profile, better performance.", dict(z=1.4, y0=0.0, xc=0.5), []),
 ("1c297230", 20.08, 4, "Can't tell them apart.", dict(z=1.7, y0=0.06, xc=0.5), []),
 ("1249314f", 3.44, 5, "Velario Fragrances has nailed it.", dict(z=1.5, y0=0.0, xc=0.5), []),
 ("3c04e35e", 67.68, 5, "A 10 out of 10.", dict(z=1.78, y0=0.125, xc=0.715), []),
 ("13da8647", 21.68, 4, "You cannot beat that.", dict(z=1.3, y0=0.1, xc=0.55), []),
 ("04cee639", 28.64, 5, "Forget buying doubles, buy triples.", dict(z=1.65, y0=0.175, xc=0.5), []),
 ("483548cc", 25.04, 9, "And I know you're checking that cart right now", dict(z=1.25, y0=0.02, xc=0.55), [(410, 655, 165, 70)]),
 ("45b04b7e", 43.44, 6, "Where's my wallet? Take my money.", dict(z=1.0, y0=0.0, xc=0.5), [(105, 510, 262, 46)]),
 ("44a7c07d", 15.12, 6, "Get three of these for $109.", dict(z=1.3, y0=0.0, xc=0.45), []),
 ("7b013f10", 15.12, 6, "Don't be dumb. Just get this.", dict(z=1.6, y0=0.05, xc=0.5), []),
]
ROLL = [  # (picture key, start, bottle crop, delogo, name)
 ("1c297230", 4.70, (0.61, 0.47, 0.56), [(12, 476, 140, 62), (430, 688, 145, 100)], "IMAGINE"),
 ("44a7c07d", 9.80, (0.53, 0.41, 0.42), [], "AURUS"),
 ("f375d82d", 0.55, (0.5, 0.55, 0.62), [], "ROSE XCLUSIV"),
 ("b0ecd922", 9.50, (0.5, 0.42, 0.6), [WM, (380, 790, 194, 110)], "GALAXY"),
 ("5ff37388", 4.95, (0.41, 0.64, 0.62), [], "SHY"),
 ("131b3479", 10.25, (0.51, 0.50, 0.48), [(70, 668, 486, 112)], "FLORAL"),
 ("76e9ac11", 49.60, (0.45, 0.52, 0.5), [WM], "ROUGEON"),
]
up = lambda t, g: math.ceil(t / g - 1e-6) * g
# CHORUS: 8 beats. Beats 0-6 bottle close-ups (product name), beat 7 VELARIO slam. Four creators chant "Velario"
# on beats 0, 2, 4, 6 (off-screen voices over the bottles); the last chorus stacks all four (gang vocal) under the end card.
CHANT = [("ffd64b03", 5.36), ("8710f56c", 29.76), ("b0ecd922", 5.76), ("7a428f27", 4.16)]
for j, (k, t0) in enumerate(CHANT):
    a, b = U.bounds(k, t0, min(U.nextword(k, t0), t0 + 0.9)); U.speech(AUD + f"chant{j}.wav", k, a, b, lufs=-14)
    CHANT[j] = (k, round(t0 - a, 3), round(b - a, 3))       # onset offset inside the wav, length
for j, (k, vs, bot, dl, name) in enumerate(ROLL): U.render(OUT + f"roll{j}.mp4", k, vs, BT + 0.05, dl=dl, bottle=bot)
def chorus(T, c):
    order = [(j + 2 * c) % len(ROLL) for j in range(7)]
    return dict(id=f"ch{c}", kind="chorus", s0=round(T, 4), s1=round(T + 8 * BT, 4), beats=[dict(t=round(T + i * BT, 4), roll=o, txt=ROLL[o][4]) for i, o in enumerate(order)],
                slam=round(T + 7 * BT, 4), chant=[round(T + i * 2 * BT, 4) for i in range(4)])
T = 0.0; plan = []; n = 0
for e in L:
    if e[0] == "CHORUS":
        T = up(T, BT); plan.append(chorus(T, len([p for p in plan if p["kind"] == "chorus"]))); T += 8 * BT
        continue
    k, t0, nw, disp, crop, dl = e
    ws = [w for w in U.W[k] if w[1] >= t0 - 0.02][:nw]
    last = ws[-1][1]; cap = U.nextword(k, last)
    a, b = U.bounds(k, t0, min(cap, last + 1.2))
    d = (b - a) / SPD; idn = f"l{n:02d}"; n += 1
    U.speech(AUD + idn + ".wav", k, a, b, spd=SPD)
    s1 = up(T + d + 0.03, G)
    U.render(OUT + idn + ".mp4", k, a, s1 - T + 0.05, spd=SPD, dl=dl, **crop)
    dw = disp.split(); assert len(dw) == nw, (k, ws, dw)
    words = [[dw[i], round(T + max(0, ws[i][1] - a) / SPD, 3)] for i in range(nw)]
    plan.append(dict(id=idn, kind="line", k=k, s0=round(T, 4), s1=round(s1, 4), sp=round(T + d, 3), words=words, txt=disp))
    print(f"{idn} {T:6.2f}-{s1:6.2f} ({d:.2f}s) {k} {disp}   asr: {' '.join(w[0] for w in ws)}")
    T = s1
END_T = up(T, BT); plan.append(chorus(END_T, 2)); END = round(END_T + 8 * BT + 3.0, 3)
U.render(OUT + "broll.mp4", "cb7c564a", 10.4, 1.3, dl=[(420, 712, 150, 70), (380, 790, 194, 110)], bottle=(0.48, 0.49, 0.54))
TL = dict(chant=CHANT, plan=plan, END_T=END_T, END=END, BPM=BPM, SPD=SPD)
json.dump(TL, open(AUD + "timeline.json", "w"), indent=1); json.dump(TL, open(U.R + "reel-src/ugc/timeline12b.json", "w"), indent=1)
print("END_T", END_T, "END", END)
