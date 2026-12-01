#!/usr/bin/env python3
"""accueil_v29.py — refonte de l'accueil (plan des 20 agents, 01/12/2026). Idempotent.

Usage : python3 accueil_v29.py /chemin/du/site   (lancé en fin de chaîne par redesign.py, après app_v19)
Briefs délégués : Gemini (stratégie, hero, calculateur), ChatGPT (microcopy), Mistral (design system, icônes).
- J1 hero : surtitre, H1 (garde « Kit d'urgence 72 h »), sous-titre orienté résultat, photo calme, 4 garanties.
- J2 calculateur : textes, aperçu eau + repas en direct (aria-live), bouton plus clair.
- J3 design system scopé à l'accueil (fond chaud, cartes, compteurs à 3:1, focus).
- J4 8 indispensables en cartes avec icônes Lucide ; phrases de respiration.
- J5 « Pourquoi 72 h » avec 3 repères sourcés.
- J6 répertoire des aliments replié ; avertissement rouge remplacé par un encart calme.
- J7 mesure GoatCounter (premier clic sur le calculateur) et test A/B hebdomadaire du bouton principal.
"""
import os, re, sys

SITE = sys.argv[1] if len(sys.argv) > 1 else "."
ICONS = "/home/claude/icons/node_modules/lucide-static/icons"
MARK = "<!--v29-->"


def icon(name, size=24):
    p = os.path.join(ICONS, name + ".svg")
    if not os.path.exists(p):
        return ""
    s = open(p, encoding="utf-8").read()
    s = re.sub(r"<!--.*?-->", "", s, flags=re.S).strip()
    s = re.sub(r'\s(width|height)="\d+"', f' \\1="{size}"', s)
    s = s.replace("<svg", '<svg aria-hidden="true" focusable="false"', 1).replace('stroke-width="2"', 'stroke-width="1.75"')
    s = re.sub(r'\sclass="[^"]*"', ' class="v29-ic"', s, count=1)
    return re.sub(r"\s+", " ", s)


def sub1(s, old, new):
    """remplace une seule fois si présent (idempotence : l'ancien texte disparaît)"""
    return s.replace(old, new, 1) if old in s else s


TRUST = [("gift", "Gratuit", "Aucun paiement, aucun abonnement."),
         ("wifi-off", "Fonctionne hors ligne", "Votre liste reste disponible sans connexion."),
         ("user-x", "Sans inscription", "Pas de compte, pas d'adresse à donner."),
         ("book-open", "Sources publiques", "D'après le guide « Tous responsables » (SGDSN)."),]

ESS_ICONS = ["droplets", "utensils", "pill", "briefcase-medical", "radio", "flashlight", "folder-open", "banknote"]

CSS = """<style id="v29-css">/* v29 : design system de l'accueil (agents 15 à 17, Mistral) */
:root{--v29-bg:#F7F5F1;--v29-line:#E3DED6;--v29-ink:#1E2A38;--v29-dim:#4A5568;--v29-p6:#173F70;--v29-ok:#1B7A43;--v29-sh:0 1px 3px rgba(15,36,64,.08),0 1px 2px rgba(15,36,64,.04);--v29-sh2:0 4px 12px rgba(15,36,64,.10)}
.v29-trust{list-style:none;margin:22px 0 0;padding:0;display:grid;grid-template-columns:1fr;gap:10px;max-width:680px}
@media (min-width:600px){.v29-trust{grid-template-columns:1fr 1fr}}
.v29-trust li{display:flex;gap:10px;align-items:flex-start;background:rgba(255,255,255,.94);color:var(--v29-ink);border-radius:12px;padding:10px 12px;box-shadow:var(--v29-sh);text-align:left}
.v29-trust .v29-ic{flex:none;color:var(--v29-p6);margin-top:2px}
.v29-trust b{display:block;font-size:.95rem;line-height:1.3}.v29-trust span{display:block;font-size:.85rem;line-height:1.4;color:var(--v29-dim)}
.v29-indep{margin:10px 0 0;font-size:.85rem;line-height:1.5;opacity:.92}
.v22-calc{background:var(--v29-bg)}
.v22-b{min-width:44px;min-height:44px;border:1.5px solid var(--v29-p6)!important;border-radius:12px}
.v22-b:focus-visible,.v29-btn:focus-visible,.v15-ess a:focus-visible,.v29-az>summary:focus-visible{outline:3px solid var(--v29-p6);outline-offset:2px}
.v29-apercu{margin:14px 0 0;display:flex;flex-wrap:wrap;gap:10px}
.v29-apercu span{display:inline-flex;align-items:center;gap:8px;background:#fff;border:1px solid var(--v29-line);border-radius:999px;padding:8px 14px;font-size:.95rem;color:var(--v29-ink);box-shadow:var(--v29-sh)}
.v29-apercu b{font-size:1.1rem;color:var(--v29-p6)}
.v29-breath{max-width:40rem;margin:28px auto 8px;text-align:center;font-size:1.05rem;line-height:1.5;color:var(--v29-dim)}
ol.v15-ess .v29-ic{flex:none;color:var(--v29-p6);margin-right:8px;vertical-align:-5px}
.v29-proofs{list-style:none;margin:10px 0 0;padding:0;display:grid;gap:8px}
.v29-proofs li{background:#fff;border:1px solid var(--v29-line);border-radius:12px;padding:10px 12px;font-size:.92rem;line-height:1.5}
.v29-az>summary{cursor:pointer;display:inline-flex;align-items:center;min-height:44px;padding:10px 18px;margin:12px 0;border:1.5px solid var(--v29-p6);border-radius:12px;background:#fff;color:var(--v29-p6);font-weight:600}
.stock-warn.v29-note{margin:12px 0 0;padding:12px 14px;border:1px solid #BFD6E6;border-left:4px solid #0F5E8C;border-radius:12px;background:#E7F1F7;color:#0F3F5E;font-weight:600;line-height:1.5}
</style>"""

JS = """<script id="v29-js">/* v29 : aperçu eau + repas, mesure du démarrage (GoatCounter, sans cookie), A/B hebdomadaire du bouton */
(function(){
 var calc=document.getElementById('v22-calc'); if(!calc) return;
 var ap=document.getElementById('v29-apercu');
 function n(k){var o=calc.querySelector('output.v22-v[data-k="'+k+'"]');return o?parseInt(o.textContent,10)||0:0}
 function upd(){ if(!ap) return;
  var w=calc.querySelector('li[data-key="eau"] .k72-q b'), pers=n('a')+n('e');
  var eau=w?w.textContent:String(pers*6);
  var a=ap.querySelector('[data-v29="eau"]'), r=ap.querySelector('[data-v29="repas"]'), rv=String(pers*9);
  if(a.textContent!==eau) a.textContent=eau;
  if(r.textContent!==rv) r.textContent=rv;
 }
 upd(); var mo=new MutationObserver(upd), tg=calc.querySelector('.k72')||calc;
 mo.observe(tg,{subtree:true,childList:true,characterData:true});
 calc.querySelectorAll('output.v22-v').forEach(function(o){mo.observe(o,{childList:true,characterData:true,subtree:true})});
 function gc(p){try{if(window.goatcounter&&window.goatcounter.count)window.goatcounter.count({path:p,title:p,event:true})}catch(e){}}
 var started=false;
 calc.addEventListener('click',function(e){ if(!started&&e.target.closest&&e.target.closest('.v22-b')){started=true;gc('calculateur-demarre')} });
 var btn=document.querySelector('.lp-hero-in .lp-btn1');
 if(btn){ var d=new Date(), wk=Math.floor((Date.UTC(d.getFullYear(),d.getMonth(),d.getDate())/864e5+3)/7), v=(wk%2)?'B':'A';
  if(v==='B') btn.textContent='Démarrer mon calcul en 30 secondes';
  btn.addEventListener('click',function(){gc('cta-hero-'+v)}); }
})();
</script>"""


def main():
    p = os.path.join(SITE, "index.html")
    s = open(p, encoding="utf-8").read()
    o = s
    # --- J1 hero ---
    s = sub1(s, '<p class="v15-kicker">Être prêt change tout.</p>', '<p class="v15-kicker">Se préparer, simplement.</p>')
    s = re.sub(r'(<h1 id="lpT">Kit d’urgence 72[\s\u00a0]h[\s\u00a0]: préparez votre )famille( sereinement)', r'\1foyer\2', s, count=1)
    s = s.replace('<link rel="preload" as="image" href="img/photos/vague-de-froid-que-faire.webp"',
                  '<link rel="preload" as="image" href="img/photos/kit-7-jours-strategie-europeenne-72h.webp"', 1)
    s = re.sub(r'<p class="lp-value">Préparez votre foyer d’après le guide[^<]*</p>',
               '<p class="lp-value">Calculez les quantités pour votre foyer : eau, repas, bébés, animaux. '
               'D’après le guide « Tous responsables », à votre rythme.</p>', s, count=1)
    if 'class="v29-trust"' not in s:
        items = "".join(f'<li>{icon(i, 20)}<span><b>{t}</b><span>{d}</span></span></li>' for i, t, d in TRUST)
        s = re.sub(r'<ul class="v14-engage" role="list" aria-label="Nos engagements">.*?</ul>',
                   f'<ul class="v29-trust" role="list" aria-label="Nos garanties">{items}</ul>'
                   '<p class="v29-indep">Tous prêts est un outil citoyen indépendant, sans lien avec les services de l’État. '
                   'Il aide à mettre en pratique les recommandations publiques.</p>', s, count=1, flags=re.S)
    # photo calme : réserve rangée dans un placard (au lieu d'un village enneigé)
    s = re.sub(r'(<picture><source srcset=")img/photos/640/vague-de-froid-que-faire\.webp 640w, img/photos/vague-de-froid-que-faire\.webp 960w'
               r'(" sizes="100vw" type="image/webp"><img class="lp-hero-bg" src=")img/photos/vague-de-froid-que-faire\.jpg" alt="[^"]*"',
               r'\1img/photos/640/kit-7-jours-strategie-europeenne-72h.webp 640w, img/photos/kit-7-jours-strategie-europeenne-72h.webp 960w'
               r'\2img/photos/kit-7-jours-strategie-europeenne-72h.jpg" alt="Provisions du quotidien rangées dans un placard : conserves, pain et biscuits pour tenir trois jours"',
               s, count=1)
    # --- J2 calculateur ---
    s = sub1(s, '<p class="v22-kick">Checklist gratuite</p>', '<p class="v22-kick">Votre préparation commence ici</p>')
    s = sub1(s, '<h2 id="v22T">Votre checklist kit 72 h, quantités exactes</h2>',
             '<h2 id="v22T">Votre liste kit 72 h personnalisée, quantités exactes</h2>')
    s = sub1(s, '<p class="v22-sub">Indiquez qui vit chez vous : la liste se calcule tout de suite, cochez ce que vous avez déjà.</p>',
             '<p class="v22-sub">Ajustez votre foyer : les quantités se mettent à jour en direct, sans envoi de données. '
             'Cochez ensuite ce que vous avez déjà.</p>')
    if 'id="v29-apercu"' not in s:
        s = sub1(s, '<div class="k72" id="checklist-72h"',
                 '<p class="v29-apercu" id="v29-apercu" aria-live="polite">'
                 + f'<span>{icon("droplets", 20)}<b data-v29="eau">12</b> litres d’eau</span>'
                 + f'<span>{icon("utensils", 20)}<b data-v29="repas">18</b> repas sans cuisson</span></p>\n <div class="k72" id="checklist-72h"')
    s = sub1(s, '<h3 class="k72-title" id="k72T">Ma liste de courses pour 3 jours</h3>',
             '<h3 class="k72-title" id="k72T">Ce qu’il faut à votre foyer pour 3 jours</h3>')
    s = sub1(s, 'data-v14go="prep">Créer ma checklist complète</a>', 'data-v14go="prep">Ouvrir ma checklist complète</a>')
    # --- J4 respiration ---
    if 'class="v29-breath"' not in s:
        s = sub1(s, '<section class="v22-calc" id="v22-calc"',
                 '<p class="v29-breath">Chaque foyer est différent. Votre préparation aussi.</p>\n      <section class="v22-calc" id="v22-calc"')
        s = sub1(s, '<section class="v15-bref" aria-labelledby="v15BrefT">',
                 '<p class="v29-breath">Pas besoin de tout acheter aujourd’hui : avancez à votre rythme.</p>\n'
                 '      <section class="v15-bref" aria-labelledby="v15BrefT">')
        s = sub1(s, '<section class="az" id="aliments"',
                 '<p class="v29-breath">Une fois votre liste prête, il ne reste qu’à ranger vos réserves.</p>\n<section class="az" id="aliments"')
    # --- J5 pourquoi 72 h + pour qui ---
    s = re.sub(r'<div><h3>Pourquoi 72 heures \?</h3><p>.*?</p></div>',
               '<div><h3>Pourquoi se préparer pour 72 heures ?</h3><p>Lors d’une crise, l’eau, l’électricité, les transports ou les '
               'communications peuvent être perturbés, et les secours vont d’abord aux personnes les plus vulnérables. '
               'Avoir de quoi couvrir les besoins de votre foyer pendant trois jours permet de traverser cette période plus sereinement.</p>'
               '<ul class="v29-proofs" role="list">'
               '<li>Le SGDSN a publié le guide « Tous responsables » le 20 novembre 2025 '
               '(<a href="https://www.sgdsn.gouv.fr/publications/guide-tous-responsables">sgdsn.gouv.fr</a>).</li>'
               '<li>La stratégie européenne pour une Union de la préparation (26 mars 2025) vise une autonomie d’au moins 72 heures '
               '(<a href="https://commission.europa.eu/topics/preparedness_fr">Commission européenne</a>).</li>'
               '<li>Les recommandations publiques prévoient 6 litres d’eau par personne pour 72 heures '
               '(<a href="https://www.info.gouv.fr/risques/se-preparer-a-une-situation-durgence">info.gouv.fr</a>).</li></ul></div>',
               s, count=1, flags=re.S)
    s = sub1(s, '<div><h3>Pour qui ?</h3>', '<div><h3>Un kit adapté à chaque foyer</h3>')
    # --- J4 8 indispensables en cartes ---
    m = re.search(r'<ol class="v15-ess">(.*?)</ol>', s, re.S)
    if m and "v29-ic" not in m.group(1):
        lis = re.findall(r'<li>.*?</li>', m.group(1), re.S)
        new = []
        for k, li in enumerate(lis):
            ic = icon(ESS_ICONS[k], 24) if k < len(ESS_ICONS) else ""
            li = li.replace("<span>", ic + "<span>", 1)
            new.append(li)
        body = "\n          ".join(new)
        body = body.replace('<a href="kit-de-survie-72h.html">' + icon("banknote", 24) + '<span><strong>Argent liquide</strong>',
                            '<a href="argent-liquide-kit-urgence.html">' + icon("banknote", 24) + '<span><strong>Argent liquide</strong>')
        s = s[:m.start(1)] + "\n          " + body + "\n        " + s[m.end(1):]
    # --- retrait des « 8 indispensables » (doublon de la liste détaillée avec quantités, demande du 01/12/2026) ---
    i = s.find('<h3 class="v15-h3">Les 8 indispensables</h3>')
    if i >= 0:
        j = s.find('<h3 class="v15-h3">Utiliser la checklist', i)
        if j > i:
            s = s[:i] + s[j:]
    # --- J6 répertoire replié, encart calme ---
    s = re.sub(r'<p class="stock-warn" role="note" style="[^"]*">⚠️ ', '<p class="stock-warn v29-note" role="note">', s, count=1)
    if 'class="v29-az"' not in s:
        i = s.find('<section class="az" id="aliments"')
        if i >= 0:
            h = s.find('<div class="az-head">', i)
            he = s.find('</div>', h) + 6
            end = s.find('</section>', he)
            if h > 0 and end > he:
                s = (s[:he] + '\n<details class="v29-az"><summary>Afficher le répertoire des aliments</summary>'
                     + s[he:end] + '</details>\n' + s[end:])
    # --- CSS + JS ---
    s = re.sub(r'<style id="v29-css">.*?</style>\n', '', s, flags=re.S)
    s = re.sub(r'<script id="v29-js">.*?</script>\n', '', s, flags=re.S)
    s = s.replace("</head>", CSS + "\n</head>", 1)
    s = s.replace("</body>", JS + "\n</body>", 1)
    if s != o:
        open(p, "w", encoding="utf-8").write(s)
    print("accueil_v29 :", "modifié" if s != o else "inchangé")


if __name__ == "__main__":
    main()
