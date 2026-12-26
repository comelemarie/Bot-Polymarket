"""Images de référence (section 7). usage: refs.py nom largeur spp dossier"""
import sys; from core import *; import core; from figure import *; from sets import *; from post import finish; from PIL import Image
OUT=''
DECK=dict(hl=(-.33,-.27,.84),hr=(.33,-.27,.84),el=(.5,.3,-.5),er=(.5,.3,-.5))
def hero_at_decks(eye='E2',**k):
    f=Figure(); f.place((.35,.60,0)); f.pose(**{**DECK,**k}); f.phones(); f.eye(eye); f.cable([(.55,.95,.05),(.95,1.02,.01),(1.12,1.0,.05),(1.24,1.06,.30),(1.26,1.135,.46)],(0,1,0)); return f
def camA(): return camera((.35,-1.75,.74),(.35,.6,.62),50,4,(.35,.45,.6))
def camB(dy=0): return camera((.0,-3.0+dy,.62-.06*dy),(-.10+.05*dy,0,.93-.24*dy),30,5.6,(0,0,.6))
def camC(): return camera((-.26,.23,.25),(.008,-.055,.022),50,8,(-.01,.0,.05))
def camW(): return camera((.35,-4.35,1.30),(-.18,.4,.72),33)
SEAT=dict(pel=(0,-.02,.60),fl=(-.13,-.56,.08),fr=(.13,-.56,.08),kl=(-.1,-.4,1),kr=(.1,-.4,1))
def friends(so,**kw):
    from mathutils import Euler
    cs=[('#2f6b3c','#222a3a','#c98f6d','#d9d4cc','#2a1810',None),('#a8232a','#2a2c33','#8a5a40','#222222','#0e0b0a',None),('#d8d6cf','#39445c','#d8a583','#7a2f2a','#6b3f1f',None),('#5a5f8a','#2d2a28','#a87350','#d9d4cc','#1a1310','#e8b51e')]
    P=[dict(lean=(-.12,0),head=(.02,.1,0),hl=(-.18,-.24,.66),hr=(.16,-.26,.66)),dict(lean=(-.05,.05),head=(.05,.15,.06),hl=(-.10,-.33,.70),hr=(.12,-.33,.70)),dict(lean=(.12,0),head=(-.08,.2,0),hl=(-.09,-.36,.66),hr=(.09,-.36,.66)),dict(lean=(-.10,-.05),head=(.0,.25,-.06),hl=(-.2,-.24,.66),hr=(.22,-.22,.66))]
    F=[]
    for i,c in enumerate(cs):
        f=Figure('human',scale=.92,cloth=c[0],pants=c[1],skin=c[2],shoe=c[3],hair=c[4],hat=c[5]); f.root.parent=so; f.D['leg']=.90; f.place((-.888+.592*i,-.12,0)); f.pose(**{**SEAT,**P[i]}); F.append(f)
    return F
def adam(up=True,**k): return Figure('human',cloth='#6b6e75',pants='#23252c',skin='#b27a5c',shoe='#2b2b30',hood='up' if up else 'down',watch=True,**k)
def studio(): 
    world('#8b8b90',.85); m=mat('g','#77777c',.9); vs,fs=[],[]
    pr=[(-9,0),(1.2,0)]+[(1.2+2*math.sin(a),2-2*math.cos(a)) for a in np.linspace(.08,math.pi/2,16)]+[(3.2,7)]
    for y,z in pr: vs+=[(-9,y,z),(9,y,z)]
    mesh('cyc',vs,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(len(pr)-1)],m)
    area((-2,-2.6,2.6),(0,0,.5),1.6,'#ffffff',110); area((2.2,-1,1.8),(0,0,.6),1,'#ffd0b0',45); area((0,1.5,2.4),(0,0,.8),1.5,'#bcd0ff',40)
def r_hero():
    studio()
    for i,(x,a,e) in enumerate(((-1.12,0,'E10'),(-.38,-38,'E2'),(.38,-90,'E2'),(1.12,180,'E2'))):
        f=Figure(); f.place((x,0,0),R(a)); f.pose(); f.phones(); f.eye(e)
        b=Matrix.Rotation(R(a),3,'Z'); f.cable([V((x,0,0))+b@V(q) for q in((.03,.16,.10),(.10,.24,.007),(.22,.12,.007),(.26,-.02,.007))],b@V((.2,-1,0)))
    camera((0,-5.6,.75),(0,0,.47),62)
def r_eye(code):
    world('#10131d',.5); f=Figure(cable=False); f.pose(head=(0,0,0)); f.phones(); f.eye(code)
    area((-1.2,-1.6,1.6),(0,0,.8),.8,'#9fb4e0',14); area((1.4,-.6,1.2),(0,0,.7),.6,'#ff9a60',10); camera((0,-1.55,.76),(0,0,.755),105)
def r_living(mode):
    d=living(mode); f=hero_at_decks('E2' if mode=='warm' else 'E13') if mode!='pale' else None
    if mode=='pale': d['sock']
    camW()
    if mode!='dawn': vinyl((.03-.04+.0,.25,.42+.018+.071)) 
def r_street(mode):
    d=street(mode); f=Figure(); f.phones(R(14) if mode!='after' else 0)
    if mode=='rain':
        f.pose(pel=(0,.05,.235),fl=(-.17,.20,.07),fr=(.17,.20,.07),kl=(-1.1,-1,-.3),kr=(1.1,-1,-.3),fpl=-1.0,fpr=-1.0,head=(-.10,.22,.05),lean=(.12,0),hl=(-.07,-.24,.44),hr=(.08,-.24,.42)); f.eye('E5'); vinyl((0.01,-.165,.335),.095,rot=(R(82),0,.0))
    elif mode=='storm': f.pose(fl=(-.19,0,.09),fr=(.19,0,.09),pel=(0,0,.49),lean=(.14,0),head=(.02,0,0),hl=(-.34,-.06,.55),hr=(.34,-.06,.55)); f.eye('E8')
    else: f.pose(head=(-.05,0,0)); f.eye('E11')
    f.cable([(.10,.25,.02),(.42,.15,.008),(.55,-.35,.008),(.32,-.75,.008)],(-1,-.4,0)); camB(0)
def r_A(): living('warm'); hero_at_decks(); vinyl((-.01,.25,.509)); camA()
def r_C(): deskC(); mouse(); Hand(); camC()
def r_D():
    r_eye('E2'); f=(.0,0,0); e=next(o for o in bpy.data.objects if o.name.startswith('eye') and o.type=='EMPTY' and o.location.x>0); bpy.context.view_layer.update(); p=e.matrix_world.translation; camera((p.x,p.y-.225,p.z),p,100,8); setemit(next(m for m in bpy.data.materials if m.name[:3]=='eye' and m.name[3:].isdigit()),lin(ECOL['E2'][0]),1.1)
def r_adam():
    studio(); 
    for x,a in((-.75,20),(.0,180),(.75,-75)): f=adam(); f.place((x,0,0),R(a)); f.pose(hr=(.27,-.10,.80))
    camera((0,-6.2,1.25),(0,0,.92),58)
def r_friends(): d=living('warm'); friends(d['sofa']); camera((.75,-2.35,1.05),(-1.72,-.62,.62),34)
def r_app():
    studio(); toaster((-1.05,-.35,0),.25,pop=.09); clock((-.55,-.55,0),.1); vacuum((-1.35,.25,0),.5); washer((-.45,.35,0),.1); fan((.28,-.25,0),-.1); radio((.85,-.20,0),-.25); camera((-.12,-4.0,1.05),(-.15,0,.38),52)
S=dict(perso=r_hero,salon_chaud=lambda:r_living('warm'),salon_blafard=lambda:r_living('pale'),salon_aube=lambda:r_living('dawn'),rue_pluie=lambda:r_street('rain'),rue_orage=lambda:r_street('storm'),rue_apres=lambda:r_street('after'),cadre_A=r_A,cadre_C=r_C,cadre_D=r_D,adam=r_adam,amis=r_friends,appareils=r_app)
for i in range(1,14): S['oeil_E%d'%i]=lambda i=i:r_eye('E%d'%i)
if __name__=='__main__':
    w=int(sys.argv[2]); spp=int(sys.argv[3]); out=sys.argv[4]
    for n in sys.argv[1].split(','):
        reset(w,w*9//16 if not n.startswith('oeil') else w*3//4,spp); S[n](); p=f'{out}/{n}.png'; render(p); finish(Image.open(p),1).save(p); print('OK',n,flush=True)
