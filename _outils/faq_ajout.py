#!/usr/bin/env python3
"""faq_ajout.py : pose dans les guides les questions de faq_verifiees.json, en FAQ visible et en JSON-LD (FAQPage). Idempotent.
Format : {slug: [{"q": "question ?", "r": "réponse, 60 mots au plus", "org": "organisme", "url": "https://page officielle"}]}
Les IA proposent les questions (atelier_ia.html), mais une réponse n'entre dans ce fichier qu'après lecture de la page officielle citée.
Usage : python3 _outils/faq_ajout.py, puis sources_liens.py, metadonnees.py, catalogue.py, controle.py."""
import html, json, os, re, unicodedata
from sources_liens import ROOT, officiel

e = lambda x: html.escape(x, quote=False)


def cle(x):
    return re.sub(r'[^a-z0-9]+', ' ', unicodedata.normalize('NFD', html.unescape(x).lower()).encode('ascii', 'ignore').decode()).strip()


def verifier(slug, x):
    q, r, u = x['q'], x['r'], x['url']
    assert q.endswith(' ?') and len(q) <= 110, (slug, 'question', q)
    assert len(r.split()) <= 60 and '—' not in r and r.endswith('.'), (slug, 'réponse', len(r.split()), r)
    assert u.startswith('https://') and officiel(u), (slug, 'adresse', u)


def main():
    F = json.load(open(os.path.join(ROOT, '_outils/faq_verifiees.json'), encoding='utf-8')); n = pages = 0
    for slug, L in F.items():
        p = os.path.join(ROOT, slug + '.html'); s = s0 = open(p, encoding='utf-8').read()
        s = re.sub(r'<!--faq-ia-->.*?<!--/faq-ia-->', '', s, flags=re.S)
        i = s.find('<section id="faq"'); j = s.find('</section>', i)
        assert i > 0, (slug, 'pas de FAQ')
        deja = {cle(re.sub('<[^>]+>', '', q)) for q in re.findall(r'<summary>(.*?)</summary>', s[i:j], re.S)}
        for x in L:
            verifier(slug, x); assert cle(x['q']) not in deja, (slug, 'question déjà posée', x['q'])
        bloc = ''.join('<details><summary>%s</summary><p>%s <a href="%s" rel="noopener">Source&nbsp;: %s</a></p></details>' % (e(x['q']), e(x['r']), html.escape(x['url'], quote=True), e(x['org'])) for x in L)
        s = s[:j] + '<!--faq-ia-->' + bloc + '<!--/faq-ia-->' + s[j:]

        def graphe(m):
            d = json.loads(m.group(2)); N = d.get('@graph', [d]) if isinstance(d, dict) else d
            for g in N:
                if g.get('@type') == 'FAQPage':
                    mes = {cle(x['q']) for x in L}
                    g['mainEntity'] = [q for q in g['mainEntity'] if cle(q['name']) not in mes] + [{'@type': 'Question', 'name': x['q'], 'acceptedAnswer': {'@type': 'Answer', 'text': x['r']}} for x in L]
            return m.group(1) + json.dumps(d, ensure_ascii=False).replace('</', '<\\/') + m.group(3)
        s = re.sub(r'(<script type="application/ld\+json">)(.*?)(</script>)', lambda m: graphe(m) if '"FAQPage"' in m.group(2) else m.group(0), s, flags=re.S)
        n += len(L); pages += 1
        if s != s0: open(p, 'w', encoding='utf-8').write(s)
    print('%d question(s) dans %d guide(s)' % (n, pages))


main()
