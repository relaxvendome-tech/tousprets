# -*- coding: utf-8 -*-
"""newpages_v63 : 3 guides retours d'expérience black-out (Ibérie 2025, tempêtes américaines) et modèle des besoins, recherchés et rédigés par ChatGPT.
depuis l'interface GitHub), relus par Perplexity (corrections dans corrections.json). Valide, contrôle, construit les pages,
les range dans leur rubrique, les ajoute à l'index de recherche et écrit photos_v63_q.json (requêtes Commons à résoudre).
Usage : python3 _outils/newpages_v63.py [--force]"""
import os, sys, re, json, glob, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import newpages_v20 as base

base.DATE, base.DATE_FR = "2026-12-08", "8 décembre 2026"
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'pages_v66')
ROOT = base.SITE
RUBNOM = {'kit': "Kit d'urgence 72 h", 'naturels': 'Catastrophes naturelles', 'technologiques': 'Risques technologiques', 'pannes': 'Pannes et coupures',
          'secours': 'Premiers secours', 'blessures': 'Accidents et blessures', 'medical': 'Urgences médicales', 'enfants': 'Bébés et enfants',
          'vulnerables': 'Personnes vulnérables', 'maison': 'Sécurité de la maison', 'eau': 'Eau et hygiène', 'alimentation': 'Stock alimentaire',
          'energie': 'Énergie et chauffage', 'apres': 'Après la catastrophe', 'outremer': 'Outre-mer', 'alerte': 'Alerte et communication'}
DANGER = [r"groupe électrogène[^.]{0,60}(à l[’']intérieur|dans (le|un) (logement|garage))(?![^.]{0,40}(jamais|pas|aucun))",
          r"faire vomir(?![^.]{0,20}(pas|jamais))", r"\bbeurre\b[^.]{0,30}brûlure(?![^.]{0,30}(pas|jamais))"]

def blocks():
    out = {}
    for f in sorted(glob.glob(os.path.join(D, 'lot*.md'))):
        t = open(f, encoding='utf-8').read()
        for m in re.finditer(r'```(?:json)?\s*(\{.*?\})\s*```', t, re.S):
            try: d = json.loads(m.group(1))
            except Exception as e: print('JSON invalide dans', os.path.basename(f), e); continue
            out[d['slug']] = d
    return out

def lint(d, existing):
    w = []
    if len(d['title']) > 65: w.append('title %d' % len(d['title']))
    if not 120 <= len(d['desc']) <= 165: w.append('desc %d' % len(d['desc']))
    txt = json.dumps(d, ensure_ascii=False)
    for p in DANGER:
        for m in re.finditer(p, txt, re.I):
            avant = txt[max(0, m.start() - 80):m.start()].lower()
            if not re.search(r"jamais|n[’']utilisez|ne (pas|jamais)|aucun|interdit", avant): w.append('DANGER ' + p[:30])
    if re.search(r'\b(911|FEMA|CDC|Red Cross américaine)\b', txt): w.append('source US')
    d['related'] = [r for r in d.get('related', []) if r in existing][:6] or ['kit-de-survie-72h']
    return w

def main():
    corr = json.load(open(os.path.join(D, 'corrections.json'), encoding='utf-8')) if os.path.exists(os.path.join(D, 'corrections.json')) else []
    B = blocks(); existing = {os.path.basename(f)[:-5] for f in glob.glob(os.path.join(ROOT, '*.html'))} | set(B)
    idx = json.load(open(os.path.join(ROOT, 'search-index.json'), encoding='utf-8'))
    rub = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'rubriques_v60_chatgpt.json'), encoding='utf-8'))
    q = {}
    for s, d in B.items():
        txt = json.dumps(d, ensure_ascii=False)
        for c in corr:
            if c.get('slug') in (s, '*') and c['avant'] in txt: txt = txt.replace(c['avant'], c['apres'])
        d = json.loads(txt)
        w = lint(d, existing)
        if any(x.startswith('DANGER') for x in w): print('ÉCARTÉ', s, w); continue
        if w: print('avertissement', s, w)
        P = dict(slug=s, emoji='📘', title=d['title'], desc=d['desc'], h1=d['h1'], lead=d['lead'], source=d['source'],
                 nav_label=d.get('nav_label', d['title'].split(' :')[0]), sections=[tuple(x) for x in d['sections']],
                 faq=[tuple(x) for x in d['faq']], related=d['related'])
        out = os.path.join(ROOT, s + '.html')
        if os.path.exists(out) and '--force' not in sys.argv and s not in {x['u'][:-5] for x in idx if x.get('v') == 66}:
            print('existe déjà, ignoré :', s); continue
        base.PAGES.clear(); base.PAGES.append(P)
        open(out, 'w', encoding='utf-8').write(base.build(P))
        r = d.get('rubrique') if d.get('rubrique') in RUBNOM else 'alerte'
        g = [x for x in rub['rubriques'] if x['id'] == r][0]['guides']
        if s not in g: g.append(s)
        idx = [x for x in idx if x['u'] != s + '.html'] + [{'u': s + '.html', 'c': RUBNOM[r], 't': d['h1'], 'd': d['desc'], 'k': ' '.join(x[0] for x in d['faq']), 'v': 66}]
        q[s] = {'q': d.get('photo_q', [])[:3], 'label': P['nav_label'], 'r': r, 'desc': d['desc']}
    json.dump(idx, open(os.path.join(ROOT, 'search-index.json'), 'w', encoding='utf-8'), ensure_ascii=False)
    json.dump(rub, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'rubriques_v60_chatgpt.json'), 'w', encoding='utf-8'), ensure_ascii=False)
    json.dump(q, open(os.path.join(D, 'photos_q.json'), 'w', encoding='utf-8'), ensure_ascii=False)
    print('newpages_v63 :', len(q), 'guides construits')

if __name__ == '__main__':
    main()
