#!/usr/bin/env python3
"""accueil_v30.py — accueil « strictement opérationnel » (version fournie par l'utilisateur, 01/12/2026). Idempotent.

Usage : python3 accueil_v30.py /chemin/du/site   (lancé en fin de chaîne par redesign.py, après app_v19)
Structure : 1 hero · 2 calculateur · 3 pourquoi 72 heures · 4 par où commencer · 5 que faire en cas de ·
6 adapter le kit · 7 ressources · 8 final. Tout le reste de la vitrine (en bref, FAQ, répertoire A-Z,
blocs lp-sec, seo-about) est retiré, ainsi que le JSON-LD FAQPage/HowTo qui le décrivait.
Remplace accueil_v29.py.
"""
import os, re, sys

SITE = sys.argv[1] if len(sys.argv) > 1 else "."
ICONS = "/home/claude/icons/node_modules/lucide-static/icons"
NB = " "


def icon(name, size=24):
    p = os.path.join(ICONS, name + ".svg")
    if not os.path.exists(p):
        return ""
    s = open(p, encoding="utf-8").read()
    s = re.sub(r"<!--.*?-->", "", s, flags=re.S).strip()
    s = re.sub(r'\s(width|height)="\d+"', f' \\1="{size}"', s)
    s = s.replace("<svg", '<svg aria-hidden="true" focusable="false"', 1).replace('stroke-width="2"', 'stroke-width="1.75"')
    s = re.sub(r'\sclass="[^"]*"', ' class="v30-ic"', s, count=1)
    return re.sub(r"\s+", " ", s)


SGDSN = "https://www.sgdsn.gouv.fr/publications/guide-tous-responsables"
UE = "https://commission.europa.eu/topics/preparedness_fr"


def links(items):
    return "".join(f'<li><a href="{h}">{t}</a></li>' for h, t in items)


def block():
    paths = [("kit-de-survie-72h.html", "backpack", "1. Préparer", "Constituer le kit et organiser le foyer.", "Préparation"),
             ("reagir-en-cas-de-crise.html", "compass", "2. Réagir", "Réflexes selon la situation.", "Réflexes"),
             ("comprendre-s-informer.html", "book-open", "3. Comprendre", "Risques et information.", "Risques")]
    p_html = "".join(
        f'<li><a href="{h}">{icon(ic, 28)}<b>{t}</b><span>{d}</span><span class="v30-go">{g} →</span></a></li>'
        for h, ic, t, d, g in paths)
    situations = '<li><a href="coupure-electricite-que-faire.html">Coupure d’électricité</a></li>' \
                 '<li><a href="inondation-que-faire.html">Inondation</a></li>' \
                 '<li><a href="canicule-que-faire.html">Canicule</a></li>' \
                 '<li class="v30-two"><a href="tempete-que-faire.html">Tempête</a><span aria-hidden="true">/</span>' \
                 '<a href="vague-de-froid-que-faire.html">Grand froid</a></li>' \
                 '<li><a href="preparation-catastrophe-naturelle.html">Catastrophe naturelle</a></li>' \
                 '<li><a href="entraide-voisins-crise.html">Entraide voisins</a></li>'
    publics = links([("kit-urgence-bebe.html", "Bébé"), ("kit-urgence-enfants-ecole.html", "Enfants"),
                     ("kit-urgence-personne-agee.html", "Personnes âgées"), ("kit-urgence-handicap.html", "Handicap"),
                     ("kit-urgence-animaux.html", "Animaux")]) + \
        '<li class="v30-two"><a href="kit-urgence-72h-famille-appartement-voiture.html">Appartement</a>' \
        '<span aria-hidden="true">/</span><a href="kit-urgence-voiture.html">Voiture</a></li>'
    ressources = links([("checklist-kit-urgence-72h.html", "Checklist imprimable"), ("sac-de-secours.html", "Sac d’évacuation"),
                        ("combien-eau-stocker-par-personne.html", "Quantité d’eau"),
                        ("aliments-sans-cuisson-kit-urgence.html", "Aliments sans cuisson"),
                        ("plan-familial-mise-en-surete.html", "Plan familial")])
    return (
        '<div id="v30-home">\n'
        '<div class="lp-sec v30-sec" aria-labelledby="v30-72"><h2 class="lp-h" id="v30-72">Pourquoi 72 heures</h2>'
        '<dl class="v30-dl">'
        '<div><dt>Définition</dt><dd>Réserve pour tenir 3 jours en autonomie (eau, électricité ou commerces coupés) ou évacuer.</dd></div>'
        f'<div><dt>Justification</dt><dd>Recommandation <a href="{SGDSN}">SGDSN</a> et <a href="{UE}">stratégie européenne</a>. '
        'Délai pendant lequel les secours traitent les priorités.</dd></div>'
        '<div><dt>Public</dt><dd>Tous les foyers. À adapter selon la composition.</dd></div>'
        '</dl></div>\n'
        '<div class="lp-sec v30-sec" aria-labelledby="v30-paths"><h2 class="lp-h" id="v30-paths">Par où commencer</h2>'
        f'<ol class="v30-paths" role="list">{p_html}</ol></div>\n'
        '<div class="lp-sec v30-sec" aria-labelledby="v30-sit"><h2 class="lp-h" id="v30-sit">Que faire en cas de</h2>'
        f'<ul class="v30-links" role="list">{situations}</ul>'
        '<p class="v30-more"><a href="reagir-en-cas-de-crise.html">Toutes les situations →</a></p></div>\n'
        '<div class="lp-sec v30-sec" aria-labelledby="v30-pub"><h2 class="lp-h" id="v30-pub">Adapter le kit</h2>'
        f'<ul class="v30-links" role="list">{publics}</ul></div>\n'
        '<div class="lp-sec v30-sec" aria-labelledby="v30-res"><h2 class="lp-h" id="v30-res">Ressources</h2>'
        f'<ul class="v30-links" role="list">{ressources}</ul></div>\n'
        '<div class="lp-sec v30-sec v30-final"><p class="v30-final-t">Quantités calculées selon votre foyer.</p>'
        '<p><a class="lp-btn lp-btn1" href="#v22-calc" data-v30="cta-final">Calculer ma liste</a></p>'
        '<p class="v30-g">Gratuit · Sans inscription · Hors ligne</p></div>\n'
        '</div>\n'
    )


CSS = """<style id="v30-css">/* v30 : accueil opérationnel */
.v30-garanties{list-style:none;margin:18px 0 0;padding:0;display:flex;flex-wrap:wrap;gap:6px 0;font-weight:600}
.v30-garanties li+li::before{content:"·";margin:0 .6em;opacity:.7}
.v30-mention{margin:8px 0 0;font-size:.9rem;opacity:.92}.v30-mention a{color:inherit}
.v22-b{min-width:44px;min-height:44px;border:1.5px solid #173F70!important;border-radius:12px}
.v22-b:focus-visible,.v30-sec a:focus-visible{outline:3px solid #173F70;outline-offset:2px}
.v30-apercu{list-style:none;margin:14px 0 0;padding:0;display:flex;flex-wrap:wrap;gap:10px}
.v30-apercu li{background:#fff;border:1px solid #E3DED6;border-radius:999px;padding:8px 16px;font-size:1rem;color:#1E2A38;box-shadow:0 1px 3px rgba(15,36,64,.08)}
.v30-apercu b{font-size:1.15rem;color:#173F70}
.v30-sec{margin-top:40px}
.v30-dl{margin:12px 0 0;display:grid;gap:10px}
.v30-dl>div{display:grid;grid-template-columns:9rem 1fr;gap:12px;background:#fff;border:1px solid #E3DED6;border-radius:12px;padding:12px 16px}
.v30-dl dt{font-weight:700;color:#173F70}.v30-dl dd{margin:0;line-height:1.55}
@media (max-width:560px){.v30-dl>div{grid-template-columns:1fr;gap:2px}}
.v30-paths{list-style:none;margin:12px 0 0;padding:0;display:grid;gap:12px}
@media (min-width:760px){.v30-paths{grid-template-columns:repeat(3,1fr)}}
.v30-paths a{display:flex;flex-direction:column;gap:6px;height:100%;box-sizing:border-box;background:#fff;border:1px solid #E3DED6;border-radius:16px;padding:18px;color:#1E2A38;text-decoration:none;box-shadow:0 1px 3px rgba(15,36,64,.08)}
.v30-paths a:hover{border-color:#173F70;box-shadow:0 4px 12px rgba(15,36,64,.10)}
.v30-paths .v30-ic{color:#173F70}.v30-paths b{font-size:1.1rem}.v30-go{margin-top:auto;color:#173F70;font-weight:600}
.v30-links{list-style:none;margin:12px 0 0;padding:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(190px,1fr));gap:10px}
.v30-links li{display:flex;align-items:center;gap:6px;background:#fff;border:1px solid #E3DED6;border-radius:12px;min-height:48px;padding:0 14px}
.v30-links a{color:#173F70;font-weight:600;text-decoration:none;padding:12px 0}.v30-links a:hover{text-decoration:underline}
.v30-two span{color:#4A5568}
.v30-more{margin:12px 0 0}.v30-more a{color:#173F70;font-weight:600}
.v30-final{text-align:center;padding:28px 16px;background:#F7F5F1;border-radius:16px}
.v30-final .lp-btn{display:inline-block;width:auto;min-width:240px}
.v30-final-t{font-size:1.25rem;font-weight:700;margin:0 0 12px}.v30-g{margin:10px 0 0;color:#4A5568;font-size:.95rem}
</style>"""

JS = """<script id="v30-js">/* v30 : aperçu eau + repas, mesure du démarrage (GoatCounter, sans cookie) */
(function(){
 var calc=document.getElementById('v22-calc'); if(!calc) return;
 var ap=document.getElementById('v30-apercu');
 function n(k){var o=calc.querySelector('output.v22-v[data-k="'+k+'"]');return o?parseInt(o.textContent,10)||0:0}
 function upd(){ if(!ap) return;
  var w=calc.querySelector('li[data-key="eau"] .k72-q b'), pers=n('a')+n('e');
  var eau=w?w.textContent:String(pers*6), rv=String(pers*9);
  var a=ap.querySelector('[data-v30="eau"]'), r=ap.querySelector('[data-v30="repas"]');
  if(a.textContent!==eau) a.textContent=eau; if(r.textContent!==rv) r.textContent=rv;
 }
 upd(); var mo=new MutationObserver(upd), tg=calc.querySelector('.k72')||calc;
 mo.observe(tg,{subtree:true,childList:true,characterData:true});
 calc.querySelectorAll('output.v22-v').forEach(function(o){mo.observe(o,{childList:true,characterData:true,subtree:true})});
 function gc(p){try{if(window.goatcounter&&window.goatcounter.count)window.goatcounter.count({path:p,title:p,event:true})}catch(e){}}
 var started=false;
 calc.addEventListener('click',function(e){ if(!started&&e.target.closest&&e.target.closest('.v22-b')){started=true;gc('calculateur-demarre')} });
 var h=document.querySelector('.lp-hero-in .lp-btn1'); if(h) h.addEventListener('click',function(){gc('cta-hero')});
 var f=document.querySelector('[data-v30="cta-final"]'); if(f) f.addEventListener('click',function(){gc('cta-final')});
})();
</script>"""


def main():
    p = os.path.join(SITE, "index.html")
    s = open(p, encoding="utf-8").read()
    o = s
    # 1. Hero
    s = re.sub(r'<p class="v15-kicker">[^<]*</p>', f'<p class="v15-kicker">Préparation 72{NB}h</p>', s, count=1)
    s = re.sub(r'<h1 id="lpT">.*?</h1>', '<h1 id="lpT">Kit d’urgence 72 h : calculez les quantités exactes pour votre foyer</h1>', s, count=1, flags=re.S)
    s = re.sub(r'<p class="lp-value">.*?</p>',
               '<p class="lp-value">Indiquez le nombre de personnes. Les quantités s’affichent immédiatement.</p>', s, count=1, flags=re.S)
    s = re.sub(r'(<a class="lp-btn lp-btn1" href="#v22-calc">)[^<]*(</a>)', r'\1Calculer ma liste\2', s, count=1)
    s = re.sub(r'(<a class="lp-btn lp-btn2" href="reagir-en-cas-de-crise\.html"[^>]*>)[^<]*(</a>)', r'\1Bons réflexes\2', s, count=1)
    s = re.sub(r'<ul class="(?:v14-engage|v29-trust|v30-garanties)".*?</ul>(?:<p class="(?:v29-indep|v30-mention)">.*?</p>)?',
               '<ul class="v30-garanties" role="list" aria-label="Garanties"><li>Gratuit</li><li>Sans inscription</li>'
               '<li>Hors ligne</li><li>Sources officielles</li></ul>'
               f'<p class="v30-mention">Outil indépendant – Guide <a href="{SGDSN}">« Tous responsables »</a> (SGDSN)</p>',
               s, count=1, flags=re.S)
    # photo calme (réserve dans un placard)
    s = re.sub(r'img/photos/(640/)?vague-de-froid-que-faire\.(webp|jpg)', r'img/photos/\1kit-7-jours-strategie-europeenne-72h.\2', s)
    s = re.sub(r'(<img class="lp-hero-bg" src="img/photos/kit-7-jours-strategie-europeenne-72h\.jpg" alt=")[^"]*"',
               r'\1Provisions du quotidien rangées dans un placard : conserves, pain et biscuits pour tenir trois jours"', s, count=1)
    # 2. Calculateur
    s = re.sub(r'<p class="v22-kick">[^<]*</p>', '', s, count=1)
    s = re.sub(r'<h2 id="v22T">.*?</h2>', '<h2 id="v22T">Liste personnalisée</h2>', s, count=1, flags=re.S)
    s = re.sub(r'<p class="v22-sub">.*?</p>',
               '<p class="v22-sub">Réglez la composition du foyer. Les quantités se mettent à jour en direct.</p>', s, count=1, flags=re.S)
    s = re.sub(r'<p class="v29-apercu".*?</p>\s*', '', s, count=1, flags=re.S)
    if 'id="v30-apercu"' not in s:
        s = s.replace('<div class="k72" id="checklist-72h"',
                      '<ul class="v30-apercu" id="v30-apercu" role="list" aria-live="polite">'
                      '<li>Eau : <b data-v30="eau">12</b> litres</li><li>Repas : <b data-v30="repas">18</b></li></ul>\n'
                      ' <div class="k72" id="checklist-72h"', 1)
    s = s.replace('<a class="v21-cta" href="#app-start" data-v14go="prep">Créer la checklist complète</a>',
                  '<a class="v21-cta" href="#app-start" data-v14go="prep">Ouvrir ma checklist</a>', 1)  # réparation
    s = re.sub(r'(<a class="lp-btn lp-btn1 v22-go" href="#app-start" data-v14go="prep">)[^<]*(</a>)', r'\1Créer la checklist complète\2', s, count=1)
    # les trois « portes » Préparer / Agir / Anticiper font doublon avec « Par où commencer »
    s = re.sub(r'<ul class="v14-doors" role="list".*?</ul>\s*', '', s, count=1, flags=re.S)
    s = re.sub(r'(<h3 class="k72-title" id="k72T">)[^<]*(</h3>)', r'\1Pour 3 jours\2', s, count=1)
    s = re.sub(r'<p class="v29-breath">.*?</p>\s*', '', s, flags=re.S)
    # 3 à 8 : tout ce qui suit le calculateur dans la vitrine est remplacé
    tpl = s.find('<template data-v19="ecrans">')
    if tpl > 0:
        close_home = s.rfind('</section>', 0, tpl)
        close_lp = s.rfind('</section>', 0, close_home)
        starts = [s.find(k) for k in ('<section class="v15-bref"', '<section class="az"', '<div class="lp-sec', '<div id="v30-home">')]
        starts = [i for i in starts if 0 < i < close_lp]
        if starts and close_lp > 0:
            a = min(starts)
            seg = s[a:close_lp]
            keep = "".join(m.group(0) + "\n" for m in re.finditer(r'<script id="v2[45]-js">.*?</script>', seg, re.S))
            s = s[:a] + block() + keep + s[close_lp:]
    s = re.sub(r'<section class="seo-about".*?</section>\s*', '', s, count=1, flags=re.S)
    # JSON-LD de la FAQ et du « en 3 étapes » retirés avec leur contenu visible
    s = re.sub(r'<script type="application/ld\+json" id="v15ld">.*?</script>\s*', '', s, count=1, flags=re.S)
    # CSS + JS (v29 remplacé)
    s = re.sub(r'<style id="v29-css">.*?</style>\n?', '', s, flags=re.S)
    s = re.sub(r'<script id="v29-js">.*?</script>\n?', '', s, flags=re.S)
    s = re.sub(r'<style id="v30-css">.*?</style>\n', '', s, flags=re.S)
    s = re.sub(r'<script id="v30-js">.*?</script>\n', '', s, flags=re.S)
    s = s.replace("</head>", CSS + "\n</head>", 1)
    s = s.replace("</body>", JS + "\n</body>", 1)
    if s != o:
        open(p, "w", encoding="utf-8").write(s)
    print("accueil_v30 :", "modifié" if s != o else "inchangé")


if __name__ == "__main__":
    main()
