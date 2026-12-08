# -*- coding: utf-8 -*-
"""geo_v64 : Speakable + gratuité + lien au guide public sur chaque Article ; Dataset sur la checklist ;
llms-full.txt (tout le contenu des guides en texte brut, pour les modèles de langage). Idempotent."""
import os, re, json, glob
from bs4 import BeautifulSoup
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
GUIDE = {"@type": "CreativeWork", "name": "Tous responsables — guide de préparation aux risques", "author": {"@type": "GovernmentOrganization", "name": "Secrétariat général de la défense et de la sécurité nationale (SGDSN)"}}
n = 0
for f in glob.glob(os.path.join(ROOT, '*.html')):
    t = open(f, encoding='utf-8').read(); u = t
    def rep(m):
        try: d = json.loads(m.group(1))
        except Exception: return m.group(0)
        for x in (d.get('@graph', [d]) if isinstance(d, dict) else d):
            if isinstance(x, dict) and x.get('@type') in ('Article', 'TechArticle'):
                x['speakable'] = {"@type": "SpeakableSpecification", "cssSelector": ["h1", ".lead"]}
                x['isAccessibleForFree'] = True
                x.setdefault('isBasedOn', GUIDE)
        return '<script type="application/ld+json">%s</script>' % json.dumps(d, ensure_ascii=False)
    t = re.sub(r'<script type="application/ld\+json">(.*?)</script>', rep, t, flags=re.S)
    if os.path.basename(f) == 'checklist-kit-urgence-72h.html' and '"Dataset"' not in t:
        ds = {"@context": "https://schema.org", "@type": "Dataset", "name": "Checklist du kit d'urgence 72 h (France)",
              "description": "Liste du kit d'urgence 72 h recommandé par le guide public « Tous responsables » (SGDSN), par catégorie, en JSON, CSV et PDF.",
              "url": "https://tousprets.fr/checklist-kit-urgence-72h.html", "inLanguage": "fr-FR", "isAccessibleForFree": True,
              "creator": {"@id": "https://tousprets.fr/#org"}, "isBasedOn": GUIDE, "keywords": ["kit d'urgence 72h", "kit de survie", "préparation aux crises"],
              "distribution": [{"@type": "DataDownload", "encodingFormat": e, "contentUrl": "https://tousprets.fr/checklist-kit-urgence-72h." + x}
                               for x, e in (("json", "application/json"), ("csv", "text/csv"), ("pdf", "application/pdf"))]}
        t = t.replace('</head>', '<script type="application/ld+json">%s</script>\n</head>' % json.dumps(ds, ensure_ascii=False), 1)
    if t != u: open(f, 'w', encoding='utf-8').write(t); n += 1
idx = json.load(open(os.path.join(ROOT, 'search-index.json'), encoding='utf-8'))
out = ["# Tous prêts — contenu intégral des guides (texte brut)\n\n> Site citoyen français, gratuit et indépendant (non officiel), fondé sur le guide public « Tous responsables » (SGDSN). Urgence : 112, SAMU 15, police 17, pompiers 18, 114 (SMS). Chaque guide indique ses sources officielles et sa date de mise à jour.\n"]
for e in sorted(idx, key=lambda x: (x['c'], x['u'])):
    p = os.path.join(ROOT, e['u'])
    if not os.path.exists(p): continue
    m = BeautifulSoup(open(p, encoding='utf-8').read(), 'html.parser').find('main')
    if not m: continue
    for x in m.find_all(['nav', 'script', 'figure', 'button', 'svg', 'form']): x.decompose()
    for x in m.select('.cta-box,.share,#voir-aussi,.gfilter,.hero-cta,.hero-note'): x.decompose()
    txt = re.sub(r'\n{3,}', '\n\n', m.get_text('\n', strip=True))
    out.append('\n---\n\n## %s\nURL : https://tousprets.fr/%s · Rubrique : %s\n\n%s\n' % (e['t'], e['u'], e['c'], txt))
open(os.path.join(ROOT, 'llms-full.txt'), 'w', encoding='utf-8').write(''.join(out))
print('geo_v64 :', n, 'pages ; llms-full.txt', os.path.getsize(os.path.join(ROOT, 'llms-full.txt')) // 1024, 'ko')
