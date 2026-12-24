#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""brouillon.py : transforme un brouillon de l'atelier (mission « rediger ») en page de guide.
Le chef de projet relit, corrige par petites touches, et ne réécrit pas tout :

    from brouillon import charger, montrer, publier
    B = charger('/chemin/r3.json')                 # {slug: guide de l'atelier}
    montrer(B, 'mon-slug')                         # texte à relire ; ✗ = phrase sans preuve officielle
    publier(B, 'mon-slug', rub='maison', court='…', emoji='…', fil=[…], ORG=[…], SRC=[…], REL=[…],
            rempl=[('ancien', 'nouveau')], oter=['début de phrase'], T='…', D='…', LEAD='…')
Les liens internes, les numéros à appeler et la typographie sont posés automatiquement."""
import json, re, html, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gabarit_guide import guide, tb, ul, L, P

LIENS = [  # première occurrence seulement, dans le corps du guide
    (r'\bport(?:er|ez) plainte\b', 'porter-plainte-comment-faire.html'), (r'\bmain courante\b', 'porter-plainte-comment-faire.html'),
    (r'\bfai(?:re|tes) opposition\b', 'fraude-carte-bancaire-que-faire.html'), (r'\bfaux conseiller bancaire\b', 'faux-conseiller-bancaire-que-faire.html'),
    (r'\bhameçonnage\b', 'hameconnage-sms-mail-que-faire.html'), (r'\busurpation d’identité\b', 'usurpation-identite-que-faire.html'),
    (r'\bcompte piraté\b', 'compte-pirate-mail-reseaux-sociaux-que-faire.html'), (r'\bcyberharcèlement\b', 'harcelement-scolaire-cyberharcelement-que-faire.html'),
    (r'\bdéchets?\b(?=ZZZ)', '')]
NUMEROS = {'17': 'tel:17', '15': 'tel:15', '18': 'tel:18', '112': 'tel:112', '114': 'sms:114', '115': 'tel:115', '119': 'tel:119', '3018': 'tel:3018', '3919': 'tel:3919', '3114': 'tel:3114', '116 006': 'tel:116006', '116 000': 'tel:116000'}


def propre(x):
    x = re.sub(r'\s+', ' ', str(x)).strip().replace("'", '’')
    x = re.sub(r'"([^"]{1,120})"', r'« \1 »', x); x = re.sub(r'\s*[—–]\s*', ', ', x)
    return x


def esc(x): return html.escape(propre(x), quote=False)


def enrichir(h, slug, vus):
    """Liens internes et numéros cliquables : une seule fois chacun, jamais dans un lien."""
    def zone(f):
        nonlocal h
        parts = re.split(r'(<a\b.*?</a>|<caption>.*?</caption>|<th\b.*?</th>)', h, flags=re.S); fait = False
        for i in range(0, len(parts), 2):
            if fait: break
            parts[i], n = f(parts[i]); fait = n > 0
        h = ''.join(parts); return fait
    for motif, cible in LIENS:
        if cible and cible not in vus and cible != slug + '.html' and zone(lambda t: re.subn(motif, lambda m: L(cible, m[0]), t, count=1, flags=re.I)): vus.add(cible)
    for n, u in NUMEROS.items():
        if u not in vus and zone(lambda t: re.subn(r'(?<=\b(?:le|au|Le|Au) )%s\b(?!\s?(?:%%|€|ans|jours|mois|heures|h\b))' % n.replace(' ', r'[ \u00a0]'), lambda m: L(u, m[0]), t, count=1)): vus.add(u)
    return h


def charger(f): return json.load(open(f, encoding='utf-8'))['guides']


def montrer(B, slug, pages=False):
    g = B[slug]; b = g['brouillon']; non = set(g['non_sourcees']); m = lambda x: ('✗ ' if str(x) in non else '') + str(x)
    print('\n########', slug, '| illisibles', g['illisibles'], '| sans preuve', len(non)); print('T:', b.get('titre'), '| H:', b.get('h1')); print('D:', b.get('description')); print('R:', m(b.get('reponse')))
    print('+', ' / '.join(m(x) for x in b.get('faire', []))); print('−', ' / '.join(m(x) for x in b.get('eviter', [])))
    for s in b.get('sections', []):
        print('§', s.get('titre'), '|', ' '.join(m(x) for x in s.get('paragraphes') or []), '|', ('1.' if s.get('ordonnee') else ''), ' / '.join(m(x) for x in s.get('liste') or []))
        if s.get('tableau'): print('   T', s['tableau'].get('titre'), s['tableau'].get('entetes'), ' ; '.join(('✗ ' if ' : '.join(map(str, l)) in non else '') + ' → '.join(map(str, l)) for l in s['tableau'].get('lignes', [])))
    for q in b.get('faq', []): print('?', ('✗ ' if '%s %s' % (q['question'], q['reponse']) in non else '') + q['question'], '→', q['reponse'])
    print('mots:', b.get('mots_cles'), b.get('mots_recherche'))
    if pages:
        for u, t in g['pages'].items(): print('\n ==', u, re.sub(r'\s+', ' ', t)[:pages])


def publier(B, slug, rub, court, emoji, fil, ORG, SRC, REL, rempl=(), oter=(), sections=None, T=None, H=None, D=None, LEAD=None, DO=None, NO=None, FAQ=None, KW=None, avant='', liens=(), **k):
    """rempl : remplacements exacts dans tout le texte ; oter : débuts de phrases à supprimer ; sections : {numéro: (titre, html)} pour refaire une section, None pour l'ôter ; liens : [(texte exact, adresse)]."""
    b = json.loads(json.dumps(B[slug]['brouillon'])); s = json.dumps(b, ensure_ascii=False)
    for a, c in rempl:
        a2, c2 = json.dumps(a, ensure_ascii=False)[1:-1], json.dumps(c, ensure_ascii=False)[1:-1]
        if a2 not in s: print('  ABSENT', slug, a[:80])
        s = s.replace(a2, c2)
    b = json.loads(s); ote = lambda l: [x for x in (l or []) if x and not any(str(x).startswith(o) for o in oter)]
    vus = set(); SEC = []; pris = set()
    for i, x in enumerate(b.get('sections') or []):
        if sections and i in sections:
            if sections[i] is None: continue
            t, h = sections[i]
        else:
            t = esc(x.get('titre', '')); ps = [esc(y) for y in ote(x.get('paragraphes'))]; li = [esc(y) for y in ote(x.get('liste'))]; ta = x.get('tableau') or {}
            h = P(*ps) + (ul(li, 'ol' if x.get('ordonnee') else 'ul') if li else '')
            if ta.get('lignes'): h += tb(esc(ta.get('titre') or t), [esc(y) for y in ta.get('entetes') or ['Situation', 'Que faire']], [[esc(c) for c in l] for l in ta['lignes'] if not any(str(l[0]).startswith(o) for o in oter)])
        for mot, u in liens:
            if u not in vus and mot in h: h = h.replace(mot, L(u, mot), 1); vus.add(u)
        cle = re.sub(r'[^a-z]+', '-', __import__('unicodedata').normalize('NFD', html.unescape(t).lower()).encode('ascii', 'ignore').decode()).strip('-'); cle = '-'.join([w for w in cle.split('-') if len(w) > 3][:2]) or 'partie%d' % i
        while cle in pris: cle += '-b'
        pris.add(cle); SEC.append((cle, t, enrichir(h, slug, vus)))
    faq = FAQ or [(esc(q['question']), esc(q['reponse'])) for q in b.get('faq') or [] if not any(q['question'].startswith(o) for o in oter)]
    guide(slug, rub=rub, fil=fil, court=court, emoji=emoji, T=T or propre(b['titre']), H=H or propre(b.get('h1') or b['titre']), D=D or propre(b['description']), LEAD=LEAD or esc(b['reponse']),
          ORG=ORG, DO=DO or [esc(x).rstrip('.') for x in ote(b['faire'])], NO=NO or [esc(x).rstrip('.') for x in ote(b['eviter'])], SEC=SEC, FAQ=faq, SRC=SRC, REL=REL, KW=KW or ', '.join(propre(x) for x in b.get('mots_cles', [])), figure=avant, **k)


if __name__ == '__main__':
    B = charger(sys.argv[1])
    for s in (sys.argv[2:] or B): montrer(B, s)
