from objets import *
import m1,m2
from m1 import voiture,bonnet
from m2 import film_,MU,CP,CK,CH_
S.clear()
def grouper(f,T):
    n=set(bpy.data.objects);f();bpy.context.view_layer.update()
    for o in set(bpy.data.objects)-n:
        if o.parent is None:bouge(o,T)
def pl(p,rot=0,k=1):return M.Translation(p)@M.Rotation(math.radians(rot),4,'Z')@M.Diagonal((k,k,k,1))
def maison(p,rot=0,k=1,volets=0,lum=0):
    def f():
        bx((0,0,1.3),(4.4,3.2,2.6),'#F6E7CB',bis=.03,ro=.9);w,d,h=2.55,1.95,1.5
        o=objet('toit',[(-w,-d,2.5),(w,-d,2.5),(w,d,2.5),(-w,d,2.5),(-w,0,2.5+h),(w,0,2.5+h)],[[0,1,5,4],[2,3,4,5],[0,4,3],[1,2,5],[0,3,2,1]],mat('m#C8553D','#C8553D',.8),0);b=o.modifiers.new('b','BEVEL');b.width=.05;b.segments=3
        bx((1.1,.3,3.7),(.4,.4,1.1),'#D9A07A',bis=.02);bx((0,-1.62,1.0),(.85,.08,2.0),'#2F5FA8',bis=.02);cyl((.30,-1.68,1.0),.04,.04,'#FFC21A',(90,0,0))
        for x in(-1.35,1.35):
            bx((x,-1.61,1.45),(.95,.07,1.0),'#FFFFFF',bis=.01);bx((x,-1.65,1.45),(.82,.05,.87),'#FFE9A8' if lum else '#8FD0F5',bis=0,ro=.2);[bx((x+q,-1.68,1.45),a,'#FFFFFF',bis=0) for q,a in((0,(.05,.04,.87)),(0,(.82,.04,.05)))]
            if volets:bx((x,-1.70,1.45),(.95,.05,1.0),'#3F7FB8',bis=.01);bx((x,-1.73,1.45),(.03,.03,.95),'#2A5A88',bis=0)
    grouper(f,pl(p,rot,k))
def groupe(p,rot=0,k=1):
    def f():
        bx((0,0,.24),(.50,.32,.26),'#23242B',bis=.03,ro=.5);bx((0,0,.40),(.50,.34,.10),'#E8323F',bis=.04,ro=.35);cyl((.10,0,.455),.035,.02,'#23242B');bx((-.12,-.165,.25),(.18,.012,.14),'#C9D3E4',bis=.006);[cyl((x,-.175,.27),.028,.012,'#3E63B8',(90,0,0)) for x in(-.16,-.08)];cyl((.13,-.165,.24),.07,.02,'#59647F',(90,0,0));cyl((.285,.06,.30),.045,.10,'#8A93AC',(0,90,0))
        for y in(-.19,.19):tube('ca',[(x,y,z) for x,z in((-.30,.05),(-.31,.30),(-.29,.52),(0,.53),(.29,.52),(.31,.30),(.30,.05))],.014,mat('m#FFC21A','#FFC21A',.4))
        for x in(-.29,.29):tube('ca',[(x,-.19,.52),(x,0,.525),(x,.19,.52)],.014,mat('m#FFC21A','#FFC21A',.4));tube('ca',[(x,-.19,.05),(x,0,.045),(x,.19,.05)],.014,mat('m#FFC21A','#FFC21A',.4))
        [cyl((x,y,.05),.07,.05,'#23242B',(90,0,0)) for x in(-.26,.26) for y in(-.22,.22)]
    grouper(f,pl(p,rot,k))
def bougie(p,h=.13,k=1):p=V(p);cyl(p+V((0,0,h/2)),.028*k,h,'#FFF6E0',ro=.4);cyl(p+V((0,0,.006)),.06*k,.012,'#C9D3E4',ro=.3);o=boule(p+V((0,0,h+.035)),.018*k,'#FFB52E',(.75,.75,1.7),0,1);o.data.materials[0]=mat('flamme#FFB52E','#FFB52E',.5,0,0,2.4);tube('me',[p+V((0,0,h)),p+V((0,0,h+.008)),p+V((0,0,h+.016))],.002,mat('m#23242B','#23242B'))
def rouleau(p,r=.055,c='#C9D3E4',rot=(0,0,0)):tour([(r*.6,0),(r,0),(r,.045),(r*.6,.045),(r*.6,0)],mat('m'+c,c,.35,0,.4),p,rot);tour([(r*.60,.0),(r*.56,0),(r*.56,.045),(r*.60,.045)],mat('m#C9935A','#C9935A'),p,rot)
def matelas(p,dim=(1.9,.9,.18),c='#EAF0FA'):bx(p,dim,c,bis=.06,ro=.95)
PI=dict(cam=(.25,-3.4,1.45),vise=(.0,.2,.95),f=46)
# ------------------------------------------------ garder la chaleur
def famille(xs=((-.42,'p',{}),(.10,'f',{}),(.55,'e',{})),y=.40,z=.0):
    L=[]
    for x,q,k in xs:
        a=dict(p=dict(),f=dict(sexe='female',haut='#5FCB9A',bas='#59647F',cheveux='#7A431C',peau='#E9B48F',coiffe='queue'),e=dict(age='child',haut='#5AA9E6',bas='#59647F',cheveux='#A5652C',peau='#F2C3A2',taille=.86))[q];a=dict(a,bouche='sourire');a.update(k);p=Perso(q,**a);L.append(p);assis(p,x,y,-x*25,pied=.44*p.taille,pench=16);R=p.arm.matrix_world.to_3x3()
        if z:p.arm.matrix_world=M.Translation((0,0,z))@p.arm.matrix_world;p.maj()
        for c,s in(('l',1),('r',-1)):tient(p,c,p.pos('calf_'+c)+R@V((-s*.04,-.08,.0)),R@V((-s,-.3,-.2)),R@V((0,.7,-.7)),R@V((s,.3,-.3)),20)
        p.regarde((x*.4,-3,1.0),.4)
    return L
@sc
def cha_0():fenetre(.62,1.55,.85,.95,ciel='#BFE6FA');famille();return I(dict(PI,vise=(.05,.2,.80),f=48))
@sc
def cha_1():
    fenetre(-.62,1.45,1.0,1.1);tube('tri',[(-1.35,.92,2.12),(-.62,.92,2.12),(.11,.92,2.12)],.018,mat('bois','#8A5A35'));drap((-.86,.93,1.40),.62,1.45,'#C8553D',5,.03);drap((-.34,.93,1.40),.50,1.45,'#C8553D',4,.03);porte(.95);tube('boud',[(.50,.88,.075),(.95,.86,.075),(1.42,.88,.075)],.075,mat('t#5B8DEF','#5B8DEF',.95));return I(dict(PI,vise=(.12,.2,1.05)),pts=0) if 0 else I(dict(PI,vise=(.12,.2,1.05)))
@sc
def cha_2():
    matelas((0,.35,.09),(1.9,1.1,.18));A=[(-.95,-.15),(.95,-.15)];n=30;k=26;vs=[]
    for j in range(k):
        for i in range(n):
            u=i/(n-1)*2-1;v=j/(k-1);x=-1.02+v*2.04;h=1.22*(1-abs(v*2-1)**1.25);vs.append((x+.0,.35+u*.62,.10+h+.018*math.sin(i*.9+j*.4)))
    o=objet('tcouv',vs,[[j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i] for j in range(k-1) for i in range(n-1)],mat('t#C8553D','#C8553D',.95));m=o.modifiers.new('s','SOLIDIFY');m.thickness=.02;famille(((-.24,'p',{}),(.27,'e',{})),.35,.16);return I(dict(PI,cam=(.2,-3.0,1.15),vise=(0,.2,.62),f=48))
@sc
def cha_3():
    [bx((x,0,z),(w,.9,h),c,bis=b,ro=.95) for x,z,w,h,c,b in((-.0,.012,1.9,.024,'#B2475A',.01),(.10,.045,1.6,.04,'#C9935A',.004),(.20,.16,1.35,.19,'#EAF0FA',.06))];boule((.62,.10,.30),.17,'#FFFFFF',(1.0,1.5,.42),.05,2,.95);return I(dict(cam=(-.55,-2.4,1.15),vise=(.05,0,.16),f=50,pts=dict(t=(-.9,-.4,.03),c=(-.68,-.4,.06),m=(-.45,-.4,.2))),1.0)
@sc
def cha_4():p=Perso('p',haut='#C8553D',bouche='sourire');debout(p,0,0,12,0);bonnet(p,'#3E63B8');n=p.pos('neck_01');o=tour([(.075,-.03),(.105,-.035),(.118,0),(.110,.035),(.080,.04)],mat('t#FFC21A','#FFC21A',.95),n+V((.0,-.030,.030)),(-14,0,0)).scale=(1.0,1.22,1.15);tube('ech',[n+V((.05,-.155,.03)),n+V((.06,-.18,-.10)),n+V((.065,-.185,-.28))],[.03,.035,.030],mat('t#FFC21A','#FFC21A',.95));p.regarde((.5,-3,1.5),.3);return I(dict(BU,vise=(.22,0,1.42),f=52))
@sc
def cha_5():
    n=set(bpy.data.objects);bouteille((0,0,0),.33,.92,'#E8323F');tour([(0,-.012),(.045,-.008),(.058,.03),(.060,.12),(.057,.20),(.061,.205),(.061,.235),(.053,.235)],mat('t#7FA6F0','#7FA6F0',.95),(0,0,0));[tour([(.0605+.001,z),(.0605+.001,z+.018)],mat('t#FFFFFF','#FFFFFF',.95)) for z in(.05,.09,.13)];return P(dict(CP),mur=MU)
@sc
def cha_6():
    bx((.35,1.03,1.45),(.42,.03,.24),'#FFFFFF',bis=.01);[bx((.35,1.0,1.37+i*.042),(.34,.02,.016),'#8A93AC',(30,0,0),.003) for i in range(5)];poele((-.55,.70,0));return I(dict(PI,vise=(.0,.2,.85),f=52,pts=dict(a=(.35,1.0,1.45))))
def poele(p):
    p=V(p);bx(p+V((0,0,.32)),(.44,.34,.52),'#3A3D48',bis=.03,ro=.5);bx(p+V((0,-.175,.36)),(.32,.012,.28),'#FF8A2E',bis=.01);bpy.context.object;bpy.data.materials['m#FF8A2E'].node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value=col('#FF7A1A');bpy.data.materials['m#FF8A2E'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=1.2;[bx(p+V((-.12+i*.06,-.19,.36)),(.010,.010,.28),'#C9D3E4',bis=.002) for i in range(5)];[bx(p+V((x,0,.03)),(.05,.30,.06),'#23242B',bis=.01) for x in(-.17,.17)]
# ------------------------------------------------ monoxyde
EX=dict(cam=(.3,-5.2,1.7),vise=(.1,.6,.85),f=44)
@sc
def co0():maison((-1.6,4.4,0),12,1);groupe((.95,-.55,0),-12,1.35);return N(dict(EX),(),c='#6DB070')
@sc
def co1():
    n=V((0,.45,0));tour([(0,.50),(.12,.505),(.24,.60),(.28,.70),(.265,.70),(.22,.61),(0,.52)],mat('fonte','#2B2E3A',.4,0,.4),n);[tube('pi',[n+V((math.cos(a)*.12,math.sin(a)*.12,.54)),n+V((math.cos(a)*.20,math.sin(a)*.20,.27)),n+V((math.cos(a)*.28,math.sin(a)*.28,0))],.012,mat('m#59647F','#59647F')) for a in(.5,2.6,4.7)];R=random.Random(1)
    for i in range(40):a,q=R.uniform(0,6.3),R.uniform(0,.23);e=R.random()<.6;o=boule(n+V((math.cos(a)*q,math.sin(a)*q,.665)),.032,'#FF6A12' if e else '#3A3D48',(1,1,.8),.2,i,.9);
    bpy.data.materials['b#FF6A12'].node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value=col('#FF5A10');bpy.data.materials['b#FF6A12'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=1.3
    bx((-1.05,.65,.24),(.9,.6,.30),'#5B8DEF',bis=.08,ro=.95);bx((-1.05,.88,.52),(.9,.18,.55),'#5B8DEF',bis=.08,ro=.95);fenetre(.95,1.45,.8,.9);return I(dict(PI,vise=(-.05,.2,.80),cam=(.2,-3.1,1.35)))
@sc
def co2():poele((-.15,.55,0));fenetre(.80,1.45,.8,.95,ouvert=1);return I(dict(PI,cam=(.2,-3.0,1.3),vise=(.10,.2,.88)))
def mal(p,c='r',y=0):
    s=1 if c=='l' else -1;h=p.pos('head');R=p.arm.matrix_world.to_3x3();tient(p,c,h+R@V((s*.10,-.10,.03)),R@V((-s*.45,.1,1)),R@V((-s*.4,1,.0)),R@V((s*.7,-.4,-1)),20,20)
@sc
def co3():
    fenetre(.55,1.55,.95,1.0,ouvert=1);p=Perso('p',sourcils=-1,yeux=.5);debout(p,-.55,.10,10,16);mal(p);q=Perso('f',sexe='female',haut='#5FCB9A',bas='#59647F',cheveux='#7A431C',peau='#E9B48F',coiffe='queue',sourcils=-1,yeux=.5);debout(q,.10,.18,-12,18);mal(q,'l');return I(dict(cam=(.25,-3.0,1.45),vise=(.05,.2,1.15),f=48))
@sc
def co4():maison((1.9,5.2,0),-14,1);p=sauveur();debout(p,-.42,-.3,8,2);appelle(p);p.regarde((-.2,-4,1.4),.4);return N(dict(cam=(.2,-3.9,1.55),vise=(.15,0,1.0),f=48),((-2.2,4.5,1.,'f'),),c='#6DB070')
# ------------------------------------------------ coupe de maison
@sc
def coupe():
    c='#F6E7CB';[bx((0,.0,z),(3.3,1.2,.07),'#C9935A',bis=0) for z in(0,1.05,2.10)];[bx((x,-.004,1.05),(.075,1.2,2.03),c,bis=0) for x in(-1.655,1.655)];[bx((x,.0,z),(.05,1.2,1.0),c,bis=0) for x in(-.52,.52) for z in(.53,1.58)];bx((0,.62,1.05),(3.3,.05,2.1),'#E3EDF8',bis=0)
    o=objet('toit',[(-1.85,-.7,2.12),(1.85,-.7,2.12),(1.85,.7,2.12),(-1.85,.7,2.12),(0,-.7,2.95),(0,.7,2.95)],[[0,1,4],[2,3,5],[0,4,5,3],[1,2,5,4],[0,3,2,1]],mat('m#C8553D','#C8553D',.8),0)
    for x,z in((-1.05,.55),(1.05,.55),(-1.05,1.62),(1.05,1.62)):bx((x,.585,z),(.42,.02,.46),'#FFFFFF',bis=.005);bx((x,.570,z),(.35,.02,.39),'#8FD0F5',bis=0,ro=.2);bx((x,.555,z),(.02,.02,.39),'#FFFFFF',bis=0);bx((x,.555,z),(.35,.02,.02),'#FFFFFF',bis=0)
    bx((1.05,.25,.20),(.70,.35,.22),'#5B8DEF',bis=.05);bx((1.05,.40,.36),(.70,.12,.30),'#5B8DEF',bis=.05);bx((-1.10,.25,.24),(.55,.40,.40),'#8A5A35',bis=.02);bx((-1.05,.20,1.20),(.85,.55,.20),'#EAF0FA',bis=.05);bx((1.05,.20,1.20),(.85,.55,.20),'#EAF0FA',bis=.05);[bx((x,.18,.09+.10*i+0),(.28,.40,.10),'#B9793F',bis=.004) for i,x in enumerate((-.34,-.12,.10))]
    q={f'{a}{b}':V((x,-.6,z)) for a,z in(('b',.53),('h',1.58)) for b,x in(('g',-1.05),('c',0),('d',1.05))};return N(dict(cam=(0,-6.4,1.75),vise=(0,0,1.38),f=54,pts=q),(),c='#6DB070')
# ------------------------------------------------ confinement
@sc
def cal1():sac((-.42,-.02,.10)) if 0 else sacdos((-.40,.10,0));radio((.05,-.02,0),-8,1.15);[bouteille((.38+i*.105,.05,0),.33,.93) for i in range(3)];return I(dict(cam=(.1,-1.9,.75),vise=(.08,0,.22),f=50),.9)
def sacdos(p,k=1,c='#2F7F6B'):
    p=V(p);bx(p+V((0,0,.23*k)),(.34*k,.22*k,.46*k),c,bis=.07*k,ro=.8);bx(p+V((0,-.125*k,.15*k)),(.24*k,.08*k,.20*k),ombre(c,.82),bis=.035*k,ro=.8);bx(p+V((0,-.03*k,.43*k)),(.35*k,.25*k,.09*k),ombre(c,.82),bis=.04*k,ro=.8);tube('ans',[p+V(x)*k for x in((-.05,.05,.46),(-.04,.05,.52),(.04,.05,.52),(.05,.05,.46))],.010*k,mat('m#23242B','#23242B'));[bx(p+V((x*k,-.158*k,.34*k)),(.022*k,.01*k,.16*k),'#FFC21A',bis=.002) for x in(-.08,.08)]
@sc
def cal2():
    bx((.10,1.02,1.45),(.17,.03,.24),'#FFFFFF',bis=.015,ro=.3);bx((.10,1.0,1.42),(.08,.03,.11),'#DCE5F5',(14,0,0),.01,.3);cyl((.10,1.0,1.53),.012,.01,'#E8323F',(90,0,0));bx((-.75,1.02,1.90),(.62,.05,.34),'#FFFFFF',bis=.03);[bx((-.75,.99,1.80+i*.05),(.52,.02,.018),'#8A93AC',(30,0,0),.003) for i in range(5)];p=Perso('p');debout(p,.55,.50,150,2);tient(p,'l',(.22,.86,1.36),(-.55,.75,.15),(-.3,.9,-.2),(.8,.2,-1),30,0,);p.regarde((.1,1,1.45),.4);return I(dict(cam=(.1,-2.1,1.55),vise=(.02,.4,1.42),f=50,pts=dict(v=(-.75,1,1.9))))
def ruban_f(x,z,w,h,y=.985,c='#C9D3E4'):[bx((a,y-i*.0015,b),d,c,bis=0,ro=.3) for i,(a,b,d) in enumerate(((x,z+h/2+.03,(w+.2,.006,.07)),(x,z-h/2-.03,(w+.2,.006,.07)),(x-w/2-.03,z,(.07,.006,h+.2)),(x+w/2+.03,z,(.07,.006,h+.2))))]
@sc
def cal3():
    fenetre(-.25,1.45,.95,1.05);ruban_f(-.25,1.45,.95,1.05);p=Perso('p');debout(p,.55,.45,155,2);tient(p,'l',(.32,.84,1.62),(-.35,.6,.7),(-.3,1,0),(.8,-.2,-.8),30,10);rouleau((.27,.90,1.66),.05,'#C9D3E4',(0,90,20));p.membre('bras','r',(.62,.86,1.20),(1,.0,-.6));p.main('r',(-.2,.8,.5),(0,1,0),10);p.regarde((.0,1,1.6),.4);return I(dict(cam=(.0,-2.4,1.5),vise=(.05,.4,1.38),f=48))
@sc
def cal4():porte(0);boule((0,.90,.06),.09,'#7FA6F0',(4.6,.95,.75),.10,3,.6);bassine((.75,.55,0),.20,'#3FA9F5',.6);p=Perso('p');genoux(p,-.72,.42,46,.48,cap=130);tient(p,'r',(-.36,.72,.17),(.5,.7,-.3),(0,0,-1),(-.3,-.6,-.5),14) ;p.membre('bras','l',(-.62,.86,.22),(-.5,.6,.2));p.regarde((-.1,.9,.05),.4);return I(dict(cam=(.25,-2.8,1.25),vise=(.0,.3,.62),f=48))
@sc
def cal5():bougie((-.14,.02,0),.16,1.2);bx((.14,.0,.02),(.12,.07,.03),'#E8323F',(0,0,20),.005);[tube('al',[(.02+i*.02,-.10-i*.012,.005),(.06+i*.02,-.09-i*.012,.005),(.10+i*.02,-.08-i*.012,.005)],.0025,mat('m#E3BE8C','#E3BE8C')) for i in range(3)];return P(dict(CP,vise=(0,0,.10),cam=(.05,-1.0,.5)),mur=MU)
@sc
def cal6():p=derriere(-.18,.62,10,6);radio((.20,.05,0),-10,1.2);tient(p,'l',(.17,.17,.27),(.1,-.8,-.5),(0,-.3,-1),(1,.3,-.3),24);p.membre('bras','r',(-.30,.22,.06),(-1,.3,0));p.main('r',(.4,-.9,0),(0,0,-1),12);p.regarde((.25,-.0,.2),.4);return P(dict(CK,cam=(.2,-1.95,.8),vise=(.05,.1,.37)),y=1.3,mur=MU)
@sc
def pie3():
    lampe((-.36,.05,0));[bouteille((-.18+i*.09,.10,0),.31,.93) for i in range(2)];seau((.16,.08,0),.80);rouleau((.38,.02,0),.07);return P(dict(CP,vise=(0,0,.13),cam=(.1,-1.25,.6)),mur=MU)
@sc
def pie4():
    bx((-.05,0,.003),(.30,.40,.004),'#FFFFFF',(0,0,8),.001);tube('sty',[(.06,-.05,.006),(.13,-.02,.05),(.22,.03,.115)],[.0015,.006,.006],mat('m#2F5FD0','#2F5FD0',.4));p=derriere(.12,.60,-4,26);tient(p,'l',(.21,.07,.075),(-.65,-.7,-.2),(-.4,.1,-.9),(1,.3,.1),46,34);p.membre('bras','r',(-.16,.20,.03),(-1,.4,.1));p.main('r',(.2,-1,0),(0,0,-1),6);p.regarde((.0,0,0),.4);return P(dict(CK,cam=(.1,-1.5,.95),vise=(.02,.1,.26)),y=1.3,mur=MU)
# ------------------------------------------------ rafraîchir
@sc
def raf0():maison((-.3,1.6,0),0,.82,volets=1);return N(dict(cam=(.3,-5.0,1.7),vise=(.0,.6,1.25),f=44),((2.7,2.2,1.,'f'),))
@sc
def raf1():fenetre(-.55,1.45,.75,1.0,ouvert=1,ciel='#1C3677');fenetre(1.0,1.45,.75,1.0,ouvert=1,ciel='#1C3677');return I(dict(PI,vise=(.2,.2,1.30),cam=(.2,-3.0,1.4)),mur='#7F97C6')
@sc
def raf2():fenetre(0,1.45,1.05,1.15);tube('tri',[(-.95,.82,2.14),(0,.82,2.14),(.95,.82,2.14)],.014,mat('bois','#8A5A35'));drap((0,.80,1.42),1.25,1.40,'#EAF6FF',6,.03);[boule((x,.76,z),.013,'#6CC4FF',(1,1,1.5),0,1,.1) for x,z in((-.45,.66),(-.15,.58),(.18,.64),(.42,.55),(.05,.45))];bassine((0,.70,0),.30,'#3FA9F5',.3);return I(dict(PI,vise=(0,.2,1.10)))
@sc
def raf3():
    p=victime(yeux=1,manches=0,bouche='sourire');debout(p,-.10,0,10,4);h=p.pos('neck_01');tient(p,'r',h+V((-.10,-.14,.0)),(.75,.4,.35),(.3,1,0),(-.8,-.3,-1),30,16);boule(h+V((-.01,-.105,.03)),.048,'#6CC4FF',(1.2,.7,1),.2,3,.9);p.membre('bras','l',(.30,-.32,1.12),(1,.2,-.8));p.main('l',(.4,-1,0),(-.4,0,-1),10);e,w=p.pos('lowerarm_l'),p.pos('hand_l');R=random.Random(2);vs,ns,fs=monde(p.peau);L=[(a,n) for a,n in zip(vs,ns) if ((a-e).dot((w-e).normalized())>.02) and (a-w).length<.3 and n.y<.2 and a.x>.15];[boule(a,R.uniform(.004,.008),'#BFE9FF',(1,1,1),0,1,.05) for a,n in R.sample(L,min(30,len(L)))]
    q=V((.72,.10,1.30));cyl(q,.20,.07,'#C9D3E4',(90,0,-30));tour([(.17,0),(.21,0),(.21,.09),(.17,.09)],mat('m#5B8DEF','#5B8DEF',.4),q+V((-.02,-.045,0)),(90,0,-30));[bx(q+V((-.03,-.05,0))+M.Rotation(math.radians(-30),3,'Z')@V((math.cos(a)*.09,0,math.sin(a)*.09)),(.15,.012,.06),'#FFFFFF',(18,-math.degrees(a),-30),.005) for a in(0,1.57,3.14,4.71)];tube('pv',[q-V((0,0,.2)),q-V((0,0,.6)),q-V((0,0,1.3))],.018,mat('m#5B8DEF','#5B8DEF',.4));return I(dict(cam=(.3,-2.7,1.45),vise=(.22,0,1.24),f=50))
# ------------------------------------------------ extincteur
def extinct(p,rot=(0,0,0),goup=1,k=1):
    T=M.Translation(p)@M.Rotation(math.radians(rot[2]),4,'Z')@M.Rotation(math.radians(rot[0]),4,'X')@M.Rotation(math.radians(rot[1]),4,'Y')@M.Diagonal((k,k,k,1))
    def f():
        tour([(0,0),(.07,0),(.075,.01),(.075,.34),(.055,.39),(.025,.41),(.025,.43),(0,.43)],mat('m#E8323F','#E8323F',.3,0,.5));tour([(.0755,.12),(.0765,.125),(.0765,.26),(.0755,.265)],mat('m#FFFFFF','#FFFFFF',.5));cyl((0,0,.445),.022,.035,'#23242B');bx((.05,0,.475),(.15,.025,.014),'#23242B',(0,-8,0),.004);bx((.05,0,.445),(.13,.025,.012),'#59647F',(0,6,0),.004);tube('tu',[(-.02,0,.445),(-.10,0,.43),(-.115,0,.30),(-.10,0,.16)],.010,mat('m#23242B','#23242B'));tour([(.010,0),(.022,-.07),(.016,-.07)],mat('m#23242B','#23242B'),(-.10,0,.16))
        if goup:tour([(.016,-.002),(.019,0),(.016,.002),(.013,0),(.016,-.002)],mat('m#FFC21A','#FFC21A',.3,0,.6),(.0,-.040,.455),(0,90,0));tube('gp',[(0,-.025,.462),(0,0,.462),(0,.02,.462)],.003,mat('m#FFC21A','#FFC21A',.3))
    grouper(f,T);return T
@sc
def ext1():
    extinct((-.05,.0,0),goup=1,k=1.0);p=derriere(-.02,.60,0,16);tient(p,'r',(-.02,-.02,.52) if 0 else (-.13,.02,.50),(.75,-.5,-.35),(.2,.1,-1),(-1,.4,-.1),40,40);tient(p,'l',(.16,.08,.49),(-.8,-.5,-.1),(0,0,-1),(1,.4,-.1),40,24);p.regarde((0,0,.45),.4);return P(dict(CK,cam=(.15,-1.55,.72),vise=(.05,.1,.40),pts=dict(g=(-.05,-.05,.455))),y=1.3,mur=MU)
def flammes(p,k=1):
    p=V(p)
    for x,y,s in((-.16,0,.75),(0,.04,1.15),(.16,0,.85),(.07,-.09,.6)):
        for r_,h,c,e,dy in((.12,.55,'#FF6A12',1.6,.02),(.08,.38,'#FFB52E',2.2,-.05),(.045,.22,'#FFF0A0',2.6,-.09)):
            bm=bmesh.new();bmesh.ops.create_uvsphere(bm,u_segments=32,v_segments=24,radius=1)
            for q in bm.verts:
                t=(q.co.z+1)/2;l=math.hypot(q.co.x,q.co.y) or 1;R_=1.75*max(t,0)**.5*max(0,1-t)**.85*r_ if 0<t<1 else 0;w=math.sin(t*5+x*9)*.25*t*r_;q.co=V((q.co.x/l*R_+w,q.co.y/l*R_,t*h))
            me=bpy.data.meshes.new('fl');bm.to_mesh(me);bm.free();me.shade_smooth();o=bpy.data.objects.new('fl',me);bpy.context.collection.objects.link(o);o.location=p+V((x,y+dy*s,0))*k;o.scale=(s*k,)*3;me.materials.append(mat('flamme'+c,c,.5,0,0,e))
def tireur(x=-.75,y=.15):
    p=Perso('p');debout(p,x,y,86,8,avance=.12);extinct((x+.16,y+.12,.62),(0,0,180),0);tient(p,'l',(x+.17,y+.10,1.14),(.7,-.6,-.1),(0,0,-1),(-.4,.7,-1),44,24);return p
@sc
def ext2():porte(-1.35,1.04);p=tireur(-.35,.10);tient(p,'r',(.10,-.08,.95),(1,.1,-.3),(.1,.6,-.7),(-.3,-.8,-.7),44,24);flammes((1.15,.35,0),1.0);boule((1.15,.40,.08),.22,'#3A3D48',(1.3,.8,.5),.3,3,.95);p.regarde((1.2,.3,.4),.4);return I(dict(cam=(.05,-3.7,1.45),vise=(-.12,.2,.92),f=44))
@sc
def ext3():
    p=tireur(-.62,.10);flammes((.95,.30,0),1.0);boule((.95,.35,.08),.22,'#3A3D48',(1.3,.8,.5),.3,3,.95)
    def pose(k):
        def f():
            [bpy.data.objects.remove(o) for o in [o for o in bpy.data.objects if o.name.startswith('spr')]];q=V((-.06,-.10,.90));tient(p,'r',q+V((-.08,.0,.0)),(1,.1,-.35),(.1,.6,-.7),(-.3,-.8,-.7),46,24);cib=V((.70+.0,.10+k*.26,.08+abs(k)*.0));R=random.Random(int(k*10)+20)
            tube('spr',[q+V((.02,0,.0)),q+V((.07,.0,-.02)),q+V((.12,.0,-.05))],[.012,.016,.024],mat('m#23242B','#23242B'))
            for i in range(90):t=R.random()**.7;c=q.lerp(cib,t);s=.015+.075*t;boule(c+V((R.gauss(0,s*.7),R.gauss(0,s*.7),R.gauss(0,s*.5))),.018+.045*t,'#F4F8FF',(1,1,1),.15,i%5,.95).name='spr%d'%i
        return f
    p.regarde((.9,.3,.2),.4);return I(dict(cam=(.25,-3.3,1.45),vise=(.12,.2,.80),f=48,images=[pose(k) for k in(0,-1,1)]))
@sc
def ext4():
    z=rechaud((0,.02,0),0);casserole((0,.02,z),.12,.10);[tube('fl',[(x,y,z+.08),(x*1.2,y,z+.14),(x*.9,y,z+h)],[.03,.028,.002],mat('flamme'+c,c,.5,0,0,e)) for x,y,h,c,e in((-.05,.02,.24,'#FF6A12',1.6),(.05,.03,.27,'#FF6A12',1.6),(.0,-.02,.20,'#FFB52E',2.2))];p=derriere(.20,.66,0,16);c=V((.10,.03,z+.33));tour([(.128,0),(.128,.006),(.07,.022),(0,.028)],mat('inox#C9D3E4','#C9D3E4',.22,0,.8),c,(0,24,0));boule(c+V((.02,0,.045)),.018,'#23242B',(1,1,.9),0);tient(p,'l',c+V((.11,.07,.075)),(-.8,-.5,-.2),(-.2,0,-1),(1,.3,-.2),46,30);p.regarde((0,0,.3),.4);return P(dict(CK,cam=(.15,-1.65,.80),vise=(.06,.1,.38)),y=1.3,mur=MU)
@sc
def ext5():
    porte(.95);p=Perso('p',sourcils=-1);genoux(p,-.25,.20,78,.42,cap=88);tient(p,'l',(.32,.36,.06),(1,-.1,0),(0,0,-1),(-.3,1,.2),6);h=p.pos('head');tient(p,'r',h+V((.10,-.10,-.02)),(.2,.6,.6),(-1,.3,.2),(-.2,-1,-.6),40,20);p.regarde((1.2,.3,.5),.5);R=random.Random(9);[boule((R.uniform(-1.9,1.9),R.uniform(-.1,.9),1.95+R.uniform(-.28,.35)),R.uniform(.22,.42),('#59647F','#6B7690','#4A546B')[i%3],(1.2,.8,.7),.12,i,.98) for i in range(30)];return I(dict(cam=(.25,-3.3,1.15),vise=(.10,.2,.92),f=46),mur='#A9B9D6')
@sc
def ext6():
    v=victime(yeux=0);im=[]
    def pose(r):
        def f():
            v.raz();v.place(0,0,.17,cap=90,couche=90,roul=r);R=v.arm.matrix_world.to_3x3();av,ga,ha=R@V((0,-1,0)),R@V((1,0,0)),R@V((0,0,1));n=v.pos('spine_03')
            for c,s in(('l',1),('r',-1)):tient(v,c,n+av*.16-ga*s*.05+ha*.07,(-ga*s*.6+ha),(-av),(ga*s+av*.2-ha),20);h=v.pos('thigh_'+c);v.membre('jambe',c,h-ha*.80+ga*s*.02,av)
        return f
    return dict(cam=(-.5,-3.1,1.25),vise=(0,0,.22),f=52,images=[pose(r) for r in(0,-90,-180,-270)])
# ------------------------------------------------ inondation
SB='#D9BE8C'
def sable(x,y,z,r=0,i=1,c=SB):boule((x,y,z),.13,c,(1.45,.9,.52),.05,i,.95).rotation_euler=(0,0,math.radians(r))
def seuil(c=SB):
    porte(0,w=.95)
    for z in range(3):[sable(-.78+j*.36+(z%2)*.18,.74,.065+z*.115,0,j+z*7,c) for j in range(5-(z%2))]
@sc
def ino1():drap((0,.90,.45),1.75,.95,'#3FA9F5',3,.008,ro=.4);seuil();return I(dict(PI,cam=(.3,-2.8,1.35),vise=(.0,.2,.80),f=46),mur='#F6E7CB',sol='#8C95A8',plinthe='#E3D3B4')
@sc
def ino2():
    [boule((x,y,.20),.19,'#2E3442',(1,.95,1.0),.12,i,.35) for i,(x,y) in enumerate(((-.42,.1),(-.02,.16)))];[tube('noe',[(x,y,.36),(x,y,.43),(x+.02,y,.50)],[.04,.022,.05],mat('b#2E3442','#2E3442',.35)) for x,y in((-.42,.1),(-.02,.16))];boule((.62,.15,.02),.30,'#8A5A35',(1.2,1,.7),.15,4,.98);tube('pe',[(.55,-.05,.10),(.72,-.05,.55),(.88,-.05,1.0)],.016,mat('bois','#A9693A'));bx((.51,-.05,.0),(.04,.20,.26),'#8A93AC',(0,20,0),.02,.3);return I(dict(cam=(.2,-2.3,.95),vise=(.08,0,.33),f=48),mur='#F6E7CB',sol='#8C95A8',plinthe='#E3D3B4')
def toilettes(p,rot=0,ouvert=1):
    def f():
        b=mat('ceram','#F8FAFF',.18,0,.5);tour([(0,0),(.12,0),(.11,.10),(.14,.24),(.20,.36),(.20,.40),(.165,.40),(.10,.26),(0,.22)],b,(0,-.10,0)).scale=(1,1.25,1);bx((0,.24,.56),(.40,.18,.40),'#F8FAFF',bis=.03,ro=.18);cyl((0,.24,.77),.03,.02,'#C9D3E4');cyl((0,-.10,.30),.13,.004,'#8FD6FF',m=eau(.8,'#8FD6FF'),bis=0);tour([(.15,.40),(.205,.40),(.205,.42),(.15,.42),(.15,.40)],mat('m#FFFFFF','#FFFFFF',.3),(0,-.10,0)).scale=(1,1.25,1)
        if ouvert:o=cyl((0,.125,.62),.205,.025,'#FFFFFF',(82,0,0),.3)
    grouper(f,pl(p,rot))
@sc
def ino3():toilettes((-.25,.45,0),18);boule((-.23,.33,.42),.16,'#2E3442',(1,1.15,.75),.12,3,.35);tube('noe',[(-.23,.33,.52),(-.23,.33,.58),(-.21,.33,.64)],[.035,.02,.045],mat('b#2E3442','#2E3442',.35));cyl((.62,.20,.004),.11,.008,'#8A93AC',ro=.3);[bx((.62,.20-.06+i*.03,.010),(.14,.010,.004),'#23242B',bis=0) for i in range(5)];boule((.62,.20,.09),.13,SB,(1.3,1,.6),.05,3,.95);return I(dict(cam=(.25,-2.2,1.15),vise=(.10,.2,.38),f=48))
@sc
def ino4():
    for i in range(9):bx((-.1+i*.26,.65,.09+i*.18),(.30,.85,.18+0),'#C98A4B',bis=.008);bx((-.1+i*.26,.65,(.0+i*.18)/2),(.26,.83,max(.01,i*.18)),'#E3EDF8',bis=0)
    p=Perso('p');debout(p,.05,.50,82,6);p.arm.matrix_world=M.Translation((0,0,.20))@p.arm.matrix_world;p.maj();a=p.pos('foot_l');p.membre('jambe','l',(.42,.58,.18*3+.085),(1,.1,.4));p.membre('jambe','r',(.0,.42,.18+.085),(1,-.1,.2));q=V((.45,.50,1.28));carton(q-V((0,0,.14)),(.36,.36,.28),0);bx(q+V((0,0,.14)),(.36,.36,.01),'#D9A870');[tient(p,c,q+V((-.16,s*.20,-.10)),(1,-s*.15,.05),(0,-s*.8,.6),(-.4,s*.5,-1),14) for c,s in(('l',1),('r',-1))];p.regarde((1.5,.4,1.7),.3);return I(dict(cam=(.25,-3.3,1.45),vise=(.30,.3,1.05),f=46))
# ------------------------------------------------ bâche
def deux_arbres():
    for x in(-1.35,1.35):tube('tro',[(x,.35,-.05),(x+.02,.35,1.2),(x-.02,.35,3.0)],[.13,.10,.08],mat('tronc','#7A4A2B',.9,0,.05));[boule((x+a,.35+b,3.0+c),.55,'#3F9A53',gr=i+x) for i,(a,b,c) in enumerate(((0,0,.1),(.45,0,-.1),(-.45,.1,0)))]
def corde(z=1.05):
    m=mat('m#F47B20','#F47B20',.8);tube('cor',[(-1.35,.35,z),(0,.35,z-.02),(1.35,.35,z)],.012,m);[tour([(.125,0),(.14,.012),(.125,.024),(.11,.012),(.125,0)],m,(x,.35,z-.012+i*.02)) for x in(-1.35,1.35) for i in range(3)]
def toile(z=1.05,avant=.95,arr=1.15,zb=.12,ouverte=0):
    n=24;k=13;vs=[]
    for j in range(2*k):
        t=(j-k+.5)/(k-.5)
        for i in range(n):
            u=i/(n-1)*2-1;y=.35+(t*arr if t>0 else t*avant);h=z+.015-abs(t)*(z-zb);h-=.05*math.sin(abs(t)*math.pi)*(1-u*u);vs.append((u*(1.0),y,h))
    o=objet('toile',vs,[[j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i] for j in range(2*k-1) for i in range(n-1)],mat('t#3FA9F5','#3FA9F5',.5));m=o.modifiers.new('s','SOLIDIFY');m.thickness=.008
    for x in(-1,1):
        for y in(.35-avant,.35+arr):s=-1 if y<.35 else 1;tube('ten',[(x,y,zb),(x*1.04,y+s*.09,zb*.5),(x*1.08,y+s*.18,.02)],.006,mat('m#F47B20','#F47B20',.8));tube('piq',[(x*1.08,y+s*.18,-.05),(x*1.085,y+s*.20,.04),(x*1.09,y+s*.22,.13)],.013,mat('bois','#A9693A'))
BA=dict(cam=(.75,-4.2,1.75),vise=(.05,.2,.80),f=42)
@sc
def bac0():
    q=V((1.0,.9,0));tube('mort',[q,q+V((.03,0,1.2)),q+V((-.05,0,2.6))],[.14,.10,.05],mat('mort','#8A8580',.95));[tube('br',[q+V((0,0,z)),q+V((s*.4,-.1,z+.2)),q+V((s*.85,-.2,z+.18))],[.05,.035,.012],mat('mort','#8A8580',.95)) for z,s in((1.5,-1),(1.9,1),(2.2,-1))];p=rando();debout(p,-.95,0,40,2);tient(p,'l',(-.50,-.42,1.02),(.6,-.6,-.4),(0,-.3,-1),(.4,.4,-1),8);p.regarde((-.0,-.6,.1),.4);return N(dict(cam=(.2,-4.4,1.7),vise=(.0,.2,1.0),f=42),((-2.6,3.6,1.1,'f'),))
@sc
def bac1():deux_arbres();corde();p=rando();debout(p,.90,-.05,160,4);[tient(p,c,(1.18+s*-.0,.22 if s>0 else .20,1.08+(.05 if s>0 else -.02)),(.4,.8,0),(-s*.0,.2,-1),(-s,-.2,-1),40,20) for c,s in(('l',1),('r',-1))];p.regarde((1.3,.35,1.0),.4);return N(dict(BA),())
@sc
def bac2():deux_arbres();corde();toile();return N(dict(BA),())
@sc
def bac3():deux_arbres();corde();toile(arr=1.25,zb=.05,avant=.80);return N(dict(BA,cam=(3.1,-3.3,1.7),vise=(.05,.35,.72)),())
@sc
def bac4():deux_arbres();corde();toile();feuilles((.1,.35,0),(1.05,.62,.20),2200,t=.06);return N(dict(BA,cam=(2.7,-2.7,1.15),vise=(.05,.35,.50)),())
if __name__=='__main__':lance(S,sys.argv[1:])
