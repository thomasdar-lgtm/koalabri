# Koalabri : reprise
- APK Android pour Thomas (S25) et Cindy (Oppo). Réponses en français, courtes.
- Interface : `app/src/main/assets/www` (`contenu.js` = kit, situations, tutos ; `dessins.js` = schémas simples ; `gestes.js` = gestes de secours illustrés étape par étape et animés, à étendre aux autres tutos ; `nature.js` = survie en extérieur, même style ; `app.js` = écrans). Partie téléphone : `Pont.kt`, `Rappels.kt`, `Maj.kt`.
- Tout marche sans réseau. La WebView n'a aucun accès Internet ; seule la mise à jour en utilise.
- Contenu vital : ne rien changer sans source officielle, et citer la source dans la fiche (`S`). `GEN` = repère général non vérifié mot à mot.
- Avant de publier : `node --check` sur les trois .js, puis `python3 essai/essai.py`.
- À chaque version : monter `versionCode` et `versionName`. Un push sur `main` compile, essaie sur un téléphone virtuel, publie. Compte rendu et captures : branche `build-logs`.
