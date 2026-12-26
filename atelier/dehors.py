from secours import *
S.clear()
def N(r,arb=((-1.7,3.2,1.,'f'),(2.0,3.8,1.1,'s'),(-3.4,5.5,1.2,'s')),**k):sol_nature(r['cam'],r['vise'],arbres=arb,**k);r['sol']='nature';return r
def rando(**k):return sauveur(bas='#4A5A86',chaussures='#5A3A22',**k)
def sac(p):boite('sac',(.34,.26,.20),p,mat('sac','#2F7F6B',.8),bis=.06);boite('sacp',(.20,.05,.12),V(p)+V((0,-.13,-.01)),mat('sac2','#256655',.8),bis=.025)
CD=dict(cam=(.5,-4.3,1.35),vise=(0,0,.90),f=45)
@sc
def reg0():
    p=rando(sourcils=-1);debout(p,-.35,0,-60,-6,avance=.14);tient(p,'l',(.02,-.20,1.28),(.5,-.1,1),(.85,-.5,.1),(.6,.2,-1),6,0,);p.membre('bras','r',(-.62,-.25,1.02),(-.8,.6,-.6));p.regarde((1.6,-.4,1.2),.5)
    r=dict(CD,vise=(.25,0,.86));N(r,((-1.9,3.2,1.,'f'),),trou=lambda c:min(3,max(0,(c.x-.55+.12*math.sin(c.y*2.1))*7)) if c.x>.5 else 0);return r
def tente():
    c=mat('tente','#F47B20',.8);A=[(-.95,0,0),(.95,0,0),(0,0,1.25),(-.95,1.9,0),(.95,1.9,0),(0,1.9,1.25)];o=objet('tente',A,[[0,2,5,3],[1,4,5,2],[3,5,4]],c,0);m=o.modifiers.new('s','SOLIDIFY');m.thickness=.015
    for s in(-1,1):o=objet('pan',[(s*.95,0,0),(0,0,1.25),(s*.52,-.06,0)],[[0,1,2]],mat('tente2','#D9641A',.8),0);m=o.modifiers.new('s','SOLIDIFY');m.thickness=.012
@sc
def reg1():
    tente();p=rando();assis(p,-.02,.42,12,genou=.4,pied=.44,pench=22);[tient(p,c,p.pos('calf_'+c)+V((-s*.05,-.10,-.06)),(-s,-.2,-.3),(0,1,0),(s,.3,-.3),18) for c,s in(('l',1),('r',-1))];p.regarde((.3,-3,.7),.4);r=dict(cam=(.7,-3.4,1.0),vise=(0,.3,.58),f=56,nuit=1);return N(r)
@sc
def per0():
    p=rando();sac((0,.03,.10));assis(p,0,0,32,siege=.17,pied=.50,pench=8);h=p.pos('head');bpy.ops.mesh.primitive_cylinder_add(radius=.036,depth=.20,vertices=40);b=bpy.context.object;b.data.materials.append(transp('gourde','#3FA9F5',.9));m=b.modifiers.new('b','BEVEL');m.width=.015;m.segments=4;b.data.shade_smooth()
    f=(p.arm.matrix_world.to_3x3()@V((0,-1,0)));q=h+f*.20+V((0,0,.02));tient(p,'r',q+V((-.075,-.02,-.10)),(.25,-.3,.9),(.95,.25,0),(-.8,-.2,-.6),42,30);b.matrix_world=M.Translation(q+V((-.0,0,.005)))@(-f+V((0,0,.45))).to_track_quat('Z','Y').to_matrix().to_4x4();k=p.pos('calf_l');tient(p,'l',k+V((-.03,-.02,.10)),(.1,-.8,-.5),(0,-.2,-1),(1,.3,0),20);p.tourne('head','x',-14)
    return N(dict(cam=(.4,-3.3,1.1),vise=(.05,-.1,.52),f=56))
@sc
def per1():
    p=rando();debout(p,0,0,-30,3);h=p.pos('head');tient(p,'l',h+V((.135,-.03,-.05)),(-.15,-.05,1),(-1,.1,-.1),(.8,-.3,-1),30,20);tel_main(p,'l',1.15);p.regarde((-1.5,-4,1.5),.4);return N(dict(CD,vise=(.25,0,.92)))
@sc
def per2():
    p=rando(bouche='sourire');sac((0,.03,.10));assis(p,0,0,25,siege=.17,pied=.48,pench=16);[tient(p,c,p.pos('calf_'+c)+V((-s*.04,-.09,.02)),(-s,-.5,-.2),(0,.6,-.8),(s,.3,-.3),22) for c,s in(('l',1),('r',-1))];p.regarde((.6,-3,1.2),.4);return N(dict(cam=(.4,-3.6,1.2),vise=(.1,-.1,.55),f=52))
@sc
def per3():
    p=rando(haut='#F47B20');sac((0,.03,.10));assis(p,0,0,-28,siege=.17,pied=.42,pench=26);[tient(p,c,p.pos('calf_'+c)+V((-s*.05,-.10,-.04)),(-s,-.3,-.3),(0,1,0),(s,.3,-.3),18) for c,s in(('l',1),('r',-1))];p.regarde((-.8,-3,.7),.4)
    boule((.95,.35,.30),.55,'#7C86A0',(1,.9,1.05),.10,3,.95);boule((1.35,-.05,.12),.26,'#8A93AC',(1.1,1,.8),.1,5,.95);b=mat('bonnet','#E8323F',.95,0,.05)
    return N(dict(cam=(.2,-3.4,1.15),vise=(.25,.0,.52),f=52,nuit=1))
@sc
def per4():
    p=rando();debout(p,.40,0,-20,3);h=p.pos('head');f=p.arm.matrix_world.to_3x3()@V((0,-1,0));q=h+f*.155+V((0,0,-.0));tient(p,'r',q+V((-.10,-.015,-.075)),(.75,-.1,.65),(.5,.6,-.2),(-.7,-.1,-1),45,30);bpy.ops.mesh.primitive_cylinder_add(radius=.016,depth=.07,vertices=24,location=q);s_=bpy.context.object;s_.rotation_euler=f.to_track_quat('Z','Y').to_euler();s_.data.materials.append(mat('sifflet','#FFC21A',.4))
    a=p.pos('upperarm_l');tient(p,'l',(a.x+.18,a.y-.12,a.z+.42),(.15,0,1),(-.3,-1,0),(1,0,-.3),6,0,)
    o=objet('tissu',[(x/10-1.15,-y/10+.45,.02+.015*math.sin(x*1.1)*math.cos(y*.9)) for y in range(8) for x in range(10)],[[y*10+x,y*10+x+1,y*10+x+11,y*10+x+10] for y in range(7) for x in range(9)],mat('rouge','#E8323F',.85));m=o.modifiers.new('s','SOLIDIFY');m.thickness=.012;m=o.modifiers.new('u','SUBSURF');m.render_levels=2
    return N(dict(CD,cam=(.0,-4.2,1.6),vise=(.0,0,1.02),f=40))
@sc
def cab4():
    p=rando(yeux=0,bouche='sourire');allonge(p);p.arm.matrix_world=M.Translation((.0,.05,.16))@p.arm.matrix_world;p.maj()
    for c,s in(('l',1),('r',-1)):tient(p,c,V((p.pos('spine_02').x,s*-.0+(.07 if p.pos('upperarm_'+c).y>0 else -.05),.42)),(0,-1 if p.pos('upperarm_'+c).y>0 else 1,-.1),(0,0,-1),(.2,1 if p.pos('upperarm_'+c).y>0 else -1,.2),14)
    feuilles((0,0,.0),(1.15,.42,.17),1500,t=.05);buche((-1.15,.05,1.0),(1.35,.05,.42),.04)
    for i in range(15):x=-1.1+i*.165;z=1.0-(x+1.15)/2.5*.58;buche((x,.05,z+.05),(x+.03,.85,0),.022)
    feuilles((.05,.55,0),(1.2,.30,.1),1500,lambda x,y:max(0,(1.0-(x+1.2)/2.5*.58)*(1-(y+.45)/.85)),('#3F9A53','#5AB868','#8DA648','#A9622B'),.075,3)
    return N(dict(cam=(-.5,-3.6,1.35),vise=(.02,.1,.42),f=50,nuit=1))
@sc
def feu4():
    p=rando(bouche='souffle');genoux(p,-.62,0,92,.40,cap=90);tient(p,'l',(-.02,.26,.05),(1,-.1,-.1),(0,0,-1),(-.4,1,.3),8);tient(p,'r',(-.02,-.26,.05),(1,.1,-.1),(0,0,-1),(-.4,-1,.3),8);p.regarde((.62,0,.10),.4);feu((.62,-.02,0),1.);[boule((.62+math.cos(a)*.33,-.02+math.sin(a)*.33,.03),.075,'#8A93AC',(1,1,.75),.12,i,.95) for i,a in enumerate([k*math.pi/5 for k in range(10)])];return N(dict(cam=(.4,-3.1,1.05),vise=(-.02,0,.36),f=56),c='#7D9A55',pts=1 and None) if 0 else N(dict(cam=(.4,-3.1,1.05),vise=(-.02,0,.36),f=56))
@sc
def feu5():
    p=rando();genoux(p,-.42,.05,60,.46,cap=90);tient(p,'r',(.30,-.10,.17),(1,.1,-.12),(0,0,-1),(-.3,-1,.2),4);p.membre('bras','l',(-.02,.22,.30),(-.4,1,.2));p.regarde((.45,-.05,.05),.4);boule((.45,-.05,.005),.26,'#3A3D48',(1,1,.18),.2,4,.95);[buche((.45+math.cos(a)*.20,-.05+math.sin(a)*.2,.04),(.45+math.cos(a+2.6)*.10,-.05+math.sin(a+2.6)*.1,.06),.015,'#23242B','#3A3D48') for a in(0,1.3,2.9,4.4)];[boule((.45+math.cos(a)*.35,-.05+math.sin(a)*.35,.03),.075,'#8A93AC',(1,1,.75),.12,i,.95) for i,a in enumerate([k*math.pi/5 for k in range(10)])]
    boite('seau',(.01,.01,.01),(0,0,-1),mat('x','#000000'));bpy.ops.mesh.primitive_cone_add(radius1=.11,radius2=.145,depth=.25,vertices=48,location=(.92,.22,.125));o=bpy.context.object;o.data.materials.append(mat('seau','#3FA9F5',.4));o.data.shade_smooth();return N(dict(cam=(.4,-3.0,1.15),vise=(.08,0,.42),f=56))
@sc
def pec3():
    p=rando();buche((-.75,.05,.17),(.35,.05,.17),.15);assis(p,-.15,.0,48,siege=.32,pied=.44,pench=14);a=V((.30,-.42,.72));d=V((1,-.12,.62)).normalized();tient(p,'r',a+V((-.16,-.03,-.04)),(.75,.2,.5),(.3,.6,-.5),(-.4,-.6,-1),58,30);tient(p,'l',a+d*.22+V((-.08,.10,-.03)),(.7,-.4,.4),(.3,-.7,-.5),(.3,.6,-1),58,30);e=a+d*1.35;tube('canne',[a-d*.18,a+d*.6,e],[.014,.010,.005],mat('canne','#B9793F',.6));tube('fil',[e,(e.x+.02,e.y,.4),(e.x+.02,e.y,-.0)],.0025,mat('fil','#FFFFFF',.4));boule((e.x+.02,e.y,.02),.04,'#E8323F',(1,1,1.2),0,1,.4)
    p.regarde((e.x,e.y,0),.4);r=dict(cam=(.6,-4.2,1.35),vise=(.42,-.1,.68),f=52,soir=1);N(r,((-1.7,2.6,1.,'f'),(1.9,5,1.,'s')),trou=lambda c:.35 if c.x>.72+.15*math.sin(c.y*1.5) else 0);boite('eau',(16,30,.02),(8.6,0,-.10),mat('eaul','#3F9BD8',.12,0,.6),bis=0);return r
@sc
def cou0():
    p=rando();debout(p,-.25,0,62,2,avance=.05);a=p.pos('upperarm_l');f=p.arm.matrix_world.to_3x3()@V((0,-1,0));tient(p,'l',a+f*.50+V((0,0,0)),f,(0,0,-1),(0,.6,-1),5,0);p.regarde(a+f*2,.3);return N(dict(CD,vise=(.15,0,.90)))
def couteau(p,c,deb,d,n=V((0,0,1))):
    """Couteau tenu dans la main c : d = direction de la lame, n = côté du dos."""
    d=V(d).normalized();n=(V(n)-d*V(n).dot(d)).normalized();l=d.cross(n);R=M((d,l,n)).transposed().to_4x4();T=M.Translation(deb)@R
    o=boite('manche',(.115,.022,.030),(0,0,0),mat('manche','#8A4B24',.5),bis=.009);o.matrix_world=T@M.Translation((-.0,0,0))
    pf=[(0,.013),(.08,.013),(.115,.004),(.10,-.008),(.06,-.013),(0,-.013)];vs=[(x+.057,s*(.0012 if z>-.012 else .0003),z) for s in(1,-1) for x,z in pf];q=objet('lame',vs,[[0,1,2,3,4,5],[11,10,9,8,7,6]]+[[i,(i+1)%6,(i+1)%6+6,i+6] for i in range(6)],mat('acier','#DCE5F5',.25,0,.9),0);q.matrix_world=T
@sc
def cou1():
    p=rando();buche((-.6,.12,.20),(.55,.12,.20),.19);assis(p,0,.05,42,siege=.39,pied=.46,pench=26,ecart=.16);f=p.arm.matrix_world.to_3x3()@V((0,-1,0));g_=p.arm.matrix_world.to_3x3()@V((1,0,0));q=(p.pos('calf_l')+p.pos('calf_r'))/2+f*.16+V((0,0,.12));d=(f+V((0,0,-.25))).normalized();b0=q-d*.10+g_*.02;buche(b0,b0+d*.52,.014,'#A9693A');tient(p,'l',b0+V((0,0,.0))+g_*.05-f*.09,(f*.6-g_*.7),(-g_*.5-f*.3+V((0,0,-.8))),(g_+V((0,0,-.5))),58,30);k=b0+d*.17+V((0,0,.030))-g_*.04;tient(p,'r',k-g_*.085-f*.03,(g_*.8+f*.45),(f*.3+V((0,0,-1))),(-g_+V((0,0,-.5))),60,30);couteau(p,'r',k,(g_*.75+f*.65),V((0,0,1))-f);p.regarde(b0+d*.25,.5)
    return N(dict(cam=(.9,-3.0,1.25),vise=(.12,-.15,.66),f=56))
@sc
def tiq0():
    p=Perso('p',bas='#3FA9F5',haut='#F2C3A2',peau='#F2C3A2',torse_nu=1,short=1,chaussures='',bouche='');debout(p,0,0,0,ecart=.12)
    for c,s in(('l',1),('r',-1)):p.membre('bras',c,(s*.44,-.02,.88),(s,.6,0));p.main(c,(s*.25,-.1,-1),(-s,0,0),12)
    n=lambda x,z:V((x,-.12,z));return dict(cam=(.95,-4.3,1.15),vise=(.66,0,.90),f=47,pts=dict(cuir=p.pos('head',1)+V((0,-.1,-.04)),ais1=p.pos('upperarm_l')+V((-.0,-.06,-.09)),ais2=p.pos('upperarm_r')+V((0,-.06,-.09)),nombril=(0,-.12,1.06),aine1=(.09,-.1,.88),genou=p.pos('calf_r')+V((0,-.05,0)),genou2=p.pos('calf_l')+V((0,-.05,0))))
def mordu(**k):
    v=allonge(victime(yeux=1,sourcils=-1,**k));m=v.pos('calf_r').lerp(v.pos('foot_r'),.55);return v,m
@sc
def vip0():
    v,m=mordu();p=sauveur();genoux(p,.02,.52,40,.50);tient(p,'l',v.pos('upperarm_l')+V((.02,.10,.17)),(-.5,-.8,-.4),(0,-.2,-1),(1,.3,.2),16);tient(p,'r',(-.36,.02,.33),(.4,-.9,-.3),(0,0,-1),(-1,.3,.3),10);p.regarde(v.pos('head')+V((0,-.1,.1)),.5)
    pts=[V((.70+.10*i,-.66-.08*math.sin(i*1.25),.028)) for i in range(9)];tube('serpent',pts,[.034,.030,.034,.036,.036,.034,.028,.018,.006],mat('serpent','#8A6B45',.6));boule(pts[0]+V((-.02,-.0,.01)),.046,'#7A5C38',(1.25,.95,.65),0,1,.5);[boule(q+V((0,0,.026)),.02,'#3A2A1A',(1.1,1.1,.5),0,1,.6) for q in pts[1:7]];return N(dict(cam=(-.6,-3.7,1.5),vise=(.25,0,.40),f=50,pts=dict(m=m)))
@sc
def vip1():
    v,m=mordu();p=sauveur();genoux(p,.0,.52,14,.50);h=p.pos('head');tient(p,'l',h+V((.13,-.03,-.05)),(-.15,-.05,1),(-1,.1,-.1),(.8,-.3,-1),30,20);tel_main(p,'l',1.15);tient(p,'r',(-.24,.12,.36),(.1,-1,-.3),(0,0,-1),(-1,.3,.3),10);p.regarde((-.5,-1.5,.5),.5);return N(dict(cam=(-.6,-3.6,1.4),vise=(.10,.05,.58),f=50))
@sc
def vip3():
    v,m=mordu();c='#F4F6FB'
    for s in(-1,1):boite('at',(.62,.02,.10),(v.pos('calf_r').x+.18,v.pos('calf_r').y+s*.095,.075),mat('attelle','#D9A05B',.7),bis=.008)
    for a in(.12,.45,.78):bande(v,'calf_r',a,a+.10,c,.020,[v.bas])
    sac((-.62,.10,.02)) if 0 else None;p=sauveur();genoux(p,.62,.55,60,.49);k=v.pos('calf_r').lerp(v.pos('foot_r'),.45);tient(p,'l',k+V((.11,.15,.16)),(-.2,-1,-.4),(0,0,-1),(1,.3,.3),16);tient(p,'r',k+V((-.13,.15,.16)),(.2,-1,-.4),(0,0,-1),(-1,.3,.3),16);p.regarde(k);return N(dict(cam=(.4,-3.3,1.5),vise=(.10,.05,.38),f=50,pts=dict(m=k)))
@sc
def heu0():
    p=rando();debout(p,-.30,0,62,0);a=p.pos('upperarm_l');f=p.arm.matrix_world.to_3x3()@V((0,-1,0));g_=p.arm.matrix_world.to_3x3()@V((1,0,0));tient(p,'l',a+f*.50+V((0,0,.10))-g_*.02,(-g_),(-f),(g_*.4+V((0,0,-1))),3,-8);p.regarde(a+f*3+V((0,0,.6)),.3);return N(dict(CD,vise=(.15,0,.90),soir=1))
# ---------------------------------------------------------------- mains seules, à placer dans les dessins
def seule(c,doigts,paume,pli,pouce,plis=None,haut='#FFC21A',pole=None,vers=None,zoom=.30,ecart=0):
    p=Perso('p',haut=haut);p.place(0,0,.93);e=p.pos('upperarm_'+c);s=1 if c=='l' else -1;d=V(vers or doigts).normalized();p.membre('bras',c,e+d*.5,pole or(0,1,-.4));p.main(c,doigts,paume,pli,pouce,ecart,plis);h=p.pos('hand_'+c);a=p.pos('lowerarm_'+c);return p,h,a
def cadre(h,dx,dz=0,f=50,**k):return dict(cam=(h.x+dx,h.y-.9,h.z+dz+.10),vise=(h.x+dx,h.y,h.z+dz),f=f,sol=None,**k)
@sc
def mpince():
    p,h,a=seule('r',(-.95,-.2,-.2),(.1,-.25,-1),50,42,[34,44,56,64]);return cadre(h,.04)
@sc
def mtient():
    p,h,a=seule('r',(-.9,-.4,.1),(.1,-.5,-.9),66,40);return cadre(h,.04)
@sc
def mplate():
    p,h,a=seule('l',(1,-.03,0),(0,-1,.05),2,-4,vers=(1,0,0),ecart=-15);return cadre(h,.03,f=46)
@sc
def mdessus():
    p,h,a=seule('l',(1,-.1,-.25),(0,.1,-1),6,0,vers=(1,-.1,-.1));return cadre(h,.0)
@sc
def mrelief():
    p,h,a=seule('r',(-1,-.2,.05),(0,-.2,1),10,10,haut='#5AA9E6');return cadre(h,.04)
@sc
def cou2():r=cou1();r.update(cam=(.75,-1.9,1.35),vise=(.20,-.36,.60),f=86);return r
@sc
def cou4():
    p=rando();debout(p,-.72,0,90,8);q=Perso('q',haut='#5AA9E6',bas='#59647F',cheveux='#7A431C',peau='#F2C3A2');debout(q,.72,0,-90,8);c=V((0,-.06,1.06))
    tient(p,'r',c+V((-.20,.02,.035)),(1,-.05,-.12),(0,.35,-1),(-.3,-1,-1),30,30);couteau(p,'r',c+V((.055,0,0)),(-1,0,0));tient(q,'l',c+V((.225,-.01,-.055)),(-1,-.1,.12),(0,0,1),(.3,-1,-1),12,12);return N(dict(cam=(.02,-1.35,1.32),vise=(.0,0,1.05),f=54),())
@sc
def eau3():
    p=rando();genoux(p,-.45,.05,72,.46,cap=90);q=V((.30,-.12,.13));tient(p,'r',q,(1,.05,-.15),(0,0,-1),(-.3,-1,.2),8);p.membre('bras','l',(-.02,.22,.12),(-.4,1,.2));p.main('l',(1,-.1,-.1),(0,0,-1),8);p.regarde((.45,-.1,.05),.4)
    o=objet('tissu',[(q.x+.02+x*.035,q.y-.14+y*.035,.105+.012*math.sin(x*1.4+y)) for y in range(9) for x in range(9)],[[y*9+x,y*9+x+1,y*9+x+10,y*9+x+9] for y in range(8) for x in range(8)],mat('tissu','#FFFFFF',.9));m=o.modifiers.new('s','SOLIDIFY');m.thickness=.008;m=o.modifiers.new('u','SUBSURF');m.render_levels=2
    R=random.Random(4);V_=[];F=[]
    for i in range(1500):
        x,y=R.uniform(.12,1.5),R.uniform(-.75,.8);h=R.uniform(.07,.15)
        if abs(x-.46)<.2 and abs(y+.12)<.2:h*=.5
        a=R.uniform(0,3.1);w=.006;k=len(V_);l=R.uniform(-.05,.05);V_+=[(x-w*math.cos(a),y-w*math.sin(a),0),(x+w*math.cos(a),y+w*math.sin(a),0),(x+l,y+l,h)];F.append([k,k+1,k+2])
        if i%14==0 and x>.75:boule((x+l,y+l,h),.009,'#DDF3FF',(1,1,1),0,1,.05)
    objet('brins',V_,F,mat('brin','#3F9A53',.8));return N(dict(cam=(.5,-2.7,1.0),vise=(.12,0,.38),f=56))
def tique(v,q,n,k=1.):
    B=n.to_track_quat('Z','Y').to_matrix();T=[]
    def b(p,r,c,e):o=boule((0,0,0),r*k,c,e,0,1,.35);o.matrix_world=M.Translation(q+B@V(p)*k)@B.to_4x4();T.append(o)
    b((0,0,.013),.0085,'#5A2E1A',(1,1.15,.9));b((0,0,.0035),.0042,'#2E150A',(1,1,1))
    for s in(-1,1):
        for i in range(4):y=(i-1.5)*.0032;T.append(tube('pat',[q+B@V((s*.004,y,.006))*k,q+B@V((s*.011,y*2.0,.010))*k,q+B@V((s*.016,y*3.0,.0005))*k],.0011*k,mat('patte','#2E150A',.5)))
    return T
def peau_plan(pr=.55,**k):v=bras_plan(0);q,n=dessus(v,v.a.lerp(v.w,pr));return v,q,n
@sc
def tiq1():
    v,q,n=peau_plan();tique(v,q,n);B=n.to_track_quat('Z','Y').to_matrix();m=mat('outil','#2BD98C',.35,0,.5);d=V((1,-.10,.42)).normalized();a=q+n*.0045
    for s in(-1,1):tube('dent',[a+V((-.012,0,0))+B@V((0,s*.0035,0)),a+V((.006,0,.001))+B@V((0,s*.0048,0)),a+d*.022],.0021,m)
    tube('outil',[a+d*.020,a+d*.07,a+d*.13],[.004,.0055,.0055],m);p=sauveur();genoux(p,q.x+.42,q.y+.40,60,.50,cap=20);h=a+d*.105;tient(p,'r',h+V((.075,.045,.045)),(-.8,-.45,-.35),(-.2,.0,-1),(.2,.9,.6),48,40);[setattr(o,'hide_render',True) for o in p.obs if o not in(p.haut,p.peau)]
    return dict(cam=(q.x+.05,q.y-.42,.34),vise=(q.x+.035,q.y,q.z+.015),f=74,sol=None,pts=dict(t=q))
@sc
def tiq2():
    v,q,n=peau_plan();T=tique(v,q,n);B=n.to_track_quat('Z','Y').to_matrix();m=mat('outil','#2BD98C',.35,0,.5);a=q+n*.0045;d=V((1,0,.45)).normalized()
    for s in(-1,1):T.append(tube('dent',[a+V((-.012,0,0))+B@V((0,s*.0035,0)),a+V((.006,0,.001))+B@V((0,s*.0048,0)),a+d*.022],.0021,m))
    T.append(tube('outil',[a+d*.020,a+d*.07,a+d*.13],[.004,.0055,.0055],m));O=[o.matrix_world.copy() for o in T]
    def pose(g,h):
        def f():
            R=M.Translation(q+n*h)@M.Rotation(math.radians(g),4,n)@M.Translation(-q)
            for o,w in zip(T,O):o.matrix_world=R@w
        return f
    return dict(cam=(q.x+.05,q.y-.42,.34),vise=(q.x+.0,q.y,q.z+.02),f=74,sol=None,pts=dict(t=q),images=[pose(0,0),pose(-25,.001),pose(-50,.003),pose(-75,.008),pose(-100,.022)])
@sc
def tiq3():
    v,q,n=peau_plan();patch(v,q,.0035,'#D8404A',.0008);patch(v,q,.012,'#F2A79A',.0003,rough=.5);p=sauveur();genoux(p,q.x+.30,q.y+.42,62,.50,cap=12);B=n.to_track_quat('Z','Y').to_matrix();o=boite('comp',(.045,.045,.010),(0,0,0),mat('comp','#FFFFFF',.95),bis=.004);o.matrix_world=M.Translation(q+V((.052,.012,.022)))@M.Rotation(.35,4,'Y');tient(p,'r',q+V((.125,.075,.075)),(-.72,-.5,-.45),(-.2,.0,-1),(.2,.9,.6),30,28);[setattr(o,'hide_render',True) for o in p.obs if o not in(p.haut,p.peau)]
    return dict(cam=(q.x+.05,q.y-.45,.36),vise=(q.x+.05,q.y,q.z+.02),f=62,sol=None,pts=dict(t=q))
@sc
def tiq4():
    v,q,n=peau_plan(.5);patch(v,q,.040,'#E9806F',.0004,rough=.55);patch(v,q,.026,'#F3BBA2',.0007,rough=.55);patch(v,q,.009,'#DE6A5C',.0010,rough=.55);return dict(cam=(q.x+.05,q.y-.5,.44),vise=(q.x+.07,q.y,q.z),f=56,sol=None,pts=dict(t=q))
@sc
def vip2():
    v=bras_eau(0);c,n,_=patch(v,v.pl,.045,'#EFA08C',.0010,rough=.5,ov=.8);[patch(v,v.pl+V((s*.007,0,.002*s)),.0032,'#9A1420',.0018,rough=.3) for s in(-1,1)];bande(v,'lowerarm_l',.84,.96,'#26314F',.005,[v.peau]);q=v.a.lerp(v.w,.90);n=V((0,-1,.22)).normalized();h=dessus(v,q,n)
    for r_,e,cc in((.023,.0100,'#FFC21A'),(.018,.0106,'#FFFFFF')):bpy.ops.mesh.primitive_cylinder_add(radius=r_,depth=.012,vertices=48,location=h[0]+n*e);o=bpy.context.object;o.rotation_euler=n.to_track_quat('Z','Y').to_euler();o.data.materials.append(mat('mo'+cc,cc,.3,0,.5))
    bande(v,'ring_01_l',.45,.62,'#FFC21A',.0016,[v.peau],.2,.016);r=cam_eau(v);r['pts'].update(montre=q,bague=v.pos('ring_01_l'));return r
@sc
def car4():
    p=rando();debout(p,-.10,0,-14,3);f=p.arm.matrix_world.to_3x3()@V((0,-1,0));g_=p.arm.matrix_world.to_3x3()@V((1,0,0));q=p.pos('spine_02')+f*.36+V((0,0,.06));u=(f*.8+V((0,0,.45))).normalized();n=(V((0,0,1))-u*u.z).normalized()
    B=M((g_,u,n)).transposed().to_4x4();T=M.Translation(q)@B;o=boite('pl',(.105,.18,.010),(0,0,0),transp('plaq','#DDF1FF',.75),bis=.005);o.matrix_world=T
    for r_,z,c in((.044,.008,'#FFC21A'),(.037,.012,'#FFFFFF')):bpy.ops.mesh.primitive_cylinder_add(radius=r_,depth=.008,vertices=64);o=bpy.context.object;o.data.materials.append(mat('bo'+c,c,.4));o.matrix_world=T@M.Translation((0,-.025,z))
    for s,c in((1,'#E8323F'),(-1,'#59647F')):o=objet('aig',[(-.007,-.025,.018),(.007,-.025,.018),(0,-.025+s*.031,.018)],[[0,1,2] if s>0 else [1,0,2]],mat('aig'+c,c,.4),0);o.matrix_world=T
    for c,s in(('l',1),('r',-1)):tient(p,c,q+g_*s*.085-f*.085-V((0,0,.055)),(f*.85-g_*s*.35+V((0,0,.35))),(V((0,0,1))-g_*s*.5),(g_*s-V((0,0,1))),22,20)
    p.regarde(q+f*3+V((0,0,.3)),.3);return N(dict(cam=(.45,-1.95,2.05),vise=(.08,-.15,1.27),f=46),((-1.7,3.6,1.,'f'),(2.2,4.8,1.1,'s')))
if __name__=='__main__':
    a=sys.argv[1:];q=[n for n in(a or S) if n in S];essai(q,S)
    from PIL import Image
    C=4;T=Image.new('RGB',(480*min(C,len(q)),300*((len(q)+C-1)//C)),'#7cc4ee')
    for k,n in enumerate(q):
        m=Image.open(f'/home/claude/atelier/out/{n}_0.png');T.paste(m,(480*(k%C),300*(k//C)),m)
    T.save('/tmp/d.png')
