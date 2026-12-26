"""Bande-son de contrôle : musique + un seul et même clic (plans 10, 25, 38, 43).
usage: son.py musique.m4a sortie.wav duree"""
import sys,subprocess,wave,numpy as np
from montage import t
SR=48000; m,o,D=sys.argv[1],sys.argv[2],float(sys.argv[3])
a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',m,'-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True,check=True).stdout,np.float32).reshape(-1,2)
x=np.zeros((int(D*SR),2),np.float32); n=min(len(a),len(x)); x[:n]=a[:n]
def fen(a_,b_):                       # coupe franche, 4 ms de fondu anti-claquement
    i,j,f=int(a_*SR),int(b_*SR),int(.004*SR); r=np.linspace(1,0,f)[:,None]; x[i-f:i]*=r; x[i:j]=0; x[j:j+f]*=r[::-1]
fen(t(110),t(110)+.5)                 # demi-seconde de silence après le clic d'Adam
if '--silence27' in sys.argv: fen(t(332)-1,t(332))
g=np.random.default_rng(1); q=np.arange(int(.05*SR))/SR
c=(g.normal(0,1,len(q))*np.exp(-q*900)*.5+np.sin(2*np.pi*2300*q)*np.exp(-q*260)*.5+np.sin(2*np.pi*620*q)*np.exp(-q*160)*.35); r=np.roll(c,int(.021*SR))*.45; r[:int(.021*SR)]=0; c=(c+r)/np.abs(c+r).max()*.6
for b in CLICS if (CLICS:=[110,294,299,306,476,536.3]) else []:
    i=int(t(b)*SR); k=min(len(c),len(x)-i); x[i:i+k]+=c[:k,None]
x=np.clip(x,-1,1); w=wave.open(o,'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x*32767).astype('<i2').tobytes()); w.close(); print(o,len(x)/SR)
