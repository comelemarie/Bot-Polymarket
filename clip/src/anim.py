"""Horloge musicale, courbes et moteur de rendu des plans."""
import sys,os,json; from core import *; from figure import *; from sets import *; import refs
from refs import hero_at_decks,camA,camB,camC,camW,friends,adam,DECK,SEAT
BPM=129.199; BEAT=60/BPM; T0=.0114; FPS=12; W,H=1280,720
beat=lambda t:(t-T0)/BEAT
time_of=lambda b:max(0,T0+b*BEAT)
VOX=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'voix.json')))
vox=lambda t:VOX[int(t*24)] if 0<=t*24<len(VOX) else 0
def ss(x,a=0,b=1): x=min(1,max(0,(x-a)/(b-a))); return x*x*(3-2*x)
def mix(a,b,t): return tuple(p+(q-p)*t for p,q in zip(a,b)) if isinstance(a,(tuple,list)) else a+(b-a)*t
def keys(b,ks):
    """ks: [(temps, valeur)...] interpolation douce."""
    if b<=ks[0][0]: return ks[0][1]
    for (a,x),(c,y) in zip(ks,ks[1:]):
        if b<=c: return mix(x,y,ss(b,a,c))
    return ks[-1][1]
def hit(b,k=5): return math.exp(-k*(b%1))           # impulsion sur le temps
def nod(b): return .5-.5*math.cos(2*math.pi*b)
def wob(t,s=0): return math.sin(t*1.7+s)+.6*math.sin(t*2.9+s*2.3)
def cam(loc,tgt,mm,f=None,foc=None): return camera(loc,tgt,mm,f,foc)
def shake(c,t,a):
    c.location.x+=a*wob(t*3,1); c.location.z+=a*wob(t*3.7,4); c.rotation_euler.z+=a*.6*wob(t*2.3,2)
class Splash:
    def __init__(s,n=90,x=(-1.4,1.4),y=(-2.6,3),seed=5):
        g=random.Random(seed); s.p=[(g.uniform(*x),g.uniform(*y),g.random(),g.uniform(.7,1.3)) for _ in range(n)]; s.g=g; K=8; s.K=K
        fs=[(i*2*K+j,i*2*K+(j+1)%K,i*2*K+K+(j+1)%K,i*2*K+K+j) for i in range(n) for j in range(K)]
        s.o=mesh('spl',[(0,0,0)]*(n*2*K),fs,rainm()); s.o.visible_shadow=False
    def set(s,t):
        v=[]
        for x,y,ph,sp in s.p:
            q=t*3.2*sp+ph; c=int(q); u=q-c; h=math.sin(c*12.9+x*78)*43758; h-=math.floor(h); x2=x+(h-.5)*.6; y2=y+((h*7)%1-.5)*.6; r=.006+.035*u; w=.0025*(1-u); z=.004+.012*math.sin(math.pi*min(1,u*1.6))*(u<.62)
            for rr in(r,r+w):
                for j in range(s.K): a=2*math.pi*j/s.K; v.append((x2+rr*math.cos(a),y2+rr*math.sin(a),z))
        setverts(s.o,v)
PLANS={}
def plan(n,b0,b1):
    def d(f): PLANS[n]=(b0,b1,f); return f
    return d
def frames(n):
    b0,b1,_=PLANS[n]; a=math.ceil(time_of(b0)*FPS-1e-6) if b0>0 else 0; return range(a,math.ceil(time_of(b1)*FPS-1e-6))
def run(n,out,step=None,w=W,h=H,spp=3,part=(0,1)):
    reset(w,h,spp); b0,b1,f=PLANS[n]; up=f(); os.makedirs(f'{out}/p{n:02d}',exist_ok=True); fr=list(frames(n))
    if step: fr=[fr[min(len(fr)-1,int((len(fr)-1)*k/(step-1)))] for k in range(step)]
    for i in fr[part[0]::part[1]]:
        p=f'{out}/p{n:02d}/{i:05d}.png'
        if os.path.exists(p) and not step: continue
        t=i/FPS; up(t,beat(t)); r=up(t,beat(t))  # 2 passes : la pluie dépend de la caméra
        if r=='noir':
            from PIL import Image; Image.new('RGB',(w,h)).save(p)
        else: bpy.context.scene.cycles.seed=7; bpy.context.scene.render.filepath=p+'.tmp.png'; bpy.ops.render.render(write_still=True); os.replace(p+'.tmp.png',p)
    print('FINI',n,len(fr),flush=True)
