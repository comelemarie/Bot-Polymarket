"""Plans 1 à 43 hors pivots."""
from plans import *
from PIL import Image, ImageDraw, ImageFont
TEX=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','textures'); os.makedirs(TEX,exist_ok=True)
FONT='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def handtext(d,x,y,s,size,col,g,w=0):
    """Lettres dessinées une à une, un peu de travers, comme au marqueur."""
    f=ImageFont.truetype(FONT,size); cx=x-sum(f.getlength(c)*.98 for c in s)/2
    for c in s:
        L=int(size*1.6); im=Image.new('L',(L,L)); ImageDraw.Draw(im).text((L*.2,L*.1),c,font=f,fill=255,stroke_width=w); im=im.rotate(g.uniform(-6,6),resample=Image.BICUBIC); d._image.paste(col,(int(cx-L*.2),int(y+g.uniform(-size*.05,size*.05))),im); cx+=f.getlength(c)*.98
def texture(name,draw,size):
    p=os.path.join(TEX,name+'.png'); im=Image.new('RGB',size,'#efe7d6'); draw(ImageDraw.Draw(im),random.Random(3)); im.save(p); return p
def texmat(name,path,rough=.8,emit=0):
    m=mat(name,'#ffffff',rough); nt=m.node_tree; i=nt.nodes.new('ShaderNodeTexImage'); i.image=bpy.data.images.load(path); nt.links.new(i.outputs[0],bsdf(m).inputs['Base Color'])
    if emit: nt.links.new(i.outputs[0],bsdf(m).inputs['Emission Color']); bsdf(m).inputs['Emission Strength'].default_value=emit
    return m
def card(w,h,m,parent=None,nx=1,ny=1):
    vs=[(-w/2+w*i/nx,0,-h/2+h*j/ny) for j in range(ny+1) for i in range(nx+1)]; fs=[(j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i) for j in range(ny) for i in range(nx)]
    o=mesh('card',vs,fs,m,parent); uv=o.data.uv_layers.new()
    for l in o.data.loops: k=l.vertex_index; uv.data[l.index].uv=((k%(nx+1))/nx,(k//(nx+1))/ny)
    return o
class Dust:
    def __init__(s,n,box_,r=.0025,col='#9fc0ff',e=.8,seed=2):
        g=random.Random(seed); s.p=[tuple(g.uniform(*q) for q in box_)+(g.uniform(0,9),) for _ in range(n)]; s.r=r
        s.o=mesh('dust',[(0,0,0)]*(4*n),[(4*i,4*i+1,4*i+2,4*i+3) for i in range(n)],mat('dust',col,.9,emit=e,alpha=.6)); s.o.visible_shadow=False; s.set(0)
    def set(s,t):
        v=[]
        for x,y,z,q in s.p:
            x+=.05*math.sin(t*.35+q); z+=.05*math.sin(t*.27+q*2); r=s.r; v+=[(x-r,y,z),(x,y,z-r),(x+r,y,z),(x,y,z+r)]
        setverts(s.o,v)
class Drops:
    """Gerbes de gouttes balistiques."""
    def __init__(s,n=40,r=.010,col='#bcd4ff'):
        s.b=[ball(r*random.Random(i).uniform(.4,1.2),(0,0,-9),mat('goutte',col,.05,emit=.25,alpha=.75),n=8) for i in range(n)]; s.g=[(random.Random(i*7+1).uniform(0,6.28),random.Random(i*5+2).uniform(.4,1.3),random.Random(i*3+3).uniform(.8,2.3)) for i in range(n)]
    def set(s,u,o,spread=1,up=1,front=0):
        for k,(b,(a,h,v)) in enumerate(zip(s.b,s.g)):
            if u<0: b.location.z=-9; continue
            x=o[0]+math.cos(a)*h*spread*u; y=o[1]+math.sin(a)*h*spread*u*(1-front)-front*(.5+h)*u; z=o[2]+v*up*u-4.9*u*u; b.location=(x,y,z if z>0 else -9)
def power(d,a,b):
    if 'pw' not in d:
        d['pw']=[(o,o.data.energy) for o in bpy.data.objects if o.type=='LIGHT' and o.data.type=='AREA']; d['pe']=(bsdf(d['n1m']).inputs['Emission Strength'].default_value,bsdf(d['n2m']).inputs['Emission Strength'].default_value)
    for o,e in d['pw']: o.data.energy=e*(a if o==d['l1'] else b)
    bsdf(d['n1m']).inputs['Emission Strength'].default_value=.02+d['pe'][0]*a; bsdf(d['n2m']).inputs['Emission Strength'].default_value=.02+d['pe'][1]*b
def ray():
    s=bpy.data.lights.new('ray','SPOT'); s.energy=420; s.color=lin('#4f86ff')[:3]; s.spot_size=R(38); s.spot_blend=.5; o=link(bpy.data.objects.new('ray',s)); o.location=(-2.3,-1.6,2.6); look(o,(.45,.35,.4)); return o
# ================================================= INTRO
@plan(1,0,8)
def p1():
    f=macro(); f.eyes[0][0].hide_render=True; [setattr(o,'hide_render',True) for o in bpy.data.objects if o.type=='LIGHT']; world('#000000',0); du=Dust(60,((-.5,.6),(-2.2,-.4),(.45,1.0)),.0012,'#ffb050',.35)
    def up(t,b):
        if t<1.2: return 'noir'
        k=ss(t,1.6,3.6); f.eye('E4','E1',ss(b,6,8),gain=.9*k); f.el.energy=0; bsdf(mat('dust')).inputs['Emission Strength'].default_value=.35*k; du.set(t); D=keys(b,[(3,4.2),(8,1.6)]); cam((f.p.x,f.p.y-D,f.p.z),f.p,100)
    return up
@plan(2,8,16)
def p2():
    f=macro(); f.eyes[0][0].hide_render=True; L=[(o,o.data.energy) for o in bpy.data.objects if o.type=='LIGHT' and o.data.type=='AREA']
    def up(t,b):
        k=ss(b,9,13.5); f.eye('E1','E2',ss(b,11,14.3),gain=.8-.25*k); f.el.energy=0; world('#0b0d15',.5*k)
        for o,e in L: o.data.energy=e*k
        D=1.6*(.225/1.6)**ss(b,8,13); cam((f.p.x,f.p.y-D,f.p.z),f.p,100)
    return up
@plan(3,16,26)
def p3():
    d=decks('dark',vin=False); f=d['f']; du=Dust(260,((-1.8,1.2),(-1.6,.6),(.2,2.2)),.0035,'#8fb4ff',1.6); bpy.context.scene.view_settings.exposure=1.7; world('#13204a',1.1); area((-2.2,-1.2,2.4),(0,0,.4),1.4,'#5b86e8',30)
    f.cable([(.75,.95,.05),(1.0,.75,.007),(1.25,.45,.007)],(1,-.2,0))
    def up(t,b):
        du.set(t); n=.5+.5*math.sin(t*1.5); f.pose(**DECK,head=(.03*n,.35*ss(b,19,20.5)-.45*ss(b,22,23.5),0)); f.eye('E2',gain=.55+.1*n); c=camW(); c.location.y+=.22*ss(b,14,28)
    return up
@plan(4,26,40)
def p4():
    d=living('warm'); r_=ray(); world('#1a2a58',.6); fk=point((.35,.62,1.25),'#7da2ff',11,.12); fk2=point((1.0,.5,.95),'#a9c0ff',1.5,.1); f=Figure(); f.phones(); X,Y=1.26,.90; f.place((X,Y,0),math.pi); vinyl((0,0,.0035),parent=d['tbl']['pa'])
    def up(t,b):
        a=1 if b>=32 else .0; fl=(1 if b>33 else .5+.5*math.copysign(1,math.sin(t*55)))*a; power(d,.03+.97*fl,.10+.9*ss(b,33,34.2)); r_.data.energy=420*(1-ss(b,32,34))
        px,py,pz=[keys(b,[(26,A),(27.5,B),(28.6,C),(29,D_),(30.2,E_),(31.4,F_),(32,G_),(33.4,G_)]) for A,B,C,D_,E_,F_,G_ in((X+.10,X+.05,X+.075,X+.07,X+.02,X,X),(1.00,1.03,1.09,1.115,1.03,1.05,1.128),(.10,.40,.53,.545,.44,.46,.46))]
        w=lambda q:((q[0]-X)/-.6,(q[1]-Y)/-.6,q[2]/.6); h=w((px,py-.045,pz)); rel=ss(b,33.2,34.6); z0=ss(b,26,27.4)
        hr=mix(h,(.30,-.10,.62),rel); hl=mix((h[0]-.07,h[1]+.02,h[2]-.02),(-.30,-.10,.62),rel)
        f.pose(hr=hr,hl=hl,er=(.6,.2,-.4),el=(.6,.2,-.4),pel=(0,0,.36+.16*z0),lean=(.42*(1-z0)+.10*(1-rel),0),head=(.30*(1-z0)+.05-.22*rel,.12*(ss(b,29,29.3)-ss(b,30.2,31))+.0,.18*(ss(b,29.1,29.6)-ss(b,30.4,31.2))))
        f.root.rotation_euler.z=math.pi-(math.pi-R(-24))*ss(b,34.4,36); fk.data.energy=11*(1-.7*ss(b,33,34)); f.eye('E4' if 29<=b<30.6 else 'E2' if b<35.6 else 'E3',gain=.6+.3*rel); f.cable([(X-.05,Y-.22,.03),(X+.28,Y-.12,.012),(X+.24,Y+.08,.02+.4*max(0,pz-.2)),(px+.02,py-.05,pz-.012),(px,py,pz)],(0,1,0))
        if 28.3<=b<29.9 or 30.9<=b<33.6: cam((.70,.93,.60),(1.24,1.045,.485),50,4,(X,1.07,.46))
        elif b<33.6: cam((-.02+.07*ss(b,26,33),.42,.76),(1.20,1.02,.53),42,4.5,(X,.95,.5))
        else: cam((.75-.1*ss(b,33,40),-2.75,1.05),(.62,.6,.72),32)
    return up
# ================================================= COUPLET 1
@plan(6,58,68)
def p6():
    d=decks(vin=False); f=d['f']; f.D['arm']=.60; v=vinyl((0,0,0)); L=V((-.01,.25,.5085)); du=Dust(40,((-.2,.2),(.1,.4),(.6,.8)),.0012,'#ffd9a0',.6)
    def up(t,b):
        spin(d,t); du.set(t*3); z=keys(b,[(58,.20),(61,.17),(64,0)]); on=ss(b,64.2,65.2); v.location=L+V((.02*z/.2,.03*z/.2,z)); v.rotation_euler=(.35*z*math.sin(t*2),.3*z,-3.49*max(0,t-time_of(64.2)))
        hz=(.5085+z)/.6+.035; f.pose(hl=mix((-.60-.165,-.42,hz),(-.72,-.16,.92),on),hr=mix((-.60+.165,-.42,hz),(-.20,-.16,.92),on),pel=(-.42,.10,.52),lean=(.02,-.05),head=(-.05,-.1,0),el=(.8,.2,.4),er=(.5,.3,.4)); f.eye('E2','E3',ss(b,64,65),gain=.8)
        cam((-.01,.235,1.50-.10*ss(b,58,68)),(-.01,.25,.5),46,4,(-.01,.25,.55+z*.6))
    return up
def travel(b,a,c,out=0):
    k=keys(b,[(a,0),(a+(c-a)*.62,.62),(c-1.2,1)]); p=mix((-.35,-2.75,1.10),(.10,-1.55,.86),k); q=keys(k,[(0,(-2.0,-1.35,.95)),(.60,(-1.25,.10,.97)),(1,(.38,.55,.66))]); return cam(p,q,38,4,q)
@plan(7,68,82)
def p7():
    d=decks(); f=d['f']; F=friends(d['sofa']); bpy.context.scene.view_settings.exposure=1.55
    P=[dict(lean=(-.12,0),hl=(-.18,-.24,.70),hr=(.16,-.26,.70)),dict(lean=(-.05,.05),hl=(-.10,-.33,.74),hr=(.12,-.33,.74)),dict(lean=(.10,0),hl=(-.09,-.36,.72),hr=(.09,-.36,.72)),dict(lean=(-.10,-.05),hl=(-.2,-.24,.70),hr=(.22,-.22,.70))]
    def up(t,b):
        spin(d,t)
        for i,(q,p) in enumerate(zip(F,P)): n=nod(b-.06*i); q.pose(**{**SEAT,**p,'lean':(p['lean'][0]+.05*n,p['lean'][1]+.04*math.sin(math.pi*b/2+i))},head=(.22*n-.04,.1+.05*i,.08*math.sin(math.pi*b/2+i)))
        n=nod(b); f.pose(**DECK,head=(.10*n,-.62,.08*math.sin(math.pi*b/2)),pel=(0,0,.52-.015*n)); f.eye('E3',gain=.7+.3*hit(b)); travel(b,68,82)
    return up
def ombre(mode,b0,b1,cut):
    d=decks(mode); f=d['f']; A=adam(); A.place((2.66,-.36,0),-R(78)); A.pose()
    s=bpy.data.lights.new('couloir','SPOT'); s.energy=1500 if mode=='warm' else 1900; s.color=lin('#eef3ff')[:3]; s.spot_size=R(80); s.spot_blend=.2; s.shadow_soft_size=.05; o=link(bpy.data.objects.new('couloir',s)); area((4.0,-.3,2.6),(4.2,-.3,0),1.2,'#f2f6ff',60)
    if mode=='warm': power(d,.35,.25)
    else: power(d,.4,.45); d['sun'].data.energy*=.35
    def up(t,b):
        spin(d,t); d['door'].rotation_euler.z=-R(108)*ss(b,b0+.6,b0+3.6); k=ss(b,b0+2,b1-.5); A.root.location.x=2.95-.42*ss(b,b0+3,b1-1); o.location=(4.75,-1.0+.18*k,2.35-.95*k); look(o,(1.4,-.05,.6)); A.root.location.y=-.36 if b<cut else -.74+.40*ss(b,cut+.8,b1-1.6); s.energy=(5200 if mode=='warm' else 5200)*ss(b,b0+.5,b0+3)
        n=nod(b) if mode=='warm' else 0; f.pose(**DECK,head=(.06*n,.0 if b<b0+4 else -.75*ss(b,b0+4,b0+5),0),pel=(0,0,.52-.01*n)); f.eye('E3' if mode=='warm' else 'E13','E4',ss(b,b0+5,b0+6),gain=.7)
        if b<cut: cam((-1.15,-2.35,1.30),(1.45,.0,.78),27)
        else: cam((-.42,-.72,1.02),(.50,.40,.50),40,4,(.35,.35,.5))
    return up
@plan(8,82,94)
def p8(): return ombre('warm',82,94,89)
@plan(9,94,102)
def p9():
    f=macro(); bsdf(mat('eyeglass')).inputs['Roughness'].default_value=.02; q=empty('porte',(f.p.x-.215,-1.55,f.p.z+.04)); w=mat('blanc','#e8f0ff',.5,emit=3.2); k=mat('sil','#000000',1)
    box((.24,.004,.40),(0,0,.02),w,q,bev=0); ball(.032,(0,.02,.08),k,q,scale=(1,.3,1.25)); ball(.075,(0,.02,-.09),k,q,scale=(1,.2,1.6)); box((.13,.01,.2),(0,.02,-.16),k,q,bev=0)
    def up(t,b):
        j=.05*math.sin(t*41)*ss(b,96,97); dgain(f,'E2','E4',ss(b,95,96.3),1.5,look=(j,j*.6)); q.scale=(ss(b,94.6,96)*.999+.001,1,1); cam((f.p.x,f.p.y-.225,f.p.z),f.p,100,22)
    return up
# ================================================= REFRAIN 1
@plan(11,112,124)
def p11():
    d=living('warm',R(108)); f=Figure(); f.phones(R(14)); area((3.6,-.3,1.4),(0,-.3,.6),1.0,'#eaf2ff',150,1.8); G=random.Random(5)
    V_=[(vinyl((0,0,0),.105,c),G.uniform(-.6,2.0),G.uniform(-1.1,.6),G.uniform(.35,1.5),G.uniform(-2,2),G.uniform(-2,2)) for c in('#b0121c','#101014','#1d3a6a','#101014','#c8892a','#101014','#2c5a48','#101014','#101014')]
    def up(t,b):
        u=t-time_of(112); x=-.15+keys(b,[(112,0),(112.7,.5),(121,2.3),(124,3.3)]); y=-.35; w=wob(t*1.4)
        f.place((x,y,.16+.10*ss(b,112,113)),R(-90)); f.pose(pel=(0,.12,.52),lean=(.55,.08*w),head=(-.42,.1*w,.1*w),hl=(-.17,-.46,.98+.04*math.sin(t*7)),hr=(.17,-.46,.94+.04*math.sin(t*8+1)),fl=(-.10,-.24,.22+.03*w),fr=(.12,-.20,.16-.03*w),fpl=.5,fpr=.4)
        f.eye('E5',gain=.8+.2*math.sin(t*31)); f.cable([(x-.05,y+.25,.42),(x-.45,y+.32,.62+.05*w),(x-.85,y+.18,.70-.06*w),(x-1.15,y+.30,.86)],(-1,.1,.4))
        for i,(v,a,c,z,p,q) in enumerate(V_): v.location=(a+u*.22+.4*ss(b,112,113),c+.05*math.sin(t+i),z+.12*math.sin(u*.8+i)); v.rotation_euler=(p+u*p*.7,q+u*.6,u)
        c=cam((-.75-keys(b,[(112,0),(112.8,.45),(124,.66)]),-.62,.78),(x+.4,-.33,.62),32); shake(c,t,.012*(1-ss(b,112.5,115)))
    return up
SIT=dict(pel=(0,.06,.135),fl=(-.15,-.34,.075),fr=(.16,-.33,.075),kl=(-.5,-.2,1),kr=(.5,-.2,1),fpl=-.5,fpr=-.5)
@plan(12,124,132)
def p12():
    d=rue('rain',R(-16),cable=False); f=d['f']; dr=Drops(46,.013); v=vinyl((0,0,0)); area((.6,-1.6,.8),(0,0,.2),.6,'#c4d6ff',14)
    def up(t,b):
        meteo(d,t); u=ss(b,124,125.1)**1.6 if b<125.1 else 1; h=1.7*(1-(max(0,min(1,(b-124)/1.1)))**2); q=t-time_of(125.1); bo=.05*math.exp(-6*max(0,q))*abs(math.sin(14*q)) if q>0 else 0; f.place((0,.1,h+bo),R(-16))
        a=1-ss(b,125.1,126.4); f.pose(**SIT,hl=(-.28,-.02,.12+.8*a),hr=(.28,-.02,.12+.8*a),lean=(-.12+.25*ss(b,126,128),0),head=(-.15*a+.18*ss(b,127.5,129),.0-.55*ss(b,128.4,129.6),.05)); f.eye('E5',gain=.9 if int(t*9)%3 else .6); f.phones(R(10+8*(1-a)))
        f.cable([(.12,.42,.02+h),(.42,.30,.008+h),(.55,-.05,.008+h*1.3),(.75,-.35,.008+h*1.6)],(1,-.5,0)); dr.set(q,(0,.05,.03),.75,.95)
        w=max(0,t-time_of(125.6)); th=R(82)*(1-ss(w,.3,2.4)); r=.105; vz=max(0,.9*(1-w/.25)) if w<.25 else 0; pr=w*9+w*w*3.2
        v.location=(-.42+.04*math.cos(pr),-.42+.04*math.sin(pr),r*math.sin(th)+.004+vz); v.rotation_euler=(th,0,pr) if b>125.6 else (R(82),0,0)
        cam((-.30,-1.75,.13),(-.08,0,.31),33,5,(0,-.1,.3))
    return up
@plan(14,150,162)
def p14():
    d=decks(vin=True); d['f'].root.location.z=-9; [setattr(o,'hide_render',True) for o in d['f'].root.children_recursive+[d['f'].cab]+list(d['f'].plug.children)]
    F=friends(d['sofa']); bpy.context.scene.view_settings.exposure=1.5; C=V((.80,-3.05,1.05)); T=V((-1.50,-.55,.80)); a=math.atan2(-(T-C).x,(T-C).y); G=empty('G',C); G.rotation_euler.z=a
    wl=mat('murext','#1c2333',.9,bump=.3,bscale=20); fr=mat('cadre','#23160f',.6)
    for s in((1.6,.1,4,-1.45,.9,0),(1.6,.1,4,1.45,.9,0),(3,.1,1.4,0,.9,1.18),(3,.1,1.4,0,.9,-1.18)): box(s[:3],s[3:],wl,G,bev=0)
    for s in((.05,.08,.98,-.65,.86,0),(.05,.08,.98,.65,.86,0),(1.34,.08,.05,0,.86,.48),(1.34,.14,.06,0,.84,-.48)): box(s[:3],s[3:],fr,G,bev=.006)
    g=mat('vitre','#ffffff',0); nt=g.node_tree; nt.nodes.clear(); o=nt.nodes.new('ShaderNodeOutputMaterial'); mx=nt.nodes.new('ShaderNodeMixShader'); tr=nt.nodes.new('ShaderNodeBsdfTransparent'); gl=nt.nodes.new('ShaderNodeBsdfAnisotropic'); gl.inputs['Roughness'].default_value=.0; tr.inputs[0].default_value=(.85,.9,1,1); mx.inputs[0].default_value=.36
    nt.links.new(tr.outputs[0],mx.inputs[1]); nt.links.new(gl.outputs[0],mx.inputs[2]); nt.links.new(mx.outputs[0],o.inputs[0]); mesh('pane',[(-.65,.88,-.48),(.65,.88,-.48),(.65,.88,.48),(-.65,.88,.48)],[(0,1,2,3)],g,G)
    w=mat('eau','#ffffff',.0,trans=1); rn=random.Random(6); D=[(ball(r,(0,0,0),w,G,scale=(1,.35,1.3),n=12),rn.uniform(-.62,.62),rn.uniform(-.46,.46),rn.random()) for r in [rn.uniform(.002,.0085) for _ in range(130)]]
    f=Figure(cable=False); f.root.parent=G; f.place((-.06,-1.15,-.74),math.pi); f.phones(R(14)); f.pose()
    hl=bpy.data.lights.new('hl','AREA'); hl.energy=42; hl.size=.4; hl.color=lin('#a9c2ff')[:3]; ho=link(bpy.data.objects.new('hl',hl)); ho.parent=G; ho.visible_glossy=False; ho.location=(.75,-.45,.45); ho.rotation_euler=(V((-.06,-1.15,0))-V(ho.location)).to_track_quat('-Z','Y').to_euler()
    for o in bpy.data.objects:
        if o.type=='LIGHT': o.visible_glossy=False
    def up(t,b):
        for i,q in enumerate(F): n=nod(b-.06*i); q.pose(**{**SEAT,'hl':(-.16,-.28,.72+.05*n),'hr':(.16,-.28,.72+.05*n),'lean':(-.02+.08*n,.06*math.sin(math.pi*b/2+i))},head=(.2*n,.1,.1*math.sin(math.pi*b/2+i)))
        for o,x,z,p in D: dz=((t*.02*(1+4*(p>.8))+p)%1.0)*(.9 if p>.8 else .04); o.location=(x,.872,((z-dz+.46)%.92)-.46)
        f.pose(head=(.08*ss(b,154,157),-.05+.1*ss(b,150,160),.05),lean=(.06,0),hl=(-.12,-.26,.80),hr=(.12,-.26,.80)); f.eye('E6',gain=2.6); c=cam(C+V((0,0,.02)),T,36,5.6,C+(T-C)*.6)
        k=.10*ss(b,150,162); c.location=C+(T-C).normalized()*k
    return up
@plan(15,162,170)
def p15():
    d=living('warm'); torus(.285,.010,(.35,1.198,.60),mat('trace','#33457c',.95),rot=(R(90),0,0),a0=0,a1=math.pi); 
    for x in(-.285,.285): ball(.055,(.35+x,1.198,.58),mat('trace'),scale=(.6,.1,1))
    def up(t,b):
        spin(d,t); k=.25 if (int(t*12)*7919%11)<3 else .8; power(d,k,.55); camA()
    return up
@plan(16,170,184)
def p16():
    d=rue('rain',R(-6),dict(),'E6',phones=R(18)); f=d['f']; area((-.8,-1.2,1.1),(0,0,.75),.5,'#b9ccff',10); w=mat('larme','#dfeaff',.0,trans=1,emit=.45); o=ball(.0105,(0,0,0),w,f.hd,scale=(1,.55,1.35),n=16); tr=tube([(0,0,0)]*9,.003,mat('trainee','#5a1a28',.03,coat=1),f.hd,n=8)
    def up(t,b):
        meteo(d,t); k=keys(b,[(171.5,0),(174,.25),(177.2,.93),(178,1.0)]); D_=lambda k:(.140+.042*min(1,k*2.2)-.004*math.sin(k*7),-.108-.100*k); X,z=D_(k); fall=max(0,t-time_of(178)); o.location=(X,-.132,z-4.9*fall*fall); g=ss(b,171,172); o.scale=(g,.55*g,1.35*g)
        P=[(D_(k*j/8)[0],-.1235,D_(k*j/8)[1]) for j in range(9)]; q=1-ss(b,180.2,181.4); setverts(tr,sweep(P,[(.0035*g*q+1e-5,.0012)]*9,8)[0])
        a=ss(b,178.6,180)*(1-ss(b,182.6,184)); s=math.sin((b-180)*1.8)*.02 if b>180 else 0
        f.pose(head=(.10+.04*math.sin(t*.8),.05-.1*a,.09),lean=(.05,0),hr=mix((.22,-.05,.56),(.195+s,-.235,.945+.07*ss(b,180,181.2)-.07*ss(b,181.4,182.6)),a),er=(.8,.1,-.6),hl=(-.08,-.22,.62)); f.eye('E6',gain=1.1+.35*vox(t)); cam((-.12,-1.75+.15*ss(b,170,184),.80),(.02,0,.735),88,2.8,(.03,-.08,.72))
    return up
# ================================================= COUPLET 2
def parle(A,t,b,k=0):
    s,c=math.sin(math.pi*b/2+k),math.sin(math.pi*b/3+1+k); A.pose(pel=(0,.05,.19),lean=(.10+.05*s,.06*c),head=(.06*math.sin(math.pi*b),.25*c,.10*s),hl=(-.46-.10*max(0,s),-.30,.92+.20*s),hr=(.46+.10*max(0,c),-.30,.90+.22*c),el=(.8,.1,-.4),er=(.8,.1,-.4),fl=(-.25,.3,.08),fr=(.25,.3,.08))
def salonpale():
    d=living('pale'); vinyl((.36-.05,.25,.509),.105,'#101014'); A=adam(); A.place((.35,.70,0)); d['A']=A; bpy.context.scene.view_settings.exposure=1.25; return d
@plan(17,184,202)
def p17():
    d=salonpale(); d['top'].data.energy=60; area((.35,1.12,1.3),(.35,-2,.8),1.3,'#d6e2c8',34,.5)
    def up(t,b):
        parle(d['A'],t,b)
        if 192<=b<197: cam((1.5,-.75,.98),(.30,.62,.84),52,3.2,(.35,.6,.9))
        else: c=camA(); c.location.y+=.08*ss(b,184,202)
    return up
@plan(18,202,216)
def p18():
    d=salonpale(); F=friends(d['sofa'])
    def up(t,b):
        r=math.sin(t*1.3); k=int(b/1.5)%4
        F[0].pose(**{**SEAT,'lean':(-.22,.16+.015*r)},head=(.42+.03*r,.1,.42),hl=(-.16,-.22,.62),hr=(.2,-.2,.62)); F[1].pose(**{**SEAT,'lean':(-.10,0)},head=(-.10,-.55,0),hl=(-.14,-.26,.66),hr=(.14,-.26,.66))
        F[2].pose(**{**SEAT,'lean':(.12,0)},head=(.34,.0,.05*r),hl=(-.05,-.34,.92),hr=(-.02+.03*k,-.38,.98-.03*math.sin(math.pi*b)**2)); F[3].pose(**{**SEAT,'lean':(-.04,0)},head=(-.02,.0+.95*ss(b,206,208.5),0),hl=(-.16,-.28,.66),hr=(.18,-.26,.66)); parle(d['A'],t,b); travel(b,202,216)
    return up
def walk(f,c,s=.13,sad=1,**k):
    """Cycle de marche : c en cycles. Le pied d'appui recule linéairement."""
    F=[]
    for q,sg in((0,-1),(.5,1)):
        u=(c+q)%1
        if u<.6: y=-s+2*s*u/.6; z=0; p=0
        else: v=(u-.6)/.4; y=s-2*s*ss(v); z=.075*math.sin(math.pi*v); p=.5*math.sin(math.pi*v)
        F.append(((sg*.088,y,.09+z),p))
    w=math.sin(2*math.pi*c); f.pose(**{**dict(fl=F[0][0],fr=F[1][0],fpl=F[0][1],fpr=F[1][1],pel=(-.022*w,0,.505-.012*math.cos(4*math.pi*c)),lean=(.10*sad+.02,-.07*w),head=(.14*sad,0,.07*w)),**k})
    return 2*s/.6*f.root.scale[0]
@plan(19,216,232)
def p19():
    d=rue('rain',cable=True,phones=R(20)); f=d['f']; v=vinyl((0,0,0),.095); v.parent=f.root; v.scale=(1/.6,)*3; fill=area((.9,0,1.2),(-.4,0,.4),.7,'#a9c4ff',34)
    trail=[]
    def up(t,b):
        meteo(d,t); c=(b-216)/2.2; y=2.55-c*walk(f,c,hr=(.225,.02,.60+.0),hl=(-.21,-.03+.06*math.sin(2*math.pi*c),.55),head=(.20,.0+.10*math.sin(t*.6),.06*math.sin(2*math.pi*c))); f.place((-.35,y,0),0); f.eye('E7',gain=.8+.4*vox(t)); v.location=(.262,-.02,.66); v.rotation_euler=(0,R(84),0)
        W_=lambda q:.05*math.sin(q*6.0)+.03*math.sin(q*13); f.cable([(-.35,y+.16,.05)]+[(-.35+W_(y+.3*j),y+.12+.17*j,.0075) for j in range(1,6)],(.2,1,0)); fill.location=(.9,y-.4,1.2); look(fill,(-.35,y,.4))
        if 224<=b<228: cam((-.22,y-1.55,.30),(-.33,y,.47),45,3.5,(-.35,y-.1,.6))
        else: cam((1.22,y-.10,.50),(-.35,y+.12,.44),33,4.5,(-.35,y,.5))
    return up
def affiche(d,g):
    im=d._image; W_,H_=im.size; ink=(40,30,34)
    for i in range(0,H_,3): d.line([(0,i),(W_,i)],fill=tuple(int(c-g.uniform(0,7)) for c in(236,226,206)))
    j=lambda p:[(x+g.uniform(-3,3),y+g.uniform(-3,3)) for x,y in p]; o=headoutline(); s=860; cx,cy=W_/2,425
    for _ in range(3): d.line(j([(cx+x*s,cy-y*s) for x,y in o]+[(cx+o[0][0]*s,cy-o[0][1]*s)]),fill=(150,40,52),width=7)
    for sg in(-1,1):
        for _ in range(2): d.ellipse([cx+sg*94-42+g.uniform(-3,3),cy+56-42,cx+sg*94+42,cy+56+42+g.uniform(-3,3)],outline=ink,width=7)
    for _ in range(2):
        d.arc([cx-300,cy-250,cx+300,cy+260],195,345,fill=(200,96,30),width=14); d.line(j([(cx-70,cy+190),(cx-150,cy+330),(cx-120,cy+440),(cx+120,cy+440),(cx+150,cy+330),(cx+70,cy+190)]),fill=ink,width=7); d.line(j([(cx-60,cy+440),(cx-70,cy+560),(cx,cy+470),(cx+70,cy+560),(cx+60,cy+440)]),fill=ink,width=7)
    handtext(d,cx,48,'BOT RECHERCHÉ',70,ink,g,2)
@plan(20,232,242)
def p20():
    d=rue('rain',cable=False,phones=R(20)); f=d['f']; f.cab.hide_render=True; [setattr(o,'hide_render',True) for o in f.plug.children]; m=texmat('affiche',texture('affiche',affiche,(760,1000)),.75); bw=mat('palissade','#2c211b',.8,noise=.35,nscale=8,bump=.3,bscale=30); G=empty('pan',(-.20,-1.75,.70)); 
    for i in range(5): box((.115,.03,1.6),(-.33+.12*i,.03,0),bw,G,bev=.004)
    N=14; o=card(.33,.434,m,G,N,N); base=[v.co.copy() for v in o.data.vertices]; tp=mat('scotch','#e8b51e',.5,alpha=.92)
    for x,z,a in((-.15,.205,.7),(.15,.205,-.7),(-.15,-.205,-.7)): box((.075,.002,.024),(x,-.004,z),tp,G,bev=0,rot=(0,a,0))
    area((-.5,-2.7,1.3),(-.2,-1.75,.7),.5,'#dfe8ff',7); v=vinyl((0,0,0),.095); v.parent=f.root; v.scale=(1/.6,)*3
    def up(t,b):
        meteo(d,t); k=ss(b,233,241); a=(.5+.5*k)*(1+.18*math.sin(t*9))
        vs=[]
        for q in base: u=max(0,((q.x/.33+.5)+(.5-q.z/.434))-1.15+.45*(1-k))/.85; u=min(1,u); vs.append((q.x-.055*a*u*u,-.002-.13*a*u**1.6,q.z+.075*a*u*u))
        setverts(o,vs); c=(b-232)/2.2; x=1.15-1.75*(b-232)/10; f.place((x,-.35,0),R(-90)); walk(f,c*1.25,hr=(.225,.02,.60)); f.eye('E7'); v.location=(.262,-.02,.66); v.rotation_euler=(0,R(84),0); cam((.02,-2.78,.735),(-.045,-1.75,.735),46,2.0,(-.2,-1.76,.7))
    return up
@plan(21,242,250)
def p21():
    deskC(); mouse(); h=Hand()
    def up(t,b):
        u=((b-242)/4)%1; y=keys(u,[(0,.030),(.72,-.040),(.80,-.040),(1,.030)]); l=.020*ss(u,.74,.82)*(1-ss(u,.92,1)); h.set(idx=.10+l*8,mid=.08+l*8); h.root.location=(0,y,.002+l); h.root.rotation_euler=(.05*math.sin(2*math.pi*u),0,.05*math.sin(2*math.pi*u)); c=camC(); c.location.x-=.02*ss(b,242,250)
    return up
@plan(22,250,260)
def p22():
    f=macro(); ck=[o for o in bpy.data.objects if o.data and o.type=='MESH' and any(m and m.name.startswith('crack') for m in o.data.materials)]; m=mat('crack')
    def up(t,b): k=ss(b,252,259.5); dgain(f,'E7','E8',k,1+.55*k*hit(b*(1+ss(b,255,256)),4)); setemit(m,'#ff2a10',5*ss(b,255,259)); f.pose(head=(.06*k,0,-.0)); cam((f.p.x,f.p.y-.225+.02*k,f.p.z),f.p,100,16)
    return up
# ================================================= REFRAIN 2
FURY=dict(fl=(-.19,0,.09),fr=(.19,0,.09),pel=(0,0,.49))
@plan(23,260,278)
def p23():
    d=rue('storm',0,FURY,'E8'); f=d['f']; dr=Drops(40,.0055,'#c98a90'); k0=d['key'].data.energy; fl=area((-1.0,3,5),(0,0,.5),2,'#dfe6ff',0); area((-.8,-1.8,1.0),(0,0,.5),.6,'#ff8a7a',12); s=mat('sky')
    def up(t,b):
        meteo(d,t); n=nod(b); v=vox(t); e=0
        for x in(260,264.5,268,273,276): q=(b-x)*BEAT; e+=(math.exp(-7*q)*(1 if int(q*24)%3 else .35)) if q>=0 else 0
        fl.data.energy=900*e; bsdf(s).inputs['Emission Strength'].default_value=.55+2.2*e
        f.pose(**{**FURY,'pel':(0,0,.49-.03*n)},lean=(.16+.10*v,.05*math.sin(math.pi*b/2)),head=(-.05-.22*v+.12*n,.12*math.sin(math.pi*b/2),.05*math.sin(math.pi*b)),hl=(-.36,-.12-.1*v,.60+.14*v),hr=(.36,-.12-.1*v,.60+.14*v)); f.eye('E8',gain=.65+.6*v+.25*hit(b)); f.phones(R(16+3*n)); dr.set((b%1)*BEAT if (b%1)>.12 else -1,(0,-.13,.36),1.0,.5,.5)
        if 266<=b<270: c=cam((-.45,-1.15,.16),(.0,0,.60),35,4,(0,-.1,.6))
        elif 270<=b<274: c=cam((.28,-1.35,.74),(.0,0,.72),66,3.2,(0,-.1,.72))
        else: c=camB(.9*ss(b,258,280))
        shake(c,t,.010*(.4+v))
    return up
@plan(24,278,290)
def p24():
    d=decks(); f=d['f']; F=friends(d['sofa']); bpy.context.scene.view_settings.exposure=2.0; ch=mat('chips','#e8b04a',.7,noise=.2,nscale=30); G=random.Random(9); C=[]
    for i in range(46):
        r=.032; vs=[(0,0,0)]+[(r*math.cos(a),r*.8*math.sin(a),.010*math.cos(2*a)) for a in np.linspace(0,2*math.pi,13)[:-1]]; o=mesh('ch',vs,[(0,1+j,1+(j+1)%12) for j in range(12)],ch); C.append((o,G.uniform(-1.9,-.2),G.uniform(-1.6,.2),G.uniform(0,1),G.uniform(-1,1)))
    def up(t,b):
        spin(d,t); u=(t-time_of(278))*.5
        for i,q in enumerate(F): s=math.sin(t*2.2+i); q.pose(**{**SEAT,'lean':(-.10+.06*s,.08*math.sin(t*1.2+i))},head=(-.22+.08*s,.1,.14*math.sin(t*1.5+i)),hl=(-.30,-.22,1.0+.12*s) if i!=1 else (-.30,-.20,1.45+.08*s),hr=(.28,-.24,1.0-.1*s) if i!=1 else (.30,-.20,1.45-.05*s))
        for o,x,y,p,q in C: k=(u*.42+p)%1; o.location=(x+.08*math.sin(t+q*5),y,2.0-1.7*k); o.rotation_euler=(t*1.4*q+p*6,t+q*6,p*6)
        f.pose(**DECK,head=(.05*math.sin(t*2),-.6,.12*math.sin(t*1.4)),pel=(0,0,.52+.01*math.sin(t*3))); f.eye('E3',gain=1.2); travel(b,277,291)
    return up
@plan(25,290,306)
def p25():
    d0=deskC(); mouse(); h=Hand(); bpy.context.scene.view_settings.exposure=.3; ex=area((.35,.25,.22),(0,0,.02),.2,'#a8c4ff',2.2); un=area((.05,.25,-.4),(0,0,0),.3,'#9fc0ff',1.6); D=[o for o in bpy.data.objects if o.type=='MESH' and o.data.materials and o.data.materials[0] and o.data.materials[0].name in('desk','pad')]; gl=box((.8,.8,.006),(0,0,-.004),mat('verre','#a9c8d8',.02,alpha=.03),bev=0)
    def up(t,b):
        seg=0 if b<294 else 1 if b<299 else 2; s,c,e=((290,293,294),(294,298,299),(299,304.6,306))[seg]; i=keys(b,[(s-.6,.55),(s+(c-s)*.6,1.05),(c-.12*(1+seg),1.05),(c,-.05),(e,-.05)]); h.set(idx=i)
        for o in D: o.hide_render=seg==2
        gl.hide_render=seg!=2; un.hide_render=seg!=2
        if seg==0: cam((-.02,.34,.10),(-.008,.0,.038),70,8)
        elif seg==1: cam((-.34,.03,.055),(0,.012,.036),66,8)
        else: cam((-.10,.20,-.24),(-.005,.015,.01),52,11)
        c_=bpy.context.scene.camera; c_.data.lens*=1+.07*ss(b,s,e)
    return up
@plan(26,306,320)
def p26():
    d=rue('storm',0,FURY,'E9'); f=d['f']; s=mat('sky'); fl=area((-1.0,2,5),(0,0,.5),2,'#dfe6ff',0); area((0,0,.03),(0,0,1),.9,'#ff7a68',7); cp=mesh('ciel',[(-14,-14,9),(14,-14,9),(14,14,9),(-14,14,9)],[(0,1,2,3)],s)
    def up(t,b):
        meteo(d,t); v=vox(t); e=0
        for x in(307,311,315.5,318): q=(b-x)*BEAT; e+=(math.exp(-6*q)*(1 if int(q*24)%3 else .4)) if q>=0 else 0
        fl.data.energy=700*e; bsdf(s).inputs['Emission Strength'].default_value=.55+1.8*e; a=ss(b,306,309); w=.03*math.sin(t*9)
        f.pose(**FURY,lean=(-.16*a,.05*math.sin(t)),head=(-.42*a-.06*v,.1*math.sin(t*.9),.08*math.sin(t*1.3)),hl=mix((-.3,-.1,.6),(-.36+w,-.10,1.12),a),hr=mix((.3,-.1,.6),(.36-w,-.10,1.12),a),el=(1,.0,.3),er=(1,.0,.3)); j=math.sin(t*37)*math.sin(t*23); f.eye('E9','E2',abs(j)*.6,gain=.8+.4*v)
        k=ss(b,308,315); g=max(0,(b-315.5)*BEAT); f.ph.rotation_euler=(0,-R(18+34*k)-3*g,0); f.ph.location=(-.02-.10*k-.5*g,0,.0-.05*k-4*g*g); a=-1.1+2.3*(b-306)/14; r=1.15; cam((r*math.sin(a),-r*math.cos(a),.14),(0,0,.62),27,5.6,(0,0,.6))
    return up
# ================================================= PONT
def enceinte(loc,rz=0):
    e=empty('enc',loc); e.rotation_euler=(0,0,rz); b_=mat('vieux','#3a2a1f',.7,noise=.35,nscale=14,bump=.3,bscale=40); box((.44,.36,.52),(0,0,.26),b_,e,bev=.014); torus(.13,.012,(0,-.182,.24),mat('copper','#b87443',.3,metal=1),e,rot=(R(90),0,0)); cyl(.125,.01,(0,-.181,.24),mat('memb','#5b5b60',.7),e,rot=(R(90),0,0)); l=mat('diode','#ffffff',.4,emit=0); ball(.012,(.17,-.183,.46),l,e); return e,l
SLUMP=dict(SIT,hl=(-.26,-.10,.07),hr=(.26,-.10,.07),lean=(.30,.05),head=(.50,.1,.12))
@plan(28,332,346)
def p28():
    d=rue('rain',R(-20),SLUMP,'E10',cable=False,phones=R(18)); f=d['f']; e,l=enceinte((.62,1.9,0),-.2); f.cable([(.12,.35,.02),(.32,.25,.008),(.45,.6,.008),(.40,.95,.008)],(0,1,0))
    for o in bpy.data.objects:
        if o.type=='LIGHT' and o.name[:2]!='el': o.data.energy*=.16 if o.data.type=='SPOT' or o.data.color[2]>.5 else .5
    setemit(mat('lampc'),'#bcd2ff',.15); bsdf(mat('sky')).inputs['Emission Strength'].default_value=.22; world('#1a2740',.22); setemit(mat('winlit'),'#ffb14a',.0); d['lit'].data.energy=0; p=point((.80,1.65,.46),'#ffffff',0,.03)
    def up(t,b): meteo(d,t); d['rain'].o.scale.z=1; k=max(0,math.sin(math.pi*(b-333)/2))**3; setemit(l,'#ffffff',30*k); p.data.energy=3.5*k; c=cam((.0,-3.3+.25*ss(b,332,346),.50),(.10,0,.62),30); f.eye('E10')
    return up
@plan(30,358,368)
def p30():
    f=macro(); s=ball(.0016,(0,0,0),mat('etin','#ffffff',.3,emit=30),f.e,n=10); p=point((0,0,0),'#fff0d8',0,.004); m=mat('crack'); ck=[(.031,.041),(.027,.031),(.014,.027),(.016,.019),(.008,.010),(0,0)]
    A_=[(o,o.data.energy) for o in bpy.data.objects if o.type=='LIGHT' and o.data.type=='AREA']
    def up(t,b):
        k=keys(b,[(359,0),(363.4,1)]); q=smoothpath([(x,-.0095,z) for x,z in ck],60)[int(60*k)]; on=358.8<b<363.9; s.location=q+V((0,0,.0004*math.sin(t*50))); s.hide_render=not on; p.location=f.p+q+V((0,-.012,0)); p.data.energy=(.010+.006*math.sin(t*47))*on; setemit(m,'#ffd9a0',6*ss(b,359,362)*(1-ss(b,365,367)))
        g=ss(b,363.8,364.4); x=math.exp(-3.5*(b-364)*BEAT) if b>364 else 0; dgain(f,'E10','E11',g,1+1.6*x); 
        for o,e in A_: o.data.energy=e*(.25+.75*g)
        cam((f.p.x,f.p.y-.225-.02*x,f.p.z),f.p,100,16)
    return up
@plan(31,368,386)
def p31():
    world('#0a1226',.6); bpy.context.scene.view_settings.exposure=.9; box((60,60,.02),(0,14,-.01),mat('sol','#0c0e14',.35),bev=0); G=random.Random(4); wl=[mat('b%d'%i,c,.85) for i,c in enumerate(('#1c2233','#231f2b','#192130','#22242f'))]; dk=mat('vd','#05070c',.4)
    C=['#ffb14a','#ffd28a','#7dc4ff','#7dff9a','#ff7a5a','#ffa030']; W_=[[mat(f'v{k}{j}',c,.4,emit=0) for j,c in enumerate(C)] for k in range(5)]; cells={}
    for q in W_:
        for m in q: bsdf(m).inputs['Base Color'].default_value=(.004,.005,.008,1)
    def quad(x,y,z,w,h,ax,m): 
        v,f_=cells.setdefault(m.name,([],[])); n=len(v)
        v+= [(x-w/2,y,z),(x+w/2,y,z),(x+w/2,y,z+h),(x-w/2,y,z+h)] if ax==0 else [(x,y-w/2,z),(x,y+w/2,z),(x,y+w/2,z+h),(x,y-w/2,z+h)]; f_.append((n,n+1,n+2,n+3))
    for i in range(-7,8):
        for j in range(0,13):
            if i==0: continue
            x=i*2.5-(.15 if i>0 else -.15)+(-.6 if i>0 else .6); y=j*2.7-1; h=G.uniform(2.2,4.6)+(j>8)*G.uniform(0,2); box((1.9,2.1,h),(x,y,h/2),wl[G.randrange(4)],bev=0); box((.25,.25,.4),(x+G.uniform(-.6,.6),y+G.uniform(-.6,.6),h+.15),wl[0],bev=0)
            dist=math.hypot(x,y)
            for f_ in range(int(h/.85)):
                for q in(-.6,0,.6):
                    for ax in(0,1):
                        k=min(4,max(0,int(dist/5+G.uniform(-.7,.9)))); m=W_[k][G.randrange(6)] if G.random()<.62 else dk
                        if ax==0: quad(x+q,y-1.056,.35+f_*.85,.30,.42,0,m)
                        else: quad(x+(-.956 if x>0 else .956),y+q,.35+f_*.85,.30,.42,1,m)
            if G.random()<.8: k=min(4,int(dist/5)); quad(x+(-1.15 if x>0 else 1.15),y-1.3,.12,.10,.10,0,W_[k][G.randrange(6)])
    for n,(v,f_) in cells.items(): mesh('w',v,f_,bpy.data.materials[n],smooth=False)
    f=Figure(cable=False); f.phones(R(14)); f.place((0,-3.2,0),math.pi); f.pose(); area((0,-6,3),(0,-2,0),2,'#8fb0ff',60); mo=area((-14,30,22),(0,8,0),8,'#7f9fe0',5200)
    e,l=enceinte((.42,-2.9,0),.3); setemit(l,'#ffd9a0',14); point((.55,-3.15,.5),'#ffd9a0',2.5,.03)
    def up(t,b):
        for k in range(5):
            q=ss(b,370+3*k,370.7+3*k); 
            for m,c in zip(W_[k],C): setemit(m,c,(2.2+1.3*hit(b,3))*q)
        z=keys(b,[(368,0),(370,.03),(384,1),(386,1.04)]); f.pose(head=(-.12*ss(b,370,373),.3*math.sin((b-370)*.35),0),hl=(-.2,-.05,.56),hr=(.2,-.05,.56)); f.eye('E11'); cam((0,-5.0-1.4*z,.85+8.2*z),(0,-2.0+9*z,.75+.3*z),28)
    return up
@plan(32,386,396)
def p32():
    d=rue('rain',0,dict(),'E11',phones=R(18)); f=d['f']; bandouliere(f); dr=Drops(30,.007); G=random.Random(2); Lm=[mat('bk%d'%i,c,.4,emit=5) for i,c in enumerate(('#ffb14a','#7dc4ff','#7dff9a','#ff7a5a'))]
    for i in range(46): ball(G.uniform(.02,.045),(G.uniform(-1.9,1.9),G.uniform(3.5,8.5),G.uniform(.15,2.8)),Lm[i%4],n=10)
    area((-.7,-1.3,1.1),(0,0,.7),.5,'#dbe6ff',11)
    def up(t,b):
        meteo(d,t); a=ss(b,386.4,387.4)*(1-ss(b,389.6,390.6)); s=ss(b,387.6,389.2); g=ss(b,390.4,391.6); y=ss(b,391.8,392.2); f.phones(R(18)*(1-s)); q=.03*math.sin(t*30)*y
        f.pose(hl=mix((-.21,-.05,.56),(-.385,-.06,1.17+.03*s),a),hr=mix(mix((.21,-.05,.56),(.385,-.06,1.23-.03*s),a),(.20,-.30,.93+.02*y),g),el=(.9,.1,-.4),er=(.9,.1,-.5),head=(.10*(1-s)-.16*y+q*.4,0,.10*(1-s)),lean=(.02+.12*y,q*.3)); f.eye('E11',gain=.7+.9*y+.3*vox(t)*y); dr.set((t-time_of(392)) if b>392 else -1,(0,-.12,.62),1.1,.8,.5); c=cam((0,-1.9+.35*ss(b,386,396),.70),(0,0,.66),72,2.8,(0,-.1,.7)); shake(c,t,.008*y)
    return up
# ================================================= FINAL
def foule(n=30,seed=8,x=(-1.15,1.15),y0=.75,dy=.52):
    G=random.Random(seed); L=[]; K=['t','v','c','f','r','w','t','v','r','c','f','t','r']; cols=dict(t=['#a33a2c','#d8c9a4','#4f7f73','#c9c8c0'],v=['#3b5fa8','#a8452f','#4d7a4a'],c=['#2f7f86','#b8862c','#8a3a56'],f=['#c9b98f','#8fa9a0'],r=['#7a4a26','#3d5a50','#8c2f2a'])
    for i in range(n):
        row=i//5; X=x[0]+(x[1]-x[0])*((i%5)+.5*(row%2)+.25+G.uniform(-.15,.15))/5; Y=y0+row*dy+G.uniform(-.12,.12); k=K[(i*5+row)%len(K)]; rz=G.uniform(-.3,.3); c=G.choice(cols.get(k,[0])); u=k in 'tcfr'; z=0
        if u and row>0: bx=box((.34,.30,.24+.12*(row%3)),(X,Y,(.24+.12*(row%3))/2),mat('crate','#4d3a28',.8),bev=.01); z=.24+.12*(row%3)
        o={'t':lambda:toaster((X,Y,z),rz,c),'v':lambda:vacuum((X,Y,z),rz,c),'c':lambda:clock((X,Y,z),rz,c),'f':lambda:fan((X,Y,z),rz,c),'r':lambda:radio((X,Y,z),rz,c),'w':lambda:washer((X,Y,z),rz)}[k](); e=o[0] if isinstance(o,tuple) else o
        L.append(dict(k=k,e=e,x=o[1] if isinstance(o,tuple) else None,p=(X,Y,z),rz=rz,ph=G.random(),bx=bx if z else None,sc=G.uniform(1.0,1.45) if k in 'tcfr' else 1)); e.scale=(L[-1]['sc'],)*3
    return L
def anime(L,t,b,dy=0,amp=1):
    for q in L:
        n=nod(b+q['ph']*.12); s=math.sin(math.pi*b+q['ph']); X,Y,z=q['p']; q['e'].location=(X,Y+dy,z+amp*.045*(1-n)*(q['k'] not in 'vw')); q['e'].rotation_euler=(0,amp*.07*s*(1 if q['k']!='w' else .3),q['rz']+(.25*s if q['k']=='v' else 0))
        if q['bx']: q['bx'].location.y=Y+dy
        if q['k']=='t':
            for T in q['x']: T.location.z=.20+.13*amp*max(0,math.sin(math.pi*((b/2+q['ph'])%1)))**.7
        if q['k']=='f': q['x'].rotation_euler.y=t*20
def brume(n=5,y0=1.2,dy=1.1,a=.16):
    M=[]
    for i in range(n):
        m=mat('br%d'%i,'#a9b8d8',1,emit=.32,alpha=a); nt=m.node_tree; tc=nt.nodes.new('ShaderNodeTexCoord'); mp=nt.nodes.new('ShaderNodeMapping'); no=nt.nodes.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=.9; no.inputs['Detail'].default_value=3; r=nt.nodes.new('ShaderNodeMapRange'); r.inputs[1].default_value=.35; r.inputs[2].default_value=.75; r.inputs[4].default_value=a*2.2
        se=nt.nodes.new('ShaderNodeSeparateXYZ'); g=nt.nodes.new('ShaderNodeMapRange'); g.inputs[1].default_value=2.4; g.inputs[2].default_value=.1; mu=nt.nodes.new('ShaderNodeMath'); mu.operation='MULTIPLY'; Lk=nt.links; Lk.new(tc.outputs['Object'],mp.inputs[0]); Lk.new(mp.outputs[0],no.inputs['Vector']); Lk.new(no.outputs[0],r.inputs[0]); Lk.new(tc.outputs['Object'],se.inputs[0]); Lk.new(se.outputs[2],g.inputs[0]); Lk.new(r.outputs[0],mu.inputs[0]); Lk.new(g.outputs[0],mu.inputs[1]); Lk.new(mu.outputs[0],bsdf(m).inputs['Alpha'])
        o=mesh('br',[(-2,0,0),(2,0,0),(2,0,2.6),(-2,0,2.6)],[(0,1,2,3)],m); o.location=(0,y0+dy*i,0); o.visible_shadow=False; M.append((o,mp,i))
    def up(t,dy_=0):
        for o,mp,i in M: mp.inputs['Location'].default_value=(t*.09*(1 if i%2 else -1)+i,i,t*.03); o.location.y=y0+dy*i+dy_
    return up
def fete(E=1):
    return [point((x,y,1.7),c,E*34,.25) for x,y,c in((-1.2,1.6,'#ff5a8a'),(1.2,2.2,'#40c0ff'),(-1.0,3.6,'#ffb040'),(1.0,4.4,'#7dff9a'))]
@plan(33,396,412)
def p33():
    d=rue('after',0,dict(),'E11',phones=0,cable=False); f=d['f']; bandouliere(f); L=foule(35); br=brume(); pt=fete(); sm=Rain(260,(-1.6,1.6),(-2,3),4.2,.12); area((-.6,-2.2,1.2),(0,0,.5),.8,'#cfe0ff',16); v=hug(f); v.location=(.262,-.02,.66); v.rotation_euler=(0,R(84),0)
    def up(t,b):
        sm.set(t,4); c=(b-396)/2; s=walk(f,c,s=.15,sad=-.2,hr=(.225,.02,.60),hl=(-.23,-.05+.10*math.sin(2*math.pi*c),.58),head=(-.04,0,.03*math.sin(2*math.pi*c))); y=1.1-c*s*.62; f.place((0,y,0)); f.eye('E11',gain=.85+.3*hit(b)); anime(L,t,b,y,1); br(t,y)
        for i,p in enumerate(pt): p.data.energy=34*(.4+.8*hit(b+i/4,3)); p.location.y=(1.6,2.2,3.6,4.4)[i]+y
        if 404<=b<408: cam((-.40,y-1.25,.30),(.10,y+.4,.60),35,3.5,(0,y-.1,.65))
        elif b>=408: cam((1.05,y-.55,.26),(-.35,y+1.0,.42),24,5.6,(0,y+.2,.5))
        else: cam((0,-2.35,.30),(0,1.2,.68),38,6,(0,y,.6))
    return up
def panneau(txt):
    def f(d,g):
        W_,H_=d._image.size; [handtext(d,W_/2,H_*(.5-.21*len(txt))+i*H_*.42,l,int(min(H_*.30,W_*1.35/len(l))),(30,24,28),g,3) for i,l in enumerate(txt)]
    return f
@plan(34,412,428)
def p34():
    d=street('after'); br=brume(3,1.6,1.2,.12); T,ts=toaster((0,0,0),.12); C=clock((3-3,0,0),0); Fa,bl=fan((0,0,0),R(62)); S=[]; L=foule(20,3,(-1.2,1.2),1.0); pt=fete(.9); area((-.6,-1.4,1.2),(0,0,.4),.6,'#ffe6cc',9)
    fl=card(.62,.40,mat('drapeau','#d8902a',.85),None,24,8); fb=[q.co.copy() for q in fl.data.vertices]; pole=tube([(0,0,0),(0,0,1.0)],.010,mat('alu','#a9abb0',.3,metal=1))
    for i,(tx,x,z) in enumerate(((['RENDEZ','LA MUSIQUE'],-.62,.92),(['LE MUTE','EXISTE'],.05,1.10),(['BAISSEZ,','NE KICKEZ PAS'],.70,.90))):
        e=empty('pc',(x,.55,z)); card(.60,.34,texmat('pc%d'%i,texture('pancarte%d'%i,panneau(tx),(900,510)),.8),e); box((.60,.012,.34),(0,.008,0),mat('dosc','#cbbfa8',.9),e,bev=0); box((.03,.02,1.1),(0,.022,-.55),mat('bois2','#8a6238',.7),e,bev=.003); S.append((e,x,z))
    H=lambda e:[e]+list(e.children_recursive); g=[H(T),H(C),H(Fa)+[fl,pole],[o for e,_,_ in S for o in H(e)]]; av=[toaster((-.55,.25,0),.3,'#d8c9a4'),clock((.62,.20,0),-.2,'#b8862c'),radio((.05,.10,0),0,'#3d5a50')]; g[3]+=[o for a in av for o in H(a[0] if isinstance(a,tuple) else a)]
    def up(t,b):
        k=min(3,int((b-412)//4)); u=b-412-4*k
        for i,G_ in enumerate(g):
            for o in G_: o.hide_render=i!=k
        anime(L,t,b); br(t); 
        for i,p in enumerate(pt): p.data.energy=30*(.4+.8*hit(b+i/4,3))
        if k==0:
            for i,q in enumerate(ts): h=(b%2)*BEAT; q.location.z=.20+max(0,1.75*h-3.6*h*h); q.rotation_euler=(0,.5*h*(1 if i else -1),0)
            T.location.z=.02*math.exp(-6*(b%2)*BEAT); cam((-.22,-.92,.30),(0,0,.27),44,4,(0,-.1,.2))
        elif k==1: a=1+u*.25; C.location=(.006*math.sin(t*83)*a,0,.004*abs(math.sin(t*61))*a); C.rotation_euler=(0,.07*math.sin(t*71)*a,.05*math.sin(t*47)); cam((.10,-.62+.10*u/4,.15),(0,0,.14),62,4,(0,-.04,.12))
        elif k==2:
            bl.rotation_euler.y=t*23; Fa.location=(-.42,-.18,.12); pole.location=(-.10,.05,0); vs=[]
            for q in fb: x=q.x+.31; a=x/.62; vs.append((x*.96,.07*a*math.sin(x*13-t*13)+.02*a*math.sin(q.z*20+t*9),q.z+.02*a*math.sin(x*9-t*11)-.03*a*a))
            setverts(fl,vs); fl.location=(-.09,.05,.78); cam((.08,-1.45,.34),(.0,0,.56),36,4.5,(-.1,0,.6))
        else:
            for i,(e,x,z) in enumerate(S): r=ss(u,.1+.5*i,.9+.5*i); e.location.z=z-1.0*(1-r)+.05*(1-nod(b+i*.1)); e.rotation_euler=(0,.09*math.sin(math.pi*b/1+i),0)
            cam((.05,-1.95,.72),(.05,.4,.82),35,5.6,(.05,.55,.95))
    return up
@plan(35,428,444)
def p35():
    d=rue('after',0,dict(),'E11',phones=0); f=d['f']; bandouliere(f); d['rain']=Rain(); d['sp']=Splash(); L=foule(40); br=brume(5,1.3,1.0,.13); pt=fete(1.2); area((-.8,-1.8,1.1),(0,0,.5),.7,'#ffe2cc',14); rm=rainm(); v=vinyl((0,0,0),.095); v.parent=f.root; v.scale=(1/.6,)*3
    def up(t,b):
        a=1-ss(b,428.5,432.5); bsdf(rm).inputs['Alpha'].default_value=.30*a; d['rain'].o.hide_render=d['sp'].o.hide_render=a<=.01; meteo(d,t); anime(L,t,b); br(t); n=nod(b); w=vox(t); s=math.sin(math.pi*b/2)
        f.pose(pel=(.02*s,0,.51-.025*n),lean=(.05-.10*w,.07*s),head=(-.12*w+.08*n,.12*s,.05*math.sin(math.pi*b)),hl=mix((-.30,-.18,.70),(-.36,-.20,1.12),.5+.5*s),hr=(.225,.0,.62),fl=(-.13,0,.09),fr=(.13,0,.09)); v.location=(.262,-.02,.68); v.rotation_euler=(0,R(84),0); f.eye('E11',gain=.65+.6*w+.2*hit(b))
        for i,p in enumerate(pt): p.data.energy=42*(.4+.8*hit(b+i/4,3))
        if 434<=b<437: cam((.62,-1.25,.42),(-.05,.35,.62),35,3.5,(0,-.1,.65))
        elif 437<=b<440: cam((-1.05,-.35,.95),(.35,1.6,.35),26,8)
        else: camB(.75*ss(b,426,446))
    return up
@plan(36,444,456)
def p36():
    f=macro(); S=['E2','E3','E4','E5','E6','E8','E10','E11']
    def up(t,b):
        u=b-444; i=int(u) if u<6 else 6+int((u-6)*2) if u<8 else 10+int((u-8)*3) if u<10 else 16+int((u-10)*6); f.eye(S[i%8],gain=.62); f.el.energy*=.35; k=(u%1 if u<6 else 0); cam((f.p.x,f.p.y-.225+.012*k,f.p.z),f.p,100,16)
    return up
@plan(37,456,470)
def p37():
    world('#0a1020',.4); bpy.context.scene.view_settings.exposure=1.4; w=mat('wall','#1b2a52',.85,bump=.05,bscale=60); tr=mat('trim','#0e1730',.6)
    for s in((3,.1,1.02,0,0,.51),(3,.1,1,0,0,2.75),(1,.1,1.4,-1.2,0,1.6),(1,.1,1.4,1.2,0,1.6)): box(s[:3],s[3:],w,bev=0)
    box((1.6,.26,.04),(0,-.08,1.03),tr,bev=.006); box((.04,.06,1.24),(-.70,0,1.65),tr,bev=.004); box((.04,.06,1.24),(.70,0,1.65),tr,bev=.004); box((.022,.04,1.24),(.24,0,1.65),tr,bev=.004)
    g=mat('vitre','#ffffff',0); nt=g.node_tree; nt.nodes.clear(); o=nt.nodes.new('ShaderNodeOutputMaterial'); mx=nt.nodes.new('ShaderNodeMixShader'); T=nt.nodes.new('ShaderNodeBsdfTransparent'); gl=nt.nodes.new('ShaderNodeBsdfAnisotropic'); gl.inputs['Roughness'].default_value=.03; mx.inputs[0].default_value=.34; nt.links.new(T.outputs[0],mx.inputs[1]); nt.links.new(gl.outputs[0],mx.inputs[2]); nt.links.new(mx.outputs[0],o.inputs[0]); mesh('pane',[(-.7,.01,1.03),(.7,.01,1.03),(.7,.01,2.25),(-.7,.01,2.25)],[(0,1,2,3)],g)
    G=random.Random(3); C=['#ffb14a','#ff5a8a','#7dc4ff','#7dff9a','#ff7a5a','#ffe08a']; M=[mat('lu%d'%i,c,.4,emit=6) for i,c in enumerate(C)]; L=[]
    for i in range(230): y=G.uniform(3,11); L.append((ball(G.uniform(.012,.03)*y/4,(0,0,0),M[i%6],n=8),G.uniform(-.55,.55)*y,y,1.45-.16*y+G.uniform(0,.9)*(1 if G.random()<.35 else .35),G.random()))
    A=adam(); A.place((-.16,-.62,0),math.pi); gls=empty('verre',(.42,-.10,1.05)); vm=mat('verrem','#eaf4ff',.0,trans=1); lathe([(.026,.0),(.030,.004),(.034,.10),(.0325,.10),(.0285,.006),(0,.006)],vm,parent=gls); wt=mesh('eau',[(0,0,0)]*(1+24*5),[(0,1+j,1+(j+1)%24) for j in range(24)]+[(1+24*k+j,1+24*(k+1)+j,1+24*(k+1)+(j+1)%24,1+24*k+(j+1)%24) for k in range(4) for j in range(24)],mat('eau2','#bfe0ff',.02,trans=.6,emit=.05),gls)
    pl=[point((x,1.2,1.7),c,0,.2) for x,c in((-.6,'#ff5a8a'),(.1,'#ffb040'),(.7,'#40c0ff'))]; area((-1.2,-2.2,2.2),(-.1,-.6,1.4),.7,'#7f9fe0',20).visible_glossy=False; area((.55,-.12,1.35),(-.16,-.55,1.50),.3,'#ffc890',9).visible_glossy=False; area((.9,-.5,1.5),(.42,-.1,1.1),.2,'#cfe0ff',1.5)
    def up(t,b):
        for o,x,y,z,p in L: o.location=(x+.05*math.sin(math.pi*b+p*6),y,z+.10*abs(math.sin(math.pi*b+p)))
        for i,p in enumerate(pl): p.data.energy=26*(.35+.8*hit(b+i/3,3))
        h=hit(b,4); vs=[(0,0,.072+.004*h*math.sin(t*60))]
        for k in range(1,6):
            r=.0305*k/5; vs+=[(r*math.cos(2*math.pi*j/24),r*math.sin(2*math.pi*j/24),.072+.0035*h*math.sin(k*2.6-t*50)) for j in range(24)]
        setverts(wt,vs); gls.location.x=.42+.0012*h*math.sin(t*90)
        d_=ss(b,464,468); A.pose(head=(.05+.30*d_,.12*math.sin(b*.3),.06*d_),lean=(.02+.10*d_,0),hl=(-.23,-.05,.80-.03*d_),hr=(.24,-.05,.80-.03*d_),pel=(0,0,.80-.02*d_))
        if b<460: cam((.30,-2.35,1.55),(.0,0,1.48),42,5.6,(-.16,-.62,1.5))
        elif b<462.5: cam((.56,-.62,1.20),(.40,0,1.115),62,3.5,(.42,-.1,1.1))
        else: cam((.62,-1.28,1.58),(-.02,.35,1.52),42,4,(-.05,.55,1.55))
    return up
@plan(38,470,480)
def p38():
    k,fl=deskC(); mouse(); h=Hand(); w=area((-.10,.55,.32),(0,0,.02),.5,'#ffa544',0,.3); w2=area((.45,-.1,.35),(0,0,.02),.3,'#ffc080',0); a0,b0=k.data.energy,fl.data.energy
    def dr(d,g): W_,H_=d._image.size; d.rectangle([0,0,W_,H_],fill=(0,0,0)); d.rounded_rectangle([14,14,W_-14,H_-14],60,fill=(120,170,255)); F=ImageFont.truetype(FONT,84); d.text((W_/2,H_/2),'INVITER',font=F,fill=(8,14,30),anchor='mm')
    m=texmat('bouton',texture('inviter',dr,(560,180)),.6,1.0); c=card(.070,.0225,m); c.location=(-.084,-.018,.0030); c.rotation_euler=(-R(90),0,-2.39); nt=m.node_tree; im=next(n for n in nt.nodes if n.type=='TEX_IMAGE'); bw=nt.nodes.new('ShaderNodeRGBToBW'); nt.links.new(im.outputs[0],bw.inputs[0]); mr=nt.nodes.new('ShaderNodeMapRange'); mr.inputs[2].default_value=.05; mr.inputs[4].default_value=.8; nt.links.new(bw.outputs[0],mr.inputs[0]); nt.links.new(mr.outputs[0],bsdf(m).inputs['Alpha'])
    def up(t,b):
        T=.0016*math.sin(t*47)*(1-ss(b,474.5,475.4)); y=keys(b,[(470,0),(471.4,.0),(472.6,-.055),(473.2,-.055),(474.8,0)]); z=keys(b,[(470,.016),(472,.026),(473.4,.028),(474.9,.002),(475.2,0)]); h.set(idx=keys(b,[(470,.5),(473,.7),(475.3,.55),(475.9,.5),(476,-.05),(477,-.03),(478,.05)])); h.root.location=(T,y+T*.6,z+abs(T)); h.root.rotation_euler=(T*6,T*5,0)
        q=ss(b,476,477.4); k.data.energy=a0*(1-q); fl.data.energy=b0*(1-q); w.data.energy=15*q; w2.data.energy=4*q; bsdf(m).inputs['Emission Strength'].default_value=1.0+1.6*(math.exp(-4*(b-476)*BEAT) if b>476 else 0); c.hide_render=b>478.6; camC()
    return up
# ================================================= OUTRO
_decks=decks
def matin(vin=False):
    d=_decks('dawn',vin=vin); G=random.Random(12)
    for i in range(13):
        c=['#c23a2e','#e8e2d6','#3b5fa8'][i%3]; x,y=G.uniform(-1.1,1.9),G.uniform(-2.0,-.25); a=i%4!=0; lathe([(.026,0),(.036,.095),(.034,.095),(.024,.004),(0,.004)],mat('gob'+c,c,.5),(x,y,.040 if a else .013),rot=(R(90),0,G.uniform(0,6)) if a else (0,0,0),n=20)
    toaster((-.62,-1.12,.315),.4); ck=clock((1.35,-.9,.012),-.5)
    for i in range(24): c=mat('conf%d'%(i%4),['#ffb040','#ff5a8a','#40c0ff','#7dff9a'][i%4],.7); box((.03,.012,.001),(G.uniform(-1.4,1.9),G.uniform(-2.4,-.1),.014),c,bev=0,rot=(0,0,G.uniform(0,3)))
    return d
@plan(40,496,508)
def p40():
    d=matin(); f=d['f']; v=vinyl((0,0,0)); v.scale=(.95,)*3; po=mat('poch','#c9a36a',.85,noise=.08); S=empty('poch'); box((.225,.004,.225),(0,-.004,0),po,S,bev=.001); box((.225,.004,.225),(0,.006,0),po,S,bev=.001); torus(.06,.004,(0,-.0065,0),mat('burnt','#b8501c',.42),S,rot=(R(90),0,0)); du=Dust(140,((-1.6,1.4),(-1.6,.6),(.2,2.0)),.003,'#ffd9a0',1.0)
    def up(t,b):
        du.set(t); k=ss(b,498.5,502); c=V((.35-.03,.32,.545)); S.location=c; S.rotation_euler=(R(-42),0,0); u=V((0,math.sin(R(42)),math.cos(R(42)))); v.location=c+u*(.19*(1-k)+.012); v.rotation_euler=(R(48),0,0); a=ss(b,502.4,503.4); pt=max(0,math.sin(math.pi*(b-503.2)))*(b>503.2)*(b<506.4)
        f.pose(hl=(-.27,-.36,.84),hr=mix((.13,-.24-.10*k,1.20-.22*k),(-.02,-.52,.90+.07*(1-pt)),a),el=(.8,.2,-.3),er=(.8,.2,-.2),lean=(.10,0),head=(.16,-.05,.07*math.sin(t*.9)),pel=(-.02,0,.52)); f.eye('E13',gain=.8+.15*math.sin(t*1.4)); f.phones(R(9))
        if b<502: camW()
        else: cam((.62,-1.15,.86),(.33,.45,.66),50,3.5,(.33,.36,.68))
    return up
@plan(41,508,520)
def p41():
    global decks; o=decks
    def dk(mode='warm',vin=True,**k): return matin(vin=False)
    decks=dk
    try: return ombre('dawn',508,520,514.5)
    finally: decks=o
@plan(42,520,532)
def p42():
    f=macro(); w=area((-.5,-1.2,1.0),(0,0,.76),.5,'#ffbe78',9); world('#3a2c22',.5)
    def up(t,b):
        x=keys(b,[(520,0),(521.2,.0),(522.2,.34),(525,.34),(528,0)]); k=ss(b,528.6,530); f.pose(head=(0,.22*x/.34,0)); bpy.context.view_layer.update(); f.eye('E13','E4',k,gain=.62+.5*k,look=(x*.55*(1-k),0)); f.el.energy=0; cam((f.p.x,f.p.y-.225,f.p.z),f.p,100,16)
    return up
@plan(43,532,540)
def p43(): return lambda t,b:'noir'
if __name__=='__main__':
    st=int(sys.argv[3]) if len(sys.argv)>3 else None; w=int(sys.argv[4]) if len(sys.argv)>4 else W; part=tuple(map(int,sys.argv[5].split('/'))) if len(sys.argv)>5 else (0,1)
    for n in map(int,sys.argv[1].split(',')): run(n,sys.argv[2],st or None,w,w*9//16,part=part)
