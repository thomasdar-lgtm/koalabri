from objets import *
@sc
def telg():
    p,h,a=seule('l',(.12,-.1,1),(.0,-1,-.05),36,30,vers=(1,-.35,.55));d=V((.08,0,1)).normalized();q=h+V((.03,-.115,.125));k=1.9
    for dim,dy,m,b in(((.074*k,.010*k,.150*k),0,mat('telc','#1B2747',.3),.010),((.066*k,.002,.138*k),-.0056*k,mat('ecrn','#0B1730',.35),.004)):boite('tel',dim,q+V((0,dy,0)),m,bis=b)
    return dict(cam=(q.x+.12,q.y-1.2,q.z),vise=(q.x+.12,q.y,q.z),f=62,sol=None,pts=dict(hg=q+V((-.033*k,-.012,.069*k)),bd=q+V((.033*k,-.012,-.069*k))))
def voiture(p,rot=0,c='#E8323F'):
    n=set(bpy.data.objects);bx((0,0,.48),(3.9,1.6,.55),c,bis=.16,ro=.25);o=bx((-.1,0,.98),(2.2,1.42,.56),'#2A3B66',bis=.22,ro=.12);bx((-.1,0,1.24),(1.75,1.30,.07),c,bis=.03,ro=.25)
    for x in(-1.2,1.2):
        for y in(-.75,.75):cyl((x,y,.32),.32,.22,'#23242B',(90,0,0),.8,.05);cyl((x,y*1.04,.32),.18,.20,'#C9D3E4',(90,0,0),.3)
    for y in(-.55,.55):bx((-1.95,y,.55),(.06,.30,.14),'#FFF3C4',bis=.02);bx((1.95,y,.55),(.06,.30,.14),'#FF6A12',bis=.02)
    T=M.Translation(p)@M.Rotation(math.radians(rot),4,'Z')@M.Diagonal((.82,1,1.12,1));bpy.context.view_layer.update();[bouge(o,T) for o in set(bpy.data.objects)-n]
def triangle(p,k=.5,rot=0):
    n=set(bpy.data.objects);a=[V((math.sin(t),0,math.cos(t)))*k*.58+V((0,0,k*.32)) for t in(0,2.094,4.189)];tube('tri',[a[0],(a[0]+a[1])/2,a[1]],.03,mat('m#E8323F','#E8323F',.4));tube('tri',[a[1],(a[2]+a[1])/2,a[2]],.03,mat('m#E8323F','#E8323F',.4));tube('tri',[a[2],(a[0]+a[2])/2,a[0]],.03,mat('m#E8323F','#E8323F',.4));T=M.Translation(p)@M.Rotation(math.radians(rot),4,'Z');bpy.context.view_layer.update();[bouge(o,T) for o in set(bpy.data.objects)-n]
@sc
def ale0():
    voiture((1.0,1.9,0),18);triangle((.45,-.35,.03),.55,8);p=sauveur();debout(p,-.55,0,25,4,avance=.08);tient(p,'l',(.0,-.42,1.28),(.25,-.1,1),(.2,-1,.05),(.4,.3,-1),4,0,);p.regarde((.6,-3,1.3),.4);return N(dict(cam=(.3,-4.3,1.45),vise=(.25,0,.86),f=46),((-2.4,4.8,1.1,'f'),),c='#8C95A8')
@sc
def ale1():
    p=sauveur();debout(p,-.02,0,14,2);a=p.pos('upperarm_l');tient(p,'l',(a.x+.14,a.y-.32,a.z-.05),(-.1,-.2,1),(-.35,-.6,.25),(.8,.3,-1),28,24);tel_main(p,'l',1.25);p.regarde(p.pos('hand_l')+V((0,0,.12)),.3);return dict(BU)
@sc
def ale4():
    p=sauveur();debout(p,.0,0,-18,2);appelle(p);p.regarde((-.6,-3,1.4),.4);return dict(BU)
# ------------------------------------------------ plaie
def lavemain(x=0,savon=1):
    p=Perso('p',haut='#FFC21A');debout(p,0,.62,0,20);q=V((0,.10,1.02))
    for c,s in(('l',1),('r',-1)):tient(p,c,q+V((s*.10,.12,.0)),(-s*.72,-.75,-.05),(-s*.45,0,-.5 if s>0 else .7),(s,.4,-.2),16,14)
    return p,q
@sc
def pla0():
    p,q=lavemain();robinet(q+V((0,-.02,.20)),1,.17);R=random.Random(1)
    for i in range(34):boule(q+V((R.gauss(0,.045),R.gauss(.02,.03),R.uniform(-.0,.07))),R.uniform(.007,.018),'#F4FAFF',(1,1,1),0,1,.2)
    tour([(0,-.0),(.12,0),(.24,.09),(.27,.13),(.25,.13),(.11,.015),(0,.015)],mat('m#F4F6FB','#F4F6FB',.25,0,.5),(0,.02,.76));[setattr(o,'hide_render',True) for o in p.obs if o not in(p.haut,p.peau)];return dict(cam=(.18,-.85,1.55),vise=(.03,.06,1.03),f=46,sol=None)
def plaie_bras(c='#B3121F',r=.013):
    v=bras_eau('');n=V((0,-1,.35)).normalized();v.c,v.n=dessus(v,v.pl,n);patch(v,v.c,r,c,.0010,rough=.3,ov=.6);return v
@sc
def pla1():
    v=plaie_bras();x,y,z=v.c;robinet((x,y+.02,z+.13),1);e=eau(.55,'#8FD6FF');tube('jet',[(x,y+.02,z+.13),(x,y+.01,z+.05),(x,y,z+.012)],[.009,.008,.010],e);tube('j2',[(x-.028,y-.01,z+.002),(x,y-.008,z+.010),(x+.03,y-.01,z+.0)],[.006,.013,.006],e);tube('j3',[(x,y-.012,z),(x+.003,y-.022,z-.04),(x+.003,y-.016,z-.10)],[.012,.009,.003],e);return cam_eau(v)
def pansement(v,c='#E9B48A',tache=0):
    from mathutils.bvhtree import BVHTree
    vs,ns,fs=monde(v.peau);T=BVHTree.FromPolygons(vs,fs);ax=(v.w-v.a).normalized();w=v.n.cross(ax).normalized()
    def f(L,W,c,e,nm):
        N1,N2=40,16;pt=[]
        for j in range(N2):
            for i in range(N1):
                a,b=(i/(N1-1)*2-1),(j/(N2-1)*2-1);r=min(1,(1-abs(a))*L/W*1.0) if L>W else 1;b2=b*math.sqrt(max(0,1-(1-min(1,r))**2));o=v.c+ax*b2*W+w*a*L;h=T.ray_cast(o+v.n*.05,-v.n);q=h[0] or o;pt.append(q+(h[1] or v.n)*e)
        o=objet(nm,pt,[[j*N1+i,j*N1+i+1,(j+1)*N1+i+1,(j+1)*N1+i] for j in range(N2-1) for i in range(N1-1)],mat('pa'+c,c,.8,0,.1));m=o.modifiers.new('s','SOLIDIFY');m.thickness=.002
    f(.040,.014,c,.0018,'pans');f(.014,.0135,'#F9E6D2' if not tache else '#C98E8E',.0032,'comp')
@sc
def pla2():v=plaie_bras();pansement(v);r=cam_eau(v);r['f']=66;return r
@sc
def pla3():v=plaie_bras();pansement(v,'#B98A66',1);[boule(v.c+V((dx,-.012,dz)),.0045,'#8FD6FF',(1,1,1.3),0,1,.05) for dx,dz in((-.02,.02),(.022,.012),(.018,-.022),(-.024,-.012),(.0,-.034))];r=cam_eau(v);r['f']=66;return r
@sc
def pla4():
    v=plaie_bras('#A11A22',.015);patch(v,v.c,.052,'#E8705F',.0004,rough=.45,ov=.75);patch(v,v.c,.030,'#D9483F',.0008,rough=.4,ov=.7);patch(v,v.c,.013,'#F2D36B',.0016,rough=.25,ov=.6);r=cam_eau(v);r['f']=62;return r
# ------------------------------------------------ fracture
def blesse(cap=20,x=.35,**k):
    v=victime(yeux=1,sourcils=-1,**k);assis(v,x,0,cap,pied=.52,pench=14);R=v.arm.matrix_world.to_3x3();f=R@V((0,-1,0));g_=R@V((1,0,0));b=v.pos('spine_02')+f*.17;tient(v,'r',b+g_*.03+V((0,0,.02)),(g_*.8+f*.1),(-f),(-g_*.7-V((0,0,1))),14);tient(v,'l',b-g_*.02+f*.035+V((0,0,-.03)),(-g_*.9),(-f),(g_*.7-V((0,0,1))),20);return v
@sc
def fra0():
    v=blesse(-25,.42);p=sauveur();genoux(p,-.42,.05,8,.50,cap=70);tient(p,'l',(-.0,-.06,.80),(.35,0,1),(1,-.2,.1),(-.2,.6,-1),4,0);tient(p,'r',(.0,-.25,.60),(1,.1,.1),(0,0,-1),(-.3,-.6,-1),12);p.regarde(v.pos('head')+V((0,0,.08)));return dict(cam=(.0,-3.5,1.2),vise=(.02,0,.55),f=54)
@sc
def fra1():
    v=allonge(victime(yeux=1,sourcils=-1));k=v.pos('calf_r');p=sauveur();genoux(p,.10,.55,14,.50);appelle(p);tient(p,'r',(-.20,.16,.36),(.1,-1,-.3),(0,0,-1),(-1,.3,.3),10);p.regarde((-.6,-1.5,.6),.5)
    q=v.pos('calf_r').lerp(v.pos('foot_r'),.35);v.membre('jambe','r',v.pos('foot_r')+V((-.03,-.03,0)),(0,-.55,.8));return dict(cam=(-.3,-3.5,1.4),vise=(.02,.1,.56),f=56,pts=dict(j=q))
@sc
def fra2():
    v=allonge(victime(yeux=1));h=v.pos('head');p=sauveur();genoux(p,h.x-.62,0,62,.46,cap=90)
    for c,s in(('l',1),('r',-1)):tient(p,c,(h.x-.20,s*.125,.09),(1,-s*.05,.02),(0,-s,.05),(-.3,s,.3),8,0)
    p.regarde(h);return dict(cam=(-.55,-2.4,1.15),vise=(-.62,0,.36),f=52)
@sc
def fra3():
    v=victime(yeux=1);debout(v,0,0,12,0);R=v.arm.matrix_world.to_3x3();f=R@V((0,-1,0));g_=R@V((1,0,0));c=v.pos('spine_02')+f*.20;tient(v,'l',c-g_*.09+V((0,0,.06)),(-g_+V((0,0,.12))),(-f),(g_*.5-V((0,0,1))),10)
    e=v.pos('lowerarm_l');w=v.pos('hand_l');n=v.pos('neck_01');U=[n+g_*.075+f*.055+V((0,0,.03)),n-g_*.085+f*.05+V((0,0,.02))];a=mat('t#F4F6FB','#F4F6FB',.95)
    # poche sous l'avant-bras puis deux pans jusqu'au cou
    q=[];K=18
    for j in range(10):
        t=j/9
        for i in range(K):
            s=i/(K-1);b=(e+g_*.03).lerp(w-g_*.05,s);an=-1.75+t*3.5;q.append(b+f*(math.sin(an)*-.062*-1)*1.0+V((0,0,-math.cos(an)*.062)))
    o=objet('poche',q,[[j*K+i,j*K+i+1,(j+1)*K+i+1,(j+1)*K+i] for j in range(9) for i in range(K-1)],a);m=o.modifiers.new('s','SOLIDIFY');m.thickness=.006
    for d0,d1,cib in((e,w,U[0]),(e,w,U[1])):
        A=[(e+g_*.03).lerp(w-g_*.05,s/11)+f*.064+V((0,0,.012)) for s in range(12)];vs=[]
        for j in range(12):
            t=j/11
            for i,x in enumerate(A):
                y=x.lerp(cib+g_*((.5-i/11)*.05),t);y+=f*.055*math.sin(t*math.pi);vs.append(y)
        if cib is U[1]:o=objet('pan',vs,[[j*12+i,j*12+i+1,(j+1)*12+i+1,(j+1)*12+i] for j in range(11) for i in range(11)],a);m=o.modifiers.new('s','SOLIDIFY');m.thickness=.006
    tube('lien',[U[0]+f*.02-V((0,0,.0)),n+g_*.10-f*.03+V((0,0,.055)),n-f*.085+V((0,0,.05)),n-g_*.10-f*.03+V((0,0,.05)),U[1]+f*.012],.013,a);tube('lien',[U[0]+f*.02,e.lerp(U[0],.45)+f*.10,e+f*.055+V((0,0,.03))],[.014,.022,.03],a);v.regarde((.5,-3,1.4),.4);return dict(cam=(.4,-2.5,1.45),vise=(.12,0,1.22),f=56)
@sc
def fra4():
    v=allonge(victime(yeux=1,chaussures=''));k=v.pos('foot_l');k=V((k.x,k.y,0));q=v.pos('foot_r');z=surf(v,q.x-.03,q.y,[v.peau,v.bas]);o=boule((q.x-.02,q.y-.01,z+.035),.085,'#F4F6FB',(1.15,1.0,.55),.10,2,.95);b=boule((q.x-.02,q.y-.01,z+.075),.06,'#8FD6FF',(1.0,.9,.45),.25,5,.2)
    p=sauveur();genoux(p,q.x-.02,.62,58,.48);tient(p,'l',(q.x+.06,.13,z+.14),(-.3,-1,-.5),(0,0,-1),(1,.3,.3),18);tient(p,'r',(q.x-.13,.13,z+.14),(.3,-1,-.5),(0,0,-1),(-1,.3,.3),18);p.regarde(q);return dict(cam=(q.x+.35,-2.0,1.1),vise=(q.x-.10,.10,.36),f=54)
# ------------------------------------------------ AVC
def demi(v,n,k,c=1):
    """Applique une expression d'un seul côté du visage."""
def bust(x=0,cap=0,**k):p=victime(yeux=1,**k);debout(p,x,0,cap,0);return p
@sc
def avc0():
    p=bust(bouche='demi');p.regarde((.1,-3,1.6),.3);h=p.pos('head');return dict(cam=(h.x+.16,h.y-1.25,h.z+.06),vise=(h.x+.16,h.y,h.z+.045),f=70,sol=None)
@sc
def avc1():
    p=bust();z=p.pos('upperarm_l').z
    tient(p,'l',(.24,-.60,z+.04),(.05,-1,.02),(0,0,-1),(1,.2,-.5),4,0);tient(p,'r',(-.24,-.46,z-.34),(-.05,-.85,-.55),(0,0,-1),(-1,.2,-.5),22,8);p.regarde((.3,-3,1.5),.3);return dict(cam=(1.0,-2.3,1.65),vise=(.02,-.15,1.30),f=52,sol=None,pts=dict(g=p.pos('hand_l'),d=p.pos('hand_r')))
@sc
def avc2():p=bust(-.0,20,bouche='ouverte',sourcils=-1);p.regarde((.8,-3,1.5),.3);return dict(cam=(.28,-1.9,1.55),vise=(.22,0,1.46),f=56,sol=None)
@sc
def avc4():
    v=allonge(victime(yeux=1));o=boule((v.pos('head').x-.03,0,.03),.17,'#F4F6FB',(1.1,1.5,.42),.05,2,.95);v.arm.matrix_world=M.Translation((0,0,.03))@v.arm.matrix_world;p=sauveur();genoux(p,-.18,.52,44,.50);tient(p,'l',(-.10,.14,.38),(-.5,-1,-.4),(0,0,-1),(1,.3,.3),12);tient(p,'r',(-.42,.18,.40),(.2,-1,-.4),(0,0,-1),(-1,.3,.3),12);p.regarde(v.pos('head')+V((0,-.1,.05)));return dict(cam=(-.9,-3.0,1.3),vise=(-.02,.1,.44),f=56)
# ------------------------------------------------ chaleur
ROUGE='#EE9A7E'
@sc
def cha0():
    v=victime(yeux=1,sourcils=-1,peau=ROUGE,manches=0);assis(v,.42,.0,-20,pied=.55,pench=34);[tient(v,c,v.pos('calf_'+c)+V((-s*.02,-.03,.06)),(-s*.2,-1,-.6),(0,0,-1),(s,.3,0),20) for c,s in(('l',1),('r',-1))];v.tourne('neck_01','x',18);p=sauveur();genoux(p,-.42,.08,6,.50,cap=40);appelle(p,'r');tient(p,'l',(.12,.06,.60),(1,-.1,.1),(0,-.2,-1),(.2,.6,-1),16);p.regarde(v.pos('head'),.4);return dict(cam=(.0,-3.5,1.2),vise=(.02,0,.58),f=52)
@sc
def cha1():
    v=allonge(victime(peau=ROUGE,manches=0));p=sauveur();genoux(p,.02,.52,40,.50);tient(p,'l',(.10,.14,.34),(-.3,-1,-.4),(0,0,-1),(1,.3,.3),20);tient(p,'r',(-.30,.16,.38),(.2,-1,-.4),(0,0,-1),(-1,.3,.3),14);p.regarde(v.pos('head'));o=boule((1.15,.0,.04),.13,'#5AA9E6',(1.4,1,.4),.3,4,.95);r=N(dict(cam=(-.4,-3.9,1.5),vise=(.02,.1,.62),f=46),((-1.1,1.3,1.15,'f'),(2.4,4,1.,'s')));return r
def verse(p,c,q,vers,cb='#3FA9F5'):
    """Bouteille tenue, goulot en q, qui verse vers le bas."""
    d=(V(vers)).normalized();n=set(bpy.data.objects);bouteille((0,0,-.28),.30,.8,None);T=M.Translation(q)@d.to_track_quat('Z','Y').to_matrix().to_4x4();bpy.context.view_layer.update();[bouge(o,T) for o in set(bpy.data.objects)-n];return V(q)-d*.17
@sc
def cha2():
    v=allonge(victime(peau=ROUGE,torse_nu=1,manches=0));p=sauveur();genoux(p,.05,.54,38,.50);q=V((-.28,.06,.52));m=verse(p,'r',q,(-.55,-.35,-.35));tient(p,'r',m+V((-.02,.09,.03)),(.1,-1,-.1),(.2,-.2,-1),(-1,.4,.2),46,30);tube('jet',[q,q+V((-.03,-.02,-.10)),V((-.33,.02,.26))],[.007,.009,.013],eau(.7,'#8FD6FF'));R=random.Random(3)
    for i in range(70):
        x,y=R.uniform(-.5,.0),R.uniform(-.17,.15);z=surf(v,x,y,[v.peau])
        if z>.12:boule((x,y,z+.001),R.uniform(.004,.009),'#BFE9FF',(1,1,.6),0,1,.05)
    c=mat('m#FFC21A','#C9935A',.9);e=V((.30,.02,.55));tient(p,'l',e+V((.0,.14,-.03)),(-.1,-1,.1),(-1,0,0),(1,.4,.2),50,30);o=bx(e+V((-.02,-.14,.06)),(.012,.30,.24),'#E3BE8C',(8,0,12),.004,.9);p.regarde(v.pos('head'));return dict(cam=(-.6,-3.1,1.45),vise=(-.02,.08,.45),f=54)
@sc
def cha3():
    v=allonge(victime(peau=ROUGE,torse_nu=1,manches=0));PT={}
    for n,(x,y,r) in dict(cou=(v.pos('neck_01').x-.03,-.095,.062),aisd=(v.pos('upperarm_r').x+.10,-.215,.075),aisg=(v.pos('upperarm_l').x+.10,.215,.075),aine=(v.pos('thigh_r').x+.02,-.02,.075)).items():
        z=surf(v,x,y,[v.peau,v.bas]) if n in('aine',) else .11;q=V((x,y,z+(.03 if n=='aine' else .02)));boule(q,r,'#F4F6FB',(1.15,1,.62),.12,3,.95);boule(q+V((0,0,r*.38)),r*.72,'#6CC4FF',(1.1,.95,.5),.25,6,.15);PT[n]=q
    return dict(cam=(-.55,-1.7,1.75),vise=(-.16,0,.10),f=50,pts=PT)
@sc
def cha4():
    v=victime(yeux=1,peau='#F0B090',manches=0);assis(v,.32,.0,-10,pied=.52,pench=10);boit(v);v.membre('bras','l',v.pos('calf_l')+V((.02,.06,.10)),(1,.4,0));p=sauveur();genoux(p,-.38,.16,12,.50,cap=50);bouteille((-.55,-.45,0),.30,.7);tient(p,'l',(.10,.10,.80),(1,.1,.2),(0,-.3,-1),(0,.6,-1),14);p.membre('bras','r',(-.32,-.28,.50),(-.8,0,-.5));p.main('r',(.2,-1,-.6),(0,0,-1),16);p.regarde(v.pos('head')+V((0,0,.08)));return dict(cam=(.0,-3.5,1.2),vise=(.02,0,.56),f=54)
# ------------------------------------------------ hypothermie
FR='#E4C3BC'
def neige(r):sol_nature(r['cam'],r['vise'],'#DCE8F7',((-1.8,3.0,1.,'s'),(1.9,3.6,1.1,'s')));r['sol']='nature';return r
@sc
def hyp0():
    v=victime(yeux=1,sourcils=-1,peau=FR,bouche='ouverte');debout(v,0,0,12,12);f=V((.2,-1,0)).normalized();c=v.pos('spine_03')+f*.16;tient(v,'l',c+V((-.10,-.03,.05)),(-1,.35,.35),(.2,1,0),(.6,-.2,-1),16);tient(v,'r',c+V((.10,.0,.0)),(1,.35,.35),(-.2,1,0),(-.6,-.2,-1),16);return neige(dict(cam=(.4,-3.3,1.45),vise=(.15,0,1.08),f=52,soir=0))
@sc
def hyp1():
    tente();v=victime(yeux=1,sourcils=-1,peau=FR,torse_nu=1,manches=0);assis(v,.0,.35,8,pied=.44,pench=24);[tient(v,c,v.pos('calf_'+c)+V((-s*.05,-.10,-.06)),(-s,-.2,-.3),(0,1,0),(s,.3,-.3),18) for c,s in(('l',1),('r',-1))];boule((1.15,-.25,.05),.17,'#3E6FA8',(1.5,1,.4),.35,4,.5);return neige(dict(cam=(.6,-3.7,1.1),vise=(.15,.2,.58),f=52))
def emmitoufle(cap=8,x=0,c='#C8553D',**k):
    v=victime(yeux=1,peau=FR,**k);assis(v,x,0,cap,pied=.36,pench=18);R=v.arm.matrix_world.to_3x3()
    for ch,s in(('l',1),('r',-1)):v.membre('bras',ch,v.pos('spine_01')+R@V((-s*.02,-.20,.02)),R@V((s,.0,-.6)))
    return v
def bonnet(p,c='#E8323F'):
    h=p.pos('head');R=(p.arm.matrix_world.to_3x3()@p.arm.pose.bones['head'].matrix.to_3x3()@p.repos['head'].to_3x3().inverted()).to_4x4();o=tour([(.127,.0),(.133,.03),(.131,.05),(.120,.09),(.085,.135),(.03,.158),(0,.16)],mat('t'+c,c,.95,0,.05));o.scale=(.97,1.14,1);bpy.context.view_layer.update();o.matrix_world=M.Translation(h)@R@M.Translation((0,.012,.115))@o.matrix_world;q=boule((0,0,0),.03,'#FFFFFF',(1,1,1),.2,2,.95);q.matrix_world=M.Translation(h)@R@M.Translation((0,.012,.29))
@sc
def hyp2():
    v=emmitoufle();couverture(v,'#C8553D',.02);bonnet(v);o=couverture(v,'#FFC93A',.045,cou=-.13,ro=.22,met=1,vox=.035);return dict(cam=(.45,-2.6,1.1),vise=(.15,0,.52),f=48)
@sc
def hyp3():
    [bx((0,0,z),(2.0,.72,.05),c,bis=.02,ro=.95) for z,c in((.025,'#C9935A'),(.075,'#5B8DEF'),(.125,'#7FA6F0'))];v=allonge(victime(yeux=1,peau=FR));v.arm.matrix_world=M.Translation((0,0,.15))@v.arm.matrix_world;v.maj();couverture(v,'#C8553D',.02,lisse=12);bonnet(v);return dict(cam=(-.7,-2.7,1.3),vise=(-.02,0,.18),f=54)
@sc
def hyp4():
    v=emmitoufle();couverture(v,'#C8553D',.02);bonnet(v);boit(v,'r','tasse');return dict(cam=(.45,-2.6,1.1),vise=(.15,0,.52),f=48)
# ------------------------------------------------ eau de réhydratation
CT=dict(cam=(.05,-1.15,.58),vise=(.0,0,.12),f=52)
def carafe(p,plein=.8,c='#CDEBFF'):
    p=V(p);tour([(0,0),(.055,0),(.062,.02),(.062,.17),(.048,.215),(.052,.25),(.048,.25),(.044,.215),(.057,.168),(.056,.012),(0,.012)],transp('car',c,.20),p);tour([(0,.013),(.054,.013),(.0555,.02),(.0555,.17*plein+.012),(0,.17*plein+.012)],eau(.85,'#3FA9F5'),p);tube('an',[p+V(x) for x in((.050,0,.225),(.11,0,.21),(.11,0,.09),(.060,0,.07))],.008,transp('car2',c,.8))
@sc
def sro0():carafe((-.12,0,0),.95);bouteille((.14,.08,0),.31,.2);return P(dict(CT,pts=dict(n=V((-.05,0,.175)))))
@sc
def sro1():
    carafe((-.27,.10,0),.95);bx((.36,.16,.09),(.15,.10,.18),'#F4F6FB',(0,0,-10));bx((.355,.107,.10),(.12,.004,.08),'#E8323F',(0,0,-10),.002)
    for i in range(6):x=-.12+(i%3)*.13;y=-.05-(i//3)*.12;cuillere((x,y,.016),(x+.075,y-.045,.018),'#FFFFFF',.9)
    return P(dict(CT,vise=(.02,-.02,.10)))
@sc
def sro2():carafe((-.22,.06,0),.95);tour([(0,0),(.036,0),(.036,.10),(.030,.115),(0,.118)],mat('m#5B8DEF','#5B8DEF',.4),(.30,.12,0));cuillere((.06,-.06,.018),(.20,-.12,.022),None,1.25);boule((.050,-.055,.024),.014,'#FFFFFF',(1,1.2,.5),.1,3,.95);return P(dict(CT,cam=(.05,-.95,.52),vise=(.03,0,.09)))
@sc
def sro3():
    carafe((0,0,0),.95);p=Perso('p');debout(p,-.25,.62,20,25);p.arm.matrix_world=M.Translation((0,0,-.92))@p.arm.matrix_world;p.maj();c=V((.012,0,.20));tube('cu',[V((-.01,0,.06)),V((.0,0,.16)),V((.03,.02,.33))],.0045,mat('acier','#DCE5F5',.25,0,.9));tient(p,'l',(.115,.10,.355),(-.75,-.7,-.3),(-.2,.2,-1),(1,.4,.2),46,34);[setattr(o,'hide_render',True) for o in p.obs if o not in(p.haut,p.peau)];return P(dict(CT,cam=(.05,-1.0,.5),vise=(.0,0,.17)),y=1.2)
if __name__=='__main__':lance(S,sys.argv[1:])
