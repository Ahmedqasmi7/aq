# v5 VO edit: crafted take A + "don't want you to find" pickup. Gaps tighten as the film goes on (acceleration).
import json
SIL=[(0,.216),(3.664,4.457),(5.450,6.127),(7.103,7.577),(8.149,8.523),(8.950,9.408),(10.059,10.448),(10.954,11.428),
(12.210,12.588),(13.129,13.577),(14.431,14.920),(15.739,16.341),(18.098,18.618),(19.850,20.111),(21.151,21.726),
(22.379,22.680),(24.388,24.664),(25.606,25.879),(26.976,27.162),(28.402,28.707),(29.505,29.719),(30.983,31.298),
(33.976,34.200),(35.539,35.766),(36.341,36.539),(37.406,37.691),(38.217,38.516),(39.164,39.524),(40.116,40.449),
(42.124,42.653),(43.288,43.592),(44.193,44.382),(45.251,45.527),(47.014,47.23)]
TXT=["You paid 1635 for three bottles of perfume.","Do you know what's inside?","Mostly alcohol.","The billboard?","Your money.",
"The red carpet?","Your money.","The velvet rope?","Your money.","The name on the bottle?","Most of your money.",
"Still feel like a smart choice?","What if the perfume","was the whole point?","Velario.",
"Thirty-five percent perfume oil.","Extrait strength.","Ten-plus hours.","Still on you at midnight.","Small batch.","Made in USA.",
"Inspired by the designer scents you already love.","At a sixth of the cost.","Any three.","One twenty-nine.","Don't love it?",
"Send it back.","So...","what are you really paying for?","Velario.","Any three,","one twenty-nine.","Wear velario dot com."]
ch=[]
for i in range(len(SIL)-1):
    a=SIL[i][1]; b=SIL[i+1][0]
    # padding inside the neighbouring silences
    a0=max(SIL[i][0], a-0.06); b0=min(SIL[i+1][1], b+0.13)
    ch.append({"src":"A","a":round(a0,3),"b":round(b0,3),"txt":TXT[i]})
assert len(ch)==len(TXT)
ch.insert(15,{"src":"P","a":4.99,"b":9.09,"txt":"This is the perfume brand the designer houses don't want you to find."})
def factor(i):
    if i<=3: return 1.0      # hook: let it breathe
    if i<=11: return 0.8
    if i<=15: return 0.6
    if i<=28: return 0.42
    if i==29: return 1.0    # "So..." beat before the question
    return 0.9
t=0.25; prev=None
for i,c in enumerate(ch):
    if prev is not None:
        nat = 0.30 if (c["src"]!=prev["src"]) else max(0.0, c["a"]-prev["b"])
        if i==16: nat=0.20
        g=max(0.06, nat*factor(i))
        g={14:0.42,15:0.36,29:0.50,30:0.32}.get(i,g)
        t += g
    c["t"]=round(t,3); c["e"]=round(t+c["b"]-c["a"],3); t=c["e"]; prev=c
json.dump(ch,open("/tmp/claude-0/s/698467489436/scratchpad/v5/vo.json","w"),indent=0)
for i,c in enumerate(ch): print(i,c["t"],c["e"],c["txt"])
