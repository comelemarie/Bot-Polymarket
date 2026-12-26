"""Outils communs : scène, matériaux, maillages."""
import bpy, math, random, os
from mathutils import Vector as V, Matrix, Euler, Quaternion
import numpy as np
SC=None
def lin(h):
    h=h.lstrip('#'); c=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    return tuple(x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in c)+(1,)
def reset(w=960,h=540,spp=16):
    global SC
    bpy.ops.wm.read_factory_settings(use_empty=True)
    import addon_utils; addon_utils.enable('cycles')
    _m.clear()
    SC=s=bpy.context.scene
    s.render.engine='CYCLES'; c=s.cycles
    c.samples=spp; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.denoising_quality='FAST'; c.use_light_tree=False; c.use_adaptive_sampling=False
    c.max_bounces=4; c.diffuse_bounces=1; c.glossy_bounces=2; c.transmission_bounces=3; c.transparent_max_bounces=12
    c.caustics_reflective=c.caustics_refractive=False; c.sample_clamp_indirect=4; c.sample_clamp_direct=20
    s.render.resolution_x=w; s.render.resolution_y=h; s.render.use_persistent_data=True
    s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - Medium High Contrast'
    s.world=bpy.data.worlds.new('w'); world('#05070c',1)
    return s
def world(col,st):
    w=SC.world
    try: w.use_nodes=True
    except Exception: pass
    b=w.node_tree.nodes.get('Background') or w.node_tree.nodes.new('ShaderNodeBackground')
    b.inputs[0].default_value=lin(col); b.inputs[1].default_value=st
    o=next((n for n in w.node_tree.nodes if n.type=='OUTPUT_WORLD'),None) or w.node_tree.nodes.new('ShaderNodeOutputWorld')
    w.node_tree.links.new(b.outputs[0],o.inputs[0])
_m={}
def mat(name,col='#888888',rough=.6,metal=0,emit=0,bump=0,bscale=60,noise=0,nscale=5,alpha=1,trans=0,coat=0,sheen=0):
    if name in _m: return _m[name]
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree
    b=next(n for n in nt.nodes if n.type=='BSDF_PRINCIPLED'); I=b.inputs
    I['Base Color'].default_value=lin(col); I['Roughness'].default_value=rough; I['Metallic'].default_value=metal
    if emit: I['Emission Color'].default_value=lin(col); I['Emission Strength'].default_value=emit
    I['Alpha'].default_value=alpha; I['Transmission Weight'].default_value=trans
    I['Coat Weight'].default_value=coat; I['Sheen Weight'].default_value=sheen
    if bump or noise:
        tc=nt.nodes.new('ShaderNodeTexCoord')
    if bump:
        n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=bscale; n.inputs['Detail'].default_value=3
        bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=bump; bp.inputs['Distance'].default_value=.01
        nt.links.new(tc.outputs['Object'],n.inputs['Vector']); nt.links.new(n.outputs[0],bp.inputs['Height']); nt.links.new(bp.outputs[0],I['Normal'])
    if noise:
        n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=nscale; n.inputs['Detail'].default_value=5
        r=nt.nodes.new('ShaderNodeValToRGB'); c=lin(col)
        r.color_ramp.elements[0].position=.3; r.color_ramp.elements[1].position=.7
        r.color_ramp.elements[0].color=tuple(x*(1-noise) for x in c[:3])+(1,); r.color_ramp.elements[1].color=tuple(min(1,x*(1+noise)) for x in c[:3])+(1,)
        nt.links.new(tc.outputs['Object'],n.inputs['Vector']); nt.links.new(n.outputs[0],r.inputs[0]); nt.links.new(r.outputs[0],I['Base Color'])
    _m[name]=m; return m
def bsdf(m): return next(n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED')
def setemit(m,col,st):
    c=col if isinstance(col,tuple) else lin(col); I=bsdf(m).inputs
    I['Emission Color'].default_value=c; I['Emission Strength'].default_value=st
def empty(name='e',loc=(0,0,0),parent=None):
    o=bpy.data.objects.new(name,None); SC.collection.objects.link(o); o.location=loc; o.parent=parent; return o
def mesh(name,vs,fs,m=None,parent=None,smooth=True,sub=0):
    d=bpy.data.meshes.new(name); d.from_pydata([tuple(v) for v in vs],[],fs); d.update()
    if smooth: d.shade_smooth()
    o=bpy.data.objects.new(name,d); SC.collection.objects.link(o); o.parent=parent
    if m: d.materials.append(m)
    if sub: x=o.modifiers.new('s','SUBSURF'); x.levels=x.render_levels=sub
    return o
def box(size,loc,m,parent=None,bev=.01,rot=(0,0,0),name='box',seg=3):
    x,y,z=[s/2 for s in size]
    o=mesh(name,[(-x,-y,-z),(x,-y,-z),(x,y,-z),(-x,y,-z),(-x,-y,z),(x,-y,z),(x,y,z),(-x,y,z)],
      [(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],m,parent,smooth=bev>0)
    o.location=loc; o.rotation_euler=rot
    if bev:
        b=o.modifiers.new('b','BEVEL'); b.width=min(bev,min(size)*.49); b.segments=seg; b.harden_normals=False
        w=o.modifiers.new('n','WEIGHTED_NORMAL')
    return o
def sweep(path,radii,n=16,cap=True,up=V((0,-1,0)),sq=1.0):
    """Anneaux le long d'un chemin. radii : (rx, ry). Topologie fixe -> animable."""
    P=[V(p) for p in path]; vs=[]
    for i,p in enumerate(P):
        t=(P[min(i+1,len(P)-1)]-P[max(i-1,0)]); t=t.normalized() if t.length>1e-9 else V((0,0,1))
        s=up.cross(t); s=s.normalized() if s.length>1e-4 else V((1,0,0)); f=t.cross(s)
        r=radii[i]; rx,ry=r if isinstance(r,(tuple,list)) else (r,r)
        for k in range(n):
            a=2*math.pi*k/n; ca,sa=math.cos(a),math.sin(a)
            if sq!=1: ca=math.copysign(abs(ca)**sq,ca); sa=math.copysign(abs(sa)**sq,sa)
            vs.append(p+s*(rx*ca)+f*(ry*sa))
    fs=[]; L=len(P)
    for i in range(L-1):
        for k in range(n): fs.append((i*n+k,i*n+(k+1)%n,(i+1)*n+(k+1)%n,(i+1)*n+k))
    if cap: fs.append(tuple(range(n))[::-1]); fs.append(tuple((L-1)*n+k for k in range(n)))
    return vs,fs
def tube(path,r,m,parent=None,n=10,name='tube',sub=0,**k):
    rr=r if isinstance(r,(list,tuple)) else [r]*len(path)
    vs,fs=sweep(path,rr,n,**k); return mesh(name,vs,fs,m,parent,sub=sub)
def setverts(o,vs):
    a=np.array([tuple(v) for v in vs],dtype=np.float32).ravel(); o.data.vertices.foreach_set('co',a); o.data.update()
def lathe(prof,m,loc=(0,0,0),parent=None,n=40,rot=(0,0,0),name='lathe'):
    vs=[];fs=[]
    for r,z in prof:
        for k in range(n):
            a=2*math.pi*k/n; vs.append((max(r,1e-5)*math.cos(a),max(r,1e-5)*math.sin(a),z))
    for i in range(len(prof)-1):
        for k in range(n): fs.append((i*n+k,i*n+(k+1)%n,(i+1)*n+(k+1)%n,(i+1)*n+k))
    o=mesh(name,vs,fs,m,parent); o.location=loc; o.rotation_euler=rot
    e=o.modifiers.new('e','EDGE_SPLIT'); e.split_angle=math.radians(40); return o
def cyl(r,h,loc,m,parent=None,rot=(0,0,0),bev=.004,n=40,name='cyl'):
    b=min(bev,r*.4,h*.4)
    return lathe([(0,-h/2),(r-b,-h/2),(r-b*.3,-h/2+b*.3),(r,-h/2+b),(r,h/2-b),(r-b*.3,h/2-b*.3),(r-b,h/2),(0,h/2)],m,loc,parent,n,rot,name)
def ball(r,loc,m,parent=None,scale=(1,1,1),rot=(0,0,0),n=28,name='ball'):
    k=n//2; o=lathe([(r*math.sin(math.pi*i/k),-r*math.cos(math.pi*i/k)) for i in range(k+1)],m,loc,parent,n,rot,name)
    o.modifiers.clear(); o.scale=scale; return o
def torus(R,r,loc,m,parent=None,rot=(0,0,0),a0=0,a1=2*math.pi,n=56,name='torus',k=12,sx=1,sy=1):
    full=abs(a1-a0-2*math.pi)<1e-6
    vs=[];fs=[]; N=n if full else n+1
    for i in range(N):
        a=a0+(a1-a0)*i/n
        for j in range(k):
            b=2*math.pi*j/k; q=R+r*math.cos(b); vs.append((q*math.cos(a)*sx,q*math.sin(a)*sy,r*math.sin(b)))
    for i in range(n):
        for j in range(k): fs.append((i*k+j,((i+1)%N)*k+j,((i+1)%N)*k+(j+1)%k,i*k+(j+1)%k))
    o=mesh(name,vs,fs,m,parent); o.location=loc; o.rotation_euler=rot; return o
def smoothpath(pts,n=24):
    P=[V(p) for p in pts]; P=[P[0]*2-P[1]]+P+[P[-1]*2-P[-2]]; out=[]; L=len(P)-3
    for i in range(n+1):
        u=min(L-1e-6,L*i/n); j=int(u); t=u-j; a,b,c,d=P[j:j+4]
        out.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    return out
def area(loc,target,size,col,power,sy=None,name='area'):
    l=bpy.data.lights.new(name,'AREA'); l.color=lin(col)[:3]; l.energy=power; l.size=size
    if sy: l.shape='RECTANGLE'; l.size_y=sy
    o=bpy.data.objects.new(name,l); SC.collection.objects.link(o); o.location=loc; look(o,target); return o
def point(loc,col,power,r=.05,name='pt'):
    l=bpy.data.lights.new(name,'POINT'); l.color=lin(col)[:3]; l.energy=power; l.shadow_soft_size=r
    o=bpy.data.objects.new(name,l); SC.collection.objects.link(o); o.location=loc; return o
def look(o,t): o.rotation_euler=(V(t)-V(o.location)).to_track_quat('-Z','Y').to_euler()
def camera(loc,target,mm=50,fstop=None,focus=None,shift=(0,0)):
    c=SC.camera
    if not c:
        c=bpy.data.objects.new('cam',bpy.data.cameras.new('cam')); SC.collection.objects.link(c); SC.camera=c
    c.location=loc; look(c,target); c.data.lens=mm; c.data.clip_start=.005; c.data.shift_x,c.data.shift_y=shift
    c.data.dof.use_dof=bool(fstop)
    if fstop: c.data.dof.aperture_fstop=fstop; c.data.dof.focus_distance=(V(focus or target)-V(loc)).length
    return c
def render(path):
    SC.render.filepath=path; bpy.ops.render.render(write_still=True)
