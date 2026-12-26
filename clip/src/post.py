"""Halo, vignette et grain 35 mm."""
import numpy as np
from PIL import Image, ImageFilter
def finish(im,seed=0,grain=.011,bloom=.55,vig=.28):
    a=np.asarray(im.convert('RGB'),dtype=np.float32)/255; H,W=a.shape[:2]
    lum=a.max(2,keepdims=True); hi=a*np.clip((lum-.72)/.28,0,1); hi=Image.fromarray((hi*255).astype('uint8')).resize((W//4,H//4)); g=np.zeros_like(a)
    for r,w in((W/400,.45),(W/130,.35),(W/45,.30)): g+=w*np.asarray(hi.filter(ImageFilter.GaussianBlur(r)).resize((W,H),Image.BILINEAR),dtype=np.float32)/255
    a=1-(1-a)*(1-np.clip(g*bloom,0,1))
    y,x=np.mgrid[0:H,0:W]; d=((x/W-.5)**2+(y/H-.5)**2)*2; a*=(1-vig*np.clip(d*1.3-.15,0,1))[...,None]
    n=np.random.default_rng(seed).normal(0,1,(H*3//4,W*3//4)); n=np.asarray(Image.fromarray(n.astype('float32')).resize((W,H),Image.BICUBIC)); a+=(n*grain*(1-.5*a.mean(2)))[...,None]
    return Image.fromarray((np.clip(a,0,1)*255).astype('uint8'))
