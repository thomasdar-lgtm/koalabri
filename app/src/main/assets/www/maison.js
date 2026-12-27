'use strict';
/* Suite des tutos en images 3D (atelier/m1 à m4) : secours, eau, manger, se protéger, maison, s'organiser, s'orienter. */
(() => {
  const {K,Y,R,B,G,W,GRI,p,l,r,c,t,g,m,fl,arc,bulle,bulle2,onde,horloge,barre,coche,im,film,f0,jour,soir,nuit,vent,secours}=GE.outils;
  const TOURNE=[0,0,1,2,3,3,3], BOUT=[0,1,2];
  /* Croix rouge sur toute l'image : à ne pas faire */
  const non=(x,y,q=30)=>c(x,y,q,'none',K,11)+c(x,y,q,'none',R,7)+l(`M${x-q*.68} ${y-q*.68}L${x+q*.68} ${y+q*.68}`,K,11)+l(`M${x-q*.68} ${y-q*.68}L${x+q*.68} ${y+q*.68}`,R,7);
  const num=(x,y,n)=>c(x,y,13,Y)+`<text x="${x}" y="${y+6}" font-size="17" font-weight="900" text-anchor="middle" fill="${K}">${n}</text>`;
  const noir=(x,y,s,z=12,f=K,a='middle')=>`<text x="${x}" y="${y}" font-size="${z}" font-weight="900" text-anchor="${a}" fill="${f}">${s}</text>`;
  const cal=(x,y,a,b)=>g(x,y,r(-28,-24,56,52,W,6)+r(-28,-24,56,14,R,5)+noir(0,-13,a,9.5,W)+noir(0,17,b,20));
  const soleil=(x,y,q=16)=>m('clin',l([0,1,2,3,4,5,6,7].map(i=>{const a=i*Math.PI/4;return `M${(x+Math.cos(a)*(q+6)).toFixed(1)} ${(y+Math.sin(a)*(q+6)).toFixed(1)}L${(x+Math.cos(a)*(q+12)).toFixed(1)} ${(y+Math.sin(a)*(q+12)).toFixed(1)}`;}).join(''),Y,4))+c(x,y,q,Y,K,0);
  const lune=(x,y,q=15)=>`<path d="M${x-q*.2} ${y-q}A${q} ${q} 0 1 0 ${x+q} ${y+q*.2}A${q*.85} ${q*.85} 0 1 1 ${x-q*.2} ${y-q}Z" fill="#FFF3C4"/>`;
  /* Téléphone tenu en main : écran de 58 × 122 à (75, 39) */
  const tel=(h,f='#12224A')=>f0('telg')+`<rect x="77" y="41" width="54" height="118" rx="4" fill="${f}"/>`+h;
  const sms=(y,s,f=G,x=81,w=46)=>r(x,y,w,17,f,5,K,0)+noir(x+w/2,y+12,s,9.5);
  const piece=(x,y,k=G)=>`<rect x="${x-44}" y="${y-32}" width="88" height="64" rx="4" fill="${k}" fill-opacity=".38" stroke="${k}" stroke-width="5"/>`;
  const S={
    alerter:[
      ()=>jour()+f0('ale0')+bulle(210,10,102,32,'Protège',17),
      ()=>f0('ale1')+bulle2(6,12,112,'15 santé','18 pompiers',14)+bulle(6,66,112,30,'ou 112',16)+onde(286,86),
      ()=>tel(g(104,92,m('clin',p('M0 26C-20 4-18-22 0-22S20 4 0 26Z',R,W,2)+c(0,-4,7,W,K,0)))+noir(104,146,'GPS',14,W))+t(228,64,'Commune,',17)+t(228,88,'rue, étage,',17)+t(228,112,'repère visible',17)+t(228,146,'le plus précis possible',12.5,G),
      ()=>f0('pls6')+bulle2(204,10,108,'Quoi ?','Combien ?',15)+t(256,186,'dans quel état',14),
      ()=>f0('ale4')+bulle2(6,20,80,'Reste','en ligne',14)+onde(212,58),
      ()=>tel(noir(104,58,'114',18,W)+sms(68,'Incendie',G)+sms(90,'2 blessés',G)+sms(112,'Adresse…',G))+t(230,76,'SMS au',20)+t(230,120,'114',44,G)+t(230,150,'gratuit',14)],
    plaie:[
      ()=>f0('pla0')+t(266,150,'savon',17)+t(266,170,'partout',17),
      ()=>f0('pla1')+t(246,44,'eau courante',15)+t(246,64,'et savon',15),
      ()=>f0('pla2')+coche(250,40)+t(250,72,'propre et sec',15),
      ()=>f0('pla3')+arc('M196 60Q236 30 262 62',264,66,70)+t(238,30,'on change',15),
      ()=>f0('pla4')+bulle2(6,8,118,'Chaud, rouge,','gonflé',14)+bulle(196,8,118,32,'Médecin',16,R,W)+t(82,186,'tétanos à jour ?',14)],
    fracture:[
      ()=>f0('fra0')+bulle(6,8,132,32,'« Ne bouge pas »',13.500),
      ()=>f0('fra1')+secours(6,8,62).replace('15 · 18 · 112','15')+t(160,190,'déformé, très mal, tête, cou, dos',14),
      ()=>f0('fra2')+t(248,34,'tête dans l\'axe',15)+t(248,53,'ne tourne pas',15,G),
      ()=>f0('fra3')+t(254,70,'nouée derrière',14)+t(254,88,'le cou',14)+t(254,132,'main plus haute',14)+t(254,150,'que le coude',14),
      ()=>f0('fra4')+t(66,34,'froid dans',15)+t(66,53,'un linge',15)],
    avc:[
      ()=>f0('avc0')+t(238,66,'« Souris »',20)+t(238,96,'un côté tombe ?',15,Y)+fl(172,128,114,132,Y),
      ()=>f0('avc1')+t(252,58,'« Lève les',18)+t(252,80,'deux bras »',18)+fl(36,78,36,118,Y)+t(250,120,'l\'un retombe ?',15,Y),
      ()=>f0('avc2')+bulle(196,26,112,40,'« Blr… mlo… »',14.500)+t(252,104,'phrase confuse ?',15,Y),
      ()=>f0('ale4')+horloge(52,60,30)+t(52,112,'heure du',14)+t(52,130,'1er signe',14)+bulle(222,14,90,36,'15',22),
      ()=>f0('avc4')+g(272,48,p('M-11-20H11L8 20H-8Z','#D8F0FF')+p('M-9-2H9L8 18H-8Z',B,K,0))+non(272,48,28)],
    chaleur:[
      ()=>f0('cha0')+bulle(6,8,60,34,'15',20)+soleil(276,38),
      ()=>jour()+soleil(286,30)+f0('cha1')+t(56,186,'à l\'ombre',16,G),
      ()=>f0('cha2')+m('vent',l('M208 58q12-6 24 0t24 0M212 76q12-6 24 0t24 0',W,4))+t(258,40,'mouille, évente',14),
      ()=>f0('cha3')+t(80,176,'cou',15,G)+t(150,176,'aisselles',15,G)+t(204,34,'aine',15,G)+t(66,34,'froid + linge',15),
      ()=>f0('cha4')+t(58,24,'petites gorgées',13)+t(248,30,'bien consciente',14,G)],
    hypo:[
      ()=>jour()+f0('hyp0')+m('clin',l('M80 74q-7 8 0 16t0 16M214 74q7 8 0 16t0 16',W,4))+bulle(6,8,60,34,'15',20)+t(262,40,'frissons,',15)+t(262,58,'gestes maladroits',12.5),
      ()=>jour()+f0('hyp1')+vent(10,30)+t(258,34,'habits mouillés',14)+fl(284,44,290,152,G,5),
      ()=>f0('hyp2')+t(244,62,'bonnet,',16)+t(244,84,'couverture sèche,',14)+t(244,140,'puis couverture',14,Y)+t(244,158,'de survie',14,Y),
      ()=>f0('hyp3')+t(250,182,'isolée du sol',16,G)+l('M196 176L170 172',W,3),
      ()=>f0('hyp4')+t(248,70,'chaud et sucré',15)+g(252,118,p('M-11-20H11L8 20H-8Z','#D9A520')+noir(0,7,'%',14))+non(252,118,28)],
    sro:[
      ()=>f0('sro0')+l('M96 48H72M96 146H72M80 48V146',W,3)+t(42,102,'1 litre',17),
      ()=>f0('sro1')+t(160,30,'6 cuillères à café rases',15)+t(286,158,'sucre',15),
      ()=>f0('sro2')+t(214,28,'½ cuillère à café',15)+t(214,47,'rase de sel',15)+t(230,186,'pas plus',16,Y),
      ()=>f0('sro3')+arc('M126 70Q160 44 196 66',198,70,50)+t(256,150,'pas plus salé',14)+t(256,168,'que des larmes',14),
      ()=>f0('cha4')+t(54,26,'souvent,',14)+t(54,43,'peu à la fois',14)+horloge(284,40,22,'24 h')],
    bouillir:[
      ()=>f0('bou0')+t(256,170,'linge propre',15),
      ()=>film('bou1',BOUT,.5,0)+t(64,56,'gros',18)+t(64,78,'bouillons',18),
      ()=>film('bou1',BOUT,.5,0)+horloge(58,72,36)+t(58,136,'5 min',24,Y),
      ()=>f0('bou3')+t(64,44,'couvert,',16)+t(64,64,'on attend',16)+m('clin',l('M130 58q-6-8 0-16M160 50q-6-8 0-16M190 58q-6-8 0-16',W,3,'opacity=".7"')),
      ()=>f0('bou4')+t(54,60,'propre',16)+t(54,80,'et fermé',16)+t(54,130,'72 h',24,Y)+t(54,150,'au plus',14)],
    javel:[
      ()=>tel(noir(104,62,'Mairie',12,W)+noir(104,78,'ARS',12,W)+[92,102,112,122].map((y,i)=>r(84,y,i%2?30:40,5,'#8FA3C9',2,K,0)).join(''))+t(228,84,'leur dosage',18)+t(228,108,'d\'abord',18),
      ()=>f0('jav1')+r(100,82,44,24,B,4)+noir(122,99,'2,6 %',13)+t(62,40,'sans parfum',15)+t(256,140,'eau claire',15),
      ()=>f0('jav2')+t(252,74,'1 goutte',22,Y)+t(252,98,'pour 1,5 litre',15),
      ()=>f0('jav3')+horloge(62,74,36)+t(62,138,'30 min',24,Y)+arc('M206 58Q240 76 206 98',202,100,152)+t(262,82,'mélange',15)],
    filtre:[
      ()=>f0('fil0')+t(252,46,'eau du dessus',15,G)+fl(216,56,180,80,G,5)+t(244,138,'dépôt',15)+horloge(50,60,26,'des heures'),
      ()=>f0('fil1')+l('M150 50V122',W,3,'stroke-dasharray="6 6"')+t(224,150,'retourne-la',15),
      ()=>f0('fil2')+[['gravier',56],['sable fin',86],['charbon',116],['tissu',146]].map(([s,y],i)=>l(`M${i===3?178:192} ${y}H214`,W,3)+t(220,y+5,s,14,W,'start')).join(''),
      ()=>f0('fil3')+t(256,40,'doucement',15)+t(256,170,'claire, pas potable',12.500,Y),
      ()=>film('bou1',BOUT,.5,0)+horloge(58,72,36)+t(58,136,'5 min',24,Y)],
    ballon:[
      ()=>f0('ele0')+bulle2(6,8,76,'Coupe','le courant',12.500),
      ()=>f0('bal1')+bulle(112,46,56,28,'60 °C',15,R,W)+horloge(48,58,28,'attends'),
      ()=>f0('bal2')+t(250,150,'arrivée d\'eau froide',13.500)+t(250,168,'fermée',16,B)+fl(200,126,164,126,B,5),
      ()=>f0('bal3')+t(256,54,'eau chaude',15,Y)+t(256,72,'ouverte',15,Y),
      ()=>f0('bal4')+t(258,150,'vidange, en bas',14)+t(258,168,'du ballon',14),
      ()=>film('bou1',BOUT,.5,0)+horloge(58,72,36)+t(58,136,'5 min',24,Y)],
    'stock-eau':[
      ()=>f0('sto0')+coche(292,34)+t(160,182,'bouteilles fermées',15),
      ()=>f0('sto1')+t(250,56,'bidon alimentaire',13.500)+t(250,74,'bien lavé',14)+t(58,56,'à ras bord',15),
      ()=>f0('sto2')+noir(112,104,'Rempli le',11)+noir(112,120,'27 / 12',15)+t(244,70,'6 mois',26,Y)+t(244,92,'puis on renouvelle',13),
      ()=>f0('sto3')+non(266,156,32)+t(252,60,'au noir',16)+t(252,80,'et au frais',16),
      ()=>f0('sto4')+t(262,60,'2 jours',22,Y)+t(262,80,'une fois ouverte',13),
      ()=>f0('sto5')+t(160,40,'240 litres = 240 kg',19)+l('M52 176H268',G,5)+p('M40 176l14-8v16Z',G,K,0)+p('M280 176l-14-8v16Z',G,K,0)+t(160,166,'répartis',15,G)],
    froid:[
      ()=>f0('fro0')+horloge(54,48,26)+t(54,98,'note l\'heure',13.500)+barre(130,96),
      ()=>f0('fro1')+num(52,26,1)+num(158,84,2)+num(272,26,3),
      ()=>f0('fro2')+t(66,40,'viande, poisson,',13.500)+t(66,57,'plats, lait frais',13.500),
      ()=>f0('fro3')+coche(292,28)+t(150,30,'ça se garde',16,G),
      ()=>f0('fro4')+t(160,34,'dur et plein de glace :',14.500)+t(160,54,'tu peux recongeler',15,G),
      ()=>f0('fro5')+t(262,44,'un doute ?',16)+t(262,64,'poubelle',16,Y)+t(66,34,'ne goûte pas',14)],
    cuisiner:[
      ()=>jour()+f0('cui0')+vent(258,40)+t(70,190,'dehors, à plat',15),
      ()=>f0('cui1')+coche(60,60)+t(62,92,'couvert',16),
      ()=>f0('cui2')+t(160,28,'5 min de feu, puis au chaud',15),
      ()=>f0('cui3')+[['Pâtes','15 à 20 min'],['Riz','30 à 40 min'],['Lentilles','1 à 2 h']].map(([a,b],i)=>r(186,34+i*42,126,34,W,8)+noir(194,49+i*42,a,12,'#3E63B8','start')+noir(194,63+i*42,b,13.500,K,'start')).join(''),
      ()=>f0('cui4')+lune(44,34)+t(222,32,'toute la nuit',15)+t(160,186,'puis 10 min d\'ébullition',15)],
    galette:[
      ()=>f0('gal0')+t(64,28,'250 g de farine',13.500)+t(248,58,'15 cl d\'eau',14)+t(238,176,'½ c. à café de sel',13.500),
      ()=>film('gal1',[0,0,1,1],1.4,0)+t(262,60,'5 min',22,Y)+t(262,78,'à pétrir',13)+t(58,60,'10 min',22,Y)+t(58,78,'de repos',13),
      ()=>f0('gal2')+t(76,36,'6 boules',16)+t(230,36,'très fines',16),
      ()=>f0('gal3')+horloge(52,56,26)+t(56,106,'1 à 2 min',15)+t(56,124,'par face',14)+t(256,170,'à sec, très chaud',13.500)],
    stocks:[
      ()=>f0('stk0')+t(160,184,'dates proches devant',15,G)+fl(292,178,292,150,G),
      ()=>f0('stk1')+fl(214,162,170,162,G)+t(70,36,'le neuf',16)+t(70,56,'derrière',16),
      ()=>tel(sms(56,'Koalabri',Y)+r(81,78,46,42,W,5,K,0)+noir(104,92,'Thon',10)+noir(104,104,'expire',9)+noir(104,115,'bientôt',9))+onde(146,62)+t(236,86,'Koalabri',17)+t(236,108,'te prévient',17),
      ()=>f0('stk3')+['1er mois','2e mois','3e mois'].map((s,i)=>t([48,160,272][i],180,s,14)).join(''),
      ()=>f0('stk4')+t(84,34,'DDM dépassée',14)+t(84,52,'souvent bon',14,G)+coche(84,176)+t(236,34,'DLC dépassée',14)+t(236,52,'jette',14,Y)+barre(236,176)],
    boite:[
      ()=>f0('bte0')+coche(88,176)+barre(244,176)+t(244,34,'bombée',16,Y),
      ()=>f0('bte1')+t(262,60,'gaz, odeur',15)+t(262,79,'poubelle',16,Y),
      ()=>f0('bte2')+non(232,142,28)+t(230,44,'ni goût ni odeur',14.500)+t(230,63,'ne goûte jamais',14.500,Y),
      ()=>f0('bte3')+horloge(54,64,30)+t(54,120,'10 min',22,Y),
      ()=>f0('bte4')+t(234,50,'vision double',15)+t(234,72,'paupières lourdes',15)+t(234,94,'bouche sèche',15)+bulle(196,116,78,40,'15',24,R,W)],
    chaud:[
      ()=>f0('cha_0')+soleil(296,24,12)+t(82,36,'une petite pièce,',14.500)+t(82,54,'tous ensemble',14.500),
      ()=>f0('cha_1')+t(170,186,'fenêtre et bas de porte',15),
      ()=>f0('cha_2')+t(56,34,'cabane',16,G),
      ()=>f0('cha_3')+t(42,34,'tapis,',14.500)+t(42,52,'carton,',14.500)+t(42,70,'matelas',14.500),
      ()=>f0('cha_4')+num(252,66,1)+num(252,100,2)+num(252,134,3)+t(252,166,'3 couches fines',14),
      ()=>f0('cha_5')+t(250,90,'eau chaude',15)+t(250,109,'dans une chaussette',12.5),
      ()=>f0('cha_6')+t(210,150,'ne bouche jamais',15)+t(210,169,'une aération',15)+coche(262,44)],
    co:[
      ()=>jour()+f0('co0')+l('M178 128H250',W,3,'stroke-dasharray="5 7"')+t(262,34,'loin des',15)+t(262,53,'ouvertures',15),
      ()=>f0('co1')+non(170,118,46),
      ()=>f0('co2')+t(68,54,'2 h',30,Y)+t(68,76,'d\'affilée, au plus',13)+t(236,140,'pièce aérée',15,G),
      ()=>f0('co3')+t(262,150,'ouvre, éteins,',14.500)+t(262,169,'sors',18,Y),
      ()=>jour()+f0('co4')+bulle2(206,140,108,'15, 18, 112','dehors',14)],
    calfeutrer:[
      ()=>jour()+f0('coupe')+piece(247,85),
      ()=>f0('cal1')+t(250,28,'sac, radio, eau',15),
      ()=>f0('cal2')+barre(52,72)+t(70,130,'ventilation,',14.500)+t(70,149,'chauffage, clim',14.500),
      ()=>f0('cal3')+t(86,186,'ruban tout autour',15),
      ()=>f0('cal4')+t(262,36,'linges humides',14.500)+t(262,54,'bien tassés',14.500),
      ()=>f0('cal5')+non(112,86,44),
      ()=>f0('cal6')+onde(276,96)+t(262,34,'fin d\'alerte :',14)+t(262,52,'ouvre en grand',14,G)],
    piece:[
      ()=>jour()+f0('coupe')+piece(160,149)+bulle(8,6,150,28,'Souffle, tempête',14),
      ()=>jour()+f0('coupe')+piece(247,85)+bulle(8,6,132,28,'Nuage toxique',14),
      ()=>jour()+f0('coupe')+`<rect y="146" width="320" height="54" fill="#2F8FE0" opacity=".72"/>`+l('M0 146q20-8 40 0t40 0 40 0 40 0 40 0 40 0 40 0 40 0',W,3)+piece(74,85)+bulle(8,6,110,28,'Inondation',14),
      ()=>f0('pie3')+t(160,184,'toujours prêts',15),
      ()=>f0('pie4')+noir(112,166,'Mon plan',12)],
    rafraichir:[
      ()=>jour()+soleil(286,32)+f0('raf0')+t(160,186,'tout fermé le jour',15),
      ()=>f0('raf1')+lune(104,60,12)+lune(236,60,12)+m('vent',l('M20 126h110a10 10 0 1 0-10-10M170 140h100a10 10 0 1 0-10-10',W,4))+t(160,184,'grand ouvert la nuit',15),
      ()=>f0('raf2')+vent(214,70)+t(56,72,'drap',16)+t(56,92,'humide',16),
      ()=>f0('raf3')+t(56,150,'bras, nuque,',13.500)+t(56,167,'jambes',13.500),
      ()=>jour()+f0('coupe')+piece(74,149,B)+t(160,90,'plus bas,',16)+t(160,110,'plus frais',16)],
    extincteur:[
      ()=>jour()+f0('co4')+bulle2(206,140,108,'18 ou 112','tous dehors',14),
      ()=>f0('ext1')+t(256,58,'tire la goupille',14.500)+fl(196,62,160,62,G,5),
      ()=>f0('ext2')+t(70,188,'sortie dans le dos',12.5,G),
      ()=>film('ext3',[0,1,0,2],1.2,0)+t(246,34,'vise la base',16)+t(246,54,'et balaie',16),
      ()=>f0('ext4')+t(58,38,'couvre,',15)+t(58,57,'coupe le gaz',14)+g(282,60,p('M0-20C16 0 16 18 0 18S-16 0 0-20Z',B))+non(282,60,28),
      ()=>f0('ext5')+t(76,186,'baisse-toi',16,G),
      ()=>film('ext6',[0,1,2,3],1.8,0)+arc('M116 38Q160 14 206 38',208,40,48)+t(256,30,'roule-toi',16)],
    inonder:[
      ()=>f0('ele0')+bulle2(6,8,88,'Tant que','c\'est sec',14),
      ()=>f0('ino1')+t(262,60,'bâche,',15)+t(262,79,'puis sacs',15),
      ()=>f0('ino2')+t(78,34,'sacs doublés',15)+t(78,53,'terre ou eau',15),
      ()=>f0('ino3')+t(66,44,'contre les',14.500)+t(66,62,'remontées',14.500),
      ()=>f0('ino4')+fl(248,110,286,66,G)+t(60,44,'papiers,',14.500)+t(60,62,'réserve,',14.500)+t(60,80,'appareils',14.500),
      ()=>f0('sto1')+t(254,60,'eau potable',15),
      ()=>jour()+f0('coupe')+`<rect y="146" width="320" height="54" fill="#2F8FE0" opacity=".72"/>`+l('M0 146q20-8 40 0t40 0 40 0 40 0 40 0 40 0 40 0 40 0',W,3)+fl(160,158,160,84,G)+t(160,30,'monte avant l\'eau',16)],
    bache:[
      ()=>jour()+f0('bac0')+barre(238,112)+t(238,144,'branches mortes',13)+t(76,186,'plat, en hauteur',14,G),
      ()=>jour()+f0('bac1')+l('M130 82V170',W,3,'stroke-dasharray="5 6"')+t(92,132,'à la taille',14.500),
      ()=>jour()+f0('bac2')+[[72,186],[248,190]].map(([x,y])=>c(x,y,9,'none',G,4)).join('')+t(160,34,'4 coins tendus',16),
      ()=>jour()+f0('bac3')+vent(10,60)+t(46,110,'le vent',14)+t(244,188,'côté ouvert à l\'abri',12.5,G),
      ()=>jour()+f0('bac4')+t(236,184,'20 cm de feuilles',15,G)],
    'couper-elec':[
      ()=>f0('ele0')+t(62,162,'repère-le',15)+t(62,181,'dès aujourd\'hui',13.500),
      ()=>f0('ele1')+t(256,56,'mains sèches,',14.500)+t(256,75,'pieds au sec',14.500),
      ()=>film('ele2',[0,0,1,1,1],2,1)+fl(226,24,226,66,G)+t(262,50,'sur 0',17),
      ()=>f0('ele3')+num(238,150,1)+num(226,36,2)+num(84,150,3)+t(272,154,'baisse',12)+t(266,40,'relève',12.5)+t(46,154,'un à un',12)],
    'couper-gaz':[
      ()=>f0('gaz0')+t(60,158,'près du compteur',13)+fl(136,166,158,136,G,5),
      ()=>film('gaz1',TOURNE,2.2,3)+t(80,40,'dans l\'axe : ouvert',14.500)+t(230,186,'en travers : fermé',14.500,G)+arc('M236 88A62 62 0 0 1 182 158',176,160,170),
      ()=>f0('gaz2')+arc('M112 62A46 24 0 1 1 190 78',186,82,130)+t(258,52,'visse pour',14.500)+t(258,71,'fermer',14.500),
      ()=>f0('gaz3')+non(246,94,26)+t(250,150,'aucun bouton,',14.500)+t(250,169,'aucune flamme',14.500),
      ()=>jour()+f0('co4')+bulle2(178,140,138,'0 800 47 33 33','depuis dehors',14)],
    'couper-eau':[
      ()=>f0('ea0')+t(196,30,'compteur, évier, cave…',14)+c(178,108,24,'none',G,4),
      ()=>film('ea1',TOURNE,2.2,3)+t(60,84,'rond : visse',14.500)+t(236,186,'levier : en travers',14.500),
      ()=>f0('ea2')+t(256,80,'le plus bas',15)+t(256,99,'de la maison',15),
      ()=>film('ea1',TOURNE,2.2,3)+cal(46,96,'1 FOIS','par an').replace('font-size="20"','font-size="14"')],
    groupe:[
      ()=>jour()+f0('co0')+t(262,34,'dehors,',16)+t(262,53,'loin',16),
      ()=>jour()+f0('gro1')+coche(248,130)+t(236,52,'rallonge d\'extérieur',13)+t(236,70,'jamais au mur',14.500,Y),
      ()=>f0('gro2')+num(48,56,1)+num(236,104,2)+num(190,98,3)+num(274,100,4),
      ()=>jour()+f0('gro3')+horloge(264,44,24,'froid')+barre(284,122),
      ()=>jour()+f0('gro4')+t(76,186,'hors de la maison',14,G)],
    wc:[
      ()=>f0('wc0')+t(272,60,'2 sacs',17)+t(264,80,'l\'un dans l\'autre',11.5),
      ()=>f0('wc1')+t(258,46,'une poignée',15)+t(258,65,'à chaque fois',14),
      ()=>f0('wc2')+coche(60,50)+t(60,82,'fermé',16),
      ()=>jour()+f0('wc3')+t(246,160,'à l\'ombre,',15)+t(246,179,'loin de l\'eau',15),
      ()=>f0('pla0')+t(266,150,'à chaque',16)+t(266,170,'passage',16),
      ()=>f0('wc5')+t(58,40,'6 à 8 litres',16,Y)+t(58,59,'d\'un coup',14.500)],
    laver:[
      ()=>f0('lav0')+t(274,142,'2 litres',18,Y),
      ()=>f0('lav1')+t(72,166,'savon',15)+t(248,166,'rinçage',15),
      ()=>f0('lav2')+[['1  visage',34,142,14],['2  aisselles',68,122,50],['3  intimité',102,130,96],['4  pieds',176,132,186]].map(([s,y,x,z])=>l(`M${x} ${z}L186 ${y}`,W,3)+t(194,y+5,s,15,W,'start')).join(''),
      ()=>f0('wc5')+t(58,40,'l\'eau sale',15)+t(58,59,'sert de chasse',14),
      ()=>f0('lav4')+t(52,86,'petit trou,',13)+t(52,103,'bouchon',13)+t(52,120,'dévissé',13)],
    plan:[
      ()=>f0('pla_0')+bulle(84,38,100,26,'Près de chez toi',11)+bulle(202,14,110,26,'Hors du village',11.500),
      ()=>tel(sms(56,'On va bien',W,80,48)+sms(80,'Chez Paul',W,80,48)+sms(108,'Bien reçu',G,80,48))+t(230,74,'un proche',17)+t(230,96,'qui habite loin',17)+t(230,128,'un SMS chacun',14,G),
      ()=>f0('pla_2')+t(60,70,'qui prend',14)+t(60,88,'le sac ?',14)+t(266,46,'qui récupère',14)+t(266,64,'qui ?',14),
      ()=>f0('pla_3')+t(256,46,'copie papier',15)+t(256,65,'dans le sac',15),
      ()=>f0('pla_4')+cal(284,48,'1 FOIS','par an').replace('font-size="20"','font-size="14"')],
    evacuer:[
      ()=>f0('eva0')+t(56,60,'fermées',16)+t(56,80,'et solides',16)+t(256,40,'vêtements longs',14.500),
      ()=>f0('eva1')+t(206,30,'médicaments, papiers,',13.500)+t(206,47,'téléphone, chargeur, clés',13),
      ()=>im('ele2_1')+bulle2(6,136,112,'Élec, gaz, eau','si tu as le temps',11.500),
      ()=>f0('eva3')+t(46,150,'volets,',15)+t(46,169,'verrou',15),
      ()=>jour()+f0('eva4')+noir(249,46,'DÉVIATION',14,W)+t(236,186,'l\'itinéraire officiel',14),
      ()=>tel(sms(60,'On part',W,80,48)+sms(84,'à Pau, à 2',W,80,48)+sms(112,'OK',G,96,30))+t(230,84,'où tu vas,',18)+t(230,108,'avec qui',18)],
    sirene:[
      ()=>jour()+f0('sir0')+onde(268,62,0)+onde(108,62,180)+[0,1,2].map(i=>r(70+i*64,150,52,24,R,7)+noir(96+i*64,167,'1 min 41',10.5,W)).join('')+t(160,192,'3 fois, son qui monte et descend',12.500),
      ()=>jour()+f0('sir1')+fl(204,150,172,126,G)+t(60,40,'rentre,',16)+t(60,60,'ferme',16),
      ()=>tel(r(80,50,48,86,R,5,K,0)+noir(104,68,'FR-ALERT',9.500,W)+[78,88,98,108,118].map((y,i)=>r(86,y,i%2?28:36,5,'#FFD5DA',2,K,0)).join(''))+m('clin',l('M66 54L56 44M64 74H50M142 54L152 44M144 74H158',W,4))+t(234,80,'sonne même',16)+t(234,101,'en silencieux',16),
      ()=>jour()+f0('sir0')+onde(268,62,0)+onde(108,62,180)+r(66,150,188,24,G,7)+noir(160,167,'30 secondes, son continu',12.500)+t(160,192,'fin d\'alerte',14),
      ()=>g(112,88,r(-62,-56,124,116,W,12)+r(-62,-56,124,32,R,12)+noir(0,-34,'1er mercredi',15,W)+noir(0,34,'12 h',44))+coche(222,66)+t(236,108,'simple essai,',16)+t(236,130,'rien à faire',16,G)],
    radio:[
      ()=>f0('rad0')+t(256,44,'100.5',26,Y)+t(256,63,'Dax',15)+t(58,44,'98.8',26,Y)+t(58,63,'Mont-de-Marsan',12.500),
      ()=>f0('rad1')+t(56,52,'105.5',26,Y)+t(56,72,'France Info',14)+onde(66,118,180),
      ()=>f0('rad2')+t(252,40,'note ce qui',14.500)+t(252,59,'passe bien',14.500),
      ()=>f0('rad1')+horloge(50,58,28)+t(48,108,'heure pile',12.5)+t(48,125,'puis éteins',12.5,Y),
      ()=>jour()+f0('rad4')+onde(238,60)+t(160,186,'dehors, jamais au garage',14.500)],
    batterie:[
      ()=>tel(r(86,60,36,20,'none',4,W,2.5)+r(89,63,9,14,R,2,K,0)+soleil(104,112,6))+t(230,76,'économie d\'énergie,',15)+t(230,97,'écran sombre',16),
      ()=>tel(g(104,98,p('M-22 6L-22 0L-4-8V-18Q0-26 4-18V-8L22 0V6L4 2V12L10 17V21L0 18L-10 21V17L-4 12V2Z',Y,K,0)))+horloge(204,84,30)+t(268,78,'1 min',19,Y)+t(268,97,'par heure',14),
      ()=>tel(sms(66,'Tout va',G,80,48)+sms(90,'bien ici',G,80,48))+coche(200,72)+t(256,78,'SMS',20,G)+barre(200,116)+t(256,122,'appel',18),
      ()=>f0('bat3')+t(256,80,'au chaud',17)+t(256,101,'contre toi',17),
      ()=>f0('bat4')+t(66,40,'allume-cigare',14.500)+g(-20,-26,m('clin',p('M226 58L212 84H224L218 108L238 78H226L234 58Z',Y,K,2))),
      ()=>tel(g(104,86,p('M0-24L20-12V8Q20 22 0 30Q-20 22-20 8V-12Z',G,K,0)+l('M-9 3l6 7 12-14',K,4))+noir(104,142,'Koalabri',10.500,W))+t(232,84,'marche sans',17)+t(232,106,'réseau',17,G)],
    soleil:[
      ()=>jour()+f0('sol0')+t(60,60,'bien droit',15)+l('M112 34V160',W,3,'stroke-dasharray="5 6"'),
      ()=>jour()+f0('sol1')+t(96,76,'OUEST',17)+t(236,186,'1re ombre',15),
      ()=>jour()+f0('sol2')+t(92,76,'OUEST',17)+t(236,76,'EST',17,Y)+horloge(280,146,26,'20 min'),
      ()=>jour()+f0('sol3')+fl(226,40,226,8,G)+t(266,30,'NORD',18,G)+t(78,196,'OUEST',15)+t(242,196,'EST',15,Y)],
    signaux:[
      ()=>jour()+f0('per2')+coche(262,40)+t(250,72,'tu restes là',15),
      ()=>jour()+f0('sig1')+t(118,190,'OUI, à l\'aide',14.500,G)+t(218,190,'NON',15,Y)+g(272,30,m('clin',l('M-34-14H34',W,4))+p('M-22-4Q-10-12 8-8Q20-4 20 4Q14 12-6 10Q-18 8-22 2L-40-2V-8Z',R)+p('M4-6Q16-3 17 4H4Z','#D8F0FF',K,2)),
      ()=>jour()+f0('per4')+bulle2(6,8,124,'6 par minute','puis 1 min',14),
      ()=>f0('sig3')+t(84,186,'besoin d\'aide',15)+t(232,186,'besoin de soins',15),
      ()=>tel(m('clin',c(104,72,15,'#FFF3A0',K,0)+l('M104 48V40M80 72H74M134 72H128M88 56L83 51M120 56L125 51',Y,3))+noir(104,124,'SOS',19,W))+t(232,86,'lampe SOS',17)+t(232,107,'dans Outils',15)],
  };
  /* Grande Ourse : bord de la casserole (Merak, Dubhe) puis cinq fois l'écart */
  S.etoile=(()=>{
    /* casserole : fond en bas, bord à droite ; l'écart Merak-Dubhe vaut 18, la Polaire est cinq écarts plus haut */
    const Q=[[232,134],[235,116],[202,111],[198,129],[178,119],[160,115],[140,122]], d=[Q[1][0]-Q[0][0],Q[1][1]-Q[0][1]], N=[Q[1][0]+d[0]*5,Q[1][1]+d[1]*5];
    const et=(x,y,q=4,f=W)=>c(x,y,q,f,K,0);
    const base=()=>nuit()+[[24,50],[60,30],[110,56],[288,60],[300,120],[150,30],[196,60],[90,90]].map(([x,y])=>et(x,y,1.5)).join('')+g(0,0,f0('eto'))+l(`M${Q[3]}L${Q[0]}L${Q[1]}L${Q[2]}L${Q[3]}M${Q[2]}L${Q[4]}L${Q[5]}L${Q[6]}`,'#8FB4F2',2.5)+Q.map(([x,y])=>et(x,y)).join('');
    const bord=()=>[Q[0],Q[1]].map(([x,y])=>c(x,y,8,'none',Y,3)).join('');
    const ligne=()=>l(`M${Q[0]}L${N}`,Y,3,'stroke-dasharray="4 6"')+[1,2,3,4].map(i=>c(Q[1][0]+d[0]*i,Q[1][1]+d[1]*i,2.5,Y,K,0)).join('');
    const polaire=()=>m('clin',c(N[0],N[1],7,G,K,0));
    return [()=>base()+t(190,96,'Grande Ourse',15),()=>base()+bord()+t(278,150,'bord opposé',13)+t(278,166,'au manche',13),()=>base()+bord()+ligne()+t(284,76,'5 fois',18,Y),()=>base()+ligne()+polaire()+t(204,30,'Polaire',16,G)+t(262,186,'nord dessous',14)];
  })();
  GE.ajoute(S,{alerter:1,plaie:2,fracture:3,avc:0,chaleur:2,hypo:2,sro:1,bouillir:1,javel:2,filtre:2,ballon:4,'stock-eau':3,froid:1,cuisiner:2,galette:3,stocks:0,boite:0,chaud:2,co:0,calfeutrer:3,piece:0,rafraichir:0,extincteur:3,inonder:1,bache:2,'couper-elec':2,'couper-gaz':1,'couper-eau':1,groupe:1,wc:0,laver:1,plan:2,evacuer:1,sirene:0,radio:0,batterie:1,soleil:2,etoile:2,signaux:1});
})();
