'use strict';
/* Urgences courantes en images 3D (atelier/m5) : poitrine, malaise, allergie, convulsions, noyade, électrocution, produit, tête. */
(() => {
  const {K,Y,R,B,G,W,p,l,r,c,t,g,m,fl,bulle,bulle2,barre,onde,horloge,coche,im,film,f0,jour}=GE.outils;
  const MASSE=[0,1,2,3,2,1];
  const non=(x,y,q=30)=>c(x,y,q,'none',K,11)+c(x,y,q,'none',R,7)+l(`M${x-q*.68} ${y-q*.68}L${x+q*.68} ${y+q*.68}`,K,11)+l(`M${x-q*.68} ${y-q*.68}L${x+q*.68} ${y+q*.68}`,R,7);
  const noir=(x,y,s,z=12,f=K,a='middle')=>`<text x="${x}" y="${y}" font-size="${z}" font-weight="900" text-anchor="${a}" fill="${f}">${s}</text>`;
  const tel=(h,f='#12224A')=>f0('telg')+`<rect x="77" y="41" width="54" height="118" rx="4" fill="${f}"/>`+h;
  const eclair=(x,y,q=1)=>g(x,y,m('clin',`<g transform="scale(${q})">`+p('M4-20L-11 5H-1L-6 22L13-5H3L9-20Z',Y,K,3)+'</g>'));
  const appel=(n)=>g(104,82,m('clin',c(0,0,20,G,K,0)+p('M-9-8q4-5 7 0l2 4q1 3-2 4q2 5 6 7q2-3 5-1l3 3q3 3-1 5q-7 4-14-4q-9-9-6-18Z',W,K,0)))+noir(104,134,n,n.length>3?11:28,W);
  const S={
    infarctus:[
      ()=>f0('inf0')+t(248,58,'ça serre,',19)+t(248,82,'ça dure',19,Y)+t(248,122,'mâchoire, dos,',14)+t(248,140,'épaule, bras',14),
      ()=>f0('inf1')+t(256,46,'sueurs',17)+t(256,70,'pâleur',17)+t(256,94,'nausée',17)+t(256,118,'essoufflement',15)+t(256,142,'angoisse',17),
      ()=>f0('ale1')+bulle(6,12,112,36,'15 ou 112',19)+bulle2(6,60,112,'Sans','attendre',15)+onde(286,86),
      ()=>f0('inf3')+bulle2(6,8,104,'Elle respire','mal : assise',14)+t(276,40,'aucun',16)+t(276,59,'effort',16),
      ()=>f0('ale4')+bulle2(6,14,84,'Son âge ?','Depuis ?',14)+bulle2(6,70,84,'Maladies ?','Remèdes ?',13)+onde(212,58),
      ()=>film('rcp4',MASSE,.545,0)+fl(252,40,252,76)+t(252,30,'5 cm',18,G)+bulle2(208,146,106,'15 +','défibrillateur',13)],
    malaise:[
      ()=>f0('inf3')+bulle2(6,8,108,'Allongée, ou','assise si besoin',12.500),
      ()=>f0('avc0')+t(238,54,'visage, bras,',17)+t(238,76,'parole ?',17)+t(238,112,'poitrine ?',17,Y)+t(238,136,'mal à respirer ?',15,Y),
      ()=>f0('con5')+bulle2(6,8,108,'Depuis quand ?','Déjà arrivé ?',13)+bulle2(222,8,92,'Traitement ?','Maladie ?',13),
      ()=>f0('ale1')+bulle(6,12,112,36,'15',22)+bulle2(6,60,112,'Dis ce que','tu as vu',15)+onde(286,86),
      ()=>f0('mal4')+t(160,34,'du sucre, si elle le demande',16)+t(160,184,'ou si le 15 le conseille',15),
      ()=>f0('mal5')+bulle2(6,8,92,'Au chaud,','rassurée',14)+t(276,40,'surveille',16)],
    allergie:[
      ()=>f0('all0')+t(252,46,'plaques',17)+t(252,72,'gonflement',17)+t(252,98,'gorge serrée',17)+t(252,124,'ça siffle',17,Y),
      ()=>f0('all1')+bulle2(206,10,108,'Enlève','le capuchon',15),
      ()=>film('all2',[1,1,0,0,0,0],3,0)+bulle2(6,8,66,'Clic, puis','maintiens',11)+bulle2(222,8,92,'Côté de','la cuisse',14)+horloge(292,82,18),
      ()=>f0('ale1')+bulle(6,12,112,36,'15 ou 112',19)+bulle2(6,60,112,'« Choc ana-','phylactique »',14)+onde(286,86),
      ()=>f0('inf3')+bulle2(6,8,104,'Allongée, ou','assise',14)+t(276,40,'jamais',16)+t(276,59,'seule',16),
      ()=>f0('all2')+bulle2(214,8,100,'Pas mieux ?','2e stylo',14)+horloge(30,38,22)+t(34,82,'5 à 15',13)+t(34,97,'min',13)],
    convulsions:[
      ()=>film('con0',[0,1,2,1,0,2],1.2,0)+horloge(36,36,24)+t(98,42,'l\'heure ?',15)+fl(246,54,288,54,G),
      ()=>f0('con1')+bulle2(206,10,106,'Du mou sous','la tête',14),
      ()=>f0('con2')+non(48,60,28)+bulle2(208,8,106,'Rien dans','la bouche',15)+t(262,72,'ne la tiens pas',14.500,Y),
      ()=>f0('pls5')+t(98,30,'sur le côté',17)+t(214,188,'elle respire ?',16,G),
      ()=>tel(appel('15'))+horloge(232,54,24)+t(232,106,'plus de 5 min',18,Y)+t(232,130,'1re crise',16)+t(232,152,'blessée, ou ça revient',12.500),
      ()=>f0('con5')+bulle2(6,8,100,'« Je reste','avec toi »',14)+t(268,34,'confuse,',15)+t(268,52,'c\'est normal',15)],
    noyade:[
      ()=>jour()+f0('noy0')+bulle(154,10,88,36,'18 / 112',18)+bulle(248,10,66,36,'mer 196',13.500),
      ()=>jour()+f0('noy1')+bulle2(6,8,72,'Reste','au bord',14),
      ()=>f0('mal5')+bulle2(6,8,92,'Allongée,','couverte',14)+t(276,40,'18 / 112',17),
      ()=>f0('noy3')+t(76,28,'elle respire :',15)+t(76,47,'sur le côté',15,G),
      ()=>f0('rcp5')+bulle2(212,10,102,'D\'abord','5 souffles',15)+t(262,82,'puis 30 / 2',15,G),
      ()=>f0('noy5')+bulle2(6,8,86,'Sèche la','poitrine',14)],
    electrise:[
      ()=>f0('jus0')+eclair(202,140,.8)+non(150,96,24)+bulle2(196,10,118,'Ne la touche','pas',15,R),
      ()=>film('ele2',[0,0,1,1,1],2,1)+fl(226,24,226,66,G)+t(262,50,'sur 0',17),
      ()=>f0('jus2')+eclair(202,140,.8)+bulle2(196,10,118,'Reste loin,','18 / 112',15),
      ()=>jour()+f0('jus3')+eclair(166,176,.8)+bulle2(90,8,88,'N\'approche','pas',13)+t(236,188,'18 + Enedis',14),
      ()=>f0('rcp1')+bulle2(6,8,92,'Courant','coupé',14)+t(280,26,'respire ?',14)+t(282,46,'puis 15',14.500,G),
      ()=>f0('bru0')+m('goutte',[[152,176],[162,168]].map(([x,y])=>p(`M${x} ${y-10}q7 12 0 18q-7-6 0-18Z`,B)).join(''))+t(250,44,'10 minutes',16)+t(250,64,'au moins',16)],
    poison:[
      ()=>f0('tox0')+barre(182,152)+barre(242,152)+t(214,44,'ni lait ni eau',16)+t(214,64,'ni vomir',16),
      ()=>f0('tox1')+t(250,142,'quel produit ?',15)+t(250,163,'combien ?',15)+t(250,184,'quand ?',15),
      ()=>tel(appel('Antipoison'))+t(230,66,'05 56 96',20,Y)+t(230,92,'40 80',20,Y)+t(230,124,'va mal ? le 15',17),
      ()=>f0('tox3')+t(250,36,'rince',17)+t(250,57,'longtemps',17),
      ()=>f0('tox4')+bulle2(6,8,98,'L\'œil touché','en bas',14),
      ()=>jour()+f0('tox5')+bulle2(6,8,92,'À l\'air','libre',14)],
    tete:[
      ()=>f0('tet0')+bulle2(6,8,86,'« Ne bouge','pas »',14)+t(270,40,'mal au cou ?',15),
      ()=>f0('tet1')+t(254,34,'vomit',16)+t(254,57,'s\'endort',16)+t(254,80,'confuse',16)+t(254,103,'voit trouble',16)+bulle(212,124,84,36,'15',22),
      ()=>f0('tet2')+t(268,40,'appuie',18)+t(268,62,'sans lâcher',15),
      ()=>f0('tet3')+bulle2(188,10,126,'Sur le dos,','dans l\'axe',15)+onde(110,52,-90),
      ()=>f0('tet4')+horloge(38,36,22)+t(38,80,'48 h',18,G)],
  };
  GE.ajoute(S,{infarctus:0,malaise:0,allergie:2,convulsions:1,noyade:1,electrise:0,poison:0,tete:2});
})();
