"""Décors et accessoires."""
from core import *
from figure import Figure,R
rnd=random.Random(7)
def link(o): bpy.context.scene.collection.objects.link(o); return o
def vinyl(loc,r=.105,col='#b0121c',rot=(0,0,0),parent=None,trans=0):
    e=empty('vinyl',loc,parent); e.rotation_euler=rot
    m=mat('vin'+col,col,.22,coat=.4); cyl(r,.003,(0,0,0),m,e,bev=.0008,n=72)
    for i in range(9): torus(r*(.42+.06*i),.0007,(0,0,.0014),m,e,n=72,k=5)
    cyl(r*.34,.0036,(0,0,0),mat('vlab','#e6d2b4',.8),e,bev=.0004); cyl(r*.03,.0040,(0,0,0),mat('ink','#1c060b',.5),e,bev=.0002)
    box((r*.30,r*.03,.0002),(r*.16,0,.0020),mat('ink'),e,bev=0); return e
def turntable(loc,parent=None,red=False):
    e=empty('tt',loc,parent); d=mat('ttb','#16171b',.45); a=mat('alu','#a9abb0',.3,metal=1)
    box((.36,.29,.05),(0,0,.025),d,e,bev=.008); cyl(.125,.014,(-.04,0,.057),a,e); e['plat']=1
    pl=empty('plat',(-.04,0,.0665),e); cyl(.119,.004,(0,0,0),mat('felt','#26262b',.95),pl,bev=.001)
    box((.006,.05,.0006),(0,.09,.0024),mat('mark','#8d8f96',.6),pl,bev=0)
    cyl(.022,.022,(.135,.095,.06),a,e); tube([(.135,.095,.078),(.135,.02,.080),(.128,-.05,.078),(.085,-.085,.073)],.0045,a,e); box((.018,.03,.010),(.078,-.092,.072),d,e,bev=.003,rot=(0,0,-.9))
    cyl(.012,.012,(.14,-.10,.055),mat('led_amb','#ffa030',.4,emit=2),e); e2=pl
    return e,pl
def djtable(loc,h=.42,power=True):
    """h: table un peu trop haute pour le héros (0,9 m)."""
    e=empty('table',loc); w=mat('wood','#3a2116',.45,noise=.35,nscale=6)
    box((1.25,.46,.035),(0,0,h),w,e,bev=.008); box((1.17,.03,h-.05),(0,-.17,h/2),mat('panel','#1a2036',.6),e,bev=.004)
    for x in(-.58,.58): box((.05,.40,h),(x,0,h/2),w,e,bev=.006)
    for i in range(9): box((.004,.004,h-.12),(-.48+.12*i,-.188,h/2),mat('slat','#0e1324',.5),e,bev=0)
    z=h+.018; a,pa=turntable((-.32,0,z),e); b,pb=turntable((.34,0,z),e)
    mx=empty('mixer',(0.01,0,z),e); box((.24,.29,.06),(0,0,.03),mat('mix','#1d1e24',.4),mx,bev=.008)
    for i in range(4):
        for j in range(3): cyl(.011,.016,(-.08+.053*i,.02+.045*j,.068),mat('alu','#a9abb0',.3,metal=1),mx)
        box((.005,.09,.001),(-.08+.053*i,-.07,.061),mat('ink','#050505',.5),mx,bev=0); box((.02,.012,.012),(-.08+.053*i,-.09+.02*(i*7%3),.066),mat('knob','#d8d4cc',.5),mx,bev=.003)
    if power:
        for i in range(8): box((.008,.008,.003),(.108,-.04+.02*i,.061),mat('led_g','#ffa030' ,.4,emit=3) if i<6 else mat('led_r','#ff3020',.4,emit=3),mx,bev=0)
    return dict(root=e,pa=pa,pb=pb,z=z,mixer=mx)
def socket(loc,rot=(0,0,0)):
    e=empty('socket',loc); e.rotation_euler=rot; box((.09,.012,.09),(0,0,0),mat('plate','#d9d3c6',.4),e,bev=.004); cyl(.026,.006,(0,-.006,0),mat('sock2','#b5afa2',.4),e,rot=(R(90),0,0)); cyl(.007,.008,(0,-.007,0),mat('ink','#050505',.5),e,rot=(R(90),0,0)); return e
def sofa(loc,rz=0,col='#4a2f2a'):
    e=empty('sofa',loc); e.rotation_euler=(0,0,rz); m=mat('sofa',col,.85,bump=.15,bscale=130,sheen=.3)
    box((2.55,.86,.20),(0,0,.20),m,e,bev=.05); box((2.55,.24,.62),(0,.36,.50),m,e,bev=.09,rot=(-.10,0,0),seg=5)
    for x in(-1.30,1.30): box((.22,.90,.46),(x,0,.32),m,e,bev=.09,seg=5)
    for i in range(4): box((.585,.66,.17),(-.888+.592*i,-.10,.37),m,e,bev=.055,seg=5); box((.575,.17,.42),(-.888+.592*i,.22,.63),m,e,bev=.07,rot=(-.14,0,0),seg=5)
    for x in(-1.15,1.15):
        for y in(-.32,.32): cyl(.025,.10,(x,y,.05),mat('wood'),e)
    return e
def neon(pts,col,st,r=.012,n=48,name='neon'):
    m=mat(name,col,.3,emit=st); o=tube(smoothpath(pts,n),r,m,n=10,name=name); return o,m
def living(mode='warm',door=0.0):
    """Salon. mode: warm / pale / dawn / dark. Caméra A vers +Y ; canapé à gauche ; porte à droite."""
    d=dict(mode=mode)
    fl=mat('floor','#4a2d1e',.38,noise=.30,nscale=2.5,coat=.1)
    for i in range(24):
        for j in range(3): box((.205,1.98,.02),(-2.4+.21*i,-3.6+2*j+(i%2)*.7,-.01),mat('fl%d'%((i*5+j*3)%4),['#4a2d1e','#432818','#523322','#3e2517'][(i*5+j*3)%4],.4,noise=.25,nscale=4,coat=.1),bev=.003)
    wall=mat('wall','#1b2a52',.85,bump=.05,bscale=60)
    box((5.2,.1,2.9),(0,1.25,1.45),wall,bev=0); box((.1,6,2.9),(-2.55,-1.7,1.45),wall,bev=0)
    # mur droit, avec porte y in [-.75,.15]
    box((.1,1.1,2.9),(2.55,.70,1.45),wall,bev=0); box((.1,3.9,2.9),(2.55,-2.7,1.45),wall,bev=0); box((.1,.9,.85),(2.55,-.30,2.475),wall,bev=0)
    tr=mat('trim','#0e1730',.6)
    box((5.1,.03,.12),(0,1.19,.06),tr,bev=.006); box((.03,6,.12),(-2.49,-1.7,.06),tr,bev=.006)
    for y in(-.77,.17): box((.14,.06,2.08),(2.53,y,1.04),tr,bev=.006)
    box((.14,1.0,.06),(2.53,-.30,2.08),tr,bev=.006)
    dr=empty('door',(2.50,.14,0)); box((.045,.88,2.03),(0,-.44,1.02),mat('doorm','#22315c',.6),dr,bev=.006); ball(.028,(-.05,-.80,1.0),mat('alu','#a9abb0',.3,metal=1),dr); dr.rotation_euler=(0,0,-door); d['door']=dr
    cw=mat('corr','#dfe4ea',.8); box((3,.1,2.9),(4.1,.35,1.45),cw,bev=0); box((3,.1,2.9),(4.1,-.95,1.45),cw,bev=0); box((3,1.3,.02),(4.1,-.3,-.01),cw,bev=0); box((.1,1.3,2.9),(5.6,-.3,1.45),cw,bev=0)
    # fenêtre, mur de gauche
    wy=-.35; box((.06,1.25,1.15),(-2.51,wy,1.55),tr,bev=.01)
    d['winm']=mat('winpane',{'warm':'#17305e','dark':'#17305e','pale':'#9aa59c','dawn':'#ffcf8a'}[mode],.3,emit={'warm':.5,'dark':.6,'pale':.8,'dawn':3.5}[mode])
    for y in(-.28,.28): 
        for z in(-.25,.25): box((.02,.52,.46),(-2.475,wy+y,1.55+z),d['winm'],bev=0)
    # néons
    on={'warm':1,'dark':.0,'pale':0,'dawn':.12}[mode]
    arc=[(.35+.66*math.cos(a),1.165,.50+.62*math.sin(a)) for a in np.linspace(.12,math.pi-.12,14)]
    d['n1'],d['n1m']=neon(arc,'#ff9320',4*on+.03,.014,name='neonA'); d['n2'],d['n2m']=neon([(-2.3,1.165,2.45),(-1.2,1.165,2.45),(1.2,1.165,2.45),(2.3,1.165,2.45)],'#2f6bff',7*on+.03,.012,name='neonB')
    d['l1']=area((0,.95,1.45),(0,-2,.6),1.5,'#ffb46a',10*on,.4); d['l2']=area((0,.6,2.6),(0,-.8,0),3.2,'#3564ff',45*on+(.0),.5)
    d['tbl']=djtable((.35,.25,0),power=mode!='pale'); d['sock']=socket((1.26,1.19,.46))
    d['sofa']=sofa((-1.72,-.62,0),R(62)); rug=mat('rug','#6a2b2b',.98,bump=.4,bscale=200); cyl(.95,.012,(-.45,-1.1,.006),rug,bev=.004,n=64); torus(.88,.004,(-.45,-1.1,.012),mat('rug2','#c08a4a',.95),n=64)
    lt=mat('wood'); cyl(.30,.03,(-.62,-1.12,.30),lt); cyl(.03,.28,(-.62,-1.12,.15),lt); cyl(.15,.015,(-.62,-1.12,.012),lt)
    # étagère de disques et enceintes
    for x in(-.62,1.62):
        box((.30,.28,.62),(x-.02 if x>0 else x,.95,.33),mat('spk','#14151a',.5),bev=.012)
        for z,r in((.22,.10),(.46,.055)): torus(r,.008,(x-.02 if x>0 else x,.805,z),mat('copper','#b87443',.3,metal=1),rot=(R(90),0,0)); cyl(r*.95,.01,(x-.02 if x>0 else x,.808,z),mat('memb','#5b5b60',.7),rot=(R(90),0,0))
    if mode=='pale': d['top']=area((0,-1,2.8),(0,-1,0),2.6,'#dfe8c8',95,1.6); area((0,-4.5,1.8),(0,0,.6),2.5,'#c9d6c4',14); world('#6c766c',.18)
    elif mode=='dawn': 
        s=bpy.data.lights.new('sun','SPOT'); s.energy=1500; s.color=lin('#ffb35a')[:3]; s.spot_size=R(60); s.shadow_soft_size=.12; o=link(bpy.data.objects.new('sun',s)); o.location=(-2.35,-1.9,2.5); look(o,(.8,.7,.2)); d['sun']=o
        area((-2.3,-.35,1.6),(0,0,.4),1.2,'#ffc27a',45); area((0,-4,2),(0,0,.5),3,'#a9c4e8',22); world('#7f93b8',.22)
    elif mode=='dark':
        s=bpy.data.lights.new('ray','SPOT'); s.energy=420; s.color=lin('#4f86ff')[:3]; s.spot_size=R(38); s.spot_blend=.5; o=link(bpy.data.objects.new('ray',s)); o.location=(-2.3,-1.6,2.6); look(o,(.45,.35,.4)); d['ray']=o; world('#0b1430',.5)
    else: area((-.6,-3.4,2.2),(0,0,.5),2.2,'#ffe6d8',46); area((1.5,-1.0,1.7),(.3,.5,.6),.7,'#ffd2a8',9); world('#101b3c',.35)
    bpy.context.scene.view_settings.exposure={'warm':1.25,'dark':.9,'pale':1.0,'dawn':.5}[mode]
    return d
def sky(mode):
    c={'storm':('#1a0508','#7a1f22'),'after':('#1b2a4a','#c0703a'),'rain':('#0a1120','#2c4468')}[mode]; m=mat('sky','#000000',1)
    nt=m.node_tree; tc=nt.nodes.new('ShaderNodeTexCoord'); n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=.55; n.inputs['Detail'].default_value=5; r=nt.nodes.new('ShaderNodeValToRGB')
    r.color_ramp.elements[0].position=.35; r.color_ramp.elements[1].position=.72; r.color_ramp.elements[0].color=lin(c[0]); r.color_ramp.elements[1].color=lin(c[1]); I=bsdf(m).inputs
    nt.links.new(tc.outputs['Object'],n.inputs['Vector']); nt.links.new(n.outputs[0],r.inputs[0]); nt.links.new(r.outputs[0],I['Emission Color']); I['Emission Strength'].default_value=.55; return m
def rainm(): return mat('rain','#a9c0e0',.2,emit=.35,alpha=.30)
class Rain:
    def __init__(s,n=700,x=(-2.2,2.2),y=(-1.9,5),z=4.2,L=.16,seed=3,r=.0014,pres=1.15):
        s.pres=pres
        g=random.Random(seed); s.p=np.array([(g.uniform(*x),g.uniform(*y),g.uniform(0,z),g.uniform(.8,1.25)) for _ in range(n)]); s.z=z; s.L=L;s.r=r
        s.o=mesh('rain',[(0,0,0)]*(n*4),[(4*i,4*i+1,4*i+2,4*i+3) for i in range(n)],rainm()); s.o.visible_shadow=False; s.set(0)
    def set(s,t,sp=6.5,wind=.10):
        z=(s.p[:,2]-t*sp*s.p[:,3])%s.z; x,y=s.p[:,0],s.p[:,1]; r=s.r; c=bpy.context.scene.camera
        if c: # pas de goutte géante devant l'objectif
            q=c.location; z=np.where((x-q.x)**2+(y-q.y)**2<s.pres**2,-9,z)
        v=np.zeros((len(z),4,3)); L=s.L
        for i,(dx,dz) in enumerate(((-r,0),(r,0),(r,L),(-r,L))): v[:,i,0]=x+dx+dz*wind; v[:,i,1]=y; v[:,i,2]=z+dz
        s.o.data.vertices.foreach_set('co',v.astype(np.float32).ravel()); s.o.data.update()
def street(mode='rain'):
    """Ruelle le long de +Y. mode : rain / storm / after."""
    d={}; g=random.Random(11)
    gm=mat('asph','#14161b',.5); 
    if 'done' not in gm:
        gm['done']=1; nt=gm.node_tree; tc=nt.nodes.new('ShaderNodeTexCoord'); n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=1.1; n.inputs['Detail'].default_value=3
        r=nt.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.44; r.color_ramp.elements[1].position=.58; r.color_ramp.elements[0].color=(.03,)*3+(1,); r.color_ramp.elements[1].color=(.42,)*3+(1,)
        n2=nt.nodes.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value=90; bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Distance'].default_value=.006; mul=nt.nodes.new('ShaderNodeMath'); mul.operation='MULTIPLY'; mul.inputs[1].default_value=.7
        L=nt.links; L.new(tc.outputs['Object'],n.inputs['Vector']); L.new(tc.outputs['Object'],n2.inputs['Vector']); L.new(n.outputs[0],r.inputs[0]); L.new(r.outputs[0],bsdf(gm).inputs['Roughness']); L.new(n2.outputs[0],bp.inputs['Height']); L.new(r.outputs[0],mul.inputs[0]); L.new(mul.outputs[0],bp.inputs['Strength']); L.new(bp.outputs[0],bsdf(gm).inputs['Normal'])
    box((3.0,14,.02),(0,3,-.01),gm,bev=0)
    cb=mat('curb','#3a3d44',.55,noise=.2)
    for sx in(-1,1):
        for i in range(12): box((.7,.98,.10),(sx*1.75,-3+i,.05),cb,bev=.015)
    cols=['#2a2f3e','#352c33','#252d38','#30303c']; am=mat('winlit','#ffb14a',.4,emit=5); dk=mat('windark','#060a12',.95); fr=mat('frame','#15171d',.6)
    d['wins']=[]
    for sx in(-1,1):
        y=-3.2
        for i in range(5):
            L=g.uniform(2.0,2.6); H=g.uniform(5,7.5); m=mat('fac%d'%((i+sx)%4),cols[(i+sx)%4],.8,bump=.35,bscale=14,noise=.15)
            box((.8,L,H),(sx*2.5,y+L/2,H/2),m,bev=.02); box((.9,L+.02,.10),(sx*2.48,y+L/2,2.55),fr,bev=.01)
            for f in range(1 if i%2 else 0,4):
                for q in(.27,.73):
                    z=1.55+f*1.35 if f else 1.35; yy=y+L*q; lit=(sx<0 and i==2 and f==1 and q<.5)
                    box((.08,.66,.92),(sx*2.10,yy,z),fr,bev=.012); w=box((.02,.56,.82),(sx*2.055,yy,z),am if lit else dk,bev=0)
                    box((.03,.02,.82),(sx*2.04,yy,z),fr,bev=0); box((.03,.56,.02),(sx*2.04,yy,z+.08),fr,bev=0); box((.18,.74,.04),(sx*2.03,yy,z-.48),fr,bev=.008)
                    if lit: d['litpos']=V((sx*2.04,yy,z)); 
                    else: d['wins'].append((w,V((sx*2.03,yy,z))))
            y+=L
    p=d['litpos']; d['lit']=area(p+V((.1,0,0)),(0,p.y-1.2,0),.6,'#ffa540',42,.8); d['litm']=am
    box((6,.2,8),(0,9.4,4),sky(mode),bev=0)
    # réverbères
    for sx,y in((1,1.6),(-1,5.2)):
        pm=mat('pole','#101216',.45); tube(smoothpath([(sx*1.55,y,.1),(sx*1.55,y,2.7),(sx*1.45,y,3.05),(sx*1.05,y,3.12)],20),.028,pm); cyl(.09,.05,(sx*1.0,y,3.09),pm); cyl(.07,.012,(sx*1.0,y,3.06),mat('lampc','#bcd2ff',.4,emit=14))
        s=bpy.data.lights.new('lamp','SPOT'); s.energy=260 if y<3 else 200; s.color=lin('#a8c4ff')[:3]; s.spot_size=R(105); s.spot_blend=.7; s.shadow_soft_size=.08; o=link(bpy.data.objects.new('lamp',s)); o.location=(sx*1.0,y,3.0); look(o,(sx*.6,y-.1,0))
    # poubelles, caisses
    box((.34,.30,.55),(1.62,.35,.375),mat('bin','#26332f',.5),bev=.03); box((.38,.34,.05),(1.62,.35,.67),mat('bin'),bev=.02); box((.42,.34,.3),(-1.72,2.6,.25),mat('crate','#4d3a28',.8),bev=.01)
    if mode=='storm': world('#3a1420',.55); d['key']=area((.4,6.5,4.6),(0,0,.4),2.5,'#ff4438',420); area((-1.2,-3,2.6),(0,0,.4),1.5,'#6e86c8',45)
    elif mode=='after': world('#2a3c66',.7); d['key']=area((0,7,4),(0,0,.3),3,'#ff9a4a',260); area((1.2,-3,2.2),(0,0,.4),1.6,'#8fb6ff',45)
    else: world('#1a2740',.55); d['key']=area((.3,6.5,4.5),(0,0,.3),2.5,'#6f9be0',240); area((1.0,-3,2.4),(0,0,.4),1.5,'#86a4d8',38)
    bpy.context.scene.view_settings.exposure=1.0
    if mode!='after': d['rain']=Rain()
    return d
# ---------- main d'Adam et souris (cadre C)
def mouse(loc=(0,0,0)):
    e=empty('mouse',loc); m=mat('mousem','#08080a',.38,coat=.15); N=18;K=28; vs=[];fs=[]
    for i in range(N+1):
        t=i/N; y=-.058+.116*t; w=.031*math.sqrt(max(0,1-abs(2*t-1)**3.2))*(1-.10*math.sin(math.pi*t)); h=.038*(math.sin(math.pi*min(1,.10+.80*(1-t)**.8)))**.7*(1 if 0<i<N else .5)
        for k in range(K+1):
            a=math.pi*k/K; vs.append((w*math.copysign(abs(math.cos(a))**.7,math.cos(a)),y,h*math.sin(a)**.62 if 0<k<K else 0))
    for i in range(N):
        for k in range(K): fs.append((i*(K+1)+k,i*(K+1)+k+1,(i+1)*(K+1)+k+1,(i+1)*(K+1)+k))
    fs.append(tuple(i*(K+1) for i in range(N+1))+tuple(i*(K+1)+K for i in range(N,-1,-1)))
    o=mesh('mb',vs,fs,m,e); cyl(.010,.007,(0,.034,.0285),mat('wheel','#303238',.6),e,rot=(0,R(90),0),n=24)
    tube([(0,.008,.0372),(0,.025,.0352),(0,.045,.0275)],.0006,mat('ink','#000000',.6),e,n=6); tube(smoothpath([(0,.056,.008),(.01,.10,.004),(.05,.2,.004),(.03,.4,.004)],20),.0022,m,e,n=8); return e
class Hand:
    """Main droite, poignet vers -Y. idx: levée de l'index 0..1. Maillage fusionné par remesh."""
    def __init__(s,skin='#b27a5c',cloth='#5c5f66',watch=True,grip=False):
        s.grip=grip
        s.root=empty('hand'); s.m=mat('hskin'+skin,skin,.5 if skin!=cloth else .95); s.o=mesh('hnd',[(0,0,0)],[],s.m,s.root)
        r=s.o.modifiers.new('r','REMESH'); r.mode='VOXEL'; r.voxel_size=.0016; r.use_smooth_shade=True; q=s.o.modifiers.new('sm','SMOOTH'); q.iterations=9; q.factor=.5
        mc=mat('acloth'+cloth,cloth,.95,bump=.25,bscale=500,sheen=.4); s.sl=empty('sl',parent=s.root)
        w=V((0,-.088,.030)); dr=V((.10,-1,.13)).normalized(); s.w=w
        L=[(.030,.0335,.029),(.034,.038,.032),(.052,.040,.034),(.058,.0365,.031),(.075,.043,.037),(.11,.048,.041),(.16,.051,.044),(.30,.056,.050)]
        tube([w+dr*a for a,_,_ in L],[(b,c) for _,b,c in L],mc,s.sl,n=32,up=V((0,0,1)),sub=1)
        for i in range(26):
            a=2*math.pi*i/26; sd=dr.cross(V((0,0,1))).normalized(); u=sd.cross(dr); q=[w+dr*t+sd*(math.cos(a)*x*1.03)+u*(math.sin(a)*z*1.03) for t,x,z in((.034,.037,.031),(.045,.039,.033),(.056,.037,.0315))]; tube(q,.0012,mc,s.sl,n=5)
        if watch: s._watch(w,dr)
        s.set()
    def _watch(s,w,dr):
        wb=mat('wband','#0b0b0d',.5); wc=w+dr*.012; ax=dr
        o=torus(.0315,.0052,wc,wb,s.sl,sx=1.0,sy=.80,n=48); o.rotation_euler=dr.to_track_quat('Z','Y').to_euler(); o.scale=(1,1,1.9)
        n=(V((0,0,1))-dr*dr.z).normalized(); f=empty('wf',wc+n*.0275,s.sl); f.rotation_euler=n.to_track_quat('Z','Y').to_euler(); cyl(.0195,.0085,(0,0,.001),mat('wcase','#101114',.3,metal=.6),f); cyl(.0165,.001,(0,0,.0056),mat('wglass','#020203',.05,coat=1),f,bev=.0002); torus(.0178,.0011,(0,0,.0055),mat('alu2','#6d7078',.25,metal=1),f)
        for a in(.5,2.4): box((.0012,.010,.0004),(.005*math.sin(a),.005*math.cos(a),.0063),mat('needle','#cfd2d6',.4),f,bev=0,rot=(0,0,-a))
    def set(s,idx=0,mid=0,tr=(0,0,0)):
        C=[] # chaînes de sphères
        def chain(p,r,n=9):
            q=smoothpath(p,n*(len(p)-1)); rr=np.interp(np.linspace(0,len(r)-1,len(q)),range(len(r)),r); C.extend(zip(q,rr))
        k=[(-.024,.004,.050),(-.0075,.010,.0535),(.0095,.007,.051),(.0245,-.002,.044)]; w=[(-.014,-.086,.030),(-.005,-.088,.031),(.005,-.088,.030),(.014,-.086,.028)]
        for a,b in zip(w,k): chain([a,V(a).lerp(V(b),.5)+V((0,0,.002)),b],[.0175,.0175,.0125],40)
        for i in range(16): t=i/15; chain([V((-.022,-.025-.03*t,.036)),V((.020,-.030-.03*t,.034))],[.014,.013],5)
        L=[(.036,.0095,.0075),(.040,.0098,.0078),(.037,.0092,.0072),(.027,.008,.0062)]
        if s.grip:
            for b,(ln,r1,r2) in zip(k,L): b=V(b); chain([b,b+V((0,ln*.80,-.002)),b+V((0,ln*1.02,-.026)),b+V((0,ln*.45,-.042)),b+V((0,ln*.12,-.034))],[r1*1.2,r1,r1*.95,r2*1.05,r2],8)
            chain([(-.018,-.070,.028),(-.038,-.040,.026),(-.047,-.008,.024),(-.052,.018,.030)],[.0165,.0145,.0110,.0088],10)
        else:
         for j,(b,(ln,r1,r2)) in enumerate(zip(k,L)):
             up=[idx,mid,0,0][j]; b=V(b); fx=[-.012,-.0085,.028,.037][j]; 
             m1=b+V(((fx-b.x)*.5,ln*.62,.005+.020*up)); m2=b+V(((fx-b.x)*.9,ln*1.12,-.006+.030*up)); t=b+V((fx-b.x,ln*1.45,[-.0165,-.0165,-.022,-.027][j]+.044*up)); chain([b,m1,m2,t],[r1*1.22,r1,r1*.93,r2],8)
             if j<4: s_=(t-m2).normalized()
         chain([(-.018,-.070,.028),(-.036,-.040,.028),(-.0405,-.012,.021),(-.0375,.012,.0165)],[.0165,.0145,.0105,.0085],10)
        vs=[];fs=[]; u=[(math.sin(math.pi*i/6)*math.cos(2*math.pi*j/10),math.sin(math.pi*i/6)*math.sin(2*math.pi*j/10),math.cos(math.pi*i/6)) for i in range(1,6) for j in range(10)]+[(0,0,1),(0,0,-1)]
        F=[(i*10+j,(i+1)*10+j,(i+1)*10+(j+1)%10,i*10+(j+1)%10) for i in range(4) for j in range(10)]+[(50,j,(j+1)%10) for j in range(10)]+[(51,40+(j+1)%10,40+j) for j in range(10)]
        for p,r in C:
            b=len(vs); vs+=[(p.x+a*r,p.y+c*r,p.z+e*r) for a,c,e in u]; fs+=[tuple(b+x for x in f) for f in F]
        d=bpy.data.meshes.new('h'); d.from_pydata(vs,[],fs); d.materials.append(s.m); old=s.o.data; s.o.data=d; bpy.data.meshes.remove(old); s.root.location=tr
def deskC(warm=0):
    m=mat('desk','#15161a',.45,noise=.2,nscale=30); box((1.6,1.2,.03),(0,0,-.017),m,bev=.004); box((.34,.30,.003),(0,.0,.0005),mat('pad','#0b0c0f',.95,bump=.3,bscale=900),bev=.0012)
    k=area((-.10,.62,.30),(0,0,.02),.5,'#ffa544' if warm else '#7fb0ff',14,.3); f=area((.45,-.10,.35),(0,0,.02),.3,'#ffb070' if warm else '#7d8fb8',4); world('#0a0f1c',.5); return k,f
# ---------- appareils
def eyesled(e,loc,col,r=.012,st=6,rot=(R(90),0,0)): return cyl(r,.006,loc,mat('led'+col,col,.4,emit=st),e,rot=rot,n=20)
def toaster(loc,rz=0,col='#a33a2c',pop=0):
    e=empty('toaster',loc); e.rotation_euler=(0,0,rz); ch=mat('chrome','#b9bcc2',.22,metal=1); b=mat('tst'+col,col,.35,coat=.4)
    box((.34,.21,.22),(0,0,.13),b,e,bev=.055,seg=6); box((.30,.17,.02),(0,0,.015),mat('spk','#14151a',.5),e,bev=.005); box((.27,.13,.008),(0,0,.238),ch,e,bev=.003)
    T=[]
    for y in(-.033,.033): box((.22,.028,.004),(0,y,.2425),mat('ink','#050505',.5),e,bev=0); T.append(box((.17,.020,.17),(0,y,.20+pop),mat('toast','#b9793a',.9,noise=.3,nscale=18,bump=.4,bscale=70),e,bev=.012))
    box((.012,.006,.13),(.172,0,.14),mat('ink'),e,bev=0); lv=box((.035,.05,.018),(.188,0,.19-pop*.3),mat('spk'),e,bev=.005); cyl(.022,.02,(.09,-.108,.09),ch,e,rot=(R(90),0,0)); eyesled(e,(-.09,-.108,.09),'#ff8a20'); return e,T
def clock(loc,rz=0,col='#2f7f86'):
    e=empty('clock',loc); e.rotation_euler=(0,0,rz); b=mat('clk'+col,col,.35,coat=.4); ch=mat('chrome','#b9bcc2',.22,metal=1)
    cyl(.085,.06,(0,0,.115),b,e,rot=(R(90),0,0),bev=.012); cyl(.073,.004,(0,-.031,.115),mat('face','#efe6cf',.6,emit=.25),e,rot=(R(90),0,0))
    for i in range(12): a=i*math.pi/6; box((.004,.002,.012 if i%3 else .018),(.060*math.sin(a),-.0345,.115+.060*math.cos(a)),mat('ink'),e,bev=0,rot=(0,a,0))
    for a,l in((-.9,.034),(.9,.050)): box((.005,.003,l),(l/2*math.sin(a),-.037,.115+l/2*math.cos(a)),mat('ink'),e,bev=0,rot=(0,a,0))
    for s in(-1,1): 
        o=ball(.036,(s*.052,0,.203),ch,e,scale=(1,1,.75),rot=(0,s*.55,0)); tube([(s*.05,0,.05),(s*.068,0,.004)],.009,ch,e)
    tube([(0,0,.19),(0,0,.232)],.005,ch,e); ball(.011,(0,0,.236),ch,e); tube(smoothpath([(-.03,.0,.235),(0,0,.262),(.03,0,.235)],10),.0045,ch,e); eyesled(e,(0,-.036,.085),'#ff5a30',.007); return e
def vacuum(loc,rz=0,col='#3b5fa8'):
    e=empty('vac',loc); e.rotation_euler=(0,0,rz); b=mat('vac'+col,col,.35,coat=.4); k=mat('spk','#14151a',.5)
    ball(.17,(0,0,.17),b,e,scale=(1,1.35,.88)); 
    for s in(-1,1): cyl(.085,.035,(s*.165,.10,.085),k,e,rot=(0,R(90),0),bev=.01); cyl(.045,.037,(s*.166,.10,.085),mat('alu','#a9abb0',.3,metal=1),e,rot=(0,R(90),0))
    torus(.155,.010,(0,0,.17),k,e,sx=1.08,sy=1.46); eyesled(e,(0,-.222,.20),'#7dff9a',.016); eyesled(e,(.045,-.215,.20),'#ffa030',.009)
    tube(smoothpath([(0,-.21,.15),(0,-.36,.22),(.06,-.40,.55),(.20,-.20,.82)],26),[.021+.0025*(i%2) for i in range(27)],k,e); tube([(.20,-.20,.82),(.26,-.42,.42),(.31,-.60,.05)],.015,mat('alu'),e); box((.27,.09,.045),(.31,-.63,.026),k,e,bev=.015); return e
def fan(loc,rz=0,col='#c9b98f',spin=0,flag=False):
    e=empty('fan',loc); e.rotation_euler=(0,0,rz); b=mat('fan'+col,col,.4,coat=.3); w=mat('wire','#b9bcc2',.3,metal=1)
    cyl(.11,.03,(0,0,.015),b,e,bev=.012); cyl(.016,.20,(0,0,.12),b,e); cyl(.045,.12,(0,.045,.31),b,e,rot=(R(90),0,0),bev=.02); h=empty('blades',(0,-.045,.31),e); h.rotation_euler=(0,spin,0)
    for i in range(4): a=i*math.pi/2; o=ball(.055,(.068*math.cos(a),0,.068*math.sin(a)),mat('blade','#5e8f9a',.4),h,scale=(1.15,.10,.8),rot=(.45,-a,0))
    cyl(.022,.03,(0,-.055,.31),b,e,rot=(R(90),0,0))
    for y,rr in((-.085,.10),(-.045,.15),(-.005,.10),(-.078,.13),(-.012,.13)): torus(rr,.0022,(0,y,.31),w,e,rot=(R(90),0,0),k=6)
    for i in range(20): a=i*math.pi/10; c,s=math.cos(a),math.sin(a); tube([(.02*c,-.090,.31+.02*s),(.10*c,-.085,.31+.10*s),(.15*c,-.045,.31+.15*s)],.0013,w,e,n=5)
    eyesled(e,(0,-.105,.03),'#7dc4ff',.009); return e,h
def radio(loc,rz=0,col='#7a4a26'):
    e=empty('radio',loc); e.rotation_euler=(0,0,rz); box((.40,.14,.25),(0,0,.14),mat('rad'+col,col,.4,noise=.3,nscale=9,coat=.3),e,bev=.03,seg=5); cyl(.085,.01,(-.09,-.070,.14),mat('memb','#5b5b60',.7),e,rot=(R(90),0,0)); torus(.087,.006,(-.09,-.074,.14),mat('copper','#b87443',.3,metal=1),e,rot=(R(90),0,0))
    for i in range(7): box((.16-.004*abs(i-3)**2,.004,.004),(-.09,-.078,.08+.02*i),mat('copper'),e,bev=0)
    box((.14,.006,.06),(.10,-.070,.19),mat('dial','#ffc060',.4,emit=2.5),e,bev=.002); box((.003,.004,.055),(.12,-.075,.19),mat('ink'),e,bev=0)
    for x in(.055,.145): cyl(.022,.025,(x,-.078,.09),mat('knob','#d8d4cc',.5),e,rot=(R(90),0,0))
    tube([(.16,.03,.26),(.30,.05,.60)],.003,mat('alu','#a9abb0',.3,metal=1),e); return e
def washer(loc,rz=0):
    e=empty('washer',loc); e.rotation_euler=(0,0,rz); w=mat('wsh','#c9c8c0',.4,noise=.06,coat=.3); box((.58,.55,.82),(0,0,.43),w,e,bev=.03); box((.54,.02,.12),(0,-.275,.76),mat('wpan','#8f9298',.4),e,bev=.005)
    torus(.17,.022,(0,-.28,.40),mat('chrome','#b9bcc2',.22,metal=1),e,rot=(R(90),0,0)); o=ball(.16,(0,-.265,.40),mat('wgl','#16304a',.06,coat=1,emit=.35),e,scale=(1,.32,1))
    cyl(.035,.03,(.18,-.29,.76),mat('knob','#d8d4cc',.5),e,rot=(R(90),0,0))
    for i,c in enumerate(('#ff8a20','#7dff9a','#7dc4ff')): eyesled(e,(-.2+.05*i,-.288,.76),c,.010)
    box((.10,.004,.09),(-.17,-.278,.12),mat('rust','#7a5236',.9),e,bev=0); return e
