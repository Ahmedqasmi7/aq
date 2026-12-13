# v9 "THE RECEIPT" hypercut plan. Every cut on a beat/half-beat (100 BPM). Drop 2 = a new premium moment every 8th note.
import json, glob
D="/tmp/claude-0/s/698467489436/scratchpad/v9/"; T=json.load(open(D+"timeline.json")); P=T["P"]; END=T["END"]; BT=T["BT"]
pu=lambda i: P[i]["punch"]; st=lambda i: P[i]["t"]
U="/root/.claude/uploads/b54a303e-e667-5ec6-9bfd-ebf9e791857f/"; R="/home/user/aq/velario-1310/reel-src/"
def up(k): return glob.glob(U+k+"*")[0]
OLD={"MONEY":"r5_moneyrain.mp4","AISLE":"Camera_rushing_down_empty_aisle_f57811ca.mp4","BILL":"Model_beside_perfume_billboard_M…_7c589bb9_1080p.mp4",
"CARPET":"Woman_walking_down_red_carpet_54926ffd.mp4","QUEUE":"r3_queue.mp4","ROPE":"r3_rope.mp4","ALC":"Alcohol_pouring_into_glass_cylinder_0e6c35d0.mp4",
"BOTL":"Industrial_perfume_bottling_line…_15b7dcf1.mp4","AUR":"hero/v_aurus.mp4"}
def o(k): return R+OLD[k]
S=[]
def add(t0,t1,path,src_in,sp=1.0,x=0.5,mode=""): S.append([round(t0,3),round(t1,3),path,src_in,sp,x,mode])
b=lambda n: round(n*BT,3)     # beat n
# intro: one shot per beat-ish, sped up
add(0.0, b(2), o("MONEY"), 0.2, 1.3)                         # POV:
add(b(2), pu(1), o("AISLE"), 0.3, 1.5)                       # you just spent
add(pu(1), b(4), up("bf95ab59"), 1.8, 1.2)                   # $1,635 (champagne party)
add(b(4), b(5), o("ROPE"), 0.2, 1.2)                         # on three
add(b(5), b(6), o("QUEUE"), 0.2, 1.3, mode="crop")           # designer perfumes
add(b(6), b(7), up("bf95ab59"), 4.7, 1.2)                    # the crowd
add(b(7), pu(3), up("1ab20f5f"), 2.6, 1.0, 0.62)             # let's check the receipt (receipt slides in)
add(pu(3), pu(4), o("ALC"), 0.3, 1.4)                        # ALCOHOL
add(pu(4), pu(5), o("BILL"), 0.3, 1.2)                       # BILLBOARD
add(pu(5), pu(6), o("CARPET"), 0.3, 1.2)                     # CELEBRITY
add(pu(6), b(14)-0.0, o("BOTL"), 0.4, 1.2)                   # FANCY BOX
add(b(14), pu(10), up("4b8cf032"), 7.6, 0.8)                 # the actual perfume? / smallest line / rip (slow, dark)
H=[("666ea31a",0.5),("b8d37fa6",1.0),("17fce72a",1.5),("0989958e",4.6),("666ea31a",2.2),("27cab23f",5.82),("b197ead0",0.6),
   ("bc578051",1.2),("1ab20f5f",0.6),("0989958e",0.2),("b8d37fa6",2.6),("17fce72a",3.2),("bbbec71e",0.9),("bbbec71e",2.1),
   ("bbbec71e",3.1),("bbbec71e",4.6),("0989958e",3.2),("eb542384",1.0),("04ec6a6c",2.95),("540bd57e",3.9),("27cab23f",6.93),
   ("bc578051",3.0),("b197ead0",3.5),("62377358",0.05),("0989958e",1.8)]
t=pu(10); k=0
while t<pu(16)-0.05 and k<len(H):
    t1=min(round(t+BT/2,3),pu(16)); add(t,t1,up(H[k][0]),H[k][1],1.25,0.5); t=t1; k+=1
if t<pu(16): S[-1][1]=pu(16)
add(pu(16), round(pu(16)+2*BT,3), up("8695b39f"), 0.4, 0.9)    # VELARIO slam
add(round(pu(16)+2*BT,3), END, o("AUR"), 0.3, 0.55, mode="slow")  # end card
json.dump({"S":S,"END":END},open(D+"shots_plan.json","w"))
print(len(S),"shots; hypercuts used",k,"of",len(H)); 
for s in S: print(f"{s[0]:6.2f}-{s[1]:6.2f} {round(s[1]-s[0],2):4.2f} {s[2].split('/')[-1][:26]} in={s[3]} sp={s[4]}")
