"""Objets et décors de la maison, pour les tutos."""
import dehors
from dehors import *
S.clear()
def pose_(o,p,rot=(0,0,0)):o.location=V(p);o.rotation_euler=[math.radians(a) for a in rot];return o
def tour(prof,m,p=(0,0,0),rot=(0,0,0),n=56,lisse=1):
    """Objet tourné : profil [(rayon, hauteur)…] de bas en haut."""
    vs=[];fs=[]
    for r,z in prof:vs+=[(max(r,1e-4)*math.cos(2*math.pi*k/n),max(r,1e-4)*math.sin(2*math.pi*k/n),z) for k in range(n)]
    for i in range(len(prof)-1):fs+=[[i*n+k,i*n+(k+1)%n,(i+1)*n+(k+1)%n,(i+1)*n+k] for k in range(n)]
    o=objet('tour',vs,fs,m,0)
    if lisse:o.data.shade_auto_smooth(angle=.7) if hasattr(o.data,'shade_auto_smooth') else o.data.shade_smooth()
    if lisse:
        for f in o.data.polygons:f.use_smooth=True
        e=o.modifiers.new('e','EDGE_SPLIT');e.split_angle=.6
    return pose_(o,p,rot)
def cyl(p,r,h,c,rot=(0,0,0),ro=.5,bis=.004,m=None):
    bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=h,vertices=56,location=p,rotation=[math.radians(a) for a in rot]);o=bpy.context.object;o.data.materials.append(m or mat('c'+c,c,ro,0,.3));o.data.shade_smooth()
    if bis:b=o.modifiers.new('b','BEVEL');b.width=bis;b.segments=3;b.limit_method='ANGLE'
    return o
def bx(p,dim,c,rot=(0,0,0),bis=.01,ro=.7):return boite('bx',dim,p,mat('m'+c,c,ro,0,.15),rot,bis)
def eau(a=.7,c='#56B8F5'):return transp('eau%d'%int(a*100)+c,c,a)
def bouteille(p,h=.30,plein=1,bouchon='#3FA9F5',c='#BFE6FF',rot=(0,0,0),a=.20,liq='#3FA9F5'):
    r=h*.135;g=[tour([(0,0),(r*.9,0),(r,h*.03),(r,h*.62),(r*.8,h*.74),(r*.36,h*.86),(r*.34,h*.93)],transp('verre'+c,c,a),p,rot)]
    if plein:t=h*.60*plein;g.append(tour([(0,.004),(r*.86,.004),(r*.93,h*.035),(r*.93,t),(0,t)],eau(.85,liq),p,rot))
    if bouchon:R=M.Rotation(0,3,'X') if rot==(0,0,0) else g[0].rotation_euler.to_matrix();g.append(cyl(V(p)+R@V((0,0,h*.95)),r*.42,h*.07,bouchon,rot,.4,.002))
    return g
def bidon(p,k=1,c='#3FA9F5',cap='#FFFFFF',rot=0):
    p=V(p);R=M.Rotation(math.radians(rot),3,'Z');bx(p+V((0,0,.15*k)),(.24*k,.17*k,.30*k),c,(0,0,rot),.035*k,.45);cyl(p+R@V((.06*k,0,.315*k)),.030*k,.05*k,cap);tube('anse',[p+R@V(x)*k for x in((-.09,0,.29),(-.08,0,.36),(.0,0,.36),(.015,0,.29))],.012*k,mat('m'+c,c))
def seau(p,k=1,c='#3FA9F5',eau_=0,anse=1):
    p=V(p);tour([(0,0),(.105*k,0),(.145*k,.26*k),(.155*k,.265*k),(.155*k,.275*k),(.138*k,.275*k),(.100*k,.012*k),(0,.012*k)],mat('m'+c,c,.45,0,.3),p)
    if eau_:cyl(p+V((0,0,.27*k*eau_*.9)),(.10+.038*eau_*.9)*k,.004,'#56B8F5',m=eau(.85),bis=0)
    if anse:tube('an',[p+V(x)*k for x in((-.15,0,.25),(-.12,-.05,.36),(0,-.07,.41),(.12,-.05,.36),(.15,0,.25))],.005*k,mat('m#DCE5F5','#DCE5F5',.3,0,.6))
def casserole(p,r=.11,h=.11,couv=0,c='#C9D3E4',eau_=0,manche=1,bul=0):
    p=V(p);m=mat('inox'+c,c,.22,0,.8);tour([(0,0),(r*.95,0),(r,.008),(r,h),(r*1.04,h+.004),(r*1.04,h+.008),(r*.96,h+.008),(r*.95,.01),(0,.01)],m,p);n=mat('noir','#23242B',.5)
    if manche:tube('ma',[p+V((r,0,h*.8)),p+V((r+.09,0,h*.86)),p+V((r+.19,0,h*.95))],[.010,.013,.011],n)
    if eau_:cyl(p+V((0,0,h*.78)),r*.95,.004,'#56B8F5',m=eau(.9,'#8FD6FF'),bis=0)
    if bul:
        R=random.Random(int(bul)+1)
        for i in range(26):a,q=R.uniform(0,6.3),R.uniform(0,r*.85);boule(p+V((math.cos(a)*q,math.sin(a)*q,h*.79)),R.uniform(.008,.017),'#E6F6FF',(1,1,.8),0,1,.1)
    if couv:tour([(r*1.05,0),(r*1.05,.006),(r*.6,.022),(0,.028)],m,p+V((0,0,h+.008)));boule(p+V((0,0,h+.048)),.016,'#23242B',(1,1,.9),0)
def rechaud(p,feu_=1,c='#2F7F6B'):
    p=V(p);cyl(p+V((0,0,.05)),.075,.10,c,ro=.4,bis=.015);cyl(p+V((0,0,.115)),.02,.03,'#C9D3E4');cyl(p+V((0,0,.137)),.045,.016,'#59647F')
    for i in range(4):a=i*math.pi/2+.4;tube('pt',[p+V((math.cos(a)*.03,math.sin(a)*.03,.125)),p+V((math.cos(a)*.10,math.sin(a)*.10,.15)),p+V((math.cos(a)*.10,math.sin(a)*.10,.172))],.005,mat('inox#C9D3E4','#C9D3E4',.22,0,.8))
    if feu_:
        for i in range(12):a=i*math.pi/6;q=p+V((math.cos(a)*.042,math.sin(a)*.042,.142));tube('fg',[q,q+V((math.cos(a)*.008,math.sin(a)*.008,.014)),q+V((math.cos(a)*.012,math.sin(a)*.012,.030))],[.006,.006,.0008],mat('fbleu','#3FA0FF',.5,0,0,2.5))
    return p.z+.174
def verre(p,h=.11,plein=.7,c='#D8F0FF',liq='#56B8F5'):
    p=V(p);r=.036;tour([(0,0),(r*.8,0),(r,h),(r*.94,h),(r*.75,.006),(0,.006)],transp('gla',c,.4),p)
    if plein:tour([(0,.007),(r*.74,.007),(r*(.75+.19*plein),h*plein),(0,h*plein)],eau(.8,liq),p)
def tasse(p,c='#E8323F',liq='#7A431C'):
    p=V(p);tour([(0,0),(.036,0),(.041,.01),(.041,.09),(.037,.09),(.036,.012),(0,.012)],mat('m'+c,c,.35,0,.4),p);cyl(p+V((0,0,.078)),.037,.002,liq,bis=0);tube('an',[p+V(x) for x in((.038,0,.075),(.072,0,.07),(.072,0,.03),(.038,0,.02))],.006,mat('m'+c,c))
def bol(p,r=.11,c='#F4F6FB',h=.6):tour([(0,0),(r*.45,0),(r*.8,r*h*.4),(r,r*h),(r*.95,r*h),(r*.74,r*h*.45),(0,r*.08)],mat('m'+c,c,.35,0,.4),p)
def bassine(p,r=.22,c='#3FA9F5',e=.6):
    tour([(0,0),(r*.78,0),(r,r*.55),(r*1.07,r*.56),(r*1.07,r*.59),(r*.95,r*.57),(r*.74,.012),(0,.012)],mat('m'+c,c,.4,0,.3),p)
    if e:cyl(V(p)+V((0,0,r*.55*e)),r*(.78+.17*e),.004,'#56B8F5',m=eau(.85),bis=0)
def cuillere(p,q,tas=None,k=1):
    """Cuillère : cuilleron en p, manche vers q."""
    p,q=V(p),V(q);d=(q-p).normalized();m=mat('acier','#DCE5F5',.25,0,.9);o=boule(p,.021*k,'#DCE5F5',(1.35,1,.28),0,1,.25);o.data.materials[0]=m;o.rotation_euler=(0,0,math.atan2(d.y,d.x));tube('mc',[p+d*.024*k,p+d*.06*k+V((0,0,.008)),q],[.004*k,.0035*k,.006*k],m)
    if tas:boule(p+V((0,0,.004*k)),.018*k,tas,(1.3,1,.42),.08,3,.95)
def radio(p,rot=0,k=1,c='#E8323F'):
    p=V(p);R=M.Rotation(math.radians(rot),3,'Z');bx(p+V((0,0,.085*k)),(.28*k,.085*k,.17*k),c,(0,0,rot),.02*k,.45);q=lambda x,z,y=-.044:p+R@V((x*k,y*k,z*k))
    cyl(q(-.07,.085),.058*k,.008*k,'#23242B',(90,0,rot));[cyl(q(-.07,.085,-.049),r*k,.004*k,c2,(90,0,rot),bis=0) for r,c2 in((.045,'#59647F'),(.036,'#23242B'),(.020,'#59647F'))];bx(q(.065,.125),(.11*k,.006*k,.035*k),'#FFE9A8',(0,0,rot),.003);bx(q(.075,.125,-.048),(.003*k,.004*k,.032*k),'#E8323F',(0,0,rot),0)
    for x in(.03,.10):cyl(q(x,.055,-.05),.020*k,.016*k,'#F4F6FB',(90,0,rot))
    tube('ant',[p+R@V((.11*k,0,.17*k)),p+R@V((.16*k,.0,.32*k)),p+R@V((.21*k,0,.47*k))],.0035*k,mat('acier','#DCE5F5',.25,0,.9));tube('poi',[p+R@V(x)*k for x in((-.11,0,.165),(-.10,0,.205),(.05,0,.205),(.06,0,.165))],.008*k,mat('m#23242B','#23242B'))
def lampe(p,rot=0,c='#FFC21A',al=1):
    p=V(p);cyl(p+V((0,0,.02)),.06,.04,'#23242B');cyl(p+V((0,0,.10)),.045,.12,'#FFF3C4',m=mat('lum','#FFE9A8',.4,0,.1,2.2 if al else 0));cyl(p+V((0,0,.175)),.06,.035,c);tube('an',[p+V(x) for x in((-.05,0,.185),(-.04,0,.25),(.04,0,.25),(.05,0,.185))],.005,mat('m#23242B','#23242B'))
def robinet(p,k=1,jet=0,y=0,c='#C9D3E4'):
    """Bec de robinet : p = sortie d'eau. Le corps part vers +Y."""
    p=V(p);m=mat('robinet',c,.18,0,.8);tube('rob',[p+V((0,.19,-.10))*k,p+V((0,.19,.05))*k,p+V((0,.12,.09))*k,p+V((0,.02,.075))*k,p],.016*k,m);cyl(p+V((0,.19,-.10))*k,.03*k,.02*k,c,m=m)
    if jet:tube('jet',[p,p-V((0,0,jet*.5)),p-V((0,0,jet))],[.010*k,.009*k,.010*k],eau(.65,'#8FD6FF'))
def cadre_mur(cam,vise,y=1.1,mur='#C9DDF2',sol='#B98B5E',plinthe='#FFFFFF',noir=0):
    """Pièce simple : un mur au fond, un parquet."""
    bx((0,y+.06,1.4),(14,.1,6),mur,bis=0,ro=.95);bx((0,y-3,-.05),(14,8.1,.1),sol,bis=0,ro=.7);bx((0,y,.05),(14,.03,.10),plinthe,bis=.004)
    for i in range(-14,15):bx((i*.32,y-3,.0005),(.006,8,.002),ombre(sol,.82),bis=0)
def I(r,y=1.1,**k):cadre_mur(r['cam'],r['vise'],y,**k);r['sol']=None;return r
def fenetre(x,z,w,h,y=1.05,ciel='#8FD0F5',volet=0,ouvert=0,cr='#FFFFFF'):
    bx((x,y+.02,z),(w,.02,h),ciel,bis=0) if not ouvert else bx((x,y+.02,z),(w,.02,h),ciel,bis=0)
    for a,b,c,d,e in((x,z+h/2,w+.12,.06,0),(x,z-h/2,w+.12,.06,0),(x-w/2,z,.055,h,.006),(x+w/2,z,.055,h,.006)):bx((a,y+e,b),(c,.06,d),cr,bis=.008)
    if not ouvert:bx((x,y,z),(.04,.04,h),cr,bis=.005)
    else:[bx((x+s*(w/2+w*.12),y-.20,z),(.04,w*.5,h),cr,(0,0,s*-28),.006) for s in(-1,1)]
    if volet:[bx((x+s*w/4,y-.03,z),(w/2-.01,.03,h-.02),volet,bis=.006) for s in(-1,1)];[bx((x+s*w/4,y-.05,z-h/2+.08+i*.075),(w/2-.10,.012,.045),ombre(volet,.85),(25,0,0),.004) for s in(-1,1) for i in range(int((h-.1)/.075))]
def porte(x,y=1.04,w=.85,h=2.05,c='#8A5A35',poignee=1):
    bx((x,y,h/2),(w,.05,h),c,bis=.008);[bx((x+a,y-.01,b),(d,.08,e),'#FFFFFF',bis=.008) for a,b,d,e in((-w/2-.04,h/2,.08,h+.08),(w/2+.04,h/2,.08,h+.08),(0,h+.04,w+.16,.08))]
    [bx((x,y-.028,z),(w*.68,.012,hh),ombre(c,.86),bis=.006) for z,hh in((h*.28,h*.38),(h*.74,h*.36))]
    if poignee:cyl((x+w/2-.09,y-.05,1.0),.028,.012,'#DCE5F5',(90,0,0));bx((x+w/2-.13,y-.075,1.0),(.11,.018,.02),'#DCE5F5',bis=.006)
def table(x,y,w=1.2,d=.6,h=.74,c='#B9793F'):bx((x,y,h-.02),(w,d,.04),c,bis=.01);[bx((x+a*(w/2-.05),y+b*(d/2-.05),(h-.04)/2),(.05,.05,h-.04),ombre(c,.8),bis=.006) for a in(-1,1) for b in(-1,1)]
def plan_t(c='#D9A05B',mur='#4C74C9',y=.55):
    """Plan de travail vu de près, dessus à z=0."""
    bx((0,y-1.2,-.05),(6,2.4,.1),c,bis=0);bx((0,y+.03,1),(6,.05,3),mur,bis=0,ro=.95)
def P(r,**k):plan_t(**k);r['sol']=None;return r
def carton(p,dim=(.5,.4,.35),ouvert=1,rot=0,c='#C9935A'):
    p=V(p);a,b,h=dim;R=M.Rotation(math.radians(rot),3,'Z');[bx(p+R@V(q),d,c,(0,0,rot),.003,.9) for q,d in(((0,0,.01),(a,b,.01)),((-a/2,0,h/2),(.01,b,h)),((a/2,0,h/2),(.01,b,h)),((0,-b/2,h/2),(a,.01,h)),((0,b/2,h/2),(a,.01,h)))]
    if ouvert:
        for s in(-1,1):o=bx(p+R@V((s*(a/2+.07),0,h-.05)),(.17,b,.01),ombre(c,.92),(0,0,0),.003,.9);o.rotation_euler=(M.Rotation(math.radians(rot),3,'Z')@M.Rotation(math.radians(s*38),3,'Y')).to_euler()
def conserve(p,r=.045,h=.11,c='#E8323F',bombe=0,rouille=0,rot=(0,0,0)):
    p=V(p);m=mat('inox#C9D3E4','#C9D3E4',.22,0,.8);b=bombe*.022;o=[tour([(0,0-b),(r*.5,-b*.8),(r*.93,0),(r,0),(r,.006),(r*.97,.008),(r*.97,h-.008),(r,h-.006),(r,h),(r*.93,h),(r*.5,h+b*.8),(0,h+b)],m,p,rot),tour([(r*.985,h*.14),(r*.985+.001,h*.16),(r*.985+.001,h*.84),(r*.985,h*.86)],mat('m'+c,c,.6),p,rot)]
    return o
def couverture(p,c='#3E63B8',ep=.02,cou=.0,ro=.95,lisse=20,vox=.022,parts=None,met=0):
    """Couverture enroulée autour du corps (sauf la tête)."""
    zc=p.pos('neck_01');up=(p.pos('neck_01',1)-zc).normalized();pts=[]
    for o in(parts or [p.haut,p.bas]):vs,ns,fs=monde(o);pts+=[v for v in vs if (v-zc).dot(up)<.005+cou]
    bm=bmesh.new();[bm.verts.new(x) for x in pts[::3]];h=bmesh.ops.convex_hull(bm,input=bm.verts);bmesh.ops.delete(bm,geom=list({x for k in('geom_interior','geom_unused') for x in h[k] if isinstance(x,bmesh.types.BMVert)}),context='VERTS')
    me=bpy.data.meshes.new('couv');bm.to_mesh(me);bm.free();o=bpy.data.objects.new('couv',me);bpy.context.collection.objects.link(o);me.materials.append(mat('couv'+c,c,ro,0,.8 if met else .1))
    r=o.modifiers.new('r','REMESH');r.mode='VOXEL';r.voxel_size=vox;s=o.modifiers.new('s','SMOOTH');s.iterations=lisse;s.factor=.5;tx=bpy.data.textures.new('pl','CLOUDS');tx.noise_scale=.16;d=o.modifiers.new('n','DISPLACE');d.texture=tx;d.strength=.05 if not met else .06;d.mid_level=.5;d=o.modifiers.new('d','DISPLACE');d.strength=ep;d.mid_level=0
    q=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()));o.modifiers.clear();o.data=q;q.shade_smooth() if not met else q.shade_flat();return o
def drap(p,w,h,c,plis=5,amp=.02,axe='xz',ro=.95):
    """Tissu suspendu (xz) ou posé (xy), centré en p."""
    p=V(p);n=60;k=24;vs=[]
    for j in range(k):
        for i in range(n):
            u=i/(n-1)-.5;v=.5-j/(k-1);a=math.sin(u*plis*6.28)*amp*(.35+.65*(.5-v))+math.sin(u*plis*2.7+v*3)*amp*.4;vs.append(p+(V((u*w,a,v*h)) if axe=='xz' else V((u*w,v*h,a+amp))))
    o=objet('drap',vs,[[j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i] for j in range(k-1) for i in range(n-1)],mat('t'+c,c,ro,0,.08));m=o.modifiers.new('s','SOLIDIFY');m.thickness=.008;return o
def telgros():
    """Main qui tient un téléphone, écran face à nous (contenu dessiné par-dessus)."""
def bouge(o,T):o.matrix_world=T@o.matrix_world
def derriere(x=0,y=.62,cap=0,pench=15,bas=.92,cote=None,**k):
    """Personne debout derrière le plan de travail (dessus à z=0)."""
    p=Perso('p',**k);debout(p,x,y,cap,pench);p.arm.matrix_world=M.Translation((0,0,-bas))@p.arm.matrix_world;p.maj();[setattr(o,'hide_render',True) for o in p.obs if o not in(p.haut,p.peau) and ('chau' in o.name or 'pied' in o.name or 'sem' in o.name or 'tige' in o.name)];return p
def visse(p,c,q,paume=(0,1,0),doigts=(0,0,1),pole=None,pli=44):
    """Main qui tourne un robinet ou un bouton en q."""
    s=1 if c=='l' else -1;d=V(doigts).normalized();n=V(paume).normalized();tient(p,c,V(q)-d*.085-n*.045,d,n,pole or(s,.2,-1),pli,28)
def poubelle(p,k=1,c='#2BB673'):
    p=V(p);tour([(0,0),(.15*k,0),(.19*k,.44*k),(.20*k,.445*k),(.20*k,.46*k),(.18*k,.46*k),(.145*k,.015),(0,.015)],mat('m'+c,c,.5,0,.3),p)
def steak(p,k=1):boule(p,.055*k,'#D8404A',(1.3,.9,.30),.10,2,.4);boule(V(p)+V((-.045*k,.025*k,.002)),.022*k,'#FBE3DC',(1.5,.8,.6),.1,3,.5);boule(V(p)+V((.02*k,0,.011*k)),.02*k,'#FBE3DC',(1.2,.4,.35),.1,5,.5)
def poisson(p,k=1):
    p=V(p);boule(p,.06*k,'#7FA6C9',(1.6,.45,.62),.03,1,.25);objet('qu',[p+V(x)*k for x in((.085,0,0),(.135,0,.035),(.125,0,0),(.135,0,-.035))],[[0,1,2],[0,2,3]],mat('m#5C86AD','#5C86AD',.4),0).modifiers.new('s','SOLIDIFY').thickness=.006;boule(p+V((-.062,-.022,.010))*k,.007*k,'#0B0B12',(1,.5,1),0,1,.1)
def beurre(p,k=1):p=V(p);bx(p+V((0,0,.004)),(.17*k,.11*k,.008),'#F4F6FB',bis=.003);bx(p+V((0,0,.035*k)),(.12*k,.06*k,.05*k),'#FFE27A',bis=.006,ro=.4)
def fromage(p,k=1):
    p=V(p);n=16;a=[(0,0)]+[(math.cos(t)*.10*k,math.sin(t)*.10*k) for t in[-.5+i/n for i in range(n+1)]];L=len(a);vs=[p+V((x-.05*k,y,z)) for z in(0,.055*k) for x,y in a];objet('fro',vs,[list(range(L))[::-1],list(range(L,2*L))]+[[i,(i+1)%L,(i+1)%L+L,i+L] for i in range(L)],mat('m#F2A93B','#FFCB52',.45,0,.3),0)
def confiture(p,k=1,c='#C2183A',cap='#FFFFFF'):
    p=V(p);tour([(0,.004),(.034*k,.004),(.036*k,.01),(.036*k,.075*k),(0,.075*k)],mat('m'+c,c,.2,0,.6),p);tour([(0,0),(.036*k,0),(.040*k,.01),(.040*k,.08*k),(.032*k,.092*k)],transp('gla','#D8F0FF',.25),p);cyl(p+V((0,0,.100*k)),.036*k,.02*k,cap)
def pomme(p,k=1,c='#E8323F'):p=V(p);boule(p+V((0,0,.036*k)),.040*k,c,(1,1,.9),.05,2,.25);tube('q',[p+V((0,0,.068*k)),p+V((.004,0,.082*k)),p+V((.012,0,.092*k))],.003*k,mat('tronc','#7A4A2B'))
def carotte(p,k=1,rot=0):
    p=V(p);R=M.Rotation(math.radians(rot),3,'Z');tube('car',[p+R@V((x,0,0)) for x in(-.09*k,-.02*k,.05*k,.08*k)],[.004*k,.014*k,.020*k,.012*k],mat('m#F47B20','#F47B20',.6))
    for a in(-.4,0,.4):tube('fan',[p+R@V((.075*k,0,0)),p+R@V((.10*k,a*.03*k,.012*k)),p+R@V((.135*k,a*.08*k,.02*k))],[.004*k,.006*k,.002*k],mat('b#3F9A53','#3F9A53'))
def frigo(p,ouvert=0,k=1,cong=0):
    p=V(p);b='#EEF2F8'
    if not ouvert:
        bx(p+V((0,0,.60)),(.62,.60,1.14),b,bis=.03,ro=.35);bx(p+V((0,0,1.47)),(.62,.60,.56),b,bis=.03,ro=.35);[bx(p+V((-.24,-.325,z)),(.03,.04,h),'#8A93AC',bis=.01,ro=.3) for z,h in((.88,.36),(1.36,.22))]
def etagere(x,y,w,zs,c='#C9935A',d=.32,h=None):
    [bx((x,y,z),(w,d,.03),c,bis=.004) for z in zs];[bx((x+s*(w/2+.015),y,(zs[0]+zs[-1])/2),(.03,d,zs[-1]-zs[0]+.03+(h or 0)),ombre(c,.85),bis=.004) for s in(-1,1)]
def ballon_ec(p,k=1):
    """Chauffe-eau mural, arrivées en bas."""
    p=V(p);tour([(0,0),(.15,.0),(.225,.04),(.245,.10),(.245,.92),(.225,.98),(.15,1.02),(0,1.02)],mat('m#F4F6FB','#F4F6FB',.3,0,.4),p);cyl(p+V((0,-.225,.16)),.05,.06,'#23242B',(90,0,0))
def tuyau(pts,c='#D9874A',r=.014):return tube('tuy',[V(x) for x in pts],r,mat('m'+c,c,.3,0,.6))
def coude(pts,c='#D9874A',r=.014):
    for a,b in zip(pts,pts[1:]):tube('t',[V(a),(V(a)+V(b))/2,V(b)],r,mat('m'+c,c,.3,0,.6))
    for a in pts[1:-1]:boule(a,r*1.02,c,(1,1,1),0,1,.3)
def vanne(p,ferme=0,axe='x',c='#E8323F',r=.02,ang=None,front=-1):
    """Vanne quart de tour sur un tuyau d'axe x ou z ; renvoie le levier (pour le tourner)."""
    p=V(p);bx(p,(.075,.055,.055) if axe=='x' else(.055,.055,.075),'#E3B04B',bis=.012,ro=.3);cyl(p+V((0,front*.038,0)),.014,.03,'#C9D3E4',(90,0,0));a=(90 if ferme else 0) if ang is None else ang;d=V((1,0,0)) if axe=='x' else V((0,0,1));o=bx((0,0,0),(.15,.012,.028),c,bis=.006,ro=.4);o.data.transform(M.Translation((.055,0,0)))
    def f(a):
        b=math.radians(a)+(0 if axe=='x' else math.pi/2);o.matrix_world=M.Translation(p+V((0,front*.055,0)))@M.Rotation(-b,4,'Y')
    f(a);return f
BU=dict(cam=(.35,-2.3,1.50),vise=(.15,0,1.42),f=58)
def appelle(p,c='l',k=1.15):
    """Téléphone à l'oreille."""
    s=1 if c=='l' else -1;h=p.pos('head');R=p.arm.matrix_world.to_3x3();g_=R@V((1,0,0));f=R@V((0,-1,0));tient(p,c,h+g_*s*.13+f*.03+V((0,0,-.05)),(-g_*s*.15+f*.05+V((0,0,1))),(-g_*s+f*.1),(g_*s*.8+f*.3-V((0,0,1))),30,20);tel_main(p,c,k)
def boit(p,c='r',quoi='verre'):
    """Porte un verre ou une tasse à la bouche."""
    s=1 if c=='l' else -1;h=p.pos('head');R=p.arm.matrix_world.to_3x3();g_=R@V((1,0,0));f=R@V((0,-1,0));q=h+f*.175+V((0,0,-.03));tient(p,c,q+g_*s*.085-V((0,0,.05))+f*.02,(-g_*s*.75+f*.1+V((0,0,.5))),(-g_*s*.4-f*.5),(g_*s*.7-V((0,0,1))),44,26);n=set(bpy.data.objects)
    (verre if quoi=='verre' else tasse)((0,0,-.05));T=M.Translation(q)@(-f*.45+V((0,0,1))).to_track_quat('Z','Y').to_matrix().to_4x4();bpy.context.view_layer.update()
    for o in set(bpy.data.objects)-n:bouge(o,T)
def planche(q,f='/tmp/o.png',C=5,dossier='/home/claude/atelier/out/',bg='#2b57a8'):
    from PIL import Image
    T=Image.new('RGB',(400*min(C,len(q)),250*((len(q)+C-1)//C)),bg)
    for k,n in enumerate(q):
        m=Image.open(f'{dossier}{n}_0.png').resize((400,250));T.paste(m,(400*(k%C),250*(k//C)),m)
    T.save(f)
def lance(S,argv):q=[n for n in(argv or S) if n in S];essai(q,S);planche(q)
