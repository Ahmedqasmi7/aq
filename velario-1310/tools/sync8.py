# v8 sync audit: every cut vs the music grid / punch words, every hit vs its word, frame-quantised at 30fps.
import json, numpy as np
D="/tmp/claude-0/s/698467489436/scratchpad/v8/"; T=json.load(open(D+"timeline.json")); S=json.load(open(D+"shots_plan.json"))["S"]
P=T["P"]; G=np.array(T["G"]); H=np.sort(np.concatenate([G,(G[:-1]+G[1:])/2]))
anchors=np.sort(np.concatenate([H,[p["punch"] for p in P],[p["t"]-0.03 for p in P]]))
f=lambda x: round(x*30)/30
worst=0; rows=[]
for s in S[1:]:
    t=s[0]; d=float(np.min(np.abs(anchors-t))); worst=max(worst,d)
    kind="beat" if np.min(np.abs(H-t))<0.034 else ("punch" if min(abs(p["punch"]-t) for p in P)<0.034 else "phrase-in")
    rows.append((t,kind,round(d*1000)))
print("cuts:",len(S)-1,"max offset to an anchor (ms):",round(worst*1000))
from collections import Counter; print(Counter(r[1] for r in rows))
hits=[p for p in P if p["pw"]>=2]
gap=[round(abs(f(p["punch"])-p["punch"])*1000) for p in hits]
onbeat=[p for p in P if p["i"]<18 and p["pw"]>=2 and np.min(np.abs(G-p["punch"]))>0.002]
print("hits:",len(hits),"max frame quantisation (ms):",max(gap),"| punch hits off the beat grid:",[p["txt"] for p in onbeat])
for t,k,d in rows: print(f"  cut {t:6.2f}s  {k:9s} {d:3d}ms")
