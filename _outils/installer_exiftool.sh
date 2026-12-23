# À charger avec « . _outils/installer_exiftool.sh » : installe exiftool hors du dépôt et définit EXIFTOOL pour la session.
if command -v exiftool >/dev/null 2>&1; then EXIFTOOL=$(command -v exiftool)
else
  d="${HOME:-/tmp}/.tousprets-outils"; mkdir -p "$d"
  [ -d "$d/node_modules/exiftool-vendored.pl" ] || npm install --silent --no-fund --no-audit --prefix "$d" exiftool-vendored.pl@13.69.0
  printf '#!/bin/sh\nexec perl "%s/node_modules/exiftool-vendored.pl/bin/exiftool" "$@"\n' "$d" > "$d/exiftool"
  chmod +x "$d/exiftool"; EXIFTOOL="$d/exiftool"
fi
export EXIFTOOL; "$EXIFTOOL" -ver
