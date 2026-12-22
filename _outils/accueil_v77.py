# -*- coding: utf-8 -*-
"""accueil_v77 : accueil réorganisé (crises sous le titre, répétitions retirées, pied de page en 3 groupes).
La liste complète du stock ne change pas. Usage : python3 accueil_v77.py /chemin/du/site (sans effet si déjà appliqué)"""
import os, re, sys
R = sys.argv[1]; P = lambda n: os.path.join(R, n)
s = open(P('index.html'), encoding='utf-8').read()
if '<!--v77-crises-->' in s: sys.exit('déjà appliqué')
def cut(a, b, new=''):
    """remplace de a (inclus) jusqu'à b (exclu)"""
    global s
    assert s.count(a) == 1, (s.count(a), a)
    i = s.index(a); k = s.index(b, i); old = s[i:k]; s = s[:i] + new + s[k:]; return old
def sub(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a); s = s.replace(a, b)
ic = lambda d: '<svg viewBox="0 0 24 24" width="26" height="26" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">%s</svg>' % d
CR = [
 ('coupure-electricite-que-faire.html', 'Coupure de courant', '<path d="M13 3 5 14h6l-1 7 8-11h-6z"/>'),
 ('inondation-que-faire.html', 'Inondation', '<path d="M5 11l7-6 7 6M8 10v4M16 10v4M3 18c1.5 0 1.5-1 3-1s1.5 1 3 1 1.5-1 3-1 1.5 1 3 1 1.5-1 3-1 1.5 1 3 1"/>'),
 ('tempete-que-faire.html', 'Tempête', '<path d="M3 9h11a3 3 0 1 0-3-3M3 13h15a3 3 0 1 1-3 3M3 17h7"/>'),
 ('canicule-que-faire.html', 'Canicule', '<circle cx="12" cy="12" r="4"/><path d="M12 3v2M12 19v2M3 12h2M19 12h2M5.6 5.6 7 7M17 17l1.4 1.4M5.6 18.4 7 17M17 7l1.4-1.4"/>'),
 ('vague-de-froid-que-faire.html', 'Grand froid', '<path d="M12 3v18M4.2 7.5l15.6 9M19.8 7.5l-15.6 9M9.5 4.5 12 7l2.5-2.5M9.5 19.5 12 17l2.5 2.5"/>'),
 ('dangers-cyberattaques-consequences.html', 'Cyberattaque', '<rect x="4" y="5" width="16" height="11" rx="2"/><path d="M2.5 19.5h19M12 8v3.500M12 13.6v.1"/>'),
]
crises = '<!--v77-crises--><section class="v77-crises" aria-labelledby="v77c"><div class="v77-h"><h2 id="v77c">Que faire en cas de crise ?</h2><a href="reagir-en-cas-de-crise.html" aria-label="Tout voir : toutes les situations de crise">Tout voir</a></div><ul role="list">' + ''.join('<li><a href="%s">%s<span>%s</span></a></li>' % (u, ic(d), t) for u, t, d in CR) + '</ul></section><!--/v77-crises--> '
sub('<!--v51--><section class="v51-ess"', crises + '<!--v51--><section class="v51-ess"')

# héros : texte plus direct, mention de source conservée
sub('Gratuit · Sans compte · Sans pub</p>', 'Gratuit · Sans compte · Sans publicité</p>')
sub('>Voir mon stock</a></p>', '>Cocher mon stock</a></p>')

# titres
sub('>Liste personnalisée</h2>', '>Mon kit 72 h</h2>')
sub('Réglez la composition du foyer. Les quantités se mettent à jour en direct.', 'Indiquez qui vit chez vous : les quantités s’adaptent.')
sub('🖨️ Imprimer ma liste', ic('<path d="M7 8V3h10v5M7 17H4v-7h16v7h-3M7 14h10v7H7z"/>') + 'Imprimer ma liste')

# répétitions retirées : « Pourquoi 72 heures » (déjà dans L'essentiel et la FAQ), « Par où commencer » (déjà dans le menu)
W = '<div class="lp-sec v30-sec" aria-labelledby="%s">'
cut(W % 'v30-72', W % 'v30-paths'); cut(W % 'v30-paths', W % 'v30-sit')
cut(W % 'v30-sit', W % 'v30-pub'); cut(W % 'v30-pub', W % 'v30-res')
L = lambda t, items, i: '<section aria-labelledby="%s"><h2 id="%s">%s</h2><ul role="list">%s</ul></section>' % (i, i, t, ''.join('<li><a href="%s.html">%s</a></li>' % x for x in items))
cut(W % 'v30-res', '<!--v43-faq-->', '<div class="lp-sec v30-sec v77-duo">' + L('Adapter le kit', [
  ('kit-urgence-bebe', 'Bébé'), ('kit-urgence-enfants-ecole', 'Enfants'), ('kit-urgence-personne-agee', 'Personne âgée'), ('kit-urgence-handicap', 'Handicap'),
  ('kit-urgence-animaux', 'Animaux'), ('kit-urgence-72h-famille-appartement-voiture', 'Appartement'), ('kit-urgence-voiture', 'Voiture'), ('kit-de-survie-72h-pas-cher', 'Petit budget')], 'v30-pub') +
  L('Guides pratiques', [('kit-de-survie-72h', 'Kit de survie 72 h : la liste'), ('sac-de-secours', 'Sac d’évacuation'), ('aliments-sans-cuisson-kit-urgence', 'Repas sans cuisson'), ('frigo-congelateur-coupure-electricite', 'Frigo sans courant'),
  ('black-out-immeuble-appartement-que-faire', 'Panne en immeuble'), ('panne-telecommunications-internet', 'Panne de téléphone et d’Internet'), ('plan-familial-mise-en-surete', 'Plan familial'), ('entraide-voisins-crise', 'Entraide entre voisins'), ('preparation-catastrophe-naturelle', 'Catastrophe naturelle'), ('comprendre-s-informer', 'Comprendre les risques')], 'v30-res') + '</div> ')

# FAQ : 5 questions visibles, les autres dans un volet (le texte reste dans la page)
i = s.index('<!--v43-faq-->'); k = s.index('<!--/v43-faq-->'); f = s[i:k]
m = list(re.finditer(r'<details><summary>.*?</details>', f, re.S)); assert len(m) >= 8, len(m)
f = f[:m[5].start()] + '<details class="v77-plus"><summary>Voir les %d autres questions</summary><div>' % (len(m) - 5) + f[m[5].start():m[-1].end()] + '</div></details>' + f[m[-1].end():]
s = s[:i] + f + s[k:]

# lien « Soutenir » (retrait demandé le 14 décembre) et rappel final en double
cut('<div class="lp-sec v30-sec v42-support">', '<div class="lp-sec v30-sec v30-final">')
i = s.index('<div class="lp-sec v30-sec v30-final">'); k = s.index('</div>', i) + 6; s = s[:i] + s[k:]

# pied de page
i = s.index('<footer class="legal">'); k = s.index('</footer>', i)
play = re.search(r'https://play\.google\.com/[^"]+pied-de-page', s[i:k]).group(0)
N = lambda t, items: '<nav aria-label="%s"><strong>%s</strong><ul role="list">%s</ul></nav>' % (t, t, ''.join('<li><a href="%s">%s</a></li>' % x for x in items))
s = s[:i] + '<footer class="legal v77-pied"><div class="v77-cols">' + N('Se préparer', [('checklist-kit-urgence-72h.html', 'Checklist à imprimer'), ('kit-urgence-72h-famille-appartement-voiture.html', 'Kit selon votre situation'), ('radio-a-piles-kit-urgence.html', 'Radio à piles'), ('diagnostic-suis-je-pret.html', 'Test : suis-je prêt ?'), (play, 'Application Android')]) + \
 N('S’informer', [('tous-les-guides.html', 'Tous les guides'), ('fr-alert-que-faire.html', 'Alerte FR-Alert'), ('kit-urgence-72h-gouvernement.html', 'Le guide du gouvernement'), ('kit-de-survie-gouvernement-pdf.html', 'Le guide officiel en PDF'), ('sources.html', 'Sources et méthode')]) + \
 N('À propos', [('pourquoi.html', 'Notre démarche'), ('charte-editoriale.html', 'Charte éditoriale'), ('mentions-legales.html', 'Mentions légales'), ('confidentialite.html', 'Confidentialité'), ('accessibilite.html', 'Accessibilité'), ('licence-visuels.html', 'Droits d’auteur')]) + \
 '</div><p><strong>Tous prêts</strong>, initiative citoyenne indépendante. Votre liste reste sur cet appareil. Sans publicité, mesure d’audience sans cookie.</p><p>Contenu inspiré des recommandations publiques de la Croix-Rouge / CICR et de guides officiels de protection civile. En cas de doute, suivez toujours les consignes des autorités locales.</p>' + s[k:]

# quantités à la française : 1,1 kg et non 1.1 kg
s, n = re.subn(r'(cible \d+)\.(\d)', r'\1,\2', s); print('quantités', n)
a = "esc(it.unit)+' · cible '+f(t),k,'f'"; assert s.count(a) == 1
s = s.replace(a, "esc(it.unit)+' · cible '+String(f(t)).replace('.',','),k,'f'")
open(P('index.html'), 'w', encoding='utf-8', newline='').write(s)

c = open(P('accueil.css'), encoding='utf-8').read()
c = c.replace(':root{--text-dim:#5A675B;--gold:#7F5A1E;}', ':root{--text-dim:#4A5B72;--gold:#7F5A1E;}').replace('--text-dim:#9FAC9C', '--text-dim:#A9B7CB')
c = c.rstrip('\n') + '''
/* ===== v77 : accueil réorganisé ===== */
.v77-crises{margin:22px 0 0}
.v77-h{display:flex;align-items:baseline;justify-content:space-between;gap:4px 16px;flex-wrap:wrap;margin:0 0 12px}
.v77-h h2,.v77-duo h2{margin:0;font-size:clamp(1.35rem,1.1rem + 1vw,1.75rem);line-height:1.2;font-weight:800;letter-spacing:-.015em;color:var(--text)}
.v77-h a{display:inline-flex;align-items:center;min-height:44px;font-weight:600;color:var(--teal);text-underline-offset:4px}
.v77-crises ul{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px}
.v77-crises li{margin:0}
.v77-crises li a{display:flex;align-items:center;gap:12px;min-height:64px;height:100%;box-sizing:border-box;padding:10px 14px;border-radius:14px;border:1px solid var(--line);background:var(--bg-raised);color:var(--text);font-weight:700;line-height:1.25;text-decoration:none;transition:border-color .15s,background-color .15s}
.v77-crises li svg{flex:none;color:var(--teal)}
.v77-crises li a:hover{border-color:var(--teal);background:var(--teal-soft)}
.v77-crises a:focus-visible,.v77-duo a:focus-visible,.v77-pied a:focus-visible,.v48-print:focus-visible{outline:3px solid #D9731A;outline-offset:3px}
#screen-home .v51-ess{margin-top:24px}
.v77-duo{display:grid;gap:32px}
.v77-duo ul{list-style:none;margin:12px 0 0;padding:0;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px}
.v77-duo li{margin:0}
#v30-home .v77-duo a{display:flex;align-items:center;height:100%;box-sizing:border-box;min-height:48px;padding:8px 14px;border-radius:12px;border:1px solid var(--line);background:var(--bg-raised);color:var(--teal);font-weight:600;line-height:1.25;text-decoration:none;transition:border-color .15s,background-color .15s}
#v30-home .v77-duo a:hover{border-color:var(--teal);background:var(--teal-soft)}
.v43-faq summary{list-style:none;display:flex;align-items:center;justify-content:space-between;gap:14px;line-height:1.35}
.v43-faq summary::-webkit-details-marker{display:none}
.v43-faq summary::after{content:"";flex:none;width:9px;height:9px;margin-right:4px;border-right:2px solid var(--teal);border-bottom:2px solid var(--teal);transform:rotate(45deg);transition:transform .15s}
.v43-faq details[open]>summary::after{transform:rotate(-135deg)}
.v43-faq .v77-plus{background:none;border:0;padding:0}
.v43-faq .v77-plus>summary{justify-content:center;color:var(--teal);min-height:44px;padding:0}
#screen-home .v48-print{display:inline-flex;align-items:center;gap:10px;min-height:48px;padding:0 20px;border:1.5px solid var(--teal);background:var(--bg-raised);color:var(--teal);font:700 1.0625rem/1.2 var(--sans);border-radius:12px;cursor:pointer}
#screen-home .v48-print:hover{background:var(--teal-soft)}
.v48-d summary{cursor:pointer;min-height:28px;font-weight:700}
footer.legal.v77-pied{text-align:left;font-size:1rem}
.v77-cols{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:24px 20px;margin:8px 0 20px}
.v77-cols strong{display:block;margin:0 0 4px;color:var(--text)}
.v77-cols ul{list-style:none;margin:0;padding:0}
main .v77-cols a{display:flex;align-items:center;min-height:44px;padding:4px 0;line-height:1.3;text-decoration:none}
main .v77-cols a:hover{text-decoration:underline}
.v77-pied p{margin:0 0 10px;font-size:.9375rem;line-height:1.55;max-width:75ch}
@media (max-width:699px){
 #screen-home .v22-steps{grid-template-columns:repeat(2,minmax(0,1fr));gap:8px}
 #screen-home .v22-st{display:block;padding:8px}
 #screen-home .v22-lab{margin:0 0 4px}
 #screen-home .v22-ctl{margin:0}
 #screen-home .v31-chips{display:flex;flex-wrap:wrap;gap:6px}
 #screen-home .v31-chip{padding:6px 12px}
 #screen-home .v42-hero .lp-cta{display:grid;grid-template-columns:1fr 1fr;gap:8px}
 #screen-home .v42-hero .lp-cta .lp-btn{padding:8px;font-size:1rem;margin:0}
 #screen-home .v42-hero .v30-mention{font-size:.875rem;margin:10px 0}
 #screen-home .v22-cta .lp-btn{width:100%;box-sizing:border-box}
 .v77-cols nav:last-child{grid-column:1/-1}
 .v77-cols nav:last-child ul{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:0 20px}
}
@media (max-width:359px){#screen-home .v22-steps{grid-template-columns:minmax(0,1fr)}.v77-crises li a{padding:8px 10px;gap:8px}}
@media (min-width:700px){
 .v77-crises{--w:min(1120px,calc(100vw / var(--zf,1) - 48px));width:var(--w);margin-left:calc((100% - var(--w))/2)}
 .v77-crises ul{grid-template-columns:repeat(3,minmax(0,1fr))}
 .v77-duo{grid-template-columns:1fr 1fr;gap:40px}
 .v77-cols{grid-template-columns:repeat(3,minmax(0,1fr))}
}
@media (min-width:1000px){.v77-crises ul{grid-template-columns:repeat(6,minmax(0,1fr))}.v77-crises li a{flex-direction:column;align-items:flex-start;justify-content:space-between;padding:16px;min-height:104px}}
@media print{.v77-crises,.v77-duo,.v77-cols{display:none}}
@media (prefers-reduced-motion:reduce){.v77-crises a,.v77-duo a,.v43-faq summary::after{transition:none}}
@media (min-width:901px){
 html:not(.in-app) .topbar .brand{display:none}
 html:not(.in-app):has(#screen-home.active) .topbar .v21-site{grid-column:1;justify-self:start}
 html:not(.in-app) .topbar{justify-content:flex-start}
 html:not(.in-app) .v77-crises{margin-top:28px}
}
/* /v77 */
'''
open(P('accueil.css'), 'w', encoding='utf-8', newline='').write(c)
print('ok')
