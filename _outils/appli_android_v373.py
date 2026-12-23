#!/usr/bin/env python3
"""v373 : défauts visibles seulement dans l'appli Android (site embarqué) : bandeau « Installez l'app » masqué,
QR code des voisins vers l'adresse publique, date de version, virgule décimale dans les quantités."""
import hashlib, json, re
def sub(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:100]); return s.replace(a, b)
d = json.load(open('app-v19.json', encoding='utf-8')); J = d['js']
t = J[0]['t']
t = sub(t, "  if(isStandalone) return;\n  const ua = navigator.userAgent || '';", "  if(isStandalone || document.documentElement.classList.contains('in-app')) return;\n  const ua = navigator.userAgent || '';")
t = sub(t, "const APP_UPDATED = '23 novembre 2026';", "const APP_UPDATED = '23 décembre 2026';")
t = sub(t, "function scaledTarget(perPerson14, unit, hh){", "const virg = v => String(v).replace('.', ',');\nfunction scaledTarget(perPerson14, unit, hh){")
t = sub(t, 'aria-label="Quantité ${val}, modifier', 'aria-label="Quantité ${virg(val)}, modifier', 2)
t = sub(t, '">${val}</div>', '">${virg(val)}</div>', 2)
t = sub(t, '<div class="unit">${item.unit} · cible ${target}</div>', '<div class="unit">${item.unit} · cible ${virg(target)}</div>')
J[0]['t'] = t
J[1]['t'] = sub(J[1]['t'], "var url=window.location.origin+'/';", "var url='https://tousprets.fr/';")
s = json.dumps(d, ensure_ascii=False, separators=(',', ':')); open('app-v19.json', 'w', encoding='utf-8').write(s)
h = hashlib.md5(s.encode()).hexdigest()[:10]
x = open('index.html', encoding='utf-8').read()
x = sub(x, "function f(v){return String(Math.round(v*10)/10);}", "function f(v){return String(Math.round(v*10)/10).replace('.',',');}")
x = sub(x, "lb.replace(/^Quantité [^,]*, modifier/,'Nouvelle quantité')", "lb.replace(/^Quantité .*?, modifier/,'Nouvelle quantité')")
x, n = re.subn(r'app-v19\.json\?v=[0-9a-f]{10}', 'app-v19.json?v=' + h, x); assert n == 1, n
open('index.html', 'w', encoding='utf-8').write(x)
w = open('sw.js', encoding='utf-8').read(); w = sub(w, 'tous-prets-v372', 'tous-prets-v373'); open('sw.js', 'w', encoding='utf-8').write(w)
print('ok', h)
