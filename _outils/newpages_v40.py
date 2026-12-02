# -*- coding: utf-8 -*-
"""newpages_v40 : guide « Radioamateurs et ADRASEC : communiquer pendant un black-out » (2 décembre 2026).
Rubrique S'équiper intelligemment › Communication. Faits relus par Gemini et DeepSeek
(tp_2026-12-02_radioamateurs_*.json) et vérifiés sur fnrasec.org, anfr.fr et les listes préfectorales
des associations agréées de sécurité civile. Neutre : aucune marque, aucune source américaine, pas de liste figée.
Usage : python3 newpages_v40.py /chemin/du/site [--force] [--liens]"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import newpages_v20 as base

base.DATE, base.DATE_FR = "2026-12-02", "2 décembre 2026"
base.PAGES.clear()
S = "radioamateurs-adrasec-black-out"
P = dict(
 slug=S, emoji="📻",
 title="Radioamateurs et ADRASEC : communiquer en cas de black-out",
 desc="Quand téléphone et internet tombent, les radioamateurs des ADRASEC assurent des liaisons pour le préfet. Leur rôle, comment les rejoindre, CB et PMR446.",
 h1="Radioamateurs et ADRASEC : qui communique quand tous les réseaux tombent ?",
 lead="Lors d’un black-out, d’une tempête majeure ou d’une cyberattaque, le téléphone et internet peuvent cesser de fonctionner en quelques heures. Les radioamateurs, eux, disposent de leur propre matériel, de leur propre énergie et de liaisons radio qui ne dépendent d’aucun opérateur. En France, ceux des ADRASEC sont organisés pour se mettre au service du préfet.",
 source="Fédération nationale des radioamateurs au service de la sécurité civile (fnrasec.org), Agence nationale des fréquences (ANFR), listes préfectorales des associations agréées de sécurité civile, dispositif ORSEC",
 nav_label="Radioamateurs et ADRASEC",
 sections=[
  ("pourquoi", "Pourquoi les réseaux tombent pendant un black-out", """
<ul class="check">
<li>Les antennes-relais de téléphonie mobile ont des batteries de secours, mais leur autonomie est limitée, <strong>souvent de l’ordre de quelques heures</strong>, et aucune règle n’impose une durée minimale. Au-delà, le réseau mobile et l’internet mobile s’éteignent zone par zone.</li>
<li>La box internet s’arrête dès la coupure de courant, et avec elle le téléphone fixe, aujourd’hui presque toujours relié à la box.</li>
<li>Les réseaux restants sont vite saturés : chacun cherche à joindre ses proches en même temps.</li>
<li>La radio, elle, continue : <a href="radio-a-piles-kit-urgence.html">une radio à piles</a> permet de <strong>recevoir</strong> les consignes officielles. Mais pour <strong>émettre</strong> et relier des postes entre eux sans réseau, il faut des émetteurs radio et leur propre énergie : c’est ce qu’apportent les radioamateurs.</li>
</ul>"""),
  ("role", "Le rôle des radioamateurs en situation de crise", """
<ul class="check">
<li><strong>Autonomie énergétique</strong> : batteries, groupes électrogènes, panneaux solaires.</li>
<li><strong>Indépendance des réseaux</strong> : liaisons directes de poste à poste, ou par des relais radio, en VHF et UHF pour les distances locales et régionales, et en HF (ondes courtes) pour relier des régions entières, voire d’autres pays, selon la propagation.</li>
<li><strong>Savoir-faire</strong> : des opérateurs qui montent une station et une antenne rapidement, et s’entraînent régulièrement.</li>
<li><strong>En lien avec les autorités</strong> : en France, ce sont les radioamateurs des ADRASEC qui interviennent dans le cadre officiel, à la demande du préfet.</li>
</ul>"""),
  ("adrasec", "FNRASEC et ADRASEC : le cadre officiel", """
<ul class="check">
<li>La <strong>FNRASEC</strong> (Fédération nationale des radioamateurs au service de la sécurité civile) est une <strong>association agréée de sécurité civile</strong> par le ministère de l’Intérieur, pour les missions de transmissions et de réseaux de communication.</li>
<li>Elle est organisée en <strong>8 zones</strong>, calquées sur les zones de défense, et fédère les <strong>ADRASEC</strong> (Associations départementales des radioamateurs au service de la sécurité civile) : en principe une par département.</li>
<li>Les ADRASEC interviennent <strong>uniquement à la demande de la préfecture</strong>, dans le cadre du dispositif ORSEC : elles renforcent ou remplacent les liaisons des secours publics et des autorités quand les réseaux habituels sont saturés ou hors service.</li>
<li>Elles participent au <strong>SATER</strong>, le dispositif de recherche des aéronefs en détresse : des équipes au sol localisent la balise de détresse d’un avion par radiogoniométrie.</li>
<li>Elles s’entraînent lors d’<strong>exercices</strong> avec les préfectures, et plusieurs se préparent explicitement à un scénario de black-out.</li>
</ul>"""),
  ("difference", "ADRASEC ou radio-club : quelle différence ?", """
<table class="tbl"><thead><tr><th></th><th>ADRASEC</th><th>Radio-club (REF, clubs locaux)</th></tr></thead><tbody>
<tr><td><strong>But</strong></td><td>missions de sécurité civile</td><td>loisir, formation, expérimentation technique</td></tr>
<tr><td><strong>Cadre</strong></td><td>agrément de sécurité civile, sous l’autorité du préfet</td><td>association de radioamateurs</td></tr>
<tr><td><strong>Membres</strong></td><td>radioamateurs bénévoles formés aux procédures de crise</td><td>radioamateurs et futurs radioamateurs</td></tr>
<tr><td><strong>Pour vous</strong></td><td>s’engager au service de la population</td><td>apprendre, préparer l’examen, pratiquer</td></tr>
</tbody></table>
<p>Le <strong>REF</strong> (Réseau des émetteurs français) est l’association nationale des radioamateurs : il fédère des clubs et des associations départementales. Beaucoup de radioamateurs sont membres des deux.</p>"""),
  ("trouver", "Trouver l’ADRASEC et le radio-club près de chez vous", """
<p>Les coordonnées changent souvent : plutôt qu’une liste figée, voici les sources tenues à jour.</p>
<ul class="check">
<li><strong>La FNRASEC</strong> : <a href="https://www.fnrasec.org/" rel="noopener">fnrasec.org</a>, qui présente l’organisation et les missions, et dont le secrétariat national peut orienter vers l’ADRASEC de votre département.</li>
<li><strong>Votre préfecture</strong> : la liste des <strong>associations agréées de sécurité civile</strong> du département, publiée sur le site de la préfecture, mentionne l’ADRASEC et un contact.</li>
<li><strong>Une recherche simple</strong> : « ADRASEC » suivi du numéro de votre département (par exemple « ADRASEC 74 ») ; beaucoup ont leur propre site.</li>
<li><strong>Les radio-clubs</strong> : le site du <a href="https://www.r-e-f.org/" rel="noopener">REF</a> renvoie vers les associations départementales et les clubs.</li>
</ul>
<p>Notez le contact de votre ADRASEC et du radio-club le plus proche dans vos <a href="./#screen-contacts">contacts d’urgence</a> (dans l’appli) et sur papier.</p>"""),
  ("devenir", "Devenir radioamateur et rejoindre une ADRASEC", """
<ol class="steps">
<li><strong>Rejoignez un radio-club</strong> : c’est là qu’on apprend, souvent gratuitement ou presque, avec des radioamateurs expérimentés.</li>
<li><strong>Passez l’examen de l’ANFR</strong> (Agence nationale des fréquences) : deux épreuves sous forme de questionnaire, la réglementation et la technique. Le morse n’est plus exigé. Le certificat obtenu est reconnu dans de nombreux pays européens (équivalence HAREC).</li>
<li><strong>Demandez votre indicatif</strong> auprès de l’ANFR, en ligne sur le téléservice <a href="https://teleservice-amateurs.anfr.fr/" rel="noopener">teleservice-amateurs.anfr.fr</a>. C’est lui qui vous autorise à émettre sur les bandes radioamateurs.</li>
<li><strong>Rejoignez l’ADRASEC</strong> de votre département pour vous former aux procédures de crise et participer aux exercices.</li>
</ol>
<p>Sans certificat, vous pouvez déjà <strong>écouter</strong> les bandes radioamateurs avec un récepteur (on parle de radioécouteur) : c’est une bonne façon de découvrir l’activité et de repérer les relais de votre région.</p>"""),
  ("cb-pmr", "CB et talkies-walkies PMR446 : la radio accessible à tous", """
<table class="tbl"><thead><tr><th></th><th>PMR446 (talkie-walkie)</th><th>CB (citizen band)</th><th>Radioamateur</th></tr></thead><tbody>
<tr><td><strong>Licence</strong></td><td>non</td><td>non</td><td>certificat et indicatif obligatoires</td></tr>
<tr><td><strong>Fréquences</strong></td><td>446 MHz, 16 canaux</td><td>27 MHz, 40 canaux</td><td>nombreuses bandes HF, VHF, UHF</td></tr>
<tr><td><strong>Puissance</strong></td><td>0,5 W, antenne intégrée non amovible</td><td>4 W (AM, FM), 12 W (BLU)</td><td>bien plus élevée, selon le certificat</td></tr>
<tr><td><strong>Portée habituelle</strong></td><td>quelques centaines de mètres en ville, quelques kilomètres en terrain dégagé</td><td>quelques kilomètres, davantage avec une bonne antenne</td><td>du local à l’international</td></tr>
<tr><td><strong>Usage en crise</strong></td><td>rester en contact en famille, entre voisins</td><td>entre voisins, sur la route (canal 19)</td><td>liaisons organisées avec les autorités (ADRASEC)</td></tr>
</tbody></table>
<ul class="check">
<li>Une paire de talkies-walkies PMR446 et des piles de rechange est un bon complément du <a href="kit-de-survie-72h.html">kit 72 h</a> pour une famille ou un groupe de <a href="entraide-voisins-crise.html">voisins</a> : convenez à l’avance d’un canal et d’heures d’écoute.</li>
<li>Achetez des modèles conformes à la réglementation européenne : certains talkies vendus hors d’Europe émettent sur des fréquences interdites en France.</li>
<li>Le canal 9 de la CB est traditionnellement réservé aux appels d’urgence, mais <strong>aucun service de secours n’y assure de veille</strong>. Ni la CB ni le PMR446 ne remplacent le 112.</li>
</ul>"""),
  ("crise", "Pendant la crise : les bons réflexes", """
<ul class="check">
<li><strong>Suivez les consignes officielles</strong> à la <a href="radio-a-piles-kit-urgence.html">radio à piles</a> : la radio de service public locale reste la première source d’information.</li>
<li><strong>Personne ne peut « prendre les ondes »</strong> : émettre sur les fréquences radioamateurs sans certificat est interdit et sanctionné, et peut gêner des liaisons de secours.</li>
<li>Les radioamateurs ne sont pas un standard d’urgence : ils travaillent pour les autorités. <strong>Si le 112 ne répond pas</strong>, rendez-vous à la mairie, à la caserne de pompiers ou à la gendarmerie, qui disposent de leurs propres moyens de transmission.</li>
<li>Économisez vos batteries : voir <a href="recharger-telephone-coupure-courant.html">recharger son téléphone pendant une coupure</a>.</li>
</ul>"""),
 ],
 faq=[
  ("Que fait une ADRASEC en cas de crise ?", "À la demande du préfet, dans le cadre du dispositif ORSEC, ses radioamateurs bénévoles établissent des liaisons radio de secours ou de renfort pour les autorités et les secours, avec leur propre matériel et leur propre énergie, quand les réseaux habituels sont saturés ou hors service."),
  ("Quelle est la différence entre une ADRASEC et un radio-club ?", "L’ADRASEC est agréée pour des missions de sécurité civile et intervient sous l’autorité du préfet. Le radio-club, souvent affilié au REF, réunit des radioamateurs pour le loisir, la formation et l’expérimentation. On peut être membre des deux."),
  ("Comment trouver l’ADRASEC de mon département ?", "Consultez la liste des associations agréées de sécurité civile sur le site de votre préfecture, contactez le secrétariat de la FNRASEC (fnrasec.org) ou cherchez « ADRASEC » suivi du numéro de votre département."),
  ("Comment devenir radioamateur ?", "Préparez l’examen dans un radio-club, puis passez à l’ANFR les deux épreuves (réglementation et technique). Une fois le certificat obtenu, demandez votre indicatif à l’ANFR : il vous autorise à émettre."),
  ("Peut-on appeler les secours avec un talkie-walkie PMR446 ou une CB ?", "Non, aucun service de secours n’assure de veille sur ces fréquences. Ils servent à rester en contact en famille ou entre voisins. Si le 112 ne répond pas, rendez-vous à la mairie, à la caserne de pompiers ou à la gendarmerie."),
  ("Les talkies-walkies PMR446 sont-ils autorisés sans licence ?", "Oui, en France et en Europe, s’ils sont conformes : bande de 446 MHz, puissance de 0,5 W et antenne intégrée non amovible."),
  ("Peut-on écouter les radioamateurs sans licence ?", "Oui, avec un récepteur adapté : c’est l’activité de radioécouteur. Émettre sur les bandes radioamateurs exige en revanche un certificat d’opérateur et un indicatif."),
  ("Combien de temps le réseau mobile tient-il pendant une coupure de courant ?", "Cela dépend de chaque antenne : leurs batteries de secours tiennent souvent quelques heures, sans durée minimale imposée. Lors d’une coupure longue et étendue, le réseau mobile peut disparaître zone par zone."),
 ],
 related=["radio-a-piles-kit-urgence", "black-out-que-faire", "panne-numerique-cyberattaque-72h", "recharger-telephone-coupure-courant", "entraide-voisins-crise", "coupure-electricite-que-faire"],
)
base.PAGES.append(P)

LIEN = ('<p class="warn" data-v40="ra"><strong>Quand téléphone et internet tombent</strong>, les radioamateurs des ADRASEC assurent des liaisons pour le préfet. '
        '<a href="%s.html">Radioamateurs, ADRASEC, CB et talkies-walkies : ce qu’il faut savoir</a>.</p>' % S)


def liens(site):
    """Encadré de renvoi en fin de première section des pages liées (idempotent)."""
    n = 0
    for fn in ("black-out-que-faire.html", "radio-a-piles-kit-urgence.html", "panne-numerique-cyberattaque-72h.html"):
        p = os.path.join(site, fn)
        if not os.path.exists(p):
            continue
        h = open(p, encoding="utf-8").read()
        if 'data-v40="ra"' in h:
            continue
        i = h.find("<section")
        j = h.find("</section>", i)
        if i < 0 or j < 0:
            continue
        h = h[:j] + LIEN + h[j:]
        open(p, "w", encoding="utf-8").write(h)
        n += 1
    return n


if __name__ == "__main__":
    SITE = base.SITE
    print(P["slug"], "title", len(P["title"]), "desc", len(P["desc"]))
    f = os.path.join(SITE, P["slug"] + ".html")
    if os.path.exists(f) and "--force" not in sys.argv:
        print("  existe déjà, non réécrite")
    else:
        open(f, "w", encoding="utf-8").write(base.build(P))
        print("  écrite")
    if "--liens" in sys.argv:
        print("  liens radioamateurs :", liens(SITE))
