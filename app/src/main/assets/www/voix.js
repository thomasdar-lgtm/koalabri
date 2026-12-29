'use strict';
/* Lecture à voix haute d'un tuto ou d'une situation, étape par étape, les mains libres. La voix est celle du téléphone (Voix.kt). */
let lec = null, voixId = 0;
const PAUSE = 1500; // silence entre deux étapes
/** Ce que les voix lisent mal : unités abrégées, numéros de téléphone, parenthèses. */
const oral = (s) => s.replace(/<[^>]+>/g, ' ')
  .replace(/\b0 800 47 33 33\b/g, '0 800, 47, 33, 33').replace(/\b(\d\d) (\d\d) (\d\d) (\d\d) (\d\d)\b/g, '$1, $2, $3, $4, $5')
  .replace(/\b1,50 m\b/g, '1 mètre 50').replace(/(\d+)\.(\d) FM/g, '$1,$2 FM')
  .replace(/(\d) cm(?![a-zà-ÿ])/g, '$1 centimètres').replace(/(\d) cl(?![a-zà-ÿ])/g, '$1 centilitres').replace(/(\d) kg(?![a-zà-ÿ])/g, '$1 kilos').replace(/(\d) min(?![a-zà-ÿ])/g, '$1 minutes').replace(/(\d) m(?![a-zà-ÿ])/g, '$1 mètres').replace(/(\d) g(?![a-zà-ÿ])/g, '$1 grammes').replace(/(\d) L(?![a-zà-ÿ])/g, '$1 litres').replace(/(\d) ?°C/g, '$1 degrés')
  .replace(/\b1 (minute|mètre|kilo|litre)s(?![a-zà-ÿ])/g, '1 $1').replace(/17cyber\.gouv\.fr/g, '17 cyber point gouv point fr').replace(/ \(([^)]*)\)/g, ', $1,').replace(/[«»]/g, ' ').replace(/,(\s*[.,:;!?])/g, '$1').replace(/\s+/g, ' ').trim();
/** Liste à lire : { t: texte, n: nom affiché, e: élément à montrer }. */
function morceaux(ecran, id) {
  const et = (l, s) => l.map((x, i) => ({ t: `Étape ${i + 1}. ${x}`, n: `Étape ${i + 1} sur ${l.length}`, e: () => document.querySelectorAll(s)[i] }));
  if (ecran === 'crise') { const c = CRISES.find((x) => x.id === id); return [{ t: `${c.t}. ${c.top}`, n: 'À retenir', e: () => $('#vue .cle') }, ...et(c.p, '.etapes button'), { t: 'À ne pas faire. ' + c.no.join(' '), n: 'À ne pas faire', e: () => $('#vue .bloc.non') }]; }
  const t = TUTOS.find((x) => x.id === id);
  return [{ t: `${t.t}. ${t.k}`, n: 'À retenir', e: () => $('#vue .cle') }, ...et(t.e, 'ol.et li'), ...(t.w ? [{ t: 'Attention. ' + t.w, n: 'Attention', e: () => $('#vue .war') }] : [])];
}
const boutonVoix = (n, id) => { const o = lec && lec.ecran === n && lec.id === id; return `<button class="btn sec ecoute" data-a="ecouter">${ic(o ? 'stop' : 'son')}${o ? 'Arrêter la lecture' : 'Écouter les étapes'}</button>`; };
/** Remet le bouton, la barre et la surbrillance en accord avec la lecture. */
function montrer(defile) {
  const b = $('.ecoute'); if (b) b.outerHTML = boutonVoix(cour()[0], cour()[1]);
  document.querySelectorAll('.lu').forEach((e) => e.classList.remove('lu'));
  const l = $('#lect'); l.classList.toggle('on', !!lec); if (!lec) { l.innerHTML = ''; return; }
  const m = lec.l[lec.i], e = m.e();
  l.innerHTML = `<button data-a="lecv" data-v="-1" aria-label="Étape précédente" ${lec.i ? '' : 'disabled'}>${ic('ret')}</button><button class="jeu" data-a="lecp" aria-label="${lec.joue ? 'Pause' : 'Reprendre'}">${ic(lec.joue ? 'pause' : 'lire')}</button><button data-a="lecv" data-v="1" aria-label="Étape suivante" ${lec.i < lec.l.length - 1 ? '' : 'disabled'}>${ic('ch')}</button><span>${m.n}<small>${lec.joue ? 'Lecture' : 'En pause'}</small></span><button data-a="ecouter" aria-label="Arrêter la lecture">${ic('x')}</button>`;
  if (e) { e.classList.add('lu'); if (defile) e.scrollIntoView({ block: 'center', behavior: 'smooth' }); }
}
function lireEtape() {
  clearTimeout(lec.suite); clearTimeout(lec.garde); lec.joue = true; const id = lec.dit = ++voixId;
  montrer(true);
  // Moteur de voix qui ne répond pas : on ne laisse pas croire que ça lit
  lec.garde = setTimeout(() => window.voixErreur(id, 'panne'), 12000);
  if (P) P.dire(oral(lec.l[lec.i].t), id); else { toast('Lecture disponible sur le téléphone'); }
}
function pauseVoix() { if (!lec) return; clearTimeout(lec.suite); clearTimeout(lec.garde); lec.joue = false; lec.dit = 0; if (P) P.taire(); montrer(false); }
function finVoix() { if (!lec) return; clearTimeout(lec.suite); clearTimeout(lec.garde); lec = null; if (P) { P.taire(); P.eveil(false); } montrer(false); }
window.voixDebut = (id) => { if (lec && lec.dit === id) clearTimeout(lec.garde); };
window.voixFinie = (id) => { if (!lec || lec.dit !== id) return; clearTimeout(lec.garde); lec.suite = setTimeout(() => { if (lec.i < lec.l.length - 1) { lec.i++; lireEtape(); } else finVoix(); }, PAUSE); };
window.voixErreur = (id, quoi) => {
  if (!lec || lec.dit !== id) return; finVoix();
  if (quoi === 'absente') ouvre('<h2>Il manque la voix française</h2><p style="margin-bottom:16px">Ton téléphone n\'a pas de voix française utilisable sans réseau. Installe-la une fois, avec Internet, et la lecture marchera ensuite partout.</p><div class="duo"><button class="btn sec" data-a="ferme">Plus tard</button><button class="btn" data-a="voixinst">Installer</button></div>');
  else toast('La voix du téléphone ne répond pas. Réessaie.');
};
window.voixPause = () => { if (lec && lec.joue) pauseVoix(); };
Object.assign(A, {
  ecouter() { if (lec) { finVoix(); return; } const [ecran, id] = cour(); lec = { ecran, id, i: 0, l: morceaux(ecran, id) }; if (P) { P.eveil(true); if (P.muet()) toast('Le son est coupé : monte le volume'); } lireEtape(); },
  lecv(v) { const i = lec.i + +v; if (i < 0 || i >= lec.l.length) return; lec.i = i; lireEtape(); },
  lecp: () => lec.joue ? pauseVoix() : lireEtape(),
  voixinst() { ferme(); if (P) P.voixInstaller(); },
});
/* Quitter la fiche arrête la lecture ; un simple rafraîchissement (étape cochée, « Je sais faire ») la laisse continuer */
for (const n of ['tuto', 'crise']) APRES[n] = () => { if (lec) montrer(false); return () => { const c = cour(); if (lec && (c[0] !== lec.ecran || c[1] !== lec.id)) finVoix(); }; };
