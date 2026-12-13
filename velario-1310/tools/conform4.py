# v4 rollercoaster picture track. Each clip is used in ONE contiguous run (no repeats); runs are split
# into jump cuts with their own speed. modes: number = speed, ("slow",s) = interpolated slow-mo,
# "freeze" = hold current frame, ("rev",s) = reverse at speed s.
import subprocess, sys, os, json
here=os.path.dirname(os.path.abspath(__file__)); R=os.path.join(here,"..","reel-src")+"/"
out=sys.argv[1]; os.makedirs(out,exist_ok=True)
C={"MONEY":"r5_moneyrain.mp4","AISLE":"Camera_rushing_down_empty_aisle_f57811ca.mp4",
"BILL":"Model_beside_perfume_billboard_M…_7c589bb9_1080p.mp4","CARPET":"Woman_walking_down_red_carpet_54926ffd.mp4",
"QUEUE":"r3_queue.mp4","ROPE":"r3_rope.mp4","DISS":"Fragrance_oil_dissolving_in_alcohol_b2256ff3.mp4",
"ALC":"Alcohol_pouring_into_glass_cylinder_0e6c35d0.mp4","BOTL":"Industrial_perfume_bottling_line…_15b7dcf1.mp4",
"WRIST":"Man_resting_wrist_on_desk_02d99e96_1080p.mp4","CROWN":"Oil_drop_hitting_liquid_pool_46e05c2a.mp4",
"POUR":"Pouring_oil_into_perfume_bottle_4a76e189.mp4","SINK":"Oil_drop_sinking_in_liquid_a7dbdac8.mp4",
"CRIMP":"Hand_squeezing_crimping_tool_f5adb2f1.mp4","FLAG":"rcpt_v_wrist.mp4","BRASS":"rcpt_test_brass.mp4",
"BURN":"rc2_burn.mp4","AUR":"hero/v_aurus.mp4","AZU":"hero/v_azur.mp4","IMA":"hero/v_imagine.mp4",
"NOM":"hero/v_nomade.mp4","ROU":"hero/v_rougeon.mp4"}
GR={"MONEY":"warm","AISLE":"warm","BILL":"warm","CARPET":"none","QUEUE":"warm","ROPE":"warm","DISS":"warm","ALC":"cold",
"BOTL":"warm","WRIST":"warm","CROWN":"warm","POUR":"warm","SINK":"warm","CRIMP":"warm","FLAG":"warm","BRASS":"warm",
"BURN":"warm","AUR":"hero","AZU":"hero","IMA":"hero","NOM":"hero","ROU":"hero"}
# clip -> (src_start, [(film_a, film_b, mode), ...])
RUNS=[
("MONEY",0.1,[(0,.325,1.2),(.325,.65,1.2),(.65,.975,1.0),(.975,1.625,("slow",.35)),(1.625,1.95,1.0),(1.95,2.6,.8),(2.6,3.25,.8)]),
("ALC",0.2,[(3.25,3.575,1.4),(3.575,4.225,("slow",.5)),(4.225,4.55,1.0),(4.55,5.2,"freeze")]),
("BILL",0.1,[(5.2,5.525,1.0),(5.525,6.175,.6),(6.175,6.5,2.0),(6.5,7.15,.8),(7.15,7.8,1.2)]),
("CARPET",0.2,[(7.8,8.125,1.0),(8.125,8.775,("slow",.5)),(8.775,9.1,1.5),(9.1,9.75,.8),(9.75,10.4,1.2)]),
("QUEUE",0.3,[(10.4,10.725,1.5),(10.725,11.05,1.5),(11.05,11.7,1.0)]),
("ROPE",0.2,[(11.7,12.025,1.0),(12.025,12.675,.6),(12.675,13.0,1.5),(13.0,15.05,"freeze")]),
("DISS",0.3,[(15.05,16.35,("slow",.4))]),
("BOTL",0.4,[(16.35,16.675,2.5),(16.675,16.838,3.0),(16.838,17.0,3.0)]),
("CROWN",0.0,[(17.0,17.975,("slow",.3))]),
("SINK",0.2,[(17.975,18.625,.6),(18.625,18.95,1.5)]),
("POUR",0.5,[(18.95,19.275,1.2),(19.275,19.925,.7)]),
("CRIMP",0.1,[(19.925,20.25,1.0),(20.25,20.9,("slow",.5)),(20.9,21.225,1.5)]),
("WRIST",0.1,[(21.225,21.55,1.5),(21.55,22.2,.7),(22.2,22.85,1.2)]),
("BRASS",0.4,[(22.85,23.175,1.0),(23.175,23.825,("slow",.4)),(23.825,24.15,1.5)]),
("FLAG",0.3,[(24.15,24.475,1.2),(24.475,25.125,.6),(25.125,25.45,1.5)]),
("AZU",0.3,[(25.45,28.05,("slow",.35))]),
("IMA",0.3,[(28.05,30.65,("slow",.35))]),
("NOM",0.5,[(30.65,30.975,1.5),(30.975,31.3,1.5)]),
("AUR",0.8,[(31.3,31.625,1.5)]),
("BLACK",0,[(31.625,32.925,1)]),
("AISLE",2.95,[(32.925,34.55,("rev",1.5))]),
("BURN",0.3,[(34.55,35.2,1.0),(35.2,35.85,("slow",.5)),(35.85,37.15,"freeze")]),
("ROU",0.0,[(37.15,42.35,.55)]),
]
END=42.35
G={"warm":"eq=contrast=1.08:saturation=0.95:gamma=0.97,colorbalance=rs=0.02:bs=-0.03:rh=0.02:bh=-0.02",
   "cold":"eq=contrast=1.10:saturation=0.85,colorbalance=bs=0.06:rs=-0.04:bm=0.04",
   "none":"eq=contrast=1.08","hero":"eq=contrast=1.04:saturation=1.03"}
FREEZE=",eq=saturation=0.55:contrast=1.18:brightness=0.01"
shots=[]; used=set(); k=0
for clip,s0,rows in RUNS:
    assert clip not in used, clip; used.add(clip)
    p=s0; first=True
    for (a,b,m) in rows:
        n=round(b*30)-round(a*30); f=f"{out}/s{k:03d}.mp4"
        kind="speed"; sp=m
        if isinstance(m,tuple): kind,sp=m
        elif m=="freeze": kind,sp="freeze",0
        g=G[GR.get(clip,"none")]
        whip = first and kind in("speed","rev") and sp>=1.0 and a>0
        tail=f",{g}"+(FREEZE if kind=="freeze" else "")
        if whip: tail+=",dblur=angle=0:radius=70:enable='eq(n\\,0)',dblur=angle=0:radius=30:enable='eq(n\\,1)'"
        tail+=",noise=alls=5:allf=t,format=yuv420p"
        base=f"scale=1080:1920:flags=lanczos,setsar=1"
        if clip=="BLACK":
            cmd=["ffmpeg","-v","error","-y","-f","lavfi","-i","color=c=0x050505:s=1080x1920:r=30","-frames:v",str(n)]
        elif kind=="freeze":
            cmd=["ffmpeg","-v","error","-y","-ss",f"{max(p-0.04,0):.3f}","-i",R+C[clip],"-an","-vf",f"trim=end_frame=1,{base},fps=30,tpad=stop_mode=clone:stop_duration={n/30+0.2}{tail}","-frames:v",str(n)]
        elif kind=="rev":
            use=n/30*sp; a0=p-use; assert a0>=0,(clip,a0)
            cmd=["ffmpeg","-v","error","-y","-ss",f"{a0:.3f}","-t",f"{use+0.1:.3f}","-i",R+C[clip],"-an","-vf",f"reverse,setpts=PTS/{sp},{base},fps=30{tail}","-frames:v",str(n)]
            p=a0
        else:
            use=n/30*sp
            if p+use>3.0: print("OVERRUN",clip,round(p+use,2))
            interp=",minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1" if kind=="slow" else ""
            pre=f"setpts=PTS/{sp}" + (f",scale=540:960,{interp[1:]},{base}" if kind=="slow" else f",{base},fps=30")
            cmd=["ffmpeg","-v","error","-y","-ss",f"{p:.3f}","-t",f"{use+0.3:.3f}","-i",R+C[clip],"-an","-vf",pre+tail,"-frames:v",str(n)]
            p+=use
        cmd+=["-r","30","-c:v","libx264","-crf","16","-preset","fast","-pix_fmt","yuv420p",f]
        subprocess.run(cmd,check=True)
        got=int(subprocess.run(["ffprobe","-v","error","-count_frames","-select_streams","v","-show_entries","stream=nb_read_frames","-of","csv=p=0",f],capture_output=True,text=True).stdout)
        if got!=n: print("SHORT",k,clip,got,n)
        shots.append({"t":round(a,3),"end":round(b,3),"clip":clip,"kind":kind,"sp":sp,"first":first,"whip":whip,"file":f}); k+=1; first=False
open(f"{out}/list.txt","w").write("".join(f"file '{s['file']}'\n" for s in shots))
subprocess.run(["ffmpeg","-v","error","-y","-f","concat","-safe","0","-i",f"{out}/list.txt","-c","copy",f"{out}/picture.mp4"],check=True)
json.dump(shots,open(f"{out}/shots.json","w"))
print("frames",subprocess.run(["ffprobe","-v","error","-count_frames","-show_entries","stream=nb_read_frames","-of","csv=p=0",f"{out}/picture.mp4"],capture_output=True,text=True).stdout.strip(),"shots",len(shots),"clips",len(used)-1)
