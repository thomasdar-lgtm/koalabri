import sys;sys.path.insert(0,'/home/claude/atelier');from corps import *
S={}
def sc(f):S[f.__name__]=f;return f
def victime(age='young',manches=1,nu=0,**k):
    a=dict(haut='#5AA9E6',bas='#59647F',cheveux='#7A431C',peau='#F2C3A2',yeux=0,manches=manches,torse_nu=nu,age=age);a.update(k);return Perso('v',**a)
def sauveur(**k):
    a=dict();a.update(k);return Perso('p',**a)
def allonge(v,bras=('n','n'),tete=0):
    """Sur le dos, tête vers -X, pieds vers +X. Côté l = vers la caméra ou non selon le signe de Y."""
    t=v.taille*(v.pos('head',1)-v.pos('ball_l')).length/1.72;v.h=t;z=.125*t;v.place(0,0,z,cap=90,couche=90)
    for c in 'lr':
        e=v.pos('upperarm_'+c);sg=1 if e.y>0 else -1;L=(v.pos('hand_'+c)-v.pos('lowerarm_'+c)).length+(v.pos('lowerarm_'+c)-e).length
        v.membre('bras',c,(e.x+L*.86,sg*(abs(e.y)+.07*t),.06*t),(0,sg,.05));v.main(c,(1,0,-.05),(0,0,-1),16)
        h=v.pos('thigh_'+c);LJ=(v.pos('foot_'+c)-v.pos('calf_'+c)).length+(v.pos('calf_'+c)-h).length;v.membre('jambe',c,(h.x+LJ*.995,(1 if h.y>0 else -1)*.10*t,.075*t),(0,0,1))
    if tete:v.tourne('neck_01',(1,0,0),-tete*.4);v.tourne('head',(1,0,0),-tete*.6)
    v.st=V((v.pos('spine_03').lerp(v.pos('spine_03',1),.45).x-.05*t,0,0));v.st.z=surf(v,v.st.x,0,[v.haut if hasattr(v,'haut') else v.peau]);return v
def genoux(p,x,y=.50,pench=55,z=.50,ecart=.15,cap=0,rep=(.45,.35,.2)):
    """À genoux, bassin en (x, y), tourné vers -Y."""
    p.place(x,y,z,cap=cap);R=M.Rotation(math.radians(cap),3,'Z')
    p.tourne('pelvis','x',pench*.35);p.plie(pench*.65,rep)
    for c,sg in(('l',1),('r',-1)):
        k=V((x,y,0))+R@V((sg*ecart,.30,.09));p.membre('jambe',c,k,R@V((sg*.12,-1,-.55)));p._vers('foot_'+c,R@V((0,.95,-.25)));p._vers('ball_'+c,R@V((0,.6,-.8)))
    return p
def surles(p,pt,rx=0,croise=1):
    """Deux talons de main l'un sur l'autre au point pt, bras tendus."""
    r=0
    for c,sg,dz in(('l',1,.050),('r',-1,.074)):
        r=max(r,p.membre('bras',c,V(pt)+V((sg*.020,.055,dz)),(sg,.4,.1)));p.main(c,(-sg*.55,-.8,-.03),(0,0,-1),4 if c=='l' else 14)
    return r
@sc
def rcp4():
    v=allonge(victime());p=sauveur();G=dict(x=v.st.x,y=.44,pench=66,z=.53);out=[]
    def pose(k):
        def f():
            p.raz();genoux(p,G['x'],G['y'],G['pench'],G['z']-.045*k)
            for c in 'lr':p.epaule(c,0,10)
            e=surles(p,v.st-V((0,0,.05*k)));p.regarde(v.st+V((-.25,-.2,0)))
            if k==0:print('manque',round(e,3),'ep',[round(x,2) for x in p.pos('upperarm_l')],[round(x,2) for x in v.st])
        return f
    # la poitrine s'enfonce sous les mains
    import numpy as np
    for o in(v.haut,):
        hk=o.modifiers.new('enf','WARP') if False else None
    return dict(cam=(-2.35,-2.35,1.05),vise=(-.12,.10,.44),f=66,images=[pose(k) for k in(0,.35,.75,1)])
@sc
def rcp3():
    v=allonge(victime());p=sauveur();genoux(p,v.st.x,.44,66,.53)
    for c in 'lr':p.epaule(c,0,10)
    surles(p,v.st);p.regarde(v.st);return dict(cam=(v.st.x-.75,-.85,.95),vise=(v.st.x+.01,.08,.33),f=50)
@sc
def rcp1():
    v=allonge(victime(bouche='ouverte'),tete=16);t=v.pos('head');p=sauveur();x=t.x+.10;genoux(p,x,.47,82,.44)
    n=v.pos('head',1);fr=V((n.x+.035,0,0));fr.z=surf(v,fr.x,0,[v.peau])
    p.membre('bras','r',(n.x-.02,.10,.33),(-1,.3,.4));p.main('r',(.1,-1,-.25),(0,0,-1),10)
    p.membre('bras','l',(t.x+.10,.09,.20),(1,.3,.3));p.main('l',(-.55,-.6,.2),(-.5,0,.6),22);p.regarde((.4,-.1,.1),.5)
    return dict(cam=(-1.75,-1.7,.80),vise=(-.48,.14,.33),f=58)
@sc
def rcp2():
    v=allonge(victime());p=sauveur();genoux(p,v.st.x+.05,.50,14,.50)
    a=p.pos('upperarm_l');p.membre('bras','l',(a.x+.20,.12,.80),(1,.3,-1));p.main('l',(-.05,.1,1),(-.45,-.9,.1),24,10);tel_main(p,'l')
    p.membre('bras','r',(v.st.x-.05,.12,v.st.z+.05),(-1,.4,.1));p.main('r',(.1,-1,-.1),(0,0,-1),8);p.regarde((a.x+.17,.10,.97),.3)
    r=mat('dae','#E8323F',.4);boite('dae',(.30,.13,.24),(.45,-.42,.12),r,(0,0,-14),.03);boite('poi',(.13,.035,.035),(.45,-.42,.265),mat('gr','#59647F'),(0,0,-14),.012)
    c=mat('blanc','#FFFFFF',.6);R=M.Rotation(math.radians(-14),4,'Z')
    for d in((.11,.01,.035),(.035,.01,.11)):o=boite('croix',d,V((.45,-.42,.12))+R.to_3x3()@V((0,-.066,0)),c,(0,0,-14),.002)
    return dict(cam=(-.2,-3.5,1.35),vise=(.0,.12,.60),f=56)
@sc
def rcp5():
    v=allonge(victime(bouche='ouverte'),tete=18);t=v.pos('head');n=v.pos('head',1);b=V((t.x-.015,0,0));p=sauveur(bouche='ouverte');genoux(p,t.x+.02,.44,100,.42)
    p.membre('bras','r',(n.x-.01,.09,.30),(-1,.3,.5));p.main('r',(.35,-.9,-.35),(.2,.1,-1),24,10);p.membre('bras','l',(t.x+.11,.10,.17),(1,.4,.4));p.main('l',(-.6,-.5,.2),(-.5,0,.7),26);p.regarde((t.x-.02,0,.05),.6)
    return dict(cam=(-1.7,-1.35,.62),vise=(-.50,.12,.30),f=60)
@sc
def rcp6():
    v=allonge(victime(nu=1,manches=0));w=mat('elec','#FFFFFF',.5)
    def el(x,y,a):
        c,n,o=patch(v,(x,y,surf(v,x,y,[v.peau])),.055,'#FFFFFF',.006,rough=.6);return c
    a=el(v.st.x-.09,-.095,0);b=el(v.st.x+.07,.120,0)
    r=mat('dae','#FFC21A',.4);boite('dae',(.30,.24,.09),(-.02,-.62,.05),r,(0,0,8),.03);boite('ec',(.15,.09,.01),(-.05,-.60,.097),mat('ecran','#3FE0B5',.3,0,.3,.9),(0,0,8),.004);boite('bt',(.045,.045,.02),(.075,-.63,.10),mat('btr','#E8323F',.4,0,.3,.4),(0,0,8),.01)
    for q in(a,b):tube('fil',[q+V((0,0,.006)),q+V((.05,-.10,.09)),V((.02,-.38,.10)),V((-.02,-.52,.07))],.005,mat('fil','#1B2747',.5))
    return dict(cam=(-.45,-.95,2.1),vise=(-.16,-.17,.10),f=50)
def enfant(**k):
    a=dict(age='child',cheveux='#A5652C',haut='#5FCB9A',bas='#59647F',taille=.86);a.update(k);return victime(**a)
def bebe(yeux=0,**k):
    a=dict(age='baby',cheveux='#C98A4B',coiffe='ras',haut='#BFE8DA',bas='#BFE8DA',manches=0,chaussures='');a.update(k);return victime(yeux=yeux,**a)
@sc
def enf0():
    v=allonge(enfant(bouche='ouverte'),tete=10);t=v.pos('head');n=v.pos('head',1);p=sauveur();genoux(p,t.x+.10,.45,82,.44)
    p.membre('bras','r',(n.x-.01,.09,.30),(-1,.3,.4));p.main('r',(.1,-1,-.3),(0,0,-1),10);p.membre('bras','l',(t.x+.09,.09,.17),(1,.3,.3));p.main('l',(-.55,-.6,.2),(-.5,0,.6),24);p.regarde((.4,-.1,.05),.5)
    return dict(cam=(-1.65,-1.7,.80),vise=(-.34,.14,.33),f=58)
@sc
def enf1():
    v=allonge(enfant());p=sauveur();genoux(p,v.st.x+.05,.48,20,.50)
    a=p.pos('upperarm_l');p.membre('bras','l',(a.x+.20,.12,.78),(1,.3,-1));p.main('l',(-.05,.1,1),(-.45,-.9,.1),24,10);tel_main(p,'l')
    p.membre('bras','r',(v.st.x-.01,.06,v.st.z+.05),(-1,.4,.1));p.main('r',(.1,-1,-.1),(0,0,-1),8);p.regarde((a.x+.17,.10,.95),.3)
    return dict(cam=(-.3,-3.3,1.3),vise=(-.02,.12,.60),f=56)
@sc
def enf2():
    v=allonge(enfant());p=sauveur()
    def pose(k):
        def f():
            p.raz();genoux(p,v.st.x,.42,62,.53-.035*k);p.epaule('r',0,14)
            p.membre('bras','r',v.st+V((.0,.05,.050-.04*k)),(-1,.5,.1));p.main('r',(.35,-.9,-.03),(0,0,-1),4)
            p.membre('bras','l',(v.st.x+.24,.30,.40-.03*k),(1,.6,.2));p.main('l',(-.2,-.5,-.8),(-.3,.8,-.4),20);p.regarde(v.st+V((-.2,-.2,0)))
        return f
    return dict(cam=(-2.05,-2.05,1.05),vise=(-.10,.12,.48),f=60,images=[pose(k) for k in(0,.35,.75,1)])
@sc
def bb0():
    v=allonge(bebe());print('bebe',v.h,v.st)
    return dict(cam=(-.1,-1.0,1.1),vise=(0,0,.05),f=50)
def cote(p,x,y,pench,z=.50):
    """Sauveteur à genoux côté caméra (-Y), tourné vers +Y."""
    return genoux(p,x,-y,pench,z,cap=180)
def pls(v,bd=0,bg=0,jg=0,roul=0,fin=0):
    """Bras droit à angle droit (bd), main gauche contre l'oreille (bg), jambe gauche relevée (jg), corps tourné (roul)."""
    allonge(v);z=.125+.075*math.sin(math.radians(min(roul,90)));v.place(0,-.0,z,cap=90,couche=90,roul=-roul)
    R=v.arm.matrix_world.to_3x3();av=R@V((0,-1,0));ga=R@V((1,0,0));ha=R@V((0,0,1))   # devant, gauche, haut du corps
    e=v.pos('upperarm_r')
    if bd:co=e+V((0,-.27,0));co.z=.05;v.membre('bras','r',V((co.x-.24,co.y+.02,.055)),(.3,-1,-.2));v.main('r',(-1,.1,0),(0,0,1),14)
    else:v.membre('bras','r',(e.x+.46,e.y-.07,.06),(0,-1,.05));v.main('r',(1,0,-.05),(0,0,-1),16)
    t=v.pos('head')
    if bg:
        if roul>40:v.membre('bras','l',V((t.x+.03,t.y-.13,.10)),(.8,-.5,.1));v.main('l',(-1,.25,-.05),(0,.2,-1),6)
        else:v.membre('bras','l',V((t.x+.02,-.13,.20)),(.5,.2,1));v.main('l',(-.95,-.05,-.2),(0,-1,.1),10)
    else:
        e=v.pos('upperarm_l');v.membre('bras','l',(e.x+.46,e.y+.07,.06),(0,1,.05));v.main('l',(1,0,-.05),(0,0,-1),16)
    for c in 'rl':
        h=v.pos('thigh_'+c)
        if c=='l' and jg:
            if roul>40:
                k=V((h.x+.10,h.y-.42,.10)) if fin else V((h.x+.25,h.y-.34,.16));an=k+V((.40,.10 if fin else .04,-.02));v.membre('jambe','l',an,(k-(h+an)/2));v._vers('foot_l',(.45,-.85,-.1))
            else:v.membre('jambe','l',(h.x+.42,.10,.085),(0,.1,1));v._vers('foot_l',(.86,0,-.42));v._vers('ball_l',(1,0,0))
        elif roul>40:v.membre('jambe',c,(h.x+.84,h.y+.02,.075),av);v._vers('foot_'+c,V((.6,0,0))+av*.7)
        else:v.membre('jambe',c,(h.x+.838,-.10 if c=='r' else .10,.075),(0,0,1))
    return v
PC=dict(cam=(-1.95,2.15,1.9),vise=(-.02,-.10,.26),f=56)
PF=dict(cam=(-2.3,-1.9,1.75),vise=(-.05,-.14,.12),f=66)
def tient(p,c,pt,doigts,paume,pole,pli=30,pouce=10):p.membre('bras',c,pt,pole);p.main(c,doigts,paume,pli,pouce)
@sc
def pls0():
    v=pls(victime());p=sauveur();cote(p,-.46,.50,66,.46);tient(p,'r',(-.62,-.15,.27),(-.5,.8,-.2),(-.2,0,-1),(1,-.4,.2),14);tient(p,'l',(-.92,-.17,.22),(.3,.9,-.1),(.5,.3,-1),(-1,-.3,.3),16);p.regarde((-.55,.3,.1),.5);return dict(PC,vise=(-.10,-.10,.30))
@sc
def pls1():
    v=pls(victime(),1);p=sauveur();cote(p,-.14,.60,66,.45);w=v.pos('hand_r');tient(p,'l',w+V((-.0,-.10,.08)),(.1,1,-.4),(0,-.2,-1),(-1,-.3,.4),25);e=v.pos('lowerarm_r');tient(p,'r',e+V((.03,-.10,.09)),(-.1,1,-.5),(0,-.2,-1),(1,-.3,.4),25);p.regarde(w);return dict(PC,vise=(-.08,-.20,.26),pts=dict(main=w,coude=e))
@sc
def pls2():
    v=pls(victime(),1,1);p=sauveur();cote(p,-.36,.64,66,.46);w=v.pos('hand_l');tient(p,'l',w+V((-.06,-.13,.02)),(.1,1,.0),(.1,.6,-.4),(-1,-.3,.4),20);tient(p,'r',(.0,-.30,.32),(-.1,1,-.35),(0,-.3,-1),(1,-.3,.3),14);p.regarde(w);return dict(PC,vise=(-.10,-.16,.28),pts=dict(main=w))
@sc
def pls3():
    v=pls(victime(),1,1,1);p=sauveur();cote(p,-.04,.62,60,.47);w=v.pos('hand_l');k=v.pos('calf_l');tient(p,'l',w+V((-.03,-.13,.02)),(-.1,1,.0),(.1,.6,-.4),(-1,-.3,.4),20);tient(p,'r',k+V((-.03,-.13,.05)),(0,1,-.1),(0,-.3,-1),(1,-.3,.3),30);p.regarde(k);return dict(PC,vise=(.0,-.12,.32),pts=dict(genou=k))
@sc
def pls4():
    v=pls(victime(),1,1,1,55);p=sauveur();cote(p,.30,.92,50,.46);k=v.pos('calf_l');w=v.pos('hand_l');tient(p,'r',k+V((-.02,-.09,.09)),(0,1,-.4),(0,-.3,-1),(1,-.3,.3),34);tient(p,'l',w+V((.0,-.12,.06)),(-.1,1,-.2),(.0,-.3,-1),(-1,-.3,.4),20);p.regarde(k);return dict(cam=(-2.3,-1.45,2.0),vise=(.06,-.26,.30),f=50,pts=dict(genou=k))
@sc
def pls5():
    v=pls(victime(bouche='ouverte'),1,1,1,88,1);return dict(PF,pts=dict(genou=v.pos('calf_l'),bouche=v.pos('head')))
@sc
def pls6():
    v=pls(victime(bouche='ouverte'),1,1,1,88,1);p=sauveur();genoux(p,-.05,.50,24,.50);tient(p,'l',(.34,.20,.78),(-.05,.1,1),(-.7,-.8,.1),(1,.2,-.8),24);tel_main(p,'l');tient(p,'r',(-.22,.10,.42),(-.1,-1,-.3),(0,.2,-1),(-1,.3,.4),10);p.regarde((-.65,-.2,.1));return dict(cam=(-1.9,-2.5,1.35),vise=(.0,.05,.48),f=56)
def frontx(p,y,z,s=1):
    """Surface du corps de p vue depuis +X (s=1) ou -X, à la hauteur z."""
    from mathutils.bvhtree import BVHTree
    b=None
    for o in p.obs:
        vs,ns,fs=monde(o);h=BVHTree.FromPolygons(vs,fs).ray_cast(V((3*s,y,z)),V((-s,0,0)))
        if h[0] and(b is None or h[0].x*s>b*s):b=h[0].x
    return b
# ---------------------------------------------------------------- étouffement
CE=dict(cam=(.5,-4.4,1.45),vise=(0,0,.88),f=51)
def tousse(v):
    h=v.pos('head');v.membre('bras','r',h+V((.13,-.03,-.03)),(.5,-1,-.6));v.main('r',(-.3,.5,.75),(-1,0,.2),45,20);v.membre('bras','l',V((frontx(v,.06,1.22)+.04,.08,1.22)),(.2,1,-.6));v.main('l',(-.2,-1,.2),(-1,0,0),20)
@sc
def et0():
    v=victime(yeux=1,sourcils=-1);debout(v,.42,0,90,14,avance=.05);tousse(v);p=sauveur();debout(p,-.42,.0,90,4,avance=.08)
    a=p.pos('upperarm_l');tient(p,'l',(-.02,.12,1.24),(1,.1,.35),(0,-.5,.8),(0,1,-1),14);a=p.pos('upperarm_r');p.regarde(v.pos('head')+V((0,0,.07)));return dict(CE,cam=(.3,-4.4,1.4))
def claque(k,cible=None):pass
@sc
def et1():
    v=victime(yeux=1,sourcils=-1,bouche='ouverte');debout(v,.22,0,90,62,avance=.08,flech=.08)
    for c,y in(('l',.14),('r',-.14)):tient(v,c,(.62,y,.72),(.2,0,-1),(-1,0,0),(0,(1 if y>0 else -1),.2),14)
    b=v.pos('spine_03').lerp(v.pos('spine_03',1),1.0);b.z=surf(v,b.x,0);p=sauveur();po=v.pos('spine_03',1);out=[]
    def pose(k):
        def f():
            p.raz();debout(p,-.26,-.14,104,22,avance=-.08);tient(p,'r',(b.x+.03,-.17,b.z-.36),(.5,.8,.2),(0,.2,1),(-.3,-1,-.6),14)
            d=V((-.20,.04,.27))*k;tient(p,'l',b+V((-.10,.03,.055))+d,(1,-.1,-.25+.5*k),(0,0,-1),(-.4,1,.5),4);p.regarde(b+V((.2,0,-.1)))
        return f
    return dict(CE,cam=(.3,-4.4,1.6),vise=(.12,0,.82),images=[pose(k) for k in(1,.45,0)],pts=dict(dos=b))
def heim(v,hz,y=0):
    p=sauveur();x=v.pos('pelvis').x-.30;f=frontx(v,0,hz)
    def pose(k):
        def g():
            p.raz();debout(p,x,0,90,20,avance=.10,ecart=.15,flech=.05);d=V((-.035,0,.045))*k;q=V((f+.035,0,hz))+d
            tient(p,'r',q+V((-.0,-.095,-.01)),(.05,1,.1),(-1,0,.1),(-.5,-1,-.5),80,30);tient(p,'l',q+V((.045,.085,.0)),(.0,-1,.05),(-1,0,0),(-.5,1,-.5),24,10);p.regarde(v.pos('head')+V((.4,-.5,-.35)),.3)
        return g
    return [pose(k) for k in(0,.6,1)],V((f,0,hz))
CH=dict(cam=(2.1,-3.3,1.5),vise=(-.05,0,1.06),f=62)
@sc
def et2():
    v=victime(yeux=1,sourcils=-1,bouche='ouverte');debout(v,.12,0,90,20,avance=.03);[tient(v,c,(.46,s*.20,.93),(.5,0,-1),(-1,0,0),(-.2,s,-.2),16) for c,s in(('l',1),('r',-1))];z=v.pos('spine_02').z+.03;im,q=heim(v,z);return dict(CH,images=im,pts=dict(poing=q))
@sc
def et4():
    v=Perso('v',sexe='female',haut='#B98CE8',bas='#59647F',cheveux='#7A431C',peau='#F2C3A2',coiffe='queue',sourcils=-1,bouche='ouverte',plus=(('stomach/stomach-pregnant-incr',1.),));debout(v,.12,0,90,12,avance=.03);[tient(v,c,(.44,s*.24,.95),(.5,0,-1),(-1,0,0),(-.2,s,-.2),16) for c,s in(('l',1),('r',-1))];z=v.pos('spine_03').lerp(v.pos('spine_03',1),.80).z;im,q=heim(v,z);return dict(CH,images=im,pts=dict(poing=q))
def poupon(b,x,y,z,cap,couche,ouv=.09,**k):
    b.place(x,y,z,cap=cap,couche=couche,**k);R=b.arm.matrix_world.to_3x3();dv,ga,ha=R@V((0,-1,0)),R@V((1,0,0)),R@V((0,0,1));b.dv,b.ga,b.ha=dv,ga,ha
    for c,s in(('l',1),('r',-1)):
        e=b.pos('upperarm_'+c);L=(b.pos('hand_'+c)-b.pos('lowerarm_'+c)).length+(b.pos('lowerarm_'+c)-e).length;b.membre('bras',c,e+ga*s*L*.62+ha*L*.35+dv*L*.1,ga*s-ha*.6);b.main(c,ha+ga*s*.2,dv,40)
        h=b.pos('thigh_'+c);L=(b.pos('foot_'+c)-b.pos('calf_'+c)).length+(b.pos('calf_'+c)-h).length;b.membre('jambe',c,h+ga*s*L*.30-ha*L*.62+dv*L*.10,ga*s*1.+dv*.9)
@sc
def bb1():
    b=bebe();poupon(b,.28,.0,.66,90,-107);p=sauveur();assis(p,-.22,.02,90,siege=.44,pied=.52,pench=16,ecart=.10)
    d=b.pos('spine_03').lerp(b.pos('spine_03',1),.5);d.z=surf(b,d.x,b.pos('spine_03').y)
    def pose(k):
        def f():
            tient(p,'l',b.pos('spine_02')+V((-.02,.03,-.10)),(1,-.05,-.22),(0,0,1),(-.4,1,-.4),14,20);tient(p,'r',d+V((-.09,-.03,.045))+V((-.10,-.03,.20))*k,(1,.15,-.3+.4*k),(0,0,-1),(-.3,-1,.4),4);p.regarde(d)
        return f
    boite('siege',(.42,.46,.44),(-.25,.02,.22),mat('siege','#3E63B8',.7),bis=.03);return dict(cam=(.75,-2.4,1.35),vise=(.12,0,.80),f=52,images=[pose(k) for k in(1,.45,0)],pts=dict(dos=d,tete=b.pos('head',1)))
def pouces(b,k0=1.):
    p=sauveur();st=b.pos('spine_03').lerp(b.pos('spine_03',1),.55);st.y=0;st.z=surf(b,st.x,0);im=[]
    def pose(k):
        def f():
            p.raz();genoux(p,st.x+.62,0,58,.44,cap=-90);z=-.022*k
            for c,s in(('l',-1),('r',1)):
                tient(p,c,(st.x+.066,s*.068,st.z+.004+z),(-.42,s*.10,-.80),(0,-s,-.05),(.4,s,.2),30,0)
                q=V((st.x-.004,s*.012,st.z+.010+z))
                for o in('01','02','03'):b_='thumb_'+o+'_'+c;p._vers(b_,(q+V((.012,s*.02,.022))*(2 if o=='01' else 1 if o=='02' else 0))-p.pos(b_))
            p.regarde(st)
        return f
    return p,st,[pose(k) for k in(0,.5,1)]
@sc
def bb2():
    b=bebe();poupon(b,0,0,.10,90,90);p,st,im=pouces(b);return dict(cam=(-.72,-.42,.95),vise=(st.x+.03,0,.10),f=50,images=im,pts=dict(st=st))
@sc
def enf4():
    b=bebe(bouche='ouverte');poupon(b,0,0,.075,90,90);n=b.pos('head',1);h=b.pos('head');p=sauveur(bouche='ouverte');genoux(p,h.x-.03,.44,96,.38);tient(p,'r',(n.x-.06,.08,.20),(.5,-.8,-.4),(.2,.1,-1),(-1,.3,.5),16);tient(p,'l',(h.x+.13,.10,.12),(-.7,-.5,.0),(-.4,0,.8),(1,.4,.4),26);p.regarde((h.x-.02,0,.03),.6)
    return dict(cam=(-1.15,-1.15,.85),vise=(-.12,.12,.25),f=52,pts=dict(st=(b.pos('spine_03',1).x,0,.16)))
# ---------------------------------------------------------------- bras en gros plan
NP=V((0,-.50,.87)).normalized()
def dessus(v,q,n=NP):
    from mathutils.bvhtree import BVHTree
    vs,ns,fs=monde(v.peau);h=BVHTree.FromPolygons(vs,fs).ray_cast(q+n*.2,-n);return h[0],n
def bras_plan(plaie=1,**k):
    v=victime(manches=0,**k);v.place(0,0,.125,cap=0,couche=90);e=v.pos('upperarm_l');v.membre('bras','l',(e.x+.50,e.y-.02,.085),(0,-1,-.3));v.main('l',(1,-.05,-.04),(0,-.35,1),12,0);a,w=v.pos('lowerarm_l'),v.pos('hand_l');v.pl,v.pn=dessus(v,a.lerp(w,.72));v.a=a;v.w=w
    if plaie:patch(v,v.pl,.019,'#B3121F',.0012,rough=.2,ov=.7)
    return v
GP=dict(cam=(.50,-.62,.62),vise=(.50,.10,.07),f=50)
def cam_bras(v,**k):x=(v.a.x+v.w.x)/2+.02;y=v.w.y;return dict(cam=(x+.02,y-.55,.62),vise=(x,y+.02,.07),f=46,sol=None,pts=dict(plaie=v.pl,coude=v.a,poignet=v.w),**k)
def presse(v,rouge=0):
    c,n,o=patch(v,v.pl,.052,'#FFFFFF',.012,rough=.9)
    if rouge:patch(v,v.pl,.024,'#D8404A',.0165,rough=.9,ov=.8)
    p=sauveur();genoux(p,v.pl.x,v.pl.y+.46,66,.50);im=[];hh=[o for o in p.obs if o!=p.haut and o!=p.peau];[setattr(o,'hide_render',True) for o in hh]
    def pose(k):
        def f():
            for q,s,dz in(('l',1,.062),('r',-1,.088)):tient(p,q,v.pl+V((s*.022,.040,dz-.010*k)),(-s*.45,-.9,-.10),(0,0,-1),(s,.4,.1),6 if s>0 else 14)
        return f
    return [pose(k) for k in(0,1)]
@sc
def hemo0():v=bras_plan();return cam_bras(v,images=presse(v))
@sc
def hemo3():v=bras_plan();return cam_bras(v,images=presse(v,1))
@sc
def hemo4():
    v=bras_plan(0);bande(v,'lowerarm_l',.50,.92,'#F4F6FB',.004,[v.peau]);[bande(v,'lowerarm_l',a,a+.07,'#DDE3EE',.0055,[v.peau]) for a in(.52,.66,.80)];patch(v,v.pl,.016,'#E98A90',.0085,rough=.9);return cam_bras(v)
def garrot(v,bar=1,ang=0,liens=0,pos=.21):
    bande(v,'lowerarm_l',pos,pos+.17,'#F47B20',.0035,[v.peau]);x,n=dessus(v,v.a.lerp(v.w,pos+.085));u=V((1,0,0));w=n.cross(u).normalized();B=M((u,w,n)).transposed();im=[];o=mat('bandeo','#F47B20',.8)
    tube('noeud',[x+B@V((-.012,-.012,.010)),x+B@V((.0,.0,.020)),x+B@V((.012,.012,.010))],.011,o)
    if bar:
        b=tube('barre',[V((-.072,0,0)),V((.072,0,0))],.0085,mat('bois','#A9693A',.6));tube('noeud2',[x+B@V((-.004,-.022,.012)),x+B@V((.0,.0,.040)),x+B@V((.004,.022,.012))],.0085,o)
        def pose(a):
            def f():b.matrix_world=M.Translation(x+B@V((0,0,.026)))@B.to_4x4()@M.Rotation(math.radians(a),4,'Z')
            return f
        im=[pose(a) for a in(ang if isinstance(ang,tuple) else(ang,))]
    else:
        for s in(1,-1):tube('bout',[x+B@V((0,0,.018)),x+B@V((s*.03,-.02,.045)),x+B@V((s*.065,-.05,.03))],[.008,.009,.007],o)
    if liens:
        for a in(pos-.13,pos+.27):bande(v,'lowerarm_l',a,a+.05,'#F4F6FB',.004,[v.peau])
    return im,x
@sc
def hemo5():v=bras_plan();im,x=garrot(v,ang=20);r=cam_bras(v,images=im);r['pts']['garrot']=x;return r
@sc
def gar1():v=bras_plan();im,x=garrot(v,0);r=cam_bras(v);r['pts']['garrot']=x;return r
@sc
def gar2():v=bras_plan();im,x=garrot(v,ang=80);r=cam_bras(v,images=im);r['pts']['garrot']=x;return r
@sc
def gar3():
    v=bras_plan();im,x=garrot(v,ang=(80,50,20,-10,-40,-70));r=cam_bras(v,images=im);r['pts']['garrot']=x;return r
@sc
def gar4():v=bras_plan();im,x=garrot(v,ang=0,liens=1);r=cam_bras(v,images=im);r['pts']['garrot']=x;return r
@sc
def gar0():
    o=mat('bandeo','#F47B20',.8);boite('lien',(.62,.045,.006),(0,.07,.004),o,(0,0,2),.002);tube('b',[V((-.09,-.10,.012)),V((.09,-.09,.012))],.012,mat('bois','#A9693A',.6));return dict(cam=(0,-.62,.80),vise=(0,-.0,0),f=46,pts=dict(a=(-.31,.07,0),b=(.31,.07,0),c=(-.09,-.10,0),d=(.09,-.09,0)))
def alerte(v,p,autre=1):
    pass
@sc
def hemo1():
    v=allonge(victime(manches=0));w=v.pos('lowerarm_l').lerp(v.pos('hand_l'),.6);w.z=surf(v,w.x,w.y,[v.peau]);patch(v,w,.045,'#FFFFFF',.01,rough=.9);p=sauveur();genoux(p,w.x-.05,.78,52,.50);[tient(p,c,w+V((s*.03,.07,z)),(-s*.45,-.9,-.1),(0,0,-1),(s,.4,.1),8) for c,s,z in(('l',1,.06),('r',-1,.085))];p.regarde(v.pos('head'));return dict(cam=(-1.9,-2.6,1.3),vise=(-.02,.22,.42),f=60,pts=dict(plaie=w))
@sc
def hemo2():
    r=hemo1();q=Perso('q',sexe='female',haut='#5FCB9A',bas='#59647F',cheveux='#7A431C',peau='#E3A27C',coiffe='queue');debout(q,1.05,.55,-20,3);h=q.pos('head');tient(q,'l',h+V((.13,-.02,-.05)),(-.15,.02,1),(-1,.1,-.1),(.8,-.3,-1),30,20);tel_main(q,'l',1.1);q.regarde((-.1,-.3,.8));r.update(cam=(-1.5,-3.9,1.6),vise=(.22,.3,.76),f=52);return r
# ---------------------------------------------------------------- brûlure : bras tendu, debout
def bras_eau(brulure='#E2574C',**k):
    v=victime(manches=0,**k);debout(v,0,0,0);e=v.pos('upperarm_l');v.membre('bras','l',(e.x+.51,e.y-.05,e.z-.12),(0,.6,-1));v.main('l',(1,-.05,-.1),(0,-1,-.1),14,4);v.a,v.w=v.pos('lowerarm_l'),v.pos('hand_l');q=v.a.lerp(v.w,.55);v.pl=V((q.x,q.y-.03,q.z+.03))
    if brulure:v.c,v.n,_=patch(v,v.pl,.036,brulure,.0008,rough=.35,ov=.8)
    return v
def cam_eau(v,**k):x=(v.a.x+v.w.x)/2+.02;return dict(cam=(x,v.w.y-.95,v.w.z+.28),vise=(x,v.w.y,v.w.z+.035),f=52,sol=None,pts=dict(brul=v.pl,poignet=v.w,coude=v.a),**k)
def transp(nom,c,a):
    m=mat(nom,c,.1,0,.5);m.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value=a;return m
@sc
def bru0():
    v=bras_eau();x=v.pl.x;y=v.c.y+.012;z=v.pl.z;g=mat('robinet','#C9D3E4',.18,0,.8);tube('rob',[V((x,y+.22,z+.17)),V((x,y+.12,z+.20)),V((x,y+.02,z+.20)),V((x,y,z+.135))],.017,g);e=transp('eau','#8FD6FF',.62)
    tube('jet',[V((x,y,z+.14)),V((x,y,z+.07)),V((x+.002,y,z+.0))],[.011,.010,.013],e);tube('jet2',[V((x-.03,y-.018,z+.004)),V((x,y-.018,z+.012)),V((x+.035,y-.018,z+.002))],[.010,.016,.010],e);tube('jet3',[V((x,y-.022,z+.0)),V((x+.004,y-.03,z-.04)),V((x+.004,y-.022,z-.09)),V((x+.004,y-.02,z-.13))],[.016,.013,.009,.003],e);return cam_eau(v)
@sc
def bru1():
    v=bras_eau();bande(v,'lowerarm_l',.84,.96,'#26314F',.005,[v.peau]);q=v.a.lerp(v.w,.90);n=V((0,-1,.22)).normalized();hh=None
    from mathutils.bvhtree import BVHTree
    vs,ns,fs=monde(v.peau);h=BVHTree.FromPolygons(vs,fs).ray_cast(q+n*.2,-n);bpy.ops.mesh.primitive_cylinder_add(radius=.023,depth=.012,vertices=48,location=h[0]+n*.010);o=bpy.context.object;o.rotation_euler=n.to_track_quat('Z','Y').to_euler();o.data.materials.append(mat('lunette','#FFC21A',.3,0,.6));bpy.ops.mesh.primitive_cylinder_add(radius=.018,depth=.013,vertices=48,location=h[0]+n*.0105);o=bpy.context.object;o.rotation_euler=n.to_track_quat('Z','Y').to_euler();o.data.materials.append(mat('cadran','#FFFFFF',.3))
    bande(v,'ring_01_l',.45,.62,'#FFC21A',.0016,[v.peau],.2,.016);r=cam_eau(v);r['pts'].update(montre=q,bague=v.pos('ring_01_l'));return r
@sc
def bru4():
    v=bras_eau('#EE8B80');m=transp('film','#E9F6FF',.42);[q.data.materials.__setitem__(0,m) for q in bande(v,'lowerarm_l',.22,.86,'#FFFFFF',.006,[v.peau],.1)];return cam_eau(v)
@sc
def bru3():
    v=victime(manches=1);debout(v);e=v.pos('upperarm_l');v.membre('bras','l',(.42,-.22,1.18),(.6,.4,-1));v.main('l',(0,0,1),(0,-1,.05),6,-6,5);h=v.pos('hand_l');c=v.pos('middle_01_l');patch(v,h.lerp(c,.62)+V((0,-.05,0)),.026,'#D9483F',.0008,rough=.3);w=h.lerp(c,.75);return dict(cam=(w.x+.17,w.y-.95,w.z+.02),vise=(w.x+.17,w.y,w.z+.01),f=60,sol=None)
if __name__=='__main__':
    a=sys.argv[1:];q=[n for n in(a or S) if n in S];essai(q,S)
    from PIL import Image
    L=[(n,i) for n in q for i in(0,)];C=4;T=Image.new('RGB',(480*min(C,len(L)),300*((len(L)+C-1)//C)),'#2b57a8')
    for k,(n,i) in enumerate(L):
        m=Image.open(f'/home/claude/atelier/out/{n}_{i}.png');T.paste(m,(480*(k%C),300*(k//C)),m)
    T.save('/tmp/s.png')
