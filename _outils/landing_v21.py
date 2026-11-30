# -*- coding: utf-8 -*-
"""landing_v21 : accueil plus court, sans doublons (plan croisé Gemini + DeepSeek, idempotent).
1. Supprime le bloc sombre « Votre checklist kit 72 h » (doublon du bouton du haut et des 3 étapes).
2. Fusionne « Hors ligne et confidentiel » et « Sources et engagements » en une seule section de 6 cartes.
3. Garde 3 engagements dans le haut de page (les 2 autres sont repris dans la section de confiance).
4. Bloc de texte du bas : retire la 2e liste du kit et le 2e mode d'emploi (déjà en haut de page),
   garde l'introduction, l'entretien en une phrase, les liens et la source.
5. CSS mobile : profils du foyer en 2 colonnes sans sous-titre, cartes de confiance en 2 colonnes.
Lancé par redesign.py juste avant app_v19.py.
Usage : python3 landing_v21.py /chemin/du/site"""
import os, re, sys

ROOT = sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith('--') else os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
F = os.path.join(ROOT, 'index.html')

CSS = """<style id="v21-css">
.lp-trust6{grid-template-columns:repeat(2,minmax(0,1fr))}
@media (min-width:640px){.lp-trust6{grid-template-columns:repeat(3,minmax(0,1fr))}}
@media (max-width:639px){
 .lp-trust6{gap:8px}
 .lp-trust6 a,.lp-trust6 .lp-plain{padding:12px 14px}
 .lp-trust6 small{font-size:.86rem;line-height:1.4}
 .lp-fam{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px}
 .lp-fam .lp-row{padding:8px;gap:10px}
 .lp-fam .lp-row small{display:none}
 .lp-fam .lp-row img{flex:0 0 44px;width:44px;height:44px}
 .lp-fam .lp-row strong{font-size:.9rem;line-height:1.25;overflow-wrap:normal;word-break:normal;-webkit-hyphens:auto;hyphens:auto}
}
/* v21 ordinateur : la vitrine a un en-tête de site, l'appli garde le sien */
.v21-site{display:none}
@media (min-width:900px){
 html:not(.in-app):has(#screen-home.active) .topbar{display:grid;grid-template-columns:auto 1fr auto;align-items:center;column-gap:24px;padding-left:max(24px,calc((100vw - 1120px)/2));padding-right:max(24px,calc((100vw - 1120px)/2))}
 html:not(.in-app):has(#screen-home.active) .topbar .brand{grid-column:1;grid-row:1;justify-self:start}
 html:not(.in-app):has(#screen-home.active) .topbar nav.bottom{display:none!important}
 html:not(.in-app):has(#screen-home.active) .topbar .v21-site{display:flex;grid-column:2;grid-row:1;justify-self:center;align-items:center;gap:4px}
 html:not(.in-app):has(#screen-home.active) .topbar>div:not(.brand){grid-column:3;grid-row:1;justify-self:end}
 html:not(.in-app):has(#screen-home.active) #openSettings .v9-lbl{display:none}
 .v21-site a{padding:10px 14px;border-radius:10px;font-weight:600;font-size:15px;text-decoration:none;color:inherit;white-space:nowrap}
 .v21-site a:hover{background:var(--teal-soft);text-decoration:underline;text-underline-offset:3px}
 .v21-site a:focus-visible{outline:3px solid var(--gold);outline-offset:2px}
 .v21-site a.v21-cta{background:var(--teal);color:#fff;margin-left:8px}
 .v21-site a.v21-cta:hover{filter:brightness(1.08);background:var(--teal)}
 html:not(.in-app):has(#screen-home.active) .v14-doors,html:not(.in-app):has(#screen-home.active) .v15-bref{width:min(1120px,calc(100vw - 64px));margin-left:calc((100% - min(1120px,100vw - 64px))/2)!important;margin-right:0!important}
 html:not(.in-app):has(#screen-home.active) .v15-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px}
 html:not(.in-app):has(#screen-home.active) .v15-ess{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:10px}
 html:not(.in-app):has(#screen-home.active) .v15-steps,html:not(.in-app):has(#screen-home.active) .v15-faq{max-width:820px}
}
</style>"""


def block_end(s, start, tag='div'):
    pat = re.compile(r'<(/?)%s\b[^>]*>' % tag)
    depth = 0
    for m in pat.finditer(s, start):
        depth += -1 if m.group(1) else 1
        if depth == 0:
            return m.end()
    raise ValueError('bloc non fermé')


NESTED = re.compile(r'(<picture>(?:<source[^>]*>)+)<picture>(?:<source[^>]*>)*(<img\b[^>]*>)</picture></picture>')


def fix_nested_pictures():
    """<picture> imbriquée dans une autre (HTML invalide, l'image ne s'affiche pas) : on garde la source responsive extérieure."""
    n = 0
    for f in sorted(os.listdir(ROOT)):
        if not f.endswith('.html'):
            continue
        fp = os.path.join(ROOT, f)
        s = open(fp, encoding='utf-8').read()
        t = NESTED.sub(lambda m: m.group(1) + m.group(2) + '</picture>', s)
        if t != s:
            open(fp, 'w', encoding='utf-8').write(t); n += 1
    return n


def main():
    s = open(F, encoding='utf-8').read()
    o = s
    log = []
    # 1. bloc sombre « Votre checklist kit 72 h »
    i = s.find('<div class="lp-sec lp-kit"')
    if i >= 0:
        e = block_end(s, i)
        s = s[:i] + s[e:]
        log.append('bloc checklist sombre retiré')
    # 2. fusion confidentialité + sources
    if 'lp-trust6' not in s:
        p = s.find('<div class="lp-sec lp-privacy"')
        t = s.find('<div class="lp-sec lp-trust"')
        if p >= 0 and t >= 0:
            pe = block_end(s, p)
            priv = s[p:pe]
            items = re.search(r'<ul class="lp-help-list"[^>]*>(.*?)</ul>', priv, re.S).group(1)
            s = s[:p] + s[pe:]
            t = s.find('<div class="lp-sec lp-trust"')
            te = block_end(s, t)
            trust = s[t:te]
            trust = re.sub(r'(<h2 class="lp-h" id="lpS6">)[^<]*(</h2>)', r'\1Hors ligne, confidentiel et sourcé\2', trust)
            trust = re.sub(r'<p class="lp-intro">.*?</p>',
                           '<p class="lp-intro">La checklist fonctionne sans réseau, vos informations restent sur votre appareil, et chaque guide cite ses sources publiques, à commencer par le guide « Tous responsables ».</p>',
                           trust, count=1, flags=re.S)
            trust = trust.replace('<ul class="lp-trust-list" role="list">', '<ul class="lp-trust-list lp-trust6" role="list">' + items, 1)
            s = s[:t] + trust + s[te:]
            log.append('confidentialité + sources fusionnées')
    # 3. engagements du haut : 3 au lieu de 5
    s2 = re.sub(r'(<ul class="v14-engage"[^>]*>)(.*?)(</ul>)',
                lambda m: m.group(1) + '<li>Gratuit</li><li>Sans inscription</li><li>Fonctionne hors ligne</li>' + m.group(3), s, count=1, flags=re.S)
    if s2 != s:
        s = s2
    # 4. bloc de texte du bas
    a = s.find('<section class="seo-about"')
    if a >= 0:
        e = s.find('</section>', a)
        sec = s[a:e]
        h = re.search(r'<h3[^>]*>Comment fonctionne la checklist', sec)
        pap = sec.find('<p>Vous préférez le papier ?')
        if h and pap > h.start():
            ent = ('<p><strong>Entretien du kit</strong> : rangez-le dans un endroit facile d’accès, à l’abri de l’eau, '
                   'vérifiez-le deux fois par an (dates de péremption, piles) et complétez-le après chaque utilisation. '
                   'Le détail, besoin par besoin, est dans <a href="kit-de-survie-72h.html">la liste complète du kit de survie 72h</a>.</p>\n')
            sec = sec[:h.start()] + ent + sec[pap:]
            s = s[:a] + sec + s[e:]
            log.append('doublons du bas retirés')
    # 5. CSS
    # 5. CSS (remplacé à chaque passage pour suivre les mises à jour)
    if CSS in s:
        s2 = s
    else:
        s2 = re.sub(r'<style id="v21-css">.*?</style>\n?', '', s, flags=re.S)
        s2 = s2.replace('</head>', CSS + '\n</head>', 1)
    if s2 != s:
        s = s2
        log.append('CSS')
    # 6. ordinateur : navigation de site dans l'en-tête de la vitrine
    if 'class="v21-site"' not in s:
        nav = ('<nav class="v21-site" aria-label="Le site Tous prêts"><a href="kit-de-survie-72h.html">Le kit 72 h</a>'
               '<a href="reagir-en-cas-de-crise.html">Bons réflexes</a><a href="tous-les-guides.html">Tous les guides</a>'
               '<a class="v21-cta" href="#app-start" data-v14go="prep">Ouvrir ma checklist</a></nav>')
        s = re.sub(r'(<header class="topbar">\s*<div class="brand">.*?</div>)', lambda m: m.group(1) + nav, s, count=1, flags=re.S)
        log.append('navigation de site (ordinateur)')
    if s != o:
        open(F, 'w', encoding='utf-8').write(s)
    k = fix_nested_pictures()
    if k:
        log.append('%d page(s) : <picture> imbriquée corrigée' % k)
    print('landing_v21 :', ', '.join(log) if log else 'rien à faire', '(%d → %d octets)' % (len(o), len(s)))


if __name__ == '__main__':
    main()
