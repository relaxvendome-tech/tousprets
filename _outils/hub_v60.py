# -*- coding: utf-8 -*-
"""hub_v60 : nouveau tri de « Tous les guides » en 16 rubriques thématiques (proposition ChatGPT, relue),
chacune avec photo (alt + crédit), intro SEO, réponse « En bref » citable (GEO), 2 questions fréquentes
(ajoutées au FAQPage) et ItemList JSON-LD. Les cartes sans image reçoivent la photo de leur guide.
Sources : rubriques_v60_chatgpt.json, photos_v60.tsv. Idempotent (repart de la page courante).
Usage : python3 _outils/hub_v60.py"""
import os, re, json, html, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import photos_v60 as ph

ROOT = ph.ROOT
F = os.path.join(ROOT, 'tous-les-guides.html')
RUB = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'rubriques_v60_chatgpt.json'), encoding='utf-8'))['rubriques']
COURT = {'kit': "Kit 72 h", 'naturels': 'Catastrophes naturelles', 'technologiques': 'Risques technologiques', 'pannes': 'Pannes et coupures',
         'secours': 'Premiers secours', 'blessures': 'Accidents et blessures', 'medical': 'Urgences médicales', 'enfants': 'Bébés et enfants',
         'vulnerables': 'Personnes vulnérables', 'maison': 'Sécurité de la maison', 'eau': 'Eau et hygiène', 'alimentation': 'Stock alimentaire',
         'energie': 'Énergie et chauffage', 'apres': 'Après la catastrophe', 'outremer': 'Outre-mer', 'alerte': 'Alerte et communication'}
esc = lambda x: html.escape(x, quote=True)

def main():
    s = open(F, encoding='utf-8').read()
    P = ph.load()
    IDX = {x['u'][:-5]: x for x in json.load(open(os.path.join(ROOT, 'search-index.json'), encoding='utf-8'))}
    a = s.find('<!-- /gfilter -->') + len('<!-- /gfilter -->')
    b = s.find('<section id="faq"')
    body = s[a:b]
    # cartes existantes, par guide
    cards = {}
    for m in re.finditer(r'<a class="gcard" href="([^"]+)\.html"[^>]*>.*?</a>', body, re.S):
        cards.setdefault(m.group(1), m.group(0))
    # liens « À propos » (pages hors rubriques)
    placed = {g for r in RUB for g in r['guides']}
    reste = [k for k in cards if k not in placed]
    out = []; ld_lists = []; faqs = []; total = 0
    for r in RUB:
        rid = r['id']; p = P['R-' + rid]; items = []
        for g in r['guides']:
            c = cards.get(g)
            if not c and g in IDX:
                e = IDX[g]; c = '<a class="gcard" href="%s.html" data-u="%s" data-p=""><span class="gcard-b"><strong>%s</strong><span>%s</span></span></a>' % (
                    g, rid, esc(e['t'] if len(e['t']) < 70 else e['t'][:67].rsplit(' ', 1)[0] + '…'), esc(e['d'][:110] + '…'))
            if not c:
                print('carte absente :', g); continue
            c = re.sub(r'data-u="[^"]*"', 'data-u="%s"' % rid, c, count=1)
            if g in P and ('<img' not in c or 'img/cards/' in c or 'wikimedia' in c):
                q = P[g]
                c = re.sub(r'<picture>.*?</picture>|<img [^>]*>', '', c, flags=re.S)
                c = c.replace('<span class="gcard-b">', '<img src="%s" alt="%s" width="480" height="%d" loading="lazy" decoding="async" referrerpolicy="no-referrer"><span class="gcard-b">'
                              % (esc(q['u480']), esc(q['alt']), q['h'] // 2), 1)
            items.append(c); total += 1
        fig = ph.figure(p, hero=False).replace('hero-img guide-photo', 'rub-photo')
        faq_html = ''.join('<details><summary>%s</summary><p>%s</p></details>' % (esc(q), esc(rep)) for q, rep in r['faq'])
        out.append('<section id="%s" class="rub" aria-labelledby="%s-t"><h2 id="%s-t">%s</h2>%s<p class="rub-intro">%s</p>'
                   '<div class="rub-bref" role="note"><strong>En bref</strong><p>%s</p></div>'
                   '<div class="gcards gcards--short">%s</div><div class="rub-faq faq"><h3>Questions fréquentes : %s</h3>%s</div></section>'
                   % (rid, rid, rid, esc(r['nom']), fig, esc(r['intro']), esc(r['reponse_geo']), ''.join(items), esc(r['mot_cle']), faq_html))
        ld_lists.append({"@type": "ItemList", "@id": "https://tousprets.fr/tous-les-guides.html#" + rid, "name": r['nom'], "description": r['reponse_geo'],
                         "image": ph.imgobj(p), "numberOfItems": len(items),
                         "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": "https://tousprets.fr/%s.html" % g}
                                             for i, g in enumerate([g for g in r['guides'] if g in cards])]})
        faqs += [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": rep}} for q, rep in r['faq']]
    ap = re.search(r'<section id="apropos".*?</section>', s, re.S)
    if not reste and ap: out.append(ap.group(0))
    if reste:
        links = ''.join('<li>%s</li>' % re.sub(r'<a class="gcard" href="([^"]+)"[^>]*>.*?<strong>(.*?)</strong>.*?</a>', r'<a href="\1">\2</a>', cards[k], flags=re.S) for k in reste)
        out.append('<section id="apropos" aria-labelledby="apropos-t"><h2 id="apropos-t">À propos de Tous prêts</h2><ul class="rub-links">%s</ul></section>' % links)
    s = s[:a] + ''.join(out) + s[b:]
    # filtres « Rubrique »
    chips = '<button type="button" class="chip" data-f="u" data-v="" aria-pressed="true">Toutes</button>' + ''.join(
        '<button type="button" class="chip" data-f="u" data-v="%s" aria-pressed="false">%s</button>' % (r['id'], esc(COURT.get(r['id'], r['nom']))) for r in RUB)
    s = re.sub(r'(<div class="gf-chips" role="group" aria-labelledby="gf-tu">).*?(</div>)', lambda m: m.group(1) + chips + m.group(2), s, count=1, flags=re.S)
    s = re.sub(r'Rechercher parmi les \d+ guides', 'Rechercher parmi les %d guides' % total, s)
    s = re.sub(r'(<p class="gf-n" id="gf-n"[^>]*>)\d+ guides', r'\g<1>%d guides' % total, s)
    # sommaire des rubriques
    nav = '<nav class="rub-nav noprint" aria-label="Rubriques"><strong>Les %d rubriques</strong><ol>%s</ol></nav>' % (
        len(RUB), ''.join('<li><a href="#%s">%s</a></li>' % (r['id'], esc(COURT.get(r['id'], r['nom']))) for r in RUB))
    s = re.sub(r'<nav class="rub-nav noprint".*?</nav>', '', s, flags=re.S)
    s = s.replace('<!-- /gfilter -->', '<!-- /gfilter -->' + nav, 1)
    # JSON-LD
    m = re.search(r'<script type="application/ld\+json">(.*?)</script>', s, re.S); d = json.loads(m.group(1))
    g = [n for n in d['@graph'] if n.get('@type') != 'ItemList']
    for n in g:
        if n.get('@type') == 'FAQPage':
            base = [q for q in n['mainEntity'] if q['name'] not in {f['name'] for f in faqs}]
            n['mainEntity'] = base + faqs
        if n.get('@type') == 'CollectionPage':
            n['hasPart'] = [{"@id": l["@id"]} for l in ld_lists]
    d['@graph'] = g + ld_lists
    s = s[:m.start(1)] + json.dumps(d, ensure_ascii=False) + s[m.end(1):]
    open(F, 'w', encoding='utf-8').write(s)
    print('hub_v60 :', len(RUB), 'rubriques,', total, 'guides ; hors rubriques :', reste)

if __name__ == '__main__':
    main()
