from objets import *
import m1,m2,m3
from m1 import voiture
from m2 import film_,MU,CP,CK,CH_
from m3 import maison,groupe,sacdos,porte,toilettes,rouleau,grouper,pl,PI,famille,matelas
S.clear()
def tableau(p,gen=1,petits=(1,)*8,k=1):
    """Tableau électrique ; gen et petits : 1 levé, 0 baissé. Renvoie le levier général."""
    p=V(p);bx(p,(.52*k,.09*k,.62*k),'#F4F6FB',bis=.02*k,ro=.35);bx(p+V((0,-.048*k,0)),(.44*k,.01*k,.54*k),'#DCE5F5',bis=.008*k);r=[]
    bx(p+V((0,-.058*k,.15*k)),(.17*k,.03*k,.17*k),'#3A3D48',bis=.008*k);g=bx((0,0,0),(.05*k,.05*k,.07*k),'#E8323F',bis=.008*k,ro=.35);r.append(g)
    def lev(a):
        def f():g.matrix_world=M.Translation(p+V((0,-.09*k,(.15+(.026 if a else -.026))*k)))@M.Rotation(math.radians(24 if a else -24),4,'X')
        return f
    lev(gen)()
    for i,a in enumerate(petits):
        x=(-.175+(i%8)*.05)*k;q=p+V((x,-.056*k,-.10*k));bx(q,(.044*k,.025*k,.13*k),'#FFFFFF',bis=.004*k,ro=.35);bx(q+V((0,-.020*k,(.014 if a else -.014)*k)),(.020*k,.022*k,.035*k),'#2F5FD0',(18 if a else -18,0,0),.004*k,.35)
    return lev
@sc
def ele0():tableau((-.25,1.02,1.50));p=Perso('p');debout(p,.48,.40,150,2);tient(p,'l',(.13,.78,1.40),(-.6,.65,.2),(0,-.2,-1),(.8,.2,-1),4,0,);p.regarde((-.2,1,1.5),.4);return I(dict(cam=(.0,-2.3,1.5),vise=(.02,.4,1.36),f=50))
@sc
def ele1():p=derriere(0,.60,0,14);[tient(p,c,(s*.075,.10,.18),(-s*.75,-.65,.1),(0,-.35*s,-s),(s,.4,-.3),12) for c,s in(('l',1),('r',-1))];boule((0,-.0,.185),.10,'#FFFFFF',(1.3,.9,.45),.16,4,.95);p.regarde((0,0,.2),.4);return P(dict(CK,cam=(.15,-1.7,.75),vise=(.02,.1,.34)),y=1.3,mur=MU)
@sc
def ele2():lev=tableau((0,1.02,1.5),1);r=I(dict(cam=(.12,-.35,1.62),vise=(.10,1.0,1.50),f=52,pts=dict(l=(0,.93,1.65))));r['images']=[lev(1),lev(0)];return r
@sc
def ele3():tableau((0,1.02,1.5),1,(1,1,1,0,0,0,0,0));return I(dict(cam=(.12,-.35,1.62),vise=(.10,1.0,1.50),f=52,pts=dict(l=(0,.93,1.65),a=(-.175,.9,1.4),b=(.175,.9,1.4))))
# ------------------------------------------------ gaz
def compteur_g(p):p=V(p);bx(p,(.34,.20,.36),'#FFC21A',bis=.03,ro=.4);bx(p+V((0,-.105,.05)),(.20,.012,.07),'#FFFFFF',bis=.003);[bx(p+V((-.066+i*.033,-.113,.05)),(.026,.006,.05),'#23242B' if i<4 else '#E8323F',bis=.002) for i in range(5)]
@sc
def gaz0():
    compteur_g((-.40,.86,1.20));coude([(-1.9,.86,.62),(-.50,.86,.62),(-.50,.86,1.05)],'#FFC21A',.018);coude([(-.30,.86,1.05),(-.30,.86,.62),(1.9,.86,.62)],'#FFC21A',.018);vanne((.0,.86,.62),0,'x','#E8323F');p=Perso('p');genoux(p,.55,.25,8,.50,cap=205);tient(p,'l',(.16,.62,.62),(-.7,.6,.0),(0,.2,-1),(.6,-.2,-.8),20,);p.regarde((.0,.86,.62),.4);return I(dict(cam=(.05,-2.4,1.2),vise=(.02,.3,.88),f=50),.95)
@sc
def gaz1():
    tuyau([(-1.2,.9,1.0),(0,.9,1.0),(1.2,.9,1.0)],'#FFC21A',.030);[cyl((s*.075,.9,1.0),.040,.05,'#E3B04B',(0,90,0),.3) for s in(-1,1)];bx((0,.9,1.0),(.12,.085,.085),'#E3B04B',bis=.02,ro=.3);cyl((0,.845,1.0),.020,.045,'#C9D3E4',(90,0,0));o=bx((0,0,0),(.21,.018,.042),'#E8323F',bis=.008,ro=.4);o.data.transform(M.Translation((.075,0,0)))
    def f(a):return lambda:setattr(o,'matrix_world',M.Translation((0,.815,1.0))@M.Rotation(math.radians(a),4,'Y'))
    r=I(dict(cam=(.12,-.15,1.12),vise=(.05,.9,1.0),f=50,pts=dict(v=(0,.82,1.0))),1.0);r['images']=[f(a) for a in(0,30,60,90)];return r
def butane(p,k=1,c='#3FA9F5'):
    p=V(p);tour([(0,0),(.13*k,0),(.15*k,.03*k),(.15*k,.38*k),(.12*k,.46*k),(.05*k,.50*k),(0,.50*k)],mat('m'+c,c,.35,0,.4),p);tour([(.095*k,.47*k),(.105*k,.47*k),(.105*k,.60*k),(.095*k,.60*k)],mat('m'+c,c,.35,0,.4),p);cyl(p+V((0,0,.53*k)),.022*k,.08*k,'#E3B04B',ro=.3);return p+V((0,0,.60*k))
@sc
def gaz2():
    q=butane((0,.0,0),.95);cyl(q+V((0,0,.02)),.045,.03,'#23242B',bis=.008);[bx(q+V((math.cos(a)*.040,math.sin(a)*.040,.02)),(.020,.020,.028),'#23242B',(0,0,math.degrees(a)),.005) for a in[i*math.pi/3 for i in range(6)]];p=derriere(-.02,.66,0,18);tient(p,'l',q+V((.085,.055,.075)),(-.75,-.45,-.35),(-.2,0,-1),(1,.4,-.1),40,34);p.membre('bras','r',(-.30,.22,.10),(-1,.4,.1));p.main('r',(.3,-1,0),(0,0,-1),8);p.regarde(q,.4);return P(dict(CK,cam=(.15,-1.55,1.05),vise=(.04,.1,.45),pts=dict(q=q)),y=1.3,mur=MU)
@sc
def gaz3():
    fenetre(-.35,1.50,.95,1.0,ouvert=1);bx((.80,1.02,1.25),(.13,.03,.20),'#FFFFFF',bis=.015,ro=.3);bx((.80,1.0,1.25),(.075,.03,.11),'#DCE5F5',(12,0,0),.01,.3);p=Perso('p',sourcils=-1);debout(p,-.35,.45,176,4);[tient(p,c,(-.35-s*.42,.78,1.46),(-s*.2,.9,.3),(s,.1,0),(-s,-.2,-1),20) for c,s in(('l',1),('r',-1))];return I(dict(cam=(.15,-2.6,1.5),vise=(.10,.4,1.25),f=48,pts=dict(i=(.80,1.0,1.25))))
# ------------------------------------------------ eau
@sc
def ea0():
    bx((0,.55,.86),(1.7,.75,.05),'#D9A05B',bis=.01);[bx((x,.55,.42),(.04,.72,.84),'#F4F6FB',bis=.005) for x in(-.83,.83)];tour([(0,-.13),(.16,-.13),(.21,0)],mat('inox#C9D3E4','#C9D3E4',.22,0,.8),(-.30,.5,.85));coude([(-.30,.55,.72),(-.30,.55,.50),(-.30,.70,.42),(-.30,.90,.42)],'#F4F6FB',.026)
    coude([(.30,.80,-.05),(.30,.80,.80)],'#D9874A',.014);vanne((.30,.80,.52),0,'z','#3FA9F5');cyl((.30,.74,.24),.075,.08,'#3E63B8',(90,0,0));cyl((.30,.695,.24),.060,.01,'#FFFFFF',(90,0,0));robinet((-.30,.42,1.10),1.0,0);p=Perso('p');genoux(p,.98,.10,26,.50,cap=235);tient(p,'l',(.46,.62,.50),(-.75,.6,.1),(0,.2,-1),(.6,-.3,-.7),20);p.regarde((.3,.8,.5),.4);return I(dict(cam=(.0,-2.5,1.05),vise=(.15,.3,.62),f=48),1.0)
@sc
def ea1():
    for z,t in((1.16,0),(.82,1)):
        tuyau([(-1.2,.9,z),(0,.9,z),(1.2,.9,z)],'#D9874A',.024);[cyl((s*.06,.9,z),.032,.04,'#E3B04B',(0,90,0),.3) for s in(-1,1)];bx((0,.9,z),(.10,.075,.075),'#E3B04B',bis=.02,ro=.3)
    cyl((0,.84,1.16),.014,.06,'#C9D3E4',(90,0,0));w=tour([(.058,-.010),(.070,0),(.058,.010),(.047,0),(.058,-.010)],mat('m#E8323F','#E8323F',.4),(0,.80,1.16),(90,0,0));[tube('ray',[(0,.80,1.16),(math.cos(a)*.03,.80,1.16+math.sin(a)*.03),(math.cos(a)*.055,.80,1.16+math.sin(a)*.055)],.007,mat('m#E8323F','#E8323F',.4)) for a in[i*math.pi/2.5 for i in range(5)]]
    cyl((0,.85,.82),.018,.04,'#C9D3E4',(90,0,0));o=bx((0,0,0),(.19,.016,.036),'#3FA9F5',bis=.008,ro=.4);o.data.transform(M.Translation((.065,0,0)));R=[o_ for o_ in bpy.data.objects if o_.name.startswith('ray')]+[w];bpy.context.view_layer.update();W0=[x.matrix_world.copy() for x in R]
    def f(a):
        def g_():
            o.matrix_world=M.Translation((0,.825,.82))@M.Rotation(math.radians(a),4,'Y')
            T=M.Translation((0,.8,1.16))@M.Rotation(math.radians(a*2),4,'Y')@M.Translation((0,-.8,-1.16))
            for x,w_ in zip(R,W0):x.matrix_world=T@w_
        return g_
    r=I(dict(cam=(.12,-.45,1.08),vise=(.05,.9,.99),f=50),1.0);r['images']=[f(a) for a in(0,30,60,90)];return r
@sc
def ea2():
    coude([(.10,.92,.95),(.10,.92,.62),(.10,.70,.62),(.10,.70,.54)],'#D9874A',.018);cyl((.10,.80,.665),.012,.05,'#C9D3E4');bx((.10,.80,.695),(.12,.02,.014),'#3FA9F5',bis=.004);tube('jet',[(.10,.70,.53),(.10,.70,.40),(.10,.70,.25)],[.012,.011,.014],eau(.8,'#8FD6FF'));seau((.10,.70,0),1.1,'#5B8DEF',.6);p=Perso('p');genoux(p,-.52,.45,22,.50,cap=110);tient(p,'r',(-.02,.66,.75),(.8,.4,-.2),(0,.1,-1),(-.3,-.8,-.7),36,24);p.membre('bras','l',(-.30,.72,.45),(-.4,.6,0));p.regarde((.1,.7,.45),.4);return I(dict(cam=(.25,-2.2,1.05),vise=(-.08,.3,.55),f=50),1.0)
# ------------------------------------------------ groupe électrogène
def rallonge(pts,c='#F47B20'):return tube('ral',[V(x) for x in pts],.012,mat('m'+c,c,.6))
@sc
def gro1():
    groupe((-.55,.1,0),-14,1.25);bx((.62,-.15,.045),(.34,.09,.07),'#F47B20',(0,0,14),.015);[cyl((.62-.11+i*.11,-.15-.027+i*.027,.082),.026,.008,'#23242B') for i in range(3)];rallonge([(-.72,-.13,.34),(-.75,-.45,.10),(-.40,-.62,.015),(.05,-.35,.015),(.30,-.30,.03),(.46,-.19,.045)]);return N(dict(cam=(.1,-2.7,1.15),vise=(.05,0,.30),f=50),((-1.6,3.,1.,'f'),(1.8,3.6,1.,'s')),c='#6DB070')
@sc
def gro2():frigo((-.85,.50,0));table(.55,.40,1.15,.55,.72);lampe((.92,.38,.72),k=1) if 0 else lampe((.92,.38,.72));telephone((.62,.30,.735),(-90,0,20),1.6);cyl((.25,.42,.80),.07,.16,'#2BB673',(0,90,0),.35);cyl((.17,.42,.80),.085,.04,'#23242B',(0,90,0));tube('pt',[(.25,.42,.86),(.25,.42,.93),(.25,.36,.96)],.018,mat('m#59647F','#59647F'));return I(dict(cam=(.1,-3.0,1.35),vise=(-.02,.3,.93),f=46,pts=dict(a=(-.85,.2,1.2),b=(.62,.3,.8),c=(.25,.4,.95),d=(.92,.4,.95))),.85)
@sc
def gro3():groupe((-.35,.1,0),-14,1.25);bidon((.62,-.10,0),1.0,'#E8323F','#23242B');return N(dict(cam=(.1,-2.7,1.15),vise=(.08,0,.36),f=50,pts=dict(b=(.62,-.1,.2))),((-1.6,3.,1.,'f'),(1.8,3.6,1.,'s')),c='#6DB070')
def cabanon(p):
    p=V(p);c='#B9793F';bx(p+V((0,.55,.95)),(1.5,.05,1.9),c,bis=.005);[bx(p+V((s*.75,0,.95)),(.05,1.1,1.9),c,bis=.005) for s in(-1,1)];o=objet('to',[tuple(p+V(x)) for x in((-.92,-.70,1.85),(.92,-.70,1.85),(.92,.70,1.85),(-.92,.70,1.85),(0,-.70,2.4),(0,.70,2.4))],[[0,1,4],[2,3,5],[0,4,5,3],[1,2,5,4],[0,3,2,1]],mat('m#59647F','#59647F',.8),0);bx(p+V((0,.35,.62)),(1.45,.36,.04),'#D9A05B',bis=.005)
@sc
def gro4():cabanon((.55,.6,0));bidon((.40,.60,0),1.15,'#E8323F','#23242B');maison((-3.6,5.6,0),16,1);return N(dict(cam=(.2,-3.9,1.45),vise=(-.05,.2,.95),f=44,pts=dict(b=(.4,.5,.2))),(),c='#6DB070')
# ------------------------------------------------ toilettes
def sac_seau(p,k=1):
    p=V(p)
    for i,(c,e) in enumerate((('#2E3442',0),('#59647F',.012))):
        n=48;vs=[]
        for j,(r,z) in enumerate(((.085,.02+e),(.122,.20),(.146,.284),(.168+e*.3,.290),(.175+e*.3,.262-e),(.178,.215-e*2))):
                vs+=[tuple(p+V(((r+.006*math.sin(a*9+j)*(j>2))*math.cos(a)*k,(r+.006*math.sin(a*9+j)*(j>2))*math.sin(a)*k,(z+.008*math.sin(a*7)*(j==5))*k))) for a in[2*math.pi*q/n for q in range(n)]]
        objet('sac',vs,[[j*n+q,j*n+(q+1)%n,(j+1)*n+(q+1)%n,(j+1)*n+q] for j in range(5) for q in range(n)],mat('sacp'+c,c,.35,0,.4)).modifiers.new('s','SOLIDIFY').thickness=.003
@sc
def wc0():seau((0,.05,0),1.1,'#3FA9F5',0,0);sac_seau((0,.05,0),1.1);[bx((.36,.0+i*.03,.02+i*.022),(.20,.13,.02),c,(0,0,12-i*8),.008,.4) for i,c in enumerate(('#2E3442','#59647F'))];return P(dict(CP,vise=(.03,0,.15),cam=(.1,-1.15,.72)),mur=MU)
@sc
def wc1():
    seau((0,.0,0),1.1,'#3FA9F5',0,0);sac_seau((0,.0,0),1.1);cyl((0,0,.19),.135,.02,'#E3BE8C',ro=.95);R=random.Random(3);[boule((R.uniform(-.09,.09),R.uniform(-.09,.09),.203),R.uniform(.008,.014),('#D9A86B','#EBCB9A')[i%2],(1.3,.8,.5),.2,i%4,.95) for i in range(40)];p=derriere(-.05,.64,0,16);q=V((.03,.02,.47));tient(p,'l',q+V((.09,.075,.03)),(-.7,-.6,-.35),(-.55,.0,-.8),(1,.4,-.1),20,20);[boule((.0+R.gauss(0,.018),.0+R.gauss(0,.018),R.uniform(.24,.43)),R.uniform(.006,.011),('#D9A86B','#EBCB9A')[i%2],(1.3,.8,.5),.2,i%4,.95) for i in range(36)];p.regarde((0,0,.3),.4);return P(dict(CK,cam=(.15,-1.6,.95),vise=(.03,.1,.36)),y=1.3,mur=MU)
@sc
def wc2():seau((0,.05,0),1.1,'#3FA9F5',0,0);tour([(.176,.30),(.182,.30),(.182,.325),(.12,.342),(0,.345)],mat('m#FFFFFF','#FFFFFF',.35),(0,.05,0));boule((0,.05,.36),.028,'#FFFFFF',(1.4,.7,.7),0,1,.35);return P(dict(CP,vise=(.03,0,.17),cam=(.1,-1.15,.62)),mur=MU)
@sc
def wc3():
    [boule((x,y,.18),.18,'#2E3442',(1,.95,1.),.12,i,.35) for i,(x,y) in enumerate(((-.42,.25),(.0,.35)))];[tube('noe',[(x,y,.33),(x,y,.40),(x+.02,y,.47)],[.04,.022,.05],mat('b#2E3442','#2E3442',.35)) for x,y in((-.42,.25),(.0,.35))];arbre((-.95,1.1,0),1.25,'f');return N(dict(cam=(.3,-3.0,1.25),vise=(.05,.2,.58),f=46),((2.0,3.6,1.,'s'),))
@sc
def wc5():
    toilettes((-.32,.50,0),24);p=Perso('p');debout(p,.50,.32,-78,14);q=V((-.02,.22,.86));n=set(bpy.data.objects);seau((0,0,0),1.0,'#5B8DEF',0,0);T=M.Translation(q+V((.16,0,-.02)))@M.Rotation(math.radians(-72),4,'Y')@M.Translation((0,0,-.14));bpy.context.view_layer.update();[bouge(o,T) for o in set(bpy.data.objects)-n];e=eau(.85,'#6CC4FF');tube('jet',[q+V((.03,0,.0)),q+V((-.10,.03,-.10)),q+V((-.20,.08,-.46))],[.05,.045,.05],e);tient(p,'l',q+V((.20,-.17,.0)),(-.8,.4,.1),(0,1,.1),(.5,-.8,-.6),26);tient(p,'r',q+V((.22,.17,.02)),(-.8,-.3,.1),(0,-1,.1),(.5,.8,-.6),26);p.regarde((-.3,.4,.4),.4);return I(dict(cam=(.25,-2.8,1.35),vise=(.10,.2,.84),f=48))
# ------------------------------------------------ se laver
def gant(p,c,rot=0):p=V(p);bx(p,(.15,.20,.022),c,(0,0,rot),.010,.95);bx(p+M.Rotation(math.radians(rot),3,'Z')@V((0,-.088,.0)),(.153,.018,.026),ombre(c,.8),(0,0,rot),.004,.95)
def savon(p,rot=0):bx(p,(.10,.065,.032),'#FFC9D8',(0,0,rot),.014,.35)
@sc
def lav0():
    bassine((-.05,.04,0),.24,'#3FA9F5',.55);bouteille((.31,.14,0),.33,.15);return P(dict(CP,vise=(.03,0,.10),cam=(.1,-1.15,.72)),mur=MU)
@sc
def lav1():bassine((.0,.17,0),.18,'#3FA9F5',.6);gant((-.24,-.06,.012),'#FFC21A',10);savon((-.24,-.04,.040),20);R=random.Random(1);[boule((-.24+R.uniform(-.06,.06),-.08+R.uniform(-.05,.05),.03),R.uniform(.006,.014),'#F4FAFF',(1,1,1),0,1,.2) for i in range(18)];gant((.24,-.05,.012),'#5B8DEF',-10);return P(dict(CP,vise=(.0,0,.05),cam=(.05,-1.05,.72),pts=dict(a=(-.24,-.17,.02),b=(.24,-.16,.02))),mur=MU)
@sc
def lav2():
    p=victime(yeux=1,manches=0,torse_nu=1);debout(p,-.22,0,8,0);h=p.pos('head');q=h+V((.075,-.095,.045));boule(q,.052,'#FFC21A',(.8,.6,1.15),.12,3,.95);tient(p,'l',q+V((.075,-.005,-.075)),(-.45,.05,1),(-1,.35,.2),(.8,-.3,-1),26,20);return dict(cam=(.45,-3.9,1.25),vise=(.42,0,.93),f=48,sol=None,pts=dict(v=h+V((0,-.1,.07)),a=p.pos('upperarm_r')+V((.02,-.05,-.10)),i=(-.22,-.1,.90),p=p.pos('foot_r')))
@sc
def lav4():
    n=set(bpy.data.objects);bouteille((0,0,0),.33,.85,'#E8323F');T=M.Translation((0,.05,.33));bpy.context.view_layer.update();[bouge(o,T) for o in set(bpy.data.objects)-n];bx((0,.12,.30),(.34,.20,.03),'#B9793F',bis=.006);[bx((s*.15,.12,.14),(.03,.18,.29),'#A9693A',bis=.004) for s in(-1,1)];tube('jet',[(0,.005,.36),(0,-.045,.345),(0,-.075,.25),(0,-.08,.17)],[.0035,.004,.0045,.005],eau(.85,'#8FD6FF'));p=Perso('p');debout(p,.62,-.10,-90,16);p.arm.matrix_world=M.Translation((0,0,-.92))@p.arm.matrix_world;p.maj();[tient(p,c,(.115,-.08-s*.055,.115),(-.95,s*.25,.0),(0,s*.45,.8),(.4,-s,-.4),18) for c,s in(('l',1),('r',-1))];[setattr(o,'hide_render',True) for o in p.obs if o not in(p.haut,p.peau) or 0];p.haut.hide_render=False;return P(dict(cam=(.12,-1.45,.62),vise=(.13,0,.27),f=46),mur=MU)
# ------------------------------------------------ plan familial
def epingle(p,c='#E8323F',k=1):p=V(p);tube('ep',[p,p+V((0,0,.05))*k,p+V((0,0,.095))*k],[.002*k,.018*k,.034*k],mat('b'+c,c,.3));boule(p+V((0,0,.105))*k,.036*k,c,(1,1,1),0,1,.3);boule(p+V((0,-.028,.115))*k,.014*k,'#FFFFFF',(1,.6,1),0,1,.4)
@sc
def pla_0():
    bx((0,0,.003),(.86,.56,.006),'#F6EBD0',(0,0,-3),.002);[tube('ro',[(x,y,.0065) for x,y in L],[.012]*len(L),mat('m'+c,c,.9)).__setattr__('scale',(1,1,.15)) for c,L in(('#FFFFFF',((-.42,-.05),(-.15,.02),(.10,-.06),(.42,.05))),('#FFFFFF',((-.10,-.27),(-.08,.02),(.02,.27))),('#6CC4FF',((-.42,.20),(-.1,.15),(.2,.20),(.42,.16))))]
    [bx((x,y,.007),(a,b,.003),'#A8D08D',(0,0,r_),.001) for x,y,a,b,r_ in((-.28,.09,.16,.07,6),(.24,-.15,.22,.14,-5),(-.27,-.17,.18,.11,4))];boi=bx((-.18,-.03,.035),(.07,.06,.05),'#F6E7CB',bis=.003);o=objet('t',[(-.225,-.07,.06),(-.135,-.07,.06),(-.135,.01,.06),(-.225,.01,.06),(-.225,-.03,.095),(-.135,-.03,.095)],[[0,1,5,4],[2,3,4,5],[0,4,3],[1,2,5]],mat('m#C8553D','#C8553D'),0)
    epingle((-.05,-.06,.006),'#E8323F');epingle((.30,.06,.006),'#2F5FD0');return P(dict(CP,cam=(.02,-.90,.68),vise=(.02,0,.02),f=48,pts=dict(a=(-.05,-.06,.15),b=(.30,.06,.15))),mur=MU)
@sc
def pla_2():
    for x,q,a in((-.62,'p',dict()),(-.02,'f',dict(sexe='female',haut='#5FCB9A',bas='#59647F',cheveux='#7A431C',peau='#E9B48F',coiffe='queue')),(.46,'e',dict(age='child',haut='#5AA9E6',bas='#59647F',cheveux='#A5652C',peau='#F2C3A2',taille=.86))):
        p=Perso(q,bouche='sourire',**a);debout(p,x,.2,-x*18,0)
        if q=='p':h=p.pos('hand_r');sacdos((h.x-.02,h.y-.02,h.z-.62),.95);p.main('r',(0,0,-1),(1,0,0),50)
        if q=='f':tient(p,'l',(.30,.10,.93),(.6,-.1,-.8),(0,.2,-1) if 0 else (-.8,0,-.4),(1,.4,0),26)
        p.regarde((x*.4,-4,1.5),.4)
    return I(dict(cam=(.1,-4.0,1.35),vise=(-.02,.2,.90),f=46))
@sc
def pla_3():
    bx((-.12,.0,.003),(.30,.40,.004),'#FFFFFF',(0,0,8),.001);bx((-.10,.16,.006),(.20,.035,.002),'#E8323F',(0,0,8),0);[bx((-.115+(.012 if i%2 else 0)*0+i*.006*-1,.09-i*.045,.006),((.22 if i%3 else .16),.010,.002),'#8FA3C9',(0,0,8),0) for i in range(6)];telephone((.20,.0,.012),(-90,0,-10),1.5);tube('sty',[(.03,-.20,.010),(.11,-.19,.010),(.19,-.17,.010)],[.002,.006,.006],mat('m#2F5FD0','#2F5FD0',.4));return P(dict(CP,cam=(.03,-.85,.70),vise=(.03,0,.02),f=50),mur=MU)
@sc
def pla_4():
    table(.05,.05,1.3,.6,.70);lampe((.05,.0,.70));
    for x,q,a in((-.42,'p',dict()),(.08,'f',dict(sexe='female',haut='#5FCB9A',bas='#59647F',cheveux='#7A431C',peau='#E9B48F',coiffe='queue')),(.55,'e',dict(age='child',haut='#5AA9E6',bas='#59647F',cheveux='#A5652C',peau='#F2C3A2',taille=.86))):
        p=Perso(q,bouche='sourire',**a);assis(p,x,.62,-x*20,siege=.42 if q!='e' else .52,pied=.40,pench=10);[tient(p,c,(x+s*.12-x*.05,.24,.735),(-s*.5,-.8,0),(0,0,-1),(s,.4,-.3),12) for c,s in(('l',1),('r',-1))];p.regarde((x*.3,-.8,.95),.4)
    l=bpy.data.lights.new('fe','POINT');l.energy=9;l.color=(1,.75,.4);l.shadow_soft_size=.1;o=bpy.data.objects.new('fe',l);bpy.context.collection.objects.link(o);o.location=(.05,-.12,1.05);fenetre(-.95,1.55,.6,.8,ciel='#14265A');return I(dict(cam=(.1,-2.9,1.35),vise=(.02,.2,.90),f=48,nuit=1),mur='#8FA3C9')
# ------------------------------------------------ évacuer
@sc
def eva0():
    p=Perso('p',chaussures='#8A4B24',bas='#24438F');debout(p,0,.12,24,0,avance=.06,ecart=.12);return I(dict(cam=(.35,-1.75,.62),vise=(.08,0,.24),f=52),.9)
@sc
def eva1():
    sacdos((-.40,.10,0),.80);bx((-.10,.04,.045),(.16,.10,.09),'#FFFFFF',(0,0,-8),.012);[bx((-.106,-.016,.048),d,'#E8323F',(0,0,-8),0) for d in((.055,.004,.018),(.018,.004,.055))];[bx((.12+i*.01,.10-i*.004,.012+i*.012),(.22,.16,.010),c,(0,0,6+i*5),.003) for i,c in enumerate(('#3F7FB8','#C2183A','#FFE9A8'))];telephone((-.03,-.17,.010),(-90,0,14),1.25);bx((.13,-.17,.015),(.045,.045,.028),'#FFFFFF',(0,0,10),.006);tube('cab',[(.11,-.185,.012),(.06,-.24,.006),(.02,-.20,.006),(-.01,-.255,.006)],.004,mat('m#FFFFFF','#FFFFFF'));tour([(.018,-.003),(.022,0),(.018,.003),(.014,0),(.018,-.003)],mat('inox#C9D3E4','#C9D3E4',.22,0,.8),(.32,-.12,.006));[(bx(V((.32,-.12,.006))+M.Rotation(a,3,'Z')@V((.052,0,0)),(.065,.010,.004),c,(0,0,math.degrees(a)),.001,.3),) for a,c in((-.9,'#FFC21A'),(-.4,'#C9D3E4'))];return P(dict(CP,cam=(.02,-1.1,.72),vise=(-.02,0,.09),f=48),mur=MU)
@sc
def eva3():
    maison((0,2.05,0),0,.92,volets=1);p=Perso('p');debout(p,.52,.12,150,2);sacdos((0,0,0),.80);T=M.Translation((.55,-.10,1.02))@M.Rotation(math.radians(0),4,'Z');n=[o for o in bpy.data.objects if o.name.startswith(('bx','ans'))][-7:];return None
@sc
def eva4():
    voiture((-.9,1.6,0),180-18);tube('mat',[(1.15,.3,0),(1.15,.3,1.0),(1.15,.3,1.9)],.03,mat('m#8A93AC','#8A93AC'));bx((1.12,.26,1.62),(1.15,.04,.42),'#2F5FD0',bis=.03,ro=.4);bx((1.12,.238,1.62),(1.07,.01,.34),'#3F73E8',bis=.02,ro=.4);return N(dict(cam=(.3,-4.2,1.5),vise=(.12,.3,.98),f=44,pts=dict(p=(1.12,.2,1.62))),((-2.6,5.0,1.1,'f'),),c='#8C95A8')
# ------------------------------------------------ sirène, radio, batterie
@sc
def sir0():
    maison((-.2,3.2,-1.6),0,1.0);p=V((.25,.6,0));tube('mat',[p+V((0,0,-1)),p+V((0,0,.6)),p+V((0,0,1.55))],.045,mat('m#8A93AC','#8A93AC',.4))
    for s in(-1,1):tour([(.05,0),(.07,.05),(.13,.16),(.25,.30),(.262,.30),(.14,.15),(.0,.02)],mat('m#E8323F','#E8323F',.35,0,.4),p+V((s*.08,0,1.62)),(0,s*90,0))
    boule(p+V((0,0,1.62)),.13,'#59647F',(1,1,1),0,1,.4);cyl(p+V((0,0,1.80)),.10,.05,'#E8323F');return N(dict(cam=(.3,-3.2,1.35),vise=(.25,.3,1.35),f=46,pts=dict(g=p+V((-.4,0,1.62)),d=p+V((.4,0,1.62)))),((-2.6,4.8,1.1,'f'),),c='#6DB070')
@sc
def sir1():
    bx((0,1.10,1.4),(8,.10,4),'#F6E7CB',bis=0,ro=.95);bx((-.05,1.04,1.02),(.95,.04,2.05),'#3A2A20',bis=0);[bx((-.05+a,1.02,b),(d,.09,e),'#FFFFFF',bis=.008) for a,b,d,e in((-.51,1.05,.08,2.12),(.51,1.05,.08,2.12),(0,2.10,1.1,.08))];bx((-.86,.72,1.02),(.05,.72,2.02),'#2F5FA8',(0,0,-28),.01);p=Perso('p');debout(p,.18,.42,165,8,avance=.18);tient(p,'r',(-.50,.92,1.10),(-.3,.8,.2),(-.6,.2,-.3) if 0 else (-1,.2,0),(.2,-.4,-1),20);bx((1.25,1.04,1.50),(.8,.05,.9),'#FFFFFF',bis=.01);bx((1.25,1.02,1.50),(.68,.04,.78),'#FFE9A8',bis=0);return N(dict(cam=(.45,-3.3,1.5),vise=(.18,.4,1.05),f=46),(),c='#8C95A8',collines=0)
@sc
def rad0():
    radio((0,.05,0),0,1.45);p=derriere(-.02,.66,0,12);tient(p,'l',(.205,-.005,.105),(-.55,-.0,-.4) if 0 else (-.75,-.1,-.1),(-.2,1,0),(1,.2,-.2),50,34);p.membre('bras','r',(-.30,.20,.06),(-1,.4,.1));p.main('r',(.3,-1,0),(0,0,-1),10);p.regarde((.1,0,.1),.4);return P(dict(CK,cam=(.15,-1.65,.75),vise=(.05,.1,.36),pts=dict(c=(.095,-.03,.18))),y=1.3,mur=MU)
@sc
def rad1():radio((-.02,.02,0),-8,1.7);return P(dict(CP,vise=(.03,0,.19),cam=(.1,-1.3,.5),pts=dict(c=(.09,-.06,.21))),mur=MU)
@sc
def rad2():
    radio((.27,.08,0),-14,1.15);bx((-.06,-.04,.003),(.24,.32,.004),'#FFFFFF',(0,0,8),.001);tube('sty',[(.02,-.06,.006),(.09,-.03,.05),(.18,.02,.115)],[.0015,.006,.006],mat('m#2F5FD0','#2F5FD0',.4));p=derriere(.0,.60,2,22);tient(p,'l',(.17,.06,.075),(-.65,-.7,-.2),(-.4,.1,-.9),(1,.3,.1),46,34);p.membre('bras','r',(-.20,.16,.03),(-1,.4,.1));p.main('r',(.2,-1,0),(0,0,-1),6);p.regarde((.0,0,0),.4);return P(dict(CK,cam=(.1,-1.6,.95),vise=(.04,.1,.28)),y=1.3,mur=MU)
@sc
def rad4():voiture((-.35,.9,0),18,'#3F73E8');return N(dict(cam=(.3,-4.4,1.45),vise=(-.05,.3,.72),f=46,pts=dict(a=(-.4,.2,1.2))),((-2.4,4.8,1.1,'f'),(2.4,5,1.,'s')),c='#8C95A8')
@sc
def bat3():
    p=Perso('p',haut='#C8553D');debout(p,0,0,14,0);m1.bonnet(p,'#3E63B8');R=p.arm.matrix_world.to_3x3();f=R@V((0,-1,0));g_=R@V((1,0,0));q=p.pos('spine_03')+f*.17+g_*.05+V((0,0,.06));tient(p,'r',q+f*.055-g_*.085,(g_+V((0,0,.25))),(-f),(-g_*.5-V((0,0,1))),20,14);k=1.2;o=boite('tel',(.074*k,.012,.150*k),(0,0,0),mat('telc','#1B2747',.3),bis=.006);o.matrix_world=M.Translation(q+f*.015+g_*.03)@R.to_4x4()@M.Rotation(math.radians(-14),4,'Y');return dict(cam=(.4,-2.2,1.5),vise=(.18,0,1.34),f=56,sol=None)
@sc
def bat4():
    bx((0,.42,.10),(3.4,.50,.75),'#3A3D48',bis=.10,ro=.75);bx((0,.18,-.10),(.52,.10,.42),'#2B2E3A',bis=.04,ro=.6);cyl((-.13,.115,-.06),.050,.03,'#C9D3E4',(90,0,0),.3);cyl((-.13,.105,-.06),.040,.03,'#0B0B12',(90,0,0),.5,0);cyl((-.13,.06,-.06),.036,.09,'#23242B',(90,0,0),.4);boule((-.13,.012,-.045),.007,'#3FE0B5',(1,.6,1),0,1,.2);tube('cab',[(-.13,.02,-.07),(-.13,-.10,-.20),(.04,-.12,-.26),(.17,-.02,-.16),(.17,.03,.0)],.007,mat('m#FFFFFF','#FFFFFF'));telephone((.17,.06,.13),(-12,0,0),1.55);[cyl((x,.10,-.21),.022,.03,'#59647F',(90,0,0)) for x in(-.18,-.09,.0)];return dict(cam=(.12,-1.0,.22),vise=(.06,.1,.02),f=52,sol=None,pts=dict(t=(.17,.03,.13)))
# ------------------------------------------------ s'orienter
def caillou(p,c='#E9EEF8',k=1,i=1):boule(V(p)+V((0,0,.03*k)),.055*k,c,(1.15,1,.75),.14,i,.9)
def ombre_(a,b,w=.035):
    a,b=V(a),V(b);d=(b-a).normalized();n=V((-d.y,d.x,0))*w/2;o=objet('omb',[a+n*.9,a-n*.9,b-n*.5,b+n*.5],[[0,1,2,3]],mat('omb','#24563A',1,0,0),0);return o
SO=dict(cam=(.25,-2.6,1.75),vise=(.0,.25,.28),f=48)
def cadran(n=2,b=1):
    tube('bat',[(0,.0,-.05),(0,0,.45),(.005,0,.95)],[.022,.019,.015],mat('bois','#A9693A'));O=V((-.42,.62,.012));E=V((.22,.68,.012))
    if n==1:ombre_((0,0,.011),O)
    if n==2:ombre_((0,0,.011),E)
    if n>0:caillou(O+V((-.02,.03,0)),'#F4F6FB')
    if n==2:caillou(E+V((.01,.04,0)),'#FFC21A',1,2)
    return O,E
def SOL(r):bpy.context.scene;q=N(r,((-2.0,4.0,1.,'f'),(2.2,4.6,1.,'s')));return q
@sc
def sol0():cadran(0);p=rando();genoux(p,.42,.12,26,.50,cap=-75);tient(p,'r',(.10,.04,.55),(-1,-.1,-.1),(-.1,-1,0),(.2,1,-.4),58,30);p.regarde((0,0,.4),.4);return SOL(dict(SO,vise=(.05,.1,.52)))
@sc
def sol1():O,E=cadran(1);return SOL(dict(SO,pts=dict(o=O)))
@sc
def sol2():O,E=cadran(2);return SOL(dict(SO,pts=dict(o=O,e=E)))
@sc
def sol3():
    p=rando();debout(p,0,.0,180,0,ecart=.10);z=p.pos('upperarm_l').z;[tient(p,c,(-s*.62,.02,z-.03),(-s,0,0),(0,0,-1),(0,-.3,-1),4,0) for c,s in(('l',1),('r',-1))];caillou((-.95,.1,0),'#F4F6FB',1.6);caillou((.95,.1,0),'#FFC21A',1.6,2);return N(dict(cam=(0,-4.2,1.75),vise=(0,.2,.95),f=44,pts=dict(o=(-.95,.1,.1),e=(.95,.1,.1))),((-2.6,5,1.,'f'),(2.7,5,1.,'s')))
@sc
def eto():
    p=rando();debout(p,-1.05,.0,168,-4);a=p.pos('upperarm_r');tient(p,'r',(-.72,.30,1.72),(.45,.4,1),(-.6,-.4,.5) if 0 else (.8,.1,-.4),(.6,-.4,-1),6,0);p.regarde((.6,4,4.4),.4);return N(dict(cam=(.0,-3.8,1.05),vise=(0,.2,1.36),f=44,nuit=1),((2.6,6,.9,'s'),(-3.2,6,.9,'s')))
@sc
def sig1():
    p=rando(haut='#F47B20',bouche='ouverte');debout(p,-.62,0,8,-4);[tient(p,c,(-.62+s*.42,-.04,1.90),(s*.6,0,.9),(0,-1,.0),(s,.2,-.2),4,0) for c,s in(('l',1),('r',-1))];p.regarde((.9,-2.5,3.0),.4)
    q=rando(haut='#F47B20');debout(q,.62,0,-4,0);tient(q,'l',(.62+.42,-.04,1.90),(.6,0,.9),(0,-1,0),(1,.2,-.2),4,0);tient(q,'r',(.62-.50,-.04,1.07),(-.6,0,-.75),(0,-1,0),(-1,.2,.2),4,0);return N(dict(cam=(.0,-4.7,1.5),vise=(0,0,1.02),f=42,pts=dict(o=(-.62,0,2.2),n=(.62,0,2.2))),())
@sc
def sig3():
    c=mat('m#F47B20','#F47B20',.85);L=[((-1.15,.75),(-.78,-.55)),((-.41,.75),(-.78,-.55)),((.38,.75),(1.15,-.55)),((1.15,.75),(.38,-.55))]
    for i,(a,b) in enumerate(L):a,b=V((*a,.03)),V((*b,.03));d=b-a;o=bx((0,0,0),(d.length+.12,.19,.03),'#F47B20',bis=.01,ro=.9);o.matrix_world=M.Translation((a+b)/2+V((0,0,i*.004)))@M.Rotation(math.atan2(d.y,d.x),4,'Z')
    return N(dict(cam=(.0,-2.9,2.75),vise=(0,.12,.05),f=44,pts=dict(v=(-.78,-.75,0),x=(.77,-.75,0))),())
del S['eva3']
@sc
def eva3():
    porte(-.10,y=1.0);bx((-.10+.33,.95,.88),(.05,.02,.10),'#DCE5F5',bis=.004,ro=.3);p=Perso('p');debout(p,.52,.42,140,4);tient(p,'l',(.27,.84,.90),(-.25,.9,.1),(-1,-.2,0),(.6,-.3,-1),52,30);p.regarde((.25,.95,.95),.4);n=set(bpy.data.objects);sacdos((0,0,0),.95);T=M.Translation((.62,.27,1.0))@M.Rotation(math.radians(-32),4,'Z');bpy.context.view_layer.update();[bouge(o,T) for o in set(bpy.data.objects)-n];bx((1.42,1.02,1.50),(.8,.05,1.0),'#3F7FB8',bis=.01);bx((1.42,.985,1.50),(.03,.03,.95),'#2A5A88',bis=0);return I(dict(cam=(.45,-2.8,1.4),vise=(.30,.3,1.05),f=48),mur='#F6E7CB',sol='#8C95A8',plinthe='#E3D3B4')
if __name__=='__main__':lance(S,sys.argv[1:])
