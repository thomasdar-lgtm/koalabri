# Koalabri : reprise
- APK Android pour Thomas (S25) et Cindy (Oppo). Réponses en français, courtes.
- Interface : `app/src/main/assets/www` (`contenu.js` = kit, situations, tutos ; `gestes.js` = outils de dessin ; `nature.js` = survie en extérieur, objets ; `personnages.js` = premiers tutos en images 3D (secours, étapes de nature avec un personnage) ; `maison.js` = les 39 autres tutos en images 3D ; `app.js` = écrans). Partie téléphone : `Pont.kt`, `Rappels.kt`, `Maj.kt`.
- Tout marche sans réseau. La WebView n'a aucun accès Internet ; seule la mise à jour en utilise.
- Contenu vital : ne rien changer sans source officielle, et citer la source dans la fiche (`S`). `GEN` = repère général non vérifié mot à mot.
- Avant de publier : `node --check` sur tous les .js, puis `python3 essai/essai.py`.
- À chaque version : monter `versionCode` et `versionName`. Un push sur `main` compile, essaie sur un téléphone virtuel, publie. Compte rendu et captures : branche `build-logs`.
- Personnages : rendus 3D dans `www/img` (Thomas a rejeté les bonshommes dessinés, « pantins désarticulés »). Fabriqués par `atelier/` : `corps.py` (corps, vêtements, poses), `secours.py` et `dehors.py` (une fonction par scène), `objets.py` (réserve d'objets et décors), `m1.py` à `m4.py` (secours, eau et manger, se protéger, maison et orientation), `final.py <scène>` (rendu, `neuf` = ce qui manque), `publier.py` (webp). Il faut `pip install bpy` et les données CC0 de `makehumancommunity/mpfb2` dans `/home/claude/mpfb2` ; copier `atelier/` dans `/home/claude/atelier`. Compter 15 s par image. Vérifier chaque geste à l'œil (place des mains) avant de publier.
- Trop de grandes images webp dans la liste des tutos éteint le téléphone virtuel : la liste utilise `img/mini` et `content-visibility`. Ne pas y remettre les grandes.
- Thomas aime ce style 3D (27 déc. 2026) : tout nouveau tuto doit avoir une image par étape, dans ce rendu, et une ligne dans l'appel `GE.ajoute`.
