# v5 plan: accelerating music map (variable-rate Prime Asset), beat grid, and the shot list.
# Pacing law: every section cuts on a finer beat subdivision than the one before.
import json, numpy as np
D="/tmp/claude-0/s/698467489436/scratchpad/v5/"
vo=json.load(open(D+"vo.json"))
w=lambda i: vo[i]["t"]+0.06          # first word onset of chunk i
Fd=round(w(14),3); Fd2=round(w(22),3); Fq=round(vo[28]["t"]-0.02,3); Fc=round(vo[29]["e"],3); Fe=round(vo[30]["t"]-0.04,3)
END=round(vo[33]["e"]+0.85,3); DROP=41.02; BEAT=0.65
dt=1/1000; F=np.arange(0,Fq+dt,dt)
def rate(f):
    if f<Fd: return 0.80+0.20*(f/Fd)**1.5
    if f<Fd2: return 1.00+0.10*(f-Fd)/(Fd2-Fd)
    return 1.10+0.10*(f-Fd2)/(Fq-Fd2)
R=np.array([rate(f) for f in F])
pos=np.zeros_like(F)
pre=F<Fd; cum=np.cumsum(R*dt)
iFd=int(round(Fd/dt)); iFd2=int(round(Fd2/dt))
pos[:iFd]=DROP-(cum[iFd]-cum[:iFd])
pos[iFd:iFd2]=DROP+(cum[iFd:iFd2]-cum[iFd])
pos[iFd2:]=DROP+(cum[iFd2:]-cum[iFd2])
def beats(sub):
    g=[]
    k=np.round((pos-DROP)/(BEAT*sub)); ch=np.nonzero(np.diff(k))[0]
    g=[round(F[i+1],3) for i in ch]
    return sorted(set([0.0,Fd,Fd2]+g))
def snap(t,grid): return min(grid,key=lambda g:abs(g-t))
print("Fd",Fd,"Fd2",Fd2,"Fq",Fq,"Fc",Fc,"Fe",Fe,"END",END,"src start",round(pos[0],2),"src@Fd2-",round(pos[iFd2-1],2),"src@Fq",round(pos[-1],2))
# Sections: (subdivision in beats, [(clip, src_start, start_time, mode)], end_time). mode applies to every cut of the run.
S=[
 (3,   [("MONEY",0.2,0.0,("slow",.45)),("AISLE",0.3,w(0)+1.75,("slow",.6))], vo[1]["t"]-0.1),
 (2,   [("ALC",0.25,vo[1]["t"]-0.1,1.0)], vo[3]["t"]-0.05),
 (1,   [("BILL",0.2,vo[3]["t"]-0.05,1.0),("CARPET",0.2,vo[5]["t"]-0.05,1.0),("ROPE",0.2,vo[7]["t"]-0.05,1.0),("BOTL",0.3,vo[9]["t"]-0.05,1.1)], vo[11]["t"]-0.05),
 (.5,  [("QUEUE",0.1,vo[11]["t"]-0.05,1.0),("DISS",0.2,vo[12]["t"]-0.03,0.9),("CROWN",0.0,vo[13]["t"]-0.03,("slow",.5))], Fd),
 (.5,  [("AUR",0.4,Fd,("slow",.6)),("NOM",0.2,vo[15]["t"]-0.03,0.7),("CRIMP",0.1,w(15)+2.0,1.0),("POUR",0.3,vo[16]["t"]-0.03,1.0),
        ("SINK",0.2,vo[17]["t"]-0.03,1.0),("WRIST",0.1,vo[18]["t"]-0.03,1.0),("FLAG",0.2,vo[19]["t"]-0.03,1.0),("BRASS",0.2,vo[20]["t"]-0.03,1.0)], Fd2),
 (1/3, [("AZU",0.1,Fd2,0.62),("IMA",0.1,vo[24]["t"]-0.03,0.62)], vo[28]["t"]-0.02),
 (.25, [("BURN",0.15,vo[28]["t"]-0.02,1.0)], Fe),
 (None,[("ROU",0.0,Fe,0.54)], END),
]
# freezes: (clip, from_time) — hold the frame to the end of that run
FRZ={"ALC":w(2)+0.05,"BILL":w(4),"CARPET":w(6),"ROPE":w(8),"BOTL":w(10),"CROWN":vo[13]["e"]-0.05,"BURN":vo[29]["e"]-0.62}
REV={"IMA":vo[26]["t"]-0.03}         # "Don't love it? Send it back." plays the hero shot backwards
RUNS=[]; marks={"Fd":Fd,"Fd2":Fd2,"Fq":Fq,"Fc":Fc,"Fe":Fe,"END":END}
for si,(sub,clips,send) in enumerate(S):
    grid=beats(sub) if sub else [Fe,END]
    bgrid=beats(sub/2) if (sub and sub>=1) else grid
    if si==6:   # climax: tick grid accelerates 0.29s -> 2 frames, then freeze on "for?"
        g=[Fq]; iv=0.17
        while g[-1]<Fc-0.62: g.append(round(g[-1]+max(iv,0.067),3)); iv*=0.86
        grid=bgrid=g
    clen=(sub or 9)*BEAT/1.05; mind=max(0.12,0.45*clen)
    starts=[c[2] for c in clips]
    for ci,(clip,s0,st,mode) in enumerate(clips):
        a=round(snap(st,bgrid),3) if ci>0 else round(st,3)
        b=round(send,3) if ci==len(clips)-1 else round(snap(clips[ci+1][2],bgrid),3)
        cuts=[g for g in grid if a+mind<g<b-mind] if si!=6 else [g for g in grid if a+0.05<g<b-0.05]
        pts=[a]+cuts+[b]; rows=[]
        fz=FRZ.get(clip); rv=REV.get(clip)
        for x,y in zip(pts[:-1],pts[1:]):
            if fz and y>fz+0.02:
                if x<fz-0.06: rows.append((x,round(fz,3),mode))
                rows.append((max(x,round(fz,3)),round(b,3),"freeze")); break
            if rv and y>rv+0.02:
                if x<rv-0.06: rows.append((x,round(rv,3),mode))
                rows.append((max(x,round(rv,3)),round(b,3),["rev",0.7])); break
            rows.append((x,y,mode))
        RUNS.append([clip,s0,[[round(r[0],3),round(r[1],3),list(r[2]) if isinstance(r[2],tuple) else r[2]] for r in rows]])
# merge freeze-free consecutive rows into one if the run is 'slow' longer than budget -> left to conform
json.dump({"RUNS":RUNS,"END":END,"marks":marks,"F":F[::10].round(3).tolist(),"pos":pos[::10].round(4).tolist(),
           "beats1":beats(1)},open(D+"plan.json","w"))
for c,s0,rows in RUNS: print(c, len(rows), rows[0][0], rows[-1][1], [float(round(r[1]-r[0],2)) for r in rows][:14])
