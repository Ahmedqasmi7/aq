# v12 "VELARIO ANTHEM": the creators' own voices become the song. 120 BPM. Every punch word lands on a beat.
# 0-2s hook "better quit sleeping on Velario" (Velario on beat 2) -> drop -> ROLL CALL: six creators say "Velario"
# one per beat over six bottle close-ups MATCH-CUT (label centred at the same point, same size) -> "35%" chant x4
# -> verdict run (obsessed / seriously addictive / that's insane / beast mode / 10 out of 10 / compliments)
# -> "three of these for $109" -> "so happy I found Velario" -> end card. Usage: plan12.py
import json, os, sys
sys.path.insert(0, os.path.dirname(__file__)); import ugclib as U
OUT = U.R + "film-hf/assets/a12/"; os.makedirs(OUT, exist_ok=True)
AUD = "/tmp/claude-0/s/698467489436/scratchpad/v12/"; os.makedirs(AUD, exist_ok=True)
BT = 0.5
WM_576 = (420, 712, 150, 66)        # TikTok handle, lower right, 576x1024 sources
# t0: first word onset, cap: hard end (s), anchor: word to put on the beat `at`; slot: [s0, s1) on the reel clock
# vis: picture source; lip=True keeps lip sync (picture starts where the audio starts), else vs = b-roll start
S = [
 dict(id="hook", k="f58eba25", t0=12.48, cap=14.12, anchor=13.36, at=1.0, s0=0.0, s1=2.0, lip=True, crop=dict(z=1.5, y0=0.2, xc=0.5), dl=[(330, 698, 245, 92)], txt="QUIT SLEEPING ON"),
 dict(id="r1", k="1c297230", t0=4.16, cap=5.05, at=2.0, s0=2.0, s1=3.0, vk="1c297230", vs=4.70, crop=dict(bottle=(0.61, 0.47, 0.56)), dl=[(12, 476, 140, 62), (430, 688, 145, 100)], txt="IMAGINE"),
 dict(id="r2", k="44a7c07d", t0=9.68, cap=10.6, at=3.0, s0=3.0, s1=4.0, vk="44a7c07d", vs=9.80, crop=dict(bottle=(0.53, 0.41, 0.42)), txt="AURUS"),
 dict(id="r3", k="f375d82d", t0=1.36, cap=2.32, at=4.0, s0=4.0, s1=5.0, vk="f375d82d", vs=0.55, crop=dict(bottle=(0.5, 0.55, 0.62)), txt="ROSE XCLUSIV"),
 dict(id="r4", k="cb7c564a", t0=5.76, cap=6.6, at=5.0, s0=5.0, s1=6.0, vk="cb7c564a", vs=9.30, crop=dict(bottle=(0.49, 0.41, 0.62)), dl=[(420, 712, 150, 70)], txt="GALAXY"),
 dict(id="r5", k="5ff37388", t0=4.32, cap=5.1, at=6.0, s0=6.0, s1=7.0, vk="5ff37388", vs=4.95, crop=dict(bottle=(0.41, 0.64, 0.62)), txt="SHY"),
 dict(id="r6", k="131b3479", t0=8.8, cap=9.58, at=7.0, s0=7.0, s1=8.0, vk="131b3479", vs=10.25, crop=dict(bottle=(0.51, 0.50, 0.48)), dl=[(70, 668, 486, 112)], txt="FLORAL"),
 dict(id="p1", k="483548cc", t0=11.2, cap=12.0, at=8.0, s0=8.0, s1=9.0, lip=True, crop=dict(z=1.25, y0=0.02, xc=0.55), txt="35%"),
 dict(id="p2", k="20dfbefb", t0=9.92, cap=10.72, at=9.0, s0=9.0, s1=10.0, lip=True, crop=dict(z=1.25, y0=0.0, xc=0.5), txt="35%"),
 dict(id="p3", k="1c297230", t0=24.88, cap=25.86, at=10.0, s0=10.0, s1=11.0, lip=True, crop=dict(z=1.45, y0=0.15, xc=0.45), txt="35%"),
 dict(id="p4", k="45b04b7e", t0=25.92, cap=26.9, at=11.0, s0=11.0, s1=12.0, lip=True, crop=dict(z=1.0, y0=0.0, xc=0.5), dl=[(60, 492, 360, 86)], txt="35%"),
 dict(id="v1", k="20dfbefb", t0=0.24, cap=0.5, at=12.0, s0=12.0, s1=12.5, lip=True, crop=dict(z=1.5, y0=0.0, xc=0.5), txt="OBSESSED."),
 dict(id="v2", k="96a2c14a", t0=32.32, cap=33.5, anchor=32.8, at=13.0, s0=12.5, s1=13.75, lip=True, crop=dict(z=1.45, y0=0.08, xc=0.55), dl=[(168, 70, 40, 150), (352, 708, 220, 90)], txt="ADDICTIVE."),
 dict(id="v3", k="04cee639", t0=28.0, cap=28.62, anchor=28.24, at=14.0, s0=13.75, s1=14.75, lip=True, crop=dict(z=1.65, y0=0.175, xc=0.5), txt="INSANE."),
 dict(id="v4", k="c2276d57", t0=28.72, cap=29.58, at=15.0, s0=14.75, s1=16.0, lip=True, crop=dict(z=1.25, y0=0.0, xc=0.5), dl=[(392, 708, 182, 90)], txt="BEAST MODE."),
 dict(id="v5", k="3c04e35e", t0=67.68, cap=68.86, anchor=67.84, at=16.0, s0=16.0, s1=17.5, lip=True, crop=dict(z=1.78, y0=0.125, xc=0.715), txt="10/10"),
 dict(id="v6", k="44a7c07d", t0=28.48, cap=29.9, anchor=29.04, at=18.0, s0=17.5, s1=19.0, lip=True, crop=dict(z=1.1, y0=0.0, xc=0.5), txt="COMPLIMENTS."),
 dict(id="o1", k="44a7c07d", t0=14.88, cap=16.7, anchor=15.92, at=20.0, s0=19.0, s1=21.0, lip=True, crop=dict(z=1.25, y0=0.0, xc=0.5), txt="3 FOR $109"),
 dict(id="e1", k="45b04b7e", t0=13.36, cap=15.3, anchor=14.4, at=22.0, s0=21.0, s1=22.5, lip=True, crop=dict(z=1.0, y0=0.0, xc=0.5), dl=[(60, 492, 360, 86)], txt="SO HAPPY I FOUND"),
]
BROLL = dict(k="cb7c564a", vs=10.4, dur=3.0, crop=dict(bottle=(0.48, 0.49, 0.54)), dl=[(420, 712, 150, 70)])
plan = []
for s in S:
    a, b = U.bounds(s["k"], s["t0"], s["cap"])
    anc = s.get("anchor", s["t0"])
    at = s["at"] - (anc - a)                      # reel time where the audio chunk starts
    at = max(s["s0"] - 0.25, at)
    b = min(b, a + (s["s1"] + 0.12 - at))         # never ring more than a hair past the slot
    U.speech(AUD + s["id"] + ".wav", s["k"], a, b)
    dur = s["s1"] - s["s0"]
    if s.get("lip"): vk, vs = s["k"], a + (s["s0"] - at)
    else: vk, vs = s["vk"], s["vs"]
    U.render(OUT + s["id"] + ".mp4", vk, max(0, vs), dur + 0.05, dl=s.get("dl", ()), **s["crop"])
    plan.append(dict(id=s["id"], at=round(at, 3), a=round(a, 3), b=round(b, 3), s0=s["s0"], s1=s["s1"], txt=s["txt"], beat=s["at"]))
    print(f'{s["id"]:5s} slot {s["s0"]:5.2f}-{s["s1"]:5.2f} audio@{at:6.3f} len {b-a:.2f}  {s["txt"]}')
END_T = S[-1]["s1"]; END = END_T + BROLL["dur"]
U.render(OUT + "broll.mp4", BROLL["k"], BROLL["vs"], BROLL["dur"] + 0.05, dl=BROLL["dl"], **BROLL["crop"])
json.dump(dict(plan=plan, END_T=END_T, END=END, BPM=120), open(AUD + "timeline.json", "w"), indent=1)
json.dump(dict(plan=plan, END_T=END_T, END=END, BPM=120), open(U.R + "reel-src/ugc/timeline12.json", "w"), indent=1)
print("END", END)
