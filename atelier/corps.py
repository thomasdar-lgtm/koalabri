"""Atelier Koalabri : personnages 3D (corps MakeHuman, CC0) posés et rendus avec Blender.
Repère : Z en haut, le personnage regarde vers -Y, sa gauche est vers +X. Unité : mètre."""
import bpy, bmesh, gzip, json, math, numpy as np
from mathutils import Vector as V, Matrix as M, Quaternion as Q
D='/home/claude/mpfb2/src/mpfb/data/'
_v=[];_f={};_g=None
for l in open(D+'3dobjs/base.obj'):
    if l[:2]=='v ':a=l.split();_v.append((float(a[1])/10,-float(a[3])/10,float(a[2])/10))
    elif l[:2]=='g ':_g=l.split()[1]
    elif l[:2]=='f ':_f.setdefault(_g,[]).append([int(x.split('/')[0])-1 for x in l.split()[1:]])
BASE=np.array(_v)
RIG=json.load(open(D+'rigs/standard/rig.game_engine.json'));RIG=RIG.get('bones',RIG)
POIDS=json.load(open(D+'rigs/standard/weights.game_engine.json'))['weights']
SCALP={int(k) for k in json.load(gzip.open(D+'uv_layers/scalp_solid.json.gz'))} if False else None
def cible(v,nom,k=1.):
    for l in gzip.open(D+'targets/'+nom+'.target.gz','rt'):
        a=l.split()
        if len(a)==4 and a[0][0]!='#':v[int(a[0])]+=k*np.array((float(a[1]),-float(a[3]),float(a[2])))/10
def poids(*noms):
    w=np.zeros(len(BASE))
    for n in noms:
        for i,x in POIDS.get(n,[]):w[i]+=x
    return w
def col(h,g=2.2):
    h=h.lstrip('#');return tuple((int(h[i:i+2],16)/255)**g for i in(0,2,4))+(1,)
def mat(nom,c,rough=.6,sss=0,spec=.3,emit=0):
    m=bpy.data.materials.get(nom)
    if m:return m
    m=bpy.data.materials.new(nom);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value=col(c) if isinstance(c,str) else c;b.inputs['Roughness'].default_value=rough;b.inputs['Specular IOR Level'].default_value=spec
    if sss:b.inputs['Subsurface Weight'].default_value=sss;b.inputs['Subsurface Radius'].default_value=(.02,.008,.005);b.inputs['Subsurface Scale'].default_value=1
    if emit:b.inputs['Emission Color'].default_value=col(c);b.inputs['Emission Strength'].default_value=emit
    return m
def objet(nom,vs,fs,m,lisse=1):
    me=bpy.data.meshes.new(nom);me.from_pydata([tuple(x) for x in vs],[],fs);me.update()
    o=bpy.data.objects.new(nom,me);bpy.context.collection.objects.link(o);me.materials.append(m)
    if lisse:me.shade_smooth()
    return o
def vider():
    bpy.ops.wm.read_factory_settings(use_empty=True)

def ombre(h,k=.72):
    h=h.lstrip('#');return '#'+''.join('%02X'%int(int(h[i:i+2],16)*k) for i in(0,2,4))

_f_corps=sorted({i for f in _f['body'] for i in f});REFTETE=.1477

class Perso:
    def __init__(s,nom='p',sexe='male',age='young',peau='#E9AE88',haut='#FFC21A',bas='#24438F',chaussures='#1B2747',cheveux='#3A2216',coiffe='court',yeux=1,bouche='',manches=1,torse_nu=0,taille=1.,sourcils=0,corps='averagemuscle-averageweight',plus=(),short=0):
        s.nom=nom;s.age=age;v=BASE.copy()
        s.plus=plus
        cible(v,f'macrodetails/caucasian-{sexe}-{age}');cible(v,f'macrodetails/universal-{sexe}-{age}-{corps}')
        for n,k in plus:cible(v,n,k)
        # style : yeux plus grands, visage plus doux, tête et mains un peu plus fortes que nature
        for c in 'lr':cible(v,f'eyes/{c}-eye-scale-incr',1.7);cible(v,f'eyes/{c}-eye-height2-incr',.6)
        cible(v,'head/head-oval',.5)
        if yeux<=0:
            for c in('left','right'):cible(v,f'expression/units/caucasian/eye-{c}-closure',1.)
        if bouche=='sourire':cible(v,'expression/units/caucasian/mouth-corner-puller',.7)
        if yeux==.5:
            for c in('left','right'):cible(v,f'expression/units/caucasian/eye-{c}-closure',.55)
        if bouche=='demi':
            q=v.copy();cible(q,'expression/units/caucasian/mouth-corner-puller',1.1);v+=(q-v)*np.clip(.5+v[:,0]/.02,0,1)[:,None]
            q=v.copy();cible(q,'expression/units/caucasian/mouth-depression',.9);v+=(q-v)*np.clip(.5-v[:,0]/.02,0,1)[:,None]
            q=v.copy();cible(q,'expression/units/caucasian/eye-right-closure',.45);v[:]=q
        if bouche=='ouverte':cible(v,'expression/units/caucasian/mouth-open',.9)
        if bouche=='souffle':cible(v,'expression/units/caucasian/mouth-pursing',1.)
        if sourcils<0:
            for c in('left','right'):cible(v,f'expression/units/caucasian/eyebrows-{c}-inner-up',.8)
        def jt(n):return v[sorted({i for f in _f[n] for i in f})].mean(0)
        def pt(d):return jt(d['cube_name']) if d['strategy']=='CUBE' else v[d['vertex_indices']].mean(0)
        wt=poids('head');cen=pt(RIG['head']['head']);k=1.24 if age=='young' else (1.1 if age=='child' else 1.02);s.k=k
        for g in [g for g in _f if g.startswith('joint-') and any(t in g for t in('head','eye','mouth','jaw','tongue'))]:
            for f in _f[g]:wt[f]=1
        for g in _f:
            if 'eye' in g or 'teeth' in g or 'tongue' in g or 'hair' in g:
                for f in _f[g]:wt[f]=1
        v+= (v-cen)*(k-1)*np.minimum(wt,1)[:,None]
        for c in 'lr':
            ns=[n for n in RIG if n.endswith('_'+c) and any(n.startswith(t) for t in('hand','index','middle','ring','pinky','thumb'))]
            w=poids(*ns)
            for g in _f:
                if g.startswith(f'joint-{c}-finger') or g==f'joint-{c}-hand':
                    for f in _f[g]:w[f]=1
            v+=(v-pt(RIG['hand_'+c]['head']))*.12*np.minimum(w,1)[:,None]
        v*=taille;s.taille=taille
        s.os={n:(V(pt(b['head'])),V(pt(b['tail'])),b['roll'],b['parent']) for n,b in RIG.items()}
        s.oeil={c:V(jt(f'joint-{c}-eye')) for c in 'lr'}
        # --- squelette
        a=bpy.data.armatures.new(nom);s.arm=bpy.data.objects.new(nom,a);bpy.context.collection.objects.link(s.arm)
        bpy.context.view_layer.objects.active=s.arm;bpy.ops.object.mode_set(mode='EDIT')
        for n,(h,t,ro,pa) in s.os.items():
            e=a.edit_bones.new(n);e.head=h;e.tail=t if (t-h).length>1e-4 else h+V((0,0,.05));e.roll=ro
        for n,(h,t,ro,pa) in s.os.items():
            if pa:a.edit_bones[n].parent=a.edit_bones[pa]
        bpy.ops.object.mode_set(mode='OBJECT');s.arm.hide_render=True
        s.repos={n:b.matrix_local.copy() for n,b in a.bones.items()}
        # --- peau et vêtements
        s.v=v;corpsf=_f['body'];s.obs=[]
        pe=mat('peau'+peau,peau,.55,.12,.25);W=lambda *n:poids(*n)
        spine=W('spine_01','spine_02','spine_03','clavicle_l','clavicle_r');bras=W('upperarm_l','upperarm_r');ab=W('lowerarm_l','lowerarm_r');main=W(*[n for n in RIG if any(n.startswith(t) for t in('hand','index','middle','ring','pinky','thumb'))])
        pel=W('pelvis');jb=W('thigh_l','thigh_r','calf_l','calf_r');pied=W('foot_l','foot_r','ball_l','ball_r');cou=W('neck_01');tete=W('head')
        z=v[:,2];hz=s.os['pelvis'][1].z;ch=s.os['foot_l'][0].z
        hautv=(spine+bras+ (ab if manches else 0)+pel*(z>hz-.075*taille))>.5
        if not manches:hautv&=~(ab>.02)
        hautv&=~(cou+tete>.62);hautv&=~(main>.38)
        basv=(pel+jb+spine*(z<hz+.03*taille))>.5;basv&=~(pied>.6)
        if short:basv&=z>s.os['calf_l'][0].z+.10*taille
        piedv=(pied>.35)&(z<ch+.055*taille)
        def morceau(nomp,sel,ecart,m,it,ep,lissage=3,fini=None):
            fs=[f for f in corpsf if all(sel[i] for i in f)];ids=sorted({i for f in fs for i in f});ix={i:k for k,i in enumerate(ids)}
            o=objet(nom+nomp,v[ids],[[ix[i] for i in f] for f in fs],m);bm=bmesh.new();bm.from_mesh(o.data)
            bord={x.index for x in bm.verts if x.is_boundary}
            bl=[x for x in bm.verts if x.index in bord]
            for _ in range(60):
                nc={x:sum((e.other_vert(x).co for e in x.link_edges if e.is_boundary),V())/max(1,sum(e.is_boundary for e in x.link_edges)) for x in bl}
                for x in bl:x.co=x.co.lerp(nc[x],.5)
            for _ in range(it):bmesh.ops.smooth_vert(bm,verts=[x for x in bm.verts if x.index not in bord],factor=.5,use_axis_x=1,use_axis_y=1,use_axis_z=1)
            bm.normal_update();dep=[(x,x.normal*(ecart if not callable(ecart) else ecart(x.co))) for x in bm.verts]
            for x,d in dep:x.co+=d
            for _ in range(2):bmesh.ops.smooth_vert(bm,verts=[x for x in bm.verts if x.index not in bord],factor=.4,use_axis_x=1,use_axis_y=1,use_axis_z=1)
            if fini and manches:
                # poignets : coupe nette perpendiculaire à l'avant-bras
                n0=len(bm.verts);bm.verts.ensure_lookup_table()
                for c in 'lr':
                    A,B=s.os['lowerarm_'+c][0],s.os['hand_'+c][0];d=(B-A).normalized();dans=lambda x:0<(x-A).dot(d) and ((x-A)-d*(x-A).dot(d)).length<.10*taille
                    F=[f for f in bm.faces if all(dans(x.co) for x in f.verts)];tb=[(x.co-A).dot(d) for x in bm.verts if x.is_boundary and dans(x.co)]
                    if not F or not tb:continue
                    P=A+d*(min(tb)-.030*taille);bmesh.ops.bisect_plane(bm,geom=F+list({e for f in F for e in f.edges})+list({x for f in F for x in f.verts}),plane_co=P,plane_no=d,dist=1e-5)
                    for f in bm.faces:
                        m_=f.calc_center_median()
                        if dans(m_) and (m_-P).dot(d)>0:f.material_index=1
                bm.verts.index_update();bm.verts.ensure_lookup_table()
                for x in list(bm.verts)[n0:]:
                    q=min((e.other_vert(x) for e in x.link_edges if e.other_vert(x).index<n0),key=lambda y:(y.co-x.co).length,default=bm.verts[0]);ids.append(ids[q.index])
            bm.to_mesh(o.data);bm.free()
            if fini:o.data.materials.append(fini[0])
            s.lier(o,ids,lissage,ep);return o
        cache=np.zeros(len(v),bool)
        if not torse_nu:s.haut=morceau('haut',hautv,lambda c:(.020 if c.z<hz+.05*taille else .015)*taille,mat('haut'+haut,haut,.85,0,.1),22,.008*taille,3,(mat('bord'+haut,ombre(haut),.9,0,.1),2));cache|=hautv
        s.bas=morceau('bas',basv,lambda c:(.012+.016*max(0,min(1,(s.os['calf_l'][0].z+.10*taille-c.z)/(.25*taille))))*taille,mat('bas'+bas,bas,.85,0,.1),12,.006*taille);cache|=basv
        if chaussures:s.chausser(piedv,chaussures);cache|=piedv
        # la peau sous les vêtements est retirée, sauf une marge aux bords
        ad=[set() for _ in range(len(v))]
        for f in corpsf:
            for i in f:ad[i].update(f)
        pr=cache.copy()
        for _ in range(3):pr=np.array([pr[i] and all(pr[j] for j in ad[i]) for i in range(len(v))])
        fs=[f for f in corpsf if not all(pr[i] for i in f)];ids=sorted({i for f in fs for i in f});ix={i:k for k,i in enumerate(ids)}
        n_=objet('n',v,corpsf,pe);nn=np.array([tuple(x.normal) for x in n_.data.vertices]);bpy.data.objects.remove(n_)
        rentre=np.array([cache[i] and all(cache[j] for j in ad[i]) if ad[i] else False for i in range(len(v))]);vp=v.copy();vp[rentre]-=nn[rentre]*.009*taille
        s.peau=objet(nom+'peau',vp[ids],[[ix[i] for i in f] for f in fs],pe);s.lier(s.peau,ids,0,0)
        s.visage(yeux,cheveux,coiffe,sourcils)
        bpy.context.view_layer.update()
    def chausser(s,sel,c):
        """Chaussure : enveloppe convexe du pied, tige et semelle."""
        t=s.taille;v=s.v;cu=mat('ch'+c,c,.5,0,.4);se=mat('semelle','#EDEFF5',.6);la=mat('lacet','#FFFFFF',.7)
        for k,sg in(('l',1),('r',-1)):
            P=v[sel&(v[:,0]*sg>0)];an=s.os['foot_'+k][0];bz=P[:,2].min()
            def coque(pts,nm,m,ep,sub=2):
                bm=bmesh.new();[bm.verts.new(x) for x in pts];h=bmesh.ops.convex_hull(bm,input=bm.verts);bmesh.ops.delete(bm,geom=list({x for x in h['geom_interior'] if isinstance(x,bmesh.types.BMVert)}|{x for x in h['geom_unused'] if isinstance(x,bmesh.types.BMVert)}),context='VERTS')
                me=bpy.data.meshes.new(nm);bm.to_mesh(me);bm.free();o=bpy.data.objects.new(s.nom+nm+k,me);bpy.context.collection.objects.link(o);me.materials.append(m)
                rm=o.modifiers.new('r','REMESH');rm.mode='VOXEL';rm.voxel_size=.006*t;sm=o.modifiers.new('s','SMOOTH');sm.iterations=12;sm.factor=.6;d=o.modifiers.new('d','DISPLACE');d.strength=ep*t;d.mid_level=0
                me2=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()));o.modifiers.clear();o.data=me2;me2.shade_smooth();return o
            bas=[tuple(x) for x in P if x[2]<an.z-.008*t]
            o1=coque(bas,'pied',cu,.011)
            tige=[tuple(an+V((math.cos(a)*r_,math.sin(a)*r_*1.15+.012*t,zz))*1) for zz,r_ in((-.035*t,.044*t),(.0,.043*t),(.035*t,.043*t)) for a in [i*math.pi/8 for i in range(16)]]
            o2=coque(tige,'tige',cu,.004)
            sem=[(x,y,zz) for x,y,z in bas for zz in(bz-.012*t,bz+.012*t) if z<bz+.035*t];o3=coque(sem,'sem',se,.015)
            for o in(o1,o2,o3):
                o.parent=s.arm;f=o.vertex_groups.new(name='foot_'+k);b=o.vertex_groups.new(name='ball_'+k);yb=s.os['ball_'+k][0].y
                for x in o.data.vertices:
                    w=max(0,min(1,(yb+.02*t-x.co.y)/(.04*t)));f.add([x.index],1-w,'REPLACE');b.add([x.index],w,'REPLACE')
                a=o.modifiers.new('os','ARMATURE');a.object=s.arm;s.obs.append(o)
    def lier(s,o,ids,lissage,ep):
        o.parent=s.arm;ix={}
        for k,i in enumerate(ids):ix.setdefault(i,[]).append(k)
        for n,l in POIDS.items():
            g=None
            for i,w in l:
                if i in ix and w>.001:
                    g=g or o.vertex_groups.new(name=n);g.add(ix[i],w,'REPLACE')
        a=o.modifiers.new('os','ARMATURE');a.object=s.arm;a.use_deform_preserve_volume=True
        if lissage:
            c=o.modifiers.new('plis','CORRECTIVE_SMOOTH');c.iterations=lissage*4;c.factor=.5;c.smooth_type='LENGTH_WEIGHTED'
        if ep:
            e=o.modifiers.new('ep','SOLIDIFY');e.thickness=ep;e.offset=1
        u=o.modifiers.new('sub','SUBSURF');u.levels=u.render_levels=1;s.obs.append(o)
    def tetelie(s,o):
        """Objet rigide accroché à la tête, construit en position de repos."""
        o.parent=s.arm;g=o.vertex_groups.new(name='head');g.add(range(len(o.data.vertices)),1,'REPLACE');a=o.modifiers.new('os','ARMATURE');a.object=s.arm;s.obs.append(o)
    def visage(s,yeux,cheveux,coiffe,sourcils):
        v=s.v;t=s.taille
        blanc=mat('oeil','#FFFFFF',.15,0,.5);iris=mat('iris','#4A2C1A',.2,0,.6);noir=mat('pupille','#0B0B12',.1,0,.8);refl=mat('reflet','#FFFFFF',.1,0,0,2)
        s.yeux=[]
        for c in 'lr':
            ids=sorted({i for f in _f[f'helper-{c}-eye'] for i in f});p=v[ids];cen=V(p.mean(0));q=(p.max(0)-p.min(0)).max()/2
            if yeux<=0:continue
            def disque(R,ang,m,nm):
                bm=bmesh.new();bmesh.ops.create_uvsphere(bm,u_segments=32,v_segments=24,radius=R)
                if ang<180:bmesh.ops.delete(bm,geom=[x for x in bm.verts if x.co.z<R*math.cos(math.radians(ang))],context='VERTS')
                me=bpy.data.meshes.new(nm);bm.to_mesh(me);bm.free();me.shade_smooth();o=bpy.data.objects.new(s.nom+nm,me);bpy.context.collection.objects.link(o);me.materials.append(m);return o
            for R,an,m,nm in((q,180,blanc,'b'),(q*1.02,37,iris,'i'),(q*1.035,20,noir,'p'),(q*1.05,7,refl,'r')):
                o=disque(R,an,m,nm+c);d=V((0,-1,0)) if nm!='r' else V((.28,-1,.3)).normalized()
                o.data.transform(M.Translation(cen)@d.to_track_quat('Z','Y').to_matrix().to_4x4());s.tetelie(o)
        # sourcils : posés sur la peau, tirés par lancer de rayon
        from mathutils.bvhtree import BVHTree
        arb=BVHTree.FromPolygons([V(x) for x in v],_f['body']);che=mat('chev'+cheveux,cheveux,.55,0,.35)
        for c,sg in(('l',1),('r',-1)):
            e=s.oeil[c];pts=[];qs=abs(e.x)/(.0385*t)*(.8 if s.age=='baby' else 1)
            for k in range(7):
                u=k/6;x=e.x+sg*(-.019+.043*u)*t*1.1*qs;zz=e.z+(.0215+.006*math.sin(u*math.pi*.8)+( .006*(1-u) if sourcils<0 else -.003*(1-u)))*t*1.1*qs
                h=arb.ray_cast(V((x,-1,zz)),V((0,1,0)))
                if h[0]:pts.append(h[0]+h[1]*.0008)
            cu=bpy.data.curves.new('s','CURVE');cu.dimensions='3D';cu.bevel_depth=.0036*t*qs*(.6 if s.age=='baby' else 1);cu.bevel_resolution=3;sp=cu.splines.new('POLY');sp.points.add(len(pts)-1)
            for q,x,k in zip(sp.points,pts,range(9)):q.co=(*x,1);q.radius=[.75,1,1.05,1,.85,.6,.25][min(k,6)]
            o=bpy.data.objects.new('sc',cu);bpy.context.collection.objects.link(o);dg=bpy.context.evaluated_depsgraph_get();me=bpy.data.meshes.new_from_object(o.evaluated_get(dg));bpy.data.objects.remove(o)
            o=bpy.data.objects.new(s.nom+'sourcil'+c,me);bpy.context.collection.objects.link(o);me.materials.clear();me.materials.append(che);me.shade_smooth();s.tetelie(o)
        if coiffe:s.coiffer(arb,che,coiffe)
    def coiffer(s,arb,m,coiffe):
        """Chevelure : une calotte tirée du crâne, épaissie en mèches."""
        t=s.taille;e=(s.oeil['l']+s.oeil['r'])/2;ks=(s.v[_f_corps][:,2].max()-e.z)/REFTETE*1.24;c=e+V((0,.082*ks,.022*ks));bm=bmesh.new();bmesh.ops.create_uvsphere(bm,u_segments=96,v_segments=64,radius=1)
        long=coiffe in('long','queue');sup=[]
        for x in bm.verts:
            d=x.co.normalized();h=arb.ray_cast(c+d*.5,-d);p=h[0] if h[0] else c+d*.09*ks
            az=math.degrees(math.atan2(d.x,-d.y));el=math.degrees(math.asin(d.z));aa=abs(az)
            # limite des cheveux : front, tempes, tour d'oreille, nuque
            lim=np.interp(aa,[0,35,58,72,84,100,120,180],[37,33,22,2,-2,8,-26,-38] if not long else [37,33,22,0,-16,-30,-42,-46])
            lim+=1.6*math.sin(az*.10+.6)
            r=el-lim
            if r<0:sup.append(x);x.co=p;continue
            bord=min(1,r/16);ep=(.010+.020*max(0,d.z)**1.2+.010*max(0,-d.y)*max(0,d.z)*2)*ks
            if coiffe=='ras':ep=(.006+.006*max(0,d.z))*ks
            me_=math.sin(az*.21+el*.10)*.0035+math.sin(az*.47-el*.13+1.3)*.0022
            x.co=p+d*((ep*(bord**.6)+me_*ks*bord*(0 if coiffe=='ras' else 1)))-d*.003*(1-bord)
        bmesh.ops.delete(bm,geom=sup,context='VERTS')
        bmesh.ops.delete(bm,geom=[x for x in bm.verts if not x.link_faces],context='VERTS')
        bl=[x for x in bm.verts if x.is_boundary]
        for _ in range(14):
            nc={x:sum((e.other_vert(x).co for e in x.link_edges if e.is_boundary),V())/max(1,sum(e.is_boundary for e in x.link_edges)) for x in bl}
            for x in bl:x.co=x.co.lerp(nc[x],.5)
        for x in bl:
            d=(x.co-c).normalized();h=arb.ray_cast(c+d*.5,-d)
            if h[0]:x.co=h[0]-d*.002
        for _ in range(3):bmesh.ops.smooth_vert(bm,verts=[x for x in bm.verts if not x.is_boundary],factor=.4,use_axis_x=1,use_axis_y=1,use_axis_z=1)
        me=bpy.data.meshes.new('chev');bm.to_mesh(me);bm.free();me.shade_smooth();o=bpy.data.objects.new(s.nom+'chev',me);bpy.context.collection.objects.link(o);me.materials.append(m);s.tetelie(o)
        if coiffe=='queue':
            pts=[c+V((0,.10,.03))*ks,c+V((0,.15,.03))*ks,c+V((0,.175,-.03))*ks,c+V((0,.165,-.10))*ks,c+V((0,.15,-.16))*ks];tube(s.nom+'queue',pts,[.02*ks,.032*ks,.034*ks,.026*ks,.006*ks],m,s)
    # ------------ pose
    def maj(s):bpy.context.view_layer.update()
    def raz(s):
        for b in s.arm.pose.bones:b.matrix_basis=M()
        s.arm.matrix_world=M();s.maj()
    def place(s,x=0,y=0,z=0,cap=0,couche=0,roul=0):
        """Place le bassin. cap : degrés autour de Z. couche : bascule en arrière (90 = sur le dos). roul : roulis du corps couché."""
        p=s.os['pelvis'][0];s.arm.matrix_world=M.Translation((x,y,z))@M.Rotation(math.radians(cap),4,'Z')@M.Rotation(math.radians(-couche),4,'X')@M.Rotation(math.radians(roul),4,'Z')@M.Translation(-p);s.maj()
    def tourne(s,os,axe,deg,local=1):
        """Tourne un os autour d'un axe du corps (x : flexion avant positive, y : inclinaison, z : rotation)."""
        b=s.arm.pose.bones[os];R=M.Rotation(math.radians(deg),4,V({'x':(1,0,0),'y':(0,-1,0),'z':(0,0,1)}[axe]) if isinstance(axe,str) else V(axe))
        m=b.matrix.copy();h=m.to_translation();b.matrix=M.Translation(h)@R@M.Translation(-h)@m;s.maj()
    def plie(s,deg,rep=(.25,.4,.35)):
        for o,k in zip(('spine_01','spine_02','spine_03'),rep):s.tourne(o,'x',deg*k)
    def pos(s,os,queue=0):b=s.arm.pose.bones[os];return s.arm.matrix_world@(b.tail if queue else b.head)
    def _vers(s,os,dirw,pole=None):
        """Oriente un os vers une direction du monde ; pole règle la torsion (sens de pliure du membre)."""
        b=s.arm.pose.bones[os];inv=s.arm.matrix_world.to_3x3().inverted();d=(inv@V(dirw)).normalized();m=b.matrix.copy();h=m.to_translation()
        q=m.to_3x3().col[1].normalized().rotation_difference(d);r=(q.to_matrix()@m.to_3x3());b.matrix=M.Translation(h)@r.to_4x4();s.maj()
    def membre(s,quoi,c,cible,pole):
        """Cinématique inverse à deux os. quoi : 'bras' ou 'jambe' ; cible : poignet ou cheville ; pole : vers où pointe le coude ou le genou."""
        o1,o2,o3=(('upperarm_','lowerarm_','hand_') if quoi=='bras' else('thigh_','calf_','foot_'));a=s.pos(o1+c);k=V(cible);L1=(s.pos(o2+c)-a).length;L2=(s.pos(o3+c)-s.pos(o2+c)).length
        d=k-a;n=min(d.length,(L1+L2)*.999);d.normalize();x=(L1*L1-L2*L2+n*n)/(2*n);hh=math.sqrt(max(0,L1*L1-x*x));pl=V(pole)-a if False else V(pole);pl=(pl-d*pl.dot(d)).normalized()
        co=a+d*x+pl*hh;s._vers(o1+c,co-a);s._vers(o2+c,(a+d*n)-co);return (k-(a+d*n)).length
    def epaule(s,c,haut=0,avant=0):
        sg=1 if c=='l' else -1;s.tourne('clavicle_'+c,'y',-sg*haut);s.tourne('clavicle_'+c,'z',-sg*avant)
    def main(s,c,doigts,paume,pli=12,pouce=0,ecart=0,plis=None):
        """doigts : direction des doigts, paume : direction vers laquelle regarde la paume (monde). pli : fermeture en degrés par phalange."""
        b=s.arm.pose.bones['hand_'+c];inv=s.arm.matrix_world.to_3x3().inverted();y=(inv@V(doigts)).normalized();n=(inv@V(paume));n=(n-y*n.dot(y)).normalized()
        # repère de repos : axe des doigts et normale de paume mesurés sur le corps
        r=s.repos;P=lambda o:r[o].to_translation();dr=(P('middle_01_'+c)-P('hand_'+c)).normalized();la=(P('index_01_'+c)-P('pinky_01_'+c)).normalized();nr=dr.cross(la)*(1 if c=='l' else -1);nr=-nr if False else nr;nr=(nr-dr*nr.dot(dr)).normalized();nr=nr*s.signe(c,nr)
        A=M((dr,nr,dr.cross(nr))).transposed();B=M((y,n,y.cross(n))).transposed();R=B@A.inverted();h=b.matrix.to_translation()
        b.matrix=M.Translation(h)@(R@r['hand_'+c].to_3x3()).to_4x4();s.maj()
        lat=lambda o:None
        for k,f in enumerate(('index','middle','ring','pinky')):
            for j in(1,2,3):
                bb=s.arm.pose.bones[f'{f}_0{j}_{c}'];m=bb.matrix.copy();hh=m.to_translation();ax=(R@(dr.cross(nr))).normalized();pp=(plis[k] if plis else pli)*(1 if j<3 else .7)
                rr=M.Rotation(math.radians(pp),3,ax);
                if j==1 and ecart:rr=M.Rotation(math.radians((1.5-k)*ecart)*(1 if c=='l' else -1)*1,3,(R@nr).normalized())@rr
                bb.matrix=M.Translation(hh)@(rr@m.to_3x3()).to_4x4();s.maj()
        for j in(1,2,3):
            bb=s.arm.pose.bones[f'thumb_0{j}_{c}'];m=bb.matrix.copy();hh=m.to_translation();rr=M.Rotation(math.radians(pouce*(.5 if j==1 else 1)),3,(R@dr).normalized().cross((R@nr).normalized())*0.6+(R@nr).normalized()*(-.8 if c=='l' else .8));bb.matrix=M.Translation(hh)@(rr@m.to_3x3()).to_4x4();s.maj()
    def signe(s,c,nr):
        # la paume est du côté où le pouce avance
        r=s.repos;P=lambda o:r[o].to_translation();return 1 if (P('thumb_03_'+c)-P('index_01_'+c)).dot(nr)>0 else -1
    def regarde(s,point,part=.35):
        """Tourne cou et tête pour regarder un point du monde."""
        for o,k in(('neck_01',part),('head',1)):
            b=s.arm.pose.bones[o];e=s.pos('head')+ (s.arm.matrix_world.to_3x3()@s.arm.pose.bones['head'].matrix.to_3x3()@(s.repos['head'].to_3x3().inverted()@V((0,-.08,.07))))
            f=(s.arm.matrix_world.to_3x3()@s.arm.pose.bones['head'].matrix.to_3x3()@s.repos['head'].to_3x3().inverted()@V((0,-1,0))).normalized();q=f.rotation_difference((V(point)-e).normalized());q=Q().slerp(q,k)
            inv=s.arm.matrix_world.to_3x3().inverted();R=inv@q.to_matrix()@s.arm.matrix_world.to_3x3();m=b.matrix.copy();h=m.to_translation();b.matrix=M.Translation(h)@(R@m.to_3x3()).to_4x4();s.maj()

def tube(nom,pts,rs,m,p=None):
    cu=bpy.data.curves.new(nom,'CURVE');cu.dimensions='3D';cu.bevel_depth=1;cu.bevel_resolution=8;cu.resolution_u=12;cu.use_fill_caps=True;sp=cu.splines.new('NURBS');sp.points.add(len(pts)-1);sp.use_endpoint_u=True;sp.order_u=3
    for q,x,r in zip(sp.points,pts,rs if hasattr(rs,'__len__') else [rs]*len(pts)):q.co=(*x,1);q.radius=r
    o=bpy.data.objects.new(nom,cu);bpy.context.collection.objects.link(o)
    me=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()));bpy.data.objects.remove(o);o=bpy.data.objects.new(nom,me);bpy.context.collection.objects.link(o);me.materials.clear();me.materials.append(m);me.shade_smooth()
    if p:p.tetelie(o)
    return o
def boite(nom,dim,pos,m,rot=(0,0,0),bis=.01):
    bm=bmesh.new();bmesh.ops.create_cube(bm,size=1);me=bpy.data.meshes.new(nom);bm.to_mesh(me);bm.free();o=bpy.data.objects.new(nom,me);bpy.context.collection.objects.link(o);o.scale=dim;o.location=pos;o.rotation_euler=[math.radians(a) for a in rot];me.materials.append(m)
    bpy.context.view_layer.update();me.transform(M.Diagonal((*dim,1)));o.scale=(1,1,1)
    if bis:b=o.modifiers.new('b','BEVEL');b.width=bis;b.segments=4;me.shade_smooth()
    return o
def scene(cam,vise,ortho=0,focale=50,w=640,h=400,ech=40,sol=0,nuit=0,soir=0):
    sc=bpy.context.scene;sc.render.engine='CYCLES';sc.cycles.samples=ech;sc.cycles.use_denoising=True;sc.cycles.max_bounces=5;sc.cycles.filter_width=1.0;sc.cycles.denoising_prefilter='ACCURATE';sc.cycles.denoising_input_passes='RGB_ALBEDO_NORMAL';sc.render.use_persistent_data=True;sc.render.resolution_x=w;sc.render.resolution_y=h;sc.render.film_transparent=True;sc.render.image_settings.file_format='PNG';sc.render.image_settings.color_mode='RGBA'
    sc.view_settings.view_transform='Standard';sc.view_settings.look='None';sc.render.threads_mode='AUTO'
    w_=bpy.data.worlds.new('w');sc.world=w_;w_.use_nodes=True;w_.node_tree.nodes['Background'].inputs[0].default_value=(.55,.68,1,1);w_.node_tree.nodes['Background'].inputs[1].default_value=.55 if not nuit else .40
    c=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',c);bpy.context.collection.objects.link(co);co.location=cam;co.rotation_euler=(V(vise)-V(cam)).to_track_quat('-Z','Y').to_euler();c.lens=focale;sc.camera=co
    if ortho:c.type='ORTHO';c.ortho_scale=ortho
    vv=V(vise);dv=(V(cam)-vv);dv.z=0;dv=dv.normalized() if dv.length>.01 else V((0,-1,0));cote=V((-dv.y,dv.x,0))
    def zone(p,e,t,cc):
        l=bpy.data.lights.new('l','AREA');l.energy=e*(.42 if nuit else 1);l.size=t;l.color=cc;o=bpy.data.objects.new('l',l);bpy.context.collection.objects.link(o);o.location=p;o.rotation_euler=(vv-V(p)).to_track_quat('-Z','Y').to_euler()
    zone(vv+dv*2.2-cote*1.8+V((0,0,2.6)),130,.7,(1,.95,.86) if not(nuit or soir) else((.6,.75,1) if nuit else(1,.72,.45)));zone(vv+dv*2+cote*2.6+V((0,0,.8)),28,2.5,(.7,.82,1));zone(vv-dv*2.4+cote*1.4+V((0,0,2.2)),150,1.,(.45,.7,1))
    if sol is not None and sol!='nature':
        bpy.ops.mesh.primitive_plane_add(size=14,location=(0,0,sol));o=bpy.context.object;o.is_shadow_catcher=True
def rendu(f):
    bpy.context.scene.render.filepath=f;bpy.ops.render.render(write_still=True)

# ------------------------------------------------------------------ outils de mise en scène
def monde(o):
    dg=bpy.context.evaluated_depsgraph_get();e=o.evaluated_get(dg);m=e.to_mesh();mw=o.matrix_world
    vs=[mw@x.co for x in m.vertices];ns=[(mw.to_3x3()@x.normal).normalized() for x in m.vertices];fs=[list(f.vertices) for f in m.polygons];e.to_mesh_clear();return vs,ns,fs
def surf(p,x,y,obs=None,haut=2.):
    """Hauteur du corps de p sous le point (x, y)."""
    from mathutils.bvhtree import BVHTree
    z=-9
    for o in(obs or p.obs):
        vs,ns,fs=monde(o);h=BVHTree.FromPolygons(vs,fs).ray_cast(V((x,y,haut)),V((0,0,-1)))
        if h[0]:z=max(z,h[0].z)
    return z
def bande(p,os,a,b,c,ep=.004,obs=None,rough=.8,R=None):
    """Bandage : anneau de tissu qui épouse un membre entre a et b (0 à 1 le long de l'os)."""
    from mathutils.bvhtree import BVHTree
    T=[]
    for o in(obs or [p.peau]+([p.haut] if hasattr(p,'haut') else [])+[p.bas]):vs,ns,fs=monde(o);T.append(BVHTree.FromPolygons(vs,fs))
    A,B=p.pos(os),p.pos(os,1);d=(B-A);L=d.length;d.normalize();u=d.orthogonal().normalized();w=d.cross(u);N=48;K=9;R=R or .10*p.taille;pts=[]
    for k in range(K+1):
        t=a+(b-a)*k/K;x0=A+d*t*L
        for n in range(N):
            an=2*math.pi*n/N;di=u*math.cos(an)+w*math.sin(an);r=0
            for q in T:
                h=q.ray_cast(x0+di*R,-di)
                if h[0]:r=max(r,(h[0]-x0).dot(di))
            pts.append(x0+di*((r or .03)+ep))
    q=objet('bande',pts,[[k*N+n,k*N+(n+1)%N,(k+1)*N+(n+1)%N,(k+1)*N+n] for k in range(K) for n in range(N)],mat('bande'+c,c,rough,0,.1));m=q.modifiers.new('l','SMOOTH');m.iterations=3;m=q.modifiers.new('s','SOLIDIFY');m.thickness=ep*1.4;m.offset=-1;return [q]
def patch(p,point,r,c,ep=.0015,obs=None,rough=.5,ov=1.):
    """Tache qui suit la peau (plaie, brûlure, pansement) autour du point du corps le plus proche."""
    best=None
    for o in(obs or [p.peau]):
        vs,ns,fs=monde(o)
        for x,n in zip(vs,ns):
            dd=(x-V(point)).length
            if best is None or dd<best[0]:best=(dd,x.copy(),n.copy(),vs,ns,fs)
    _,cx,n,vs,ns,fs=best;u=n.orthogonal().normalized();w=n.cross(u);from mathutils.bvhtree import BVHTree;T=BVHTree.FromPolygons(vs,fs);pts=[];N=40;A=8
    for i in range(A+1):
        for k in range(N if i else 1):
            a=2*math.pi*k/N;rr=r*i/A*(1+.10*math.sin(3*a+1)+.06*math.sin(5*a));q=cx+u*math.cos(a)*rr+w*math.sin(a)*rr*ov;h=T.find_nearest(q);pts.append(h[0]+h[1]*(ep*(1-(i/A)**6)+.0004))
    f=[[0,1+k,1+(k+1)%N] for k in range(N)]+[[1+(i-1)*N+k,1+i*N+k,1+i*N+(k+1)%N,1+(i-1)*N+(k+1)%N] for i in range(1,A) for k in range(N)]
    o=objet('patch',pts,f,mat('patch'+c,c,rough,0,.4));return cx,n,o
def telephone(pos,rot=(0,0,0),k=1.35):
    a=boite('tel',(.074*k,.010*k,.150*k),pos,mat('telc','#1B2747',.3),rot,.006);R=a.rotation_euler.to_matrix();b=boite('ecr',(.064*k,.002,.134*k),V(pos)+R@V((0,-.0056*k,0)),mat('ecran','#3FE0B5',.3,0,.3,.9),rot,.002);return a,b
def clone(o):pass
def essai(noms,S,w=480,h=300,ech=8,dossier='/home/claude/atelier/out/'):
    import time,contextlib,io,os as _o
    for n in noms:
        t=time.time();vider()
        for m in list(bpy.data.materials):bpy.data.materials.remove(m)
        r=S[n]();im=r.get('images',[None])
        for i,fn in enumerate(im):
            if fn:fn()
            if i==0 and 'pts' in r:PTS[n]=r['pts']
            if i==0:scene(r['cam'],r['vise'],focale=r.get('f',60),w=w,h=h,ech=ech,sol=r.get('sol',0),nuit=r.get('nuit',0),soir=r.get('soir',0))
            rendu(f'{dossier}{n}_{i}.png')
            if i==0 and 'pts' in r:
                from bpy_extras.object_utils import world_to_camera_view as wc
                import json,os
                fj=dossier+'pts.json';J=json.load(open(fj)) if os.path.exists(fj) else {}
                J[n]={k:[round(q.x*320),round((1-q.y)*200)] for k,q in((k,wc(bpy.context.scene,bpy.context.scene.camera,V(x))) for k,x in r['pts'].items())};json.dump(J,open(fj,'w'));print(n,J[n])
        print(n,len(im),round(time.time()-t,1),flush=True)
        open(f'{dossier}{n}_fait','w').close()

def debout(p,x=0,y=0,cap=0,pench=0,ecart=.09,avance=.0,flech=.03):
    """Debout, les pieds au sol. avance : décale les pieds l'un devant l'autre."""
    t=p.taille;hz=p.os['pelvis'][0].z-(p.os['foot_l'][0].z-.085*t)-flech;p.place(x,y,hz,cap=cap);R=M.Rotation(math.radians(cap),3,'Z')
    if pench:p.tourne('pelvis','x',pench*.45);p.plie(pench*.55)
    for c,sg in(('l',1),('r',-1)):
        p.membre('jambe',c,V((x,y,.085*t))+R@V((sg*ecart,sg*avance+.02,0)),R@V((sg*.12,-1,0)));p._vers('foot_'+c,R@V((sg*.12,-.86,-.42)));p._vers('ball_'+c,R@V((sg*.12,-1,-.02)))
        a=p.pos('upperarm_'+c);L=(p.pos('hand_'+c)-p.pos('lowerarm_'+c)).length+(p.pos('lowerarm_'+c)-a).length
        p.membre('bras',c,a+R@V((sg*.10,-.05,-L*.97)),R@V((sg*.3,1,0)));p.main(c,R@V((0,-.12,-1)),R@V((-sg,.1,0)),16,6)
    return p
def assis(p,x=0,y=0,cap=0,z=None,genou=.46,pied=.50,pench=12,ecart=.12,siege=0.):
    """Assis sur un siège de hauteur `siege`, genoux relevés."""
    t=p.taille;z=siege+.10*t if z is None else z;R=M.Rotation(math.radians(cap),3,'Z');p.place(x,y,z,cap=cap);p.tourne('pelvis','x',-6);p.plie(pench+6)
    for c,sg in(('l',1),('r',-1)):
        p.membre('jambe',c,V((x,y,.085*t))+R@V((sg*ecart,-pied,0)),R@V((sg*.15,-.4,1)));p._vers('foot_'+c,R@V((sg*.1,-.86,-.42)));p._vers('ball_'+c,R@V((sg*.1,-1,-.02)))
    return p
def tel_main(p,c,k=1.2,face=None):
    """Téléphone tenu dans la main c, écran vers `face`."""
    h=p.pos('hand_'+c);d=(p.pos('middle_01_'+c)-h).normalized();i=(p.pos('index_01_'+c)-p.pos('pinky_01_'+c)).normalized();n=d.cross(i);n=n if (p.pos('thumb_03_'+c)-p.pos('index_01_'+c)).dot(n)>0 else -n
    ce=h+d*.095+n*.030;up=d;f=(V(face) if face else n);f=(f-up*f.dot(up)).normalized();lat=up.cross(-f) ;R=M((lat,-f,up)).transposed()
    for dim,dec,m,b in(((.074*k,.010*k,.150*k),0,mat('telc','#1B2747',.3),.006),((.064*k,.002,.134*k),.0056*k,mat('ecran','#3FE0B5',.3,0,.3,.9),.002)):
        o=boite('tel',dim,(0,0,0),m,(0,0,0),b);o.matrix_world=M.Translation(ce+d*.02+f*dec)@R.to_4x4()
    return ce
PTS={}

# ------------------------------------------------------------------ nature
import random
def sol_nature(cam,vise,c='#5FAE62',arbres=(),collines=1,terre=None,trou=None):
    """Sol en herbe avec horizon, collines et arbres simples. Le ciel reste transparent."""
    d=V(vise)-V(cam);d.z=0;d.normalize();l=V((d.y,-d.x,0));o=V(vise)
    g=mat('herbe',c,.95,0,.05);bm=bmesh.new();bmesh.ops.create_grid(bm,x_segments=60,y_segments=60,size=14)
    for x in bm.verts:
        rr=(x.co-V((o.x,o.y,0))).length;x.co.z+=0 if rr<1.6 else(math.sin(x.co.x*1.3)+math.cos(x.co.y*1.7))*.03*min(1,rr-1.6)
        if trou and trou(x.co):x.co.z-=trou(x.co)
    me=bpy.data.meshes.new('sol');bm.to_mesh(me);bm.free();me.shade_smooth();q=bpy.data.objects.new('sol',me);bpy.context.collection.objects.link(q);me.materials.append(g)
    if collines:
        for k,(a,e,h,cc) in enumerate(((-6,9,1.5,'#4E9C63'),(2,11,2.1,'#6DB98C'),(8,9.5,1.6,'#4E9C63'),(-1.5,13,2.6,'#86C8A5'))):
            bpy.ops.mesh.primitive_uv_sphere_add(radius=1,segments=48,ring_count=24,location=o+d*e+l*a+V((0,0,-o.z-.3)));q=bpy.context.object;q.scale=(5,5,h*.62);q.data.materials.append(mat('col'+cc,cc,.95,0,.05));q.data.shade_smooth()
    if trou:boite('fond',(40,40,.1),(o.x,o.y,-1.7),mat('fond','#2F6B4A',.95),bis=0)
    for a,e,k,ty in arbres:arbre(o+d*e+l*a-V((0,0,o.z)),k,ty)
def boule(p,r,c,ec=(1,1,1),bruit=.12,gr=1,ro=.9):
    bm=bmesh.new();bmesh.ops.create_icosphere(bm,subdivisions=4,radius=r)
    from mathutils import noise
    for x in bm.verts:n=noise.noise(x.co*(2.2/r)+V((gr*7.1,gr*3.3,gr)));x.co*=1+bruit*n*2;x.co=V((x.co.x*ec[0],x.co.y*ec[1],x.co.z*ec[2]))
    me=bpy.data.meshes.new('b');bm.to_mesh(me);bm.free();me.shade_smooth();q=bpy.data.objects.new('b',me);bpy.context.collection.objects.link(q);q.location=p;me.materials.append(mat('b'+c,c,ro,0,.08));return q
def arbre(p,k=1,ty='f'):
    p=V(p);tr=mat('tronc','#7A4A2B',.9,0,.05)
    if ty=='f':
        tube('tr',[p,p+V((.02,0,.7))*k,p+V((0,0,1.4))*k],[.11*k,.08*k,.05*k],tr)
        for i,(x,y,z,r) in enumerate(((0,0,1.75,.62),(.42,.1,1.5,.42),(-.42,.05,1.45,.45),(.05,-.2,2.2,.42))):boule(p+V((x,y,z))*k,r*k,('#3F9A53','#358A4A','#4DAA5F','#5AB868')[i],gr=i+k)
    else:
        tube('tr',[p,p+V((0,0,.8))*k],[.08*k,.07*k],tr)
        for i,(z,r,h) in enumerate(((.95,.62,.9),(1.45,.50,.8),(1.95,.36,.75))):
            bpy.ops.mesh.primitive_cone_add(radius1=r*k,radius2=.03*k,depth=h*k,vertices=40,location=p+V((0,0,z))*k);q=bpy.context.object;q.data.materials.append(mat('sapin%d'%i,('#25704A','#2C7D52','#358B5C')[i],.9,0,.05));b=q.modifiers.new('b','BEVEL');b.width=.06*k;b.segments=5;q.data.shade_smooth()
def feuilles(centre,dims,n,fz=None,cs=('#C9853A','#A9622B','#8DA648','#D9A552'),t=.05,gr=1):
    """Tapis de feuilles mortes ou fougères."""
    R=random.Random(gr);ms=[mat('f'+c,c,.8,0,.1) for c in cs];V_=[];F=[];mi=[]
    for i in range(n):
        x,y=R.uniform(-1,1)*dims[0],R.uniform(-1,1)*dims[1];z=(fz(x,y) if fz else R.uniform(0,dims[2]));M_=M.Translation(V(centre)+V((x,y,z)))@M.Rotation(R.uniform(0,6.3),4,'Z')@M.Rotation(R.uniform(-.6,.6),4,'X')@M.Rotation(R.uniform(-.6,.6),4,'Y');k=len(V_);tt=t*R.uniform(.7,1.3)
        for a in((-1,0,0),(-.35,.42,.12),(.35,.36,.12),(1,0,0),(.35,-.36,.12),(-.35,-.42,.12)):V_.append(M_@(V(a)*tt))
        F+=[[k,k+1,k+2,k+3],[k,k+3,k+4,k+5]];mi+=[i%len(ms)]*2
    o=objet('feuilles',V_,F,ms[0]);[o.data.materials.append(m) for m in ms[1:]]
    for f,m in zip(o.data.polygons,mi):f.material_index=m
    return o
def buche(a,b,r,c='#8A5A35',c2='#E3BE8C'):
    a,b=V(a),V(b);d=(b-a).normalized();o=tube('buche',[a,(a+b)/2,b],r,mat('ec'+c,c,.9,0,.05));[tube('bout',[x,x+e*.002],r*.86,mat('bo'+c2,c2,.8,0,.1)) for x,e in((a,-d),(b,d))];return o
def feu(p,k=1):
    p=V(p)
    for i in range(9):
        a=i*2*math.pi/9;buche(p+V((math.cos(a)*.17,math.sin(a)*.17,0))*k,p+V((-math.cos(a)*.03,-math.sin(a)*.03,.30))*k,.013*k)
    for r_,h,c,e,dx,dy in((.095,.36,'#FF6A12',1.6,0,.02),(.062,.25,'#FFB52E',2.2,.01,-.05),(.034,.14,'#FFF0A0',2.6,0,-.085)):
        bm=bmesh.new();bmesh.ops.create_uvsphere(bm,u_segments=32,v_segments=24,radius=1)
        for x in bm.verts:
            t=(x.co.z+1)/2;l=math.hypot(x.co.x,x.co.y) or 1;q=1.75*max(t,0)**.5*max(0,1-t)**.85*r_ if 0<t<1 else 0;w=math.sin(t*5)*.20*t*r_;x.co=V((x.co.x/l*q+w,x.co.y/l*q,t*h))
        me=bpy.data.meshes.new('fl');bm.to_mesh(me);bm.free();me.shade_smooth();o=bpy.data.objects.new('fl',me);bpy.context.collection.objects.link(o);o.location=p+V((dx,dy,.03))*k;o.scale=(k,k,k);me.materials.append(mat('flamme'+c,c,.5,0,0,e))
    l=bpy.data.lights.new('fe','POINT');l.energy=5*k;l.color=(1,.5,.15);l.shadow_soft_size=.1;o=bpy.data.objects.new('fe',l);bpy.context.collection.objects.link(o);o.location=p+V((0,-.05,.3))*k
