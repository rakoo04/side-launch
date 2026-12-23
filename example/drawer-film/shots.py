random.seed(4)
CUT=[0,30,54,84,108,132,156,180,210,246]
W1=mat('w1','7a4a28',.7,wood=(.25,3,3)); W2=mat('w2','b97a45',.55,wood=(.22,2.6,2.6)); WALL=mat('wall','ecd2b4',.95); LEA=mat('lea','7d4322',.45,.3); BRS=mat('brs','d39a2f',.28,metal=1); GRN=mat('grn','6fa044',.6); TER=mat('ter','c96f43',.8,.3); MUG=mat('mug','eee3d0',.4); RED=mat('red','b8332a',.8,.3); CARD=mat('cardb','d9b98c',.9); DARK=mat('dark','17100c',.9); WEB=mat('web','cfc8bd',.9); POP=mat('pop','fff1c9',.8); STR=mat('str','8a6b4a',.9); PEG=mat('peg','d8ae74',.7)
def case(m=LEA,k=1.):
    r=ob(None,name='case'); r.scale=(k,k,k); box(.95,.36,.62,.07,m,r,(0,0,.31)); 
    for x in(-.27,.27): box(.09,.385,.64,.02,mat('band','4c2512',.5),r,(x,0,.31)); box(.13,.05,.1,.015,BRS,r,(x,-.2,.4))
    for x in(-.45,.45):
        for z in(.05,.57): ball(.06,BRS,r,(x,-.15,z),n=16)
    tube(bez((-.16,0,.62),(0,0,.92),(.16,0,.62)),.035,mat('hnd','4c2512',.5),r); return r
before=set(D.objects)
def group():
    global before; g=[o for o in D.objects if o not in before]; before=set(D.objects); return g
HERO=Clay('ff6f1e'); H_=group(); CASE=case(); C_=group()
# --- drawer inside ---
box(11,6.6,.2,.03,W1,None,(0,1.4,-.1)); box(11,.25,7,.03,W1,None,(0,4.3,3)); [box(.25,6.6,9,.03,W1,None,(x,1.2,4.3)) for x in(-5.2,5.2)]
box(12,.3,7,.05,W1,None,(0,-1.75,6.45)); box(12,.4,4,.06,W1,None,(0,-2.05,-2.03)); CEIL=box(12,5.4,.2,.03,W1,None,(0,2.3,3.0))
for sx in(-1,1):
    for k in range(6): a=math.radians(8+k*15); tube(bez((sx*2.2,3.2 if T else 3.6,2.88),(sx*(2.2-.5*math.cos(a)),2.9,2.88-.75*math.sin(a)),(sx*(2.2-1.15*math.cos(a)),2.6,2.88-1.15*math.sin(a))),.006,WEB)
    for q in(.35,.65,.95): tube([(sx*(2.2-q*1.15*math.cos(math.radians(8+i*7.5))),3-q*.5,2.88-q*1.12*math.sin(math.radians(8+i*7.5))) for i in range(11)],.005,WEB)
IN=[(Clay(c,.85,w,h),p,ya,ro) for c,w,h,p,ya,ro in [('5e7f9c',1,1,(-1.45,.55,0),.35,.12),('7c8a4a',1.1,.95,(-.75,2.0,0),.1,-.08),('8a5570',1,1.05,(.75,2.3,0),-.15,.1),('b99a62',.95,.9,(1.75,1.15,0),-.4,-.14),('9c5f5a',1.05,.95,(-2.7,2.3,0),.5,.1),('6b7f76',1,1,(2.9,2.5,0),-.5,-.1),('93a0ad',.9,.9,(-3.3,.7,0),.7,.12),('a87a96',1,.95,(3.5,.9,0),-.7,-.1)]]
for i in range(34): x=random.uniform(-3.4,3.4); ball(random.uniform(.008,.022),WEB,None,(x,random.uniform(-1.3,2.5),.02),(1,1,.6),n=8)
NOTEM,_=imgmat('note',TEX+'note.png',.45); NOTE=quad(2.0,1.24,NOTEM); SETD=group()
# --- desk ---
box(30,14,.4,.03,W2,None,(0,3,-.2)); box(40,.2,24,0,WALL,None,(0,6.5,8))
pot=[box(1.5,1.5,1.4,.3,TER,None,(-3.0,3.6,.7),sub=1),box(1.75,1.75,.35,.1,TER,None,(-3.0,3.6,1.45),sub=1)]+[ball(.3,GRN,None,(-3.0+random.uniform(-1.1,1.1),3.5+random.uniform(-.6,.6),1.9+random.uniform(0,1.5)),(1,.5,.9),n=16) for _ in range(26)]
box(1.25,1.25,1.35,.35,MUG,None,(2.9,3.4,1.55),sub=1); tube(bez((3.45,3.4,1.95),(4.25,3.4,1.6),(3.45,3.4,1.2)),.1,MUG); box(2.6,1.9,.45,.05,mat('bk1','58806a',.8),None,(3.0,3.5,.66)); box(2.9,2,.42,.05,RED,None,(2.9,3.5,.21)); SETK=group()
LID=box(.95,.05,.62,.05,LEA,None,(0,0,0)); OPENC=[box(1.7,.8,.5,.09,LEA,None,(0,-.45,.25)),box(1.52,.62,.1,.03,mat('lin','f0c9a0',.95),None,(0,-.45,.48)),box(1.7,.1,.8,.05,LEA,None,(0,.05,.75))]; LID.hide_render=True
KEY=ob(None,name='key'); 
tube([(.2*math.cos(a),0,.34+.2*math.sin(a)) for a in[2*math.pi*i/24 for i in range(25)]],.055,BRS,KEY); tube([(0,0,.14),(0,0,-.5)],.05,BRS,KEY); box(.2,.07,.09,.015,BRS,KEY,(.12,0,-.44)); box(.15,.07,.09,.015,BRS,KEY,(.1,0,-.28)); SETKEY=group()
PGM,_=imgmat('page',TEX+'page.png',.1); PAGE=ob(None,name='page'); box(2.72,.07,2.72,.02,CARD,PAGE,(0,.045,0)); quad(2.68,2.68,PGM,PAGE,(0,0,0)); SETP=group()
SCM,SCT=imgmat('scr',TEX+'seq/001.png' if os.path.exists(TEX+'seq/001.png') else TEX+'note.png',1.0); next(x for x in SCM.node_tree.nodes if x.type=='BSDF_PRINCIPLED').inputs['Base Color'].links and SCM.node_tree.links.remove(next(x for x in SCM.node_tree.nodes if x.type=='BSDF_PRINCIPLED').inputs['Base Color'].links[0]); next(x for x in SCM.node_tree.nodes if x.type=='BSDF_PRINCIPLED').inputs['Base Color'].default_value=(0,0,0,1)
SX=3.1; SCR=quad(SX,SX*9/16,SCM,None,(0,1.6,1.95)); box(SX+.2,.12,SX*9/16+.2,.04,DARK,None,(0,1.68,1.95)); [box(.2,.3,1.1,.03,W1,None,(x,1.8,.5)) for x in(-1.1,1.1)]
for sx in(-1,1):
    for k in range(5): tube([(sx*(SX/2+.28+k*.17),1.5+.08*(k%2),4.6),(sx*(SX/2+.28+k*.17),1.5+.08*(k%2),0)],.11,RED)
SOFA=[box(1.9,.7,.42,.12,mat('sofa','3f6a63',.9,.4),None,(0,-1.05,.21),sub=1),box(1.95,.28,.62,.12,mat('sofa2','3f6a63',.9,.4),None,(0,-1.42,.36),sub=1)]
BUCK=[box(.36,.36,.42,.06,RED,None,(.72,-1.0,.63))]+[ball(.08,POP,None,(.72+random.uniform(-.14,.14),-1+random.uniform(-.14,.14),.88+random.uniform(0,.09)),n=10) for _ in range(16)]; SETC=group()
HANG=[]; 
for i,(n,x) in enumerate([('cardx',-.88),('cardi',.88)]):
    m,_=imgmat(n,TEX+n+'.png',.1); r=ob(None,name=n); r.location=(x,0,3.72); quad(1.62,2.146,m,r,(0,-.02,-1.12)); box(1.62,.02,2.146,.004,CARD,r,(0,0,-1.12)); [box(.09,.14,.3,.02,PEG,r,(dx,-.03,-.03)) for dx in(-.55,.55)]; HANG.append(r)
tube([(-8,0,3.95),(-2.2,0,3.75),(0,0,3.7),(2.2,0,3.75),(8,0,3.95)],.02,STR); SPOOL=[box(1.05,1.05,.12,.04,PEG,None,(0,-.5,.06)),box(1.05,1.05,.12,.04,PEG,None,(0,-.5,.5)),box(.82,.82,.36,.2,mat('thr','3b7f9e',.9),None,(0,-.5,.28),sub=1)]; SETH=group()
# --- drawer from outside (top edge of the front board is z=0) ---
box(14,.42,3.4,.09,W2,None,(0,0,-1.7)); [box(.3,6,3,.05,W2,None,(x,3,-1.6)) for x in(-6.6,6.6)]; box(14,6,.2,0,W1,None,(0,3,-1.7)); ball(.36,BRS,None,(0,-.5,-1.35)); ball(.2,BRS,None,(0,-.25,-1.35)); box(40,.2,24,0,WALL,None,(0,8,4)); EX=[(Clay(c,.6,w,h),x,y) for c,w,h,x,y in [('5e7f9c',.95,.95,.05,.95),('8a5570',1,1,-1.2,1.0),('b99a62',.95,.9,1.28,1.0),('7c8a4a',1.05,1,-.6,2.2),('9c5f5a',1,1,.75,2.25),('6b7f76',1,1,-2.45,1.1),('a87a96',1,.95,2.5,1.1),('93a0ad',.95,.95,-3.7,1.3),('c0845a',1,1,3.75,1.3),('7a77a0',1,1,-1.9,2.4),('6d9a8a',1,1,2.0,2.4)]]
C2=case(mat('blue','3c5f80',.5,.3),.62); SETE=group()
# --- light and camera ---
def light(k,e,loc,rot,size,col): d=D.lights.new(k,k and 'AREA'); d.energy=e; d.size=size; d.color=col; o=D.objects.new('L',d); link(o); o.location=loc; o.rotation_euler=rot; return o
def aim(o,t): o.rotation_euler=(Vector(t)-o.location).to_track_quat('-Z','Y').to_euler()
SLIT=light('slit',0,(.2,-.6,3.6),(0,0,0),1.2,(1,.72,.42)); SUN=light('sun',0,(-7,-6,9),(0,0,0),1.6,(1,.8,.58)); FILL=light('fill',0,(6,-7,5),(0,0,0),7,(1,.9,.8)); TOPL=light('top',0,(0,1.5,8),(0,0,0),5,(1,.86,.66)); RIM=light('rim',0,(3,5,5),(0,0,0),2,(1,.75,.5))
wd=D.worlds.new('w'); S.world=wd; wd.use_nodes=True; BG=next(x for x in wd.node_tree.nodes if x.type=='BACKGROUND')
def lights(sl,su,fi,to,ri,bg,col=(1,.86,.72)):
    for o,e in((SLIT,sl),(SUN,su),(FILL,fi),(TOPL,to),(RIM,ri)): o.data.energy=e; o.hide_render=e==0
    BG.inputs[0].default_value=(*col,1); BG.inputs[1].default_value=bg
cd=D.cameras.new('c'); CAM=D.objects.new('c',cd); link(CAM); S.camera=CAM; cd.dof.use_dof=True
def cam(loc,tgt,lens,foc,fs=.35,sx=0,sy=0): CAM.location=loc; aim(CAM,tgt); cd.lens=lens; cd.dof.focus_distance=(Vector(foc)-Vector(loc)).length; cd.dof.aperture_fstop=fs; cd.shift_x=sx; cd.shift_y=sy
SETS=dict(H=H_,C=C_,D=SETD,K=SETK,O=[o for o in OPENC],KY=[o for o in SETKEY if o not in OPENC and o is not LID],P=SETP,CI=SETC,HG=SETH,E=SETE)
def use(*ks):
    on=set(); [on.update(SETS[k]) for k in ks]
    for o in set().union(*SETS.values()): o.hide_render=o not in on
wob=lambda f,s,a: a*math.sin(f*s)
def frame(f):
    sh=next(i for i in range(9) if f<CUT[i+1]); t=f-CUT[sh]; CASE.rotation_euler=(0,0,0)
    if sh<3:
        use('H','C','D'); op=0 if f<54 else ease((f-55)/9); CEIL.location.y=2.3+7.5*op
        for i,(c,p,ya,ro) in enumerate(IN):
            wake=sh==2 and t>9+i%4*2; c.pose(p,yaw=ya,roll=ro+wob(f,.5,.012),sq=1+.022*math.sin(f*.42+i*1.3),h=.03,fL=(-.24,-.5,.1),fR=(.24,-.5,.1),hL=(-.5,-.42,.16),hR=(.5,-.42,.16),eyes='closed',mouth='yawn' if (i==0 and 8<f<20) or (wake and i in(1,3) and t<24) else 'flat')
        sit=dict(loc=(-.1,-.55,0),h=.03,fL=(-.24,-.52,.1),fR=(.24,-.52,.1),hL=(-.72,-.2,.12),hR=(.62,-.12,.62),yaw=0,roll=0,sq=1,look=(0,0))
        up=dict(h=.34,fL=(-.24,-.06,.1),fR=(.24,-.06,.1))
        P=keys([(0,sit),(5,dict(sq=1.03)),(10,dict(sq=1)),(18,dict(look=(0,0))),(20,dict(look=(0,.3))),(31,dict(look=(0,0))),(33,dict(look=(-1,.1),yaw=-.22,roll=-.05)),(41,dict(look=(-1,.1),yaw=-.22)),(43,dict(look=(1,.1),yaw=.22,roll=.05)),(48,dict(look=(1,.1),yaw=.22)),(50,dict(look=(0,-.1),yaw=0,roll=0,sq=.95)),(56,dict(sq=.93)),(60,dict(**up,sq=1.1,loc=(-.1,-.55,.18),hL=(-.8,-.1,1.35),hR=(.8,-.1,1.35),look=(0,1),pitch=.12)),(63,dict(sq=.94,loc=(-.1,-.55,0))),(65,dict(sq=1)),(68,dict(hL=(-.8,-.1,1.35),hR=(.8,-.1,1.35))),(71,dict(hL=(-.84,-.62,1.5),hR=(.84,-.62,1.5),pitch=0,look=(0,.8),sq=.93)),(73,dict(sq=1,look=(0,0)))] if True else [],f)
        P.setdefault('pitch',0); bl=f in(12,13,26,46,47,76)
        HERO.pose(**P,eyes='closed' if bl else('wide' if 57<f<70 else 'open'),mouth='flat' if 30<=f<55 else('open' if 57<f<70 else 'smile'))
        CASE.location=(.95,-.62,0); CASE.rotation_euler=(0,0,-.12)
        n=ease((f-62)/9); NOTE.hide_render=f<62; NOTE.location=(wob(f,.9,.5*(1-n)),-1.12,4.6-(4.6-2.02)*n) if f<71 else (0,-1.12,2.02+wob(f,.8,.015)); NOTE.rotation_euler=(0,wob(f,.9,.35*(1-n)),0)
        lights(215+85*op,0,72+83*op,1000*op,70*(1-op),.03+.32*op); aim(SLIT,(0,-.5,0)); aim(FILL,(0,0,.5)); aim(TOPL,(0,0,0)); RIM.location=(1.5,3.6,2.8); aim(RIM,(0,-.4,.6))
        z=ease(f/54)*.8 if f<54 else 0
        if T: cam((.12,-9.6+z*2.2,2.0),(.12,0,1.22-z*.1),60 if f<54 else 62,(0,-1,.6),.42,sy=.03)
        else: cam((0,-8.2+z*1.6,1.7),(0,0,1.0-z*.05+.42*ease((f-57)/9)),54 if f<54 else 50,(0,-1,.6),.42,sx=-.15 if f<54 else -.13)
    elif sh==3:
        use('H','K','O','KY')
        P=keys([(0,dict(loc=(0,.25,0),h=.34,yaw=0,roll=0,pitch=.25,sq=1,look=(0,-1),hL=(-.35,-.62,.62),hR=(.35,-.62,.62))),(4,dict(sq=.93)),(7,dict(pitch=-.05,sq=1.08,look=(.5,.5),hL=(-.62,-.1,.5),hR=(.5,-.55,1.5))),(9,dict(sq=1)),(15,dict(look=(.5,.5),hR=(.5,-.55,1.5),yaw=0)),(17,dict(hR=(.95,-.4,1.2),sq=.94,roll=.1)),(19,dict(hR=(-.2,.1,1.75),sq=1.06,roll=-.12,look=(-1,.5))),(22,dict(hR=(.62,-.1,.45),sq=1,roll=0,look=(0,0)))],t)
        HERO.pose(**P,eyes='closed' if t>=21 else('wide' if 5<t<17 else 'open'),mouth='o' if 5<t<17 else 'smile')
        for o in KEY.children: o.hide_render=t<5
        if t<18: h=P['hR']; KEY.location=(h[0]+P['loc'][0],h[1]+.0,h[2]+.62); KEY.rotation_euler=(0,wob(t,1.4,.08),0)
        else: u=(t-18)/5; KEY.location=(-.2-2.6*u,1.2+1.6*u,2.4+2.2*u-3.4*u*u); KEY.rotation_euler=(0,-u*9,0)
        day(); cam(*((0,-8.6,2.0),(0,0,1.62),60,(0,-.3,1),.38) if T else ((0,-7.4,1.75),(0,0,1.45),49,(0,-.3,1),.38,-.16))
    elif sh==4:
        use('H','K','P'); z=keys([(0,dict(z=-1.7,s=0)),(5,dict(z=.16,s=0)),(8,dict(z=0,s=0)),(24,dict(z=0,s=0))],t)['z']; s=1+(.05 if 5<=t<7 else 0)
        sw=wob(t,.75,.025) if t>7 else 0; HERO.pose(loc=(0,.4,z),h=2.62,hL=(-1.4,-.44,1.75),hR=(1.4,-.44,1.75),fL=(-.5,-.05,.1),fR=(.5,-.05,.1),roll=sw*1.6,sq=s,eyes='closed' if t in(14,15) else 'open',look=(0,-.5 if 8<t<13 else 0),mouth='open')
        PAGE.location=(0,-.05,1.62+z); PAGE.rotation_euler=(0,sw,0); day(); q=ease(t/24)
        cam(*((0,-9.2+.5*q,2.15),(0,0,2.25),58,(0,0,1.6),.5) if T else ((0,-8.3+.4*q,1.9),(0,0,1.8),41,(0,0,1.6),.5,-.17))
    elif sh==5:
        use('H','K','CI'); [setattr(o,'hide_render',True) for o in pot]
        j=TEX+'seq/%03d.png'%(1+t); 
        if os.path.exists(j): SCT.image=D.images.load(j,check_existing=True)
        e=t%8; eat=e in(3,4); HERO.pose(loc=(0,-1.02,.4),yaw=math.pi,h=.02,sq=1+(.04 if t in(12,13) else 0)+.01*math.sin(t),roll=wob(t,.5,.03),hR=(-.62,-.1,.2),hL=(-.5,-.35,.55) if eat else (-.72,-.12,.42),fL=(-.24,-.5,0),fR=(.24,-.5,0))
        lights(0,380,230,240,0,.22,(.8,.62,.66)); aim(SUN,(0,0,1)); aim(FILL,(0,0,1)); aim(TOPL,(0,0,0)); q=ease(t/24)
        cam(*((0,-9.4+.6*q,2.2),(0,0,1.95),54,(0,1,1.8),.5) if T else ((0,-8+.5*q,2.0),(0,0,1.5),47,(0,1,1.8),.5,-.17))
    elif sh==6:
        use('H','K','HG'); s=[ease((t-1)/4),ease((t-6)/4)]
        for r,u,k in zip(HANG,s,(0,1.7)): r.location.z=3.72+(1-u)*3.2; r.rotation_euler=(0,0 if u<1 else .05*math.exp(-(t-5-5*(k>0))*.22)*math.cos((t-5-5*(k>0))*1.1),0)
        P=keys([(0,dict(loc=(0,-.5,.56),h=.34,sq=1,roll=0,look=(-1,1),hL=(-.75,-.1,1.4),hR=(.72,-.12,.45))),(5,dict(sq=.95)),(6,dict(sq=1.05,look=(1,1),roll=.05,hL=(-.72,-.12,.45),hR=(.75,-.1,1.4))),(11,dict(sq=.96)),(13,dict(sq=1.05,look=(0,0),roll=0,hL=(-.78,-.1,1.3),hR=(.78,-.1,1.3))),(15,dict(sq=1)),(24,dict(sq=1))],t); w=wob(t,1.6,.07) if t>13 else 0; P['hL']=(P['hL'][0],P['hL'][1],P['hL'][2]+w); P['hR']=(P['hR'][0],P['hR'][1],P['hR'][2]-w)
        HERO.pose(**P,eyes='closed' if t in(19,20) else 'open',mouth='open' if t>12 else 'smile'); day()
        cam(*((0,-9.8,2.2),(0,0,2.45),53,(0,0,2.4),.55) if T else ((0,-9.2,2.2),(0,0,1.98),45,(0,0,2.2),.55,-.16))
    else:
        use('H','C','E'); [setattr(o,'hide_render',True) for o in C2.children]
        g=f-180
        if sh==7:
            P=keys([(0,dict(loc=(0,.62,-1.75),h=.34,sq=1,yaw=0,roll=0,pitch=0,hL=(-.55,-.55,1.8),hR=(.55,-.55,1.8),look=(0,0),fL=(-.24,-.06,.1),fR=(.24,-.06,.1))),(3,dict(loc=(0,.62,-.98),hL=(-.55,-.55,1.03),hR=(.55,-.55,1.03))),(6,dict(loc=(0,.62,-1.08),sq=.92,hL=(-.55,-.55,1.13),hR=(.55,-.55,1.13))),(9,dict(loc=(0,0,.85),sq=1.12,hL=(-.8,-.1,1.3),hR=(.85,-.1,.5))),(11,dict(loc=(0,-.02,0),sq=.84,hL=(-.8,-.1,.5))),(13,dict(sq=1.04)),(14,dict(sq=1,hL=(-.8,-.12,1.35))),(18,dict(yaw=0,loc=(0,-.02,0))),(20,dict(yaw=.95,hL=(-.65,-.12,.45),look=(.4,0))),(30,dict(loc=(3.5,-.02,0),yaw=.95))],t)
            if t>13 and t<18: P['hL']=(-.8+wob(t,1.7,.16),-.12,1.35)
            if t>=20: ph=(t-20)*1.55; P['fL']=(-.2,-.06-.26*math.sin(ph),.1+.16*max(0,math.cos(ph))); P['fR']=(.2,-.06+.26*math.sin(ph),.1+.16*max(0,-math.cos(ph))); P['loc']=(P['loc'][0],P['loc'][1],abs(math.sin(ph))*.07); P['roll']=.07*math.sin(ph)
            HERO.pose(**P,eyes='closed' if t in(12,) else 'open',mouth='open' if t>8 else 'smile')
            hr=Vector(P['hR']); hr.rotate(__import__('mathutils').Euler((0,0,P['yaw']))); w=Vector(P['loc'])+hr; CASE.scale=(.8,)*3; CASE.location=(w.x,w.y-.02,w.z-.62); CASE.rotation_euler=(0,wob(t,1.5,.1),P['yaw'])
            hx=P['loc'][0]
            for o in CASE.children: o.hide_render=t<7
        else: HERO.pose(vis=False); [setattr(o,'hide_render',True) for o in CASE.children]; hx=5
        for i,(c,x,y) in enumerate(EX):
            wk=[9,6,11,13,15,8,10,12,14,16,17][i]; aw=g>=wk; d=max(-1,min(1,(hx-x)/1.5)) if sh==7 else 0; pop=ease((g-wk)/3); front=y<1.5; z=-1.22+.42*pop+(.03*math.sin(f*.5+i)); hl=(-.42,-(y-.12),1.02-.42*pop+.1*0) if False else None
            top=-z+.1; hh=dict(hL=(-.38,-(y-.02),top),hR=(.38,-(y-.02),top)) if front and pop>.6 else dict(hL=(-.6,-.1,.5),hR=(.6,-.1,.5))
            kw=dict(yaw=.3*d,roll=wob(f,.4+i*.03,.02),eyes='open' if aw and (f+i*7)%31>1 else 'closed',look=(d,.15) if sh==7 else (0,.1),mouth='smile' if sh==8 else('o' if aw else 'flat'))
            if sh==8 and i==0:
                u=ease((t-3)/3); j=.13*abs(math.sin(t*.9))*(t>5); z+=.3*u+j*.6; hh=dict(hL=(-.38,-(y-.02),-z+.1),hR=(.62+wob(t,1.3,.1)*u,-.2,.5+1.0*u)); kw.update(mouth='open' if t>4 else 'smile',eyes='wide' if t<20 else 'open')
                k=ease((t-12)/3)
                if k>0: hh['hL']=(-.92,-.5,.55+.75*k); C2.location=(x-.92,y-.55,z+.55+.75*k-.42); [setattr(o,'hide_render',False) for o in C2.children]
            c.pose((x,y,z),**kw,**hh)
        day(); q=ease(t/30)
        cam(*((0,-10.4,1.75),(0,0,.9),56,(0,.3,.6),.45,0,.02) if T else ((0,-9.4,1.5),(0,0,.45),44,(0,.3,.6),.45,-.0 if sh==7 else 0))
def day(): lights(0,1530,310,0,135,.4); SUN.location=(-6,-6,8.5); aim(SUN,(0,0,.8)); aim(FILL,(0,0,1)); RIM.location=(4,3.5,5); aim(RIM,(0,0,1))
# freeze every rounded shape once, so nothing is recalculated per frame
for o in D.objects: o.hide_render=False
dg=bpy.context.evaluated_depsgraph_get(); dg.update(); FZ=[(o,D.meshes.new_from_object(o.evaluated_get(dg))) for o in D.objects if o.type=='MESH' and len(o.modifiers)]
for o,me in FZ: o.modifiers.clear(); o.data=me
D.objects.remove(LID)
R=S.render
if os.environ.get('CY'):
    R=S.render; R.engine='CYCLES'; cy=S.cycles; pr=bpy.context.preferences.addons['cycles'].preferences; pr.compute_device_type='METAL'; pr.get_devices(); [setattr(d,'use',True) for d in pr.devices]; cy.device='GPU'
    cy.samples=SPP; cy.use_adaptive_sampling=True; cy.adaptive_threshold=.03; cy.use_denoising=True; cy.denoiser='OPENIMAGEDENOISE'; cy.denoising_use_gpu=True; cy.max_bounces=5; cy.diffuse_bounces=3; cy.glossy_bounces=2; cy.sample_clamp_indirect=4; R.use_persistent_data=True
else:
    R.engine=next(e for e in ('BLENDER_EEVEE','BLENDER_EEVEE_NEXT') if e in [i.identifier for i in R.bl_rna.properties['engine'].enum_items] or e=='BLENDER_EEVEE_NEXT'); ev=S.eevee
    for k,v in dict(taa_render_samples=SPP,use_raytracing=True,use_shadows=True,shadow_ray_count=int(os.environ.get('SR','1')),shadow_step_count=4,use_fast_gi=True,fast_gi_distance=3,bokeh_max_size=60).items():
        try: setattr(ev,k,v)
        except Exception as e: print('EEVEE opt',k,e)
R.resolution_x,R.resolution_y=(1080,1920) if T else (1920,1080); R.resolution_percentage=PCT; S.view_settings.view_transform='Khronos PBR Neutral'; S.view_settings.exposure=-.12; R.image_settings.file_format='JPEG'; R.image_settings.quality=94
os.makedirs(OUT,exist_ok=True); import time
for f in FR:
    t0=time.time(); frame(f); random.seed(f//3); [setattr(m.inputs['Location'],'default_value',[random.uniform(-.035,.035) for _ in range(3)]) for m in BOIL]
    R.filepath=f'{OUT}/{f:04}.jpg'; bpy.ops.render.render(write_still=True); print('FRAME',f,round(time.time()-t0,1),flush=True)
