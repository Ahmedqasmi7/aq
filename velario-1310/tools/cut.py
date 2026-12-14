import sys, numpy as np, subprocess
from scipy import ndimage as nd
src,dst=sys.argv[1],sys.argv[2]; w=h=1024
raw=subprocess.run(["ffmpeg","-v","error","-i",src,"-vf","scale=1024:1024","-f","rawvideo","-pix_fmt","rgb24","-"],capture_output=True).stdout
im=np.frombuffer(raw,np.uint8).reshape(h,w,3).astype(np.float32)
lum=im.mean(2); mx=im.max(2); mn=im.min(2); sat=(mx-mn)/(mx+1)
dark=lum<110
# body band from rows that are dark and wide (label/juice rows)
dw=dark.sum(1); body=np.where(dw>0.5*dw.max())[0]
lab_top,lab_bot=body.min(),body.max()
cols=np.where(dark[lab_top:lab_bot+1].mean(0)>0.5)[0]; xl,xr=cols.min(),cols.max()
# juice/amber rows extend below label: saturated warm
warm=(sat>0.35)&(lum>40)
wr=np.where(warm[:,xl:xr+1].mean(1)>0.4)[0]; juice_bot=max(lab_bot,wr.max() if len(wr) else lab_bot)
# glass base: rows below juice where band differs from outside reference
ref=np.concatenate([im[:,max(xl-40,0):xl-10],im[:,xr+10:min(xr+40,w)]],1).mean(1)
diff=np.abs(im[:,xl+8:xr-8]-ref[:,None,:]).mean((1,2))
gx=np.abs(np.diff(lum,axis=1))[:,xl-6:xr+6].max(1)
run=0; base_bot=h-1
for y in range(lab_bot+int(0.22*(xr-xl)),h):
    run=run+1 if gx[y]<11 else 0
    if run>=8: base_bot=y-8; break
bodyrows=np.where(((dark|warm)[:,xl:xr+1]).mean(1)>0.85)[0]; body_top=bodyrows.min()
# flood bg as before for the top part (cap, collar)
bgish=(mn>150)&(sat<0.12)
labm,n=nd.label(bgish)
border=set(np.unique(np.concatenate([labm[0],labm[-1],labm[:,0],labm[:,-1]])))-{0}
fg=~np.isin(labm,list(border))
fg=nd.binary_opening(fg,iterations=2)
l2,n2=nd.label(fg); sizes=nd.sum(fg,l2,range(1,n2+1)); fg=l2==(1+int(np.argmax(sizes)))
fg=nd.binary_fill_holes(fg)
fg[:, :xl-4]=False; fg[:, xr+5:]=False          # no shadows outside the body band
cx=(xl+xr)//2; hw=int(0.34*(xr-xl))
fg[:body_top, :cx-hw]=False; fg[:body_top, cx+hw:]=False
fg[body_top:base_bot+1, xl:xr+1]=True             # full body incl. glass base
fg[base_bot+1:]=False
a=nd.gaussian_filter(fg.astype(np.float32),1.0)
rgba=np.dstack([im,a*255]).astype(np.uint8)
ys,xs=np.where(a>0.1); rgba=rgba[ys.min():ys.max()+1,xs.min():xs.max()+1]
subprocess.run(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgba","-s",f"{rgba.shape[1]}x{rgba.shape[0]}","-i","-",dst],input=rgba.tobytes(),check=True)
print(dst,rgba.shape, "ratio h/w=%.2f"%(rgba.shape[0]/rgba.shape[1]))
