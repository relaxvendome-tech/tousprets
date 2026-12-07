#!/usr/bin/env python3
"""accueil_v52.py — Refonte visuelle de l'accueil d'après l'audit de ChatGPT sur captures réelles
(déc. 2026), relu et adapté aux vrais sélecteurs :
 1. bouclier vivant (géométrie du logo) dans le bandeau, synchronisé avec le compteur du stock ;
 2. menu de l'appli allégé (onglets sans bordure) ;
 3. bouton orange : texte bleu nuit (contraste AA ≈ 5:1) ;
 4. calculateur : chiffres plus grands, « + » plein ;
 5. conseil alimentaire en vert bienveillant (le rouge est réservé aux dangers) ;
 6. icônes SVG homogènes à la place des émojis (rubriques du stock, « Pourquoi 72 heures ») ;
 7. « Pourquoi 72 heures » sans cadres / « Par où commencer » en cartes d'action ;
 8. liens « Que faire / Adapter / Ressources » en répertoire éditorial.
Idempotent. Ne touche pas au JavaScript existant."""
import os, re, sys
SITE = sys.argv[1] if len(sys.argv) > 1 else "."

ICONS = {
 "feculents": '<path d="M2 22 16 8"/><path d="M3.47 12.53 5 11l1.53 1.53a3.5 3.5 0 0 1 0 4.94L5 19l-1.53-1.53a3.5 3.5 0 0 1 0-4.94Z"/><path d="M7.47 8.53 9 7l1.53 1.53a3.5 3.5 0 0 1 0 4.94L9 15l-1.53-1.53a3.5 3.5 0 0 1 0-4.94Z"/><path d="M11.47 4.53 13 3l1.53 1.53a3.5 3.5 0 0 1 0 4.94L13 11l-1.53-1.53a3.5 3.5 0 0 1 0-4.94Z"/><path d="M20 2h2v2a4 4 0 0 1-4 4h-2V6a4 4 0 0 1 4-4Z"/><path d="M11.47 17.47 13 19l-1.53 1.53a3.5 3.5 0 0 1-4.94 0L5 19l1.53-1.53a3.5 3.5 0 0 1 4.94 0Z"/><path d="M15.47 13.47 17 15l-1.53 1.53a3.5 3.5 0 0 1-4.94 0L9 15l1.53-1.53a3.5 3.5 0 0 1 4.94 0Z"/><path d="M19.47 9.47 21 11l-1.53 1.53a3.5 3.5 0 0 1-4.94 0L13 11l1.53-1.53a3.5 3.5 0 0 1 4.94 0Z"/>',
 "proteines": '<path d="M10.165 6.598C9.954 7.478 9.64 8.36 9 9c-.64.64-1.521.954-2.402 1.165A6 6 0 0 0 8 22c7.732 0 14-6.268 14-14a6 6 0 0 0-11.835-1.402Z"/><path d="M5.341 10.62a4 4 0 1 0 5.279-5.28"/>',
 "vege": '<path d="M7 20h10"/><path d="M10 20c5.5-2.5.8-6.4 3-10"/><path d="M9.5 9.4c1.1.8 1.8 2.2 2.3 3.7-2 .4-3.5.4-4.8-.3-1.2-.6-2.3-1.9-3-4.2 2.8-.5 4.4 0 5.5.8z"/><path d="M14.1 6a7 7 0 0 0-1.1 4c1.9-.1 3.3-.6 4.3-1.4 1-1 1.6-2.3 1.7-4.6-2.7.1-4 1-4.9 2z"/>',
 "viandes": '<circle cx="12.5" cy="8.5" r="2.5"/><path d="M12.5 2a6.5 6.5 0 0 0-6.22 4.6c-1.1 3.13-.78 3.9-3.18 6.08A3 3 0 0 0 5 18c4 0 8.4-1.8 11.37-4.3A6.5 6.5 0 0 0 12.5 2Z"/><path d="m18.5 6 2.19 4.5a6.48 6.48 0 0 1-2.29 7.2C15.4 20.2 11 22 7 22a3 3 0 0 1-2.68-1.66L2.4 16.5"/>',
 "poissons": '<path d="M6.5 12c.94-3.46 4.94-6 8.5-6 3.56 0 6.06 2.54 7 6-.94 3.47-3.44 6-7 6s-7.56-2.53-8.5-6Z"/><path d="M18 12v.5"/><path d="M16 17.93a9.77 9.77 0 0 1 0-11.86"/><path d="M7 10.67C7 8 5.58 5.97 2.73 5.5c-1 1.5-1 5 .23 6.5-1.24 1.5-1.24 5-.23 6.5C5.58 18.03 7 16 7 13.33"/>',
 "legumes": '<path d="M2.27 21.7s9.87-3.5 12.73-6.36a4.5 4.5 0 0 0-6.36-6.37C5.77 11.84 2.27 21.7 2.27 21.7z"/><path d="M8.64 14l-2.05-2.04"/><path d="M15.34 15l-2.46-2.46"/><path d="M22 9s-1.33-2-3.5-2C16.86 7 15 9 15 9s1.33 2 3.5 2S22 9 22 9z"/><path d="M15 2s-2 1.33-2 3.5S15 9 15 9s2-1.84 2-3.5C17 3.33 15 2 15 2z"/>',
 "graisses": '<path d="M10 2h4"/><path d="M10.5 2v3.2a2 2 0 0 1-.6 1.4L8.4 8.1A3.4 3.4 0 0 0 7.4 10.5V20a2 2 0 0 0 2 2h5.2a2 2 0 0 0 2-2v-9.5a3.4 3.4 0 0 0-1-2.4l-1.5-1.5a2 2 0 0 1-.6-1.4V2"/><path d="M7.4 13h9.2"/><path d="M12 15.5c-.9 1-1.3 1.7-1.3 2.3a1.3 1.3 0 0 0 2.6 0c0-.6-.4-1.3-1.3-2.3Z"/>',
 "sucres": '<path d="M10 7v10.9"/><path d="M14 6.1V17"/><path d="M16 7V3a1 1 0 0 1 1.707-.707 2.5 2.5 0 0 0 2.152.717 1 1 0 0 1 1.131 1.131 2.5 2.5 0 0 0 .717 2.152A1 1 0 0 1 21 8h-4"/><path d="M16.536 7.465a5 5 0 0 0-7.072 0l-2 2a5 5 0 0 0 0 7.07 5 5 0 0 0 7.072 0l2-2a5 5 0 0 0 0-7.07"/><path d="M8 17v4a1 1 0 0 1-1.707.707 2.5 2.5 0 0 0-2.152-.717 1 1 0 0 1-1.131-1.131 2.5 2.5 0 0 0-.717-2.152A1 1 0 0 1 3 16h4"/>',
 "boissons": '<path d="M10 2v2"/><path d="M14 2v2"/><path d="M6 2v2"/><path d="M16 8a1 1 0 0 1 1 1v8a4 4 0 0 1-4 4H7a4 4 0 0 1-4-4V9a1 1 0 0 1 1-1h14a4 4 0 1 1 0 8h-1"/>',
 "healthBlock": '<path d="M12 11v4"/><path d="M14 13h-4"/><path d="M16 6V4a2 2 0 0 0-2-2h-4a2 2 0 0 0-2 2v2"/><path d="M18 6v14"/><path d="M6 6v14"/><rect width="20" height="14" x="2" y="6" rx="2"/>',
 "gearBlock": '<path d="M18 6c0 2-2 2-2 4v10a2 2 0 0 1-2 2h-4a2 2 0 0 1-2-2V10c0-2-2-2-2-4V2h12z"/><path d="M6 6h12"/><path d="M12 12v2"/>',
 "secours": '<path d="M7 18v-6a5 5 0 1 1 10 0v6"/><path d="M5 21a1 1 0 0 0 1 1h12a1 1 0 0 0 1-1v-1a2 2 0 0 0-2-2H7a2 2 0 0 0-2 2z"/><path d="M21 12h1"/><path d="M18.5 4.5 18 5"/><path d="M2 12h1"/><path d="M12 2v1"/><path d="m4.929 4.929.707.707"/><path d="M12 12v6"/>',
 "eau": '<path d="M12 22a7 7 0 0 0 7-7c0-2-1-3.9-3-5.5s-3.5-4-4-6.5c-.5 2.5-2 4.9-4 6.5C6 11.1 5 13 5 15a7 7 0 0 0 7 7z"/>',
 "boussole": '<circle cx="12" cy="12" r="10"/><path d="m16.24 7.76-1.804 5.411a2 2 0 0 1-1.265 1.265L7.76 16.24l1.804-5.411a2 2 0 0 1 1.265-1.265z"/>',
}
SPRITE = ('<!--v52-sprite--><svg width="0" height="0" style="position:absolute" aria-hidden="true" focusable="false"><defs>'
          + "".join(f'<symbol id="tpi-{k}" viewBox="0 0 24 24">{v}</symbol>' for k, v in ICONS.items())
          + '</defs></svg><!--/v52-sprite-->')
def use(k): return f'<svg class="tpi" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><use href="#tpi-{k}"/></svg>'

SHIELD = '''<!--v52-shield--><a class="v52-shield" href="#checklist-72h" role="progressbar" aria-label="Ma préparation : part de la liste du stock déjà réunie" aria-valuemin="0" aria-valuemax="100" aria-valuenow="0" style="--p:0">
<svg class="v52-art" viewBox="6 4 52 56" aria-hidden="true" focusable="false"><defs><clipPath id="v52clip"><path d="M32 9.5 49.5 16v14.5c0 11.5-7.6 19.6-17.5 23.8C22.1 50.1 14.5 42 14.5 30.5V16Z"/></clipPath><linearGradient id="v52grad" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#D9731A"/><stop offset="1" stop-color="#F0A055"/></linearGradient><radialGradient id="v52halo"><stop offset="0" stop-color="#D9731A" stop-opacity=".22"/><stop offset="1" stop-color="#D9731A" stop-opacity="0"/></radialGradient></defs>
<circle cx="32" cy="32" r="27" fill="url(#v52halo)"/><circle cx="32" cy="32" r="25" fill="none" stroke="#fff" stroke-opacity=".12" stroke-dasharray="1 3"/>
<path d="M32 9.5 49.5 16v14.5c0 11.5-7.6 19.6-17.5 23.8C22.1 50.1 14.5 42 14.5 30.5V16Z" fill="#1C3958"/>
<g clip-path="url(#v52clip)"><rect class="v52-fill" x="14" y="9" width="36" height="46" fill="url(#v52grad)"/></g>
<path d="M32 9.5 49.5 16v14.5c0 11.5-7.6 19.6-17.5 23.8C22.1 50.1 14.5 42 14.5 30.5V16Z" fill="none" stroke="#fff" stroke-width="2.6" stroke-linejoin="round"/>
<g fill="#fff"><circle cx="27.5" cy="26.5" r="4"/><rect x="20.5" y="32.5" width="14" height="11" rx="5.5"/><circle cx="39" cy="31" r="3.1"/><rect x="34" y="36" width="10" height="7.5" rx="3.8"/></g></svg>
<span class="v52-txt"><span class="v52-pct" aria-hidden="true">0 %</span><span class="v52-lab">Ma préparation</span><span class="v52-msg">Tout commence par un premier geste.</span></span></a><!--/v52-shield-->'''

JS = '''<script id="v52-js">/* v52 : bouclier vivant + icônes SVG des rubriques (_outils/accueil_v52.py) */
(function(){
 var R=document.getElementById('v31-stock'),S=document.querySelector('.v52-shield');
 function icons(){if(!R)return;[].forEach.call(R.querySelectorAll('details[data-g] .v31-di'),function(sp){if(sp.querySelector('svg'))return;var g=sp.closest('details').getAttribute('data-g');if(!document.getElementById('tpi-'+g))return;sp.innerHTML='<svg class="tpi" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><use href="#tpi-'+g+'"/></svg>';});}
 function shield(){if(!R||!S)return;var d=+(R.querySelector('[data-v31="done"]')||{}).textContent||0,t=+(R.querySelector('[data-v31="tot"]')||{}).textContent||0,p=t?Math.max(0,Math.min(100,Math.round(d*100/t))):0;
  S.style.setProperty('--p',p);S.setAttribute('aria-valuenow',p);S.setAttribute('aria-valuetext',p+' % de la liste réunie');S.querySelector('.v52-pct').textContent=p+' %';
  S.querySelector('.v52-msg').textContent=p>=100?'Votre liste est complète.':p===0?'Tout commence par un premier geste.':p>=75?'Votre préparation avance bien.':'Chaque geste compte.';}
 function all(){icons();shield();}
 all();
 if(R&&window.MutationObserver){var g=R.querySelector('[data-v31="groups"]'),s=R.querySelector('.v31-sum');
  if(g)new MutationObserver(icons).observe(g,{childList:true});
  if(s)new MutationObserver(shield).observe(s,{childList:true,subtree:true,characterData:true});}
})();
</script>'''

CSS = '''<style id="v52-css">
/* v52 : refonte visuelle de l'accueil (_outils/accueil_v52.py) */
.tpi{width:22px;height:22px;fill:none;stroke:currentColor;stroke-width:1.75;stroke-linecap:round;stroke-linejoin:round;display:block}
/* 1. bandeau + bouclier vivant */
#screen-home .lp-hero.v42-hero{background:radial-gradient(ellipse at 84% 45%,rgba(217,115,26,.16),transparent 52%),linear-gradient(120deg,#0F2440,#172F4E)}
.v52-shield{--p:0;display:grid;grid-template-columns:64px 1fr;align-items:center;gap:14px;margin:18px 0 0;padding:12px 14px;border-radius:16px;background:rgba(255,255,255,.06);color:#fff;text-decoration:none}
.v52-shield:hover{background:rgba(255,255,255,.1)}
.v52-shield:focus-visible{outline:3px solid #fff;outline-offset:4px}
.v52-art{width:64px;height:auto;display:block;overflow:visible}
@media (max-width:819px){#screen-home .lp-hero.v42-hero{flex-direction:column;align-items:stretch;flex-wrap:nowrap}#screen-home .v42-hero .lp-hero-in{max-width:none;width:auto}}
.v52-fill{transform-box:fill-box;transform-origin:50% 100%;transform:scaleY(calc(var(--p) / 100));transition:transform .6s cubic-bezier(.22,1,.36,1)}
.v52-txt{display:flex;flex-direction:column;gap:2px;min-width:0}
.v52-pct{font-size:1.6rem;font-weight:800;line-height:1.1;letter-spacing:-.02em;font-variant-numeric:tabular-nums}
.v52-lab{color:#F4B37A;font-weight:700;font-size:.95rem}
.v52-msg{color:#D6DEE8;font-size:.9rem;line-height:1.4}
@media (min-width:820px){
 #screen-home .lp-hero.v42-hero{display:grid;grid-template-columns:minmax(0,1fr) 230px;align-items:center;column-gap:36px}
 #screen-home .v42-hero .lp-hero-in{margin:0;max-width:none}
 #screen-home .v42-hero h1{font-size:clamp(2rem,1rem + 2.6vw,3rem)}
 .v52-shield{grid-template-columns:1fr;justify-items:center;text-align:center;margin:0;padding:18px 12px;background:none}
 .v52-shield:hover{background:rgba(255,255,255,.05)}
 .v52-art{width:190px}
 .v52-txt{align-items:center}
 .v52-pct{font-size:2.2rem}
}
/* 2. menu de l'appli allégé */
#screen-home .v31-menu a{border-color:transparent;background:transparent;box-shadow:none;color:var(--text,#1F2D3D);border-radius:10px}
#screen-home .v31-menu a:hover{background:var(--teal-soft,#EDF3F9)}
/* 3. bouton orange : texte bleu nuit (contraste ≈ 5:1) */
#screen-home .v42-hero .lp-btn1{color:#0F2440;box-shadow:0 6px 18px rgba(0,0,0,.14);transition:background-color .16s,transform .16s}
#screen-home .v42-hero .lp-btn1:hover{background:#E78A37}
#screen-home .v42-hero .lp-btn:focus-visible{outline:3px solid #fff;outline-offset:4px}
/* 4. calculateur */
#screen-home .v22-v{font-size:2rem}
#screen-home .v22-b{width:48px;height:48px;min-height:48px;border-radius:12px}
#screen-home .v22-b[data-d="1"]:not(:disabled){background:var(--teal,#173F70);border-color:var(--teal,#173F70);color:var(--bg-raised,#fff)}
/* 5. conseil alimentaire bienveillant */
#screen-home .v31-warn{background:rgba(75,132,101,.12);color:#1F5A3E;border-left-color:#4B8465;font-weight:600}
:root[data-theme="dark"] #screen-home .v31-warn,:root[data-theme="red"] #screen-home .v31-warn{color:#A8D8BC}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]) #screen-home .v31-warn{color:#A8D8BC}}
/* 6. icônes des rubriques */
#screen-home .v31-di{display:inline-grid;place-items:center;flex:0 0 36px;width:36px;height:36px;border-radius:10px;background:var(--teal-soft,#EDF3F9);color:var(--teal,#173F70);font-size:18px}
#screen-home .v31-d[open]>summary{box-shadow:inset 3px 0 0 #D9731A}
/* 7. Pourquoi 72 heures (explications) / Par où commencer (actions) */
#screen-home .v42-cards li{align-content:start;border:0;border-top:2px solid var(--line,#D6DEE8);border-radius:0;background:transparent;padding:18px 6px 4px}
#screen-home .v42-em{display:inline-grid;place-items:center;width:44px;height:44px;border-radius:12px;background:var(--teal-soft,#EDF3F9);color:var(--teal,#173F70);margin-bottom:6px}
#screen-home .v42-em .tpi{width:24px;height:24px}
#screen-home .v30-paths a{background:var(--bg-raised,#fff);border:1px solid var(--line,#DCE4EC);color:var(--text,#1E2A38);border-radius:20px;padding:22px;box-shadow:0 8px 24px rgba(15,36,64,.05);transition:transform .18s,box-shadow .18s}
#screen-home .v30-paths li:first-child a{background:#0F2440;border-color:#0F2440;color:#fff}
#screen-home .v30-paths li:first-child a *{color:#fff}
#screen-home .v30-paths li:first-child .v30-go{color:#F4B37A}
@media (hover:hover){#screen-home .v30-paths a:hover{transform:translateY(-3px);box-shadow:0 14px 32px rgba(15,36,64,.10)}}
/* 8. liens en répertoire éditorial */
#screen-home .v30-links{column-gap:28px!important;row-gap:0!important}
#screen-home .v30-links li{position:relative;background:transparent;border:0;border-bottom:1px solid var(--line,#CBD5E1);border-radius:0;padding:0 28px 0 2px;min-height:56px}
#screen-home .v30-links li::after{content:"";position:absolute;right:8px;top:50%;width:8px;height:8px;margin-top:-5px;border-top:2px solid currentColor;border-right:2px solid currentColor;transform:rotate(45deg);opacity:.45;pointer-events:none}
#screen-home .v30-links a{color:var(--teal,#173F70);font-size:1.0625rem}
#screen-home .v30-links a:hover{color:#A64C0A;text-decoration:underline;text-underline-offset:4px}
:root[data-theme="dark"] #screen-home .v30-links a:hover{color:#F0A055}
:root[data-theme="dark"] #screen-home :is(.v30-go,.v30-more a,.v42-src a),:root[data-theme="red"] #screen-home :is(.v30-go,.v30-more a,.v42-src a){color:var(--teal,#8DB8F0)}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]) #screen-home :is(.v30-go,.v30-more a,.v42-src a){color:var(--teal,#8DB8F0)}}
@media (prefers-reduced-motion:reduce){.v52-fill,#screen-home .v30-paths a,#screen-home .v42-hero .lp-btn1{transition:none}#screen-home .v30-paths a:hover{transform:none}}
</style>'''

def main():
    p = os.path.join(SITE, "index.html"); s = open(p, encoding="utf-8").read(); o = s
    # nettoyage (idempotence)
    s = re.sub(r'<!--v52-sprite-->.*?<!--/v52-sprite-->', "", s, flags=re.S)
    s = re.sub(r'<!--v52-shield-->.*?<!--/v52-shield-->', "", s, flags=re.S)
    s = re.sub(r'\n?<style id="v52-css">.*?</style>', "", s, flags=re.S)
    s = re.sub(r'\n?<script id="v52-js">.*?</script>', "", s, flags=re.S)
    # sprite juste après <body>
    s = re.sub(r'(<body[^>]*>)', r'\1' + SPRITE.replace('\\', r'\\'), s, count=1)
    # bouclier : après le bloc texte du bandeau
    i = s.find('<div class="lp-hero v42-hero">'); assert i > 0
    j = s.find('<p class="v30-mention">', i); k = s.find('</div>', j)  # fin de .lp-hero-in
    s = s[:k + 6] + SHIELD + s[k + 6:]
    # icônes statiques : rubriques (HTML initial) et cartes « Pourquoi 72 heures »
    for g, em in [("feculents","🌾"),("proteines","🫘"),("vege","🌱"),("viandes","🥩"),("poissons","🐟"),("legumes","🥕"),("graisses","🫒"),("sucres","🍫"),("boissons","☕"),("healthBlock","🩹"),("gearBlock","🔦")]:
        s = s.replace(f'data-g="{g}"><summary><span class="v31-di" aria-hidden="true">{em}</span>', f'data-g="{g}"><summary><span class="v31-di" aria-hidden="true">{use(g)}</span>')
    for k2, em in [("secours","🚒"),("eau","💧"),("boussole","🧭")]:
        s = s.replace(f'<span class="v42-em" aria-hidden="true">{em}</span>', f'<span class="v42-em" aria-hidden="true">{use(k2)}</span>')
    # JS après le script v31, CSS en fin de <head>
    m = s.find('<script id="v31-js">'); e = s.find('</script>', m) + 9
    s = s[:e] + JS + s[e:]
    s = s.replace("</head>", CSS + "\n</head>", 1)
    if s != o: open(p, "w", encoding="utf-8").write(s)
    print("accueil_v52 :", "modifié" if s != o else "inchangé")
if __name__ == "__main__": main()
