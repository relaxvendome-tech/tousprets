#!/usr/bin/env python3
"""espaces.py : 1. met une espace entre deux éléments collés (« <strong>Repas froids</strong><span>partout</span> »).
À l'écran rien ne change (blocs, flex ou grille), mais Google, les moteurs IA, les lecteurs d'écran et le copier-coller lisent sinon « Repas froidspartout ».
2. Espace insécable avant « : ; ? ! » et les unités, dans les guillemets et les milliers : la ponctuation ne passe plus seule à la ligne.
Idempotent. Appelé par metadonnees.py. Usage : python3 _outils/espaces.py [page.html …]"""
import glob, os, re, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
T = r'(?:strong|b|small|span|em|i)'
FIN = r'[\w%°»).!?…€²³]'
R1 = re.compile(r'(' + FIN + r'(?:</' + T + r'>)+)(?=(?:<' + T + r'\b[^>]*>)+[\w«(])')      # </strong><span>mot
R2 = re.compile(r'(' + FIN + r'(?:</' + T + r'>)+</a>)(?=<a\b[^>]*>(?:<' + T + r'\b[^>]*>)*[\w«(])')   # deux liens en forme de carte
R3 = re.compile(r'(' + FIN + r'</a>)(?=<a\b[^>]*class="(?:btn|gcard|head-cta|v78-outil|v21-cta|lp-btn|tp-call)\b)')   # deux boutons
R4 = re.compile(r'(<b>[^<]*[\wÀ-ÿ]</b>)(?=(?:d|l|s)[’\'][a-zà-ÿ]|(?:sans|avec|par|pour)\b)')      # <b>12 litres</b>d’eau
GARDER = re.compile(r'<(script|style|svg|template|textarea|pre|code)\b.*?</\1>', re.S)

UNITE = r'(?:%|€|°C|km/h|km|cm|mm|m²|m³|m|kg|mg|g|ml|cl|L|l|litres?|h|min|minutes?|heures?|jours?|ans?|V|W|kW|kWh|Wh|A|mAh|MHz|GHz)(?!\w)'
TYPO = [(re.compile(r'(?:(?<=\S)|^) (?=[:;!?»](?:\W|$))'), '\xa0'), (re.compile(r'(?<=«) '), '\xa0'), (re.compile(r'(?<=\d) (?=' + UNITE + ')'), '\xa0'), (re.compile(r'(?<=\d) (?=\d{3}(?!\d))'), '\xa0')]


def typo(m):
    x = m[1]
    for r, n in TYPO: x = r.sub(n, x)
    return '>' + x + '<'


def corriger(t):
    i = t.find('<body')
    if i < 0: return t
    tete, corps, coffre = t[:i], t[i:], []
    corps = GARDER.sub(lambda m: coffre.append(m[0]) or '\x00%d\x00' % (len(coffre) - 1), corps)
    for r in (R1, R2, R3, R4): corps = r.sub(r'\1 ', corps)
    corps = re.sub(r'>([^<]+)<', typo, corps)
    return tete + re.sub('\x00(\\d+)\x00', lambda m: coffre[int(m[1])], corps)


def main(P=None):
    n = 0
    for f in P or sorted(glob.glob(os.path.join(ROOT, '*.html'))):
        t = open(f, encoding='utf-8').read(); u = corriger(t)
        if u != t: open(f, 'w', encoding='utf-8').write(u); n += 1
    print('espaces.py : %d page(s) corrigée(s)' % n)


if __name__ == '__main__': main([os.path.join(ROOT, a) for a in sys.argv[1:]])
