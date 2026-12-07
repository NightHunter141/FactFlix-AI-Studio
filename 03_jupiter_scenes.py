# 03_jupiter_scenes.py - new scene FF_Jupiter_Fall: sets, materials, camera
import bpy, math, random, numpy as np
from mathutils import Vector, Quaternion, noise as mn
random.seed(7)
FPS=30; END=1050; CUT=[0,3.3,9.6,15.0,22.2,27.5,35.0]
def F(t): return int(round(t*FPS))+1
def T(f): return (f-1)/FPS
def lin(c):
    return tuple((v/255/12.92) if v/255<=0.04045 else (((v/255+0.055)/1.055)**2.4) for v in c)
def sm(a,b,t):
    u=min(1,max(0,(t-a)/(b-a))); return u*u*(3-2*u)
def lerp(a,b,u): return a+(b-a)*u
assert "FF_Jupiter_Fall" not in bpy.data.scenes
sc=bpy.data.scenes.new("FF_Jupiter_Fall"); bpy.context.window.scene=sc
sc.frame_start=1; sc.frame_end=END; sc.render.fps=FPS
sc.render.engine='BLENDER_EEVEE'; sc.render.resolution_x=1080; sc.render.resolution_y=1920; sc.render.resolution_percentage=100
sc.eevee.taa_render_samples=12; sc.eevee.taa_samples=4
sc.view_settings.view_transform='Standard'; sc.view_settings.look='None'
def coll(n):
    c=bpy.data.collections.new(n); sc.collection.children.link(c); return c
SETS={k:coll("FFJ_Set_"+k) for k in "ABCDEF"}; C_HUD=coll("FFJ_HUD")
def link(o,c): c.objects.link(o); return o
# ---------- node helper
class N:
    def __init__(s,name,blend=False):
        s.m=bpy.data.materials.new(name); s.m.use_nodes=True; s.t=s.m.node_tree; s.t.nodes.clear()
        if blend: s.m.surface_render_method='BLENDED'
    def n(s,k): return s.t.nodes.new(k)
    def l(s,a,b):
        if isinstance(a,(int,float)): b.default_value=a
        elif isinstance(a,(tuple,list,Vector)): b.default_value=tuple(a) if len(a)==len(b.default_value) else (*a,1)
        else: s.t.links.new(a,b)
    def math(s,op,a,b=None,c=None):
        x=s.n('ShaderNodeMath'); x.operation=op; s.l(a,x.inputs[0])
        if b is not None: s.l(b,x.inputs[1])
        if c is not None: s.l(c,x.inputs[2])
        return x.outputs[0]
    def vec(s,op,a,b=None,scale=None):
        x=s.n('ShaderNodeVectorMath'); x.operation=op; s.l(a,x.inputs[0])
        if b is not None: s.l(b,x.inputs[1])
        if scale is not None: s.l(scale,x.inputs['Scale'])
        return x.outputs['Value'] if op in('DOT_PRODUCT','LENGTH') else x.outputs['Vector']
    def xyz(s,v):
        x=s.n('ShaderNodeSeparateXYZ'); s.l(v,x.inputs[0]); return x.outputs
    def comb(s,a,b,c):
        x=s.n('ShaderNodeCombineXYZ'); s.l(a,x.inputs[0]); s.l(b,x.inputs[1]); s.l(c,x.inputs[2]); return x.outputs[0]
    def noise(s,v,scale,detail=5,rough=0.6,w=None):
        x=s.n('ShaderNodeTexNoise')
        if w is not None: x.noise_dimensions='4D'; s.l(w,x.inputs['W'])
        s.l(v,x.inputs['Vector']); x.inputs['Scale'].default_value=scale; x.inputs['Detail'].default_value=detail; x.inputs['Roughness'].default_value=rough
        return x.outputs['Fac']
    def smooth(s,a,b,v):
        x=s.n('ShaderNodeMapRange'); x.interpolation_type='SMOOTHSTEP'; s.l(v,x.inputs['Value']); s.l(a,x.inputs['From Min']); s.l(b,x.inputs['From Max']); return x.outputs['Result']
    def ramp(s,v,stops):
        x=s.n('ShaderNodeValToRGB'); r=x.color_ramp
        while len(r.elements)<len(stops): r.elements.new(0.5)
        for e,(p,c) in zip(r.elements,stops): e.position=p
        for e,(p,c) in zip(r.elements,stops): e.color=(*lin(c),1)
        s.l(v,x.inputs[0]); return x.outputs['Color']
    def mix(s,f,a,b):
        x=s.n('ShaderNodeMix'); x.data_type='RGBA'; I={i.identifier:i for i in x.inputs}
        s.l(f,I['Factor_Float']); s.l(a,I['A_Color']); s.l(b,I['B_Color'])
        return [o for o in x.outputs if o.identifier=='Result_Color'][0]
    def value(s,name,fn=None):
        x=s.n('ShaderNodeValue'); x.name=name
        if fn:
            for f in range(1,END+1,2): x.outputs[0].default_value=fn(T(f)); x.outputs[0].keyframe_insert('default_value',frame=f)
        return x.outputs[0]
    def out(s,col,alpha=None,strength=1.0):
        em=s.n('ShaderNodeEmission'); s.l(col,em.inputs['Color']); s.l(strength,em.inputs['Strength']); o=s.n('ShaderNodeOutputMaterial')
        if alpha is None: s.l(em.outputs[0],o.inputs['Surface'])
        else:
            tr=s.n('ShaderNodeBsdfTransparent'); mx=s.n('ShaderNodeMixShader'); s.l(alpha,mx.inputs[0]); s.l(tr.outputs[0],mx.inputs[1]); s.l(em.outputs[0],mx.inputs[2]); s.l(mx.outputs[0],o.inputs['Surface'])
        return s.m
def flat(name,rgb,strength=1.0,alpha=None):
    s=N(name,alpha is not None); return s.out(lin(rgb),alpha,strength)
def mesh(name,verts,faces,mat,c,loc=(0,0,0),smooth=True,uvs=None):
    me=bpy.data.meshes.new(name); me.from_pydata(verts,[],faces)
    if smooth: me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    if uvs:
        u=me.uv_layers.new().data
        for i,p in enumerate(uvs): u[i].uv=p
    if mat: me.materials.append(mat)
    o=bpy.data.objects.new(name,me); o.location=loc; return link(o,c)
def sphere_data(r,seg=96,ring=64):
    v=[(r*math.sin(math.pi*j/ring)*math.cos(2*math.pi*i/seg),r*math.sin(math.pi*j/ring)*math.sin(2*math.pi*i/seg),r*math.cos(math.pi*j/ring)) for j in range(ring+1) for i in range(seg)]
    f=[(j*seg+i,(j+1)*seg+i,(j+1)*seg+(i+1)%seg,j*seg+(i+1)%seg) for j in range(ring) for i in range(seg)]
    return v,f
def sphere(name,r,mat,c,loc=(0,0,0),seg=96,ring=64):
    v,f=sphere_data(r,seg,ring); return mesh(name,v,f,mat,c,loc)
# ---------- world: stars
w=bpy.data.worlds.new("FFJ_Stars"); w.use_nodes=True; t=w.node_tree; t.nodes.clear()
s=N("FFJ_tmp"); s.t=t
co=s.n('ShaderNodeTexCoord').outputs['Generated']
vo=s.n('ShaderNodeTexVoronoi'); s.l(co,vo.inputs['Vector']); vo.inputs['Scale'].default_value=160
star=s.math('MULTIPLY',s.math('SUBTRACT',1.0,s.smooth(0.0,0.11,vo.outputs['Distance'])),s.math('POWER',s.noise(co,45,1),5.0))
star=s.math('MULTIPLY',star,22.0)
neb=s.ramp(s.noise(co,1.6,7,0.65),[(0.40,(3,4,12)),(0.60,(14,12,34)),(0.78,(48,24,50))])
colr=s.vec('ADD',neb,s.comb(star,star,star))
bg=s.n('ShaderNodeBackground'); s.l(colr,bg.inputs['Color']); s.l(bg.outputs[0],s.n('ShaderNodeOutputWorld').inputs['Surface']); sc.world=w
# ---------- Jupiter
LDIR=Vector((-0.62,-0.6,0.5)).normalized()
GRS=Vector((0.2,-0.92,-0.33)).normalized()
def jupiter_mat():
    s=N("FFJ_Jupiter"); p=s.vec('NORMALIZE',s.n('ShaderNodeTexCoord').outputs['Object'])
    warp=s.noise(s.vec('MULTIPLY',p,(1.6,1.6,5.0)),1.6,8,0.62); fine=s.noise(s.vec('MULTIPLY',p,(2.0,2.0,11.0)),3.4,9,0.65)
    z=s.xyz(p)[2]
    d=s.vec('SUBTRACT',p,tuple(GRS)); gx=s.xyz(d)[0]; gz=s.xyz(d)[2]
    gr=s.math('SQRT',s.math('ADD',s.math('POWER',s.math('DIVIDE',gx,0.25),2.0),s.math('POWER',s.math('DIVIDE',gz,0.14),2.0)))
    near=s.math('SUBTRACT',1.0,s.smooth(0.8,2.2,gr))
    v=s.math('ADD',s.math('ADD',s.math('MULTIPLY',z,0.5),0.5),s.math('MULTIPLY',s.math('SUBTRACT',warp,0.5),0.17))
    v=s.math('ADD',v,s.math('MULTIPLY',s.math('SUBTRACT',fine,0.5),0.075))
    v=s.math('ADD',v,s.math('MULTIPLY',s.math('MULTIPLY',near,s.math('SIGN',gz)),0.035))
    base=s.ramp(v,[(0.04,(86,92,108)),(0.16,(132,112,100)),(0.23,(196,170,142)),(0.28,(150,104,76)),(0.34,(232,212,182)),(0.385,(186,128,86)),(0.43,(240,226,200)),(0.475,(214,178,134)),(0.52,(246,236,214)),(0.565,(168,100,62)),(0.61,(206,150,104)),(0.65,(238,220,192)),(0.70,(150,106,82)),(0.75,(214,192,166)),(0.80,(134,108,96)),(0.86,(168,150,132)),(0.97,(82,90,110))])
    streak=s.noise(s.vec('MULTIPLY',p,(1.0,1.0,16.0)),5.0,7,0.7)
    base=s.vec('MULTIPLY',base,s.ramp(streak,[(0.32,(178,168,160)),(0.5,(255,255,255)),(0.72,(255,250,244))]))
    ang=s.math('ARCTAN2',s.math('DIVIDE',gz,0.14),s.math('DIVIDE',gx,0.25))
    sw=s.math('ADD',ang,s.math('MULTIPLY',gr,4.5))
    sn=s.noise(s.comb(s.math('MULTIPLY',s.math('COSINE',sw),gr),s.math('MULTIPLY',s.math('SINE',sw),gr),s.math('MULTIPLY',gr,1.7)),2.4,6,0.62)
    spot=s.ramp(s.math('ADD',s.math('MULTIPLY',gr,0.45),s.math('MULTIPLY',s.math('SUBTRACT',sn,0.5),0.9)),[(0.0,(150,52,36)),(0.18,(196,76,44)),(0.33,(214,112,68)),(0.46,(170,74,50)),(0.60,(238,208,176))])
    front=s.smooth(0.3,0.6,s.vec('DOT_PRODUCT',p,tuple(GRS)))
    base=s.mix(s.math('MULTIPLY',s.math('SUBTRACT',1.0,s.smooth(0.9,1.35,gr)),front),base,spot)
    g=s.n('ShaderNodeNewGeometry'); lit=s.smooth(-0.12,0.75,s.vec('DOT_PRODUCT',g.outputs['Normal'],tuple(LDIR)))
    face=s.math('ABSOLUTE',s.vec('DOT_PRODUCT',g.outputs['Normal'],g.outputs['Incoming']))
    shade=s.math('ADD',s.math('MULTIPLY',s.math('MULTIPLY',lit,s.math('ADD',s.math('MULTIPLY',s.math('POWER',face,0.45),0.75),0.3)),1.15),0.018)
    return s.out(s.vec('SCALE',base,scale=shade))
def rim_mat(name,rgb,peak,strength):
    s=N(name,True); g=s.n('ShaderNodeNewGeometry')
    c=s.math('ABSOLUTE',s.vec('DOT_PRODUCT',g.outputs['Normal'],g.outputs['Incoming']))
    a=s.math('MULTIPLY',s.smooth(0.0,peak,c),s.math('SUBTRACT',1.0,s.smooth(peak,peak*2.2,c)))
    lit=s.math('ADD',s.smooth(-0.5,0.7,s.vec('DOT_PRODUCT',g.outputs['Normal'],tuple(LDIR))),0.06)
    s.m.use_backface_culling=True
    return s.out(lin(rgb),s.math('MULTIPLY',a,s.math('MULTIPLY',lit,strength)))
JM=jupiter_mat()
jup=sphere("FFJ_Jupiter",10,JM,SETS['A'],(0,0,0),192,128); jup.scale=(1,1,0.935)
for f in (1,END): jup.rotation_euler=(0,0,math.radians(-9 if f==1 else 22)); jup.keyframe_insert('rotation_euler',frame=f)
atm=sphere("FFJ_JupAtm",10.35,rim_mat("FFJ_Rim",(255,200,150),0.23,0.62),SETS['A']); atm.scale=(1,1,0.935)
# ---------- tiny falling human (scale marker in the hook)
HM=flat("FFJ_Human",(255,255,255),1.2); human=bpy.data.objects.new("FFJ_TinyHuman",None); link(human,SETS['A'])
def capsule(a,b,r,mat,parent,c):
    cu=bpy.data.curves.new("cap",'CURVE'); cu.dimensions='3D'; cu.bevel_depth=r; cu.use_fill_caps=True; sp=cu.splines.new('POLY'); sp.points.add(1)
    sp.points[0].co=(*a,1); sp.points[1].co=(*b,1); cu.materials.append(mat); o=bpy.data.objects.new("cap",cu); link(o,c); o.parent=parent; return o
for a,b,r in (((0,.30,0),(0,-.15,0),.11),((0,.25,0),(-.42,.52,0),.055),((0,.25,0),(.45,.40,0),.055),((0,-.15,0),(-.28,-.62,0),.065),((0,-.15,0),(.36,-.50,0),.065)):
    capsule(a,b,r,HM,human,SETS['A'])
h=sphere("FFJ_TinyHead",.15,HM,SETS['A'],(0,.52,0),16,10); h.parent=human
def trailmat():
    s=N("FFJ_Trail",True); uv=s.xyz(s.n('ShaderNodeTexCoord').outputs['UV'])
    a=s.math('MULTIPLY',s.math('POWER',s.math('SUBTRACT',1.0,uv[1]),1.6),s.math('POWER',s.math('SINE',s.math('MULTIPLY',uv[0],math.pi)),3.0))
    return s.out(lin((255,206,150)),s.math('MULTIPLY',a,0.75),1.2)
def quad(name,w_,h_,mat,c,loc=(0,0,0)):
    return mesh(name,[(-w_/2,-h_/2,0),(w_/2,-h_/2,0),(w_/2,h_/2,0),(-w_/2,h_/2,0)],[(0,1,2,3)],mat,c,loc,False,[(0,0),(1,0),(1,1),(0,1)])
tr=quad("FFJ_HumanTrail",.34,3.4,trailmat(),SETS['A'],(0,2.35,-.05)); tr.parent=human
# ---------- camera
cam=bpy.data.cameras.new("FFJ_Cam"); cam.lens=28; cam.sensor_fit='VERTICAL'; cam.sensor_height=36; cam.clip_start=0.05; cam.clip_end=5000
CAM=link(bpy.data.objects.new("FFJ_Camera",cam),C_HUD); sc.camera=CAM
# ---------- cloud puffs
def puff_mat(name,dark,lit,dens=1.0,flash=None):
    s=N(name,True); tc=s.n('ShaderNodeTexCoord'); uv=s.vec('SUBTRACT',tc.outputs['UV'],(0.5,0.5,0)); rnd=s.n('ShaderNodeObjectInfo').outputs['Random']
    tm=s.value("t",lambda t:t*0.22)
    w=s.math('ADD',s.math('MULTIPLY',rnd,37.0),tm)
    n1=s.noise(uv,3.2,7,0.66,w); n2=s.noise(uv,7.5,5,0.6,w)
    r=s.vec('LENGTH',s.vec('MULTIPLY',uv,(1.0,1.35,0)))
    edge=s.math('ADD',r,s.math('MULTIPLY',s.math('SUBTRACT',n1,0.5),0.62))
    a=s.math('SUBTRACT',1.0,s.smooth(0.13,0.43,edge)); a=s.math('MULTIPLY',a,s.math('SUBTRACT',1.0,s.smooth(0.36,0.5,r)))
    a=s.math('MULTIPLY',a,dens)
    v=s.math('ADD',s.math('ADD',s.math('MULTIPLY',s.xyz(uv)[1],1.15),0.5),s.math('MULTIPLY',s.math('SUBTRACT',n2,0.5),1.5))
    col=s.mix(s.smooth(0.1,0.95,v),lin(dark),lin(lit))
    st=1.0
    if flash: st=s.math('ADD',1.0,s.math('MULTIPLY',s.value("flash",flash),2.4))
    return s.out(col,a,st)
PUFF_ME={}
def puff(c,pos,size,mat,aspect=0.7,name="FFJ_Puff"):
    o=quad(name,size,size*aspect,mat,c,pos)
    k=o.constraints.new('COPY_ROTATION'); k.target=CAM; return o
def dome(c,center,stops,name,r=900):
    s=N(name); z=s.xyz(s.vec('NORMALIZE',s.n('ShaderNodeTexCoord').outputs['Object']))
    nz=s.noise(s.vec('MULTIPLY',s.n('ShaderNodeTexCoord').outputs['Object'],(1/260,1/260,1/60)),1.0,6,0.62)
    v=s.math('ADD',s.math('ADD',s.math('MULTIPLY',z[2],0.5),0.5),s.math('MULTIPLY',s.math('SUBTRACT',nz,0.5),0.22))
    return sphere(name,r,s.out(s.ramp(v,stops)),c,center,48,32)
def grid(name,size,res,hfn,mat,c,loc):
    v=[]; f=[]
    for j in range(res+1):
        for i in range(res+1):
            x=(i/res-.5)*size; y=(j/res-.5)*size; v.append((x,y,hfn(x,y)))
    for j in range(res):
        for i in range(res):
            a=j*(res+1)+i; f.append((a,a+1,a+res+2,a+res+1))
    return mesh(name,v,f,mat,c,loc)
# ---------- SET B : cloud decks (no solid ground: layers below layers)
B=Vector((2000,0,0))
def deck_mat(name,pal,hole,flow):
    s=N(name,True); p=s.n('ShaderNodeTexCoord').outputs['Object']; tm=s.value("t",lambda t:t*flow)
    q=s.vec('ADD',p,s.comb(tm,0.0,0.0)); xyz=s.xyz(p)
    warp=s.noise(s.vec('MULTIPLY',q,(0.018,0.03,0.03)),1.0,8,0.63)
    det=s.noise(s.vec('MULTIPLY',q,(0.05,0.16,0.1)),1.0,8,0.68)
    v=s.math('ADD',s.math('MULTIPLY',xyz[1],0.016),s.math('MULTIPLY',warp,4.2)); v=s.math('FRACT',v)
    col=s.ramp(v,[(0.0,pal[0]),(0.2,pal[1]),(0.38,pal[2]),(0.55,pal[3]),(0.72,pal[1]),(0.86,pal[4]),(1.0,pal[0])])
    g=s.n('ShaderNodeNewGeometry'); lit=s.vec('DOT_PRODUCT',g.outputs['Normal'],tuple(Vector((-0.55,0.25,0.6)).normalized()))
    sh=s.math('ADD',s.math('MULTIPLY',s.smooth(0.0,0.95,lit),0.75),0.38)
    sh=s.math('MULTIPLY',sh,s.math('ADD',s.math('MULTIPLY',det,1.1),0.45))
    col=s.vec('SCALE',col,scale=sh)
    cam_d=s.n('ShaderNodeCameraData').outputs['View Distance']
    col=s.mix(s.smooth(70.0,330.0,cam_d),col,lin(pal[5]))
    rad=s.vec('LENGTH',s.vec('MULTIPLY',p,(1,1,0)))
    nz=s.noise(s.vec('MULTIPLY',q,(0.055,0.055,0)),1.0,6,0.65)
    if hole: a=s.smooth(0.55,1.0,s.math('ADD',s.math('DIVIDE',rad,hole),s.math('MULTIPLY',s.math('SUBTRACT',nz,0.5),2.2)))
    else: a=1.0
    a=s.math('MULTIPLY',s.math('SUBTRACT',1.0,s.smooth(250.0,298.0,rad)),a)
    return s.out(col,a)
def hills(amp,sc_,seed):
    def f(x,y):
        v=mn.fractal(Vector((x*sc_,y*sc_*1.7,seed)),1.0,2.0,5)
        return amp*v+amp*0.5*abs(mn.noise(Vector((x*sc_*2.3,y*sc_*2.3,seed+4))))
    return f
palB=[(150,98,70),(232,205,170),(196,142,100),(248,236,214),(172,118,86),(214,168,128)]
palB2=[(96,56,44),(176,128,94),(128,80,58),(198,160,124),(104,66,54),(132,88,68)]
palB3=[(52,26,24),(112,66,48),(74,40,34),(132,88,62),(58,32,30),(70,40,34)]
grid("FFJ_Deck1",600,230,hills(7.5,0.035,1.0),deck_mat("FFJ_Deck1",palB,17.0,1.6),SETS['B'],B)
grid("FFJ_Deck2",600,150,hills(8.0,0.03,9.0),deck_mat("FFJ_Deck2",palB2,15.0,-1.2),SETS['B'],B+Vector((0,0,-46)))
grid("FFJ_Deck3",600,110,hills(9.0,0.025,17.0),deck_mat("FFJ_Deck3",palB3,0,0.8),SETS['B'],B+Vector((0,0,-105)))
dome(SETS['B'],B,[(0.30,(40,18,18)),(0.46,(150,90,64)),(0.52,(238,206,170)),(0.60,(170,150,160)),(0.76,(60,70,118)),(0.95,(10,14,40))],"FFJ_SkyB")
PB=puff_mat("FFJ_PuffB",(150,100,78),(255,242,222),0.92); PB2=puff_mat("FFJ_PuffB2",(92,52,42),(214,170,132),0.88)
for i in range(46):   # towering clouds beside the path
    side=random.choice((-1,1)); x=side*random.uniform(13,48); y=random.uniform(-45,95); top=random.uniform(8,30)
    for k in range(2):
        puff(SETS['B'],B+Vector((x+random.uniform(-4,4),y,top*(0.35+0.6*k))),random.uniform(12,22),PB)
for z,n,r in ((54,16,17),(37,14,15),(24,8,13)):  # layers punched through
    for i in range(n):
        a=random.uniform(0,6.283); rr=random.uniform(3,r*1.6); yy=-62+(70-z)*0.78
        puff(SETS['B'],B+Vector((math.cos(a)*rr,yy+math.sin(a)*rr,z+random.uniform(-3,3))),random.uniform(7,13),PB)
for z,m in ((-18,PB),(-30,PB2),(-58,PB),(-66,PB2),(-76,PB2),(-84,PB2)):
    for i in range(13):
        a=random.uniform(0,6.283); rr=random.uniform(9,34); puff(SETS['B'],B+Vector((math.cos(a)*rr,math.sin(a)*rr+8,z+random.uniform(-4,4))),random.uniform(11,20),m)
# ---------- SET C : Great Red Spot
C=Vector((4000,0,0)); SA,SB=40.0,31.0
def storm_h(x,y):
    r=math.hypot(x/SA,y/SB); th=math.atan2(y/SB,x/SA)
    n=mn.fractal(Vector((x*0.06,y*0.06,3.3)),1.0,2.0,5)
    if r<1.0:
        sp=math.sin(th*3+r*13+n*2)
        return 5.5*(1-r*r)+sp*1.35*math.sin(math.pi*min(1,r))+n*1.4
    ring=math.exp(-((r-1.22)/0.16)**2)
    return ring*3.8+n*2.6-math.exp(-((r-1.02)/0.07)**2)*1.5+math.sin(y*0.13+n*3)*1.1
def storm_mat():
    s=N("FFJ_Storm"); p=s.n('ShaderNodeTexCoord').outputs['Object']; x,y,z=s.xyz(p)[0],s.xyz(p)[1],s.xyz(p)[2]
    tm=s.value("t",lambda t:t)
    ex=s.math('DIVIDE',x,SA); ey=s.math('DIVIDE',y,SB)
    r=s.math('SQRT',s.math('ADD',s.math('POWER',ex,2.0),s.math('POWER',ey,2.0)))
    th=s.math('ARCTAN2',ey,ex)
    rot=s.math('DIVIDE',s.math('MULTIPLY',tm,0.17),s.math('ADD',r,0.35))
    sw=s.math('ADD',s.math('ADD',th,s.math('MULTIPLY',r,5.2)),s.math('MULTIPLY',rot,-1.0))
    swv=s.comb(s.math('MULTIPLY',s.math('COSINE',sw),1.25),s.math('MULTIPLY',s.math('SINE',sw),1.25),s.math('MULTIPLY',r,4.6))
    n1=s.noise(swv,1.5,9,0.66); n2=s.noise(swv,4.4,7,0.68)
    v=s.math('ADD',s.math('MULTIPLY',r,0.78),s.math('MULTIPLY',s.math('SUBTRACT',n1,0.5),0.95))
    spot=s.ramp(v,[(0.0,(112,30,24)),(0.14,(188,66,38)),(0.27,(150,44,32)),(0.40,(228,112,62)),(0.52,(184,70,44)),(0.66,(236,142,88)),(0.78,(164,76,52)),(0.95,(242,206,168))])
    spot=s.vec('MULTIPLY',spot,s.ramp(n2,[(0.33,(165,150,145)),(0.52,(255,255,255)),(0.72,(255,244,226))]))
    q=s.vec('ADD',p,s.comb(s.math('MULTIPLY',tm,2.0),0.0,0.0))
    warp=s.noise(s.vec('MULTIPLY',q,(0.014,0.028,0)),1.0,9,0.66)
    bend=s.math('MULTIPLY',s.math('SIGN',y),s.math('MULTIPLY',s.math('SUBTRACT',1.0,s.smooth(1.0,2.3,r)),15.0))
    bv=s.math('FRACT',s.math('ADD',s.math('MULTIPLY',s.math('SUBTRACT',y,bend),0.0125),s.math('MULTIPLY',warp,3.0)))
    band=s.ramp(bv,[(0.0,(168,118,90)),(0.18,(236,214,184)),(0.34,(246,236,218)),(0.5,(198,146,106)),(0.66,(228,198,162)),(0.82,(142,108,100)),(1.0,(168,118,90))])
    det=s.noise(s.vec('MULTIPLY',q,(0.035,0.14,0)),1.0,9,0.7)
    band=s.vec('MULTIPLY',band,s.ramp(det,[(0.34,(172,158,150)),(0.5,(255,255,255)),(0.7,(255,250,240))]))
    collar=s.math('MULTIPLY',s.smooth(0.9,1.08,r),s.math('SUBTRACT',1.0,s.smooth(1.18,1.5,r)))
    band=s.mix(s.math('MULTIPLY',collar,0.85),band,s.ramp(n1,[(0.3,(214,184,160)),(0.7,(255,244,228))]))
    col=s.mix(s.smooth(0.92,1.1,s.math('ADD',r,s.math('MULTIPLY',s.math('SUBTRACT',n1,0.5),0.3))),spot,band)
    g=s.n('ShaderNodeNewGeometry'); lit=s.vec('DOT_PRODUCT',g.outputs['Normal'],tuple(Vector((-0.6,-0.15,0.55)).normalized()))
    col=s.vec('SCALE',col,scale=s.math('ADD',s.math('MULTIPLY',s.smooth(0.05,0.98,lit),0.8),0.4))
    cd=s.n('ShaderNodeCameraData').outputs['View Distance']
    col=s.mix(s.smooth(190.0,520.0,cd),col,lin((206,166,140)))
    return s.out(col)
grid("FFJ_Storm",760,330,storm_h,storm_mat(),SETS['C'],C)
dome(SETS['C'],C,[(0.45,(130,82,62)),(0.50,(222,180,148)),(0.56,(150,118,132)),(0.70,(42,44,86)),(0.95,(6,8,24))],"FFJ_SkyC",1200)
PC=puff_mat("FFJ_PuffC",(176,128,108),(255,238,220),0.55)
for i in range(34):
    puff(SETS['C'],C+Vector((random.choice((-1,1))*random.uniform(20,75),random.uniform(-150,-55),random.uniform(14,62))),random.uniform(9,24),PC,0.45)
# Earth, to scale against the storm (diameter ~0.78 of storm length)
def earth_mat():
    s=N("FFJ_Earth"); p=s.vec('NORMALIZE',s.n('ShaderNodeTexCoord').outputs['Object'])
    land=s.noise(p,1.9,10,0.62)
    col=s.ramp(land,[(0.45,(14,52,120)),(0.505,(30,98,160)),(0.52,(186,170,112)),(0.55,(58,122,62)),(0.64,(132,112,72)),(0.75,(226,222,214))])
    cl=s.noise(s.vec('MULTIPLY',p,(1,1,2.4)),3.0,10,0.7)
    col=s.mix(s.smooth(0.50,0.68,cl),col,lin((250,252,255)))
    g=s.n('ShaderNodeNewGeometry'); lit=s.smooth(-0.25,0.8,s.vec('DOT_PRODUCT',g.outputs['Normal'],tuple(LDIR)))
    return s.out(s.vec('SCALE',col,scale=s.math('ADD',lit,0.12)))
earth=bpy.data.objects.new("FFJ_EarthRoot",None); link(earth,SETS['C'])
e1=sphere("FFJ_EarthBall",31,earth_mat(),SETS['C']); e1.parent=earth
e2=sphere("FFJ_EarthAtm",32.2,rim_mat("FFJ_ERim",(90,170,255),0.27,1.0),SETS['C']); e2.parent=earth
# ---------- SET D : crushing depths
D_=Vector((6000,0,0))
LIGHTNING=[16.05,17.5,19.1,20.6,21.45]
def flashf(t):
    v=0
    for a in LIGHTNING:
        if a<=t<a+0.4: v=max(v,(1-(t-a)/0.4)*(1.0 if int((t-a)*30)%3!=2 else 0.25))
    return v
PD=[puff_mat("FFJ_PuffD%d"%i,d_,l_,o_,flashf) for i,(d_,l_,o_) in enumerate((((84,44,38),(206,142,100),0.85),((48,22,28),(140,70,56),0.9),((18,7,14),(92,28,30),0.95)))]
dome(SETS['D'],D_+Vector((0,0,-120)),[(0.05,(120,34,16)),(0.22,(40,10,14)),(0.5,(26,10,16)),(0.75,(52,28,30)),(0.95,(120,78,62))],"FFJ_SkyD",600)
for i in range(230):
    z=-random.uniform(-5,250); a=random.uniform(0,6.283); rr=random.uniform(7,30)
    m=PD[0 if z>-65 else (1 if z>-140 else 2)]
    puff(SETS['D'],D_+Vector((math.cos(a)*rr,math.sin(a)*rr,z)),random.uniform(15,31),m,0.6)
BOLT=flat("FFJ_Bolt",(214,226,255),5.0)
def jag(c,p0,p1,r,mat,n=14,amp=2.2,name="FFJ_Bolt"):
    cu=bpy.data.curves.new(name,'CURVE'); cu.dimensions='3D'; cu.bevel_depth=r
    def spl(a,b,n,amp):
        sp=cu.splines.new('POLY'); sp.points.add(n)
        pts=[]
        for i in range(n+1):
            u=i/n; q=a.lerp(b,u)
            if 0<i<n: q+=Vector((random.uniform(-amp,amp),random.uniform(-amp,amp),random.uniform(-amp,amp)))
            sp.points[i].co=(*q,1); sp.points[i].radius=1-0.7*u; pts.append(q)
        return pts
    pts=spl(Vector(p0),Vector(p1),n,amp)
    for k in (4,8): spl(pts[k],pts[k]+Vector((random.uniform(-8,8),random.uniform(-8,8),-6)),6,1.2)
    cu.materials.append(mat); o=bpy.data.objects.new(name,cu); return link(o,c)
BOLTS=[]
camz=lambda t: -(8+(t-15.0)*23.0)
for a in LIGHTNING:
    ang=random.uniform(0.3,2.8); z=camz(a)-34
    p0=D_+Vector((math.cos(ang)*15,math.sin(ang)*15,z+14)); p1=D_+Vector((math.cos(ang+1.1)*8,math.sin(ang+1.1)*8,z-18))
    BOLTS.append((jag(SETS['D'],p0,p1,0.085,BOLT),a))
STREAK=trailmat(); SPEED=[]
for i in range(70):
    a=random.uniform(0,6.283); rr=random.uniform(3.2,12)
    o=quad("FFJ_Speed",0.07,random.uniform(2,5),STREAK,SETS['D']); o.rotation_euler=(math.radians(90),0,a)
    SPEED.append((o,math.cos(a)*rr,math.sin(a)*rr,random.uniform(0,60),random.uniform(14,34)))
# ---------- SET E : deep interior visualisation (molecules squeezed -> metallic hydrogen)
E=Vector((8000,0,0))
def sky_e():
    s=N("FFJ_SkyE"); p=s.n('ShaderNodeTexCoord').outputs['Object']; tm=s.value("t",lambda t:t*0.35); mt=s.value("metal",lambda t:sm(24.6,25.8,t))
    q=s.vec('SCALE',p,scale=1/130.0)
    w1=s.noise(q,1.2,5,0.6,tm); w2=s.noise(s.vec('ADD',q,s.comb(s.math('MULTIPLY',w1,2.5),w1,0.0)),2.0,7,0.62,tm)
    hot=s.ramp(w2,[(0.34,(16,2,6)),(0.48,(110,18,12)),(0.58,(230,88,20)),(0.70,(255,200,100))])
    met=s.ramp(w2,[(0.34,(6,10,30)),(0.47,(32,56,104)),(0.55,(150,178,214)),(0.58,(52,74,124)),(0.68,(196,214,240)),(0.76,(255,255,255))])
    return s.out(s.mix(mt,hot,met))
sphere("FFJ_SkyE",420,sky_e(),SETS['E'],E,64,40)
def ball_mat(name,core,rimc):
    s=N(name); g=s.n('ShaderNodeNewGeometry'); f=s.math('ABSOLUTE',s.vec('DOT_PRODUCT',g.outputs['Normal'],g.outputs['Incoming']))
    return s.out(s.mix(s.math('POWER',f,1.4),lin(rimc),lin(core)),None,1.1)
HOT=ball_mat("FFJ_Hmol",(255,214,150),(150,40,20)); SIL=ball_mat("FFJ_Proton",(236,244,255),(44,70,130)); ELE=flat("FFJ_Electron",(100,230,255),3.0)
def ballmesh(r,mat,name):
    v,f=sphere_data(r,16,10); me=bpy.data.meshes.new(name); me.from_pydata(v,[],f); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); me.materials.append(mat); return me
MH=ballmesh(0.30,HOT,"FFJ_mH"); MS=ballmesh(0.30,SIL,"FFJ_mS"); ME_=ballmesh(0.09,ELE,"FFJ_mE")
def inst(me,c,name): return link(bpy.data.objects.new(name,me),c)
MOLS=[]
gx_,gy_,gz_=7,9,6
for i in range(gx_):
    for j in range(gy_):
        for k in range(gz_):
            if random.random()<0.62: continue
            p=Vector(((i-(gx_-1)/2)*3.0+random.uniform(-.8,.8), 10+j*3.4+random.uniform(-.8,.8), (k-(gz_-1)/2)*4.2+random.uniform(-1,1)))
            d=Vector((random.uniform(-1,1),random.uniform(-1,1),random.uniform(-1,1))).normalized()
            a=inst(MH,SETS['E'],"FFJ_Ha"); b=inst(MH,SETS['E'],"FFJ_Hb"); bd=capsule((-0.45,0,0),(0.45,0,0),0.07,HOT,None,SETS['E']); el=inst(ME_,SETS['E'],"FFJ_e")
            MOLS.append((p,d,a,b,bd,el,random.uniform(0,6.28)))
RIB=[]
def ribbon_mat(name):
    s=N(name,True); tc=s.n('ShaderNodeTexCoord'); tm=s.value("t",lambda t:t*3.0); mt=s.value("metal",lambda t:sm(24.7,25.9,t))
    p=s.vec('ADD',tc.outputs['Object'],s.comb(tm,0.0,0.0))
    n=s.noise(s.vec('MULTIPLY',p,(0.09,0.2,0.2)),1.0,5,0.6)
    col=s.ramp(s.math('FRACT',s.math('MULTIPLY',n,4.5)),[(0.0,(18,28,60)),(0.35,(92,124,176)),(0.5,(245,250,255)),(0.62,(110,140,196)),(1.0,(18,28,60))])
    return s.out(col,s.math('MULTIPLY',mt,0.93),1.05)
rm=ribbon_mat("FFJ_LiquidMetal")
for zz,ph in ((-13.5,0.0),(15.5,2.0)):
    RIB.append(grid("FFJ_Liquid",90,80,lambda x,y:2.2*math.sin(x*0.22+ph+y*0.1)+1.4*math.sin(y*0.31-x*0.08)+mn.noise(Vector((x*.12,y*.12,ph))),rm,SETS['E'],E+Vector((0,28,zz))))
# ---------- SET F : magnetic field around Jupiter
Fm=N("FFJ_Field",True); fa=Fm.value("fa",lambda t:sm(29.3,30.4,t)*(0.82+0.18*math.sin(t*9)))
tc=Fm.n('ShaderNodeTexCoord').outputs['Object']; flow=Fm.value("flow",lambda t:t*1.8)
pulse=Fm.math('FRACT',Fm.math('SUBTRACT',Fm.math('MULTIPLY',Fm.vec('LENGTH',tc),0.16),flow))
FIELD=Fm.out(lin((88,214,255)),Fm.math('MULTIPLY',fa,0.8),Fm.math('ADD',0.8,Fm.math('MULTIPLY',Fm.math('POWER',pulse,4.0),5.0)))
froot=bpy.data.objects.new("FFJ_FieldRoot",None); link(froot,SETS['F']); froot.rotation_euler=(0,math.radians(24),0)
LINES=[]
for L,nphi,rad in ((15,8,0.075),(23,8,0.09),(33,6,0.10)):
    for k in range(nphi):
        phi=k*2*math.pi/nphi+L*0.1
        th0=math.asin(math.sqrt(10.0/L))
        cu=bpy.data.curves.new("FFJ_FL",'CURVE'); cu.dimensions='3D'; cu.bevel_depth=rad; sp=cu.splines.new('POLY'); sp.points.add(60)
        for i in range(61):
            th=th0+(math.pi-2*th0)*i/60; r=L*math.sin(th)**2
            sp.points[i].co=(r*math.sin(th)*math.cos(phi),r*math.sin(th)*math.sin(phi),r*math.cos(th),1)
        cu.materials.append(FIELD); o=bpy.data.objects.new("FFJ_FL",cu); link(o,SETS['F']); o.parent=froot; LINES.append((o,L))
for o,L in LINES:
    for f,v in ((F(29.3+(L-15)*0.045),0.0),(F(30.9+(L-15)*0.05),1.0)):
        o.data.bevel_factor_end=v; o.data.keyframe_insert('bevel_factor_end',frame=f)
# ---------- camera animation (one camera, hard cuts hidden by cloud wipes)
def cam_pose(t):
    sh=lambda a,s=1: Vector((math.sin(t*31*s)+0.5*math.sin(t*53),math.sin(t*37*s+1),math.sin(t*43*s+2)))*a
    if t<3.3:
        u=1-(1-sm(0,1.1,t))**1.6; d=lerp(29,23,u)-3.2*(t/3.3)
        p=Vector((lerp(7,1.5,sm(0,3.3,t)),-d,lerp(-6,-1.0,sm(0,3.0,t)))); tg=Vector((0,0,-2.4))
        return p+sh(0.03),tg,math.radians(lerp(-9,3,sm(0,3.3,t)))
    if t<9.6:
        if t<6.0:
            u=(t-3.3)/2.7; e=u*u*0.45+u*0.55; z=lerp(74,17,e); y=lerp(-66,-20,e); pit=lerp(52,24,sm(0.3,1,u))
        elif t<7.2:
            u=(t-6.0)/1.2; z=lerp(17,13,u); y=lerp(-20,-8,u); pit=lerp(24,40,sm(0,1,u))
        else:
            u=(t-7.2)/2.4; e=sm(0,1,u)*0.35+u*0.65; z=lerp(13,-74,e); y=lerp(-8,2,sm(0,.35,u)); pit=lerp(40,74,sm(0,0.35,u))
        p=B+Vector((math.sin(t*0.9)*1.5,y,z)); pr=math.radians(pit)
        tg=p+Vector((0,math.cos(pr),-math.sin(pr)))*10
        return p+sh(0.06+0.12*sm(7.0,7.5,t)),tg,math.radians(6*math.sin(t*1.25))
    if t<15.0:
        u=sm(9.6,12.6,t); v=(t-9.6)/5.4
        p=C+Vector((lerp(-42,6,u),lerp(-168,-108,u),lerp(30,128,u)))
        p+=Vector((9*v,-14*sm(12.3,14.4,t),22*sm(12.3,14.4,t)))
        tg=C+Vector((lerp(-8,0,u),lerp(10,0,u),lerp(2,-2,u)+9*sm(12.3,13.6,t)))
        return p+sh(0.12),tg,math.radians(lerp(-13,4,u))
    if t<22.2:
        z=camz(t); p=D_+Vector((math.sin(t*1.7)*1.8,math.cos(t*1.3)*1.8-2.5,z))
        k=0.07+0.22*sm(16.5,21.5,t)
        return p+sh(k),p+Vector((math.sin(t*0.8)*1.5,5.2,-10)),(t-15.0)*0.20+0.07*math.sin(t*4)
    if t<27.5:
        u=(t-22.2)/5.3
        p=E+Vector((math.sin(t*0.6)*1.6,lerp(-9,3.5,u),math.cos(t*0.5)*0.8))
        return p+sh(0.03+0.14*sm(23.6,24.9,t)*(1-sm(25.1,25.5,t))),p+Vector((-p.x+E.x,18,-p.z*0.5))*1.0,math.radians(lerp(-7,9,u))
    u=sm(27.5,31.6,t); v=sm(31.0,35.0,t)
    d=lerp(15.5,92,u)+9*v
    az=lerp(-0.75,0.05,sm(27.5,33.5,t))+0.1*v
    p=Vector((math.sin(az)*d,-math.cos(az)*d,lerp(5.5,9,u)))
    tg=Vector((lerp(5,0,u),0,lerp(1.5,-17,u)))
    return p+sh(0.02+0.25*math.exp(-((t-30.5)/0.22)**2)),tg,math.radians(lerp(14,-4,u))
prev=None
for f in range(1,END+1):
    t=T(f); p,tg,roll=cam_pose(t)
    q=(tg-p).to_track_quat('-Z','Y')@Quaternion((0,0,1),roll)
    e=q.to_euler('XYZ',prev) if prev else q.to_euler('XYZ'); prev=e
    CAM.location=p; CAM.rotation_euler=e; CAM.keyframe_insert('location',frame=f); CAM.keyframe_insert('rotation_euler',frame=f)
def campt(t,sx,sy,dist):
    p,tg,roll=cam_pose(t); q=(tg-p).to_track_quat('-Z','Y')@Quaternion((0,0,1),roll)
    hh=dist*18/28; return p+q@Vector((sx*hh*0.5625,sy*hh,-dist)), q
# ---------- object animation
for f in range(1,F(3.3)):
    t=T(f); u=t/3.3
    pos,q=campt(t,lerp(-0.18,-0.50,u),lerp(0.34,0.02,sm(0,1,u)),lerp(9.0,14.5,u))
    human.location=pos; e=(q@Quaternion((0,0,1),-0.65+0.35*math.sin(t*2.3))).to_euler(); human.rotation_euler=e; human.scale=(0.46,)*3
    human.keyframe_insert('location',frame=f); human.keyframe_insert('rotation_euler',frame=f); human.keyframe_insert('scale',frame=f)
for f in range(F(9.6),F(15.0)):
    t=T(f); u=sm(12.25,13.7,t)
    pos=C+Vector((lerp(66,0,u),lerp(36,0,u),lerp(150,37,u))); earth.location=pos; earth.rotation_euler=(0.35,0,t*0.35)
    earth.keyframe_insert('location',frame=f); earth.keyframe_insert('rotation_euler',frame=f)
def vis(o,t0,t1):
    a,b=F(t0),F(t1)
    for f,v in ((1,a>1),(max(1,a),False),(b,True)):
        if f<=END: o.hide_viewport=v; o.hide_render=v; o.keyframe_insert('hide_viewport',frame=f); o.keyframe_insert('hide_render',frame=f)
for o in list(earth.children): vis(o,12.25,15.0)
for b,a in BOLTS: vis(b,a,a+0.17)
for f in range(F(15.0),F(22.2)):
    t=T(f); cz=camz(t)
    for o,x,y,off,spd in SPEED:
        z=cz-48+((off+(t-15)*spd)%58); o.location=D_+Vector((x,y,z)); o.keyframe_insert('location',frame=f)
for f in range(F(22.2),F(27.5),1):
    t=T(f); squeeze=lerp(1.0,0.60,sm(22.7,24.9,t)); split=sm(25.0,25.7,t); jit=0.05+0.2*sm(23.2,24.9,t)*(1-split)
    for i,(p,d,a,b,bd,el,ph) in enumerate(MOLS):
        pp=Vector((p.x*squeeze,10+(p.y-10)*lerp(1,0.78,sm(22.7,24.9,t)),p.z*squeeze))
        pp+=Vector((math.sin(t*23+ph),math.sin(t*29+ph*2),math.sin(t*31+ph*3)))*jit
        if split>0: pp+=Vector((split*math.sin(t*2.1+pp.y*0.4+ph*0.2)*0.8,0,split*math.sin(t*1.7+pp.x*0.5)*0.6))
        dd=(Quaternion((0.3,0.8,0.5),t*1.3+ph)@d)
        sep=0.36+split*0.85
        a.location=E+pp+dd*sep; b.location=E+pp-dd*sep; bd.location=E+pp; bd.rotation_euler=dd.to_track_quat('X','Z').to_euler()
        k=max(0.001,1-split*2.2); bd.scale=(k,k,k)
        flowx=((pp.x+16+(t-25.0)*(7+(i%5)*2.2))%32)-16
        orbit=pp+(Quaternion((0.7,0.2,0.6),t*7+ph)@d)*0.75
        el.location=E+orbit.lerp(Vector((flowx,pp.y,pp.z+math.sin(flowx*0.7+ph)*1.3)),split)
        el.scale=(1+split*2.2*(1 if i%2 else 0.5),1,1)
        for o in (a,b,bd,el): o.keyframe_insert('location',frame=f)
        bd.keyframe_insert('rotation_euler',frame=f); bd.keyframe_insert('scale',frame=f); el.keyframe_insert('scale',frame=f)
for (p,d,a,b,bd,el,ph) in MOLS:
    for o in (a,b):
        o.material_slots[0].link='OBJECT'; o.material_slots[0].material=HOT; o.material_slots[0].keyframe_insert('material',frame=1) if False else None
mt=N("FFJ_HtoMetal"); g=mt.n('ShaderNodeNewGeometry'); fz=mt.math('ABSOLUTE',mt.vec('DOT_PRODUCT',g.outputs['Normal'],g.outputs['Incoming'])); mv=mt.value("m",lambda t:sm(24.9,25.6,t))
HM2=mt.out(mt.mix(mt.math('POWER',fz,1.8),mt.mix(mv,lin((150,40,20)),lin((44,70,130))),mt.mix(mv,lin((255,214,150)),lin((236,244,255)))),None,1.15)
MH.materials[0]=HM2
for (p,d,a,b,bd,el,ph) in MOLS:
    for o in (a,b): o.material_slots[0].link='DATA'
    bd.data.materials[0]=HM2
# ---------- set visibility
SPAN={'A':[(0,3.3),(27.5,35.0)],'B':[(3.3,9.6)],'C':[(9.6,15.0)],'D':[(15.0,22.2)],'E':[(22.2,27.5)],'F':[(27.5,35.0)]}
skip=set(earth.children)|{b for b,a in BOLTS}
for k,c in SETS.items():
    for o in c.objects:
        if o in skip or o.type=='EMPTY': continue
        keys={1:True}
        for a,b in SPAN[k]:
            keys[F(a)]=False
            if F(b)<=END: keys[F(b)]=True
        if k=='A' and o.name.startswith(("FFJ_Tiny","FFJ_Human","cap")): keys={1:False,F(3.3):True}
        for f,v in sorted(keys.items()):
            o.hide_viewport=v; o.hide_render=v; o.keyframe_insert('hide_viewport',frame=f); o.keyframe_insert('hide_render',frame=f)
sc.frame_set(1)
print("scenes built:",len(sc.objects),"objects, molecules",len(MOLS))
