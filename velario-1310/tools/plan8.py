# v8 edit plan (Meta/TikTok 34s): one smooth accelerating ride. Exposé on old b-roll, proof on the premium uploads,
# Velario name and branded bottles ONLY from "Velario Fragrances." onward. Every cut on a beat or a punch word.
import json, glob, numpy as np
D="/tmp/claude-0/s/698467489436/scratchpad/v8/"; T=json.load(open(D+"timeline.json"))
P=T["P"]; G=[x for x in T["G"]]; END=T["END"]
pu=lambda i: P[i]["punch"]; st=lambda i: P[i]["t"]
U="/root/.claude/uploads/b54a303e-e667-5ec6-9bfd-ebf9e791857f/"; R="/home/user/aq/velario-1310/reel-src/"
def up(k): return glob.glob(U+k+"*")[0]
OLD={"MONEY":"r5_moneyrain.mp4","AISLE":"Camera_rushing_down_empty_aisle_f57811ca.mp4","BILL":"Model_beside_perfume_billboard_M…_7c589bb9_1080p.mp4",
"CARPET":"Woman_walking_down_red_carpet_54926ffd.mp4","QUEUE":"r3_queue.mp4","ROPE":"r3_rope.mp4","ALC":"Alcohol_pouring_into_glass_cylinder_0e6c35d0.mp4",
"BOTL":"Industrial_perfume_bottling_line…_15b7dcf1.mp4","AZU":"hero/v_azur.mp4","IMA":"hero/v_imagine.mp4","NOM":"hero/v_nomade.mp4","AUR":"hero/v_aurus.mp4"}
def o(k): return R+OLD[k]
S=[]
def add(t0,t1,path,src_in,sp=1.0,x=0.5,mode=""): S.append([round(t0,3),round(t1,3),path,src_in,sp,x,mode])
def beats(a,b,n,half=False):
    g=sorted(G+[(x+y)/2 for x,y in zip(G[:-1],G[1:])]) if half else G
    return [a]+[x for x in g if a+0.2<x<b-0.2][n-1::n]+[b]
def block(a,b,n,srcs,half=False):
    pts=beats(a,b,n,half)
    for k,(x,y) in enumerate(zip(pts[:-1],pts[1:])):
        if k<len(srcs): p,i,sp,xo=srcs[k]; add(x,y,p,i,sp,xo)
        else: add(x,y,p,None,sp,xo)       # continue the last source (no repeat)
c=lambda i: st(i)-0.03                    # cut just before the phrase starts
# hook + exposé
add(0.0, c(1), o("MONEY"), 0.2, 0.5, mode="slow")                    # $1,635
add(c(1), pu(1), o("AISLE"), 0.3, 0.8, mode="slow")                  # three bottles of
add(pu(1), c(2), o("ROPE"), 0.2, 0.9)                                # designer perfume (the velvet rope)
add(c(2), c(4), o("ALC"), 0.3, 0.9)                                  # most of it? alcohol.
add(c(4), pu(5), o("BOTL"), 0.4, 1.0)                                # the rest?
add(pu(5), pu(6), o("BILL"), 0.3, 1.0)                               # a billboard
add(pu(6), pu(7), o("CARPET"), 0.3, 1.0)                             # a red carpet
add(pu(7), c(8), up("bf95ab59"), 3.76, 0.4, mode="slow")             # a famous face
add(c(8), c(9), up("bf95ab59"), 4.7, 0.78, mode="slow")              # not paying for the scent (the crowd)
add(c(9), c(10), o("QUEUE"), 0.2, 1.0, mode="crop")                  # paying for the name (the queue)
# the reveal line: unbranded mystery bottle, then the stone
block(c(10), c(11), 4, [(up("4b8cf032"),7.6,0.8,0.5),(up("62377358"),0.05,0.9,0.45)])
# proof, cut every 2 beats
block(c(11), c(12), 2, [(up("666ea31a"),0.5,1.0,0.5),(up("b8d37fa6"),1.0,1.0,0.5)])
add(c(12), c(13), up("17fce72a"), 1.5, 1.1)                         # extrait: oil blooming in amber
block(c(13), c(14), 2, [(up("1ab20f5f"),0.6,1.0,0.62),(up("27cab23f"),5.82,0.95,0.5)])
block(c(14), c(15), 1, [(up("bbbec71e"),0.9,1.0,0.5),(up("bbbec71e"),2.05,1.0,0.45),(up("bbbec71e"),3.0,1.0,0.5),(up("bbbec71e"),4.6,1.0,0.5)])
add(c(15), c(16), up("b197ead0"), 0.6, 1.0)                          # a sixth of the cost: one drop
# VELARIO: the brand appears for the first time
vb=[x for x in G if x>pu(16)+0.85][0]                              # the first beat after the VELARIO hit settles
add(c(16), vb, up("8695b39f"), 0.4, 0.8)      # hero on stone under the VELARIO title
block(vb, c(18), 2, [(o("AZU"),0.5,0.8,0.5),(o("NOM"),0.6,0.8,0.5),(up("55326837"),0.5,0.8,0.5)])
add(c(18), END, o("AUR"), 0.3, 0.5, mode="slow")                     # the question + end card on Aurus
json.dump({"S":S,"END":END},open(D+"shots_plan.json","w"))
for s in S: print(f"{s[0]:6.2f}-{s[1]:6.2f} {round(s[1]-s[0],2):5.2f} {s[2].split('/')[-1][:30]:30s} in={s[3]} sp={s[4]} {s[6]}")
