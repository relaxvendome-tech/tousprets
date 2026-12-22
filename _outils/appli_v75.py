# -*- coding: utf-8 -*-
"""appli_v75 : correctifs de l'appli (app-v19.json).
1. coches du scénario cyber recalées (7 phases insérées en tête le 21/12/2026) ;
2. sauvegarde : fiche santé, péremptions, foyer, kit et aliments inclus et validés ;
3. phase d'interdits affichée sans cases et exclue du score ;
4. script de mesure v30 en double neutralisé.
Règle à garder : toujours AJOUTER une phase ou une ligne à la fin, jamais en tête (les coches suivent la position).
Usage : python3 appli_v75.py /chemin/du/site   (sans effet s'il est déjà appliqué)"""
import hashlib, json, os, re, sys
ROOT = sys.argv[1]
P = lambda n: os.path.join(ROOT, n)
raw = open(P('app-v19.json'), encoding='utf-8').read()
if 'appli_v75' in raw: sys.exit('déjà appliqué')
j = json.loads(raw)
def sub(i, a, b):
    t = j['js'][i]['t']
    assert t.count(a) == 1, (i, t.count(a), a[:70])
    j['js'][i]['t'] = t.replace(a, b)
APP = next(i for i, x in enumerate(j['js']) if 'const SCENARIOS' in x['t'])
V14 = next(i for i, x in enumerate(j['js']) if 'function honestScore' in x['t'])

# 1. migration, avant tout affichage
sub(APP, "function scenarioProgress(key){", r"""/* appli_v75 : l'ancienne phase n du scénario cyber est devenue la phase n+7 */
function cyberV2(o){
  if(o._v===2) return o;
  const old=[5,6,6,6,4,4], out={_v:2};
  Object.keys(o).forEach(k=>{
    const m=/^(\d{1,2})_(\d{1,2})$/.exec(k); if(!m || !o[k]) return;
    const p=+m[1], i=+m[2];
    out[p<6 && i<old[p] ? (p+7)+'_'+i : k]=o[k];
  });
  return out;
}
(function(){ const c=load('checklist_cyber', {}); if(c._v!==2) save('checklist_cyber', cyberV2(c)); })();

function scenarioProgress(key){""")

# 2. sauvegarde
sub(APP, "'stock_days_v1','tp_diet_v1'\n];", r"""'stock_days_v1','tp_diet_v1',
  'tp_ice_v1','tp_peremptions_v1','tp_foyer_v1','tp_kit72_v1','tp_aliments_v1','tp_needs_v1'
];
const isObj = v => !!v && typeof v==='object' && !Array.isArray(v);
const isStr = (v,n) => typeof v==='string' && v.length<=n;
const everyKey = (v,fn) => isObj(v) && Object.keys(v).length<=2000 && Object.keys(v).every(k=>/^[A-Za-z0-9_-]{1,80}$/.test(k) && !(k in Object.prototype) && fn(v[k],k));
const BACKUP_RULES = {
  tp_ice_v1: v => everyKey(v, x=>isStr(x,2000)),
  tp_peremptions_v1: v => Array.isArray(v) && v.length<=2000 && v.every(x=>isObj(x) && isStr(x.n,200) && /^\d{4}-\d\d-\d\d$/.test(x.d) && !isNaN(Date.parse(x.d))),
  tp_foyer_v1: v => everyKey(v, (x,k)=>['a','e','b','p'].includes(k) && Number.isInteger(x) && x>=0 && x<=100),
  tp_kit72_v1: v => everyKey(v, x=>x===1 || x===true),
  tp_aliments_v1: v => everyKey(v, x=>isObj(x) && isStr(x.n,300) && (x.k==null || isStr(x.k,100)) && (x.d==null || isStr(x.d,1000))),
  tp_needs_v1: v => everyKey(v, x=>typeof x==='boolean' || x===0 || x===1)
};
const BACKUP_WARN = 'Ce fichier contient vos données en clair, y compris votre fiche santé et vos contacts si vous les avez remplis. Gardez-le dans un endroit sûr et ne le partagez pas.';""")
sub(APP, "document.getElementById('exportData').addEventListener('click', ()=>{\n", "document.getElementById('exportData').addEventListener('click', ()=>{\n  if(!confirm(BACKUP_WARN + '\\n\\nCréer la sauvegarde ?')) return;\n")
sub(APP, "    if(k==='ex_dernier_bilan'){", "    if(BACKUP_RULES[k] && !BACKUP_RULES[k](val)){ alert('Sauvegarde invalide (clé '+k+').'); return; }\n    if(k==='ex_dernier_bilan'){")

# 3. interdits sans cases
sub(APP, "{title:'Les gestes qui tuent : à ne jamais faire', danger:true,", "{title:'Les gestes qui tuent : à ne jamais faire', danger:true, noCheck:true,")
t = j['js'][APP]['t']
last = ",'Maux de tête, nausées, vertiges chez plusieurs personnes : sortir et appeler les secours depuis l\\'extérieur']"
assert t.count(last) == 1
t = t.replace(last, ']')
end = "'Envoyer un seul SMS court aux proches et passer le téléphone en économie d\\'énergie']"
assert t.count(end) == 1
t = t.replace(end, end[:-1] + ",'Connaître les signes d\\'intoxication au monoxyde de carbone : maux de tête, nausées, vertiges chez plusieurs personnes. Sortir et appeler les secours depuis l\\'extérieur']")
j['js'][APP]['t'] = t
sub(APP, "SCENARIOS[key].phases.forEach((phase, pIdx)=>{\n    phase.items", "SCENARIOS[key].phases.forEach((phase, pIdx)=>{\n    if(phase.noCheck) return;\n    phase.items")
sub(APP, "SCENARIOS[key].phases.forEach((phase,pIdx)=>{\n      phase.items", "SCENARIOS[key].phases.forEach((phase,pIdx)=>{\n      if(phase.noCheck) return;\n      phase.items")
sub(APP, "    phase.items.forEach((item, iIdx)=>{\n      const id = pIdx+'_'+iIdx;", "    if(phase.noCheck){\n      ul.className = 'interdits'; ul.style.cssText = 'list-style:none;margin:0;padding:4px 14px 10px';\n      phase.items.forEach(item=>{ const li=document.createElement('li'); li.style.cssText='padding:8px 0 8px 30px;position:relative;line-height:1.45'; li.innerHTML='<span aria-hidden=\"true\" style=\"position:absolute;left:0\">⛔</span>'+item; ul.appendChild(li); });\n    } else phase.items.forEach((item, iIdx)=>{\n      const id = pIdx+'_'+iIdx;")
t = j['js'][V14]['t']; n = t.count(".phases.forEach(function(ph,p){ph.items.forEach(function(_,i){t++")
assert n == 2, n
j['js'][V14]['t'] = t.replace(".phases.forEach(function(ph,p){ph.items.forEach(function(_,i){t++", ".phases.forEach(function(ph,p){if(ph.noCheck)return;ph.items.forEach(function(_,i){t++")

# 4. doublons du script v30 (la version active reste dans index.html ; les emplacements sont conservés)
for x in j['js']:
    if x['t'].lstrip().startswith('/* v30 : aperçu'): x['t'] = '/* v30 : doublon retiré (appli_v75) */'

payload = json.dumps(j, ensure_ascii=False, separators=(',', ':'))
h = hashlib.md5(payload.encode()).hexdigest()[:10]
s = open(P('index.html'), encoding='utf-8').read()
s, n = re.subn(r'app-v19\.json\?v=[0-9a-f]{10}', 'app-v19.json?v=' + h, s); assert n == 1, n
w = open(P('sw.js'), encoding='utf-8').read()
w, n = re.subn(r"(CACHE_VERSION = 'tous-prets-v)(\d+)", lambda m: m.group(1) + str(int(m.group(2)) + 1), w); assert n == 1
for f, c in (('app-v19.json', payload), ('index.html', s), ('sw.js', w)): open(P(f), 'w', encoding='utf-8', newline='').write(c)
print('ok', h)
