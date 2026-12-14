# v5 accelerating score + VO. Music: The Prime Asset played through a rising rate curve (0.80x -> 1.20x, pitch rises with it:
# slow and dark at the hook, tighter and higher every section). Two drops (Velario reveal, "Inspired by"), clock ticks that
# speed up with the tempo, a tick-only climax on "So... what are you really paying for?", silence, then the end-card hit.
import numpy as np, subprocess, sys, json
from scipy.signal import butter, sosfilt
SR=48000
plan_p, vo_p, song, takeA, pick, out = sys.argv[1:7]
P=json.load(open(plan_p)); VOJ=json.load(open(vo_p)); mk=P["marks"]; END=P["END"]
Fd,Fd2,Fq,Fc,Fe=mk["Fd"],mk["Fd2"],mk["Fq"],mk["Fc"],mk["Fe"]
def load(f, ch=2):
    raw=subprocess.run(["ffmpeg","-v","error","-i",f,"-ac",str(ch),"-ar",str(SR),"-f","f32le","-"],capture_output=True).stdout
    return np.frombuffer(raw,np.float32).reshape(-1,ch).astype(np.float64)
S=load(song); A=load(takeA,1)[:,0]; PK=load(pick,1)[:,0]
N=int(END*SR); M=np.zeros((N,2)); VO=np.zeros(N); FX=np.zeros(N); rng=np.random.default_rng(5)
t=np.arange(N)/SR
# 1) variable-rate music up to Fq
Fg=np.array(P["F"]); Pg=np.array(P["pos"]); nq=int(Fq*SR)
sp=np.interp(t[:nq],Fg,Pg)*SR
for c in (0,1): M[:nq,c]=np.interp(sp,np.arange(len(S)),S[:,c])
# gain curve: hook quiet, builds
g=np.interp(t,[0,4,Fd-0.5,Fd,Fd2,Fq],[0.55,0.62,0.85,1.0,1.0,1.05]); M*=g[:,None]
def lp(x,f): return sosfilt(butter(2,f,fs=SR,output="sos"),x,axis=0)
# hook: low-passed, opening up across the first section (dark, intimate)
h=int(7.5*SR); hp=lp(M[:h],600); mixw=np.clip(t[:h]/7.5,0,1)[:,None]**1.5
M[:h]=hp*(1-mixw)+M[:h]*mixw
def tapestop(i0,dur):
    L=int(dur*SR); seg=M[i0:i0+L].copy(); r=np.linspace(1,0,L)**1.3; idx=np.cumsum(r)
    out_=np.stack([np.interp(idx,np.arange(L),seg[:,c]) for c in (0,1)],1)*np.linspace(1,0.15,L)[:,None]
    M[i0:i0+L]=out_
# silence slam before the reveal drop, and the cut to ticks at "So..."
s1=VOJ[13]["e"]+0.06; tapestop(int(s1*SR),0.30); M[int((s1+0.30)*SR):int(Fd*SR)]=0
tapestop(int((Fq-0.25)*SR),0.25); M[int(Fq*SR):]=0
# end card: resolve on the song's final phrase
tail=S[int(51.42*SR):int((51.42+END-Fe)*SR)].copy(); L=len(tail); fo=int(1.2*SR); tail[-fo:]*=np.linspace(1,0,fo)[:,None]**2
i=int(Fe*SR); M[i:i+L]+=tail[:N-i]*0.95
# 2) VO
def chunk(x,a,b):
    y=x[int(a*SR):int(b*SR)].copy(); f=int(0.012*SR); y[:f]*=np.linspace(0,1,f); y[-f:]*=np.linspace(1,0,f); return y
rmsA=np.sqrt(np.mean(A[int(0.3*SR):int(22*SR)]**2)); rmsP=np.sqrt(np.mean(PK[int(5*SR):int(9*SR)]**2))
for c in VOJ:
    y=chunk(A if c["src"]=="A" else PK*(rmsA/rmsP)*1.05, c["a"], c["b"])
    i=int(c["t"]*SR); j=min(N,i+len(y)); VO[i:j]+=y[:j-i]
VO=VO+0.25*sosfilt(butter(2,220,fs=SR,output="sos"),VO)
env=np.abs(VO); w=int(0.03*SR); env=np.convolve(env,np.ones(w)/w,"same")
duck=1/(1+(env/0.01)**1.2*0.9); duck=np.convolve(duck,np.ones(int(0.12*SR))/int(0.12*SR),"same")
M*=(0.52*np.clip(duck,0.36,1.0))[:,None]
# 3) FX
def put(tt,x,gn):
    i=int(tt*SR); j=min(N,i+len(x));
    if i<N: FX[i:j]+=gn*x[:j-i]
def tick(hi=True):
    L=int(0.05*SR); tt=np.arange(L)/SR
    n=sosfilt(butter(2,[2500,7000] if hi else [900,2500],btype="band",fs=SR,output="sos"),rng.standard_normal(L))
    tone=np.sin(2*np.pi*(1900 if hi else 1250)*tt)
    return (n*0.6+tone*0.5)*np.exp(-tt*140)
def sub(d=1.5):
    tt=np.arange(int(d*SR))/SR; f=50*np.exp(-tt*1.1)+30; return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-tt*2.2)
def whoosh(d=0.45):
    L=int(d*SR); tt=np.arange(L)/SR; n=rng.standard_normal(L); out_=np.zeros(L); seg=L//12
    for k in range(12):
        s=k*seg; e=L if k==11 else s+seg; f=300*2**(k*0.45); out_[s:e]=sosfilt(butter(2,[f,min(f*3,20000)],btype="band",fs=SR,output="sos"),n[s:e])
    return out_*np.sin(np.pi*tt/d)**2
def riser(d):
    L=int(d*SR); tt=np.arange(L)/SR; tone=np.sin(2*np.pi*np.cumsum(60*2**(tt/d*2.0))/SR)
    n=sosfilt(butter(2,[500,4000],btype="band",fs=SR,output="sos"),rng.standard_normal(L))*0.35
    return (tone*0.5+n)*(tt/d)**2.2
def click():
    L=int(0.04*SR); tt=np.arange(L)/SR
    return sosfilt(butter(2,[1500,6000],btype="band",fs=SR,output="sos"),rng.standard_normal(L))*np.exp(-tt*120)
# clock ticks on every beat from the top to the reveal: the clock speeds up with the music
b1=[b for b in P["beats1"] if b<s1]
for k,b in enumerate(b1): put(b,tick(k%2==0),0.05+0.07*b/s1)
# climax: one tick per cut, getting faster, under a riser, then dead silence on the freeze
burn=[r for r in P["RUNS"] if r[0]=="BURN"][0][2]
for r in burn:
    if r[2]!="freeze": put(r[0],tick(True),0.16)
fz=[r for r in burn if r[2]=="freeze"][0][0]
put(Fq,riser(fz-Fq),0.12); put(fz,click(),0.4)
for tt_,gn in [(Fd,0.42),(Fd2,0.32),(Fe,0.40)]: put(tt_,sub(),gn)
put(Fd-0.9,riser(0.9),0.08)
for tt_ in [7.56,15.905,Fd2]: put(tt_-0.22,whoosh(),0.10)
put(Fd-0.25,whoosh(0.5),0.12)
for c,s0,rows in P["RUNS"]:
    for r in rows:
        if r[2]=="freeze" and c!="BURN": put(r[0],click(),0.28)
mix=M+VO[:,None]+FX[:,None]
raw=out+".raw.wav"
subprocess.run(["ffmpeg","-v","error","-y","-f","f64le","-ar",str(SR),"-ac","2","-i","-","-c:a","pcm_s24le",raw],input=mix.tobytes(),check=True)
r=subprocess.run(["ffmpeg","-hide_banner","-i",raw,"-af","loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json","-f","null","-"],capture_output=True,text=True).stderr
j=json.loads(r[r.rindex("{"):r.rindex("}")+1])
ln=f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true,aresample=192000,alimiter=limit=0.81:level=false:attack=1:release=60,aresample=48000"
subprocess.run(["ffmpeg","-v","error","-y","-i",raw,"-af",ln,"-c:a","pcm_s16le",out],check=True)
import os; os.remove(raw); print("ok",END)
