import numpy as np, subprocess, sys, json
from scipy.signal import butter, sosfilt
SR=48000; END=32.5; music_src, out = sys.argv[1], sys.argv[2]
def load(f,ss,d):
    raw=subprocess.run(["ffmpeg","-v","error","-ss",str(ss),"-t",str(d),"-i",f,"-ac","2","-ar",str(SR),"-f","f32le","-"],capture_output=True).stdout
    return np.frombuffer(raw,np.float32).reshape(-1,2).copy()
N=int(END*SR); mus=np.zeros((N,2),np.float32); m=load(music_src,4.59,END); mus[:len(m)]=m[:N]
fo=int(0.9*SR); mus[N-fo:]*=np.linspace(1,0,fo)[:,None]**2
sfx=np.zeros(N,np.float64); rng=np.random.default_rng(7)
def bp(x,lo,hi): return sosfilt(butter(2,[lo,hi],btype="band",fs=SR,output="sos"),x)
def lp(x,f): return sosfilt(butter(2,f,fs=SR,output="sos"),x)
def put(t,x,g):
    i=int(t*SR); j=min(N,i+len(x)); sfx[i:j]+=g*x[:j-i]
def impact(d=1.1):
    t=np.arange(int(d*SR))/SR; f=58*np.exp(-t*1.2)+32; ph=2*np.pi*np.cumsum(f)/SR
    sub=np.sin(ph)*np.exp(-t*3.2); n=lp(rng.standard_normal(len(t)),1800)*np.exp(-t*28)
    return sub+0.6*n
def whoosh(d=0.32):
    L=int(d*SR); env=np.sin(np.linspace(0,np.pi,L))**2; x=rng.standard_normal(L)
    a=bp(x[:L//2],600,2400); b=bp(x[L//2:],1500,6000); return np.concatenate([a,b])*env
def tick():
    t=np.arange(int(0.05*SR))/SR; return np.sin(2*np.pi*2200*t)*np.exp(-t*90)
def riser(d):
    L=int(d*SR); x=rng.standard_normal(L); y=np.zeros(L); seg=L//24
    for k in range(24):
        c=300*(2**(k/4.5)); s=k*seg; e=L if k==23 else s+seg
        y[s:e]=bp(x[s:e] if True else x,c*0.7,min(c*1.4,20000))
    t=np.arange(L)/SR; tone=np.sin(2*np.pi*np.cumsum(180*2**(t/d*2.5))/SR)*0.25
    env=(t/d)**2.2; return (y+tone)*env
put(10.4,riser(2.6),0.22)
for t,g in [(13.0,0.55),(22.1,0.28),(28.6,0.4)]: put(t,impact(),g)
for t in [0.65,1.30,2.60,3.90,5.20,6.50,7.80,9.10,10.40,13.65,14.30,15.60,16.90,18.20,19.50,20.80,21.45,22.75,23.40,24.70,26.65,27.30]:
    put(t-0.12,whoosh(),0.10)
for t in [0.65,20.8,21.125,22.1]: put(t,tick(),0.12)
mix=mus*0.9+sfx[:,None].astype(np.float32)
open(out,"wb").write(b"")
p=subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ar",str(SR),"-ac","2","-i","-","-c:a","pcm_s24le",out+".raw.wav"],input=mix.astype(np.float32).tobytes())
r=subprocess.run(["ffmpeg","-hide_banner","-i",out+".raw.wav","-af","loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json","-f","null","-"],capture_output=True,text=True).stderr
j=json.loads(r[r.rindex("{"):r.rindex("}")+1])
ln=f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true,aresample=192000,alimiter=limit=0.81:level=false:attack=1:release=60,aresample=48000"
subprocess.run(["ffmpeg","-v","error","-y","-i",out+".raw.wav","-af",ln,"-c:a","pcm_s16le",out],check=True)
