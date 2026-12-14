# v9 "THE RECEIPT": 100 BPM dark luxury trap (synth 808 + hats, recorded VSCO-2 CE snares/strings, CC0),
# VO words snapped to the beat, ElevenLabs SFX (shutter, ka-ching, printer, rip, riser, stamp, impact, whoosh) on their words.
import numpy as np, subprocess, json, glob, os, re, sys
from scipy.signal import fftconvolve, butter, sosfilt
SR=48000; LIB="/home/user/sgossner/vsco-2-ce/"; D="/tmp/claude-0/s/698467489436/scratchpad/v9/"; FX="/home/user/aq/velario-1310/reel-src/sfx9/"
TAKE=sys.argv[1]; OUT=sys.argv[2]; K=1.12; rng=np.random.default_rng(9)
_c={}
def wav(p):
    if p not in _c:
        raw=subprocess.run(["ffmpeg","-v","error","-i",p,"-ac","2","-ar",str(SR),"-f","f32le","-"],capture_output=True).stdout
        _c[p]=np.frombuffer(raw,np.float32).reshape(-1,2).astype(np.float64)
    return _c[p]
PC={"C":0,"C#":1,"D":2,"D#":3,"E":4,"F":5,"F#":6,"G":7,"G#":8,"A":9,"A#":10,"B":11}
def bank(folder,rx):
    out=[]
    for p in glob.glob(LIB+folder+"/*.wav"):
        m=re.search(rx,os.path.basename(p))
        if m: out.append((12*(int(m.group(2))+2)+PC[m.group(1)],p))
    return out
SPIC=bank("Strings/Violin Section/Spic",r"_Spic_([A-G]#?)(\d)_v2"); VCS=bank("Strings/Cello Section/spic",r"spic_([A-G]#?)(\d)_v2")
def note(b,midi,g=1.0):
    m,p=min(b,key=lambda x:abs(x[0]-midi)); x=wav(p); r=2**((midi-m)/12); idx=np.arange(0,len(x)-1,r)
    return np.stack([np.interp(idx,np.arange(len(x)),x[:,c]) for c in (0,1)],1)*g
SN=sorted(glob.glob(LIB+"Percussion/Snare2-HitSN_v3*"))
# ---- VO chunks (take A, original seconds): a, b, punch, weight, text
C=[(0.00,0.71,0.12,2,"POV:"),(0.99,4.40,1.77,2,"you just spent sixteen thirty-five on three designer perfumes."),
(4.63,5.47,5.25,1,"Let's check the receipt."),(5.88,6.40,5.93,2,"Alcohol."),(6.65,7.23,6.73,2,"Billboard."),
(7.39,8.06,7.53,2,"Celebrity."),(8.27,9.25,8.41,2,"Fancy box."),(9.49,10.53,10.17,1,"And the actual perfume?"),
(10.72,12.10,11.33,2,"The smallest line."),(12.46,13.31,12.97,3,"Now check ours."),(13.61,15.14,13.77,2,"Thirty-five percent perfume oil."),
(15.43,16.48,15.45,2,"Extrait de Parfum."),(16.79,17.92,16.81,2,"Ten-plus hours."),(18.16,19.80,18.38,1,"Inspired by the scents you love."),
(20.08,20.59,20.09,2,"Any three."),(20.87,21.66,21.13,3,"One twenty-nine."),(22.02,22.70,22.09,3,"Velario."),
(23.12,24.96,23.41,1,"The receipt they don't want you to see.")]
BPM=100; BT=60/BPM; G=np.arange(0,40,BT); H=np.arange(0,40,BT/2)
GAP={9:0.25,10:0.12,16:0.2,17:0.1}
P=[]
for i,(a,b,pk,pw,txt) in enumerate(C):
    a/=K; b/=K; pk/=K; po=pk-a
    earliest=(P[-1]["e"]+GAP.get(i,0.04) if P else 0.0)+po
    grid=G if pw>=2 else H
    punch=float(grid[grid>=earliest-0.02][0])
    if punch-earliest>0.26: punch=float(H[H>=earliest-0.02][0])
    st=punch-po; P.append({"i":i,"t":round(st,3),"e":round(st+b-a,3),"punch":round(punch,3),"pw":pw,"txt":txt,"a":round(a,4),"b":round(b,4)})
for p in P: print(p["i"],p["t"],p["punch"],p["e"],p["txt"][:40])
END=round(P[-1]["e"]+1.9,3); N=int(END*SR)
B=np.zeros((N,2)); FXB=np.zeros((N,2)); VO=np.zeros(N)
def put(buf,t,x,g=1.0):
    i=int(round(t*SR))
    if i<0: x=x[-i:]; i=0
    if i>=N: return
    j=min(N,i+len(x)); buf[i:j]+=x[:j-i]*g
tt=lambda n: np.arange(n)/SR
def kick808(f0=52,dur=0.55,g=1.0):
    t=tt(int(dur*SR)); f=f0+120*np.exp(-t*38); ph=2*np.pi*np.cumsum(f)/SR
    y=np.tanh(2.2*np.sin(ph))*np.exp(-t*5.0); y[:200]+=np.linspace(0.6,0,200); return np.stack([y,y],1)*g
def sub808(f,dur,g=1.0):
    t=tt(int(dur*SR)); y=np.tanh(1.8*np.sin(2*np.pi*f*t))*np.minimum(1,t/0.005)*np.exp(-t*1.6)
    fo=int(0.03*SR); y[-fo:]*=np.linspace(1,0,fo); return np.stack([y,y],1)*g
def hat(g=1.0,open_=False):
    n=int((0.18 if open_ else 0.045)*SR); y=rng.standard_normal(n); y=sosfilt(butter(4,7500,"hp",fs=SR,output="sos"),y)*np.exp(-tt(n)*(18 if open_ else 90))
    return np.stack([y*0.9,y],1)*g
def clap(g=1.0): return wav(SN[0])*g
t_alc=P[3]["punch"]; t_q=P[7]["t"]; t_ours=P[9]["punch"]; t_oil=P[10]["punch"]; t_vel=P[16]["punch"]
ROOTS=[38,38,34,33]   # D D Bb A (one bar each)
def bar_root(k): return ROOTS[(k//4)%4]
for k,t0 in enumerate(G):
    if t0>=END-1.2: break
    beat=k%4; bar=k//4
    sec="intro" if t0<t_alc-0.02 else ("drop1" if t0<t_q-0.05 else ("break" if t0<t_oil-0.02 else ("drop2" if t0<t_vel-0.02 else "out")))
    if sec=="out": continue
    hg={"intro":0.5,"drop1":0.75,"break":0.55,"drop2":0.85}[sec]
    sub=4 if sec in("drop1","drop2") else 2
    for j in range(sub): put(B,t0+j*BT/sub,hat(hg*(1 if j%2==0 else 0.6)))
    if sec=="break": continue
    root=bar_root(k)
    if sec!="intro" or beat in (0,):
        if beat==0 or (beat==2 and sec!="intro"): put(B,t0,kick808(g=1.0))
        if beat==1 and sec!="intro": put(B,t0+BT/2,kick808(g=0.8))
    if beat in (1,3) and sec!="intro": put(B,t0,clap(1.0))
    if beat==0: put(B,t0,sub808(440*2**((root-12-69)/12),BT*(2.8 if sec!="intro" else 3.6),0.7))
    if sec in ("drop1","drop2"):     # luxury string stabs, 8ths, D minor
        arp=[74,77,81,77] if root==38 else ([74,77,82,77] if root==34 else [73,76,81,76])
        for j in range(2): put(B,t0+j*BT/2,note(SPIC,arp[(beat*2+j)%4]+(12 if sec=="drop2" else 0),0.35))
        if beat==0: put(B,t0,note(VCS,root+12,0.6))
# hat roll into the drops
for tr,n in [(t_alc,8),(t_oil,12)]:
    for j in range(n): put(B,tr-BT+j*BT/n,hat(0.35+0.05*j))
def fx(name,t,g=1.0): put(FXB,t,wav(FX+name+".mp3"),g)
fx("shutter",P[0]["punch"]-0.02,1.0); fx("impact",P[0]["punch"],0.8)
fx("kaching",P[1]["t"]+(2.25/K-P[1]["a"]),0.9)                       # on "thirty-five"
fx("printer",P[2]["punch"],0.9)
for i in (3,4,5,6): fx("printer",P[i]["punch"]-0.03,0.8); fx("whoosh",P[i]["punch"]-0.12,0.5)
fx("impact",P[8]["punch"],0.6)                                          # "smallest"
r=wav(FX+"riser.mp3"); put(FXB,t_oil-len(r)/SR,r,0.9)
fx("rip",t_ours-0.15,1.1)
fx("impact",t_oil,1.0)
for i in (11,12,14): fx("whoosh",P[i]["punch"]-0.12,0.55)
fx("stamp",P[15]["punch"],1.2); fx("kaching",P[15]["punch"]+0.05,0.8)
fx("impact",t_vel,1.2); put(FXB,t_vel,wav(LIB+"Percussion/gongHit_mf.wav"),0.5)
# end: low D ring
for m,g in [(38,0.7),(50,0.5)]: put(B,t_vel,note(VCS,m,g)*1.0)
# VO
A=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",TAKE,"-ac","1","-ar",str(SR),"-f","f32le","-"],capture_output=True).stdout,np.float32).astype(np.float64)
for p in P:
    y=A[int(p["a"]*SR):int(p["b"]*SR)].copy(); f=int(0.01*SR); y[:f]*=np.linspace(0,1,f); y[-f:]*=np.linspace(1,0,f); put(VO,p["t"],y)
VO=VO+0.2*sosfilt(butter(2,200,fs=SR,output="sos"),VO)+0.35*sosfilt(butter(2,[2200,5500],btype="band",fs=SR,output="sos"),VO)
e=np.sqrt(np.convolve(VO**2,np.ones(int(0.05*SR))/int(0.05*SR),"same"))+1e-6; ref=np.percentile(e[e>0.01],70); VO=VO*np.clip((ref/e)**0.45,0.7,2.2)
env=np.convolve(np.abs(VO),np.ones(int(0.03*SR))/int(0.03*SR),"same")
duck=1/(1+(env/0.012)**1.2*0.8); duck=np.convolve(duck,np.ones(int(0.12*SR))/int(0.12*SR),"same"); duck=np.clip(duck,0.32,1)
def norm(x): return x/(np.sqrt(np.mean(x[np.abs(x).sum(1)>1e-4]**2))+1e-9)
BED=norm(B)*0.041*duck[:,None]+norm(FXB)*0.045*np.clip(duck,0.6,1)[:,None]
sp=env>0.02; print("speech-to-bed dB:",round(20*np.log10(np.sqrt(np.mean(VO[sp]**2))/np.sqrt(np.mean(BED[sp]**2))),1))
mix=BED+VO[:,None]
raw=OUT+".raw.wav"
subprocess.run(["ffmpeg","-v","error","-y","-f","f64le","-ar",str(SR),"-ac","2","-i","-","-c:a","pcm_s24le",raw],input=mix.tobytes(),check=True)
r=subprocess.run(["ffmpeg","-hide_banner","-i",raw,"-af","loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json","-f","null","-"],capture_output=True,text=True).stderr
j=json.loads(r[r.rindex("{"):r.rindex("}")+1])
ln=f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true,aresample=192000,alimiter=limit=0.81:level=false:attack=1:release=60,aresample=48000"
subprocess.run(["ffmpeg","-v","error","-y","-i",raw,"-af",ln,"-c:a","pcm_s16le",OUT],check=True); os.remove(raw)
json.dump({"P":P,"END":END,"G":G[G<END].round(3).tolist(),"BT":BT},open(D+"timeline.json","w")); print("END",END,"ok")
