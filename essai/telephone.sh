#!/bin/bash
# Installe l'APK sur le téléphone virtuel, parcourt l'appli et échoue si elle plante.
P=com.koala.abri; O=/tmp/essai; mkdir -p $O; rm -f $O/*.txt $O/*.png
adb() { timeout 40 "$(which -a adb | head -1)" "$@"; }
photo() { sleep 8; adb exec-out screencap -p > $O/$1.png; }
adb shell settings put global hide_error_dialogs 1
adb shell input keyevent HOME; sleep 30 # laisse le téléphone finir de démarrer
adb install -r Koalabri.apk || exit 1
adb shell pm grant $P android.permission.ACCESS_FINE_LOCATION
adb shell pm grant $P android.permission.ACCESS_COARSE_LOCATION
adb shell settings put global hide_error_dialogs 1
adb logcat -G 16M; adb logcat -c
adb shell am start -W -n $P/.MainActivity
sleep 12; photo 1-accueil
read L H < <(adb shell wm size | grep -oE '[0-9]+x[0-9]+' | tail -1 | tr x ' ')
Y=$((H * 94 / 100))
i=2; for x in 30 50 70 90; do adb shell input tap $((L * x / 100)) $Y; photo $i-onglet; adb shell dumpsys activity activities | grep -m1 -E "topResumedActivity|mResumedActivity" >> $O/devant.txt; i=$((i+1)); done
adb shell input keyevent BACK; photo 6-retour
adb shell am force-stop $P; adb shell am start -W -n $P/.MainActivity; photo 7-relance
# Tutos, puis la deuxième fiche (massage cardiaque), animations actives
adb shell input tap $((L * 70 / 100)) $Y; sleep 3; adb shell input tap $((L * 73 / 100)) $((H * 54 / 100)); sleep 4
adb exec-out screencap -p > $O/7a-massage.png
# Lecture à voix haute : sans voix française (message attendu), puis avec une voix libre, sur la branche d'essai seulement
E=$((H * 64 / 100)); adb shell input tap $((L / 2)) $E; sleep 6; adb exec-out screencap -p > $O/7c-voix-absente.png
if adb logcat -d -s Koalabri | grep -q "francais=false"; then adb shell input keyevent BACK; sleep 1; else adb shell input tap $((L / 2)) $E; sleep 1; fi
if [ "$GITHUB_REF_NAME" = essai ]; then
  C=$(curl -sL https://f-droid.org/api/v1/packages/com.reecedunn.espeak | grep -oE '"suggestedVersionCode":[0-9]+' | grep -oE '[0-9]+')
  curl -sfL -o /tmp/espeak.apk "https://f-droid.org/repo/com.reecedunn.espeak_$C.apk" && adb install /tmp/espeak.apk && adb shell settings put secure tts_default_synth com.reecedunn.espeak
  adb shell am start -W com.reecedunn.espeak/.eSpeakActivity; sleep 15; adb shell input keyevent HOME; sleep 2; adb shell am start -W -n $P/.MainActivity; sleep 3
  adb shell input tap $((L / 2)) $((H * 555 / 1000)); sleep 25; adb exec-out screencap -p > $O/7d-voix.png
  adb shell input keyevent HOME; sleep 3; adb shell am start -W -n $P/.MainActivity; sleep 3; adb exec-out screencap -p > $O/7e-voix-pause.png
  adb shell input tap $((L * 70 / 100)) $Y; sleep 3; adb shell input tap $((L * 73 / 100)) $((H * 54 / 100)); sleep 4
fi
adb logcat -d -s Koalabri > $O/voix.txt
adb shell input swipe $((L / 2)) $((H * 80 / 100)) $((L / 2)) $((H * 25 / 100)) 400; sleep 20
adb exec-out screencap -p > $O/7b-massage.png
# Endurance : 25 tours des onglets, l'appli ne doit jamais changer de processus
A=$(adb shell pidof $P)
for t in $(seq 1 25); do
  for x in 30 50 70 90 10; do adb shell input tap $((L * x / 100)) $Y; sleep 1; done
  B=$(adb shell pidof $P); D=$(adb shell dumpsys activity activities | grep -m1 topResumedActivity)
  [ $((t % 8)) = 1 ] && echo "tour $t : $(adb shell dumpsys meminfo $P | grep -m1 'TOTAL PSS')" >> $O/memoire.txt
  if [ -z "$B" ] && ! adb get-state > /dev/null; then echo 'téléphone virtuel éteint' >> $O/endurance.txt; exit 1; fi
  echo "tour $t : processus $B ${D##* u0 }" >> $O/endurance.txt
  if [ "$A" != "$B" ]; then adb shell am start -W -n $P/.MainActivity > /dev/null; sleep 5; A=$(adb shell pidof $P); fi
done
photo 8-endurance
adb shell dumpsys activity exit-info $P > $O/sorties.txt
adb logcat -d > /tmp/log.txt
grep -E "Killing .*koala|koala.*(died|gone)|Render process|webview" /tmp/log.txt | cut -c1-300 | tail -60 > $O/fermetures.txt
grep -E "FATAL EXCEPTION|chromium.*(Uncaught|Error)|AndroidRuntime" /tmp/log.txt > $O/plantages.txt
grep -iE "koala|chromium|crash|died|lowmemory|lmkd|killing|ANR|libc|DEBUG|sandboxed" /tmp/log.txt | tail -400 > $O/journal.txt
adb shell pidof $P > $O/vivant.txt
adb get-state > /dev/null || exit 1
if [ -s $O/vivant.txt ] && [ "$(grep -c $P $O/devant.txt)" = 4 ] && [ "$(grep -oE 'processus [0-9]+' $O/endurance.txt | sort -u | wc -l)" = 1 ] && ! grep -qE "FATAL EXCEPTION|Uncaught" $O/plantages.txt; then exit 0; fi
echo "panne de l'appli" > $O/ECHEC; exit 1
