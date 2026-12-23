#!/usr/bin/env bash
# Ouvre l'appli sans réseau et vérifie qu'elle ne plante pas ; captures dans essai/
set -e
P=app.thesurvivaliste.prep; mkdir -p essai
adb install -r out/tous-prets-debug.apk
adb shell settings put system user_rotation 0
adb shell cmd connectivity airplane-mode enable
adb shell am start -W -n $P/fr.tousprets.app.MainActivity
sleep 20
adb exec-out screencap -p > essai/1_accueil.png
adb shell input swipe 540 1800 540 700 400; sleep 2
adb exec-out screencap -p > essai/2_accueil_bas.png
adb logcat -d > essai/logcat.txt
adb shell pidof $P > /dev/null || { echo "L'appli s'est arrêtée"; exit 1; }
if grep -q "FATAL EXCEPTION" essai/logcat.txt; then echo "Plantage"; exit 1; fi
echo "::notice title=Tailles::$(stat -c '%n %s octets' out/* | tr '\n' ';')"
adb forward tcp:9222 localabstract:webview_devtools_remote_$(adb shell pidof $P | tr -d '\r')
pip install -q websocket-client
python3 android/inspecter.py
