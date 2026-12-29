from objets import *
import m1,m2,m3,m4
from m1 import ROUGE,plaie_bras,verse
from m2 import MU,CP,CK
from m3 import mal,maison,matelas,porte
S.clear()
PAL='#EBCDB9'
def bust(x=0,cap=0,**k):a=dict(yeux=1);a.update(k);p=victime(**a);debout(p,x,0,cap,0);return p
def poing(p,c='r',dx=.0,dz=.0):
    """Main crispée au milieu de la poitrine."""
    s=1 if c=='l' else -1;R=p.arm.matrix_world.to_3x3();g_=R@V((1,0,0));f=R@V((0,-1,0));a=p.pos('spine_03').lerp(p.pos('spine_03',1),.70)+g_*(.02+dx)+V((0,0,dz))
    from mathutils.bvhtree import BVHTree
    vs,ns,fs=monde(p.haut);h=BVHTree.FromPolygons(vs,fs).ray_cast(a+f*.6,-f);q=h[0]+f*.040;tient(p,c,q+g_*s*.085-V((0,0,.02)),(-g_*s+V((0,0,.22))),(-f),(g_*s*.7-V((0,0,1))),38,20)
def sueur(p,n=9):
    vs,ns,fs=monde(p.peau);h=p.pos('head');R=random.Random(4);import mathutils;f=p.arm.matrix_world.to_3x3()@V((0,-1,0));L=[(a,b) for a,b in zip(vs,ns) if a.z>h.z+.09 and b.dot(f)>.35 and a.z<h.z+.19];R.shuffle(L);K=[]
    for a,b in L:
        if len(K)<n and all((a-c).length>.026 for c in K):K.append(a);boule(a+b*.002,.0062,'#8FD6FF',(1,1,1.45),0,1,.05)
def pres(p,x,cible,cap=70,pench=10):
    """Sauveteur à genoux qui pose une main sur l'épaule de la victime assise."""
    genoux(p,x,.06,pench,.50,cap=cap);return p
BZ=dict(cam=(.35,-2.5,1.45),vise=(.16,0,1.30),f=54)
@sc
def inf0():v=bust(0,14,sourcils=-1,bouche='ouverte');poing(v);v.regarde((.5,-3,1.0),.4);return dict(BZ)
@sc
def inf1():v=bust(0,14,sourcils=-1,peau=PAL,yeux=.5);poing(v);v.regarde((.4,-3,1.3),.3);sueur(v,12);h=v.pos('head');return dict(cam=(h.x+.42,h.y-1.5,h.z+.10),vise=(h.x+.17,h.y,h.z-.04),f=58)
@sc
def inf3():
    v=victime(yeux=1,sourcils=-1,peau=PAL);assis(v,.30,.42,-12,pied=.46,pench=-14);poing(v);v.membre('bras','l',v.pos('calf_l')+V((.04,.10,.0)),(1,.2,-.3));v.main('l',(0,-1,-.4),(0,0,-1),14);boule((.30,.72,.36),.26,'#F4F6FB',(1.1,.55,1.4),.05,2,.95);p=sauveur();genoux(p,-.42,.28,10,.50,cap=62);e=v.pos('upperarm_r');tient(p,'l',e+V((-.10,.0,.075)),(1,.05,-.25),(0,0,-1),(0,.6,-1),16);p.membre('bras','r',(-.28,-.20,.46),(-.6,-.3,-.4));p.main('r',(.4,-1,-.5),(0,0,-1),14);p.regarde(v.pos('head')+V((0,0,.08)));return dict(cam=(.0,-3.5,1.2),vise=(.0,.1,.66),f=48)
# ------------------------------------------------ allergie
@sc
def all0():
    v=bust(0,6,sourcils=-1,bouche='demi',peau='#F0B49A',plus=(('expression/units/caucasian/mouth-protusion',.8),('expression/units/caucasian/mouth-eversion',.7)));h=v.pos('head')
    for x,z,r in((-.055,.055,.020),(.050,.040,.024),(-.030,.135,.018),(.035,.150,.015),(.01,-.055,.024),(-.045,-.075,.019),(.055,-.07,.016)):patch(v,h+V((x,-.12 if z>0 else -.06,z)),r,'#E2685C',.0006,rough=.55)
    return dict(cam=(h.x+.17,h.y-1.35,h.z+.06),vise=(h.x+.17,h.y,h.z+.02),f=64)
def stylo(bout,vers,capuchon=1,k=1.25):
    """Stylo auto-injecteur : `bout` = extrémité orange (aiguille), `vers` = direction de l'aiguille."""
    n=set(bpy.data.objects);tour([(0,0),(.0085,0),(.010,.004),(.010,.022)],mat('m#F47B20','#F47B20',.4),(0,0,0));tour([(.0125,.020),(.0135,.024),(.0135,.128),(.011,.134),(0,.134)],mat('m#FFD84A','#FFD84A',.4));tour([(.0138,.050),(.0138,.095)],mat('m#FFFFFF','#FFFFFF',.5));
    if capuchon:tour([(0,.134),(.009,.134),(.009,.152),(.007,.156),(0,.156)],mat('m#2F5FD0','#2F5FD0',.4))
    T=M.Translation(bout)@V(vers).normalized().to_track_quat('-Z','Y').to_matrix().to_4x4()@M.Scale(k,4);bpy.context.view_layer.update();O=[o for o in set(bpy.data.objects)-n]
    for o in O:bouge(o,T)
    return O
@sc
def all1():
    p=derriere(-.02,.62,0,14);b=V((-.055,.0,.265));d=V((-1,0,-.12)).normalized();stylo(b,d,0,1.35);e=b-d*.134*1.35;c=e-d*.075;b0=b;tour([(0,0),(.013,0),(.013,.024),(.010,.030),(0,.030)],mat('m#2F5FD0','#2F5FD0',.4),c,(0,84,0));m=b-d*.085
    tient(p,'r',m+V((-.035,.090,.005)),(.55,-.82,.05),(.25,.1,-1),(-1,.4,-.2),58,34);tient(p,'l',c+V((.115,.055,.030)),(-.92,-.38,-.10),(-.1,.1,-1),(1,.4,-.2),40,38);p.regarde(m,.4);return P(dict(CK,cam=(.10,-1.35,.62),vise=(.02,.05,.30),pts=dict(o=b,c=c)),y=1.3,mur=MU)
@sc
def all2():
    v=victime(yeux=1,sourcils=-1,peau='#F0B49A');assis(v,-.20,.10,0,siege=.44,pied=.42,pench=4,ecart=.13);bx((-.20,.16,.22),(.52,.46,.44),'#3E63B8',bis=.04);[tient(v,c,v.pos('calf_'+c)+V((s*(.0 if c=='l' else .0),.06,.09)),(0,-1,-.35),(0,0,-1),(s,.2,-.2),14) for c,s in(('r',-1),)];tient(v,'l',v.pos('thigh_r').lerp(v.pos('calf_r'),.45)+V((.09,-.02,.11)),(-.6,-.8,-.05),(0,0,-1),(1,.1,-.3),14)
    th=v.pos('thigh_l').lerp(v.pos('calf_l'),.55);th=V((th.x,th.y,th.z));from mathutils.bvhtree import BVHTree
    vs,ns,fs=monde(v.bas);h=BVHTree.FromPolygons(vs,fs).ray_cast(th+V((.4,0,0)),V((-1,0,0)));q=h[0];v.regarde(q+V((.1,-.5,.3)),.4);p=sauveur();O=stylo(q,(-1,0,0),0,1.5);W0=[o.matrix_world.copy() for o in O]
    def pose(k):
        def f():
            dx=V((.14*k,0,.02*k));p.raz();genoux(p,.63,.06,24,.46,cap=-86)
            for o,w in zip(O,W0):o.matrix_world=M.Translation(dx)@w
            tient(p,'r',q+dx+V((.115,.085,.030)),(-.05,-1,-.08),(0,-.15,-1),(.5,.8,-.2),60,30);p.membre('bras','l',p.pos('calf_l').lerp(p.pos('thigh_l'),.35)+V((-.03,0,.11)),(.3,-1,-.2));p.main('l',(-1,-.2,-.3),(0,0,-1),14);p.regarde(q)
        return f
    return dict(cam=(.55,-2.3,1.25),vise=(.24,0,.75),f=44,images=[pose(0),pose(1)],pts=dict(q=q))
# ------------------------------------------------ convulsions
def secoue(v,k):
    v.raz();allonge(v);d=(-1,1)[k%2]*.5+(0,.5,0)[k%3];R=random.Random(k)
    for c in 'lr':
        e=v.pos('upperarm_'+c);sg=1 if e.y>0 else -1;j=R.uniform(-.03,.03);tient(v,c,(e.x+.16+j,sg*(.19+j),.30+.05*d*sg),(-.35,-sg*.35,.6),(0,-sg,.1),(.7,sg,-.3),52,30);h=v.pos('thigh_'+c);v.membre('jambe',c,(h.x+.80,sg*.12,.11+.045*(d*sg+.4)),(0,0,1))
    v.tourne('neck_01','x',-8-5*d)
@sc
def con0():
    v=victime(yeux=0,sourcils=-1);secoue(v,0);p=sauveur();genoux(p,.74,.60,40,.50,cap=-28);bx((1.12,.12,.20),(.36,.36,.05),'#D9A05B',bis=.012);[bx((1.12+a*.15,.12+b*.15,.09),(.035,.035,.18),'#A9693A',bis=.005) for a in(-1,1) for b in(-1,1)];cyl((1.1,.10,.27),.045,.09,'#E8323F')
    tient(p,'l',(1.02,.36,.27) if 0 else (1.06,.34,.25),(.3,-1,-.2),(0,0,-1),(1,.4,.2),14);tient(p,'r',(.92,.24,.24),(1,-.2,-.1),(0,0,-1),(-1,-.2,.3),12);p.regarde(v.pos('head')+V((.1,0,.1)),.4);return dict(cam=(-.15,-3.5,1.35),vise=(.14,.1,.42),f=52,images=[lambda k=k:secoue(v,k) for k in(0,1,2)])
@sc
def con1():
    v=victime(yeux=0,sourcils=-1);secoue(v,0);h=v.pos('head');v.arm.matrix_world=M.Translation((0,0,.02))@v.arm.matrix_world;v.maj();h=v.pos('head');boule((h.x-.04,0,.035),.17,'#8B6FD6',(1.05,1.45,.42),.06,2,.95);p=sauveur();genoux(p,h.x-.66,0,60,.46,cap=90)
    for c,s in(('l',1),('r',-1)):tient(p,c,(h.x-.22,s*.155,.10),(1,-s*.12,-.10),(0,-s*.6,.8),(-.3,s,.3),12)
    p.regarde(h);return dict(cam=(-.55,-2.4,1.15),vise=(-.60,0,.36),f=52)
@sc
def con5():
    v=victime(yeux=1);assis(v,.30,.0,-18,pied=.50,pench=12);[tient(v,c,v.pos('calf_'+c)+V((-s*.04,-.08,.0)),(-s,-.3,-.2),(0,.7,-.7),(s,.3,-.3),20) for c,s in(('l',1),('r',-1))];v.regarde((-.35,-.6,.75),.4);p=sauveur(bouche='sourire');assis(p,-.32,.06,22,pied=.46,pench=8);e=v.pos('upperarm_r');tient(p,'l',e+V((-.07,.05,.085)),(1,.0,-.35),(0,0,-1),(.2,.7,-.5),16);tient(p,'r',p.pos('calf_r')+V((-.01,-.02,.10)),(.1,-1,-.3),(0,0,-1),(-.5,-.2,-1),14);p.regarde(v.pos('head')+V((0,-.05,.08)),.4);return dict(cam=(.0,-3.0,1.05),vise=(.0,0,.50),f=54)
@sc
def con2():
    v=victime(yeux=0,sourcils=-1,bouche='demi');allonge(v);h=v.pos('head');p=sauveur();genoux(p,h.x+.10,.52,54,.48);q=V((h.x+.03,0,h.z+.21));e=V((h.x+.052,.0,h.z+.165));m=e+V((.06,.10,.13));tube('cu',[e,m],[.005,.006],mat('m#C9D3E4','#C9D3E4',.25));boule(e,.022,'#C9D3E4',(.8,1.2,.5),0,1,.25);tient(p,'r',m+V((-.01,.085,.03)),(.05,-.95,-.3),(.2,.2,-1),(-1,.4,.2),48,36);tient(p,'l',v.pos('upperarm_l').lerp(v.pos('upperarm_r'),.35)+V((.10,.06,.13)),(-.1,-1,-.25),(0,0,-1),(1,.4,.2),14);p.regarde(e);return dict(cam=(h.x+.10,-2.1,1.15),vise=(h.x+.20,.10,.42),f=52,pts=dict(e=e))
# ------------------------------------------------ malaise
@sc
def mal4():
    p,h,a=seule('r',(-1,-.25,.05),(0,-.15,1),12,8,haut='#FFC21A');q=h.lerp(p.pos('middle_01_r'),.95);[bx(q+V(x)+V((0,0,.030)),(.028,.028,.024),'#FFFFFF',(0,0,r),.003,.9) for x,r in(((-.010,-.012,0),12),((.030,.006,0),-18),((-.035,.020,0),40),((.006,.010,.025),25))];return dict(cam=(h.x-.02,h.y-.85,h.z+.42),vise=(h.x-.02,h.y,h.z+.02),f=60,sol=None)
def emmitouflee(x=.30,**k):
    v=victime(yeux=1,**k);assis(v,x,0,-14,pied=.40,pench=14);R=v.arm.matrix_world.to_3x3();[v.membre('bras',c,v.pos('spine_01')+R@V((-s*.02,-.20,.02)),R@V((s,0,-.6))) for c,s in(('l',1),('r',-1))];couverture(v,'#C8553D',.02);return v
@sc
def mal5():v=emmitouflee();p=sauveur();genoux(p,-.40,.10,8,.50,cap=66);tient(p,'l',(.06,.02,.70),(1,.0,-.3),(0,0,-1),(.1,.7,-1),16);p.membre('bras','r',(-.28,-.26,.46),(-.6,-.3,-.4));p.main('r',(.4,-1,-.5),(0,0,-1),14);v.regarde((-.5,-1.2,.9),.4);p.regarde(v.pos('head')+V((0,0,.08)));return dict(cam=(.0,-3.2,1.15),vise=(.0,0,.62),f=49)
# ------------------------------------------------ noyade
def plage(r,z=-.10,y0=.55,sable='#EBCF96'):
    """Sable devant, mer derrière."""
    g=mat('sable',sable,.95,0,.04);bm=bmesh.new();bmesh.ops.create_grid(bm,x_segments=70,y_segments=70,size=9)
    for x in bm.verts:x.co.z=-max(0,x.co.y-y0+.10*math.sin(x.co.x*1.7))*.42+.012*math.sin(x.co.x*3+x.co.y*5)
    me=bpy.data.meshes.new('pl');bm.to_mesh(me);bm.free();me.shade_smooth();o=bpy.data.objects.new('pl',me);bpy.context.collection.objects.link(o);me.materials.append(g)
    m=mat('mer','#2E8FD0',.10,0,.6);bm=bmesh.new();bmesh.ops.create_grid(bm,x_segments=160,y_segments=160,size=22)
    for x in bm.verts:x.co.y+=20;x.co.z=z+.030*math.sin(x.co.y*2.6+.6*math.sin(x.co.x*.9))+.012*math.sin(x.co.x*3.1+x.co.y)
    me=bpy.data.meshes.new('me');bm.to_mesh(me);bm.free();me.shade_smooth();o=bpy.data.objects.new('me',me);bpy.context.collection.objects.link(o);me.materials.append(m);R=random.Random(1);[boule((-3+i*.16,y0+.33-.10*math.sin((-3+i*.16)*1.7)+R.uniform(-.03,.03),z+.02),R.uniform(.05,.09),'#FFFFFF',(1.5,1,.35),.2,i%5,.6) for i in range(40)];r['sol']='nature';return r
def nageur(x,y,z=-.10,bras=1):
    v=victime(yeux=1,sourcils=-1,bouche='ouverte',torse_nu=1,manches=0);debout(v,x,y,0,0);T=M.Translation((0,0,z-1.36));v.arm.matrix_world=T@v.arm.matrix_world;v.maj();h=v.pos('head');s=1
    if bras:tient(v,'l',h+V((.26,-.05,.40)),(.1,0,1),(0,-1,0),(1,.2,-.4),8,0,)
    else:tient(v,'l',h+V((.16,-.40,-.0)),(0,-1,.1),(0,0,-1),(1,.2,-.4),40)
    v.membre('bras','r',h+V((-.36,-.25,-.10)),(-1,0,-.4));v.main('r',(-.4,-1,0),(0,0,-1),10);[boule(h+V((math.cos(a)*.30,math.sin(a)*.22,-.085)),.045,'#FFFFFF',(1.4,1,.4),.2,i%5,.6) for i,a in enumerate([k*.63 for k in range(10)])];return v
def bouee(p,rot=(0,0,0),k=1):
    for i in range(8):
        n=8;a0=i*2*math.pi/8;pts=[(math.cos(a0+j/6*math.pi/4)*.22*k,math.sin(a0+j/6*math.pi/4)*.22*k,0) for j in range(7)];o=tube('bou',pts,[.055*k]*7,mat('m'+('#E8323F' if i%2 else '#FFFFFF'),'#E8323F' if i%2 else '#FFFFFF',.4));pose_(o,p,rot)
@sc
def noy0():
    r=dict(cam=(.25,-3.9,1.55),vise=(.35,.4,.84),f=42);plage(r);nageur(1.05,3.0);p=sauveur();debout(p,-.45,-.25,12,2);appelle(p,'r');tient(p,'l',(-.02,-.10,1.22) if 0 else (.05,-.02,1.24),(.8,.55,.05),(0,0,-1),(.5,-.4,-1),6,0);p.regarde((-.1,-3.5,1.4),.3);return r
@sc
def noy1():
    r=dict(cam=(.1,-3.7,1.65),vise=(.20,.4,.80),f=41);plage(r);v=nageur(.98,2.05,bras=0);p=sauveur();debout(p,-.62,.10,128,10,avance=.10);bouee((.74,1.45,-.05),(6,0,0),1.05);a=V((-.18,.36,1.12));tient(p,'l',a+V((-.02,.02,0)),(.7,.7,-.1),(-.2,.2,-1),(-.3,.6,-1),50,28);tient(p,'r',a+V((-.02,-.20,-.10)),(.7,.7,-.1),(-.2,.2,-1),(.4,-.8,-1),50,28);tube('co',[a+V((.05,-.16,-.12)),a+V((.08,.06,-.03)),V((.25,.95,.45)),V((.62,1.30,.02))],.011,mat('m#F47B20','#F47B20',.8));p.regarde(v.pos('head'),.4);return r
@sc
def noy3():
    import secours as s_;v=s_.pls(victime(bouche='ouverte',torse_nu=1,manches=0),1,1,1,88,1);o=couverture(v,'#C8553D',.018,cou=-.12,lisse=14,parts=[v.peau,v.bas]);return dict(cam=(-2.3,-1.9,1.75),vise=(-.05,-.14,.12),f=66)
@sc
def noy5():
    v=allonge(victime(torse_nu=1,manches=0));p=sauveur();genoux(p,v.st.x+.02,.50,50,.50);z=surf(v,v.st.x,-.02,[v.peau]);boule((v.st.x+.0,-.02,z+.022),.085,'#FFFFFF',(1.35,1.1,.36),.16,3,.95);tient(p,'l',(v.st.x+.05,.075,z+.075),(-.35,-.95,-.12),(0,0,-1),(1,.4,.2),10);tient(p,'r',(v.st.x-.20,.17,z+.08),(.1,-1,-.35),(0,0,-1),(-1,.4,.2),14);p.regarde(v.st);R=random.Random(5)
    for i in range(46):
        x,y=R.uniform(-.55,-.02),R.uniform(-.16,.13);zz=surf(v,x,y,[v.peau])
        if zz>.1:boule((x,y,zz+.001),R.uniform(.004,.008),'#BFE9FF',(1,1,.6),0,1,.05)
    boite('dae',(.30,.24,.09),(.42,-.46,.05),mat('dae','#FFC21A',.4),(0,0,8),.03);boite('ec',(.15,.09,.01),(.39,-.44,.097),mat('ecran','#3FE0B5',.3,0,.3,.9),(0,0,8),.004);boite('bt',(.045,.045,.02),(.515,-.47,.10),mat('btr','#E8323F',.4,0,.3,.4),(0,0,8),.01);return dict(cam=(-.45,-3.0,1.45),vise=(-.02,.08,.42),f=54)
# ------------------------------------------------ électrocution
def machine(p,rot=0):
    """Outil électrique tombé, avec son câble."""
    p=V(p);bx(p+V((0,0,.05)),(.20,.075,.085),'#2F7F6B',(0,0,rot),.02,.4);R=M.Rotation(math.radians(rot),3,'Z');bx(p+R@V((-.085,0,-.0))+V((0,0,.035)),(.055,.055,.12),'#23242B',(0,0,rot),.015);cyl(p+R@V((.13,0,0))+V((0,0,.055)),.020,.08,'#C9D3E4',(0,90,rot),.3);tube('m',[p+R@V((.16,0,0))+V((0,0,.055)),p+R@V((.21,0,0))+V((0,0,.055)),p+R@V((.25,0,0))+V((0,0,.055))],.007,mat('m#C9D3E4','#C9D3E4',.3));return p+R@V((-.10,0,0))
def cable(a,b,c='#23242B'):a,b=V(a),V(b);d=b-a;tube('cab',[a+V((0,0,.03)),a+d*.25+V((.05,-.10,.012)),a+d*.5+V((-.04,.10,.012)),a+d*.78+V((.04,-.05,.012)),b],.008,mat('m'+c,c,.6))
def prise(x,z,y=1.02):bx((x,y,z),(.10,.02,.10),'#FFFFFF',bis=.01,ro=.35);cyl((x,y-.012,z),.032,.01,'#DCE5F5',(90,0,0));cyl((x,y-.035,z),.024,.045,'#23242B',(90,0,0))
def gisant(x=.35):
    v=victime(sourcils=-1);allonge(v);v.arm.matrix_world=M.Translation((x,0,0))@v.arm.matrix_world;v.maj();h=v.pos('upperarm_r');tient(v,'r',(h.x+.34,h.y-.24,.075),(.8,-.55,-.05),(0,0,-1),(.2,-1,.1),44,24);return v,v.pos('middle_01_r')
@sc
def jus0():
    v,h=gisant(.42);q=machine((h.x+.05,h.y-.04,0),160);cable(q+V((.18,0,0)),(1.55,.95,.25));prise(1.55,.28);p=sauveur();debout(p,-.72,.30,55,2,avance=.06);a=p.pos('upperarm_l');tient(p,'l',(-.30,.02,1.28),(.25,-.1,1),(.85,-.5,.05),(.2,.5,-1),4,0,);tient(p,'r',(-.62,-.18,1.05),(.3,-.5,.8),(.6,-.8,0),(-.8,-.2,-1),4,0,);p.regarde(v.pos('head')+V((.3,0,0)),.5);return I(dict(cam=(.2,-3.6,1.6),vise=(.10,.1,.80),f=40,pts=dict(m=h,t=v.pos('spine_03'))),1.05)
@sc
def jus2():
    v,h=gisant(.62);q=machine((h.x+.05,h.y-.04,0),160);cable(q+V((.18,0,0)),(1.75,.95,.25));p=sauveur();debout(p,-.88,-.05,18,2);appelle(p,'l');p.regarde((-.5,-3,1.4),.4);return I(dict(cam=(.2,-3.8,1.6),vise=(.06,.1,.82),f=40,pts=dict(m=h,p=p.pos('foot_l'))),1.05)
@sc
def jus3():
    for x,y in((1.35,1.6),):tube('pot',[(x,y,0),(x+.02,y,1.6),(x+.05,y,3.6)],[.085,.075,.065],mat('bois','#8A6A4A',.95));bx((x+.05,y,3.05),(.9,.07,.07),'#8A6A4A',(0,-8,0),.01)
    tube('fil',[(1.05,1.55,3.05),(.95,1.2,1.7),(.75,.7,.35),(.45,.25,.03),(.05,.12,.02),(-.05,-.15,.02),(.18,-.32,.02)],.013,mat('m#23242B','#23242B',.5));p=sauveur();debout(p,-1.15,-.05,30,2);tient(p,'l',(-.76,-.36,1.28),(.25,-.1,1),(.7,-.7,.05),(.4,.4,-1),4,0,);p.regarde((.3,-1.2,.8),.4);return N(dict(cam=(.05,-4.0,1.6),vise=(.02,.2,.90),f=43,pts=dict(b=(.18,-.32,.05),p=p.pos('foot_l'))),((-2.4,5,1.,'f'),))
# ------------------------------------------------ produit toxique
def flacon(p,k=1,c='#7A4FD0',cap='#FFC21A',rot=(0,0,0),bou=1):
    n=set(bpy.data.objects);tour([(0,0),(.042,0),(.046,.008),(.046,.13),(.034,.165),(.017,.185),(.017,.200),(0,.200)],mat('m'+c,c,.35,0,.4));bx((0,-.0445,.075),(.060,.006,.075),'#FFFFFF',bis=.002);q=bx((0,-.049,.078),(.030,.003,.030),'#E8323F',(0,45,0),0);bx((0,-.051,.078),(.0225,.003,.0225),'#FFFFFF',(0,45,0),0);bx((0,-.053,.081),(.004,.003,.013),'#23242B',bis=0);bx((0,-.053,.071),(.004,.003,.004),'#23242B',bis=0)
    if bou:cyl((0,0,.212),.021,.03,cap)
    T=M.Translation(p)@M.Rotation(math.radians(rot[2]),4,'Z')@M.Rotation(math.radians(rot[1]),4,'Y')@M.Rotation(math.radians(rot[0]),4,'X')@M.Scale(k,4);bpy.context.view_layer.update();[bouge(o,T) for o in set(bpy.data.objects)-n]
@sc
def tox0():flacon((-.25,.04,0),1.25,bou=0);cyl((-.13,-.09,.015),.026,.034,'#FFC21A');verre((.09,.02,0),.13,.75,liq='#FFFFFF');verre((.27,.04,0),.13,.75);return P(dict(CP,vise=(.02,0,.11),cam=(.05,-1.1,.52),pts=dict(a=(.18,.02,.07))),mur=MU)
@sc
def tox1():
    p=derriere(-.05,.62,4,12);q=V((.06,.10,.30));flacon(q,1.15,rot=(-12,0,6));tient(p,'l',q+V((.085,.115,.055)),(-.55,-.80,.12),(-.80,.35,.0),(1,.4,-.4),44,24);bx((-.24,-.02,.003),(.20,.26,.004),'#FFFFFF',(0,0,8),.001);tube('sty',[(-.205,-.05,.006),(-.17,.0,.055),(-.115,.055,.12)],[.0015,.006,.006],mat('m#2F5FD0','#2F5FD0',.4));tient(p,'r',(-.155,.105,.075),(-.2,-.95,-.25),(.3,.1,-.9),(-1,.4,.1),46,34);p.regarde(q+V((0,0,.1)),.5);return P(dict(CK,cam=(.10,-1.55,.80),vise=(.0,.1,.33)),y=1.3,mur=MU)
@sc
def tox3():
    v=bras_eau('');n=V((0,-1,.35)).normalized();c,nn=dessus(v,v.pl,n);patch(v,c,.040,'#B7D94C',.0016,rough=.12,ov=.75);patch(v,c+V((.055,0,-.01)),.014,'#B7D94C',.0016,rough=.12);patch(v,c+V((-.060,0,.008)),.011,'#B7D94C',.0016,rough=.12);x,y,z=c;robinet((x,y+.02,z+.13),1);e=eau(.55,'#8FD6FF');tube('jet',[(x,y+.02,z+.13),(x,y+.01,z+.05),(x,y,z+.012)],[.009,.008,.010],e);tube('j2',[(x-.028,y-.01,z+.002),(x,y-.008,z+.010),(x+.03,y-.01,z+.0)],[.006,.013,.006],e);tube('j3',[(x,y-.012,z),(x+.003,y-.022,z-.04),(x+.003,y-.016,z-.10)],[.012,.009,.003],e);return cam_eau(v)
@sc
def tox4():
    v=victime(yeux=1,sourcils=-1);allonge(v);v.tourne('neck_01','z',-24);v.tourne('head','z',-40);h=v.pos('head');R=v.arm.matrix_world.to_3x3()@v.arm.pose.bones['head'].matrix.to_3x3()@v.repos['head'].to_3x3().inverted();ref=v.os['head'][0];o_=[h+R@(v.oeil[c]-ref)+R@V((0,-.030,0)) for c in 'lr'];q=min(o_,key=lambda x:x.z);e=max(o_,key=lambda x:x.z);print('yeux',[tuple(round(a,2) for a in x) for x in o_])
    p=sauveur();genoux(p,h.x-.06,.50,56,.48);b=q+V((-.085,-.045,.15));m=verse(p,'r',b,(.42,-.50,-.42));tient(p,'r',m+V((-.02,.09,.03)),(.1,-1,-.1),(.2,-.2,-1),(-1,.4,.2),46,30);tube('jet',[b,b+V((.026,-.022,-.045)),q+V((-.024,-.030,.050)),q+V((0,-.012,.002))],[.006,.007,.008,.010],eau(.8,'#8FD6FF'));tube('jet2',[q+V((0,-.012,.002)),q+V((.0,-.018,-.03)),q+V((.0,-.02,-.085))],[.010,.008,.004],eau(.8,'#8FD6FF'));tient(p,'l',(h.x+.10,.13,h.z+.13),(-.55,-.75,-.25),(-.2,-.2,-1),(1,.3,.3),16);p.regarde(q);return dict(cam=(h.x+.0,-1.75,.80),vise=(h.x+.04,.05,.32),f=54,pts=dict(q=q))
@sc
def tox5():
    maison((-1.75,4.0,0),14,1);v=victime(yeux=1,sourcils=-1,bouche='ouverte');assis(v,.62,.0,-14,pied=.48,pench=16);[tient(v,c,v.pos('calf_'+c)+V((-s*.02,-.02,.07)),(-s*.2,-1,-.6),(0,0,-1),(s,.3,0),20) for c,s in(('l',1),('r',-1))];p=sauveur();genoux(p,-.10,.10,8,.50,cap=64);tient(p,'l',(.40,.06,.80),(1,.0,-.3),(0,0,-1),(.1,.7,-1),16);p.membre('bras','r',(.02,-.24,.46),(-.6,-.3,-.4));p.main('r',(.4,-1,-.5),(0,0,-1),14);p.regarde(v.pos('head')+V((0,0,.08)));return N(dict(cam=(.25,-3.7,1.35),vise=(.12,.2,.72),f=46),((2.4,3.2,1.,'f'),),c='#6DB070')
# ------------------------------------------------ choc à la tête
def bosse(v,x=.045,z=.165):
    h=v.pos('head');R=(v.arm.matrix_world.to_3x3()@v.arm.pose.bones['head'].matrix.to_3x3()@v.repos['head'].to_3x3().inverted());q=h+R@V((x,-.125,z));patch(v,q,.021,'#C98BA8',.0055,rough=.5);patch(v,q,.011,'#A95A86',.0070,rough=.5);return q
@sc
def tet0():
    v=victime(yeux=1,sourcils=-1);assis(v,.38,.0,-20,pied=.52,pench=12);mal(v,'l');v.membre('bras','r',v.pos('calf_r')+V((-.02,.0,.09)),(-1,.2,0));v.main('r',(.1,-1,-.4),(0,0,-1),14);bosse(v,-.045);p=sauveur();genoux(p,-.40,.06,8,.50,cap=68);tient(p,'l',(.02,-.05,.84),(.35,0,1),(1,-.2,.1),(-.1,.6,-1),4,0);tient(p,'r',(-.02,-.26,.60),(1,.1,.1),(0,0,-1),(-.3,-.6,-1),12);p.regarde(v.pos('head')+V((0,0,.08)));return dict(cam=(.0,-3.2,1.15),vise=(.02,0,.64),f=47)
@sc
def tet1():v=bust(0,4,sourcils=-1,yeux=.5,peau=PAL);bosse(v);h=v.pos('head');return dict(cam=(h.x+.17,h.y-1.35,h.z+.08),vise=(h.x+.17,h.y,h.z+.04),f=64)
@sc
def tet2():
    v=victime(yeux=1,sourcils=-1);assis(v,.16,.0,-6,pied=.50,pench=6);h=v.pos('head');q=h+V((-.045,-.115,.150));boule(q+V((0,-.004,0)),.050,'#FFFFFF',(1.1,.40,.95),.12,3,.95);boule(q+V((.012,-.020,-.006)),.017,'#D8404A',(1.1,.35,1),.12,4,.9);p=sauveur();genoux(p,-.42,.10,6,.50,cap=68);tient(p,'l',q+V((-.105,-.012,-.035)),(.92,.10,.28),(.15,1,0),(-.1,.5,-1),10);tient(p,'r',v.pos('upperarm_r')+V((-.10,-.05,.05)),(1,.2,-.1),(0,.1,-1),(-.2,-.8,-.9),16);p.regarde(q);v.regarde((.2,-3,.8),.3);return dict(cam=(-.02,-2.2,1.05),vise=(-.02,0,.80),f=56,pts=dict(q=q))
@sc
def tet3():
    v=allonge(victime());bosse(v,-.03);h=v.pos('head');p=sauveur();genoux(p,h.x-.62,0,62,.46,cap=90);[tient(p,c,(h.x-.20,s*.125,.09),(1,-s*.05,.02),(0,-s,.05),(-.3,s,.3),8,0) for c,s in(('l',1),('r',-1))];p.regarde(h+V((.25,0,0)));return dict(cam=(-.30,-3.1,1.35),vise=(-.25,0,.34),f=50)
@sc
def tet4():
    bx((.0,.62,.24),(1.7,.72,.30),'#5B8DEF',bis=.09,ro=.95);bx((.0,.92,.56),(1.7,.20,.60),'#5B8DEF',bis=.09,ro=.95);[bx((s*.86,.60,.40),(.20,.74,.42),'#4E7DDC',bis=.08,ro=.95) for s in(-1,1)];v=victime(yeux=1);assis(v,.30,.62,-8,siege=.40,pied=.52,pench=-6);bosse(v,.04);[v.membre('bras',c,v.pos('thigh_'+c)+V((s*.0,-.22,.10)),(s,.3,-.4)) for c,s in(('l',1),('r',-1))];[v.main(c,(-s*.4,-1,-.1),(0,0,-1),14) for c,s in(('l',1),('r',-1))]
    p=Perso('p',bouche='sourire');assis(p,-.40,.62,18,siege=.40,pied=.52,pench=2);[tient(p,c,p.pos('thigh_'+c)+V((s*.0,-.24,.10)),(-s*.4,-1,-.1),(0,0,-1),(s,.3,-.4),14) for c,s in(('l',1),('r',-1))];p.regarde(v.pos('head')+V((0,-.1,.08)),.4);v.regarde((.2,-3,1.1),.4);return I(dict(cam=(.15,-2.8,1.25),vise=(.0,.3,.72),f=48),1.12)
if __name__=='__main__':lance(S,sys.argv[1:])
