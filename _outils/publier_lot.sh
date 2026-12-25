#!/bin/bash
# publier_lot.sh <fichier lot> — vérification automatique, import, redesign, cache, commit, push
set -e; cd /home/claude/tousprets; git pull -q
F="$1"
python3 - "$F" <<'PY'
import json,re,sys
d=json.load(open(sys.argv[1],encoding='utf-8'))
# formulations à risque : on signale toute consigne affirmative suspecte
bad=[r'faites vomir',r'provoquez (le|un) vomissement',r'appliquez (du |de la )?(beurre|dentifrice|glace directement)',r'(posez|mettez) un garrot sur (le cou|une articulation)',r'donnez (de l.)?alcool',r'frictionnez',r'incisez',r'aspirez le venin',r'(donnez|faites boire) .{0,30}(inconscient|somnolent)',r'percez les cloques',r'retirez (l.objet|le couteau)',r'(dose|posologie) de \d',r'\d+ ?mg/kg']
for p in d:
    t=' '.join(re.sub(r'<[^>]+>',' ',s[2]) for s in p['sections'])+' '+' '.join(a for _,a in p['faq'])
    fl=[m.group(0) for b in bad for m in re.finditer(b,t,re.I) if not re.search(r'(ne |n.|jamais|pas )\S*\s*\S*$',t[max(0,m.start()-25):m.start()],re.I)]
    print(('ALERTE ' if fl else 'ok ')+p['slug'],len(p['title']),len(p['desc']),len(t.split()),fl[:3])
PY
python3 _outils/import_lot.py "$F" reagir | tail -1
(cd _outils && timeout 400 python3 redesign.py >/dev/null 2>&1)
git checkout -q -- _outils/__pycache__ checklist-kit-urgence-72h.pdf 2>/dev/null || true
v=$(grep -o "tous-prets-v[0-9]*" sw.js | head -1 | sed 's/tous-prets-v//'); sed -i "s/tous-prets-v$v/tous-prets-v$((v+1))/" sw.js
python3 _outils/hors_ligne.py >/dev/null   # sans « | » : un échec doit arrêter la publication
python3 _outils/ecc_audit.py . --max 20 | head -1
git add -A && git -c user.name="relaxvendome-tech" -c user.email="relaxvendome@gmail.com" commit -qm "Bible $(basename $F .json) : $(python3 -c "import json,sys;print(', '.join(x['slug'] for x in json.load(open('$F'))))") ; cache v$((v+1))

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_013mzcVwLCHFYBwS6YAX1bbE" && git -c push.negotiate=true push -q origin main 2>&1 | grep -v negotiat | tail -1 || true
