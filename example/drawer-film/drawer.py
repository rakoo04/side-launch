"""Blender: the drawer film. blender -b -P drawer.py -- tall|wide outdir f1,f2,... [samples] [scale%]
Clay characters posed by numbers, 12 frames a second. World: X right, Y away, Z up. Characters face -Y."""
import bpy, sys, math, random, os
from mathutils import Vector
A=sys.argv[sys.argv.index('--')+1:]; T=A[0]=='tall'; OUT=os.path.abspath(A[1]); FR=[int(x) for x in A[2].split(',')] if ',' in A[2] else (list(range(*map(int,A[2].split('-')))) if '-' in A[2] else [int(A[2])])
SPP=int(A[3]) if len(A)>3 else 40; PCT=int(A[4]) if len(A)>4 else 100; HERE=os.path.dirname(os.path.abspath(__file__)); TEX=HERE+'/tex/'
bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene; D=bpy.data
link=S.collection.objects.link
def lin(h): c=[int(h[i:i+2],16)/255 for i in (0,2,4)]; return [*(x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in c),1]
BOIL=[]
def mat(name,col,rough=.75,bump=0,dust=0,metal=0,emit=0,wood=None):
    m=D.materials.new(name); m.use_nodes=True; n=m.node_tree.nodes; l=m.node_tree.links; b=next(x for x in n if x.type=='BSDF_PRINCIPLED')
    b.inputs['Base Color'].default_value=lin(col); b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal
    if emit: b.inputs['Emission Color'].default_value=lin(col); b.inputs['Emission Strength'].default_value=emit
    if bump:
        tc=n.new('ShaderNodeTexCoord'); mp=n.new('ShaderNodeMapping'); l.new(tc.outputs['Object'],mp.inputs[0]); BOIL.append(mp)
        no=n.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=1.7; no.inputs['Detail'].default_value=2.5
        wv=n.new('ShaderNodeTexWave'); wv.wave_type='RINGS'; wv.inputs['Scale'].default_value=7; wv.inputs['Distortion'].default_value=5; wv.inputs['Detail'].default_value=2; wv.inputs['Detail Scale'].default_value=1.6
        ad=n.new('ShaderNodeMath'); ad.operation='MULTIPLY_ADD'; ad.inputs[1].default_value=.07
        for x in (no,wv): l.new(mp.outputs[0],x.inputs['Vector'])
        l.new(wv.outputs['Fac'],ad.inputs[0]); l.new(no.outputs[0],ad.inputs[2])
        bp=n.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=bump; bp.inputs['Distance'].default_value=.05; l.new(ad.outputs[0],bp.inputs['Height']); l.new(bp.outputs[0],b.inputs['Normal'])
        b.inputs['Subsurface Weight'].default_value=.12; b.inputs['Subsurface Radius'].default_value=(.1,.05,.03)
        if dust:
            g=n.new('ShaderNodeNewGeometry'); sp=n.new('ShaderNodeSeparateXYZ'); l.new(g.outputs['Normal'],sp.inputs[0]); r=n.new('ShaderNodeMapRange'); r.inputs[1].default_value=.1; r.inputs[2].default_value=.95; r.inputs[4].default_value=dust
            l.new(sp.outputs[2],r.inputs[0]); mx=n.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.inputs[6].default_value=lin(col); mx.inputs[7].default_value=lin('a89c8c'); l.new(r.outputs[0],mx.inputs[0]); l.new(mx.outputs[2],b.inputs['Base Color'])
    if wood:
        tc=n.new('ShaderNodeTexCoord'); mp=n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=wood; l.new(tc.outputs['Object'],mp.inputs[0])
        no=n.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=2.2; no.inputs['Detail'].default_value=9; no.inputs['Distortion'].default_value=.7; l.new(mp.outputs[0],no.inputs['Vector'])
        rp=n.new('ShaderNodeValToRGB'); c=lin(col); rp.color_ramp.elements[0].position=.3; rp.color_ramp.elements[0].color=[*(x*.38 for x in c[:3]),1]; rp.color_ramp.elements[1].position=.68; rp.color_ramp.elements[1].color=c
        l.new(no.outputs[0],rp.inputs[0]); l.new(rp.outputs[0],b.inputs['Base Color']); bp=n.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.25; bp.inputs['Distance'].default_value=.03; l.new(no.outputs[0],bp.inputs['Height']); l.new(bp.outputs[0],b.inputs['Normal'])
    return m
def imgmat(name,path,emit=.0):
    m=D.materials.new(name); m.use_nodes=True; n=m.node_tree.nodes; l=m.node_tree.links; b=next(x for x in n if x.type=='BSDF_PRINCIPLED'); t=n.new('ShaderNodeTexImage'); t.image=D.images.load(path); t.extension='EXTEND'
    l.new(t.outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=.9; b.inputs['Specular IOR Level'].default_value=.1
    if emit: l.new(t.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=emit
    return m,t
def ob(me,m=None,par=None,name='o'):
    o=D.objects.new(name,me); link(o); o.parent=par
    if m and me: me.materials.append(m)
    return o
def box(sx,sy,sz,bev=.04,m=None,par=None,loc=(0,0,0),sub=0,seg=3):
    v=[(x*sx/2,y*sy/2,z*sz/2) for x in(-1,1) for y in(-1,1) for z in(-1,1)]; f=[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]
    me=D.meshes.new('b'); me.from_pydata(v,[],f); o=ob(me,m,par); o.location=loc
    if bev: b=o.modifiers.new('b','BEVEL'); b.width=bev; b.segments=seg
    if sub: s=o.modifiers.new('s','SUBSURF'); s.levels=s.render_levels=sub
    me.shade_smooth(); return o
SPH=None
def ball(r,m,par=None,loc=(0,0,0),sc=(1,1,1),n=32):
    me=D.meshes.new('s'); vs=[];fs=[]; R=n//2
    for i in range(R+1):
        a=math.pi*i/R
        for j in range(n): t=2*math.pi*j/n; vs.append((r*math.sin(a)*math.cos(t),r*math.sin(a)*math.sin(t),r*math.cos(a)))
    for i in range(R):
        for j in range(n): fs.append((i*n+j,(i+1)*n+j,(i+1)*n+(j+1)%n,i*n+(j+1)%n))
    me.from_pydata(vs,[],fs); me.shade_smooth(); o=ob(me,m,par); o.location=loc; o.scale=sc; return o
def tube(pts,r,m,par=None,name='t'):
    c=D.curves.new(name,'CURVE'); c.dimensions='3D'; c.bevel_depth=r; c.bevel_resolution=5; c.use_fill_caps=True; s=c.splines.new('POLY'); s.points.add(len(pts)-1); o=ob(c,m,par); setpts(o,pts); return o
def setpts(o,pts):
    for q,p in zip(o.data.splines[0].points,pts): q.co=(*p,1)
def quad(w,h,m,par=None,loc=(0,0,0)):
    me=D.meshes.new('q'); me.from_pydata([(-w/2,0,-h/2),(w/2,0,-h/2),(w/2,0,h/2),(-w/2,0,h/2)],[],[(0,1,2,3)]); u=me.uv_layers.new()
    for i,c in enumerate([(0,0),(1,0),(1,1),(0,1)]): u.data[i].uv=c
    o=ob(me,m,par); o.location=loc; return o
BLK=mat('blk','0b0908',.18); MOU=mat('mou','3a120a',.6)
def bez(a,c,b,n=10): return [tuple((1-t)**2*a[i]+2*t*(1-t)*c[i]+t*t*b[i] for i in range(3)) for t in [k/n for k in range(n+1)]]
class Clay:
    def __init__(s,col,dust=0,w=1.,h=1.):
        s.w,s.hh=w,h; s.r=ob(None,name='root'); m=s.m=mat('clay',col,.62,.2,dust); s.b=ob(None,par=s.r,name='body')
        s.bd=box(w,.66,h,.27*min(w,h),m,s.b,sub=1,seg=6); ds=s.bd.modifiers.new('d','DISPLACE'); tx=D.textures.new('c','CLOUDS'); tx.noise_scale=.55; ds.texture=tx; ds.strength=.05; ds.mid_level=.5
        y=-.335; ex=.21*w
        s.eo=[ball(.062,BLK,s.b,(x,y,.12*h)) for x in(-ex,ex)]
        s.ec=[tube(bez((x-.075,y-.012,.12*h),(x,y-.02,.12*h-.07),(x+.075,y-.012,.12*h)),.015,BLK,s.b) for x in(-ex,ex)]
        s.mo={'smile':tube(bez((-.095,y-.01,-.03),(0,y-.02,-.12),(.095,y-.01,-.03)),.016,BLK,s.b),'flat':tube(bez((-.07,y-.012,-.06),(0,y-.015,-.06),(.07,y-.012,-.06)),.016,BLK,s.b),
          'open':ball(.11,MOU,s.b,(0,y+.005,-.06),(1,.22,.72)),'o':ball(.075,MOU,s.b,(0,y+.005,-.09),(.85,.25,1.15)),'yawn':ball(.1,MOU,s.b,(0,y+.005,-.09),(.8,.25,1.3))}
        s.arm=[tube([(0,0,0)]*11,.078,m,s.r) for _ in'LR']; s.hd=[ball(.125,m,s.r,sc=(1,.9,1.05)) for _ in'LR']; s.th=[ball(.055,m,s.r) for _ in'LR']
        s.leg=[tube([(0,0,0)]*11,.1,m,s.r) for _ in'LR']; s.ft=[ball(.15,m,s.r,sc=(.9,1.25,.72)) for _ in'LR']
    def pose(s,loc=(0,0,0),yaw=0,roll=0,pitch=0,sq=1,h=.34,hL=None,hR=None,fL=(-.24,-.06,.1),fR=(.24,-.06,.1),eyes='open',look=(0,0),mouth='smile',vis=True):
        for o in [s.bd,*s.eo,*s.ec,*s.mo.values(),*s.arm,*s.hd,*s.th,*s.leg,*s.ft]: o.hide_render=not vis
        s.r.location=loc; s.r.rotation_euler=(0,0,yaw); H=s.hh; s.b.location=(0,0,h+H/2*sq); s.b.rotation_euler=(pitch,roll,0); q=1/math.sqrt(sq); s.b.scale=(q,q,sq)
        if not vis: return
        for i,o in enumerate(s.eo): o.hide_render=eyes=='closed'; k=1.35 if eyes=='wide' else 1; o.scale=(k,k*.8,k); o.location.x=(-1,1)[i]*.21*s.w+look[0]*.05; o.location.z=.12*H+look[1]*.05
        for o in s.ec: o.hide_render=eyes!='closed'
        for k,o in s.mo.items(): o.hide_render=k!=mouth; o.location.x=look[0]*.03
        W=s.w/2; sh=[(-W+.04,-.06,h+.42*H*sq),(W-.04,-.06,h+.42*H*sq)]; hands=[hL or (-W-.2,-.12,h+.08),hR or (W+.2,-.12,h+.08)]
        for i in(0,1):
            a,b=Vector(sh[i]),Vector(hands[i]); c=(a+b)/2+Vector(((-1,1)[i]*.16,-.05,-.08)); setpts(s.arm[i],bez(a,c,b)); s.hd[i].location=b; s.th[i].location=b+Vector(((1,-1)[i]*.09,-.05,.07))
            f=Vector([fL,fR][i]); a=Vector(((-1,1)[i]*.24*s.w,0,h+.1)); setpts(s.leg[i],bez(a,(a+f)/2+Vector((0,-.05 if f.y<-.3 else 0,.06)),f+Vector((0,.03,.02)))); s.ft[i].location=f+Vector((0,-.05,0))
def ease(x): x=max(0,min(1,x)); return x*x*(3-2*x)
def L(a,b,u):
    if isinstance(a,(tuple,list)): return tuple(L(p,q,u) for p,q in zip(a,b))
    return a+(b-a)*u if isinstance(a,(int,float)) and not isinstance(a,bool) and isinstance(b,(int,float)) else (a if u<.5 else b)
def keys(K,f):
    """K: [(frame, {pose})]; missing values carry over; eased between keys"""
    cur={};seq=[]
    for t,p in K: cur={**cur,**p}; seq.append((t,dict(cur)))
    if f<=seq[0][0]: return seq[0][1]
    for (t0,a),(t1,b) in zip(seq,seq[1:]):
        if f<t1: u=ease((f-t0)/(t1-t0)); return {k:(L(a[k],b[k],u) if k in a else b[k]) for k in b}
    return seq[-1][1]
exec(open(HERE+'/shots.py').read())
