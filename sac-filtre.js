/* Tous prêts : repère « à emporter » et filtre sac d'évacuation sur la liste de l'accueil */
(function(){
var SAC=['Piles','Lampes torches','Radio à piles','Argent liquide','Couverture de survie','Batterie externe','Chargeur de téléphone','Outils de base','Double des clés','Photocopies des documents','Sifflet','Pastilles de purification','Trousse de premiers secours','Médicaments essentiels','Paire de lunettes','Masques chirurgicaux','Paracétamol','Lingettes'];
function isSac(t){for(var i=0;i<SAC.length;i++){if(t.indexOf(SAC[i])===0)return true}return false}
function tag(){document.querySelectorAll('[data-g="gearBlock"] .name,[data-g="healthBlock"] .name').forEach(function(n){
 if(n.dataset.sac)return;var s=isSac(n.textContent.trim());n.dataset.sac=s?'1':'0';
 var row=n.closest('.inv-item');if(row)row.classList.add(s?'sac-oui':'sac-non');
 if(s){var b=document.createElement('span');b.className='sac-badge';b.textContent='À emporter';n.appendChild(b)}});}
function ui(){var g=document.querySelector('[data-g="gearBlock"]');if(!g||document.getElementById('sac-only'))return;
 var p=document.createElement('p');p.className='sac-ctrl';
 p.innerHTML='<label><input type="checkbox" id="sac-only"> Ne montrer que le <strong>sac d’évacuation</strong> (ce qu’on emporte si l’on doit partir)</label><br><small>Le reste (réchaud, toilettes sèches, Javel…) sert à tenir chez soi.</small>';
 g.parentNode.insertBefore(p,document.querySelector('[data-g="healthBlock"]')||g);
 document.getElementById('sac-only').addEventListener('change',function(){document.body.classList.toggle('sac-mode',this.checked);
  if(this.checked){document.querySelectorAll('[data-g="gearBlock"],[data-g="healthBlock"]').forEach(function(d){d.open=true})}});}
var st=document.createElement('style');st.textContent='.sac-badge{display:inline-block;margin-left:.4rem;padding:0 .45rem;border-radius:9px;background:#E6F2EF;color:#0B5A4C;font-size:.8rem;font-weight:700;vertical-align:middle}.sac-ctrl{margin:.8rem 0;line-height:1.5}.sac-ctrl input{width:22px;height:22px;vertical-align:middle;margin-right:.4rem}body.sac-mode .sac-non{display:none}body.sac-mode details.v31-d:not([data-g="gearBlock"]):not([data-g="healthBlock"]){display:none}';
document.head.appendChild(st);
function run(){tag();ui()}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',run);else run();
new MutationObserver(function(){tag()}).observe(document.body,{childList:true,subtree:true});
})();
