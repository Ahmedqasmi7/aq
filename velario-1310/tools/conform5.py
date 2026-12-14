# v5 accelerating picture track (plan from plan5.py). Each clip is used in ONE contiguous run (no repeats); runs are split
# into jump cuts with their own speed. modes: number = speed, ("slow",s) = interpolated slow-mo,
# "freeze" = hold current frame, ("rev",s) = reverse at speed s.
import subprocess, sys, os, json
here=os.path.dirname(os.path.abspath(__file__)); R=os.path.join(here,"..","reel-src")+"/"
plan=json.load(open(sys.argv[1])); out=sys.argv[2]; os.makedirs(out,exist_ok=True)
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
RUNS=plan['RUNS']
END=plan['END']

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
        if isinstance(m,(list,tuple)): kind,sp=m
        elif m=="freeze": kind,sp="freeze",0
        g=G[GR.get(clip,"none")]
        whip = first and kind in("speed","rev") and sp>=1.0 and a>0
        tail=f",{g}"+(FREEZE if kind=="freeze" else "")
        if whip: tail+=",dblur=angle=0:radius=70:enable='eq(n\\,0)',dblur=angle=0:radius=30:enable='eq(n\\,1)'"
        tail+=",noise=alls=5:allf=t,format=yuv420p"
        base=("crop=iw/1.45:ih/1.45:(iw-ow)/2:ih-oh," if clip=="QUEUE" else "")+"scale=1080:1920:flags=lanczos,setsar=1"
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
