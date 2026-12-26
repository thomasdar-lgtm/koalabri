'use strict';
/* Outils communs aux illustrations des tutos, 320 × 200 : tracés, flèches, bulles. Les personnages sont dans personnages.js. */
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
  const bulle2=(x,y,w,a,b,z=14)=>r(x,y,w,z*2+18,W,11)+`<text x="${x+w/2}" y="${y+z+7}" font-size="${z}" font-weight="900" text-anchor="middle" fill="${K}">${a}</text><text x="${x+w/2}" y="${y+z*2+9}" font-size="${z}" font-weight="900" text-anchor="middle" fill="${K}">${b}</text>`;
  /* Repères */
  const fl=(x1,y1,x2,y2,k=G,w=6)=>{const a=Math.atan2(y2-y1,x2-x1),q=13,X=x2-Math.cos(a)*q*.8,Z=y2-Math.sin(a)*q*.8,u=(e)=>`${f1(x2-q*1.25*Math.cos(a+e))} ${f1(y2-q*1.25*Math.sin(a+e))}`;return l(`M${x1} ${y1}L${f1(X)} ${f1(Z)}`,K,w+5)+p(`M${x2} ${y2}L${u(.55)}L${u(-.55)}Z`,k,K,5)+l(`M${x1} ${y1}L${f1(X)} ${f1(Z)}`,k,w)+`<path d="M${x2} ${y2}L${u(.55)}L${u(-.55)}Z" fill="${k}"/>`;};
  const arc=(d,x,y,a,k=G)=>l(d,K,11)+g(x,y,p('M9 0L-7-9V9Z',k,K,5),a)+l(d,k,6)+g(x,y,`<path d="M9 0L-7-9V9Z" fill="${k}"/>`,a);
  const bulle=(x,y,w,h,s,z=17,f=W,co=K)=>r(x,y,w,h,f,11)+`<text x="${x+w/2}" y="${y+h/2+z*.36}" font-size="${z}" font-weight="900" text-anchor="middle" fill="${co}">${s}</text>`;
  const onde=(x,y,a=0,k=W)=>g(x,y,m('clin',l('M0-7Q5 0 0 7M7-12Q15 0 7 12',k,3)),a);
  const horloge=(x,y,q,s,k=Y)=>c(x,y,q,W,K,3)+c(x,y,q-5,k,K,0)+l(`M${x} ${y}V${y-q*.55}`,K,3)+m('tour',`<g style="transform-origin:${x}px ${y}px">${l(`M${x} ${y}L${x+q*.42} ${y+q*.2}`,K,3)}</g>`)+(s?t(x,y+q+17,s,14):'');
  const barre=(x,y)=>c(x,y,13,R)+l(`M${x-5} ${y-5}L${x+5} ${y+5}M${x+5} ${y-5}L${x-5} ${y+5}`,W,4);
  const coche=(x,y)=>c(x,y,13,G)+l(`M${x-6} ${y}l4 5l8-9`,K,4);
  const O2='#FF8A3D';
  const cadre=(h,k='')=>`<svg class="ge ${k}" viewBox="0 0 320 200" aria-hidden="true">${h}</svg>`;
  const S={}, CLE={};
  const svg=(k,i,cl)=>{const f=S[k]?.[i];return f?cadre(f(),cl):'';};
  return { fixe:false, svg, /* vignette : une seule image, sans mouvement */ cle(k,cl){if(!(k in CLE))return '';this.fixe=true;const h=svg(k,CLE[k],cl);this.fixe=false;return h;}, get cles(){return Object.keys(S);}, nb:(k)=>S[k].length,
    ajoute:(s,cle)=>{Object.assign(S,s);Object.assign(CLE,cle);},
    remplace:(k,o)=>Object.entries(o).forEach(([i,f])=>{S[k][i]=f;}),
    outils:{K,Y,YO,R,B,G,W,GRI,O2,p,l,r,c,el,t,g,m,chaine,fl,arc,bulle,bulle2,onde,horloge,barre,coche} };
})();
if (typeof module !== 'undefined') module.exports = GE;
