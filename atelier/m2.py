from objets import *
CK=dict(cam=(.25,-2.05,.85),vise=(.0,.1,.36),f=50)
CP=dict(cam=(.05,-1.25,.62),vise=(.0,0,.14),f=50)
CH_=dict(cam=(.25,-3.3,1.45),vise=(.05,.2,1.0),f=48)
MU='#C9DDF2'
def cuit(bul=1,couv=0,feu_=1,y=.02):z=rechaud((0,y,0),feu_);casserole((0,y,z),.12,.115,couv,eau_=1,bul=bul);return z
def film_(r,f,n=3):
    """Même décor, quelques images : f(i) renvoie la liste d'objets de l'image i."""
    G=[]
    for i in range(n):a=set(bpy.data.objects);f(i);G.append(set(bpy.data.objects)-a)
    def m(i):return lambda:[setattr(o,'hide_render',k!=i) for k,g_ in enumerate(G) for o in g_]
    r['images']=[m(i) for i in range(n)];return r
def bulles(p,r,g):
    R=random.Random(g+1);[boule(V(p)+V((math.cos(a)*q,math.sin(a)*q,0)),R.uniform(.009,.019),'#E6F6FF',(1,1,.8),0,1,.1) for a,q in((R.uniform(0,6.3),R.uniform(0,r*.85)) for _ in range(26))]
@sc
def bou0():
    casserole((0,0,0),.13,.13,c='#C9D3E4');o=drap((0,0,.128),.36,.36,'#FFFFFF',3,.008,'xy');[setattr(x,'co',x.co-V((0,0,.05*max(0,1-(x.co-V((0,0,x.co.z))).length/.11)))) for x in o.data.vertices];[setattr(x,'co',x.co-V((0,0,max(0,(V((x.co.x,x.co.y,0)).length-.14))*1.6))) for x in o.data.vertices]
    p=derriere(-.05,.62,0,16);q=V((.045,.02,.30));m=verse(p,'l',q,(-.75,-.1,-.55));tient(p,'l',m+V((.055,.05,.045)),(-.5,-.85,.1),(-.3,.2,-1),(1,.4,-.1),46,30);t=mat('trouble','#9A7B4F',.2,0,.5);tube('jet',[q,q+V((-.03,-.005,-.05)),(-.0,.0,.10)],[.008,.009,.012],t);cyl((0,0,.088),.05,.004,'#9A7B4F',bis=0);tient(p,'r',(-.20,.13,.12),(.5,-.8,-.1),(.8,.3,-.2),(-1,.4,.1),16);return P(dict(CK,cam=(.2,-1.7,.75),vise=(0,.1,.27)),y=1.3,mur=MU)
@sc
def bou1():z=cuit(0);r=film_(dict(CP,vise=(0,0,.19),cam=(.1,-1.1,.62)),lambda i:bulles((0,.02,z+.092),.12,i));return P(r,mur=MU)
@sc
def bou3():
    casserole((0,0,.02),.14,.13,1);cyl((0,0,.01),.17,.02,'#B9793F');return P(dict(CP),mur=MU)
@sc
def bou4():
    [bouteille((x,y,0),.31,.9) for x,y in((-.10,.0),(.06,.05))];bidon((.30,.05,0),.75);return P(dict(CP,vise=(.05,0,.15)),mur=MU)
def verse(p,c,q,vers,plein=.8,liq='#9A7B4F'):
    d=(V(vers)).normalized();n=set(bpy.data.objects);bouteille((0,0,-.28),.30,plein,None,liq=liq);T=M.Translation(q)@d.to_track_quat('Z','Y').to_matrix().to_4x4();bpy.context.view_layer.update();[bouge(o,T) for o in set(bpy.data.objects)-n];return V(q)-d*.17
@sc
def jav1():
    p=V((-.13,.02,0));tour([(0,0),(.062,0),(.066,.01),(.066,.17),(.045,.215),(.022,.235),(.022,.255),(0,.255)],mat('m#F4F6FB','#F4F6FB',.35,0,.4),p);cyl(p+V((0,0,.27)),.026,.035,'#2F5FD0');tube('an',[p+V(x) for x in((.03,0,.225),(.085,0,.20),(.085,0,.13),(.06,0,.10))],.012,mat('m#F4F6FB','#F4F6FB'));bouteille((.14,.02,0),.33,.95);return P(dict(CP,pts=dict(j=p+V((0,-.066,.11)))),mur=MU)
@sc
def jav2():
    bouteille((0,0,0),.33,.95,None);p=derriere(-.05,.62,0,14);tube('pip',[(.0,0,.385),(.0,0,.42),(.0,0,.50)],[.003,.007,.008],transp('gla','#D8F0FF',.5));boule((0,0,.53),.020,'#E8323F',(1,1,1.5),0,1,.4);boule((0,0,.365),.0065,'#FFF3A0',(1,1,1.3),0,1,.1);tient(p,'l',(.085,.055,.565),(-.85,-.5,-.15),(-.2,.0,-1),(1,.3,-.2),46,36);tient(p,'r',(-.11,.08,.16),(.65,-.75,0),(.8,.6,0),(-1,.4,0),44,20);return P(dict(CK,cam=(.15,-1.55,.7),vise=(.0,.1,.34),pts=dict(g=(0,0,.365))),y=1.3,mur=MU)
@sc
def jav3():bouteille((0,0,0),.33,.95);return P(dict(CP,pts=dict(b=(0,0,.17))),mur=MU)
def bocal(p,k=1,trouble=0):
    p=V(p);r=.07*k
    if trouble:tour([(0,.005),(r*.95,.005),(r*.95,.055*k),(0,.06*k)],mat('vase','#7A5A34',.9),p);tour([(0,.06*k),(r*.95,.056*k),(r*.95,.17*k),(0,.17*k)],eau(.55,'#A9C9B8'),p)
    tour([(0,0),(r,0),(r*1.03,.01),(r*1.03,.18*k),(r*.85,.20*k),(r*.85,.215*k)],transp('gla','#D8F0FF',.22),p)
@sc
def fil0():bocal((-.05,0,0),1.35,1);return P(dict(CP),mur=MU)
@sc
def fil1():
    # bouteille couchée, fond coupé, couteau
    n=set(bpy.data.objects);h=.33;r=h*.135;tour([(r,h*.20),(r,h*.62),(r*.8,h*.74),(r*.36,h*.86),(r*.34,h*.93)],transp('ve','#BFE6FF',.38));cyl((0,0,h*.95),r*.42,h*.07,'#3FA9F5');T=M.Translation((-.02,.02,r+.002))@M.Rotation(math.radians(90),4,'Y');bpy.context.view_layer.update();[bouge(o,T) for o in set(bpy.data.objects)-n]
    n=set(bpy.data.objects);tour([(0,0),(r*.9,0),(r,h*.03),(r,h*.18)],transp('ve','#BFE6FF',.38));T=M.Translation((-.14,-.02,r+.002))@M.Rotation(math.radians(12),4,'Z')@M.Rotation(math.radians(90),4,'Y');bpy.context.view_layer.update();[bouge(o,T) for o in set(bpy.data.objects)-n]
    couteau(None,'r',(.02,-.17,.02),(-1,.12,0),(0,1,.05));return P(dict(CP,cam=(.05,-.9,.62),vise=(.05,0,.03)),mur=MU)
CO=[('#EDE7DC',.045,'tissu'),('#23242B',.06,'charbon'),('#E3C68E',.06,'sable'),('#8A93AC',.055,'gravier')]
def filtreur(z0=.17,sale=0):
    r=.062;z=z0+.055;P_={}
    for c,h,nm in CO:
        r0=r*.55 if nm=='tissu' else r*.965;tour([(0,0),(r0,0),(r*.965,h*.7 if nm=='tissu' else 0),(r*.965,h),(0,h)],mat('co'+c,c,.95,0,.05),(0,0,z))
        if nm in('charbon','gravier'):
            R=random.Random(3);[boule((math.cos(a)*r*.93,math.sin(a)*r*.93,z+R.uniform(.008,h-.008)),R.uniform(.006,.010),('#3A3D48' if nm=='charbon' else '#B4BCCD'),(1,1,.8),.2,i,.9) for i,a in enumerate([R.uniform(3.2,6.2) for _ in range(34)])]
        P_[nm]=V((r,0,z+h/2));z+=h
    if sale:cyl((0,0,z+.02),r*.95,.04,'#9A7B4F',m=eau(.9,'#9A7B4F'),bis=0)
    tour([(r*.34,z0),(r*.36,z0+.02),(r*.8,z0+.055),(r,z0+.09),(r,z+.07)],transp('gla','#D8F0FF',.22));return P_,z
def support():
    for x in(-.10,.10):bx((x,.06,.13),(.018,.018,.26),'#A9693A');
    bx((0,.06,.255),(.24,.02,.02),'#A9693A')
@sc
def fil2():P_,z=filtreur(.05);return P(dict(CP,cam=(.05,-.95,.42),vise=(.0,0,.20),pts=P_),mur=MU)
@sc
def fil3():
    P_,z=filtreur(.17,1);verre((0,0,0),.10,.45);[boule((0,0,q),.0055,'#8FD6FF',(1,1,1.4),0,1,.1) for q in(.155,.12,.085)];p=derriere(-.10,.62,0,12);q=V((.045,.0,z+.17));m=verse(p,'l',q,(-.8,-.05,-.40));tient(p,'l',m+V((.055,.05,.045)),(-.5,-.85,.1),(-.3,.2,-1),(1,.4,-.1),46,30);tube('jet',[q,q+V((-.025,0,-.05)),(-.01,0,z+.04)],[.007,.008,.009],mat('trouble','#9A7B4F',.2,0,.5));return P(dict(CK,cam=(.15,-1.7,.8),vise=(.02,.1,.36)),y=1.3,mur=MU)
# ------------------------------------------------ chauffe-eau
def installation(x=0,y=.75,seau_=0,groupe=1):
    ballon_ec((x,y-.28,.95));coude([(x-.10,y-.28,.96),(x-.10,y-.28,.55),(x-.10,y-.28,.45),(x-.10,y-.05,.45),(x-1.6,y-.05,.45)],'#D9874A');coude([(x+.10,y-.28,.96),(x+.10,y-.28,.78),(x+.10,y-.05,.78),(x+1.7,y-.05,.78)],'#D9874A');[cyl((x+s*.10,y-.28,.90),.020,.05,c) for s,c in((-1,'#3FA9F5'),(1,'#E8323F'))]
    bx((x-.10,y-.28,.60),(.06,.06,.09),'#E3B04B',bis=.012,ro=.3);coude([(x-.10,y-.30,.58),(x-.10,y-.36,.56),(x-.10,y-.36,.42)],'#C9D3E4',.011)
MB=dict(cam=(.35,-3.0,1.35),vise=(.05,.3,1.0),f=46)
@sc
def bal1():installation();p=Perso('p');debout(p,.72,.12,-52,2);tient(p,'r',(.42,.02,1.28),(-.9,.3,.2),(-.4,.9,0),(.2,-.3,-1),4);p.regarde((.0,.4,1.4),.4);return I(dict(MB,pts=dict(b=(0,.22,1.5))),.8)
@sc
def bal2():
    installation();f=vanne((-.55,.70,.45),1,'x','#3FA9F5');p=Perso('p');genoux(p,-.86,.28,18,.50,cap=140);p.membre('bras','l',(-.95,.42,.30),(-.5,-.5,.2));tient(p,'r',(-.56,.50,.46),(.05,1,.0),(.2,0,-1),(.4,-.6,-.6),42,26);p.regarde((-.55,.6,.45),.5);return I(dict(cam=(.35,-2.6,1.1),vise=(-.35,.3,.72),f=52),.8)
@sc
def bal3():
    bassine((0,.06,0),.22,'#F4F6FB',.35);robinet((0,.10,.27),1.0,.20);[cyl((x,.29,.02),.024,.05,c) for x,c in((.09,'#E8323F'),(-.09,'#3FA9F5'))];return P(dict(CP,cam=(.12,-1.05,.70),vise=(.03,.06,.12),pts=dict(c=(.09,.27,.04))),mur=MU)
@sc
def bal4():
    installation();seau((-.10,.38,0),1.15,'#3FA9F5',.55);tube('jet',[(-.10,.39,.42),(-.10,.39,.36),(-.10,.39,.22)],[.009,.009,.012],eau(.8,'#8FD6FF'));p=Perso('p');genoux(p,-.78,.20,14,.50,cap=105);tient(p,'r',(-.22,.36,.60),(1,.2,-.1),(0,.2,-1),(-.2,-.8,-.6),40,24);p.membre('bras','l',(-.55,.42,.40),(-.4,.6,.0));p.regarde((-.1,.4,.45),.5);return I(dict(cam=(.45,-2.6,1.15),vise=(-.22,.3,.72),f=52),.8)
# ------------------------------------------------ stock d'eau
@sc
def sto0():
    for y in(.12,0):
        for i in range(6):
            if y or i>=0:bouteille((-.24+i*.092,y,0),.33,.93)
    return P(dict(CP,vise=(0,0,.16),cam=(.15,-1.3,.6)),mur=MU)
@sc
def sto1():bidon((0,.02,0),1.0);robinet((.06,.03,.47),1.0,.12);return P(dict(CP,cam=(.12,-1.35,.62),vise=(.03,.05,.26),f=48),mur=MU)
@sc
def sto2():bidon((-.10,.05,0),1.15);bx((-.10,-.055,.17),(.18,.006,.12),'#FFFFFF',bis=.002);return P(dict(CP,cam=(-.05,-1.15,.45),vise=(.02,0,.19),pts=dict(e=(-.10,-.06,.17))),mur=MU)
@sc
def sto3():
    etagere(-.35,.55,1.05,(.35,.95,1.55),h=.0);[bidon((x,.52,.37),.95,c) for x,c in((-.68,'#3FA9F5'),(-.38,'#5B8DEF'),(-.08,'#3FA9F5'))];[bouteille((-.74+i*.10,.50,.97),.32,.93) for i in range(8)];c='#E8323F';bidon((.72,.35,0),1.15,c,'#23242B');cyl((1.08,.32,.11),.12,.22,'#8A93AC',ro=.3);cyl((1.08,.32,.225),.105,.012,'#5FCB9A',bis=0);return I(dict(cam=(.25,-2.8,1.25),vise=(.12,.3,.78),f=48,pts=dict(x=(.9,.3,.2))),.75,mur='#8FA3C9')
@sc
def sto4():bouteille((-.10,.02,0),.33,.62,None);verre((.10,-.04,0),.12,.75);cyl((.0,-.12,.008),.019,.016,'#3FA9F5');return P(dict(CP),mur=MU)
@sc
def sto5():
    [bidon((x,y,0),1.05,c) for x,y,c in((-1.0,.35,'#3FA9F5'),(-.35,.35,'#5B8DEF'),(.30,.35,'#3FA9F5'),(.95,.35,'#5B8DEF'))];return I(dict(cam=(.0,-2.7,1.2),vise=(0,.2,.42),f=46),.8)
# ------------------------------------------------ frigo
@sc
def fro0():frigo((-.35,.45,0));p=Perso('p');debout(p,.48,.15,-28,3);c=V((.30,-.22,1.12));bx(c,(.16,.012,.22),'#FFFFFF',(-25,0,-20),.003);tient(p,'r',c+V((-.03,.02,-.11)),(.2,-.3,.9),(.2,-1,.2),(-1,.2,-.6),30,30) if 0 else tient(p,'l',c+V((.10,.05,-.07)),(-.6,-.2,.7),(-.5,-.6,.2),(1,.2,-.6),34,24);p.regarde(c,.4);return I(dict(CH_),.8)
@sc
def fro1():
    frigo((-.75,.48,0));bx((.10,.48,.44),(.78,.56,.86),'#EEF2F8',bis=.03,ro=.35);bx((.10,.47,.885),(.80,.58,.05),'#DCE5F5',bis=.015,ro=.35);bx((.10,.18,.80),(.22,.03,.03),'#8A93AC',bis=.01);etagere(1.0,.55,.62,(.06,.62,1.18,1.74),h=0)
    for z in(.075,.635,1.195):[conserve((.78+i*.105,.50,z),.045,.12,('#E8323F','#2BB673','#FFC21A','#5B8DEF')[(i+int(z*3))%4]) for i in range(5)]
    return I(dict(cam=(.1,-3.2,1.35),vise=(.10,.3,.98),f=44,pts=dict(a=(-.75,.15,1.1),b=(.1,.15,1.05),c=(1.0,.35,1.0))),.8)
@sc
def fro2():poubelle((0,.12,-.06),.75);steak((-.055,.06,.29));poisson((.05,.10,.325));confiture((.0,.17,.24),.9,'#F4F6FB','#5B8DEF');steak((-.33,-.06,.018));poisson((.31,-.05,.04),1.1);tour([(0,0),(.034,0),(.040,.075),(0,.075)],mat('m#F4F6FB','#F4F6FB'),(.30,.12,0));cyl((.30,.12,.077),.041,.004,'#5B8DEF');return P(dict(CP,vise=(0,0,.15),cam=(.1,-1.2,.65)),mur=MU)
@sc
def fro3():beurre((-.27,.0,0),1.05);fromage((-.07,.04,0),1.05);confiture((.09,.05,0),1.05);confiture((.19,.09,0),1.05,'#E3A52B','#E8323F');pomme((.32,.0,0),1.1);carotte((.02,-.13,.02),1.1,8);pomme((-.18,-.13,0),1.0,'#8DC63F');return P(dict(CP,vise=(.02,0,.04),cam=(.05,-1.0,.62)),mur=MU)
@sc
def fro4():
    bx((-.02,0,.055),(.30,.20,.10),'#BFE6FF',bis=.03,ro=.12);R=random.Random(5);[boule((-.02+R.uniform(-.15,.15),R.uniform(-.10,.09),R.uniform(.06,.105)),R.uniform(.012,.026),'#F4FBFF',(1,1,.7),.3,i,.6) for i in range(44)];bx((-.02,-.102,.055),(.14,.008,.06),'#E8323F',bis=.002);return P(dict(CP,vise=(0,0,.10),cam=(.05,-1.0,.55)),mur=MU)
@sc
def fro5():p=derriere(-.18,.62,8,8);tour([(0,0),(.05,0),(.07,.06),(.07,.075),(.064,.075),(.045,.01),(0,.01)],mat('m#F4F6FB','#F4F6FB',.3),(.06,.0,.33));cyl((.06,0,.39),.062,.012,'#C9A24B',bis=.003);tient(p,'l',(.13,.10,.31),(-.5,-.8,.15),(-.4,.1,1),(1,.3,-.5),18,14);poubelle((.36,.02,-.10),.85);p.regarde((.1,-.0,.36),.4);return P(dict(CK,cam=(.2,-1.95,.8),vise=(.08,.1,.37)),y=1.3,mur=MU)
# ------------------------------------------------ cuisiner
def cuisto(r,**k):pass
@sc
def cui0():
    z=rechaud((.38,-.05,0),1);casserole((.38,-.05,z),.12,.11,1);p=rando();genoux(p,-.28,.05,22,.48,cap=70);tient(p,'l',(.18,.06,.42),(1,-.2,-.3),(0,0,-1),(-.2,.8,-.4),14);p.membre('bras','r',p.pos('calf_r')+V((.02,.0,.09)),(-.2,-1,.2));p.regarde((.4,0,.25),.5)
    [bx((.85,.22+i*.0,.09+i*.18),(.12,.62-(i%2)*.0,.17),('#B9793F','#A9693A','#C9854A')[i],(0,0,-14),.012,.9) for i in range(3)];return N(dict(cam=(.25,-3.0,1.1),vise=(.12,.0,.46),f=52))
@sc
def cui1():cuit(0,1);return P(dict(CP,vise=(0,0,.17)),mur=MU)
@sc
def cui2():
    carton((0,.02,0),(.44,.34,.24));boule((0,.02,.15),.17,'#C8553D',(1.12,.86,.62),.16,3,.95);casserole((0,.02,.16),.105,.10,1,manche=0);return P(dict(CP,vise=(0,0,.15),cam=(.1,-1.2,.85)),mur=MU)
@sc
def cui3():carton((0,.05,0),(.40,.32,.26),0);bx((0,.05,.262),(.40,.32,.008),'#D9A870',bis=.002);bx((0,.05,.268),(.40,.05,.002),'#E8D5B0',bis=0);return P(dict(CP,vise=(.13,0,.14),cam=(.2,-1.35,.7)),mur=MU)
@sc
def cui4():
    bol((0,0,0),.15);cyl((0,0,.082),.140,.004,'#56B8F5',m=eau(.55),bis=0);R=random.Random(8);[boule((math.cos(a)*q,math.sin(a)*q,.076+R.uniform(0,.008)),.013,'#F0E2C0',(1.3,.8,.7),.05,i,.5) for i,(a,q) in enumerate([(R.uniform(0,6.3),R.uniform(0,.125)) for _ in range(90)])];return P(dict(CP,vise=(0,0,.08),cam=(.05,-1.0,.62)),mur='#24366E')
# ------------------------------------------------ galette
PA='#F3DDB3'
@sc
def gal0():
    bol((-.05,.0,0),.15);boule((-.05,0,.07),.105,'#FFFDF6',(1.15,1.15,.55),.10,2,.95);verre((.17,.03,0),.13,.7);cuillere((.05,-.17,.016),(.16,-.20,.02),'#FFFFFF');bx((-.32,.13,.11),(.15,.10,.22),'#F2E3C4',(0,0,14),.02,.9);return P(dict(CP,vise=(-.03,0,.10)),mur=MU)
@sc
def gal1():
    p=derriere(0,.60,0,26);boule((0,.05,.045),.10,PA,(1.25,1,.55),.10,3,.8);im=[]
    def pose(k):
        def f():[tient(p,c,(s*.055,.15-.03*k,.125-.022*k),(-s*.25,-.95,-.32),(0,-.1,-1),(s,.3,.3),18,12) for c,s in(('l',1),('r',-1))]
        return f
    pose(0)();p.regarde((0,.0,.05),.4);return P(dict(CK,cam=(.15,-1.75,.85),vise=(0,.1,.34),images=[pose(0),pose(1)]),y=1.3,mur=MU)
@sc
def gal2():
    [boule((-.30+(i%3)*.095,.10-(i//3)*.10,.03),.036,PA,(1,1,.85),.05,i,.8) for i in range(6)];cyl((.16,-.02,.004),.125,.008,PA,ro=.85);tube('roul',[(.0,-.06,.040),(.15,.0,.040),(.30,.06,.040)],.026,mat('bois','#C98A4B',.5));[tube('po',[(a,b,.04),(a+d*.03,b+d*.012,.04),(a+d*.07,b+d*.028,.04)],.011,mat('bois2','#A9693A',.5)) for a,b,d in((.0,-.06,-1),(.30,.06,1))];return P(dict(CP,vise=(.0,0,.03),cam=(.02,-.95,.70)),mur=MU)
@sc
def gal3():
    z=rechaud((0,.02,0),1);m=mat('fonte','#2B2E3A',.4,0,.4);tour([(0,0),(.13,0),(.16,.035),(.155,.035),(.125,.008),(0,.008)],m,(0,.02,z));tube('ma',[(.15,.02,z+.03),(.24,.02,z+.045),(.35,.02,z+.055)],[.010,.013,.012],m);cyl((0,.02,z+.014),.110,.008,PA,ro=.85);R=random.Random(4);[boule((math.cos(a)*q,.02+math.sin(a)*q,z+.018),R.uniform(.010,.022),'#B97A3A',(1,1,.10),.2,i,.9) for i,(a,q) in enumerate([(R.uniform(0,6.3),R.uniform(0,.09)) for _ in range(14)])];return P(dict(CP,vise=(.05,0,.14),cam=(.05,-1.0,.70)),mur=MU)
# ------------------------------------------------ stocks
CC=('#E8323F','#2BB673','#FFC21A','#5B8DEF')
@sc
def stk0():
    etagere(0,.30,.80,(0,.34),h=.0,d=.44)
    for j in range(4):[conserve((-.27+j*.18,.14+i*.11,.015),.05,.13,CC[j]) for i in range(3)]
    bx((0,.56,.5),(6,.05,3),MU,bis=0);bx((0,-1,-.07),(6,3,.1),'#B98B5E',bis=0);return dict(cam=(.0,-1.15,.42),vise=(0,.1,.14),f=48,sol=None,pts={f'c{j}':(-.27+j*.18,.09,.08) for j in range(4)})
@sc
def stk1():
    [conserve((x,.05,0),.05,.13,'#FFC21A') for x in(-.30,-.18,-.06)];conserve((.24,.05,.10),.05,.13,'#2BB673');p=derriere(.30,.62,0,14);tient(p,'l',(.33,.14,.17),(-.55,-.82,0),(-.8,.5,0),(1,.3,-.2),50,28);bx((-.18,.05,-.012),(.42,.20,.030),'#8A5A35',bis=.004);p.regarde((.2,0,.15),.4);return P(dict(CK,cam=(.1,-1.75,.75),vise=(.02,.1,.32)),y=1.3,mur=MU)
@sc
def stk3():
    for x,n in((-.36,1),(0,3),(.36,6)):
        k=0
        for z in range(3):
            for i in range(3-z):
                if k<n:conserve((x-.105+i*.105+z*.0525,.05,z*.131),.05,.13,CC[k%4]);k+=1
    return P(dict(CP,vise=(0,0,.17),cam=(.0,-1.4,.55)),mur=MU)
@sc
def stk4():
    bx((-.20,.03,.10),(.15,.07,.20),'#C98A4B',(0,0,8),.006);bx((-.205,-.008,.11),(.11,.004,.10),'#FFE9A8',(0,0,8),.002);tour([(0,0),(.052,0),(.060,.09),(0,.09)],mat('m#F4F6FB','#F4F6FB',.35),(.20,.0,0));cyl((.20,0,.093),.063,.005,'#5B8DEF');return P(dict(CP,vise=(0,0,.11),cam=(.0,-1.05,.45)),mur=MU)
# ------------------------------------------------ conserve douteuse
@sc
def bte0():conserve((-.20,.02,0),.065,.14,'#2BB673');conserve((.17,.02,.02),.065,.14,'#E8323F',1.3);return P(dict(CP,vise=(0,0,.09),cam=(.0,-1.0,.42)),mur=MU)
@sc
def bte1():
    conserve((0,.02,0),.065,.14,'#E8323F',.6);R=random.Random(6);[boule((R.gauss(0,.012)+t*t*.10*sg,.02+R.gauss(0,.01),.16+t*.17),.006+.012*t,'#DDE8C0',(1,1,1),.2,i,.6) for i,(t,sg) in enumerate([(R.random(),R.choice((-1,0,1))*R.random()) for _ in range(60)])];return P(dict(CP,vise=(0,0,.14),cam=(.0,-1.05,.45)),mur=MU)
@sc
def bte2():
    p=V((-.05,.02,0));tour([(0,0),(.065,0),(.065,.14),(.061,.14),(.060,.01),(0,.01)],mat('inox#C9D3E4','#C9D3E4',.22,0,.8),p);tour([(.0655,.02),(.0655,.12)],mat('m#E8323F','#E8323F',.6),p);cyl(p+V((0,0,.118)),.060,.004,'#7FA04A',bis=0);[boule(p+V((math.cos(i*2.4)*.05*math.sqrt(i/22),math.sin(i*2.4)*.05*math.sqrt(i/22),.122)),.011,'#8DB84F',(1,1,.9),.05,i,.5) for i in range(22)];o=cyl(p+V((0,.075,.175)),.062,.004,'#C9D3E4',(68,0,0),.25,0);cuillere((.13,-.05,.018),(.26,-.08,.02),'#8DB84F',1.3);return P(dict(CP,vise=(.02,0,.09),cam=(.02,-.95,.50)),mur=MU)
@sc
def bte3():
    z=rechaud((0,.02,0),1);casserole((0,.02,z),.15,.14,eau_=1,bul=2);[confiture((x,.02,z+.03),1.25,'#5FA04A','#FFC21A') for x in(-.06,.06)];return P(dict(CP,vise=(0,0,.20),cam=(.1,-1.15,.68)),mur=MU)
@sc
def bte4():p=victime(yeux=.5,sourcils=-1,bouche='ouverte',peau='#EBC4A8');debout(p,0,0,0,0);h=p.pos('head');return dict(cam=(h.x+.16,h.y-1.25,h.z+.06),vise=(h.x+.16,h.y,h.z+.045),f=66,sol=None,pts=dict(o=p.oeil['l'],b=h+V((0,-.1,.02))))
if __name__=='__main__':lance(S,sys.argv[1:])
