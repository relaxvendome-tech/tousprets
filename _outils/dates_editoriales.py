#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""dates_editoriales : date de la dernière modification SIGNIFICATIVE du texte de chaque page, relue dans l'historique git.

Une modification est significative si, dans le contenu éditorial de <main>, au moins SEUIL mots sont ajoutés,
SEUIL/2 mots disparaissent complètement, ou un nombre change (dose, durée, numéro, quantité). Ne comptent pas : images et crédits, menus, sommaires,
« À lire aussi », signature, dates affichées, boutons, données structurées, styles.

Usage :
  python3 _outils/dates_editoriales.py            affiche les écarts (lecture seule)
  python3 _outils/dates_editoriales.py --ecrire   aligne la date visible, Article.dateModified et article:modified_time
La date « Vérifié le » n'est jamais modifiée : elle atteste une vérification humaine des sources.
Ensuite : python3 _outils/catalogue.py (sitemap, flux, index).
Nécessite l'historique complet (git fetch --unshallow)."""
import collections, datetime, glob, html, json, os, re, subprocess, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
SEUIL = 12
MOIS = ['janvier', 'février', 'mars', 'avril', 'mai', 'juin', 'juillet', 'août', 'septembre', 'octobre', 'novembre', 'décembre']
LD = re.compile(r'(<script type="application/ld\+json">)(.*?)(</script>)', re.S)
VISIBLE = re.compile(r'((?:Mis à jour|Dernière mise à jour :?|Dernière vérification des sources :?)(?: le)? )(\d{1,2})(?:er)? ([a-zéû]+) (\d{4})')

def fr(iso):
    y, m, d = map(int, iso[:10].split('-'))
    return '%s %s %d' % ('1er' if d == 1 else d, MOIS[m - 1], y)

def iso(m):
    return '%s-%02d-%02d' % (m.group(4), MOIS.index(m.group(3)) + 1, int(m.group(2)))

RETIRER = [r'<(script|style|svg|nav|figure|form|button|noscript)\b.*?</\1>',
           r'<section[^>]*(?:id="voir-aussi"|class="(?:v56-liens|tp-parcours)[^"]*").*?</section>',
           r'<div class="(?:cta-box|hero-cta|share|meta)[^"]*".*?</div>',
           r'<p class="(?:byline|hero-note|v14-src|limite-ed|pdf-dl)[^"]*".*?</p>',
           r'<ul class="hero-meta.*?</ul>', r'<a class="gcard.*?</a>', r'<[^>]*class="gf-n".*?</p>']
def mots(t):
    i, j = t.find('<main'), t.find('</main>')
    t = t[i:j] if 0 <= i < j else t
    for r in RETIRER: t = re.sub(r, ' ', t, flags=re.S)
    t = html.unescape(re.sub(r'<[^>]+>', ' ', t)).lower().replace('’', "'")
    t = re.sub(r'(?:cette fiche citoyenne indépendante|ce guide citoyen indépendant)[^.]*\.', ' ', t)  # avertissement répété : pas une mise à jour
    t = re.sub(r'(mis à jour|vérifié|dernière mise à jour|dernière vérification des sources|consultés?)[ :]*(le )?\d{1,2}(er)? \w+ \d{4}', ' ', t)
    return collections.Counter(re.findall(r'\w+', t))

def significatif(a, b):
    """a = ancienne version, b = nouvelle. Supprimer une phrase répétée ailleurs dans la page n'est pas une mise à jour."""
    ajout, retrait = b - a, [k for k in a if k not in b]
    return sum(ajout.values()) >= SEUIL or len(retrait) >= SEUIL // 2 or any(k.isdigit() for k in list(ajout) + retrait)

def historique():
    """{page: [(date, commit)]} du plus ancien au plus récent."""
    out = subprocess.run(['git', 'log', '--reverse', '--no-renames', '--format=@%H %cs', '--name-only', '--', '*.html'],
                         cwd=ROOT, capture_output=True, text=True).stdout
    h, c = collections.defaultdict(list), None
    for l in out.splitlines():
        if l.startswith('@'): c = l[1:].split()
        elif l and '/' not in l: h[l].append((c[1], c[0]))
    return h

def dates():
    h, res = historique(), {}
    p = subprocess.Popen(['git', 'cat-file', '--batch'], cwd=ROOT, stdin=subprocess.PIPE, stdout=subprocess.PIPE)
    def lire(c, f):
        p.stdin.write(('%s:%s\n' % (c, f)).encode()); p.stdin.flush()
        e = p.stdout.readline().split()
        if len(e) < 3: return None
        s = p.stdout.read(int(e[2])); p.stdout.read(1)
        return s.decode('utf-8', 'replace')
    for f in sorted(os.path.basename(x) for x in glob.glob(os.path.join(ROOT, '*.html'))):
        ref = date = None
        for d, c in h.get(f, []):
            t = lire(c, f)
            if t is None: continue
            m = mots(t)
            if ref is None or significatif(ref, m): ref, date = m, d
        m = mots(open(os.path.join(ROOT, f), encoding='utf-8').read())
        if ref is None or significatif(ref, m): date = datetime.date.today().isoformat()
        res[f] = date
    p.stdin.close()
    pub = [m for f in res for m in re.findall(r'"datePublished": ?"(\d{4}-\d\d-\d\d)', open(os.path.join(ROOT, f), encoding='utf-8').read())]
    res['tous-les-guides.html'] = max(pub)  # le catalogue change quand un guide est publié
    return res

def noeuds(o):
    if isinstance(o, dict):
        yield o
        for v in o.values(): yield from noeuds(v)
    elif isinstance(o, list):
        for v in o: yield from noeuds(v)

def declaree(t):
    """dateModified du nœud principal de la page (celui qui porte aussi datePublished), sinon date visible, sinon None."""
    for m in LD.finditer(t):
        try: J = json.loads(m.group(2))
        except ValueError: continue
        for n in noeuds(J):
            if n.get('dateModified'): return n['dateModified'][:10]
    v = VISIBLE.search(t)
    return iso(v) if v else None

def appliquer(t, d):
    def ld(m):
        J = json.loads(m.group(2)); ch = False
        for n in noeuds(J):
            if n.get('dateModified') and n['dateModified'][:10] != d2: n['dateModified'] = d2; ch = True
        return m.group(1) + json.dumps(J, ensure_ascii=False) + m.group(3) if ch else m.group(0)
    pub = re.search(r'"datePublished": ?"(\d{4}-\d\d-\d\d)', t)
    d2 = max(d, pub.group(1)) if pub else d
    t = LD.sub(ld, t)
    t = re.sub(r'(<meta property="article:modified_time" content=")[^"]*', lambda m: m.group(1) + d2, t)
    i = t.find('<main')
    corps = VISIBLE.sub(lambda m: m.group(0) if iso(m) == d2 or m.group(1).startswith('Dernière vérif') else m.group(1) + fr(d2), t[i:], count=1)
    return t[:i] + corps

if __name__ == '__main__':
    n = 0; CAT = os.path.join(ROOT, '_outils/catalogue.json'); cat = json.load(open(CAT, encoding='utf-8'))
    for f, d in dates().items():
        p = os.path.join(ROOT, f); t = open(p, encoding='utf-8').read(); u = appliquer(t, d)
        if declaree(t) is None and f in cat['pages']: cat['pages'][f]['modifie'] = d  # page sans date affichée : utilisée par le sitemap
        if u != t:
            n += 1
            if '--ecrire' in sys.argv: open(p, 'w', encoding='utf-8').write(u)
            else: print('%s : déclaré %s, dernière modification significative %s' % (f, declaree(t), d))
    if '--ecrire' in sys.argv: open(CAT, 'w', encoding='utf-8').write(json.dumps(cat, ensure_ascii=False, indent=1) + '\n')
    print(n, 'page(s)', 'alignée(s)' if '--ecrire' in sys.argv else 'à aligner')
