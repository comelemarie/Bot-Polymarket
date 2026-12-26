"""Montage : étalonnage, halo, grain, fondu 27->28, encodage.
usage: montage.py dossier_images sortie.mp4 [plans 5,10,...] [--son musique.m4a]"""
import sys,os,json,subprocess,wave,numpy as np
from concurrent.futures import ProcessPoolExecutor
from PIL import Image, ImageFilter
from post import finish
BEAT=60/129.199; T0=.0114
B={1:(0,8),2:(8,16),3:(16,26),4:(26,40),5:(40,58),6:(58,68),7:(68,82),8:(82,94),9:(94,102),10:(102,112),11:(112,124),12:(124,132),13:(132,150),14:(150,162),15:(162,170),16:(170,184),17:(184,202),18:(202,216),19:(216,232),20:(232,242),21:(242,250),22:(250,260),23:(260,278),24:(278,290),25:(290,306),26:(306,320),27:(320,332),28:(332,346),29:(346,358),30:(358,368),31:(368,386),32:(386,396),33:(396,412),34:(412,428),35:(428,444),36:(444,456),37:(456,470),38:(470,480),39:(480,496),40:(496,508),41:(508,520),42:(520,532),43:(532,540)}
t=lambda b:max(0,T0+b*BEAT)
def rng(n): a,b=B[n]; return range(int(np.ceil(t(a)*12-1e-6)) if a else 0,int(np.ceil(t(b)*12-1e-6)))
def one(a):
    src,n,i,dst=a; im=Image.open(f'{src}/p{n:02d}/{i:05d}.png').convert('RGB')
    if n==28: im=Image.fromarray((np.clip((np.asarray(im,dtype=np.float32)/255)**.68*1.12,0,1)*255).astype('uint8'))   # nuit relevée, lisible sur téléphone
    if n==28 and i-rng(28)[0]<9:                       # seul fondu du film
        l=rng(27)[-1]; im=Image.blend(Image.open(f'{src}/p27/{l:05d}.png').convert('RGB'),im,(i-rng(28)[0]+1)/10)
    if n==24:                                          # flash-back sépia, halo
        x=np.asarray(im,dtype=np.float32)/255; g=x@np.array([.35,.5,.15],dtype=np.float32); s=np.stack([g*1.12+.05,g*.90+.03,g*.62+.015],2); x=.22*x+.78*s; im=Image.fromarray((np.clip(x,0,1)**.86*255).astype('uint8')); im=Image.blend(im,Image.fromarray(np.maximum(np.asarray(im),np.asarray(im.filter(ImageFilter.GaussianBlur(14))))),.55)
    im=finish(im,i) if n!=43 else im
    im.save(dst,quality=96,subsampling=0)
if __name__=='__main__':
    src,out=sys.argv[1:3]; A=sys.argv[3:]; son=A[A.index('--son')+1] if '--son' in A else None; sel=[int(x) for x in A[0].split(',')] if A and A[0][0]!='-' else sorted(B)
    tmp=out+'.tmp'; os.makedirs(tmp,exist_ok=True); J=[(src,n,i,f'{tmp}/{k:05d}.jpg') for k,(n,i) in enumerate((n,i) for n in sel for i in rng(n))]
    with ProcessPoolExecutor(4) as p: list(p.map(one,J,chunksize=8))
    cmd=['ffmpeg','-v','error','-y','-framerate','12','-i',f'{tmp}/%05d.jpg']
    if son: cmd+=['-i',son,'-map','0:v','-map','1:a','-c:a','aac','-b:a','256k']
    subprocess.run(cmd+['-r','24','-c:v','libx264','-crf','17','-preset','medium','-pix_fmt','yuv420p','-movflags','+faststart',out],check=True)
    subprocess.run(['rm','-r',tmp]); print(out,len(J)/12,'s')
