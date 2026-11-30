# -*- coding: utf-8 -*-
"""landing_v23 : finition « professionnelle et apaisante » de l'accueil (prompt soumis à Gemini, DeepSeek, Perplexity,
Mistral + 10 agents d'audit ; seules les corrections convergentes et vérifiées sont appliquées). Idempotent.
1. Haut de page allégé : les deux phrases fusionnées en une, lien quiz retiré (il reste dans le pied de page).
2. Contraste : surtitres ocre (3,27:1) passés en ocre foncé #9A4F0D (6:1 sur blanc, 5:1 sur bleu pâle).
3. Hiérarchie : titres de section plus marqués, sous-titres internes plus discrets.
4. Cartes unifiées : rayon 16 px, bordure fine, ombre légère, remplissage homogène.
5. Lecture : paragraphes d'introduction limités à 62 caractères, interligne 1,6.
6. Mobile : cartes « confiance » sur une colonne (2 colonnes trop étroites).
Lancé par redesign.py après landing_v22.py, avant app_v19.py.
Usage : python3 landing_v23.py /chemin/du/site"""
import os, re, sys

ROOT = sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith('--') else os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
F = os.path.join(ROOT, 'index.html')
VALUE = '<p class="lp-value">Préparez votre foyer d’après le guide « Tous responsables », apprenez les bons réflexes et avancez à votre rythme.</p>'

CSS = """<style id="v23-css">
.v22-kick,.lp-eyebrow,.v14-door .k{color:#9A4F0D!important;font-size:.8125rem;letter-spacing:.08em}
.lp-h,.v22-calc h2{font-size:clamp(1.5rem,1.2rem + 1.4vw,2.05rem);line-height:1.18;letter-spacing:-.015em;font-weight:800}
.v15-h3{font-size:1.08rem;font-weight:700;margin-top:1.6em}
.lp-intro,.v22-sub,.lp-value{max-width:62ch;line-height:1.6}
.v14-door,.v15-grid>div,.lp-row,.v22-st,.v22-res li,.lp-trust-list a,.lp-help-list a,.lp-plain{border-radius:16px;border:1px solid var(--line);box-shadow:0 1px 2px rgba(20,35,58,.06)}
.v14-door,.v15-grid>div{padding:18px 20px}
.lp-card{border-radius:16px;box-shadow:0 1px 2px rgba(20,35,58,.06)}
.v22-calc{border-radius:20px}
@media (max-width:639px){.lp-trust6{grid-template-columns:minmax(0,1fr)!important}.lp-trust6 small{font-size:.92rem}}
</style>"""


def main():
    s = open(F, encoding='utf-8').read()
    o = s
    s = re.sub(r'<p class="lp-value">.*?</p>', VALUE, s, count=1, flags=re.S)
    s = re.sub(r'\s*<p class="lp-sub">.*?</p>', '', s, count=1, flags=re.S)
    s = re.sub(r'\s*<ul class="lp-alt" role="list">.*?</ul>', '', s, count=1, flags=re.S)
    if CSS not in s:
        s = re.sub(r'<style id="v23-css">.*?</style>\n?', '', s, flags=re.S)
        s = s.replace('</head>', CSS + '\n</head>', 1)
    if s != o:
        open(F, 'w', encoding='utf-8').write(s)
    print('landing_v23 :', 'appliqué' if s != o else 'rien à faire')


if __name__ == '__main__':
    main()
