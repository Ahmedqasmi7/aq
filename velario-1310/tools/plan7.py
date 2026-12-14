# v7 edit plan (v6 + no dead black before the reveal, clearer 'taught to want' shot): exposé half on the old b-roll, Velario half on the new premium footage. Cuts land on punches/beats,
# cut density rises with the tempo. Every source moment is used once.
import json, numpy as np
D="/tmp/claude-0/s/698467489436/scratchpad/v6/"; T=json.load(open(D+"timeline.json"))
P=T["P"]; G2=np.array(T["G2"]); drop=T["drop"]; climax=T["climax"]; Fe=T["Fe"]; END=T["END"]
pu=lambda i: P[i]["punch"]; st=lambda i: P[i]["t"]
U="/root/.claude/uploads/b54a303e-e667-5ec6-9bfd-ebf9e791857f/"; R="/home/user/aq/velario-1310/reel-src/"
import glob
def up(k): return glob.glob(U+k+"*")[0]
OLD={"MONEY":"r5_moneyrain.mp4","AISLE":"Camera_rushing_down_empty_aisle_f57811ca.mp4","BILL":"Model_beside_perfume_billboard_M…_7c589bb9_1080p.mp4",
"CARPET":"Woman_walking_down_red_carpet_54926ffd.mp4","QUEUE":"r3_queue.mp4","ROPE":"r3_rope.mp4","ALC":"Alcohol_pouring_into_glass_cylinder_0e6c35d0.mp4",
"BOTL":"Industrial_perfume_bottling_line…_15b7dcf1.mp4","WRIST":"Man_resting_wrist_on_desk_02d99e96_1080p.mp4",
"AZU":"hero/v_azur.mp4","IMA":"hero/v_imagine.mp4","NOM":"hero/v_nomade.mp4","AUR":"hero/v_aurus.mp4"}
def o(k): return R+OLD[k]
S=[]   # (t0,t1,path,in,speed,xoff,mode)  mode: "" | "slow" | "freeze" | "crop:QUEUE"
def add(t0,t1,path,src_in,sp=1.0,x=0.5,mode=""): S.append([round(t0,3),round(t1,3),path,src_in,sp,x,mode])
# ---- ACT 1: slow. One shot per thought.
add(0.0, st(1)-0.05, o("MONEY"), 0.2, 0.45, mode="slow")
add(st(1)-0.05, st(2)-0.05, o("AISLE"), 0.3, 0.75, mode="slow")
add(st(2)-0.05, pu(3), o("ROPE"), 0.2, 0.9)
add(pu(3), pu(5), o("ALC"), 0.3, 0.9)
add(pu(5), st(6)-0.05, o("ALC"), None, 0, mode="freeze")
add(st(6)-0.05, pu(7), o("BOTL"), 0.4, 1.0)
add(pu(7), pu(8), o("BILL"), 0.3, 1.0)
add(pu(8), pu(9), o("CARPET"), 0.3, 1.0)
add(pu(9), pu(10), up("bf95ab59"), 3.76, 0.33, mode="slow")                 # a famous face
add(pu(10), pu(11), o("QUEUE"), 0.2, 1.0, mode="crop")         # a name you were taught to want
add(pu(11), pu(12), up("bf95ab59"), 4.7, 0.78, mode="slow")    # v7: the crowd in suits, everyone wanting the same thing
add(pu(12), pu(13), o("WRIST"), 0.3, 1.0)
add(pu(13), drop, o("WRIST"), None, 0, mode="freeze")          # v7: time-freeze on the wrist, fades to black under YOU... / OR THEM?
# ---- ACT 2: the reveal and the product, cut to the beat
g=[x for x in G2]
def beats_between(a,b,n):   # cut points every n beats inside [a,b)
    pts=[x for x in g if a+0.15<x<b-0.15][n-1::n] if n>=1 else []
    return [a]+pts+[b]
def block(a,b,n,srcs):
    pts=beats_between(a,b,n); k=0
    for x,y in zip(pts[:-1],pts[1:]):
        p,i,sp,xo=srcs[k%len(srcs)] if k<len(srcs) else srcs[-1]
        if k>=len(srcs): i=None   # continue last source
        add(x,y,p,i,sp,xo); k+=1
add(drop, st(16)-0.05, up("8695b39f"), 0.4, 0.8)                                     # hero on stone, behind VELARIO
blk=[(up("62377358"),0.05,0.9,0.45),(up("1ab20f5f"),0.6,1.0,0.62),(up("1ab20f5f"),2.6,1.0,0.62)]
block(st(16)-0.05, pu(16), 2, blk)
add(pu(16), st(17)-0.03, up("4b8cf032"), 7.9, 0.9, 0.5)                              # "find." a bottle alone in the dark
block(st(17)-0.03, pu(17), 2, [(up("666ea31a"),0.5,1.0,0.5),(up("b8d37fa6"),1.0,1.0,0.5)])
add(pu(17), pu(18), up("17fce72a"), 1.5, 1.2, 0.5)                                   # oil blooming in amber
block(pu(18), pu(19), 2, [(up("27cab23f"),5.82,0.95,0.5),(up("27cab23f"),6.93,0.7,0.5)])
block(pu(19), st(20)-0.03, 1, [(up("bf95ab59"),0.78,1.0,0.5),(up("bf95ab59"),6.56,1.0,0.5),(up("bf95ab59"),7.0,0.8,0.5)])
block(st(20)-0.03, pu(20), 1, [(up("bbbec71e"),0.9,1.0,0.5),(up("bbbec71e"),2.05,1.0,0.45),(up("bbbec71e"),3.0,1.0,0.5)])
add(pu(20), pu(21), up("bbbec71e"), 4.6, 1.0, 0.5)                                   # "love." honey pour
add(pu(21), pu(22), up("b197ead0"), 0.6, 1.0, 0.5)                                   # "a sixth of the cost" single drop
pts=beats_between(pu(22),pu(23),1); hero=[("AZU",0.5),("IMA",0.6),("NOM",0.6),("AZU",1.4)]
for k,(x,y) in enumerate(zip(pts[:-1],pts[1:])): add(x,y,o(hero[min(k,2)][0]),hero[min(k,2)][1],0.8)   # any three
add(pu(23), st(24)-0.03, o("AUR"), 0.5, 0.6)                                         # $129
add(st(24)-0.03, st(25)-0.03, up("bc578051"), 1.2, 0.8, 0.5)                         # now you know
g=sorted(g+[(x+y)/2 for x,y in zip(G2[:-1],G2[1:])])
block(st(25)-0.03, climax, 1, [(up("0989958e"),0.1,1.0,0.5),(up("0989958e"),1.6,1.0,0.5),(up("0989958e"),3.1,1.0,0.5),
      (up("4b8cf032"),4.2,1.0,0.5),(up("b197ead0"),3.5,1.0,0.5),(up("04ec6a6c"),2.95,1.0,0.5),(up("540bd57e"),3.9,1.0,0.5),(up("eb542384"),1.0,1.0,0.5)])
add(climax, Fe, "BLACK", 0, 1)                                                       # NEXT? silence
add(Fe, END, up("bf95ab59"), 7.42, 0.58, 0.5, mode="slow")                                          # end card: Aurus on the pedestal
json.dump({"S":S,"END":END},open(D+"shots_plan.json","w"))
for s in S: print(f"{s[0]:6.2f}-{s[1]:6.2f} {round(s[1]-s[0],2):5.2f} {s[2].split('/')[-1][:28]:28s} in={s[3]} sp={s[4]} {s[6]}")
