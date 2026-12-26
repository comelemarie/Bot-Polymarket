"""Personnages : héros (d'après l'image fournie) et humains du même univers. pose() recalcule les maillages."""
from core import *
R=math.radians
# ---- yeux : aire entre deux courbes -> toutes les formes se fondent l'une dans l'autre
NX=33
def eyeshape(code):
    t=-np.cos(np.linspace(0,math.pi,NX)); c=np.sqrt(np.maximum(0,1-t*t)); r=1.0
    S={ 'E1':(.80,-.42+.10*c,-.42-.10*c), 'E2':(.80,.80*c,-.80*c), 'E3':(.80,.62*c-.15,.18*c-.15-.12*c*0),
        'E4':(.19,.19*c,-.19*c), 'E5':(.95,.95*c,-.95*c), 'E6':(.72,.12*c+.0*t,-.62*c),
        'E7':(.82,.13*c**.5,-.13*c**.5), 'E8':(.78,None,None), 'E9':(.75,.6*c+.16*np.sin(9*t)*c,-.6*c+.18*np.sin(7*t+1)*c),
        'E10':(.02,.02*c,-.02*c), 'E11':(.62,.62*c,-.62*c), 'E12':(.76,None,None), 'E13':(.74,.10*c,-.52*c)}
    w,hi,lo=S[code]
    if code=='E8': hi=.50*t*0+.02+.42*t; lo=-.55*c-.0; hi=np.maximum(hi*np.minimum(1,c*2.5),lo)   # incliné
    if code=='E12': hi=.32+.36*np.sqrt(np.maximum(0,1-(2*np.abs(t)-1)**2)); lo=.32-1.0*(1-np.abs(t)**1.25)
    return np.stack([t*w,hi,lo])
ECOL={'E1':('#ff9a2e',1.2),'E2':('#ffa52e',7),'E3':('#ffb638',8),'E4':('#ffcf8a',4),'E5':('#ffdca8',5),'E6':('#e07a1c',2.2),'E7':('#ff6a22',3.5),
 'E8':('#ff1c12',8),'E9':('#ff4a18',6),'E10':('#ff9a2e',0),'E11':('#fff0d8',11),'E12':('#ff8a70',7),'E13':('#ffa845',3.5)}
def headoutline():
    # moitié droite, relevée sur l'image fournie ; None = coin vif
    h=[[(0,.148),(.06,.143),(.11,.126),(.143,.106)],[(.143,.106),(.150,.107),(.150,.114)],[(.150,.114),(.118,.143),(.094,.172),(.092,.196),(.112,.210),(.150,.205),(.205,.178),(.245,.120),(.268,.03),(.280,-.07),(.283,-.135),(.274,-.155)],
       [(.274,-.155),(.225,-.190),(.170,-.212),(.140,-.213)],[(.140,-.213),(.118,-.170)],[(.118,-.170),(.158,-.122)],[(.158,-.122),(.10,-.150),(.05,-.162),(0,-.166)]]
    out=[]
    for s in h:
        p=[V((a,b,0)) for a,b in s]; q=smoothpath(p,6*(len(p)-1)) if len(p)>2 else [p[0].lerp(p[1],i/4) for i in range(5)]
        out+=q[:-1]
    out.append(V((0,-.166,0)))
    return [(p.x,p.y) for p in out]+[(-p.x,p.y) for p in out[1:-1]][::-1]
class Figure:
    def __init__(s,kind='hero',scale=None,cloth='#2a1b1e',pants='#2b1e21',skin='#8a2435',shoe='#d8cfc9',hood='down',hat=None,hair='#1a1310',watch=False,sleeve=None,phones=True,cable=True):
        s.kind=kind; s.hero=kind=='hero'; s.root=empty(kind); s.root.scale=(scale or (.6 if s.hero else 1.0),)*3
        k=str(id(s)); r=s.root
        s.mc=mat('cloth'+cloth,cloth,.92,bump=.10,bscale=220,sheen=.3); s.mp=mat('cloth'+pants,pants,.92,bump=.10,bscale=220,sheen=.3)
        s.ms=mat('skin'+skin,skin,.5,coat=.05); s.msh=mat('shoe'+shoe,shoe,.55); s.mt=mat('tee','#d3c3bf',.85); s.md=mat('ink','#1c060b',.5)
        # proportions en unités locales (héros : pixels de l'image / 1000)
        if s.hero: s.D=dict(hip=.52,neck=1.0,sh=.115,shz=.90,arm=.40,leg=.43,tw=1,hw=.085,headz=1.225,lr=.085,ar=1)
        else: s.D=dict(hip=.80,neck=1.42,sh=.165,shz=1.30,arm=.62,leg=.72,tw=1.12,hw=.09,headz=1.60,lr=.088,ar=1)
        D=s.D; s.o={}
        z=lambda n,sub=1,m=None: s.o.__setitem__(n,mesh(n,*s._dummy(n),m,r,sub=sub))
        s.pose0=dict(pel=(0,0,D['hip']),lean=(0,0),twist=0,head=(0,0,0),hl=None,hr=None,fl=None,fr=None,el=(0,.6,-.3),er=(0,.6,-.3),kl=(0,-1,0),kr=(0,-1,0),fpl=0,fpr=0,tuck=0)
        s.geo(s.pose0,build=True,)
        s.hd=empty('head',parent=r); s.hd.scale=(1.07,)*3 if s.hero else (1,1,1)
        if s.hero: s._herohead(phones)
        else: s._humanhead(hood,hat,hair)
        if watch:
            s.wt=empty('watch',parent=r); torus(.047,.011,(0,0,0),mat('wband','#0a0a0b',.5),s.wt); cyl(.026,.016,(0,-.052,0),mat('wface','#0c0d10',.12,metal=.3),s.wt,rot=(R(90),0,0))
        else: s.wt=None
        s.cab=None
        if s.hero and cable:
            s.mcab=mat('cable','#0b0b0d',.45); s.mgold=mat('gold','#d9a13a',.25,metal=1)
            s.cab=tube([(0,0,i*.01) for i in range(41)],.011,s.mcab,None,n=8,name='cable'); s.plug=empty('plug')
            cyl(.016,.05,(0,0,0),s.mcab,s.plug,rot=(0,0,0)); cyl(.0085,.055,(0,0,.045),s.mgold,s.plug,bev=.003)
        s.pose()
    def _dummy(s,n): return [],[]
    # ---- géométrie posable
    def geo(s,p,build=False):
        D=s.D; H=s.hero; r=s.root; w=D['tw']; pel=V(p['pel']); pit,rol=p['lean']; L=D['neck']-D['hip']
        d=V((math.sin(rol),-math.sin(pit)*math.cos(rol),math.cos(pit)*math.cos(rol))); chest=pel+V((0,0,L*.35))*.5+d*(L*.62); neck=pel+V((0,0,L*.12))+d*(L*.88)
        s.neckp=neck; s.d=d
        up=Matrix.Rotation(p['twist'],3,'Z')@V((0,-1,0)); s.fwd=up; side=d.cross(up).normalized(); s.side=side
        spine=smoothpath([pel-V((0,0,.012)),pel+V((0,0,L*.3)),chest+d*(L*.05),neck],16)
        prof=[.128,.150,.154,.150,.152,.153,.153,.150,.147,.143,.138,.132,.124,.112,.094,.072,.052] if H else [.138,.150,.152,.150,.149,.148,.149,.151,.154,.158,.161,.162,.160,.150,.125,.085,.058]
        rad=[(a*w,a*w*(.76 if H else .66)) for a in prof]
        def put(n,vs,fs,m,sub=1):
            if build: s.o[n]=mesh(n,vs,fs,m,r,sub=sub)
            else: setverts(s.o[n],vs)
        put('torso',*sweep(spine,rad,24,up=up),s.mc); s.spine=spine; s.rad=rad
        a=(.152 if H else .137)*w; put('tee',*sweep([pel+V((0,0,z)) for z in(-.042,-.04,.03)],[(a*.97,a*(.84 if H else .74)),(a,a*(.87 if H else .77)),(a*.9,a*.7)],24,up=up),s.mt)
        if not H: s.o['tee'].hide_render=True
        # ourlet
        put('hem',*sweep([pel+V((0,0,z)) for z in (-.018,-.012,.012,.036,.042)],[(x*w*(1.09 if H else 1.12),x*w*(.93 if H else .90)) for x in(.137,.143,.146,.143,.137)],24,up=up),s.mc)
        # poche kangourou
        if H:
            vs=[];fs=[];N=13
            for i in range(9):
                v=i/8; hw=(.105 if v<.45 else .105-.045*(v-.45)/.55)
                for j in range(N):
                    u=-1+2*j/(N-1); q=1+v*5.3; k=int(q); f=q-k; c=spine[k].lerp(spine[k+1],f); rx=rad[k][0]*(1-f)+rad[k+1][0]*f; ry=rad[k][1]*(1-f)+rad[k+1][1]*f
                    x=u*hw; e=.0 if (abs(u)>.99 or i in(0,8)) else .009
                    y=(ry+e)*math.sqrt(max(0,1-(x/rx)**2)); vs.append(c+side*x+up*y)
            for i in range(8):
                for j in range(N-1): fs.append((i*N+j,i*N+j+1,(i+1)*N+j+1,(i+1)*N+j))
            put('pocket',vs,fs,s.mc)
        # col / capuche
        t0=neck+d*(.0 if H else -.02)
        vs=[];fs=[];n=28;k=10
        for i in range(n):
            an=2*math.pi*i/n; c,sn=math.cos(an),math.sin(an); front=max(0,-sn); back=max(0,sn)
            Rm=(.103 if H else .088)*w; rm=((.043 if H else .036)+.020*back-.008*front**6)
            for j in range(k):
                b=2*math.pi*j/k; q=Rm+rm*math.cos(b)
                vs.append(t0+side*(q*c*1.12)-up*(q*sn*(1.0+.12*back))+d*(rm*1.15*math.sin(b)+.012-(.055 if H else .035)*front**2-.02*back+.0))
        for i in range(n):
            for j in range(k): fs.append((i*k+j,((i+1)%n)*k+j,((i+1)%n)*k+(j+1)%k,i*k+(j+1)%k))
        put('collar',vs,fs,s.mc)
        # cordons
        if H:
            for q,sg in(('sl',-1),('sr',1)):
                a=t0+side*(sg*.034)+up*.128-d*.062
                pts=[a,a-d*.035+up*.004,a-d*.075+up*.007,a-d*.115+up*.007]
                put(q,*sweep(pts,[.0065]*4,8,up=side),s.mc,1); put(q+'t',*sweep([pts[3],pts[3]-d*.004,pts[3]-d*.026,pts[3]-d*.03],[.0085,.0105,.0105,.0085],8,up=side),s.mc,1)
        put('neck',*sweep([neck-d*.05,neck,neck+d*.05,neck+d*.12],[.042,.040,.040,.042] if H else [.055,.052,.05,.05],14,up=up),s.ms)
        # bras
        s.hand={}
        for q,sg in(('l',-1),('r',1)):
            sh=chest.lerp(neck,.62)+side*(sg*D['sh']*.72); h=p['h'+q]
            h=V(h) if h else pel+side*(sg*(.205 if H else .25))+up*.0+V((0,0,.045 if H else -.03))
            A=D['arm']; v=h-sh; l=v.length
            if l>A*.995: v=v*(A*.995/l); h=sh+v; l=A*.995
            hint=V(p['e'+q]); hint=side*(sg*.5+hint.x*sg)-up*hint.y+V((0,0,hint.z)); hp=(hint-v*(hint.dot(v)/max(l*l,1e-6))); hp=hp.normalized() if hp.length>1e-4 else side*sg
            el=sh+v*.5+hp*math.sqrt(max(0,A*A/4-l*l/4))*.9
            path=smoothpath([sh-side*(sg*.02),sh.lerp(el,.5),el,el.lerp(h,.55),h],14); g=1 if H else .92
            rr=[x*g for x in([.040,.056,.060,.060,.060,.061,.062,.064,.067,.071,.075,.076,.070,.054,.048] if H else [.05,.066,.067,.065,.063,.062,.062,.060,.059,.058,.058,.058,.055,.046,.042])]
            put('arm'+q,*sweep(path,rr,16,up=hp.cross(v).normalized() if v.length else up),s.mc)
            t=(path[-1]-path[-3]).normalized(); hh=path[-1]; u2=up if abs(up.dot(t))<.95 else V((0,0,1))
            put('cuff'+q,*sweep([hh-t*.022,hh-t*.018,hh+t*.022,hh+t*.026],[.044,.050,.049,.043],16,up=u2),s.mc)
            HL=.105 if H else .15
            put('hand'+q,*sweep([hh+t*HL*x for x in(.0,.25,.5,.75,.92,1.0)],[(a*1.0,a*.85) for a in((.036,.044,.045,.040,.026,.008) if H else (.03,.036,.043,.040,.027,.008))],14,up=u2),s.ms)
            tb=hh+t*HL*.35; ts=(u2.cross(t)).normalized()*(-sg)
            put('thumb'+q,*sweep([tb+ts*.015,tb+ts*.036+t*.016,tb+ts*.044+t*.04,tb+ts*.043+t*.052],[.017,.017,.014,.004],10,up=u2),s.ms)
            s.hand[q]=(hh+t*HL*.6,t,hh)
        # jambes
        for q,sg in(('l',-1),('r',1)):
            hip=pel+side*(sg*D['hw']*.78)+V((0,0,-.0)); f=p['f'+q]; f=V(f) if f else V((sg*(.098 if H else .12),-.0,.09 if H else .08))
            A=D['leg']; v=f-hip; l=v.length
            if l>A*.999: v*=A*.999/l; f=hip+v; l=A*.999
            hint=V(p['k'+q]); hint=Matrix.Rotation(p['twist'],3,'Z')@hint; hp=hint-v*(hint.dot(v)/(l*l)); hp=hp.normalized() if hp.length>1e-4 else up
            kn=hip+v*.5+hp*math.sqrt(max(0,A*A/4-l*l/4)); path=smoothpath([hip+V((0,0,.05)),hip.lerp(kn,.6),kn,kn.lerp(f,.6),f-V((0,0,.012))],15)
            rr=[.080,.086,.084,.082,.080,.079,.079,.079,.080,.081,.084,.089,.093,.090,.086,.080] if H else [.09,.095,.093,.09,.087,.083,.08,.078,.075,.073,.072,.072,.073,.073,.072,.066]
            put('leg'+q,*sweep(path,rr,18,up=hp.cross(v).normalized()),s.mp)
            foot=p['fp'+q]; M=Matrix.Rotation(p['twist']+sg*R(9),3,'Z')@Matrix.Rotation(foot,3,'X'); b=f+V((0,0,-.045 if H else -.04))
            prof=[(.075,.030,.055),(.070,.050,.068),(.03,.058,.075),(-.03,.060,.062),(-.075,.062,.050),(-.112,.055,.042),(-.135,.036,.030),(-.142,.012,.012)]
            if not H: prof=[(a*1.15,b1*.85,c1*.85) for a,b1,c1 in prof]
            vs=[];n=16
            for (y,wx,hz) in prof:
                for j in range(n):
                    an=2*math.pi*j/n; cx=wx*math.cos(an); cz=hz*math.sin(an); cz=cz if cz>-.040 else -.040
                    vs.append(b+M@V((cx,y,cz+.0)))
            fs=[(i*n+j,(i+1)*n+j,(i+1)*n+(j+1)%n,i*n+(j+1)%n) for i in range(len(prof)-1) for j in range(n)]+[tuple(range(n)),tuple((len(prof)-1)*n+j for j in range(n))[::-1]]
            put('shoe'+q,vs,fs,s.msh)
            sv=[];so=[(.082,.040),(.06,.060),(.0,.066),(-.06,.069),(-.11,.063),(-.142,.042),(-.152,.014)]; g=1 if H else 1.0
            ring=[(x,y) for y,x in so]+[(-x,y) for y,x in so[::-1]]
            for zz,e in((-.046,.97),(-.040,1),(-.020,1),(-.016,.95)):
                for x,y in ring: sv.append(b+M@V((x*e*(1 if H else .86),y*e*(1 if H else 1.14),zz)))
            m=len(ring); sf=[(i*m+j,i*m+(j+1)%m,(i+1)*m+(j+1)%m,(i+1)*m+j) for i in range(3) for j in range(m)]+[tuple(range(m))[::-1],tuple(3*m+j for j in range(m))]
            put('sole'+q,sv,sf,s.msh,0)
            if H:
                for i,(ly,lz) in enumerate(((-.035,.064),(-.055,.058),(-.075,.051))):
                    put(f'lace{q}{i}',*sweep([b+M@V((x*.036,ly,lz-.012*abs(x)**2.0)) for x in(-1,-.5,0,.5,1)],[.0065]*5,8,up=V((0,1,0))),s.msh)
    def _herohead(s,phones):
        h=s.hd; out=headoutline(); c=bpy.data.curves.new('hc','CURVE'); c.dimensions='2D'; c.fill_mode='BOTH'
        c.extrude=.112; c.bevel_depth=.0085; c.bevel_resolution=2; c.offset=-.006
        sp=c.splines.new('POLY'); sp.points.add(len(out)-1)
        for i,(x,y) in enumerate(out): sp.points[i].co=(x,y,0,1)
        sp.use_cyclic_u=True; tmp=bpy.data.objects.new('hc',c); bpy.context.scene.collection.objects.link(tmp); bpy.context.view_layer.update()
        me=bpy.data.meshes.new_from_object(tmp.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(tmp)
        me.transform(Matrix.Rotation(R(90),4,'X')); me.materials.clear()
        red=mat('headred','#962a3b',.55,noise=.10,nscale=4); st=mat('stripes','#461620',.6)
        if 'done' not in st:
            st['done']=1; nt=st.node_tree; tc=nt.nodes.new('ShaderNodeTexCoord'); sx=nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(tc.outputs['Object'],sx.inputs[0])
            def mth(op,a,b):
                n=nt.nodes.new('ShaderNodeMath'); n.operation=op
                for i,v in enumerate((a,b)):
                    if isinstance(v,(int,float)): n.inputs[i].default_value=v
                    elif v is not None: nt.links.new(v,n.inputs[i])
                return n.outputs[0]
            a=mth('ADD',sx.outputs[2],mth('MULTIPLY',sx.outputs[1],-.22)); f=mth('FRACT',mth('MULTIPLY',a,30),None); g=mth('LESS_THAN',f,.10)
            mx=nt.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; ci=[i for i in mx.inputs if i.type=='RGBA']; ci[0].default_value=lin('#3f141d'); ci[1].default_value=lin('#9c2c3c')
            nt.links.new(g,mx.inputs[0]); nt.links.new([o for o in mx.outputs if o.type=='RGBA'][0],bsdf(st).inputs['Base Color'])
        for m in(red,st,s.md): me.materials.append(m)
        for p in me.polygons:
            ny=p.normal.y; p.material_index=0 if ny<-.97 else (1 if (abs(ny)<.05 or ny>.97) else 2); p.use_smooth=False
        o=bpy.data.objects.new('headmesh',me); bpy.context.scene.collection.objects.link(o); o.parent=h; s.headmesh=o
        yf=-.1225; s.eyes=[]; s.eyem=mat('eye'+str(id(s)),'#000000',.4); eg=mat('eyeglass','#45161f',.32,coat=.25)
        for sg in(-1,1):
            e=empty('eye',(sg*.104,yf,-.062),h); cyl(.047,.010,(0,0,0),eg,e,rot=(R(90),0,0)); torus(.0485,.0055,(0,-.003,0),s.md,e,rot=(R(90),0,0))
            g=mesh('glow',[(0,0,0)]*(NX*2),[(i,i+1,NX+i+1,NX+i) for i in range(NX-1)],s.eyem,e); g.location=(0,-.0068,0); g.visible_shadow=False; s.eyes.append((g,sg))
            if sg>0:
                ck=[(.008,.010),(.016,.019),(.014,.027),(.027,.031),(.031,.041)]; tube([(x,-.0082,y) for x,y in ck],[.0005,.0013,.0011,.0014,.0009],mat('crack','#120306',.4),e,n=5); tube([(.015,-.0082,.026),(.007,-.0082,.034)],[.0010,.0004],mat('crack','#120306',.4),e,n=5)
        # traits d'encre qui prolongent le creux des oreilles
        for sg in(-1,1): tube([(sg*x,yf+.002,z) for x,z in((.146,.112),(.154,.100),(.158,.088))],[.005,.0045,.003],s.md,h,n=8)
        s.ph=None
        if phones:
            s.ph=empty('phones',parent=h); org=mat('burnt','#b8501c',.42,coat=.2); pad=mat('pad','#141113',.85)
            a=[]; N=30
            for i in range(N+1):
                t=math.pi*i/N; a.append((.312*math.cos(t),.0,.03+.215*abs(math.sin(t))**.8))
            tube(a,[(.011,.026)]*(N+1),org,s.ph,n=12,up=V((0,-1,0)),name='band'); tube([(x*.955,y,z*.955-.002) for x,y,z in a[8:-8]],[(.007,.022)]*(N-15),pad,s.ph,n=10,up=V((0,-1,0)))
            for sg in(-1,1):
                cyl(.080,.034,(sg*.326,0,-.01),org,s.ph,rot=(0,R(90),0),bev=.012); cyl(.072,.030,(sg*.299,0,-.01),pad,s.ph,rot=(0,R(90),0),bev=.012)
                torus(.052,.004,(sg*.343,0,-.01),mat('copper','#b87443',.3,metal=1),s.ph,rot=(0,R(90),0)); cyl(.047,.004,(sg*.343,0,-.01),mat('memb','#5b5b60',.7),s.ph,rot=(0,R(90),0),bev=.001)
        s.el=bpy.data.lights.new('el','POINT'); s.el.shadow_soft_size=.05; lo=bpy.data.objects.new('el',s.el); bpy.context.scene.collection.objects.link(lo); lo.parent=h; lo.location=(0,-.30,-.07); lo.visible_glossy=False
        s.eye('E2')
    def _humanhead(s,hood,hat,hair):
        h=s.hd; sk=mat('shade','#1a1413',.9) if hood=='up' else s.ms; ball(.105,(0,0,.0),sk,h,scale=(.92,1,1.16)); ball(.016,(0,-.104,-.02),sk,h,scale=(1,1,1.3))
        for sg in(-1,1): ball(.022,(sg*.097,.005,-.01),sk,h,scale=(.5,1,1.4))
        if hood=='up':
            vs=[];fs=[];n=24;prof=[(-.085,.128,1.0),(-.115,.120,1.0),(-.11,.140,1.0),(-.05,.146,1.0),(.03,.146,1.0),(.09,.125,1),(.13,.080,1),(.148,.03,1),(.15,.002,1)]
            for y,q,_ in prof:
                for j in range(n):
                    a=2*math.pi*j/n; z=q*1.12*math.sin(a); x=q*.88*math.cos(a)
                    if z>0: x*=1-.25*(z/(q*1.12))**3; z*=1.05
                    vs.append((x,y+.035*(z/.15 if z<0 else -.4*z/.15),z+.01-(.03 if z<0 else 0)))
            L=len(prof); fs=[(i*n+j,(i+1)*n+j,(i+1)*n+(j+1)%n,i*n+(j+1)%n) for i in range(L-1) for j in range(n)]
            mesh('hood',vs,fs,s.mc,h,sub=1)
        elif hat:
            mh=mat('hat'+hat,hat,.95,bump=.5,bscale=120,sheen=.4)
            lathe([(.108,.018),(.116,.022),(.118,.05),(.112,.058),(.114,.07),(.108,.11),(.085,.148),(.05,.168),(.0,.174)],mh,(0,.006,.0),h,rot=(R(-8),0,0)); torus(.113,.012,(0,.006,.03),mh,h,rot=(R(-8),0,0))
            ball(.103,(0,.02,.0),mat('hair'+hair,hair,.8),h,scale=(.99,1.0,1.0))
        else:
            mh=mat('hair'+hair,hair,.75,bump=.6,bscale=40); ball(.115,(0,.018,.028),mh,h,scale=(.97,1.02,1.1)); 
            for i in range(7): a=-1.1+2.2*i/6; ball(.034,(math.sin(a)*.082,-.072*math.cos(a)-.008,.095+.008*(i%2)),mh,h,scale=(1.1,1,.9))
    # ---- API animation
    def eye(s,a,b=None,t=0,gain=1,look=(0,0),glitch=0):
        A=eyeshape(a); ca,ea=ECOL[a]; ca=lin(ca)
        if b: B=eyeshape(b); cb,eb=ECOL[b]; cb=lin(cb); A=A*(1-t)+B*t; ca=tuple(x*(1-t)+y*t for x,y in zip(ca,cb)); ea=ea*(1-t)+eb*t
        r=.040
        for g,sg in s.eyes:
            x=A[0]; vs=[(x[i]*r+look[0]*r,0,A[1][i]*r+look[1]*r) for i in range(NX)]+[(x[i]*r+look[0]*r,0,A[2][i]*r+look[1]*r) for i in range(NX)]
            if sg<0: vs=[(-q[0]+2*look[0]*r,q[1],q[2]) for q in vs]
            setverts(g,vs)
        setemit(s.eyem,ca,ea*gain*.30); s.el.color=[.35*c+.65*k for c,k in zip(ca[:3],(1,.62,.55))]; s.el.energy=ea*gain*.028*(s.root.scale[0]/.6)**2
    def pose(s,**k):
        p=dict(s.pose0); p.update(k); s.cur=p; s.geo(p)
        pi,ya,ro=p['head']; up=s.d; off=.215 if s.hero else .155
        b=Matrix.Rotation(p['twist'],4,'Z'); s.hd.location=s.neckp+up*off; s.hd.rotation_euler=(b@Matrix.Rotation(ya,4,'Z')@Matrix.Rotation(pi+p['lean'][0]*.5,4,'X')@Matrix.Rotation(ro,4,'Y')).to_euler()
        if s.wt: 
            c,t,hh=s.hand['r']; s.wt.location=hh+t*.035; s.wt.rotation_euler=t.to_track_quat('Z','Y').to_euler()
        return s
    def place(s,loc,rz=0): s.root.location=loc; s.root.rotation_euler=(0,0,rz); return s
    def phones(s,roll=R(9),dz=0,neck=False):
        s.ph.rotation_euler=(R(78),0,0) if neck else (0,-roll,0)
        s.ph.location=(0,.03,-.25) if neck else (-.010*(roll/R(9)),0,dz)
        s.ph.scale=(.55,.55,.55) if neck else (1,1,1)
    def cable(s,pts,plugdir=(1,0,0)):
        bpy.context.view_layer.update(); a=s.root.matrix_world@(V(s.cur['pel'])-s.fwd*.10); P=smoothpath([a]+[V(q) for q in pts],40)
        setverts(s.cab,sweep(P,[.0065]*41,8,up=V((.01,.02,1)))[0]); s.plug.location=P[-1]; s.plug.scale=(.75,)*3; s.plug.rotation_euler=V(plugdir).to_track_quat('Z','Y').to_euler()
