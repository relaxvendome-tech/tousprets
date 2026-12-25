#!/usr/bin/env bash
# Essaie l'appli sur un téléphone virtuel sans réseau ; photos d'écran dans essai/
set -e
P=app.thesurvivaliste.prep; mkdir -p essai
pip install -q websocket-client
adb shell settings put system user_rotation 0
adb shell cmd connectivity airplane-mode enable
ouvrir() {
  adb install -r "$1"
  adb shell am start -W -n $P/fr.tousprets.app.MainActivity
  sleep 15
  adb forward tcp:9222 "localabstract:webview_devtools_remote_$(adb shell pidof $P | tr -d '\r')"
}
# État des lieux de la version déjà publiée (n'empêche pas la suite)
if [ -f ancienne.apk ]; then
  ouvrir ancienne.apk; python3 android/inspecter.py --ancienne || true; adb uninstall $P
fi
ouvrir out/tous-prets-essai.apk
echo "::notice title=Tailles::$(stat -c '%n %s octets' out/* | tr '\n' ';')"
timeout 1200 python3 android/inspecter.py || R=1
adb logcat -d > essai/logcat.txt
[ "${R:-0}" = 0 ] || grep -E 'lowmemorykiller|am_proc_died|am_crash|Fatal signal|RenderProcess|crash_dump|OutOfMemory' essai/logcat.txt | cut -c1-220 | tail -30
if grep -A12 "FATAL EXCEPTION" essai/logcat.txt | grep -q "$P"; then
  echo "::error title=Plantage::$(grep -A14 'FATAL EXCEPTION' essai/logcat.txt | cut -c1-200 | head -16 | sed ':a;N;$!ba;s/\n/%0A/g')"; exit 1
fi
exit ${R:-0}
