#!/usr/bin/env python3
"""faq_v49.py — 4 Q/R ajoutées à la FAQ de 3 pages (frigo, kit gouvernement, black-out),
dans le HTML et dans le FAQPage JSON-LD. Premier jet ChatGPT (recherche web), relu,
vérifié sur info.gouv.fr / Enedis / Cybermalveillance et corrigé (déc. 2026). Idempotent."""
import html, json, re, sys, os
SITE = sys.argv[1] if len(sys.argv) > 1 else "."
DATE_ISO, DATE_FR = "2026-12-07", "7 décembre 2026"
ADD = {
"frigo-congelateur-coupure-electricite.html": [
("Faut-il ouvrir le réfrigérateur pendant une coupure de courant ?",
 "Non : gardez le réfrigérateur et le congélateur fermés le plus possible. Chaque ouverture fait entrer de l'air chaud et raccourcit le temps pendant lequel les aliments restent au froid. Ouvrez-les une seule fois, rapidement, pour sortir ce que vous allez consommer ou transférer dans une glacière."),
("L'assurance rembourse-t-elle les aliments perdus après une coupure ?",
 "Oui, si votre contrat d'assurance habitation couvre la perte de denrées : vérifiez vos garanties, photographiez les aliments jetés et gardez vos tickets de caisse avant de déclarer le sinistre. Par ailleurs, pour toute coupure de plus de 5 heures due au réseau, Enedis verse une indemnité automatique, déduite de votre facture d'électricité."),
("Une coupure de courant peut-elle abîmer le frigo ou le congélateur ?",
 "La coupure elle-même abîme rarement l'appareil, mais le retour du courant peut provoquer une surtension. Pendant la panne, débranchez les appareils sensibles et rebranchez-les une fois le courant revenu. Si un appareil ne redémarre pas, faites-le diagnostiquer, gardez le devis et déclarez le sinistre à votre assureur, puis à Enedis si le réseau est en cause."),
("Un aliment dont la date n'est pas dépassée est-il encore bon après une panne ?",
 "Pas forcément : la date limite de consommation n'est valable que si la chaîne du froid a été respectée. Après une coupure, un produit frais resté plus de 2 heures au-dessus de 4 °C doit être jeté, même si sa date n'est pas dépassée. Dans le doute, ne goûtez pas : jetez."),
],
"kit-urgence-72h-gouvernement.html": [
("Le kit d'urgence 72h du gouvernement est-il vrai ou une fake news ?",
 "Il est vrai : la liste du kit d'urgence figure dans le guide officiel « Tous responsables », publié par le Secrétariat général de la défense et de la sécurité nationale (SGDSN) et repris sur info.gouv.fr. Vérifiez toujours sur ces sites officiels plutôt que sur une capture d'écran partagée sur les réseaux sociaux."),
("Le kit d'urgence 72h annonce-t-il une guerre ?",
 "Non. Le kit sert à tenir trois jours en autonomie lors de toute crise majeure : inondation, tempête, coupure d'électricité ou d'eau, accident industriel ou cyberattaque. Le guide « Tous responsables » évoque aussi les menaces militaires, mais il s'agit de préparation générale, pas d'une annonce de conflit."),
("Un site demande ma carte bancaire pour recevoir le kit du gouvernement : est-ce fiable ?",
 "Non : l'État ne vend pas de kit et ne demande jamais vos coordonnées bancaires pour en recevoir un. C'est très probablement une arnaque par hameçonnage. Ne payez rien, ne cliquez pas sur le lien et signalez la page sur internet-signalement.gouv.fr. Si vous avez déjà payé, faites opposition auprès de votre banque."),
("Tous les combien faut-il vérifier le kit d'urgence du gouvernement ?",
 "Au moins une fois par an, comme le recommande info.gouv.fr, et idéalement deux fois, par exemple à chaque changement d'heure. Contrôlez les dates de l'eau, des conserves et des médicaments, remplacez les piles et vérifiez que le sac est toujours facile à attraper près de la sortie."),
],
"black-out-que-faire.html": [
("Le téléphone portable fonctionne-t-il pendant un black-out ?",
 "Au début, oui, tant que votre batterie et les antennes relais tiennent ; mais les antennes s'éteignent au bout de quelques heures si le courant ne revient pas. Le 112 reste joignable par n'importe quel réseau mobile disponible. Économisez votre batterie et gardez une radio à piles pour suivre les consignes."),
("Y a-t-il encore de l'eau au robinet pendant un black-out de 72 heures ?",
 "Pas toujours : les stations de pompage et de traitement de l'eau ont besoin d'électricité, et la distribution peut s'arrêter ou l'eau devenir non potable. C'est pourquoi le gouvernement recommande de stocker 6 litres d'eau en bouteille par personne. Suivez les consignes de votre mairie avant de boire l'eau du robinet."),
("Peut-on cuisiner au barbecue ou au réchaud à gaz à l'intérieur pendant un black-out ?",
 "Non, jamais : un barbecue, un brasero, un réchaud de camping ou un groupe électrogène utilisé à l'intérieur, même dans un garage, dégage du monoxyde de carbone, un gaz invisible, inodore et mortel. Cuisinez dehors, à l'air libre, ou prévoyez des aliments qui se mangent sans cuisson."),
("Les distributeurs de billets et la carte bancaire marchent-ils pendant un black-out ?",
 "Non : sans électricité, les distributeurs, les terminaux de paiement et les caisses des magasins s'arrêtent. Gardez un peu d'argent liquide en petites coupures dans votre kit. Pensez aussi aux portes de garage et portails électriques : repérez leur ouverture manuelle et n'empruntez pas l'ascenseur."),
],
}
def main():
    for page, qa in ADD.items():
        p = os.path.join(SITE, page); s = open(p, encoding="utf-8").read(); o = s
        s = re.sub(r'<!--v49-->.*?<!--/v49-->', "", s, flags=re.S)
        items = "".join(f'<details><summary>{html.escape(q, quote=False)}</summary><p>{html.escape(a, quote=False)}</p></details>' for q, a in qa)
        i = s.find('<section id="faq"'); j = s.find('</section>', i)
        s = s[:j] + "<!--v49-->" + items + "<!--/v49-->" + s[j:]
        def fix(m):
            d = json.loads(m.group(1))
            for g in (d.get("@graph", [d]) if isinstance(d, dict) else d):
                if g.get("@type") == "FAQPage":
                    names = {q["name"] for q in g["mainEntity"]}
                    g["mainEntity"] += [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in qa if q not in names]
                if "dateModified" in g: g["dateModified"] = DATE_ISO
            return '<script type="application/ld+json">' + json.dumps(d, ensure_ascii=False) + '</script>'
        s = re.sub(r'<script type="application/ld\+json">(.*?)</script>', lambda m: fix(m) if "FAQPage" in m.group(1) or "dateModified" in m.group(1) else m.group(0), s, flags=re.S)
        s = re.sub(r'(Mis à jour le |Vérifié le )\d{1,2}(?:er)? \w+ 2026', lambda m: m.group(1) + ("7 décembre 2026"), s)
        s = re.sub(r'<meta property="article:modified_time" content="[^"]*"', f'<meta property="article:modified_time" content="{DATE_ISO}"', s)
        if s != o: open(p, "w", encoding="utf-8").write(s)
        print(page, "modifié" if s != o else "inchangé")
    sm = os.path.join(SITE, "sitemap.xml"); t = open(sm, encoding="utf-8").read()
    for page in ADD:
        t = re.sub(rf'(<loc>https://tousprets\.fr/{re.escape(page)}</loc><lastmod>)[^<]*', rf'\g<1>{DATE_ISO}', t)
    open(sm, "w", encoding="utf-8").write(t)
if __name__ == "__main__": main()
