'use strict';
/* Étapes avec personnages : rendus 3D (atelier/, corps MakeHuman CC0) + légendes par-dessus. */
(() => {
  const {K,Y,R,B,G,W,GRI,p,l,r,c,t,g,m,fl,arc,bulle,bulle2,onde,horloge,barre,coche}=GE.outils;
  const im=(n,o='')=>`<image href="img/${GE.fixe?'mini/':''}${n}.webp" width="320" height="200" ${o}/>`;
  /* Mouvement : quelques images enchaînées. cle = l'image montrée quand rien ne bouge */
  const vus=new Set();
  const film=(n,suite,d,cle)=>{if(GE.fixe)return im(n+'_'+cle);const nb=Math.max(...suite)+1,L=suite.length,id='v'+suite.join('');
    if(!vus.has(id)&&typeof document!=='undefined'){vus.add(id);const s=document.createElement('style');s.textContent=Array.from({length:nb},(_,k)=>`@keyframes ${id}i${k}{${suite.map((q,i)=>`${+(i*100/L).toFixed(2)}%{opacity:${q===k?1:0}}`).join('')}100%{opacity:${suite[0]===k?1:0}}}`).join('');document.head.append(s);}
    return Array.from({length:nb},(_,k)=>im(n+'_'+k,`opacity="${k===cle?1:0}" style="animation:${id}i${k} ${d}s step-end infinite"`)).join('');};
  const f0=(n)=>im(n+'_0');
  const fond=(a,b)=>r(0,0,320,200,b,0,K,0)+[0,1,2,3,4,5,6].map(i=>`<rect width="320" height="${130-i*18}" fill="${a}" opacity=".22"/>`).join('');
  const jour=()=>fond('#5FB0E6','#CDEBFA'), soir=()=>fond('#F08A4B','#FFD9A0');
  const nuit=()=>fond('#0E2152','#3A5C9E')+[[30,24],[80,14],[130,18],[200,12],[250,16],[296,34],[176,30]].map(([x,y])=>c(x,y,1.5,W,K,0)).join('');
  const vent=(x,y)=>l(`M${x} ${y}h44a9 9 0 1 0-9-9M${x-6} ${y+16}h36`,W,4,'opacity=".85"');
  const MASSE=[0,1,2,3,2,1], CLAQUE=[0,0,0,1,2,2,1], TIRE=[0,0,1,2,2,1], PRES=[0,0,0,1,1,1];
  const secours=(x,y,w=104)=>bulle(x,y,w,32,'15 · 18 · 112',14);
  const S={
    rcp:[
      ()=>f0('rcp1')+horloge(268,36,22,'10 s au plus'),
      ()=>f0('rcp2')+secours(206,14)+onde(196,50),
      ()=>f0('rcp3')+bulle2(212,146,102,'Milieu de','la poitrine',13),
      ()=>film('rcp4',MASSE,.545,0)+fl(252,40,252,76)+t(252,30,'5 cm',18,G)+bulle2(208,146,106,'30 fois','bras tendus',14),
      ()=>f0('rcp5')+bulle2(218,12,96,'2 fois','1 s chacune',13),
      ()=>f0('rcp6')+bulle(8,154,104,34,'Suis sa voix',14),
    ],
    rcpenf:[
      ()=>f0('enf0')+horloge(278,36,22,'10 s max'),
      ()=>f0('enf1')+secours(208,14)+onde(198,50),
      ()=>film('enf2',MASSE,.545,0)+fl(252,48,252,84)+t(252,38,'5 cm',18,G)+bulle(218,152,96,34,'Une main',15),
      ()=>film('bb2',[0,1,2,1],.545,0)+t(52,176,'4 cm',19,G)+bulle(6,10,106,34,'Deux pouces',15),
      ()=>f0('enf4')+bulle(210,12,104,34,'Petits souffles',13)+t(262,70,'2 fois',18),
      ()=>film('enf2',MASSE,.545,0)+bulle(226,14,86,34,'15 : 2',19)+horloge(284,150,22,'sans arrêt'),
    ],
    hemo:[
      ()=>film('hemo0',PRES,1.8,1)+fl(74,30,74,64,G,8)+t(74,20,'fort',18,G),
      ()=>f0('hemo1')+t(250,34,'allongée',16)+t(250,54,'tu appuies toujours',12.5),
      ()=>f0('hemo2')+secours(6,10),
      ()=>film('hemo3',PRES,1.8,1)+horloge(34,36,22)+t(100,172,'ne regarde pas dessous',14),
      ()=>f0('hemo4')+coche(292,32)+t(110,40,'serré, bien plat',15),
      ()=>f0('hemo5')+t(122,166,'garrot',17,Y)+bulle(6,8,140,32,'Bras ou jambe',14),
    ],
    garrot:[
      ()=>f0('gar0')+l('M38 58V50H282V58',W,3)+t(160,40,'1,50 m au moins',16)+t(160,112,'3 à 5 cm de large',14)+t(160,166,'barre de 10 à 20 cm',14),
      ()=>f0('gar1')+l('M120 142V152H172V142',W,3.500)+t(146,174,'5 à 7 cm',17,G)+t(44,38,'côté cœur',14)+fl(76,54,28,54,W,4),
      ()=>f0('gar2')+t(236,40,'nœud, barre,',15)+t(236,58,'nœud',15),
      ()=>film('gar3',[0,1,2,3,4,5],2.6,1)+arc('M66 60A52 30 0 0 1 154 50',158,55,48)+t(238,34,'jusqu\'à l\'arrêt',15)+t(238,52,'du saignement',15),
      ()=>f0('gar4')+coche(268,34)+t(236,64,'barre bloquée',14),
      ()=>f0('gar4')+g(222,46,r(-52,-32,104,58,W,9)+`<text y="-10" font-size="13" font-weight="700" text-anchor="middle" fill="${K}">Garrot posé à</text><text y="16" font-size="25" font-weight="900" text-anchor="middle" fill="#C81E2B">14 h 05</text>`,4),
    ],
    etouffer:[
      ()=>f0('et0')+bulle(6,12,86,30,'« Tousse ! »',13)+coche(296,24)+m('clin',l('M252 40l16-6M254 52h17',W,4)),
      ()=>film('et1',CLAQUE,1.1,2)+t(58,44,'1 à 5',24,Y),
      ()=>film('et2',TIRE,1.3,0)+fl(290,126,250,100)+t(278,152,'1 à 5',24,Y),
      ()=>g(-66,20,film('et1',CLAQUE,1.1,2),0,.8)+g(86,20,film('et2',TIRE,1.3,0),0,.8)+arc('M120 26Q156 6 190 24',195,28,40)+arc('M184 188Q152 198 126 188',120,184,206)+t(154,60,'puis',14),
      ()=>film('et4',TIRE,1.3,0)+bulle2(6,10,96,'Milieu de','la poitrine',13),
      ()=>film('bb1',CLAQUE,1.1,2)+t(270,38,'1 à 5',24,Y)+fl(286,104,286,146,G)+t(278,92,'tête en bas',14),
      ()=>film('rcp4',MASSE,.545,0)+bulle(208,14,104,34,'Au sol + 112',14),
    ],
    pls:[
      ()=>f0('pls0')+bulle(6,10,110,32,'Elle respire',15),
      ()=>f0('pls1')+t(82,30,'bras à angle droit',15)+t(82,49,'paume vers le haut',13),
      ()=>f0('pls2')+t(84,30,'dos de la main',15)+t(84,49,'contre l\'oreille',15),
      ()=>f0('pls3')+t(76,166,'genou relevé,',15)+t(76,184,'pied au sol',15),
      ()=>f0('pls4')+fl(176,146,226,164)+t(76,30,'tire sur le genou',15)+t(252,190,'vu de l\'autre côté',12),
      ()=>f0('pls5')+t(98,30,'jambe à angle droit',15)+t(214,188,'bouche ouverte vers le sol',14,G),
      ()=>f0('pls6')+horloge(284,34,22)+secours(210,74),
    ],
    brulure:[
      ()=>f0('bru0')+m('goutte',[[152,176],[162,168]].map(([x,y])=>p(`M${x} ${y-10}q7 12 0 18q-7-6 0-18Z`,B)).join(''))+t(250,44,'tiède,',16)+t(250,64,'jet doux',16),
      ()=>f0('bru1')+bulle(8,10,148,32,'Montre, bague, tissu',12.5)+fl(186,122,186,162,G)+t(186,184,'à retirer',14),
      ()=>horloge(94,96,62,'')+t(230,72,'10 min',30,Y)+t(230,96,'au minimum',14)+t(230,136,'20 min',30,G)+t(230,160,'l\'idéal',14),
      ()=>f0('bru3')+['Cloques > ½ paume','Peau blanche ou noire','Visage, cou, mains','Chimique, électrique'].map((s,i)=>r(136,10+i*36,178,30,i%2?'#4B1534':'#651B42',9)+c(152,25+i*36,5,R,K,0)+`<text x="164" y="${30+i*36}" font-size="13.500" font-weight="700" fill="${W}">${s}</text>`).join('')+t(225,182,'un seul signe : 15',17,Y),
      ()=>f0('bru4')+barre(286,36)+t(286,68,'percer',13)+coche(60,150)+t(92,180,'film ou pansement',13),
    ],
  };
  GE.ajoute(S,{rcp:3,rcpenf:3,hemo:0,garrot:3,etouffer:2,pls:5,brulure:0});
  GE.remplace('regle3',{0:()=>jour()+f0('reg0')+bulle(218,12,94,34,'Danger',16,R,W)+arc('M66 168Q40 160 26 172',21,176,140),1:()=>nuit()+f0('reg1')+vent(18,64)+bulle2(214,10,98,'quelques','heures',15)});
  GE.remplace('perdu',{
    0:()=>jour()+f0('per0')+bulle(214,20,92,36,'Stop',20),
    1:()=>jour()+f0('per1')+bulle2(196,18,116,'112','position GPS',15)+onde(172,44),
    2:()=>jour()+f0('per2')+`<ellipse cx="160" cy="172" rx="112" ry="22" fill="none" stroke="${G}" stroke-width="4" stroke-dasharray="4 12" stroke-linecap="round"/>`+coche(262,40)+t(250,72,'reste ici',15),
    3:()=>nuit()+f0('per3')+vent(262,40)+coche(30,30)+t(66,186,'assis sur le sac',13),
    4:()=>jour()+f0('per4')+bulle2(6,8,120,'6 signaux','par minute',15)});
  GE.remplace('cabane',{4:()=>nuit()+f0('cab4')+l('M20 150V184M14 150H26M14 184H26',W,3)+t(52,196,'20 cm',14,G)});
  GE.remplace('feunat',{4:()=>jour()+f0('feu4')+t(84,28,'souffle doucement',15)+t(234,30,'du plus fin',14)+t(234,47,'au plus gros',14),5:()=>jour()+f0('feu5')+t(88,28,'froid sous la main',15,G)});
  GE.remplace('eaunat',{3:()=>fond('#F5A46A','#FFE2B8')+f0('eau3')+t(264,34,'le matin',15)});
  GE.remplace('peche',{3:()=>soir()+f0('pec3')});
  const main=(n,x,y,s=1,mi=1)=>g(x,y,f0(n),0,s*mi,s);
  GE.remplace('couteau',{
    0:()=>jour()+`<ellipse cx="146" cy="178" rx="132" ry="20" fill="${G}" fill-opacity=".18" stroke="${G}" stroke-width="4" stroke-dasharray="5 12" stroke-linecap="round"/>`+f0('cou0')+t(258,40,'personne ici',15),
    1:()=>jour()+f0('cou1')+coche(296,26),
    2:()=>f0('cou2')+fl(236,40,296,76,G,8)+t(248,24,'loin de toi',16,G),
    4:()=>jour()+f0('cou4')+t(160,34,'le manche d\'abord',16,G)});
  GE.remplace('tique',{
    0:()=>f0('tiq0')+['cuir chevelu','aisselles','nombril, aine','plis des genoux'].map((s,i)=>c(176,46+i*34,5,R)+t(190,51+i*34,s,15,W,'start')).join(''),
    1:()=>f0('tiq1')+t(110,176,'au ras de la peau',15),
    2:()=>film('tiq2',[0,0,1,2,3,4,4],2.4,1)+fl(40,84,40,34,G)+t(218,36,'tourne et tire',15),
    3:()=>f0('tiq3')+g(286,38,r(-28,-24,56,52,W,6)+r(-28,-24,56,14,R,5)+`<text y="18" font-size="20" font-weight="900" text-anchor="middle" fill="${K}">26</text>`),
    4:()=>f0('tiq4')+bulle2(6,8,112,'s\'agrandit :','médecin',15)+t(70,176,'3 à 30 jours',15)});
  GE.remplace('vipere',{
    0:()=>jour()+f0('vip0')+bulle(192,14,120,34,'Reste allongé',14),
    1:()=>jour()+f0('vip1')+bulle(214,14,98,34,'15 ou 112',15)+horloge(288,86,20),
    2:()=>f0('vip2')+t(238,28,'bague, montre,',15)+t(238,46,'chaussures',15),
    3:()=>jour()+f0('vip3')+t(94,32,'immobile, plus bas',14)+t(94,49,'que le cœur',14)});
  GE.remplace('carte',{4:()=>jour()+f0('car4')+t(248,40,'rouge sur N,',15,G)+t(248,60,'puis tout droit',14)});
  const horiz=()=>soir()+r(-4,158,328,50,'#3C6E57',0,K,2);
  GE.remplace('heure',{
    0:()=>soir()+c(224,34,16,Y,K,0)+f0('heu0')+l('M176 46L204 38',W,3,'stroke-dasharray="3 7"'),
    1:()=>horiz()+c(232,58,17,Y,K,0)+main('mplate',-160,-54,1.7)+l('M262 78H276V158H262',W,3)+[88,108,128,148].map((y)=>t(298,y+4,'15 min',12)).join(''),
    2:()=>horiz()+c(222,44,17,Y,K,0)+main('mplate',-14,39,.95)+main('mplate',-14,-6,.95)+t(272,100,'1 h',22,Y)+t(272,148,'1 h',22,Y)});
  Object.assign(GE.outils,{im,film,f0,jour,soir,nuit,vent,secours,main});
})();
