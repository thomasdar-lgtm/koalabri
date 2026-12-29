'use strict';
/* Koalabri : interface. Tout est local ; « Pont » est la partie Android (absente dans un navigateur de test). */
const P = window.Pont || null;
const $ = (s, r = document) => r.querySelector(s);
const esc = (s) => String(s ?? '').replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const IC = {
  abri:'M3 11L12 4l9 7M5 10v10h14V10M10 20v-6h4v6', kit:'M8 7V5a4 4 0 0 1 8 0v2M5 11a4 4 0 0 1 4-4h6a4 4 0 0 1 4 4v9H5zM9 20v-6h6v6M9 11h6', alerte:'M12 3L2 20h20zM12 10v4M12 17v.01',
  livre:'M4 5a2 2 0 0 1 2-2h14v18H6a2 2 0 0 1-2-2zM4 19a2 2 0 0 1 2-2h14', outil:'M14.5 6.5a4 4 0 0 0-5.3 5L3 17.700l3.300 3.300 6.200-6.200a4 4 0 0 0 5-5.300l-2.700 2.700-2.500-.500-.500-2.500z',
  son:'M4 9v6h4l5 4V5L8 9zM16 9a4.500 4.500 0 0 1 0 6M18.500 6.500a8 8 0 0 1 0 11', lire:'M8 5l11 7-11 7z', pause:'M8 5v14M16 5v14', stop:'M7 7h10v10H7z',
  ok:'M5 13l4 4L19 7', plus:'M12 5v14M5 12h14', moins:'M5 12h14', x:'M6 6l12 12M18 6L6 18', ret:'M15 5l-7 7 7 7', ch:'M9 5l7 7-7 7', loupe:'M10.500 17a6.500 6.500 0 1 0 0-13 6.500 6.500 0 0 0 0 13zM15.500 15.500L21 21',
  lampe:'M8 3h8v4l-2 3v11h-4V10L8 7zM8 7h8M12 13v2', sos:'M6 20h12M8 20v-6a4 4 0 0 1 8 0v6M12 3v3M4.500 6l2 2M19.500 6l-2 2', tel:'M5 4h4l2 5-2.500 1.500a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A15 15 0 0 1 3 6a2 2 0 0 1 2-2z', lieu:'M12 21c5-5.500 7-8.500 7-11a7 7 0 0 0-14 0c0 2.500 2 5.500 7 11zM12 12.500a2.500 2.500 0 1 0 0-5 2.500 2.500 0 0 0 0 5z',
  part:'M12 15V3M8 7l4-4 4 4M5 12v8h14v-8', boussole:'M12 21a9 9 0 1 0 0-18 9 9 0 0 0 0 18zM15.500 8.500l-2 5-5 2 2-5z', coeur:'M12 20C5 15 3 12 3 8.500A4.500 4.500 0 0 1 12 7a4.500 4.500 0 0 1 9 1.500C21 12 19 15 12 20z', temps:'M12 21a8 8 0 1 0 0-16 8 8 0 0 0 0 16zM12 9v4l2.500 2M9 2h6', plan:'M9 4L3 6v14l6-2 6 2 6-2V4l-6 2zM9 4v14M15 6v14', regl:'M4 7h10M18 7h2M4 17h2M10 17h10M16 9a2 2 0 1 0 0-4 2 2 0 0 0 0 4zM8 19a2 2 0 1 0 0-4 2 2 0 0 0 0 4z',
  flocon:'M12 2v20M3.500 7l17 10M20.500 7l-17 10M9.500 3.500L12 6l2.500-2.500M9.500 20.500L12 18l2.500 2.500', eclair:'M13 2L5 14h6l-1 8 8-12h-6z', goutte:'M12 3c4 5 6 8 6 11a6 6 0 0 1-12 0c0-3 2-6 6-11z', vagues:'M2 8q2.500-3 5 0t5 0 5 0 5 0M2 14q2.500-3 5 0t5 0 5 0 5 0M2 20q2.500-3 5 0t5 0 5 0 5 0', vent:'M3 9h11a3 3 0 1 0-3-3M3 14h15a3 3 0 1 1-3 3M3 19h6',
  flamme:'M12 22a7 7 0 0 0 7-7c0-5-5-6-4-12-5 2-6 6-6 9-1-1-2-2-2-3-1 2-2 4-2 6a7 7 0 0 0 7 7z', fissure:'M3 20h18M12 3L9 9l5 3-4 8M5 20V9M19 20V9', atome:'M12 13.500a1.500 1.500 0 1 0 0-3 1.500 1.500 0 0 0 0 3zM12 7c5 0 10 2.200 10 5s-5 5-10 5S2 14.800 2 12s5-5 10-5zM7.700 9.500C10.200 5.200 14.600 2 17 3.300s1.800 6.800-.700 11.200S9.400 22 7 20.700s-1.800-6.800.700-11.200z', fiole:'M9 3h6M10 3v6L4 19a1.500 1.500 0 0 0 1.500 2h13a1.500 1.500 0 0 0 1.500-2L14 9V3M7 15h10',
  bouclier:'M12 3l8 3v6c0 5-3.500 8-8 9-4.500-1-8-4-8-9V6z', virus:'M12 17a5 5 0 1 0 0-10 5 5 0 0 0 0 10zM12 7V3M12 21v-4M7 12H3M21 12h-4M8.500 8.500l-3-3M18.500 18.500l-3-3M15.500 8.500l3-3M5.500 18.500l3-3', cadenas:'M6 11h12v10H6zM8 11V7a4 4 0 0 1 8 0v4', soleil:'M12 16a4 4 0 1 0 0-8 4 4 0 0 0 0 8zM12 2v2M12 20v2M2 12h2M20 12h2M5 5l1.500 1.500M17.500 17.500L19 19M19 5l-1.500 1.500M6.500 17.500L5 19', panier:'M4 9h16l-2 11H6zM8 9l3-6M16 9l-3-6M10 13v3M14 13v3', poub:'M4 7h16M9 7V4h6v3M6 7l1 14h10l1-14',
};
const ic = (n) => `<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><path d="${IC[n] || ''}"/></svg>`;

/* ---------- Données ---------- */
const vierge = () => ({ v: 1, foyer: 4, jours: 30, tReg: 0, items: {}, perso: {}, appris: {}, plan: {}, revue: 0, coupure: 0, garrot: 0 });
let E = vierge();
const obj = (x) => x && typeof x === 'object' && !Array.isArray(x) ? x : {};
const nb = (x, d = 0) => Number.isFinite(+x) && +x >= 0 ? +x : d;
const dateOk = (s) => /^\d{4}-\d{2}-\d{2}$/.test(s || '') ? s : '';
/** Relit un état (fichier de l'appli ou reçu de quelqu'un) en ne gardant que ce qui est bien formé. */
function propre(o) {
  o = obj(o); const e = vierge();
  e.foyer = Math.min(20, Math.max(1, Math.round(nb(o.foyer, 4)))); e.jours = [3, 14, 30, 60, 90].includes(o.jours) ? o.jours : 30; e.tReg = nb(o.tReg);
  for (const [k, i] of Object.entries(obj(o.items))) if (/^[a-z0-9-]{1,40}$/.test(k)) e.items[k] = { t: nb(i?.t), lots: (Array.isArray(i?.lots) ? i.lots : []).slice(0, 60).map((l) => ({ q: nb(l?.q), exp: dateOk(l?.exp) })) };
  for (const [k, i] of Object.entries(obj(o.perso))) if (/^x-[a-z0-9]{1,30}$/.test(k)) e.perso[k] = { nom: String(i?.nom ?? '').slice(0, 80), zone: i?.zone === 'sac' ? 'sac' : 'maison', q: nb(i?.q, 1) || 1, t: nb(i?.t), sup: !!i?.sup };
  for (const [k, i] of Object.entries(obj(o.appris))) if (TUTOS.some((t) => t.id === k)) e.appris[k] = { ok: !!i?.ok, t: nb(i?.t) };
  for (const [k] of CHAMPS) { const i = obj(o.plan)[k]; if (i) e.plan[k] = { v: String(i.v ?? '').slice(0, 2000), t: nb(i.t) }; }
  e.revue = nb(o.revue); e.coupure = nb(o.coupure); e.garrot = nb(o.garrot);
  return e;
}
/** Fusion entre deux téléphones : pour chaque ligne, la modification la plus récente gagne. */
function fusion(a, b) {
  const r = propre(a); b = propre(b);
  if (b.tReg > r.tReg) { r.foyer = b.foyer; r.jours = b.jours; r.tReg = b.tReg; }
  for (const k of ['items', 'perso', 'appris', 'plan']) for (const [i, v] of Object.entries(b[k])) if (!r[k][i] || v.t > r[k][i].t) r[k][i] = v;
  r.revue = Math.max(r.revue, b.revue);
  return r;
}
const CHAMPS = [
  ['rdv1', 'Point de rendez-vous proche', 'À pied, près de la maison'], ['rdv2', 'Point de rendez-vous éloigné', 'Si le village est inaccessible'],
  ['loin', 'Contact hors de la région', 'Nom et numéro'], ['tel', 'Numéros de la famille', 'Un par ligne', 1], ['qui', 'Qui récupère qui, qui prend le sac', '', 1],
  ['sac', 'Où est le sac d\'urgence', ''], ['elec', 'Où couper l\'électricité', 'Tableau, disjoncteur général'], ['gaz', 'Où couper le gaz', ''], ['eau', 'Où couper l\'eau', ''],
  ['piece', 'Pièce refuge', 'Souffle : centrale. Nuage toxique : en étage'], ['medoc', 'Traitements et allergies', 'Nom, dose, personne', 1], ['doc', 'Médecin, pharmacie, assurance', 'Numéros et n° de contrat', 1], ['fm', 'Radios qui passent bien à la maison', 'ici Gascogne, France Info…'],
];
const lire = () => { try { E = propre(JSON.parse((P ? P.lire() : localStorage.getItem('koalabri')) || '{}')); } catch { E = vierge(); } };
function garder() {
  const s = JSON.stringify(E); if (P) P.ecrire(s); else try { localStorage.setItem('koalabri', s); } catch { /* aperçu sans stockage */ }
  if (P) P.echeances(JSON.stringify({ revue: E.revue, l: echeances().map((x) => ({ n: x.nom, d: x.exp })) }));
}
const articles = () => KIT.map(([id, zone, cat, niv, nom, mode, q, u, note]) => ({ id, zone, cat, niv, nom, mode, q, u, note }))
  .concat(Object.entries(E.perso).filter(([, p]) => !p.sup).map(([id, p]) => ({ id, zone: p.zone, cat: 'Mes ajouts', niv: 2, nom: p.nom, mode: 'f', q: p.q, u: '', note: '', perso: 1 })));
const rond = (q, u) => (u === 'kg' || u === 'L') ? (q < 10 ? Math.ceil(q * 10 - 1e-9) / 10 : Math.ceil(q - 1e-9)) : Math.ceil(q - 1e-9);
const besoin = (a) => rond(a.mode === 'p' ? a.q * E.foyer : a.mode === 'j' ? a.q * E.foyer * E.jours : a.mode === 'c' ? a.q * E.jours : a.q, a.u);
const stock = (id) => (E.items[id]?.lots || []).reduce((s, l) => s + l.q, 0);
const fmt = (n) => (Math.round(n * 10) / 10).toString().replace('.', ',');
const qte = (n, u) => fmt(n) + (u ? ' ' + u : '');
const auj = () => { const d = new Date(); return new Date(d.getFullYear(), d.getMonth(), d.getDate()); };
const jrs = (s) => { const [a, m, j] = s.split('-').map(Number); return Math.round((new Date(a, m - 1, j) - auj()) / 864e5); };
const frD = (s) => s.split('-').reverse().join('/');
const echeances = () => articles().flatMap((a) => (E.items[a.id]?.lots || []).filter((l) => l.exp && l.q > 0).map((l) => ({ id: a.id, nom: a.nom, exp: l.exp, j: jrs(l.exp) }))).sort((x, y) => x.j - y.j);
const ALIM = ['m-cereal', 'm-legume', 'm-fruit', 'm-lait', 'm-prot', 'm-gras'];
const KG = KIT.filter((k) => ALIM.includes(k[0])).reduce((s, k) => s + k[6], 0);
function bilan() {
  const eau = (stock('m-eau') + stock('s-eau')) / (2 * E.foyer);
  const nour = ALIM.reduce((s, i) => s + stock(i), 0) / (KG * E.foyer) + stock('s-repas') / (3 * E.foyer);
  const l = articles().filter((a) => a.niv === 1 && !ALIM.includes(a.id) && a.id !== 'm-eau');
  const mat = l.reduce((s, a) => s + Math.min(1, stock(a.id) / besoin(a)), 0) / l.length;
  return { eau, nour, mat, jours: Math.floor(Math.min(eau, nour) + 1e-6) };
}

/* ---------- Navigation ---------- */
let pile = [['abri']], defil = {}, stopVue = null;
const cour = () => pile[pile.length - 1];
function va(n, a) { defil[JSON.stringify(cour())] = $('#vue').scrollTop; pile.push([n, a]); rendre(); $('#vue').scrollTop = 0; }
function onglet(n) { pile = n === 'abri' ? [['abri']] : [['abri'], [n]]; rendre(); $('#vue').scrollTop = 0; }
/** Bouton retour d'Android : renvoie false quand il faut quitter. */
window.retour = () => { if ($('#voile').classList.contains('on')) { ferme(); return true; } if (pile.length > 1) { pile.pop(); rendre(); $('#vue').scrollTop = defil[JSON.stringify(cour())] || 0; return true; } return false; };
const ONG = [['abri', 'Abri', 'abri'], ['kit', 'Kit', 'kit'], ['crises', 'Situations', 'alerte'], ['tutos', 'Tutos', 'livre'], ['outils', 'Outils', 'outil']];
const PARENT = { crise: 'crises', tuto: 'tutos', nums: 'outils', plan: 'outils', metro: 'outils', bous: 'outils', pos: 'outils', minut: 'outils', coupure: 'outils', garrot: 'outils', regl: 'outils' };
function rendre() {
  if (stopVue) { stopVue(); stopVue = null; }
  const [n, a] = cour(), y = $('#vue').scrollTop;
  $('#vue').innerHTML = fr(V[n](a)); $('#vue').scrollTop = y;
  const o = PARENT[n] || n;
  $('#nav').innerHTML = ONG.map(([k, t, i]) => `<button data-a="onglet" data-v="${k}" class="${k === o ? 'on' : ''}" ${k === o ? 'aria-current="page"' : ''}><span>${ic(i)}</span>${t}</button>`).join('');
  if (APRES[n]) stopVue = APRES[n](a) || null;
}
/** Espace insécable avant la ponctuation double, pour ne jamais la voir seule en début de ligne. */
const fr = (h) => h.replace(/ ([:;!?»])/g, '\u00a0$1').replace(/« /g, '«\u00a0');
const tete = (t, d = '') => `<div class="haut"><button class="rond" data-a="retour" aria-label="Retour">${ic('ret')}</button><h1>${t}</h1>${d}</div>`;
let tt; const toast = (m) => { const e = $('#toast'); e.textContent = m; e.classList.add('on'); clearTimeout(tt); tt = setTimeout(() => e.classList.remove('on'), 2600); };
window.toast = toast;
const ouvre = (h) => { $('#voile').innerHTML = `<div class="feuille" role="dialog">${fr(h)}</div>`; $('#voile').classList.add('on'); };
const ferme = () => { $('#voile').classList.remove('on'); $('#voile').innerHTML = ''; };

/* ---------- Écrans ---------- */
let zone = 'sac', manque = false, grp = 'Tout', cherche = '', maj = null, lampe = '', brouillon = null;
const pct = (x) => Math.round(Math.min(1, Math.max(0, x)) * 100);
const jauge = (n, x, d, c = 'y') => `<div class="jauge"><span>${n}</span><div class="barre"><i style="width:${pct(x)}%;background:var(--${c})"></i></div><span>${d}</span></div>`;
const jour = (n) => n >= 10 ? Math.floor(n) + ' j' : fmt(Math.floor(n * 10) / 10) + ' j';
const sources = (l) => `<div class="src">Sources${l.map((k) => S[k][1] ? `<button data-a="lien" data-v="${esc(S[k][1])}">${esc(S[k][0])}</button>` : `<div>${esc(S[k][0])}</div>`).join('')}</div>`;
/* Une couleur par famille de gestes */
const GR = { Nature: 'g-nat', Secourir: 'g-sec', Eau: 'g-eau', Manger: 'g-man', 'Se protéger': 'g-pro', Maison: 'g-mai', 'S\'organiser': 'g-org', 'S\'orienter': 'g-ori' };
/* Miniatures gardées en mémoire : sans ça, chaque passage sur la liste les redécode et sature l'affichage */
const minis = new Map();
const vue = (t) => { const h = GE.cle(t.id, 'des'); for (const [u] of h.matchAll(/img\/mini\/[^"]+/g)) if (!minis.has(u)) { const i = new Image(); i.src = u; minis.set(u, i); } return h; };
/* Ordre des familles dans les puces */
const FAM = ['Secourir', 'Eau', 'Manger', 'Nature', 'S\'orienter', 'Se protéger', 'Maison', 'S\'organiser'];
const carteTuto = (t) => `<button class="tuto ${GR[t.g]}" data-a="tuto" data-v="${t.id}">${vue(t)}<span>${t.t}${E.appris[t.id]?.ok ? ic('ok') : ''}</span></button>`;
const faits = {}; // étapes cochées pendant une situation, oubliées à la fermeture
const bandeau = (sc, t, d = '', ret = 0) => `<header class="ban ${ret ? 'haute' : ''}">${Z.scene(sc)}${ret ? `<button class="rond ret" data-a="retour" aria-label="Retour">${ic('ret')}</button>` : ''}<div><h1>${t}</h1>${d}</div></header>`;
const ligTuto = (id) => { const t = TUTOS.find((x) => x.id === id); return `<button class="lig" data-a="tuto" data-v="${id}"><span class="vig ${GR[t.g]}">${vue(t)}</span><span class="tx"><b>${t.t}</b></span>${ic('ch')}</button>`; };
const ligItem = (a) => {
  const s = stock(a.id), b = besoin(a), ok = s >= b, exp = (E.items[a.id]?.lots || []).filter((l) => l.exp && l.q > 0).map((l) => l.exp).sort()[0], j = exp ? jrs(exp) : 999;
  const info = j < 0 ? `<small class="al">Périmé depuis le ${frD(exp)}</small>` : j <= 60 ? `<small class="bi">À consommer avant le ${frD(exp)}</small>` : a.niv === 1 ? '' : `<small>${a.niv === 2 ? 'Utile' : 'Confort'}</small>`;
  return `<div class="lig ${ok ? 'pret' : ''}"><button class="corps" data-a="item" data-v="${a.id}"><span class="med ${s > 0 ? '' : 'abs'}">${Z.objet(a.id)}</span><span class="tx"><b>${esc(a.nom)}</b>${info}<small class="qt">${ok ? qte(s, a.u) : s > 0 ? fmt(s) + ' sur ' + qte(b, a.u) : 'Il en faut ' + qte(b, a.u)}</small></span></button><button class="cob" data-a="coche" data-v="${a.id}" aria-label="${ok ? 'Décocher' : 'Cocher'} ${esc(a.nom)}"><span class="co ${ok ? 'ok' : s > 0 ? 'mi' : ''}">${ok ? ic('ok') : ''}</span></button></div>`;
};
const V = {
  abri() {
    const b = bilan(), man = articles().filter((a) => a.niv === 1 && stock(a.id) < besoin(a)), ech = echeances().filter((x) => x.j <= 60);
    const vieux = E.revue && Date.now() - E.revue > 182 * 864e5, rien = !Object.values(E.items).some((i) => i.lots.length);
    const baie = (n, x, d, z) => `<button data-a="versKit" data-v="${z}">${n}<b>${d}</b><span class="barre"><i style="width:${pct(x)}%"></i></span></button>`;
    return `<header class="accueil">${Z.refuge(Math.min(1, b.eau / E.jours), Math.min(1, b.nour / E.jours), b.mat)}
      <div class="enseigne"><img src="logo.webp" alt=""><h1>Koalabri</h1><button class="rond" data-a="va" data-v="regl" aria-label="Réglages">${ic('regl')}</button></div>
      <div class="jours"><b>${b.jours}</b><span>jour${b.jours > 1 ? 's' : ''} d'autonomie<small>Objectif : ${E.jours} jours pour ${E.foyer}</small></span></div></header>
    <div class="baies">${baie('Eau', b.eau / E.jours, jour(b.eau), 'maison')}${baie('Nourriture', b.nour / E.jours, jour(b.nour), 'maison')}${baie('Matériel', b.mat, pct(b.mat) + ' %', 'sac')}</div>
    ${maj ? `<div class="maj"><div>Version ${esc(maj)} disponible<span id="majp"></span></div><button data-a="installer">Installer</button></div>` : ''}
    <button class="crise-btn" data-a="onglet" data-v="crises">${Z.objet('sos')}<span>Ça arrive maintenant<small>Les bons réflexes, pas à pas</small></span>${ic('ch')}</button>
    <div class="rapide"><button data-a="va" data-v="nums">${Z.objet('tel')}Urgences</button><button data-a="lampe" class="${lampe === 'on' ? 'on' : ''}">${Z.objet('s-lampe')}Lampe</button><button data-a="sos" class="${lampe === 'sos' ? 'on' : ''}">${Z.objet('sos')}SOS</button><button data-a="va" data-v="pos">${Z.objet('s-carte')}Position</button></div>
    ${E.coupure ? `<h2>Coupure en cours</h2><div class="liste">${ol('coupure', 'eclair', 'Sans courant depuis ' + duree(Date.now() - E.coupure), 'Voir ce qui tient encore au froid')}</div>` : ''}
    ${ech.length ? `<h2>À consommer bientôt</h2><div class="liste">${ech.slice(0, 4).map((x) => `<button class="lig" data-a="item" data-v="${x.id}"><span class="med">${Z.objet(x.id)}</span><span class="tx"><b>${esc(x.nom)}</b><small class="${x.j < 0 ? 'al' : 'bi'}">${x.j < 0 ? 'Périmé depuis le ' : 'Avant le '}${frD(x.exp)}</small></span>${ic('ch')}</button>`).join('')}</div>` : ''}
    <h2>${rien ? 'Commence par là' : man.length ? 'Prochains achats' : 'Kit complet'}</h2>
    ${man.length ? `<div class="liste">${man.slice(0, 4).map(ligItem).join('')}</div><button class="btn sec" style="margin-top:10px" data-a="versKit" data-v="">Voir les ${man.length} indispensables manquants</button>` : '<p>Tous les indispensables sont là. Pense à les vérifier deux fois par an.</p>'}
    ${vieux ? `<button class="btn" style="margin-top:10px" data-a="revue">J'ai vérifié tout le kit</button>` : ''}
    <h2>Se préparer</h2><div class="duo large"><button class="porte" data-a="va" data-v="plan">${Z.scene('sac')}<span>Mon plan<small>${CHAMPS.filter(([k]) => E.plan[k]?.v).length} infos sur ${CHAMPS.length}</small></span></button><button class="porte" data-a="onglet" data-v="tutos">${Z.scene('tutos')}<span>Tutos<small>${Object.values(E.appris).filter((x) => x.ok).length} gestes sur ${TUTOS.length}</small></span></button></div>`;
  },
  kit() {
    const l = articles().filter((a) => a.zone === zone && (!manque || stock(a.id) < besoin(a))), cats = [...new Set(l.map((a) => a.cat))];
    const tous = articles().filter((a) => a.zone === zone), prets = tous.filter((a) => stock(a.id) >= besoin(a)).length;
    return `${bandeau(zone, zone === 'sac' ? 'Le sac 72 h' : 'La réserve', `<button class="rond" data-a="courses" aria-label="Partager la liste de courses">${ic('part')}</button><button class="rond" data-a="nouveau" aria-label="Ajouter un article">${ic('plus')}</button>`)}
    <div class="seg"><button data-a="zone" data-v="sac" class="${zone === 'sac' ? 'on' : ''}">Sac 72 h</button><button data-a="zone" data-v="maison" class="${zone === 'maison' ? 'on' : ''}">Réserve ${E.jours} jours</button></div>
    <div class="avance"><span class="barre"><i style="width:${pct(prets / tous.length)}%"></i></span><b>${prets} / ${tous.length}</b></div>
    <p>${zone === 'sac' ? 'Prêt à partir, près de la porte. Indispensables tirés de la liste officielle.' : 'Pour rester chez soi sans aide. Touche un nom pour noter quantité et date.'}</p>
    <div class="puces" style="margin-top:14px"><button data-a="manque" class="${manque ? 'on' : ''}">Manquants</button><button data-a="va" data-v="regl">${E.foyer} personne${E.foyer > 1 ? 's' : ''}, ${E.jours} jours</button></div>
    ${cats.map((c) => { const x = l.filter((a) => a.cat === c), t = tous.filter((a) => a.cat === c), n = t.filter((a) => stock(a.id) >= besoin(a)).length; return `<div class="cat"><h2>${esc(c)}</h2><span class="${n === t.length ? 'fait' : ''}">${n} / ${t.length}</span></div><div class="liste">${x.map(ligItem).join('')}</div>`; }).join('') || '<div class="vide">Rien ne manque ici.</div>'}
    ${zone === 'maison' ? sources(['RES', 'TR', 'GEN']) : sources(['TR', 'GEN'])}`;
  },
  crises: () => `<div class="haut"><h1>Que se passe-t-il ?</h1></div><button class="num appel" data-a="appel" data-v="112"><b>112</b><span class="tx">Quelqu'un est en danger : appelle</span>${ic('tel')}</button>
    <div class="tuiles" style="margin-top:12px">${CRISES.map((c) => `<button class="tuile" data-a="crise" data-v="${c.id}">${Z.scene(c.id)}<span>${c.t}</span></button>`).join('')}</div>`,
  crise(id) {
    const c = CRISES.find((x) => x.id === id), f = faits[id] ||= new Set();
    return `${bandeau(id, c.t, '', 1)}<div class="cle ${c.c}">${c.top}</div>${boutonVoix('crise', id)}<h2>Tout de suite</h2><div class="etapes">${c.p.map((x, i) => `<button class="${f.has(i) ? 'fait' : ''}" data-a="etape" data-v="${id}" data-p="${i}" aria-pressed="${f.has(i)}"><i>${f.has(i) ? ic('ok') : i + 1}</i><span>${x}</span></button>`).join('')}</div>
    <div class="bloc non"><h2>À ne pas faire</h2><ul class="pt non">${c.no.map((x) => `<li>${x}</li>`).join('')}</ul></div>
    <h2>Les gestes utiles</h2><div class="glisse">${c.tu.map((k) => carteTuto(TUTOS.find((t) => t.id === k))).join('')}</div>
    <div class="bloc"><h2>Après</h2><ul class="pt">${c.r.map((x) => `<li>${x}</li>`).join('')}</ul></div><div class="bloc"><h2>S'y préparer</h2><ul class="pt">${c.a.map((x) => `<li>${x}</li>`).join('')}</ul></div>${sources(c.s)}`;
  },
  tutos: () => `${bandeau('tutos', 'Tutos')}<label class="cher">${ic('loupe')}<input id="ch" type="search" placeholder="Eau, brûlure, gaz…" value="${esc(cherche)}" aria-label="Chercher un tuto"></label>
    <div class="puces">${['Tout', ...FAM].map((g) => `<button data-a="grp" data-v="${esc(g)}" class="${g === grp ? 'on' : ''}">${esc(g)}</button>`).join('')}</div><div id="lt">${listeTutos()}</div>`,
  tuto(id) {
    const t = TUTOS.find((x) => x.id === id), ok = E.appris[id]?.ok, o = { metronome: ['metro', '', 'Lancer le rythme du massage'], garrot: ['garrot', '', 'Noter l\'heure du garrot'], coupure: ['coupure', '', 'Suivre une coupure'], min5: ['minut', 5, 'Minuteur 5 minutes'], min20: ['minut', 20, 'Minuteur 20 minutes'], min30: ['minut', 30, 'Minuteur 30 minutes'] }[t.outil];
    return `<header class="planche ${GR[t.g]}">${tete(t.t)}${vue(t).replaceAll('img/mini/', 'img/')}</header><div class="cle">${t.k}</div>${o ? `<button class="btn dan" style="background:var(--b)" data-a="va" data-v="${o[0]}" data-p="${o[1]}">${ic('temps')}${o[2]}</button>` : ''}${boutonVoix('tuto', id)}
    <ol class="et">${t.e.map((x, i) => { const d = GE.cles.includes(id) ? GE.svg(id, i) : ''; return d ? `<li class="ill ${GR[t.g]}">${d}<div><i>${i + 1}</i><span>${x}</span></div></li>` : `<li><span>${x}</span></li>`; }).join('')}</ol>${t.w ? `<div class="war">${ic('alerte')}<span>${t.w}</span></div>` : ''}
    <button class="btn ${ok ? 'sec' : ''}" style="margin-top:14px" data-a="appris" data-v="${id}">${ok ? ic('ok') + 'Appris' : 'Je sais faire'}</button>
    ${t.g === 'Secourir' ? '<p style="margin-top:16px">Une fiche ne remplace pas une formation : Premiers secours citoyen, une journée, avec les pompiers, la Croix-Rouge ou la Protection civile.</p>' : ''}${sources(t.s)}`;
  },
  outils: () => `${bandeau('outils', 'Outils')}
    <div class="duo"><button class="gros-outil ${lampe === 'on' ? 'on' : ''}" data-a="lampe">${Z.objet('s-lampe')}<span>Lampe<small>${lampe === 'on' ? 'Allumée' : 'Éteinte'}</small></span></button><button class="gros-outil ${lampe === 'sos' ? 'on' : ''}" data-a="sos">${Z.objet('sos')}<span>SOS<small>${lampe === 'sos' ? 'Allumé' : 'En morse'}</small></span></button></div>
    <h2>Secourir</h2><div class="liste">${ol('nums', 'tel', 'Numéros d\'urgence', '112, 15, 18, 17, 114, antipoison')}${ol('metro', 'coeur', 'Rythme du massage cardiaque', 'Compte les compressions pour toi')}${ol('garrot', 'm-garrot', 'Heure du garrot', 'À donner aux secours')}</div>
    <h2>Se repérer</h2><div class="liste">${ol('pos', 's-carte', 'Ma position GPS', 'Marche sans réseau')}${ol('bous', 'boussole', 'Boussole', 'Marche sans réseau')}</div>
    <h2>Tenir</h2><div class="liste">${ol('coupure', 'eclair', 'Suivi d\'une coupure', 'Ce qui tient encore au froid')}${ol('minut', 'minuteur', 'Minuteurs', 'Eau bouillie, brûlure, désinfection', 5)}${ol('plan', 's-papiers', 'Mon plan', 'Rendez-vous, contacts, coupures')}</div>
    <h2>Appli</h2><div class="liste">${ol('regl', 'regl', 'Réglages et partage', 'Foyer, durée, envoyer à Cindy')}</div>`,
  nums: () => `${tete('Urgences')}${NUMS.map(([n, t, s, g, m]) => `<button class="num ${g ? '' : 'pt'}" data-a="${m || 'appel'}" data-v="${n.replace(/ /g, '')}">${g ? `<b>${n}</b>` : ''}<span class="tx">${t}<small>${g ? s : n + ' · ' + s}</small></span>${ic('tel')}</button>`).join('')}<p style="margin-top:12px">Koalabri ouvre le clavier avec le numéro prêt : c'est toi qui lances l'appel.</p>`,
  plan: () => `${tete('Mon plan', `<button class="rond" data-a="partplan" aria-label="Partager le plan">${ic('part')}</button>`)}<p style="margin-bottom:16px">Reste sur ton téléphone, sauf si tu le partages. Garde aussi une copie papier dans le sac.</p>
    ${CHAMPS.map(([k, n, h, m]) => `<label class="champ"><span>${n}</span>${m ? `<textarea data-c="${k}" placeholder="${esc(h)}">${esc(E.plan[k]?.v)}</textarea>` : `<input data-c="${k}" placeholder="${esc(h)}" value="${esc(E.plan[k]?.v)}">`}</label>`).join('')}`,
  metro: () => `${tete('Massage cardiaque')}<div class="seg"><button data-a="mode" data-v="30" class="${mode === 30 ? 'on' : ''}">Adulte 30:2</button><button data-a="mode" data-v="15" class="${mode === 15 ? 'on' : ''}">Enfant 15:2</button><button data-a="mode" data-v="0" class="${mode === 0 ? 'on' : ''}">Sans souffler</button></div>
    <div class="pouls" id="po">0</div><button class="btn dan" id="mb" data-a="metro">Démarrer</button><button class="btn sec" style="margin-top:10px" data-a="appel" data-v="112">${ic('tel')}Appeler le 112</button><p style="margin-top:16px">110 compressions par minute. Appuie à chaque bip et relâche complètement. Changez de sauveteur toutes les 2 minutes.</p>`,
  bous: () => `${tete('Boussole')}<svg class="boussole" viewBox="-130 -130 260 260"><circle r="122" fill="#D9A520"/><circle r="114" fill="#8a6410"/><path d="M0-128l9 16h-18z" fill="#ffd23f"/><g id="ro"><circle r="106" fill="#0b1730" stroke="#253661" stroke-width="4"/>${Array.from({ length: 36 }, (_, i) => `<path d="M0-104V${i % 9 ? -96 : -88}" stroke="#9aa8c7" stroke-width="2" transform="rotate(${i * 10})"/>`).join('')}${[['N', 0, '#ff5964'], ['E', 90, '#eef2fb'], ['S', 180, '#eef2fb'], ['O', 270, '#eef2fb']].map(([t, a, c]) => `<text y="-62" text-anchor="middle" font-size="26" font-weight="900" fill="${c}" transform="rotate(${a})">${t}</text>`).join('')}<path d="M0-46L11 0H-11Z" fill="#ff5964"/><path d="M0 46L11 0H-11Z" fill="#c9d3ea"/></g></svg><div class="plein"><div class="t" id="de">–</div><p id="di">Tiens le téléphone à plat, loin du métal.</p></div>`,
  pos: () => `${tete('Ma position')}<div class="plein" id="ps"><p>Recherche des satellites… Dehors, c'est plus rapide.</p></div><p style="margin-top:16px">Dicte ces deux nombres aux secours. Le GPS marche sans réseau ni forfait.</p>`,
  minut: (n) => `${tete('Minuteur')}<div class="seg">${[5, 10, 20, 30].map((m) => `<button data-a="duree" data-v="${m}" class="${m === dur ? 'on' : ''}">${m} min</button>`).join('')}</div><div class="plein"><div class="t" id="mi" style="margin:34px 0">${dur}:00</div></div><button class="btn" id="mib" data-a="minut">Démarrer</button><p style="margin-top:16px">5 min : eau à gros bouillons. 20 min : brûlure sous l'eau. 30 min : eau de Javel. Garde Koalabri ouverte : l'écran reste allumé.</p>`,
  coupure() {
    if (!E.coupure) return `${tete('Coupure de courant')}<p style="margin-bottom:16px">Koalabri compte le temps et te dit ce qui est encore bon dans le frigo et le congélateur.</p><label class="champ"><span>Début de la coupure</span><input type="datetime-local" id="cd" value="${local(new Date())}" style="color-scheme:dark"></label><button class="btn" data-a="coupdeb">Lancer le suivi</button>${sources(['FROID'])}`;
    const h = (Date.now() - E.coupure) / 36e5, r = (n, m) => jauge(n, 1 - h / m, h < m ? duree((m - h) * 36e5) : 'fini', h < m ? 'g' : 'r');
    return `${tete('Coupure de courant')}<div class="hero"><div class="u">Sans courant depuis</div><div class="n" style="font-size:56px;margin:8px 0 6px">${duree(h * 36e5)}</div></div><div class="cv">${r('Frigo fermé', 4)}${r('Congel. à moitié', 24)}${r('Congel. plein', 48)}</div><p style="margin:14px 0">Si les portes restent fermées. Au-delà, trie avant de manger.</p><div class="liste">${ligTuto('froid')}${ligTuto('cuisiner')}${ligTuto('batterie')}</div><button class="btn" style="margin-top:14px" data-a="coupfin">Le courant est revenu</button>${sources(['FROID'])}`;
  },
  garrot: () => `${tete('Heure du garrot')}${E.garrot ? `<div class="plein"><p>Posé à</p><div class="t">${heure(E.garrot)}</div><p style="margin-top:10px">Il y a ${duree(Date.now() - E.garrot)}</p></div><div class="war">${ic('alerte')}<span>Ne le desserre pas. Écris aussi l'heure sur la personne.</span></div><button class="btn sec" data-a="garfin">Effacer</button>` : `<p style="margin-bottom:16px">Appuie au moment où le saignement s'arrête.</p><button class="btn dan" data-a="gardeb">Garrot posé maintenant</button>`}<div class="liste" style="margin-top:14px">${ligTuto('garrot')}${ligTuto('hemo')}</div>`,
  regl: () => `${tete('Réglages')}<label class="champ"><span>Personnes à couvrir</span></label><div class="pas" style="margin:-10px 0 18px"><button data-a="foyer" data-v="-1" aria-label="Moins">${ic('moins')}</button><b>${E.foyer}</b><button data-a="foyer" data-v="1" aria-label="Plus">${ic('plus')}</button></div>
    <label class="champ"><span>Durée de la réserve</span></label><div class="seg" style="margin-top:-10px">${[[3, '3 j'], [14, '14 j'], [30, '1 mois'], [60, '2 mois'], [90, '3 mois']].map(([j, t]) => `<button data-a="jours" data-v="${j}" class="${E.jours === j ? 'on' : ''}">${t}</button>`).join('')}</div>
    <div class="cv"><p>Eau à boire : <b style="color:var(--t)">${2 * E.foyer * E.jours} L</b><br>Nourriture : <b style="color:var(--t)">environ ${Math.round(KG * E.foyer * E.jours)} kg</b></p></div>
    <h2>Partager le kit</h2><p style="margin-bottom:12px">Envoie ton kit et ton plan à l'autre téléphone. À l'arrivée, Koalabri fusionne : la modification la plus récente gagne. Le plan contient vos infos de santé si tu les as notées.</p>
    <div class="duo"><button class="btn" data-a="exporter">Envoyer</button><button class="btn sec" data-a="importer">Recevoir</button></div>
    <h2>Rappels</h2><button class="btn sec" data-a="notifs">Activer les rappels de péremption</button><p style="margin-top:10px">Un mois avant chaque date, puis une semaine avant. Et tout le kit deux fois par an.</p>
    <h2>Appli</h2><button class="btn sec" data-a="verif">Chercher une mise à jour</button><img class="affiche" src="logo.webp" alt=""><p style="margin-top:14px">Koalabri ${P ? esc(P.version()) : 'aperçu'}. Les consignes des autorités passent toujours avant cette appli.</p>`,
};
function ol(v, i, t, s, p = '') { return `<button class="lig" data-a="va" data-v="${v}" data-p="${p}"><span class="med">${Z.objet(i)}</span><span class="tx"><b>${t}</b>${s ? `<small>${s}</small>` : ''}</span>${ic('ch')}</button>`; }
const plat = (s) => s.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase();
function listeTutos() {
  const q = plat(cherche).split(/\s+/).filter(Boolean), l = TUTOS.filter((t) => (grp === 'Tout' || q.length || t.g === grp) && q.every((m) => plat([t.t, t.k, t.g, ...t.e].join(' ')).includes(m)));
  return l.length ? `<div class="tuiles">${l.map(carteTuto).join('')}</div>` : '<div class="vide">Aucun tuto avec ces mots.</div>';
}
const heure = (t) => new Date(t).toLocaleTimeString('fr-FR', { hour: '2-digit', minute: '2-digit' });
const duree = (ms) => { const m = Math.max(0, Math.floor(ms / 6e4)); return m < 60 ? m + ' min' : m < 2880 ? Math.floor(m / 60) + ' h ' + String(m % 60).padStart(2, '0') : Math.floor(m / 1440) + ' j ' + Math.floor(m % 1440 / 60) + ' h'; };
const local = (d) => new Date(d - d.getTimezoneOffset() * 6e4).toISOString().slice(0, 16);

/* ---------- Outils vivants ---------- */
let mode = 30, dur = 5, son = null, metOn = null;
function bip(f = 880, d = .07) { try { son ||= new AudioContext(); son.resume(); const o = son.createOscillator(), g = son.createGain(); o.frequency.value = f; g.gain.setValueAtTime(.5, son.currentTime); g.gain.exponentialRampToValueAtTime(.001, son.currentTime + d); o.connect(g).connect(son.destination); o.start(); o.stop(son.currentTime + d); } catch { /* pas de son */ } }
const eveil = (b) => P && P.eveil(b);
function metronome() {
  if (metOn) { metOn(); return; }
  let n = 0, id, vif = true, suite = performance.now(); eveil(true); $('#mb').textContent = 'Arrêter';
  const pas = 60000 / 110, tic = () => {
    if (!vif) return; const e = $('#po'); if (!e) return;
    if (mode && n === mode) { e.className = 'pouls air'; e.innerHTML = '2 insuf-<br>flations'; bip(520, .4); n = 0; suite = performance.now() + 5000; id = setTimeout(tic, 5000); return; }
    n++; e.className = 'pouls bat'; e.textContent = n; bip(); if (P) P.vibre(40); setTimeout(() => { if (e.classList.contains('bat')) e.className = 'pouls'; }, 150);
    suite += pas; id = setTimeout(tic, Math.max(0, suite - performance.now()));
  };
  metOn = () => { vif = false; clearTimeout(id); metOn = null; eveil(false); const b = $('#mb'); if (b) { b.textContent = 'Démarrer'; $('#po').className = 'pouls'; $('#po').textContent = '0'; } };
  tic();
}
let minOn = null;
function minuteur() {
  if (minOn) { minOn(); return; }
  const fin = Date.now() + dur * 6e4; eveil(true); $('#mib').textContent = 'Arrêter';
  const id = setInterval(() => {
    const r = Math.max(0, Math.ceil((fin - Date.now()) / 1000)), e = $('#mi'); if (e) e.textContent = Math.floor(r / 60) + ':' + String(r % 60).padStart(2, '0');
    if (!r) { minOn(); if (e) e.textContent = 'Fini'; [0, 400, 800, 1200].forEach((d) => setTimeout(() => { bip(990, .3); if (P) P.vibre(300); }, d)); }
  }, 250);
  minOn = () => { clearInterval(id); minOn = null; eveil(false); const b = $('#mib'); if (b) { b.textContent = 'Démarrer'; $('#mi').textContent = dur + ':00'; } };
}
const VENTS = ['nord', 'nord-est', 'est', 'sud-est', 'sud', 'sud-ouest', 'ouest', 'nord-ouest'];
window.cap = (d) => { const r = $('#ro'); if (!r) return; r.setAttribute('transform', `rotate(${-d})`); $('#de').textContent = Math.round(d) % 360 + '°'; $('#di').textContent = 'Tu regardes vers : ' + VENTS[Math.round(d / 45) % 8]; };
let posi = null;
window.position = (la, lo, pr) => { const e = $('#ps'); if (!e) return; if (la === null) { e.innerHTML = `<p>${esc(lo)}</p><button class="btn" style="margin-top:14px" data-a="pos">Réessayer</button>`; return; }
  posi = la.toFixed(5) + ', ' + lo.toFixed(5); e.innerHTML = `<div class="t" style="font-size:40px;line-height:1.25">${la.toFixed(5)}<br>${lo.toFixed(5)}</div><p style="margin:10px 0 18px">Latitude puis longitude, à ${Math.round(pr)} m près</p><div class="duo"><button class="btn" data-a="partpos">Envoyer</button><button class="btn sec" data-a="pos">Actualiser</button></div>`; };
window.etatLampe = (s) => { lampe = s; if (['abri', 'outils'].includes(cour()[0])) rendre(); };
window.majTrouvee = (v, main) => { if (v) { maj = v; if (cour()[0] === 'abri') rendre(); if (main) { onglet('abri'); } } else if (main) toast('Koalabri est à jour'); };
window.majProgres = (p) => { const e = $('#majp'); if (e) e.textContent = ' : ' + p + ' %'; };
window.recu = (s) => { try { const o = JSON.parse(s); if (o.appli !== 'koalabri') throw 0; E = fusion(E, o.etat); garder(); ferme(); rendre(); toast('Kit et plan fusionnés'); } catch { toast('Ce fichier ne vient pas de Koalabri'); } };
const APRES = {
  tutos() { const i = $('#ch'); i.oninput = () => { cherche = i.value; $('#lt').innerHTML = fr(listeTutos()); }; },
  plan() { document.querySelectorAll('[data-c]').forEach((e) => { e.oninput = () => { E.plan[e.dataset.c] = { v: e.value, t: Date.now() }; garder(); }; }); },
  metro: () => () => metOn && metOn(),
  minut: () => () => minOn && minOn(),
  bous() { if (P) { P.boussole(true); return () => P.boussole(false); } window.cap(0); },
  pos() { if (P) P.position(); else window.position(43.70998, -1.05372, 6); },
  coupure() { const id = setInterval(() => E.coupure && rendre(), 60000); return () => clearInterval(id); },
  garrot() { const id = setInterval(() => E.garrot && rendre(), 30000); return () => clearInterval(id); },
};

/* ---------- Feuille d'un article ---------- */
function feuille() {
  const { a, lots } = brouillon, s = lots.reduce((x, l) => x + l.q, 0), b = besoin(a);
  ouvre(`${Z.objet(a.id)}<h2>${esc(a.nom)}</h2><p>${esc(a.note)}</p><div class="cv" style="background:var(--c2);margin:0 0 16px"><div class="jauge" style="margin:0;grid-template-columns:1fr auto"><div class="barre"><i style="width:${pct(s / b)}%"></i></div><span id="tot">${fmt(s)} / ${qte(b, a.u)}</span></div></div>
  ${lots.map((l, i) => `<div class="lot"><input class="q" inputmode="decimal" data-l="${i}" value="${fmt(l.q)}" aria-label="Quantité"><input class="d" type="date" data-l="${i}" value="${l.exp}" aria-label="À consommer avant"><button class="x" data-a="lotx" data-v="${i}" aria-label="Supprimer cette ligne">${ic('poub')}</button></div>`).join('')}
  <button class="btn sec" data-a="lotp">${ic('plus')}${lots.length ? 'Autre quantité ou autre date' : 'J\'en ai'}</button><p style="margin:10px 0 16px;font-size:14px">Quantité, puis date limite si le produit en a une.</p>
  <div class="duo">${a.perso ? '<button class="btn sec al" data-a="persox">Supprimer</button>' : '<button class="btn sec" data-a="ferme">Annuler</button>'}<button class="btn" data-a="itemok">Enregistrer</button></div>`);
  $('#voile').querySelectorAll('input').forEach((e) => { e.oninput = () => { const l = lots[+e.dataset.l]; if (e.classList.contains('q')) l.q = nb(e.value.replace(',', '.')); else l.exp = dateOk(e.value); const t = lots.reduce((x, y) => x + y.q, 0); $('#tot').textContent = fmt(t) + ' / ' + qte(b, a.u); $('.feuille .barre i').style.width = pct(t / b) + '%'; }; });
}
const poser = (id, lots) => { E.items[id] = { lots, t: Date.now() }; E.revue ||= Date.now(); garder(); rendre(); };
const partage = (titre, txt) => { if (P) P.partager(titre, txt); else toast('Partage disponible sur le téléphone'); };

/* ---------- Actions ---------- */
const A = {
  onglet, retour: () => window.retour(), va: (v, p) => { if (v === 'minut' && p) dur = +p; va(v); }, crise: (v) => va('crise', v), tuto: (v) => va('tuto', v),
  versKit(v) { if (v) { zone = v; manque = false; } else { manque = true; zone = articles().some((a) => a.zone === 'sac' && a.niv === 1 && stock(a.id) < besoin(a)) ? 'sac' : 'maison'; } onglet('kit'); },
  etape(v, p) { const f = faits[v]; if (f.has(+p)) f.delete(+p); else f.add(+p); rendre(); },
  zone: (v) => { zone = v; rendre(); }, manque: () => { manque = !manque; rendre(); }, grp: (v) => { grp = v; cherche = ''; rendre(); },
  coche(v) { const a = articles().find((x) => x.id === v), s = stock(v), b = besoin(a); if (s >= b) { if ((E.items[v].lots).some((l) => l.exp) || E.items[v].lots.length > 1) { A.item(v); return; } poser(v, []); } else poser(v, [...(E.items[v]?.lots || []).filter((l) => l.q > 0), { q: Math.round((b - s) * 10) / 10, exp: '' }]); },
  item(v) { const a = articles().find((x) => x.id === v); brouillon = { a, lots: structuredClone(E.items[v]?.lots || []) }; feuille(); },
  lotp() { const { a, lots } = brouillon; lots.push({ q: Math.max(0, Math.round((besoin(a) - lots.reduce((x, l) => x + l.q, 0)) * 10) / 10) || 1, exp: '' }); feuille(); },
  lotx(v) { brouillon.lots.splice(+v, 1); feuille(); }, itemok() { const { a, lots } = brouillon; ferme(); poser(a.id, lots.filter((l) => l.q > 0)); }, ferme,
  nouveau: () => ouvre(`<h2>Ajouter un article</h2><p>Il ira dans ${zone === 'sac' ? 'le sac 72 h' : 'la réserve maison'}.</p><label class="champ"><span>Nom</span><input id="nn" maxlength="80"></label><label class="champ"><span>Quantité voulue</span><input id="nq" inputmode="decimal" value="1"></label><div class="duo"><button class="btn sec" data-a="ferme">Annuler</button><button class="btn" data-a="nouvok">Ajouter</button></div>`),
  nouvok() { const n = $('#nn').value.trim(); if (!n) { toast('Donne-lui un nom'); return; } E.perso['x-' + Date.now().toString(36) + Math.floor(Math.random() * 1e6).toString(36)] = { nom: n, zone, q: nb($('#nq').value.replace(',', '.'), 1) || 1, t: Date.now(), sup: false }; garder(); ferme(); rendre(); },
  persox() { const id = brouillon.a.id; E.perso[id] = { ...E.perso[id], sup: true, t: Date.now() }; garder(); ferme(); rendre(); },
  courses() { const l = articles().filter((a) => a.zone === zone && a.niv < 3 && stock(a.id) < besoin(a)); if (!l.length) { toast('Rien à acheter'); return; } partage('Courses Koalabri', 'À acheter :\n' + l.map((a) => `- ${a.nom} : ${qte(besoin(a) - stock(a.id), a.u)}`).join('\n')); },
  appris(v) { E.appris[v] = { ok: !E.appris[v]?.ok, t: Date.now() }; garder(); rendre(); }, revue() { E.revue = Date.now(); garder(); rendre(); toast('Noté, prochain contrôle dans 6 mois'); },
  lien: (v) => P ? P.lien(v) : window.open(v), appel: (v) => P ? P.appeler(v) : toast('Appel : ' + v), sms: (v) => P ? P.sms(v) : toast('SMS : ' + v),
  lampe: () => P ? P.lampe(lampe === 'on' ? '' : 'on') : window.etatLampe(lampe === 'on' ? '' : 'on'), sos: () => P ? P.lampe(lampe === 'sos' ? '' : 'sos') : window.etatLampe(lampe === 'sos' ? '' : 'sos'),
  mode(v) { mode = +v; rendre(); }, metro: metronome, duree(v) { dur = +v; rendre(); }, minut: minuteur, pos: () => rendre(), partpos: () => partage('Ma position', `Je suis ici : ${posi}\nhttps://www.google.com/maps?q=${posi.replace(' ', '')}`),
  coupdeb() { const t = new Date($('#cd').value).getTime(); E.coupure = t && t <= Date.now() ? t : Date.now(); garder(); rendre(); }, coupfin() { E.coupure = 0; garder(); window.retour(); }, gardeb() { E.garrot = Date.now(); garder(); rendre(); }, garfin() { E.garrot = 0; garder(); rendre(); },
  foyer(v) { E.foyer = Math.min(20, Math.max(1, E.foyer + +v)); E.tReg = Date.now(); garder(); rendre(); }, jours(v) { E.jours = +v; E.tReg = Date.now(); garder(); rendre(); },
  partplan: () => partage('Plan familial', 'Plan familial\n\n' + CHAMPS.filter(([k]) => E.plan[k]?.v).map(([k, n]) => n + ' :\n' + E.plan[k].v).join('\n\n')),
  exporter: () => P ? P.exporter(JSON.stringify({ appli: 'koalabri', etat: { ...E, coupure: 0, garrot: 0 } })) : toast('Disponible sur le téléphone'), importer: () => P ? P.importer() : toast('Disponible sur le téléphone'),
  notifs: () => P && P.notifs(), verif: () => P && P.chercherMaj(true), installer: () => P && P.installerMaj(),
};
document.addEventListener('click', (e) => { if (e.target.id === 'voile') { ferme(); return; } const b = e.target.closest('[data-a]'); if (b && A[b.dataset.a]) A[b.dataset.a](b.dataset.v, b.dataset.p); });
window.marge = (h) => document.documentElement.style.setProperty('--haut', h + 'px');
if (P) window.marge(P.marge());
lire(); garder(); rendre();
if (P) { P.chercherMaj(false); P.pret(); }
