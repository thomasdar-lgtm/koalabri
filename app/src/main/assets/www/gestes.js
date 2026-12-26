'use strict';
/* Gestes de secours : un dessin par étape, 320 × 200, avec de vrais personnages articulés.
   Jaune = le sauveteur (toi). Bleu = la victime. Les mouvements sont animés par les classes m-*. */
const GE = (() => {
  const K='#0A1230', Y='#FFC629', YO='#D9960F', R='#FF4F5E', B='#5DB7F2', G='#3FE0B5', W='#FFFFFF', PA='#2E4E9C', BL='#8CBBEA', GRI='#6E7A9C', PO='#EDB48E', PV='#F5CBAA', HA='#3A2418', HV='#7A4A22', SG='#D3202F';
  const f1=(n)=>Math.round(n*10)/10;
  const p=(d,f,s=K,w=2.6,x='')=>`<path d="${d}" fill="${f}" stroke="${s}" stroke-width="${w}" stroke-linejoin="round" stroke-linecap="round" ${x}/>`;
  const l=(d,c=K,w=2.6,x='')=>`<path d="${d}" fill="none" stroke="${c}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round" ${x}/>`;
  const r=(x,y,w,h,f,q=4,s=K,k=2.6)=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${q}" fill="${f}" stroke="${s}" stroke-width="${k}"/>`;
  const c=(x,y,q,f,s=K,k=2.6)=>`<circle cx="${x}" cy="${y}" r="${q}" fill="${f}" stroke="${s}" stroke-width="${k}"/>`;
  const el=(x,y,a,b,f,o=1)=>`<ellipse cx="${x}" cy="${y}" rx="${a}" ry="${b}" fill="${f}" opacity="${o}"/>`;
  const t=(x,y,s,z=15,f=W,a='middle')=>`<text x="${x}" y="${y}" fill="${f}" font-size="${z}" font-weight="900" text-anchor="${a}" stroke="${K}" stroke-width="3.500" paint-order="stroke" stroke-linejoin="round">${s}</text>`;
  const g=(x,y,h,a=0,s=1,sy=s)=>`<g transform="translate(${f1(x)} ${f1(y)}) rotate(${a}) scale(${s} ${sy})">${h}</g>`;
  const m=(k,h)=>`<g class="m-${k}">${h}</g>`;
  /* Membre effilé : contour, couleur, ombre portée du dessous */
  const seg=(x1,y1,r1,x2,y2,r2)=>{const a=Math.atan2(y2-y1,x2-x1),s=Math.sin(a),k=Math.cos(a),P=(x,y,q,e)=>`${f1(x-s*q*e)} ${f1(y+k*q*e)}`;return `M${P(x1,y1,r1,1)}L${P(x2,y2,r2,1)}A${r2} ${r2} 0 0 0 ${P(x2,y2,r2,-1)}L${P(x1,y1,r1,-1)}A${r1} ${r1} 0 0 0 ${P(x1,y1,r1,1)}Z`;};
  /* Chaîne de points [x,y,rayon] peinte d'un seul tenant */
  const chaine=(pts,f,om=1)=>{let d='';for(let i=1;i<pts.length;i++)d+=seg(...pts[i-1],...pts[i]);
    let o='';if(om)for(let i=1;i<pts.length;i++){const [a,b,q]=pts[i-1],[u,v,w]=pts[i],e=(u<a?-1:1)*(Math.abs(u-a)<3?0:1),n=Math.hypot(u-a,v-b)||1,X=-(v-b)/n*e,Z=(u-a)/n*e,S=Math.abs(u-a)<3?.45:1;o+=l(`M${f1(a+X*q*.5+(S<1?q*.45:0))} ${f1(b+Z*q*.5)}L${f1(u+X*w*.5+(S<1?w*.45:0))} ${f1(v+Z*w*.5)}`,K,(q+w)*.36);}
    return p(d,f,K,5.2)+`<path d="${d}" fill="${f}"/>`+(o?`<g opacity=".17">${o}</g>`:'');};
  /* Coude ou genou placé tout seul : e = sens de pliure */
  const plie=(x1,y1,x2,y2,a,b,e)=>{const d=Math.min(Math.hypot(x2-x1,y2-y1),a+b-.1),n=Math.atan2(y2-y1,x2-x1),k=Math.acos(Math.max(-1,Math.min(1,(a*a+d*d-b*b)/(2*a*d))));return [x1+a*Math.cos(n+e*k),y1+a*Math.sin(n+e*k)];};
  /* Main de profil, poignet en (0,0), doigts vers +x */
  const main=(x,y,a,s=1,pe=PO,k='plate')=>g(x,y,({
    plate:p('M-3-5.500H7Q17-6 24-3.500Q27-2 24 0.500L12 2.500Q14 6 10 8Q5 8 3 5.500H-3Z',pe)+l('M13-2.200L22-1.500',K,1.200,'opacity=".5"'),
    poing:p('M-3-6H5Q15-9 17-3Q18 6 11 8.500Q4 9.500 1 6.500H-3Z',pe)+l('M9-6.500Q13-3 9 0M10 0Q14 3 9 6',K,1.400),
    talon:p('M-3-6H5Q9-6 11-2L22-9Q26-9 24.500-6L15 4Q11 8.500 5 8H-3Z',pe)+l('M13 0L21-6',K,1.200,'opacity=".5"'),
  })[k],a,s);
  const bras=(x1,y1,x2,y2,{e=1,la=33,lb=32,m:mc=Y,pe=PO,w=9,k='plate',a=null,s=1,court=0}={})=>{const [u,v]=plie(x1,y1,x2,y2,la*s,lb*s,e),an=Math.atan2(y2-v,x2-u)*180/Math.PI,q=w*s,X=u+(x2-u)*.42,Z=v+(y2-v)*.42;
    return main(x2,y2,a===null?an:a,s,pe,k)+(court?chaine([[u,v,q*.72],[x2,y2,q*.5]],pe)+chaine([[x1,y1,q],[x1+(u-x1)*.75,y1+(v-y1)*.75,q*.95]],mc):chaine([[u,v,q*.8],[x2,y2,q*.52]],pe)+chaine([[x1,y1,q],[u,v,q*.88],[X,Z,q*.8]],mc));};
  const pied2=(x,y)=>chaine([[x,y,8],[x+15,y,6.5]],'#22315F',0);
  const pied=(h)=>g(16,20,h,0,.9);
  const bulle2=(x,y,w,a,b,z=14)=>r(x,y,w,z*2+18,W,11)+`<text x="${x+w/2}" y="${y+z+7}" font-size="${z}" font-weight="900" text-anchor="middle" fill="${K}">${a}</text><text x="${x+w/2}" y="${y+z*2+9}" font-size="${z}" font-weight="900" text-anchor="middle" fill="${K}">${b}</text>`;
  const chaussure=(x,y,a,s=1,f='#22315F')=>g(x,y,p('M-7-7H5L17 0Q21 4 20 7H-7Z',f)+l('M-7 7H20',W,2.200),a,s);
  const jambe=(x1,y1,x2,y2,{e=1,la=45,lb=44,f=PA,w=13,a=0,s=1,sh=1}={})=>{const [u,v]=plie(x1,y1,x2,y2,la*s,lb*s,e);return (sh?chaussure(x2,y2,a,s):'')+chaine([[x1,y1,w*s],[u,v,w*.82*s],[x2,y2,w*.6*s]],f);};
  /* Tête de profil regardant à droite. o = yeux (1 ouverts, 0 fermés), b = bouche (0 fermée, 1 ouverte) */
  const profil=(x,y,a=0,{s=1,pe=PO,ch=HA,o=1,b=0,d=1,long=0,mal=0}={})=>g(x,y,
    (long?p('M-14-6Q-25 6-19 24Q-12 28-5 20L-4 4Z',ch):'')+
    p('M-15 2C-17-14-6-20 4-18C13-17 16-10 15.500-4L20.500 4Q20.500 6.500 16.500 6.800L'+(b?'16.500 9L12 10.500L15.500 13.500':'17.500 9.500L15.500 11')+'L16 14Q15 19.500 8 19.500L2 18.500Q-3 17-5 14Q-14 12-15 2Z',pe)+
    p('M-4 8Q-8 14-13 11Q-20 2-17-9Q-12-23 3-22Q16-21 17-10Q10-14 3-10Q0-7-1 0Q-2 4-4 8Z',ch)+
    p('M-5 2Q-6-4-1-3.500Q3-2 1 3Q-1 7-3.500 5Z',pe,K,2)+
    (o?el(10.500,-1.500,1.900,2.700,K)+l(mal?'M7-8L13-5':'M7-7.500Q10-9 13.500-7',K,2.200):l('M8-1Q10.500 1.500 13-1',K,2)+l('M7-7Q10-8 13-6.500',K,2))+
    (b?'':l('M11.500 11.500Q14 12.500 15.500 11',K,1.800))+el(7,6,3,2,R,.25),a,s*d,s);
  /* Tête de face */
  const face=(x,y,a=0,{s=1,pe=PO,ch=HA,o=1,b='',long=0}={})=>g(x,y,(long?p('M-19-6Q-24 18-15 24H15Q24 18 19-6Z',ch):'')+c(-17,2,4.500,pe)+c(17,2,4.500,pe)+p('M-17-4Q-17-20 0-20T17-4V4Q16 21 0 21T-17 4Z',pe)+p('M-18 0Q-21-24 0-24T18 0Q15-10 6-12Q-6-9-11-12Q-16-9-18 0Z',ch)+
    (o?el(-7,1,2,2.800,K)+el(7,1,2,2.800,K):l('M-10 1Q-7 3.500-4 1M4 1Q7 3.500 10 1',K,2))+l('M-11-5Q-7-7.500-3.500-5M3.500-5Q7-7.500 11-5',K,2)+l('M0 3Q2.500 7 0 8',K,1.600)+(b||l('M-5 13Q0 16 5 13',K,2))+el(-10,8,3.500,2.200,R,.22)+el(10,8,3.500,2.200,R,.22),a,s);
  const cou=(x1,y1,x2,y2,pe=PO,q=7)=>chaine([[x1,y1,q],[x2,y2,q]],pe,0);
  /* Repères */
  const fl=(x1,y1,x2,y2,k=G,w=6)=>{const a=Math.atan2(y2-y1,x2-x1),q=13,X=x2-Math.cos(a)*q*.8,Z=y2-Math.sin(a)*q*.8,u=(e)=>`${f1(x2-q*1.25*Math.cos(a+e))} ${f1(y2-q*1.25*Math.sin(a+e))}`;return l(`M${x1} ${y1}L${f1(X)} ${f1(Z)}`,K,w+5)+p(`M${x2} ${y2}L${u(.55)}L${u(-.55)}Z`,k,K,5)+l(`M${x1} ${y1}L${f1(X)} ${f1(Z)}`,k,w)+`<path d="M${x2} ${y2}L${u(.55)}L${u(-.55)}Z" fill="${k}"/>`;};
  const arc=(d,x,y,a,k=G)=>l(d,K,11)+g(x,y,p('M9 0L-7-9V9Z',k,K,5),a)+l(d,k,6)+g(x,y,`<path d="M9 0L-7-9V9Z" fill="${k}"/>`,a);
  const bulle=(x,y,w,h,s,z=17,f=W,co=K)=>r(x,y,w,h,f,11)+`<text x="${x+w/2}" y="${y+h/2+z*.36}" font-size="${z}" font-weight="900" text-anchor="middle" fill="${co}">${s}</text>`;
  const tel=(x,y,a=0,s=1)=>g(x,y,r(-11,-20,22,40,'#25345F',5)+r(-8,-15,16,27,G,2,K,1.500)+`<text y="3" font-size="9.500" font-weight="900" text-anchor="middle" fill="${K}">112</text>`,a,s);
  const onde=(x,y,a=0,k=W)=>g(x,y,m('clin',l('M0-7Q5 0 0 7M7-12Q15 0 7 12',k,3)),a);
  const loupe=(x,y,q,h,id)=>`<defs><clipPath id="${id}"><circle cx="${x}" cy="${y}" r="${q}"/></clipPath></defs><g clip-path="url(#${id})">${c(x,y,q,'#DCEBFB',K,0)}${h}</g>`+`<circle cx="${x}" cy="${y}" r="${q}" fill="none" stroke="${K}" stroke-width="8"/><circle cx="${x}" cy="${y}" r="${q}" fill="none" stroke="${W}" stroke-width="4"/>`;
  const horloge=(x,y,q,s,k=Y)=>c(x,y,q,W,K,3)+c(x,y,q-5,k,K,0)+l(`M${x} ${y}V${y-q*.55}`,K,3)+m('tour',`<g style="transform-origin:${x}px ${y}px">${l(`M${x} ${y}L${x+q*.42} ${y+q*.2}`,K,3)}</g>`)+(s?t(x,y+q+17,s,14):'');
  const sol=(y=182)=>el(160,y,150,13,'#000',.24);
  const barre=(x,y)=>c(x,y,13,R)+l(`M${x-5} ${y-5}L${x+5} ${y+5}M${x+5} ${y-5}L${x-5} ${y+5}`,W,4);
  const coche=(x,y)=>c(x,y,13,G)+l(`M${x-6} ${y}l4 5l8-9`,K,4);

  /* Victime allongée sur le dos, vue de côté, tête à gauche. th = bascule de la tête */
  const gisant=({th=-90,bo=0,enf=0,bras1=1,ch=HV,gonfle=0}={})=>{const s=enf?.8:1,X=(v)=>enf?58+(v-58)*.8:v,Z=(v)=>enf?178-(178-v)*.86:v;
    const to=chaine([[X(94),Z(162),15*s],[X(128),Z(161),15.5*s],[X(162),Z(165),13*s]],BL);
    return jambe(X(164),Z(166),X(254),Z(170),{f:GRI,e:-1,a:-82,s,w:12})+cou(X(76),Z(161),X(90),Z(161),PV,7*s)+(gonfle?m('gonfle',to):to)+profil(X(58),Z(157),th,{pe:PV,ch,o:0,b:bo,s:.98*(enf?.9:1)})+(bras1?bras(X(97),Z(166),X(152),Z(174),{e:1,la:29,lb:28,m:'#6FA3DA',pe:PV,s,w:8.5,court:1}):'');};
  /* Sauveteur à genoux derrière la victime, penché, de profil vers la gauche */
  const agenoux=({ex=130,ey=76,hx=196,hy=120,tx=106,ty=50,ta=-24}={})=>chaine([[hx,hy,15],[hx-24,168,12.5],[hx+26,174,8.5]],PA)+cou(ex-6,ey-6,tx+8,ty+14)+chaine([[ex,ey,15],[(ex+hx)/2+3,(ey+hy)/2-5,16.5],[hx,hy,15.5]],Y)+l(`M${hx-10} ${hy-13}Q${hx-14} ${hy+2} ${hx-4} ${hy+14}`,YO,4)+profil(tx,ty,ta,{d:-1});

  /* Torse vu de dessus, tête en haut : pour montrer où placer les mains */
  const torse=({x=160,nu=0,enf=0,bebe=0,bras2=1}={})=>{const f=nu?PV:BL,s=1;return g(x,0,
      face(0,-2,0,{pe:PV,ch:HV,o:0,s:bebe?1.45:1.25})+p('M-15 20H15V44H-15Z',PV)+(bras2?chaine([[-58,62,17],[-74,120,14],[-80,190,12]],nu?PV:BL)+chaine([[58,62,17],[74,120,14],[80,190,12]],nu?PV:BL):'')+
      p('M-22 36Q-62 40-66 62Q-52 110-52 210H52Q52 110 66 62Q62 40 22 36Q0 50-22 36Z',f)+(nu?l('M-34 96Q-18 104-6 95M34 96Q18 104 6 95M0 60V92M-22 122Q0 110 22 122',K,2,'opacity=".35"')+c(-28,88,3,'#D98F78',K,0)+c(28,88,3,'#D98F78',K,0):l('M-22 36Q0 56 22 36',K,2.6)+p('M-22 36Q0 50 22 36L18 42Q0 58-18 42Z','#6FA3DA',K,0)),0,s);};
  /* Main vue de dessus, poignet en bas (0,0), doigts vers le haut */
  const paume=(x,y,a=0,{s=1,pe=PO,mi=1,mc=Y,ec=1,av=1}={})=>{const d=[[-13,-34,-17*ec,-58],[-4.500,-37,-6*ec,-67],[4.500,-37,5*ec,-65],[12.500,-34,15*ec,-55]];return g(x,y,
      (av?chaine([[0,8,12],[0,62,16]],pe,0)+chaine([[0,34,15.5],[0,84,18]],mc,0):'')+chaine([[-13,-10,7],[-27,-26,6],[-31,-38,5]],pe,0)+d.map(([q,b,u,v])=>chaine([[q,b,6],[u,v,5]],pe,0)).join('')+p('M-17-34Q-20-8-12 8H12Q19-8 18-34Q0-42-17-34Z',pe)+`<path d="M-14-33Q0-39 15-33L13-26H-12Z" fill="${pe}"/>`+l('M-9-31V-26M0-32V-27M9-31V-26',K,1.600,'opacity=".45"'),a,s*mi,s);};
  const patin=(x,y,a=0)=>g(x,y,r(-19,-14,38,28,W,8)+r(-13,-9,26,18,'#BFD4EA',5,K,0)+p('M2-7L-5 1H0L-2 7L6-2H1Z',R,K,0),a);
  const cadre=(h,k='')=>`<svg class="ge ${k}" viewBox="0 0 320 200" aria-hidden="true">${h}</svg>`;

  /* Avant-bras blessé, gros plan. La plaie est à droite, le cœur à gauche */
  const membre=(pl=1)=>chaine([[-20,112,34],[150,110,29],[262,112,20]],PV)+p('M-60 70H34Q44 110 34 156H-60Z',BL)+l('M34 72Q44 110 34 154',K,3)+g(262,112,chaine([[6,-8,9],[34,-20,6.5]],PV,0)+chaine([[8,-2,9],[48,-8,6.5]],PV,0)+chaine([[8,5,9],[48,5,6.5]],PV,0)+chaine([[6,12,9],[40,17,6]],PV,0)+chaine([[-4,14,8],[14,32,6.5]],PV,0)+`<path d="M-12-17L14-14L16 14L-10 18Z" fill="${PV}"/>`)+(pl?p('M186 98Q200 88 218 98Q226 108 214 116Q198 122 188 112Q180 106 186 98Z',SG)+p('M192 103Q202 96 212 103Q208 111 198 111Z','#8E0F1E',K,0)+m('goutte',p('M206 122Q213 134 206 140Q199 134 206 122Z',SG,K,2)):'');
  const lien=(x,w=22)=>p(`M${x-w/2} 78Q${x-w/2-6} 110 ${x-w/2} 143H${x+w/2}Q${x+w/2-6} 110 ${x+w/2} 78Z`,O2)+l(`M${x-w/2+4} 82Q${x-w/2-1} 110 ${x-w/2+4} 139`,W,1.800,'opacity=".5"');
  const O2='#FF8A3D';

  /* Personne debout de profil. dir = 1 regarde à droite */
  const debout=(x,{d=1,pen=0,f=Y,pe=PO,ch=HA,ja=PA,y=180,long=0,b=0,mal=0,o=1,s=1,ventre=0,av='',ap=''}={})=>{const hx=0,hy=-84,a=pen*Math.PI/180,ex=Math.sin(a)*52,ey=hy-Math.cos(a)*52,tx=ex+Math.sin(a*1.150)*27+2,ty=ey-Math.cos(a*1.150)*27;
    return g(x,y,jambe(hx-3,hy,-14,-7,{f:ja,e:-1,la:40,lb:39,w:12})+jambe(hx+3,hy,12,-7,{f:ja,e:-1,la:40,lb:39,w:12})+av+cou(ex,ey-6,tx-3,ty+14,pe)+chaine([[ex,ey,14.5],[ex*.5,(ey+hy)/2,15],[hx,hy,14]],f)+(ventre?p(`M${ex*.6+8} ${ey+22}Q${ex*.6+58} ${ey+46} ${hx+10} ${hy+4}Z`,f)+`<path d="M${ex*.6+2} ${ey+20}L${hx+4} ${hy+2}L${hx+10} ${hy-4}L${ex*.6+12} ${ey+26}Z" fill="${f}"/>`:'')+profil(tx,ty,pen*.9,{pe,ch,long,b,mal,o})+ap,0,s*d,s);};

  const comp=(ex,m1=24)=>m('masse',agenoux({ex:122,ey:78,hx:190,tx:98,ty:51}))+gisant({})+m('masse',bras(125,80,121,141,{e:1,la:30.7,lb:30.7,k:'talon',a:178})+bras(119,80,118,137,{e:1,la:28.7,lb:28.7,k:'talon',a:174}));
  const alerte=(enf)=>sol()+agenoux({ex:142,ey:84,tx:124,ty:54,ta:-6})+gisant({enf})+bras(140,88,96,150,{e:1})+tel(262,120,10,1.350)+onde(284,112)+bulle(196,26,104,34,'15 · 18 · 112',14)+l('M250 62L256 86',W,3);
  const S={
    rcp:[
      ()=>g(-22,-112,bras(110,102,42,140,{e:1,k:'plate',a:120,la:38,lb:38})+agenoux({ex:112,ey:98,hx:184,hy:122,tx:84,ty:102,ta:-52})+gisant({th:-112,bo:1,gonfle:1})+m('clin',l('M80 134Q84 128 80 122M89 136Q93 130 89 124',W,2.500)),0,1.6)+l('M96 66Q150 96 186 124',W,3,'stroke-dasharray="2 9"')+horloge(276,40,22,'10 s au plus'),
      ()=>alerte(0)+g(226,164,r(-22,-17,44,32,R,6)+r(-8,-23,16,7,GRI,3)+p('M0 9C-13 0-11-10-5-10Q-1-10 0-6Q1-10 5-10C11-10 13 0 0 9Z',W,K,0)+p('M2-9L-4 0H0L-2 7L5-2H1Z',R,K,0)),
      ()=>torse()+paume(186,128,-62,{s:.95,av:1})+paume(134,126,62,{s:.95,mi:-1})+c(160,104,30,'none',G,4).replace('fill="none"','fill="none" stroke-dasharray="5 8"')+bulle2(4,10,100,'Milieu de','la poitrine',13),
      ()=>sol()+comp()+fl(66,96,66,132)+t(60,84,'5 cm',18,G)+bulle2(210,14,98,'30 fois','bras tendus',14),
      ()=>g(-22,-112,bras(112,106,50,132,{e:1,k:'poing',a:150,la:38,lb:38})+agenoux({ex:114,ey:104,hx:184,hy:122,tx:77,ty:115,ta:-64})+gisant({th:-104,bo:1,gonfle:1}),0,1.6)+m('clin',fl(196,116,196,84,B))+bulle2(212,14,96,'2 fois','1 s chacune',13),
      ()=>torse({nu:1})+patin(128,76,-14)+patin(203,132,68)+l('M112 82Q60 96 52 140M206 152Q200 196 120 190Q70 188 58 172',K,4)+g(42,154,r(-30,-24,60,48,Y,9)+r(-20,-15,28,18,G,3)+p('M-4-12L-12-4H-7L-9 1L0-7H-5Z',K,K,0)+c(18,-6,6,R)+l('M-20 12H16',K,3))+bulle(6,10,104,34,'Suis sa voix',14),
    ],
    rcpenf:[
      ()=>sol()+agenoux({ex:122,ey:98,hx:190,hy:122,tx:92,ty:84,ta:-34})+gisant({enf:1,th:-100,bo:1})+bras(120,100,54,146,{e:1,a:160})+horloge(278,46,24,'10 s max'),
      ()=>alerte(1),
      ()=>sol()+m('masse',agenoux({ex:112,ey:80,hx:182,tx:88,ty:53}))+gisant({enf:1})+m('masse',bras(110,82,104,145,{e:1,la:31.8,lb:31.8,k:'talon',a:178}))+fl(60,104,60,138)+t(56,92,'5 cm',18,G)+bulle(212,18,98,34,'Une main',15),
      ()=>bebeHaut(1)+t(268,40,'4 cm',19,G)+bulle(6,12,106,34,'Deux pouces',15),
      ()=>sol()+bebeCote()+m('clin',fl(196,132,196,106,B))+bulle(204,20,104,34,'Petits souffles',13)+t(256,78,'2 fois',18),
      ()=>bebeHaut(1)+bulle(6,12,86,34,'15 : 2',19)+horloge(272,48,26,'sans arrêt'),
    ],
    hemo:[
      ()=>membre()+m('presse',r(172,82,54,46,W,7)+l('M180 92H218M180 104H218M180 116H218','#C9D8EA',2)+paume(236,40,196,{s:1.05,mi:1})+paume(172,34,164,{s:1.05,mi:-1}))+fl(82,34,82,68,G,8)+t(82,24,'fort',18,G),
      ()=>sol()+agenoux({ex:150,ey:92,hx:206,hy:122,tx:128,ty:64,ta:-24})+gisant({bras1:0})+chaine([[97,160,9],[118,126,7]],PV)+chaine([[97,162,9],[106,145,8.5]],'#6FA3DA')+g(118,124,chaine([[0,0,7],[-4,-17,6]],PV,0))+r(110,112,16,18,W,3)+m('presse',bras(146,96,128,118,{e:1,k:'poing',a:178}))+arc('M30 92Q22 118 34 136',37,140,62)+t(40,82,'allonger',14),
      ()=>sol()+agenoux({ex:120,ey:98,hx:184,hy:122,tx:96,ty:72,ta:-24})+gisant({bras1:0})+chaine([[97,162,9],[118,140,7]],PV)+bras(118,100,112,132,{e:-1,k:'poing',a:120})+g(32,24,debout(272,{d:-1,f:G,ch:'#C98A3A',pe:'#D79B74',long:1,ap:tel(25,-156,14,.62)+bras(2,-128,22,-146,{m:G,pe:'#D79B74',e:1,k:'poing',a:-70})}),0,.88)+'' +bulle(120,10,92,32,'15 · 18 · 112',13),
      ()=>membre()+m('presse',r(172,82,54,46,W,7)+el(199,106,15,11,SG,.55)+paume(236,40,196,{s:1.05})+paume(172,34,164,{s:1.05,mi:-1}))+horloge(34,38,22)+t(106,30,'ne regarde',13)+t(106,47,'pas dessous',13),
      ()=>membre(0)+r(170,84,58,50,W,6)+[176,192,208,224].map((x,i)=>p(`M${x-9} 80Q${x-14} 110 ${x-7} 140L${x+11} 139Q${x+3} 110 ${x+8} 81Z`,i%2?'#E6EEF8':W)).join('')+l('M220 82L236 58M224 84L246 70',K,8)+l('M220 82L236 58M224 84L246 70',W,4)+arc('M160 60Q198 34 236 52',240,55,30)+coche(290,34)+t(76,40,'serré, bien plat',14),
      ()=>membre()+lien(118)+g(118,74,barreG(0))+c(118,74,9,O2)+t(118,172,'garrot',17,Y)+bulle(6,8,140,32,'Bras ou jambe',14),
    ],
    garrot:[
      ()=>g(150,72,p('M-128-16H118L130-10V10L118 16H-128Z',O2)+l('M-120-8H112',W,2,'opacity=".5"'))+l('M22 104V112H280V104',W,3)+t(151,130,'1,50 m au moins',16)+l('M10 56H2V88H10',W,3)+t(40,46,'3 à 5 cm',14,W,'start')+g(150,164,r(-62,-8,124,16,'#B9793F',8)+l('M-50-2H46',W,2,'opacity=".4"'))+t(250,170,'10 à 20 cm',14,W,'start').replace('x="250"','x="222"'),
      ()=>membre()+lien(118)+l('M130 152V164H186V152',W,3.500)+t(158,184,'5 à 7 cm',17,G)+t(30,48,'côté',14)+t(30,64,'cœur',14)+fl(62,44,96,44,W,4),
      ()=>membre()+lien(118)+l('M118 78Q100 52 84 46M118 78Q138 52 152 44',K,14)+l('M118 78Q100 52 84 46M118 78Q138 52 152 44',O2,9)+g(118,76,barreG(0))+c(118,75,9,O2)+t(236,44,'nœud, barre,',15)+t(236,62,'nœud',15),
      ()=>membre(0)+p('M190 100Q200 94 212 100Q216 108 206 112Q194 114 190 108Z','#8E0F1E')+lien(118)+g(118,72,m('visse',barreG(0)))+c(118,72,9,O2)+arc('M66 50A56 34 0 0 1 164 40',168,46,55)+t(246,36,'jusqu\'à l\'arrêt',15)+t(246,54,'du saignement',15),
      ()=>membre(0)+p('M190 100Q200 94 212 100Q216 108 206 112Q194 114 190 108Z','#8E0F1E')+lien(118)+g(118,76,barreG(0))+c(118,76,9,O2)+[74,162].map(x=>p(`M${x-6} 66H${x+6}L${x+8} 142Q${x} 148 ${x-4} 142Z`,W)).join('')+coche(268,40)+t(236,72,'barre bloquée',14),
      ()=>membre(0)+lien(118)+g(118,76,barreG(0))+c(118,76,9,O2)+g(218,56,r(-52,-32,104,58,W,9)+`<text y="-10" font-size="13" font-weight="700" text-anchor="middle" fill="${K}">Garrot posé à</text><text y="16" font-size="25" font-weight="900" text-anchor="middle" fill="${SG}">14 h 05</text>`,4)+g(286,84,p('M0 0L16-30L24-26L8 4L-1 8Z',Y)+p('M0 0L8 4L-1 8Z',PO),0),
    ],
    etouffer:[
      ()=>sol()+pied(debout(222,{f:BL,pe:PV,ch:HV,ja:GRI,pen:12,b:1,ap:bras(9,-130,34,-146,{e:1,m:'#6FA3DA',pe:PV,k:'poing',a:-50})})+debout(78,{ap:bras(2,-128,58,-120,{e:1})}))+m('clin',l('M262 46L278 40M263 56H280M261 66L277 73',W,4))+bulle(112,12,86,30,'« Tousse ! »',13)+coche(294,20),
      ()=>sol()+pied(claques())+t(52,40,'1 à 5',24,Y),
      ()=>sol()+pied(heimlich(-108))+t(268,160,'1 à 5',24,Y),
      ()=>sol()+g(-72,38,claques(),0,.8)+g(98,38,heimlich(-108,1),0,.8)+arc('M124 34Q160 10 192 32',197,37,50)+arc('M186 184Q156 198 128 184',122,181,206)+t(158,68,'puis',14),
      ()=>sol()+pied(heimlich(-122,0,1))+bulle2(6,10,96,'Milieu de','la poitrine',13),
      ()=>bebeDos()+t(52,34,'1 à 5',24,Y),
      ()=>sol()+comp()+tel(268,130,10,1.200)+onde(288,122)+bulle(204,20,104,34,'Au sol + 112',14),
    ],
    pls:[
      ()=>dessus(0)+g(0,0,paume(94,196,-8,{s:.72}))+bulle(120,8,150,32,'Elle respire',15)+m('clin',l('M34 62Q28 56 34 50M46 62Q40 56 46 50',W,3.500)),
      ()=>dessus(1)+arc('M150 150Q124 178 98 176',94,176,184),
      ()=>dessus(2)+t(214,28,'dos de la main',14)+t(214,45,'contre l\'oreille',14),
      ()=>sol()+jambe(164,163,212,172,{f:'#5C688A',e:-1,la:50,lb:50,a:0})+gisant({bras1:0})+chaine([[97,158,9],[84,138,7],[66,146,6]],PV)+chaine([[97,160,10],[88,144,9]],BL)+bras(262,30,206,122,{e:1,la:56,lb:56,w:11,k:'plate',a:150})+fl(150,132,176,112,G)+t(100,34,'genou relevé,',15)+t(100,53,'pied au sol',15)+t(100,84,'(vu de côté)',12),
      ()=>dessus(4)+arc('M196 40Q240 70 222 124',220,130,104)+t(70,28,'tire sur le genou',14,W,'start'),
      ()=>dessus(5)+t(216,40,'jambe à angle droit',14)+t(214,192,'bouche ouverte vers le sol',14,G),
      ()=>dessus(5)+tel(284,46,8,1.150)+onde(302,40)+m('clin',l('M44 128Q38 134 44 140M56 130Q50 136 56 142',W,3.500))+horloge(200,40,22),
    ],
    brulure:[
      ()=>g(0,14,membre(0))+el(198,118,24,15,'#F0586A',.9)+el(196,116,14,8,'#FF8F8F',.9)+p('M176-8H222V14Q222 30 214 34H184Q176 30 176 14Z','#B9C8E2')+r(168,-4,62,10,'#8FA3C8',5)+m('eau',l('M188 38V104M199 38V102M210 38V104',B,7)+l('M192 38V104M204 38V104','#D6F0FF',3))+l('M168 112Q176 98 184 104M214 104Q224 98 232 112',B,5)+m('goutte',p('M180 160Q187 172 180 178Q173 172 180 160Z',B)+p('M216 160Q223 172 216 178Q209 172 216 160Z',B)),
      ()=>g(0,14,membre(0))+el(180,118,22,13,'#F0586A',.9)+r(232,92,18,44,GRI,5)+c(241,114,14,W)+l('M241 114V106M241 114L247 117',K,2.500)+g(0,0,fl(254,70,292,44,G))+paume(248,58,176,{s:.7})+bulle(8,10,148,32,'Montre, bague, tissu',12.5),
      ()=>horloge(94,96,62,'')+t(230,72,'10 min',30,Y)+t(230,96,'au minimum',14)+t(230,136,'20 min',30,G)+t(230,160,'l\'idéal',14)+t(94,104,'',10),
      ()=>g(74,186,paume(0,0,0,{s:1.500,av:0,pe:PV}))+el(74,150,20,15,'#F0586A',.95)+c(66,146,5,'#FFD3C8',K,1.500)+c(80,153,6,'#FFD3C8',K,1.500)+['Cloques > ½ paume','Peau blanche ou noire','Visage, cou, mains','Chimique, électrique'].map((s,i)=>r(136,10+i*36,178,30,i%2?'#4B1534':'#651B42',9)+c(152,25+i*36,5,R,K,0)+`<text x="164" y="${30+i*36}" font-size="13.500" font-weight="700" fill="${W}">${s}</text>`).join('')+t(225,182,'un seul signe : 15',17,Y),
      ()=>g(0,8,membre(0))+el(196,116,22,13,'#F0586A',.8)+p('M158 78H236Q230 114 236 150H158Q152 114 158 78Z','#E8F4FF',K,2.6,'fill-opacity=".72"')+l('M172 88L186 78M206 144L224 128',W,4)+barre(290,40)+t(290,72,'percer',13)+coche(60,34)+t(76,68,'film ou pansement',13),
    ],
  };
  function barreG(){return r(-46,-6,92,12,'#B9793F',6)+l('M-38-2H34',W,1.800,'opacity=".4"');}
  function sol2(h){return h;}
  /* Claques entre les omoplates, personne penchée en avant */
  function claques(){return bras(126,56,214,92,{e:1,la:48,lb:48})+debout(172,{f:BL,pe:PV,ch:HV,ja:GRI,pen:52,b:1,mal:1,ap:bras(40,-112,44,-62,{e:-1,m:'#6FA3DA',pe:PV,k:'poing'})})+debout(108,{pen:8})+m('claque',bras(116,52,192,54,{e:-1,la:42,lb:42,k:'plate',a:40}))+m('clin',l('M192 36L197 22M206 40L217 29M178 36L175 22',W,4));}
  /* Compressions au ventre (ou à la poitrine), vues de profil */
  function heimlich(hy,nu=0,enceinte=0){const y=180;return debout(140,{y,ja:PA,pen:4})+m('tire',debout(176,{y,f:enceinte?'#B58AE6':BL,pe:PV,ch:enceinte?'#5A2E1A':HV,ja:GRI,pen:14,b:1,mal:1,long:enceinte,ventre:enceinte,ap:nu?'':bras(11,-130,22,-147,{e:1,la:27,lb:27,m:enceinte?'#A178D6':'#6FA3DA',pe:PV,k:'poing',a:-70})}))+m('tire',bras(146,54,enceinte?196:190,y+hy+(enceinte?6:0),{e:-1,la:42,lb:42,k:'poing',a:8})+bras(142,56,enceinte?200:196,y+hy+(enceinte?9:4),{e:1,la:44,lb:44,k:'poing',a:-8}))+(nu?'':arc(enceinte?'M262 86Q246 70 224 68':'M262 104Q250 66 222 64',enceinte?220:218,enceinte?68:64,184));}
  /* Bébé vu de dessus, thorax encerclé, deux pouces */
  function bebeHaut(){return g(160,46,face(0,0,0,{pe:PV,ch:'#C98A3A',o:0,s:1.500}))+chaine([[122,98,12],[84,84,10],[66,62,9]],PV)+chaine([[198,98,12],[236,84,10],[254,62,9]],PV)+chaine([[142,180,15],[118,206,13]],PV)+chaine([[178,180,15],[202,206,13]],PV)+p('M126 84Q160 72 194 84Q204 130 194 176Q160 196 126 176Q116 130 126 84Z',PV)+p('M124 158Q160 172 196 158L190 200H130Z',W)+c(142,110,2.600,'#D98F78',K,0)+c(178,110,2.600,'#D98F78',K,0)+
    chaine([[60,176,17],[96,150,15],[122,140,12]],PO)+chaine([[260,176,17],[224,150,15],[198,140,12]],PO)+chaine([[24,206,18],[62,176,17]],Y)+chaine([[296,206,18],[258,176,17]],Y)+m('pouce',chaine([[112,144,9],[136,132,8],[155,122,7.5]],PO)+chaine([[208,144,9],[184,132,8],[165,122,7.5]],PO)+p('M150 116Q156 113 160 118Q158 124 152 124Z','#FBD9C3',K,1.500)+p('M170 116Q164 113 160 118Q162 124 168 124Z','#FBD9C3',K,1.500));}
  /* Bébé sur le dos, bouche du sauveteur sur bouche et nez */
  function bebeCote(){return chaine([[196,162,14],[232,168,13]],W)+chaine([[236,166,10],[262,150,9],[276,168,7]],PV)+m('gonfle',chaine([[150,160,14],[196,160,16]],PV))+chaine([[164,164,7.5],[186,172,6],[196,160,5.5]],PV)+profil(124,150,-92,{pe:PV,ch:'#C98A3A',o:0,b:1,s:1.150})+chaine([[72,46,20],[22,112,25]],Y)+cou(88,52,116,86)+profil(135,101,64,{s:1.350,b:1})+bras(64,62,110,168,{e:1,la:60,lb:60,w:10,k:'plate',a:-14});}
  /* Bébé à plat ventre sur l'avant-bras, tête plus basse */
  function bebeDos(){return chaine([[330,40,30],[330,150,34]],PA,0)+chaine([[300,62,17],[250,84,15],[150,132,12]],Y)+main(142,136,155,1.500,PO,'plate')+g(0,-4,chaine([[238,66,11],[262,48,10],[284,58,8]],PV)+chaine([[208,78,18],[236,64,18]],W)+chaine([[150,106,17],[208,78,18]],PV)+chaine([[158,112,8],[150,136,6.5]],PV)+profil(116,124,152,{pe:PV,ch:'#C98A3A',b:1,s:1.150,d:-1}))+m('claque',bras(262,8,196,54,{e:1,la:44,lb:44,k:'plate',a:148,s:1.050}))+m('clin',l('M164 62L154 50M150 76L136 70M178 54L174 40',W,4))+fl(64,96,64,140,G)+t(66,84,'tête en bas',14);}
  /* PLS vue de dessus. Tête à gauche, sauveteur en bas. */
  function dessus(n){const tapis=r(6,58,308,92,'#ffffff18',16,K,0);
    if(n<4){const br=n>=1,or=n>=2,ge=0;return tapis+
      /* jambe du haut (opposée), jambe du bas */
      (ge?chaussure(196,76,-90,1)+chaine([[182,92,13],[222,58,11],[204,82,8]],GRI):pied2(290,86)+chaine([[182,94,13],[236,90,11],[284,88,8]],GRI))+pied2(290,122)+chaine([[182,114,13],[236,118,11],[284,120,8]],GRI)+
      (or?'':chaine([[92,82,9],[130,68,7.5],[160,70,6]],PV)+chaine([[92,82,10],[118,72,9]],BL))+
      (br?chaine([[92,128,9],[92,158,7.5],[58,164,6]],PV)+g(56,164,chaine([[0,0,6],[-14,-4,4.5]],PV,0)+chaine([[0,0,6],[-15,3,4.5]],PV,0))+chaine([[92,126,10],[92,146,9.5]],BL):chaine([[92,128,9],[130,144,7.5],[160,140,6]],PV)+chaine([[92,128,10],[118,140,9]],BL))+
      cou(66,104,84,104,PV)+p('M84 78Q96 70 110 76Q148 88 184 82Q194 104 184 126Q148 120 110 132Q96 138 84 130Q92 104 84 78Z',BL)+l('M84 90Q96 104 84 118',K,2.600)+
      face(46,104,-90,{pe:PV,ch:HV,o:0})+
      (or?chaine([[94,84,9],[92,112,7.5],[64,124,6]],PV)+chaine([[94,84,10],[93,104,9.5]],BL)+paume(70,176,-6,{s:.62})+g(60,124,chaine([[0,0,6.5],[-13,2,5]],PV,0)):'')+
      (n===1?paume(116,196,-20,{s:.62}):'')+(ge?paume(232,8,190,{s:.62,av:0}):'');}
    /* sur le côté, face vers le bas de l'image */
    const pl=n===4;return tapis+pied2(292,102)+chaine([[184,98,13],[238,100,11],[286,102,8]],GRI)+
      chaine([[90,104,9],[92,148,7.5],[60,158,6]],PV)+chaine([[90,104,10],[91,128,9.5]],BL)+g(58,158,chaine([[0,0,6],[-14,-3,4.5]],PV,0)+chaine([[0,0,6],[-15,4,4.5]],PV,0))+
      cou(64,98,84,96,PV)+chaine([[92,92,17],[138,92,16],[182,96,15]],BL)+
      (pl?chaine([[212,138,8],[218,152,6.5]],'#22315F',0)+chaine([[182,100,13],[226,112,11],[212,136,8]],GRI):chaine([[246,153,8],[262,156,6.5]],'#22315F',0)+chaine([[182,102,13],[204,146,11.5],[242,152,8]],GRI))+
      profil(44,98,pl?70:84,{pe:PV,ch:HV,o:0,b:1,d:1}).replace('scale(1 1)','scale(1 -1)').replace(/rotate\(\d+\)/,(z)=>pl?'rotate(100)':'rotate(96)')+
      chaine([[94,90,9],[104,126,7.5],[66,122,6]],PV)+chaine([[94,90,10],[101,114,9.5]],BL)+g(64,122,chaine([[0,0,6],[-14,-2,4.500]],PV,0)+chaine([[0,0,6],[-14,4,4.500]],PV,0))+
      (pl?paume(238,190,-10,{s:.66})+paume(78,196,8,{s:.6}):'');}
  const svg=(k,i,cl)=>{const f=S[k]?.[i];return f?cadre(f(),cl):'';};
  /* Étape la plus parlante, pour la vignette */
  const CLE={rcp:3,rcpenf:3,hemo:0,garrot:3,etouffer:2,pls:5,brulure:0};
  return { svg, cle:(k,cl)=>k in CLE?svg(k,CLE[k],cl):'', get cles(){return Object.keys(S);}, nb:(k)=>S[k].length,
    ajoute:(s,cle)=>{Object.assign(S,s);Object.assign(CLE,cle);},
    outils:{K,Y,YO,R,B,G,W,PA,BL,GRI,PO,PV,HA,HV,SG,O2,p,l,r,c,el,t,g,m,chaine,main,bras,profil,face,cou,fl,arc,bulle,bulle2,tel,onde,horloge,sol,barre,coche,paume,jambe,debout,pied,pied2,membre} };
})();
if (typeof module !== 'undefined') module.exports = GE;
