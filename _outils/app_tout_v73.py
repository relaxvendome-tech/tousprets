# -*- coding: utf-8 -*-
"""v73 : tout le site est accessible depuis l'appli.

L'écran « Bons réflexes » cherche dans search-index.json, mais écartait toute entrée
sans clé de rubrique « s » : les pages de rubrique (Réagir en cas de crise, Protéger son
foyer...), l'aide de l'appli, les sources et la charte étaient introuvables depuis l'appli
alors qu'elles sont déjà enregistrées sur l'appareil.

Après : la recherche de l'appli couvre aussi ces pages, affichées après les guides.
Le catalogue par thème, lui, ne liste que les vrais guides.

Usage : python3 _outils/app_tout_v73.py [/chemin/du/site]
"""
import json, os, re, sys

ROOT = sys.argv[1] if len(sys.argv) > 1 else os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
NAV = os.path.join(ROOT, 'nav.js')
IDX = os.path.join(ROOT, 'search-index.json')
SW = os.path.join(ROOT, 'sw.js')

OLD = ("      var r = list.filter(function (x) { if (!x.s) return false; "
       "var h = norm(x.t + ' ' + x.d + ' ' + x.k); return words.every(function (w) "
       "{ return h.indexOf(w) >= 0; }); }).slice(0, 12);\n"
       "      hits.innerHTML = r.length ? '<h3>Guides du site (' + r.length + ')</h3>'")

NEW = ("      /* v73 : les guides d'abord, puis les autres pages du site (rubriques, aide, sources) */\n"
       "      var hit = function (x) { var h = norm(x.t + ' ' + x.d + ' ' + x.k); "
       "return words.every(function (w) { return h.indexOf(w) >= 0; }); };\n"
       "      var g = list.filter(function (x) { return x.s && hit(x); });\n"
       "      var autres = list.filter(function (x) { return !x.s && hit(x); });\n"
       "      var r = g.concat(autres).slice(0, 12);\n"
       "      var titre = autres.length && !g.length ? 'Pages du site (' : "
       "(autres.length ? 'Sur le site (' : 'Guides du site (');\n"
       "      hits.innerHTML = r.length ? '<h3>' + titre + r.length + ')</h3>'")

# urgence.html : page réflexe majeure, déjà hors ligne mais absente de l'index donc introuvable
URGENCE = {"u": "urgence.html", "c": "Outils et repères",
           "t": "Urgence en cours : les gestes réflexes",
           "d": "Appelez le 112, le 15, le 18 ou le 17, puis trouvez en quelques secondes la fiche réflexe : "
                "arrêt cardiaque, incendie, inondation, coupure de courant.",
           "k": "Quel numéro d'urgence appeler ? Que faire en premier en cas d'urgence ? "
                "Comment joindre les secours sans parler (114) ?"}


def main():
    s = open(NAV, encoding='utf-8').read()
    if 'v73 : les guides' in s:
        print('nav.js : déjà à jour')
    else:
        if OLD not in s:
            sys.exit('ERREUR : filtre de recherche introuvable dans nav.js')
        open(NAV, 'w', encoding='utf-8').write(s.replace(OLD, NEW, 1))
        print('nav.js : la recherche de l\'appli couvre toutes les pages')

    d = json.load(open(IDX, encoding='utf-8'))
    if not any(x['u'] == URGENCE['u'] for x in d):
        d.append(URGENCE)
        json.dump(d, open(IDX, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
        print('search-index.json : urgence.html ajoutée')
    print('index : %d entrées, dont %d guides classés' % (len(d), sum(1 for x in d if x.get('s'))))

    w = open(SW, encoding='utf-8').read()
    m = re.search(r"CACHE_VERSION = 'tous-prets-v(\d+)'", w)
    if m:
        open(SW, 'w', encoding='utf-8').write(
            w.replace(m.group(0), "CACHE_VERSION = 'tous-prets-v%d'" % (int(m.group(1)) + 1), 1))
        print('service worker : cache v%d' % (int(m.group(1)) + 1))


if __name__ == '__main__':
    main()
