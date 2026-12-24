#!/bin/bash
# Installe l'APK sur le téléphone virtuel, parcourt l'appli et échoue si elle plante.
P=com.koala.abri; O=/tmp/essai; mkdir -p $O
photo() { sleep 8; adb exec-out screencap -p > $O/$1.png; }
adb install -r Koalabri.apk || exit 1
adb shell pm grant $P android.permission.ACCESS_FINE_LOCATION
adb shell pm grant $P android.permission.ACCESS_COARSE_LOCATION
adb logcat -c
adb shell am start -W -n $P/.MainActivity
sleep 12; photo 1-accueil
read L H < <(adb shell wm size | grep -oE '[0-9]+x[0-9]+' | tail -1 | tr x ' ')
Y=$((H * 94 / 100))
i=2; for x in 30 50 70 90; do adb shell input tap $((L * x / 100)) $Y; photo $i-onglet; adb shell dumpsys activity activities | grep -m1 -E "topResumedActivity|mResumedActivity" >> $O/devant.txt; i=$((i+1)); done
adb shell input keyevent BACK; photo 6-retour
adb shell am force-stop $P; adb shell am start -W -n $P/.MainActivity; photo 7-relance
adb logcat -d > /tmp/log.txt
grep -E "FATAL EXCEPTION|chromium.*(Uncaught|Error)|AndroidRuntime" /tmp/log.txt > $O/plantages.txt
grep -iE "koala|chromium|crash|died|lowmemory|lmkd|killing|ANR|libc|DEBUG|sandboxed" /tmp/log.txt | tail -400 > $O/journal.txt
adb shell pidof $P > $O/vivant.txt
[ -s $O/vivant.txt ] && [ "$(grep -c $P $O/devant.txt)" = 4 ] && ! grep -qE "FATAL EXCEPTION|Uncaught" $O/plantages.txt
