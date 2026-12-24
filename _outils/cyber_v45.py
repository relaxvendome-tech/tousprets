#!/usr/bin/env python3
"""cyber_v45.py — guide cyber : section « Mettre sa protection en pilote automatique » + où signaler en France.
Inspiré d'une campagne étrangère de cyberdéfense (« défendre à la vitesse machine »), adapté aux foyers français ;
aucune source étrangère citée sur la page. Idempotent."""
import os, sys, re
SITE = sys.argv[1] if len(sys.argv) > 1 else "."
SEC = '''<!--v45--><section id="automatique" aria-labelledby="automatique-t"><h2 id="automatique-t">Mettre sa protection en pilote automatique</h2>
<p>Les escrocs utilisent désormais des outils automatiques et l'intelligence artificielle pour attaquer des milliers de personnes à la fois, en quelques minutes. La meilleure réponse pour un foyer : des protections qui fonctionnent toutes seules, sans attendre que vous y pensiez.</p>
<div class="cards"><div class="card"><h3><span class="ic" aria-hidden="true">⚙️</span>À activer une fois pour toutes</h3><ul>
<li><strong>Mises à jour automatiques</strong> sur le téléphone, l'ordinateur, la tablette, les applications et la box internet.</li>
<li><strong>Sauvegarde automatique</strong> des photos et documents, plus une copie sur un disque débranché après usage.</li>
<li><strong>Double authentification</strong> (ou clé d'accès) sur la messagerie, la banque, les impôts et les réseaux sociaux : la messagerie d'abord, car elle permet de récupérer tous les autres comptes.</li>
<li><strong>Gestionnaire de mots de passe</strong> : un mot de passe unique et long pour chaque site, sans effort de mémoire.</li>
<li><strong>Alertes de la banque</strong> par notification à chaque paiement, pour repérer une fraude en quelques minutes.</li>
</ul></div>
<div class="card"><h3><span class="ic" aria-hidden="true">🤖</span>Les arnaques dopées à l'IA</h3><ul>
<li>Un message, un appel ou même une voix familière qui demande de l'argent en urgence : raccrochez et rappelez la personne sur son numéro habituel.</li>
<li>Convenez d'un mot de passe familial à demander en cas d'appel suspect d'un proche.</li>
<li>Votre banque, la police ou un service public ne vous demandent jamais un code reçu par SMS ni de virer votre argent « pour le protéger ».</li>
</ul></div>
<div class="card"><h3><span class="ic" aria-hidden="true">📣</span>Signaler en France</h3><ul>
<li><strong>17Cyber</strong> (cybermalveillance.gouv.fr) : diagnostic et aide en cas de piratage ou d'arnaque.</li>
<li><strong>Perceval</strong> (service-public.fr) : signaler un paiement frauduleux fait sur internet, si vous avez toujours la carte.</li>
<li><strong>33700</strong> : transférer gratuitement un SMS frauduleux, ou signaler un appel en envoyant « spam vocal » suivi du numéro.</li>
<li><strong>Pharos</strong> (internet-signalement.gouv.fr) : signaler un contenu illicite en ligne.</li>
<li>Faites opposition à votre carte et prévenez votre banque immédiatement si vos données bancaires sont en jeu.</li>
</ul></div></div></section><!--/v45-->'''
p = os.path.join(SITE, "cyberattaque-que-faire.html"); s = open(p, encoding="utf-8").read(); o = s
s = re.sub(r'<!--v45-->.*?<!--/v45-->', '', s, flags=re.S)
i = s.find('id="prevenir"'); k = s.find('</section>', i) + 10
if i > 0: s = s[:k] + SEC + s[k:]
if '<a href="#automatique">' not in s:
    s = s.replace('<a href="#prevenir">Se protéger au quotidien</a></li>', '<a href="#prevenir">Se protéger au quotidien</a></li><li><a href="#automatique">Protection en pilote automatique</a></li>', 1)
if s != o: open(p, "w", encoding="utf-8").write(s)
print("cyber_v45 :", "modifié" if s != o else "inchangé", s.count('id="automatique"'))
