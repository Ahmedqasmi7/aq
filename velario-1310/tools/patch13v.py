# Post-plan fixes from the v13a/b/c frame review, applied to a variant timeline in place (output-frame fractions):
# 96a2 clips: full-width bar over the burned "40% Oil concentration" text (we never claim 40%) for its first 0.6 s, and a
# bar over the CHANEL book on the shelf for the whole clip. 5ff3 clips: caption strip taken lower, burned captions peeked. 0bd5 advice: strip over its burned captions.
import json, sys
p = sys.argv[1]; t = json.load(open(p))
for q in t["plan"]:
    sg = q.get("seg")
    if sg in ("inspired49", "spend49"):
        s0, s1 = q["s0"], q["s1"]
        q["bars"] = [dict(kf=[[s0 - 0.04, 0.27, 0.07, 0.41, 0.26], [s1, 0.27, 0.07, 0.41, 0.26]], until=None)]
        if sg == "inspired49": q["bars"].insert(0, dict(kf=[[s0 - 0.04, 0.0, 0.05, 0.97, 0.31], [s0 + 0.6, 0.0, 0.05, 0.97, 0.31]], until=round(s0 + 0.6, 3)))
    if sg in ("shy295", "only4999", "only4999l"):
        q["strips"] = [[0.0, 0.6, 1.0, 0.76]]
    if sg == "advice": q["strips"] = [[0.0, 0.64, 1.0, 0.75]]
t["END"] = round(t["END_T"] + 4.2, 3)                # end card holds long enough to read the shop line
json.dump(t, open(p, "w")); print("patched", p)
