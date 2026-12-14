# v8 score: ONE continuous accelerating cue (no hard stops, no strip-backs): D-minor string ostinato from recorded strings
# (VSCO-2 CE, CC0), 76 -> 132 BPM, layers stack like a coaster climb, swell into the reveal line, peak on VELARIO, smooth landing.
import numpy as np, subprocess, json, glob, os, re, sys
from scipy.signal import fftconvolve, butter, sosfilt
SR=48000; LIB="/home/user/sgossner/vsco-2-ce/"; D="/tmp/claude-0/s/698467489436/scratchpad/v8/"
TAKE=sys.argv[1]; OUT=sys.argv[2]; MUSG=float(sys.argv[3]); HITG=float(sys.argv[4]); MUSDUCK=float(sys.argv[5])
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

def grid(t0,t1,b0,b1,shape,ramp):
    ts=[t0]
    while ts[-1]<t1:
        f=min(1,(ts[-1]-t0)/ramp); bpm=b0+(b1-b0)*f**shape; ts.append(ts[-1]+60/bpm)
    return np.array(ts)
G=grid(0.0,60.0,76,132,1.0,24.0)
def snap(earliest,half):
    pts=G if not half else np.sort(np.concatenate([G,(G[:-1]+G[1:])/2]))
    return float(pts[pts>=earliest-0.03][0])
GAP={8:0.22,10:0.50,11:0.25,16:0.42,18:0.50,19:0.28}
P=[]
for i,c in enumerate(ch):
    po=c["pk"]-c["a"]; earliest=(P[-1]["e"]+GAP.get(i,0.09) if P else 0.05)+po
    if i>=18: punch=earliest                       # the question: free time over the landing chord
    else:
        punch=snap(earliest,half=c["pw"]<2)
        if punch-earliest>0.3: punch=snap(earliest,True)
    st=punch-po; P.append({"i":i,"t":round(st,3),"e":round(st+c["b"]-c["a"],3),"punch":round(punch,3),"pw":c["pw"],"txt":c["txt"],"a":c["a"],"b":c["b"]})
END=round(P[-1]["e"]+2.2,3)
for p in P: print(p["i"],p["t"],p["punch"],p["e"],p["pw"],p["txt"][:44])
t1=P[3]["punch"]; t2=P[5]["punch"]; t3=P[9]["punch"]; tl_=P[10]["t"]; tf=P[10]["punch"]; tv=P[16]["punch"]; tso=P[18]["t"]
G=G[G<tso+0.7]; print("END",END,"vel",tv,"bpm@vel",round(60/(G[G<=tv][-1]-G[G<=tv][-2]),1))
N=int(END*SR); MUS=np.zeros((N,2)); HIT=np.zeros((N,2)); VO=np.zeros(N)
def put(buf,tt,x,g=1.0):
    i=int(round(tt*SR))
    if i>=N or i<0: return
    j=min(N,i+len(x)); buf[i:j]+=x[:j-i]*g
PROG=[("Dm",38,[74,69,65,69]),("Bb",34,[74,70,65,70]),("Gm",31,[74,70,67,70]),("A",33,[73,69,64,69])]
def section(g,plan):
    for k in range(len(g)-1):
        t0=g[k]; bl=g[k+1]-g[k]; name,root,arp=PROG[(k//4)%4]; s=plan(k,t0)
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
def plan(k,t):
    if t>=tso+0.6: return None
    if t>=tv-0.05: return {"sub":4,"vln":0.75,"vla":0.55,"vc":0.8,"pad":0.8,"trem":0.4,"oct":12}
    if t>=tf-0.05: return {"sub":4,"vln":0.8,"vla":0.6,"vc":0.8,"pad":0.6,"trem":0.3}
    if t>=tl_-0.05: return {"sub":4,"vln":0.6,"vla":0.45,"vc":0.5,"pad":0.7,"trem":0.55}
    if t>=t3-0.05: return {"sub":4,"vln":0.7,"vla":0.45,"vc":0.6,"pad":0.55,"trem":0.35}
    if t>=t2-0.05: return {"sub":2,"vln":0.6,"vla":0.4,"vc":0.55,"pad":0.55}
    if t>=t1-0.05: return {"sub":2,"vln":0.5,"vla":0.35,"pad":0.55}
    return {"sub":1,"vln":0.45,"pad":0.6}
section(G,plan)
for m,inst,g in [(38,"vc_sus",1.0),(26,"cb_sus",0.9),(62,"vln_sus",0.6),(65,"vln_sus",0.5),(69,"vln_sus",0.5),(74,"vln_sus",0.4)]:
    put(MUS,tv,note(inst,m,P[17]["punch"]-tv+0.4),g)
for m,inst,g in [(38,"vc_sus",0.9),(26,"cb_sus",0.85),(62,"vln_sus",0.45),(65,"vln_sus",0.4),(69,"vln_sus",0.4),(74,"vln_sus",0.3)]:   # landing chord under the question
    y=note(inst,m,END-tso+0.3); a=int(0.6*SR); y[:a]*=np.linspace(0,1,a)[:,None]; fo=int(1.6*SR); y[-fo:]*=np.linspace(1,0,fo)[:,None]**1.5; put(MUS,tso-0.3,y,g)
def stab(tt,root,g):
    put(HIT,tt,note("vc_spic",root+12 if root<36 else root),0.9*g); put(HIT,tt,note("cb_spic",root),0.8*g)
    put(HIT,tt,note("vln_spic",root+36),0.6*g); put(HIT,tt,note("vla_spic",root+24),0.5*g)
for p in P:
    tt=p["punch"]
    if p["i"]==19: put(HIT,tt,perc(TIMP[0]),0.6); put(HIT,tt,note("cb_spic",26),0.6); continue   # soft last word
    if p["pw"]>=2:
        g=1.0 if p["pw"]==2 else 1.35
        put(HIT,tt,perc(TIMP[p["i"]%len(TIMP)]),1.1*g); put(HIT,tt,perc(BD[p["i"]%len(BD)]),0.9*g)
        stab(tt,[38,34,31,33][p["i"]%4] if p["i"]<10 else 38,g)
        if p["pw"]==3: put(HIT,tt,perc("gongHit_fff.wav"),0.75)
    elif p["pw"]==1: put(HIT,tt,perc(TIMP[(p["i"]+3)%len(TIMP)]),0.45)
def roll(path,t0,t1,g):
    y=wav(path)[:int((t1-t0)*SR)].copy(); y*=np.linspace(0.05,1,len(y))[:,None]**1.3; put(HIT,t0,y,g)
cr=perc("susCymb1-cresc-Median_v1.wav"); put(HIT,tf-len(cr)/SR,cr,0.55)                # swell under the reveal line into "find."
roll(PERC+"Timpani/Rolls/Timpani1_Roll_v5_rr1_Sum.wav",tl_,tf,1.2)
cr2=perc("susCymb1-cresc-Long_v1.wav"); put(HIT,tv-len(cr2)/SR,cr2,0.6)               # long swell into VELARIO
roll(PERC+"Snare2-rollSN_v5_rr1_Sum.wav",tv-2.2,tv,0.8)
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
    i=int(p["t"]*SR); j=min(N,i+len(y)); VO[i:j]+=y[:j-i]*(1.6 if p["i"]>=18 else 1.0)   # the question must land
VO=VO+0.22*sosfilt(butter(2,200,fs=SR,output="sos"),VO)
VO=VO+0.35*sosfilt(butter(2,[2200,5500],btype="band",fs=SR,output="sos"),VO)       # v8b: presence lift for intelligibility
_e=np.sqrt(np.convolve(VO**2,np.ones(int(0.05*SR))/int(0.05*SR),"same"))+1e-6        # v8b: gentle leveller, evens out quiet words
_ref=np.percentile(_e[_e>0.01],70); VO=VO*np.clip((_ref/_e)**0.45,0.7,2.2)
env=np.convolve(np.abs(VO),np.ones(int(0.03*SR))/int(0.03*SR),"same")
duck=1/(1+(env/0.012)**1.2*0.8); duck=np.convolve(duck,np.ones(int(0.15*SR))/int(0.15*SR),"same"); duck=np.clip(duck,MUSDUCK,1)
def norm(x): return x/ (np.sqrt(np.mean(x[np.abs(x).sum(1)>1e-4]**2))+1e-9)
tt_=np.arange(N)/SR
dyn=np.interp(tt_,[0,t1,t2,t3,tl_,tf-0.05,tv,P[17]["punch"],tso+0.6,END],[0.65,0.75,0.9,1.05,0.95,1.15,1.4,1.05,0.55,0.5])
hduck=np.clip(duck,0.55,1)        # hits sit under words too
BED=norm(MUS)*MUSG*duck[:,None]*dyn[:,None]+norm(HIT)*HITG*hduck[:,None]*np.interp(tt_,[0,tf,tv,tso,END],[0.9,1.1,1.35,0.9,0.9])[:,None]
sp=env>0.02; print("speech-to-bed ratio dB:",round(20*np.log10(np.sqrt(np.mean(VO[sp]**2))/np.sqrt(np.mean(BED[sp]**2))),1))
mix=BED+VO[:,None]*1.0
raw=OUT+".raw.wav"
subprocess.run(["ffmpeg","-v","error","-y","-f","f64le","-ar",str(SR),"-ac","2","-i","-","-c:a","pcm_s24le",raw],input=mix.tobytes(),check=True)
r=subprocess.run(["ffmpeg","-hide_banner","-i",raw,"-af","loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json","-f","null","-"],capture_output=True,text=True).stderr
j=json.loads(r[r.rindex("{"):r.rindex("}")+1])
ln=f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true,aresample=192000,alimiter=limit=0.81:level=false:attack=1:release=60,aresample=48000"
subprocess.run(["ffmpeg","-v","error","-y","-i",raw,"-af",ln,"-c:a","pcm_s16le",OUT],check=True); os.remove(raw)
# stems for review
json.dump({"P":P,"END":END,"G":G.round(3).tolist(),"tv":tv,"tf":tf,"tso":tso},open(D+"timeline.json","w"))
subprocess.run(["ffmpeg","-v","error","-y","-f","f64le","-ar",str(SR),"-ac","2","-i","-","-c:a","libmp3lame","-b:a","192k",D+"music_only.mp3"],input=(norm(MUS)*0.1+norm(HIT)*0.08).tobytes(),check=True)
print("ok")
