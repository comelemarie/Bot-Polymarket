"""Les 43 plans. Les bornes sont en temps musicaux (129,2 BPM)."""
from anim import *
# ------------------------------------------------ dispositifs partagés
def decks(mode='warm',vin=True,**k):
    d=living(mode); f=hero_at_decks(**k); d['f']=f
    if vin: d['vin']=vinyl((0,0,.0035),parent=d['tbl']['pa'])
    return d
def spin(d,t): d['tbl']['pa'].rotation_euler.z=-3.49*t; d['tbl']['pb'].rotation_euler.z=-3.49*t
def sing(f,t,b,eye='E2',base=None,amp=1,g0=.55,**k):
    """Chant sans bouche : intensité des yeux = voix, tête et buste sur le tempo."""
    v=vox(t); n=nod(b); p=dict(base or {}); h=p.pop('head',(0,0,0)); le=p.pop('lean',(0,0)); pe=p.pop('pel',(0,0,.52))
    f.pose(**{**p,**k},head=(h[0]+amp*(.07*n-.10*v),h[1]+amp*.10*wob(t*.9),h[2]+amp*.06*math.sin(math.pi*b/2)),lean=(le[0]+amp*.04*n,le[1]+amp*.05*math.sin(math.pi*b/2)),pel=(pe[0]+amp*.012*math.sin(math.pi*b/2),pe[1],pe[2]-amp*.014*n))
    f.eye(eye,gain=g0+.75*v)
KNEEL=dict(pel=(0,.05,.245),fl=(-.13,.25,.055),fr=(.13,.25,.055),kl=(-.5,-1,-.5),kr=(.5,-1,-.5),fpl=-1.1,fpr=-1.1,hl=(-.07,-.24,.45),hr=(.08,-.24,.43),lean=(.10,0),head=(-.16,.10,.04))
def rue(mode='rain',rz=0,pose=None,eye='E5',cable=True,phones=R(14)):
    d=street(mode); f=Figure(); f.place((0,0,0),rz); f.phones(phones); f.pose(**(pose or {})); f.eye(eye); d['f']=f; d['sp']=Splash() if mode!='after' else None
    if cable: f.cable([(.10,.25,.02),(.42,.15,.008),(.55,-.35,.008),(.32,-.75,.008)],(-1,-.4,0))
    return d
def bandouliere(f):
    """Câble enroulé à l'épaule (continuité, plans 32 à 38)."""
    for o in [f.cab]+list(f.plug.children): o.hide_render=True
    for i in range(3): torus(.265+.008*i,.0105,(0,-.004*i,.755-.016*i),f.mcab,f.root,rot=(0,R(48+3*i),0),sy=.66)
def meteo(d,t):
    if 'rain' in d: d['rain'].set(t); d['sp'].set(t)
def hug(f,r=.095):
    v=vinyl((0,0,0),r); v.parent=f.root; v.scale=(1/.6,)*3; v.location=(.01,-.262,.56); v.rotation_euler=(R(80),0,0); return v

# ------------------------------------------------ COUPLET 1
@plan(5,40,58)
def p5():
    d=decks(); f=d['f']
    def up(t,b):
        spin(d,t); s=ss(b,46,48)-ss(b,56,57)
        hl=mix(DECK['hl'],(-.36,-.24,.88+.05*nod(b/2)),s); hr=mix(DECK['hr'],(.16,-.25,.80+.03*vox(t)),s*(1 if b>50 else 0)*ss(b,50,51.5))
        sing(f,t,b,'E2',dict(DECK,lean=(-.05*s,0)),hl=hl,hr=hr) if b>=48 else sing(f,t,b,'E2',DECK,amp=.6,g0=.8)
        if 52<=b<56: cam((.62,-.72,.76),(.36,.60,.70),62,2.8,(.35,.50,.72))
        else: c=camA(); c.location.y+=.10*ss(b,40,58)
    return up
@plan(10,102,112)
def p10():
    k,fl=deskC(); mouse(); h=Hand(); 
    def up(t,b):
        if b>=110.35: return 'noir'
        i=keys(b,[(103,0),(105.6,1.0),(109.6,1.06),(109.95,.0),(110.3,-.06)]); h.set(idx=i); c=camC(); c.location=V(c.location).lerp(V((.008,-.055,.022)),.13*ss(b,102,110))
        k.data.energy=14+.8*wob(t*2)
    return up
@plan(13,132,150)
def p13():
    d=rue('rain',R(-38),KNEEL,'E5'); f=d['f']; hug(f); area((-1.0,-1.5,.9),(0,0,.3),.6,'#b8ccff',16)
    def up(t,b):
        meteo(d,t); sing(f,t,b,'E5',KNEEL,amp=.75,g0=.45)
        if 142<=b<146: cam((-1.02,-1.42,.40),(.0,-.02,.43),52,3.2,(-.05,-.1,.42))
        else: camB(1.05*ss(b,131,152))
    return up
# ------------------------------------------------ cadre D
def macro(rain=False,refl=False):
    world('#0b0d15',.5); f=Figure(cable=False); f.pose(); f.phones(); area((-1.2,-1.6,1.6),(0,0,.8),.8,'#9fb4e0',14); area((1.4,-.6,1.2),(0,0,.7),.6,'#ff9a60',8)
    e=next(o for o in bpy.data.objects if o.name.startswith('eye') and o.type=='EMPTY' and o.location.x>0); bpy.context.view_layer.update(); p=e.matrix_world.translation.copy(); f.p=p; f.e=e; f.el.energy=0
    g=mat('eyeglass'); bsdf(g).inputs['Roughness'].default_value=.02 if refl else .10
    if refl:
        q=empty('fen',(p.x-.10,-1.6,p.z+.07)); m=mat('fenr','#ffb45a',.5,emit=0); f.wm=m
        for x in(-.028,.028):
            for z in(-.042,.042): box((.050,.004,.078),(x,0,z),m,q,bev=0)
    if rain:
        g=random.Random(4); w=mat('eau','#cfe0ff',.02,trans=1)
        for i in range(15): r=g.uniform(.0008,.0024); a=i*2.4; s=.020+.0026*i; ball(r,(p.x+s*math.cos(a),p.y-.0075,p.z+s*math.sin(a)*.8),w,scale=(1,.45,1.25),n=14)
    cam((p.x,p.y-.225,p.z),p,100,8); return f
def dgain(f,a,b=None,t=0,g=1,**k): f.eye(a,b,t,gain=.52*g,**k); f.el.energy*=.35
@plan(27,320,332)
def p27():
    f=macro(True,True)
    def up(t,b):
        if b<327:
            j=math.sin(t*37)*math.sin(t*23); dgain(f,'E9','E2' if j>.45 else 'E8',abs(j)*.6,.75+.5*j,look=(.05*j,0))
        else:
            on=[(327,327.35),(327.9,328.2),(328.7,328.9)]; g=next((1-.25*i for i,(x,y) in enumerate(on) if x<=b<y),0); dgain(f,'E9' if g else 'E10',g=g)
        setemit(f.wm,'#ffb45a',9*ss(b,328,330.5)); c=cam((f.p.x,f.p.y-.225,f.p.z),f.p,100,22); 
        if b<327: shake(c,t,.0006)
    return up
# ------------------------------------------------ PONT
@plan(29,346,358)
def p29():
    lav='#5a5f8a'; bpy.context.scene.view_settings.exposure=1.0; world('#101a30',.6)
    box((3,3,.02),(0,0,-.13),mat('sol','#1a1c22',.25,noise=.2),bev=0)
    b_=mat('vieux','#3a2a1f',.7,noise=.35,nscale=14,bump=.3,bscale=40); box((.44,.36,.52),(-.385,-.06,.12),b_,bev=.014)
    pl=mat('jackp','#77736a',.45,metal=.7); box((.006,.10,.12),(-.163,.03,.035),pl,bev=.002); torus(.014,.004,(-.159,.03,.034),mat('gold','#d9a13a',.25,metal=1),rot=(0,R(90),0)); cyl(.0105,.004,(-.1585,.03,.034),mat('ink','#050505',.5),rot=(0,R(90),0))
    for y in(-.012,.072):
        for z in(-.018,.088): cyl(.004,.003,(-.159,y,z),mat('alu','#a9abb0',.3,metal=1),rot=(0,R(90),0),n=12)
    led=mat('diode','#ffffff',.4,emit=2); ball(.006,(-.158,.03,.075),led); lp=point((-.13,.05,.075),'#ffe8c8',0,.02)
    torus(.13,.012,(-.385,.122,.12),mat('copper','#b87443',.3,metal=1),rot=(R(90),0,0)); cyl(.125,.01,(-.385,.121,.12),mat('memb','#5b5b60',.7),rot=(R(90),0,0))
    G=empty('main'); h=Hand('#a87350',lav,watch=False,grip=True); h.root.parent=G
    ca=mat('cable','#0b0b0d',.45); go=mat('gold'); pg=empty('fiche',(-.05,.022,.031),G); q=(0,-R(90),0)
    cyl(.0105,.11,(.02,0,0),ca,pg,rot=q); cyl(.0125,.018,(-.034,0,0),ca,pg,rot=q); cyl(.0072,.040,(-.060,0,0),go,pg,rot=q,bev=.002); cyl(.0055,.006,(-.081,0,0),go,pg,rot=q,bev=.0025); torus(.0062,.0012,(-.066,0,0),mat('ink'),pg,rot=(0,R(90),0))
    tube(smoothpath([(.07,0,0),(.13,.01,-.01),(.17,.06,-.08),(.12,.16,-.145),(.3,.3,-.147)],24),.0062,ca,pg,n=10)
    G2=empty('manche'); h2=Hand(lav,lav,watch=False,grip=True); h2.root.parent=G2; h2.root.scale=(-1,1,1); h2.root.rotation_euler=(0,0,R(38))
    fr=Figure('human',scale=.9,cloth=lav,skin='#a87350',hat='#e8b51e',hair='#1a1310'); fr.place((-.12,-.96,-1.235),math.pi); fr.pose(pel=(0,0,.72),lean=(.28,0),head=(.34,.10,.0),hl=(-.3,-.1,.9),hr=(.3,-.1,.9))
    fr.o['armr'].hide_render=fr.o['arml'].hide_render=True
    for n in('cuffl','cuffr','handl','handr','thumbl','thumbr'): fr.o[n].hide_render=True
    area((.5,.7,.7),(0,0,.03),.5,'#ffe2c4',9); area((-.7,-.9,1.0),(0,-.3,.2),.8,'#86a8e8',22); R_=Rain(260,(-1.2,1.4),(-2.6,-.9),2.4,.12,8,.0016,pres=0); R_.o.location.z=-.6
    def up(t,b):
        R_.set(t); x=keys(b,[(346,.055),(352.6,.055),(354.8,.012),(355.4,.012),(356,-.036)]); G.location=(x,.008,.003+.002*wob(t)); G.rotation_euler=(.03*wob(t*.8),0,0)
        w=ss(b,346,347)*(1-ss(b,351.4,352.4)); s=math.sin(math.pi*(b-346)); away=1-(1-ss(b,351.4,352.8)); [setattr(o,'hide_render',b>353.1) for o in G2.children_recursive]; G2.location=(-.040+.011*s-.0*away,.026+.10*away,.012+.004*abs(s)+.15*away); G2.rotation_euler=(.12*s,.15*s,0)
        on=ss(b,356,356.4); fl=on*(1 if b>357 else .6+.4*math.sin(t*60)); setemit(led,'#ffd9a0',2+12*fl); lp.data.energy=1.1*fl
        fr.pose(pel=(0,0,.72),lean=(.28,0),head=(.34+.03*wob(t*.6),.10,.0),hl=(-.3,-.1,.9),hr=(.3,-.1,.9))
        cam((.10-.03*ss(b,346,358),.49,.150),(-.045,.0,.062),52,4,(-.06,.03,.035))
    return up
# ------------------------------------------------ FINAL
def dance(f,b,st=0,amp=1,base=(0,0)):
    """Quatre façons de danser + 4 = Adam, en retard et raide."""
    if st==4: b=b-.22
    n=nod(b); s=math.sin(math.pi*b); s2=math.sin(math.pi*b/2); H=(0,0,.80)
    pel=(.05*s*amp,0,.775-.055*n*amp); st0=[(-.16,0,.08),(.16,0,.08)]
    U=[dict(hl=(-.34,-.18,1.62+.16*s),hr=(.34,-.18,1.62-.16*s),head=(.05*n,.1*s,.10*s)),
       dict(hl=(-.42,-.22,1.18+.12*n),hr=(.42,-.22,1.18+.12*n),head=(.12*n,0,.12*s2),twist=.35*s2),
       dict(hl=(-.26,-.34,1.25+.10*s),hr=(.36,-.10,1.72-.05*n),head=(-.05,.2*s2,-.08*s),lean=(.04,.10*s)),
       dict(hl=(-.40,-.05,1.66+.08*n),hr=(.40,-.05,1.66+.08*n),head=(-.14*n,0,.05*s),lean=(-.05*n,.06*s2)),
       dict(hl=(-.27,-.30,1.08+.07*s),hr=(.27,-.30,1.08-.07*s),head=(.10*n,.18*s2,0),lean=(.05,.13*s),twist=.18*s)][st]
    lift=max(0,s)*.07*amp; l2=max(0,-s)*.07*amp
    f.pose(**{**dict(pel=pel,lean=(.02,.05*s),fl=(-.16,0,.08+lift),fr=(.16,0,.08+l2),kl=(-.4,-1,0),kr=(.4,-1,0)),**U})
@plan(39,480,496)
def p39():
    d=decks('warm',vin=False); f=d['f']; f.phones(R(9)); v=vinyl((0,0,0)); v.rotation_euler=(R(6),0,0); L=V((-.01,.25,.5085))
    so=d['sofa']; D=[]
    cs=[('#2f6b3c','#222a3a','#c98f6d','#d9d4cc','#2a1810',None),('#a8232a','#2a2c33','#8a5a40','#222222','#0e0b0a',None),('#d8d6cf','#39445c','#d8a583','#7a2f2a','#6b3f1f',None),('#5a5f8a','#2d2a28','#a87350','#d9d4cc','#1a1310','#e8b51e')]
    for i,(c,p,r) in enumerate(zip(cs,((-.74,-.30,0),(1.42,.0,0),(-1.30,-1.35,0),(1.78,-1.0,0)),(.5,-.5,.9,-.9))):
        q=Figure('human',scale=.92,cloth=c[0],pants=c[1],skin=c[2],shoe=c[3],hair=c[4],hat=c[5]); q.place(p,r); D.append((q,i))
    A=adam(False); A.root.scale=(.95,)*3; A.place((.98,-1.40,0),-.15); D.append((A,4))
    T=[toaster((-.62,-1.10,.315),.3)]; vc=vacuum((-1.55,-2.1,0),2.6); w=washer((2.15,-.05,0),-.8); r=radio((.75,-2.0,0),-.5,'#7a4a26'); ck=clock((-.42,-2.15,0),.4); fn=fan((1.62,-1.95,0),-.6)
    hide=[o for q,_ in D for o in q.root.children_recursive]+[o for e in(T[0][0],vc,w,r,ck,fn[0]) for o in e.children_recursive]
    pt=[point((x,y,2.5),c,0,.2) for x,y,c in((-1.6,-1.2,'#ff5a8a'),(.3,-1.6,'#ffb040'),(1.9,-1.0,'#40c0ff'))]
    def up(t,b):
        spin(d,t); a=b<486; 
        for o in hide: o.hide_render=a
        if a:
            z=keys(b,[(480,.10),(482.6,.045),(484,0)]); on=ss(b,484,484.3); v.location=L+V((0,-.02*(z/.1),z)); v.rotation_euler=(R(14)*z/.1,0,-3.49*max(0,t-time_of(484)))
            hz=.86+z/.6; hl=mix((-.555+.03,-.30,hz),(-.36,-.22,.95),ss(b,484.2,485.2)); hr=mix((-.20,-.34,hz),(.36,-.22,.95),ss(b,484.2,485.2))
            f.pose(hl=hl,hr=hr,el=(.5,.3,-.2),er=(.5,.3,-.2),lean=(.12*(1-on),-.13*(1-on)),head=(.12*(1-on)-.05*on,-.32*(1-on),.04*math.sin(math.pi*b/2)),pel=(-.05*(1-on),0,.52-.014*nod(b)))
            f.eye('E3','E12',ss(b,482,484),gain=.8+.3*hit(b)); camA()
        else:
            for q,i in D: dance(q,b+i*.0,i)
            n=nod(b); f.pose(**{**DECK,'hl':(-.36,-.18,1.18+.10*n),'hr':(.33,-.27,.84)},head=(.08*n,.12*math.sin(math.pi*b/2),.10*math.sin(math.pi*b)),pel=(0,0,.52-.02*n)); f.eye('E12',gain=.75+.4*hit(b)); v.rotation_euler=(0,0,-3.49*t); v.location=L
            for x in T[0][1]: x.location.z=.20+.13*max(0,math.sin(math.pi*((b/2)%1)))**.6
            vc.rotation_euler.z=2.6+.25*math.sin(math.pi*b/2); w.rotation_euler.y=.035*math.sin(2*math.pi*b); w.location.z=.02*n; r.location.z=.03*n; ck.rotation_euler.y=.12*math.sin(4*math.pi*b); ck.location.z=.03*(1-n); fn[1].rotation_euler.y=t*21
            for i,p in enumerate(pt): p.data.energy=70*(.35+.65*hit(b+i/3,3))
            if 490<=b<493: cam((-.35,-3.75,1.10),(.66,-.6,1.02),34,3.5,(.98,-1.4,1.2))
            else: cam((.30-.10*ss(b,486,496),-4.15+.25*ss(b,486,496),1.42),(.20,.1,.86),29)
    return up
if __name__=='__main__':
    # plans.py n1,n2 dossier [images_test] [largeur]
    st=int(sys.argv[3]) if len(sys.argv)>3 else None; w=int(sys.argv[4]) if len(sys.argv)>4 else W; part=tuple(map(int,sys.argv[5].split('/'))) if len(sys.argv)>5 else (0,1)
    for n in map(int,sys.argv[1].split(',')): run(n,sys.argv[2],st or None,w,w*9//16,part=part)
