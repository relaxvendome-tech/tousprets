/* Contrôle de la recherche du site : chaque formulation courante (alias_recherche*.json et
   recherche_attendus.json) doit faire apparaître le bon guide dans les 7 résultats montrés.
   Usage : node _outils/test_recherche.mjs [--detail] */
import fs from 'fs';
const R=new URL('..',import.meta.url).pathname, lis=f=>fs.readFileSync(R+f,'utf8');
const src=lis('search.js'), ix=JSON.parse(lis('search-index.json'));
const fen={}; new Function('window','document','location',src)(fen,{querySelector:()=>null},{search:''});
const cherche=q=>fen.TPSearch.cherche(ix,q).slice(0,7).map(p=>p.u.replace('.html',''));
let n=0,premier=0,trois=0,rate=[];
const essai=(q,ok)=>{q=q.trim();if(!q)return;n++;const r=cherche(q);const i=r.findIndex(s=>ok.includes(s));if(i===0)premier++;if(i>=0&&i<3)trois++;if(i<0)rate.push([q,ok[0],r.slice(0,2).join(', ')||'RIEN'])};
const urls=new Set(ix.map(p=>p.u.replace('.html','')));
for(const f of ['_outils/alias_recherche.json','_outils/alias_recherche2.json']) for(const [s,v] of Object.entries(JSON.parse(lis(f)))){ if(!urls.has(s))continue; for(const q of (Array.isArray(v)?v:String(v).split(/[;,]/))) essai(q,[s]) }
let att=0; if(fs.existsSync(R+'_outils/recherche_attendus.json')) for(const [q,ok] of Object.entries(JSON.parse(lis('_outils/recherche_attendus.json')))){ const a=rate.length; essai(q,ok); if(rate.length>a) att++; }
let ph=0,phk=[]; for(const [s,x] of Object.entries(JSON.parse(lis('_outils/recherche_phares.json')))) for(const q of x.split(',')){ph++; const r=cherche(q)[0]; if(r!==s) phk.push([q.trim(),s,r])}
console.log(`${ph} recherches d'un ou deux mots : ${ph-phk.length} donnent le guide principal en premier`); phk.forEach(r=>console.log(' ! '+r[0]+' → '+r[1]+' | obtenu : '+r[2]));
console.log(`${n} recherches : bon guide en 1re place ${premier}, dans les 3 premiers ${trois}, absent des 7 résultats ${rate.length} ; attendus manqués ${att}`);
if(process.argv.includes('--detail')) rate.forEach(r=>console.log(' -',r[0],'→',r[1],'| obtenu :',r[2]));
process.exit(att||phk.length?1:0);
