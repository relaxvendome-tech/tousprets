# -*- coding: utf-8 -*-
"""geo_v64 : Speakable + gratuité + lien au guide public sur chaque Article ; Dataset sur la checklist ;
Idempotent."""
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
                # isBasedOn n'est plus ajouté d'office : voir metadonnees.py (seulement si la page cite le guide)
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
print('geo_v64 :', n, 'pages (llms-full.txt est désormais produit par catalogue.py)')
