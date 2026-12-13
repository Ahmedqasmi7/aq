# v7 score (v6 + a real crescendo into NEXT?: rising violins, timpani + snare rolls): original D-minor string ostinato played from real recorded strings (VSCO-2 CE, CC0), tempo accelerating,
# VO phrases placed so every punch word lands on a beat, with timpani/bass-drum/string stabs on the punches.
import numpy as np, subprocess, json, glob, os, re, sys
from scipy.signal import fftconvolve, butter, sosfilt
SR=48000; LIB="/home/user/sgossner/vsco-2-ce/"; D="/tmp/claude-0/s/698467489436/scratchpad/v6/"
TAKE=sys.argv[1]; OUT=sys.argv[2]
ch=json.load(open(D+"chunks.json")); rng=np.random.default_rng(7)
PC={"C":0,"C#":1,"D":2,"D#":3,"E":4,"F":5,"F#":6,"G":7,"G#":8,"A":9,"A#":10,"B":11}
_cache={}
def wav(p):
    if p not in _cache:
        raw=subprocess.run(["ffmpeg","-v","error","-i",p,"-ac","2","-ar",str(SR),"-f","f32le","-"],capture_output=True).stdout
        _cache[p]=np.frombuffer(raw,np.float32).reshape(-1,2).astype(np.float64)
    return _cache[p]
def bank(folder, rx):
    out=[]
    for p in glob.glob(LIB+folder+"/*.wav"):
        m=re.search(rx,os.path.basename(p))
        if m: n,o=m.group(1),int(m.group(2)); out.append((12*(o+2)+PC[n],p))   # Yamaha naming: C3 = midi 60
    return out
B={"vln_spic":bank("Strings/Violin Section/Spic",r"_Spic_([A-G]#?)(\d)_v2"),
   "vla_spic":bank("Strings/Viola Section/spic",r"_spic_([A-G]#?)(\d)_v2"),
   "vc_spic":bank("Strings/Cello Section/spic",r"spic_([A-G]#?)(\d)_v2"),
   "vln_sus":bank("Strings/Violin Section/susVib",r"_susVib_([A-G]#?)(\d)_v2"),
   "vc_sus":bank("Strings/Cello Section/susvib",r"susvib_([A-G]#?)(\d)_v3"),
   "cb_sus":bank("Strings/Solo Contrabass/SusNV",r"_SusNV_([A-G]#?)(-?\d)_v3"),
   "vln_trem":bank("Strings/Violin Section/Trem",r"_Trem_([A-G]#?)(\d)_v2"),
   "cb_spic":bank("Strings/Solo Contrabass/Spic",r"_Spic_([A-G]#?)(-?\d)_v")}
for k,v in B.items(): assert v,(k)
def note(inst,midi,dur=None,gain=1.0):
    m,p=min(B[inst],key=lambda x:abs(x[0]-midi)); x=wav(p); r=2**((midi-m)/12)
    L=len(x) if dur is None else min(len(x),int(dur*r*SR)+int(0.25*SR))
    idx=np.arange(0,L-1,r); y=np.stack([np.interp(idx,np.arange(L),x[:L,c]) for c in (0,1)],1)
    if dur is not None:
        n=int(dur*SR); 
        if len(y)>n: f=min(len(y)-n,int(0.35*SR)); y=y[:n+f]; y[n:]*=np.linspace(1,0,f)[:,None]
    return y*gain
PERC=LIB+"Percussion/"
def perc(name,gain=1.0): return wav(PERC+name)*gain
TIMP=sorted(glob.glob(PERC+"Timpani/Timpani*_Hit_v3*_Sum.wav"))+sorted(glob.glob(PERC+"Timpani/Timpani*_Hit_v4*_Sum.wav"))
BD=sorted(glob.glob(PERC+"BDrumNewhit_v6*"))+sorted(glob.glob(PERC+"BDrumNewhit_v7*"))
# ---------- tempo grid + VO placement ----------
def grid(t0,t1,b0,b1,shape,ramp=None):
    ramp=ramp or (t1-t0); ts=[t0]
    while ts[-1]<t1:
        f=min(1,(ts[-1]-t0)/ramp); bpm=b0+(b1-b0)*f**shape; ts.append(ts[-1]+60/bpm)
    return np.array(ts)
G1=grid(0.0,60.0,56,84,1.25,25.0)            # act 1-2 (will be cut at the drop)
place=[]; t=0.0
def snap_after(g,earliest,half=False):
    pts=g if not half else np.sort(np.concatenate([g,(g[:-1]+g[1:])/2]))
    c=pts[pts>=earliest-0.04]; return float(c[0])
drop=None; G2=None
for i,c in enumerate(ch):
    po=(c["sp"]-c["a"])+c["po"]
    if i==0: punch=float(G1[0])+po if False else None
    gap={15:0.95,27:0.55}.get(i,0.10 if i>15 else 0.16)
    earliest=(place[-1]["e"] if place else 0.12)+gap+po
    if i==15:   # the reveal: new tempo starts on "Velario."
        drop=snap_after(G1,earliest); punch=drop
        G2=grid(drop,drop+40.0,92,138,1.1,19.0)
    elif i==27:   # end card: free time after the climax silence
        punch=earliest
    elif i==0:
        punch=0.55
    else:
        g=G1 if i<15 else G2
        punch=snap_after(g,earliest,half=(c["pw"]<2))
        if punch-earliest>0.55: punch=snap_after(g,earliest,half=True)
    st=punch-po; place.append({"i":i,"t":round(st,3),"e":round(st+c["b"]-c["a"],3),"punch":round(punch,3),"pw":c["pw"],"txt":c["txt"],"a":c["a"],"b":c["b"]})
P=place; END=round(P[-1]["e"]+1.6,3)
G1=G1[G1<drop]; climax=P[26]["punch"]; G2=G2[G2<=climax+0.01]
for p in P: print(p["i"],p["t"],p["punch"],p["e"],p["pw"],p["txt"][:40])
print("drop",drop,"climax",climax,"END",END, "bpm@drop-",round(60/(G1[-1]-G1[-2]),1),"bpm@climax",round(60/(G2[-1]-G2[-2]),1))
N=int(END*SR); MUS=np.zeros((N,2)); HIT=np.zeros((N,2)); VO=np.zeros(N)
def put(buf,tt,x,g=1.0):
    i=int(round(tt*SR)); 
    if i>=N: return
    j=min(N,i+len(x)); buf[i:j]+=x[:j-i]*g
# ---------- harmony ----------
PROG=[("Dm",38,[74,69,65,69]),("Bb",34,[74,70,65,70]),("Gm",31,[74,70,67,70]),("A",33,[73,69,64,69])]
def chord_at(bar): return PROG[(bar//1)%4]
def section(g, start_bar_offset, plan):
    """plan(beat_index, t) -> dict of layer settings"""
    for k in range(len(g)-1):
        t0=g[k]; bl=g[k+1]-g[k]; bar=(k//4)+start_bar_offset; name,root,arp=chord_at(bar); s=plan(k,t0)
        if s is None: continue
        sub=s.get("sub",1)
        for j in range(sub):
            tt=t0+j*bl/sub; idx=(k*sub+j)%4 if sub>1 else (k%4)
            if s.get("vln",0): put(MUS,tt,note("vln_spic",arp[idx%4]+s.get("oct",0)),s["vln"]*(1.0 if j==0 else 0.8))
            if s.get("vla",0) and (sub<4 or j%2==0): put(MUS,tt,note("vla_spic",arp[(idx+2)%4]-12),s["vla"])
        if s.get("vc",0):
            for j in range(min(sub,2)): put(MUS,t0+j*bl/min(sub,2),note("vc_spic",root+12 if root<36 else root),s["vc"])
        if k%4==0 and s.get("pad",0):
            d=bl*4+0.2; put(MUS,t0,note("vc_sus",root+12 if root<36 else root,d),s["pad"]); put(MUS,t0,note("cb_sus",root,d),s["pad"]*0.8)
        if k%4==0 and s.get("trem",0): put(MUS,t0,note("vln_trem",arp[0],bl*4+0.2),s["trem"])
# act 1-2: slow quarter ostinato -> 8ths -> 16ths, layers enter
t_alc=P[5]["punch"]; t_bill=P[7]["punch"]; t_want=P[11]["punch"]
def plan1(k,t):
    if t>=P[14]["e"]+0.05: return None                      # silence before the reveal
    s={"pad":0.55,"vln":0.30+0.25*min(1,t/t_bill),"sub":1}
    if t>=t_alc-0.05: s.update(sub=2,vla=0.35)
    if t>=t_bill-0.05: s.update(vc=0.55,vln=0.6)
    if t>=t_want-0.05: s.update(sub=4,trem=0.35,vln=0.7)
    return s
section(G1,0,plan1)
# drop -> climax: tutti, 16ths, accelerating
t_now=P[24]["t"]
def plan2(k,t):
    if t>=climax-0.02: return None
    if t>=P[26]["t"]-0.05: return {"sub":4,"vln":0.9,"vla":0.7,"vc":0.9,"pad":0.7,"trem":0.7,"oct":12}   # last climb, an octave up
    if t>=P[25]["t"]-0.05: return {"sub":4,"vln":0.75,"vla":0.55,"vc":0.7,"pad":0.5,"trem":0.6}      # "So..." the build restarts
    if t>=t_now-0.05: return {"sub":4,"vln":0.55,"trem":0.45,"pad":0.35}     # strip back: only the ticking strings + tremolo
    if k<4: return {"pad":1.0,"vln":0.0,"sub":1}           # one bar of held chord after the reveal hit
    return {"sub":4 if k>=12 else 2,"vln":0.75,"vla":0.55,"vc":0.75,"pad":0.6,"trem":0.25 if k>=12 else 0}
section(G2,0,plan2)
# reveal chord + end card chord
for m,inst,g in [(38,"vc_sus",1.0),(26,"cb_sus",0.9),(62,"vln_sus",0.6),(65,"vln_sus",0.5),(69,"vln_sus",0.5)]:
    put(MUS,drop,note(inst,m,(G2[4]-drop)+0.3),g)
Fe=P[27]["punch"]-0.05
for m,inst,g in [(38,"vc_sus",0.9),(26,"cb_sus",0.8),(62,"vln_sus",0.45),(65,"vln_sus",0.4),(69,"vln_sus",0.4),(74,"vln_sus",0.3)]:
    y=note(inst,m,END-Fe); fo=int(1.5*SR); y[-fo:]*=np.linspace(1,0,fo)[:,None]**1.5; put(MUS,Fe,y,g)
# ---------- punches ----------
def stab(tt,root,g):
    put(HIT,tt,note("vc_spic",root+12 if root<36 else root),0.9*g); put(HIT,tt,note("cb_spic",root),0.8*g)
    put(HIT,tt,note("vln_spic",root+36),0.6*g); put(HIT,tt,note("vla_spic",root+24),0.5*g)
for p in P:
    tt=p["punch"]
    if p["pw"]>=2 and p["i"] not in (27,28):
        g=1.0 if p["pw"]==2 else 1.35
        put(HIT,tt,perc(TIMP[p["i"]%len(TIMP)]),1.1*g); put(HIT,tt,perc(BD[p["i"]%len(BD)]),0.9*g)
        root=38 if p["i"]>=15 else [38,34,31,33][p["i"]%4]
        stab(tt,root,g)
        if p["pw"]==3: put(HIT,tt,perc("gongHit_fff.wav"),0.7)
    elif p["pw"]==1: put(HIT,tt,perc(TIMP[(p["i"]+3)%len(TIMP)]),0.45)
put(HIT,drop,perc("gongHit_fff.wav"),0.9); put(HIT,Fe,perc("gongHit_mf.wav"),0.8); put(HIT,Fe,perc(BD[0]),1.0)
# cymbal swells into the silence before the reveal and into the climax
cr=perc("susCymb1-cresc-Median_v1.wav"); put(HIT,P[14]["e"]-len(cr)/SR+0.05,cr,0.55)
cr2=perc("susCymb1-cresc-Long_v1.wav"); put(HIT,climax-len(cr2)/SR,cr2,0.65)
# rolls: timpani + snare crescendo from "So..." into the NEXT? hit
def roll(path,t0,t1,g):
    y=wav(path)[:int((t1-t0)*SR)].copy(); y*=np.linspace(0.05,1,len(y))[:,None]**1.3; put(HIT,t0,y,g)
r0=P[25]["t"]-0.1
roll(PERC+"Timpani/Rolls/Timpani1_Roll_v5_rr1_Sum.wav",r0,climax,1.7)
roll(PERC+"Snare2-rollSN_v5_rr1_Sum.wav",r0+0.4,climax,1.0)
# hard silence after the climax hit until the end card (ring-out only)
c0=int((climax+0.55)*SR); c1=int(Fe*SR)
MUS[int((climax-0.02)*SR):c1]=0
# ---------- room ----------
def reverb(x,dec=2.4,wet=0.28):
    L=int(dec*SR); tt=np.arange(L)/SR; ir=rng.standard_normal((L,2))*np.exp(-tt*6.9/dec)[:,None]
    ir=sosfilt(butter(1,5500,fs=SR,output="sos"),ir,axis=0); ir/=np.sqrt(np.sum(ir**2,0))
    w=np.stack([fftconvolve(x[:,c],ir[:,c])[:len(x)] for c in (0,1)],1); return x*(1-wet)+w*wet*2.2
MUS=reverb(MUS); HIT=reverb(HIT,2.8,0.22)
# ---------- VO ----------
A=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",TAKE,"-ac","1","-ar",str(SR),"-f","f32le","-"],capture_output=True).stdout,np.float32).astype(np.float64)
for p in P:
    y=A[int(p["a"]*SR):int(p["b"]*SR)].copy(); f=int(0.012*SR); y[:f]*=np.linspace(0,1,f); y[-f:]*=np.linspace(1,0,f)
    i=int(p["t"]*SR); j=min(N,i+len(y)); VO[i:j]+=y[:j-i]
VO=VO+0.22*sosfilt(butter(2,200,fs=SR,output="sos"),VO)
env=np.convolve(np.abs(VO),np.ones(int(0.03*SR))/int(0.03*SR),"same")
duck=1/(1+(env/0.012)**1.2*0.8); duck=np.convolve(duck,np.ones(int(0.15*SR))/int(0.15*SR),"same"); duck=np.clip(duck,0.45,1)
def norm(x): return x/ (np.sqrt(np.mean(x[np.abs(x).sum(1)>1e-4]**2))+1e-9)
tt_=np.arange(N)/SR
dyn=np.interp(tt_,[0,P[5]['punch'],P[7]['punch'],P[14]['e'],drop,drop+3,P[24]['t'],P[25]['t'],climax,Fe,END],[0.5,0.62,0.85,1.05,1.25,1.05,0.8,1.15,1.6,1.0,0.9])
mix=norm(MUS)*0.085*duck[:,None]*dyn[:,None]+norm(HIT)*0.07*np.interp(tt_,[0,drop-0.1,drop,P[25]['t'],climax,END],[0.8,0.9,1.15,1.1,1.4,1.1])[:,None]+VO[:,None]*1.0
raw=OUT+".raw.wav"
subprocess.run(["ffmpeg","-v","error","-y","-f","f64le","-ar",str(SR),"-ac","2","-i","-","-c:a","pcm_s24le",raw],input=mix.tobytes(),check=True)
r=subprocess.run(["ffmpeg","-hide_banner","-i",raw,"-af","loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json","-f","null","-"],capture_output=True,text=True).stderr
j=json.loads(r[r.rindex("{"):r.rindex("}")+1])
ln=f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true,aresample=192000,alimiter=limit=0.81:level=false:attack=1:release=60,aresample=48000"
subprocess.run(["ffmpeg","-v","error","-y","-i",raw,"-af",ln,"-c:a","pcm_s16le",OUT],check=True); os.remove(raw)
# stems for review
json.dump({"P":P,"drop":drop,"climax":climax,"Fe":Fe,"END":END,"G1":G1.round(3).tolist(),"G2":G2.round(3).tolist()},open(D+"timeline.json","w"))
subprocess.run(["ffmpeg","-v","error","-y","-f","f64le","-ar",str(SR),"-ac","2","-i","-","-c:a","libmp3lame","-b:a","192k",D+"music_only.mp3"],input=(norm(MUS)*0.1+norm(HIT)*0.08).tobytes(),check=True)
print("ok")
