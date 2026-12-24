#!/usr/bin/env python3
"""sources_affichees.py : la ligne « Sources : … » en haut d'un guide ne cite que ce qui est vraiment lié dans la page.
1. Une adresse écrite en texte dans cette ligne devient un lien dans la section « Sources » du bas de page.
2. La ligne est refaite avec le nom des organismes liés (quatre au plus, puis « et N autres »).
Un guide sans aucun lien garde sa ligne telle quelle : il manque une source, voir « Guides sans source officielle » dans missions_ia.md.
Idempotent. Lancé après sources_liens.py. Usage : python3 _outils/sources_affichees.py"""
import glob, html, os, re
from urllib.parse import urlparse
from sources_liens import ROOT, texte

NOMS = {'ameli.fr': 'Assurance Maladie', 'fondsdegarantie.fr': 'Fonds de garantie des victimes', 'i-cad.fr': 'I-CAD', 'passeport.ants.gouv.fr': 'France Titres', 'permisdeconduire.ants.gouv.fr': 'France Titres', 'immatriculation.ants.gouv.fr': 'France Titres', 'stop-punaises.gouv.fr': 'Stop punaises (service public)', 'administration-etrangers-en-france.interieur.gouv.fr': 'Ministère de l’Intérieur', 'lannuaire.service-public.gouv.fr': 'Service Public', 'arretonslesviolences.gouv.fr': 'Arrêtons les violences', 'skppsc.ch': 'Prévention suisse de la criminalité', 'service-public.gouv.fr': 'Service Public', 'service-public.fr': 'Service Public', 'entreprendre.service-public.gouv.fr': 'Service Public', 'service-public.pf': 'Service public de Polynésie française',
        'sante.fr': 'Santé.fr', 'sante.gouv.fr': 'ministère de la Santé', 'baignades.sante.gouv.fr': 'ministère de la Santé', 'info.gouv.fr': 'Gouvernement', 'gouvernement.fr': 'Gouvernement', 'economie.gouv.fr': 'ministère de l’Économie', 'data.economie.gouv.fr': 'ministère de l’Économie', 'prix-carburants.gouv.fr': 'ministère de l’Économie',
        'securite-civile.interieur.gouv.fr': 'Sécurité civile', 'interieur.gouv.fr': 'ministère de l’Intérieur', 'masecurite.interieur.gouv.fr': 'Ma Sécurité (ministère de l’Intérieur)', 'gendarmerie.interieur.gouv.fr': 'Gendarmerie nationale', 'prefecturedepolice.interieur.gouv.fr': 'Préfecture de police',
        'anses.fr': 'ANSES', 'legifrance.gouv.fr': 'Légifrance', 'georisques.gouv.fr': 'Géorisques', 'enedis.fr': 'Enedis', 'sgdsn.gouv.fr': 'SGDSN', 'croix-rouge.fr': 'Croix-Rouge française', 'meteofrance.com': 'Météo-France', 'meteofrance.fr': 'Météo-France', 'vigilance.meteofrance.fr': 'Météo-France',
        'santepubliquefrance.fr': 'Santé publique France', 'invs.santepubliquefrance.fr': 'Santé publique France', 'has-sante.fr': 'Haute Autorité de santé', 'cybermalveillance.gouv.fr': 'Cybermalveillance.gouv.fr', '17cyber.gouv.fr': '17Cyber', 'cyber.gouv.fr': 'ANSSI', 'messervices.cyber.gouv.fr': 'ANSSI', 'inrs.fr': 'INRS', 'ineris.fr': 'Ineris',
        'mer.gouv.fr': 'ministère de la Mer', 'pompiers.fr': 'Sapeurs-pompiers de France', 'ecologie.gouv.fr': 'ministère de la Transition écologique', 'statistiques.developpement-durable.gouv.fr': 'ministère de la Transition écologique', 'portail.documentation.developpement-durable.gouv.fr': 'ministère de la Transition écologique',
        'inc-conso.fr': 'Institut national de la consommation', 'banque-france.fr': 'Banque de France', 'diplomatie.gouv.fr': 'France Diplomatie', 'fildariane.diplomatie.gouv.fr': 'France Diplomatie', 'justice.fr': 'Justice.fr', 'agriculture.gouv.fr': 'ministère de l’Agriculture', 'draaf.centre-val-de-loire.agriculture.gouv.fr': 'DRAAF Centre-Val de Loire',
        'arcep.fr': 'Arcep', 'questions.assemblee-nationale.fr': 'Assemblée nationale', 'assemblee-nationale.fr': 'Assemblée nationale', 'senat.fr': 'Sénat', 'impots.gouv.fr': 'Impots.gouv.fr', 'ign.fr': 'IGN', 'agirpourlatransition.ademe.fr': 'ADEME', 'infos.ademe.fr': 'ADEME', 'quefairedemesdechets.ademe.fr': 'ADEME', 'cnil.fr': 'CNIL', 'ansm.sante.fr': 'ANSM',
        'pour-les-personnes-agees.gouv.fr': 'Pour les personnes âgées (CNSA)', 'rte-france.com': 'RTE', 'education.gouv.fr': 'ministère de l’Éducation nationale', 'eduscol.education.gouv.fr': 'ministère de l’Éducation nationale', 'monparcourshandicap.gouv.fr': 'Mon Parcours Handicap', 'handicap.gouv.fr': 'ministère chargé des Personnes handicapées',
        'base-donnees-publique.medicaments.gouv.fr': 'Base de données publique des médicaments', 'babs.admin.ch': 'Protection de la population (Suisse)', 'bag.admin.ch': 'Office fédéral de la santé publique (Suisse)', 'esti.admin.ch': 'Inspection des installations à courant fort (Suisse)', 'sports.gouv.fr': 'ministère des Sports',
        'bankingsupervision.europa.eu': 'Banque centrale européenne', 'ecb.europa.eu': 'Banque centrale européenne', 'europa.eu': 'Union européenne', 'ec.europa.eu': 'Commission européenne', 'commission.europa.eu': 'Commission européenne', 'civil-protection-humanitarian-aid.ec.europa.eu': 'Commission européenne', 'alternative-fuels-observatory.ec.europa.eu': 'Commission européenne', 'eba.europa.eu': 'Autorité bancaire européenne',
        'mangerbouger.fr': 'Manger Bouger', 'amf-france.org': 'AMF', 'urssaf.fr': 'Urssaf', 'data.gouv.fr': 'data.gouv.fr', 'vigicrues.gouv.fr': 'Vigicrues', 'bison-fute.gouv.fr': 'Bison Futé', 'cetu.developpement-durable.gouv.fr': 'CETU', 'bea-tt.developpement-durable.gouv.fr': 'BEA-TT', 'securite-routiere.gouv.fr': 'Sécurité routière',
        'signal.conso.gouv.fr': 'SignalConso', 'travail-emploi.gouv.fr': 'ministère du Travail', 'code.travail.gouv.fr': 'Code du travail numérique', 'solidarites.gouv.fr': 'ministère des Solidarités', 'who.int': 'OMS', 'unicef.org': 'UNICEF', 'ordre.pharmacien.fr': 'Ordre national des pharmaciens', 'centreantipoisons.be': 'Centre Antipoisons (Belgique)',
        'chu-bordeaux.fr': 'CHU de Bordeaux', 'chu-lyon.fr': 'Hospices civils de Lyon', 'f5apm-ip208.chu-lyon.fr': 'Hospices civils de Lyon', 'snsm.org': 'SNSM', 'grdf.fr': 'GRDF', 'fr-alert.gouv.fr': 'FR-Alert', 'ofb.gouv.fr': 'Office français de la biodiversité', 'asnr.fr': 'ASNR', 'reglementation-controle.asnr.fr': 'ASNR', 'pasteur.fr': 'Institut Pasteur',
        'news.belgium.be': 'Gouvernement belge', 'envt.fr': 'École nationale vétérinaire de Toulouse', 'carsat-auvergne.fr': 'Carsat Auvergne', 'sncf-reseau.com': 'SNCF Réseau', 'info.urgence114.fr': 'Urgence 114', 'entsoe.eu': 'ENTSO-E (réseaux électriques européens)', 'reuters.com': 'Reuters', 'ree.es': 'Red Eléctrica (Espagne)', 'ren.pt': 'REN (Portugal)',
        'lamoncloa.gob.es': 'Gouvernement espagnol', 'portugal.gov.pt': 'Gouvernement portugais', 'prefectures-regions.gouv.fr': 'Préfectures de région', 'dir.mediterranee.developpement-durable.gouv.fr': 'DIR Méditerranée', 'dir.ouest.developpement-durable.gouv.fr': 'DIR Ouest', 'bretagne.dreets.gouv.fr': 'DREETS Bretagne',
        'geneve.ch': 'Ville de Genève', 'ge.ch': 'Canton de Genève', 'so.ch': 'Canton de Soleure', 'fr.ch': 'Canton de Fribourg', 'medical.ffessm.fr': 'FFESSM', 'emsc-csem.org': 'Centre sismologique euro-méditerranéen', 'entreprises.cci-paris-idf.fr': 'CCI Paris Île-de-France', 'edf.fr': 'EDF',
        'huep.aphp.fr': 'AP-HP', 'crescendo.aphp.fr': 'AP-HP', 'hopital-saintlouis.aphp.fr': 'AP-HP', 'savoie.fr': 'Département de la Savoie', 'paris.fr': 'Ville de Paris', 'prod-v3.paris.fr': 'Ville de Paris', 'mrcc.nc': 'MRCC Nouméa', 'guichetdusavoir.org': 'Bibliothèque municipale de Lyon', 'chu-st-etienne.fr': 'CHU de Saint-Étienne',
        'sti.eduscol.education.fr': 'Observatoire national de la sécurité électrique', 'ssa.msa.fr': 'MSA', 'strasbourg.eu': 'Ville de Strasbourg', 'fedecardio.org': 'Fédération française de cardiologie', 'wedc-knowledge.lboro.ac.uk': 'OMS', 'tcs.ch': 'Touring Club Suisse', 'sorties-scolaires-haute-savoie.web.ac-grenoble.fr': 'Académie de Grenoble',
        'anil.org': 'ANIL', 'caf.fr': 'CAF', 'alcool-info-service.fr': 'Santé publique France', 'vie-publique.fr': 'Vie publique', 'sncf-voyageurs.com': 'SNCF Voyageurs', 'nomoreransom.org': 'Europol', 'boutique.afnor.org': 'AFNOR', 'lapostegroupe.com': 'La Poste'}
MUETS = {'legrand.fr', 'actusnews.com', 'allodocteurs.fr', 'ha2.hisse-et-oh.com', 'phishing-initiative.eu', 'pubmed.ncbi.nlm.nih.gov'}  # liés dans le texte, mais pas mis en avant
ARS = {'auvergne-rhone-alpes': 'Auvergne-Rhône-Alpes', 'bretagne': 'Bretagne', 'occitanie': 'Occitanie', 'paca': 'Provence-Alpes-Côte d’Azur', 'grand-est': 'Grand Est', 'nouvelle-aquitaine': 'Nouvelle-Aquitaine', 'guadeloupe': 'Guadeloupe', 'iledefrance': 'Île-de-France', 'normandie': 'Normandie', 'mayotte': 'Mayotte', 'martinique': 'Martinique', 'hauts-de-france': 'Hauts-de-France', 'bourgogne-franche-comte': 'Bourgogne-Franche-Comté', 'pays-de-la-loire': 'Pays de la Loire', 'guyane': 'Guyane', 'lareunion': 'La Réunion', 'centre-val-de-loire': 'Centre-Val de Loire', 'corse': 'Corse'}
DREAL = {'normandie': 'Normandie', 'paca': 'Provence-Alpes-Côte d’Azur', 'dre.paca': 'Provence-Alpes-Côte d’Azur'}
DE = {'oise': 'de l’Oise', 'ardeche': 'de l’Ardèche', 'morbihan': 'du Morbihan', 'haute-savoie': 'de la Haute-Savoie', 'bas-rhin': 'du Bas-Rhin', 'finistere': 'du Finistère', 'puy-de-dome': 'du Puy-de-Dôme', 'nievre': 'de la Nièvre', 'gironde': 'de la Gironde', 'tarn': 'du Tarn', 'marne': 'de la Marne', 'cote-dor': 'de la Côte-d’Or', 'cotes-darmor': 'des Côtes-d’Armor', 'val-doise': 'du Val-d’Oise', 'aude': 'de l’Aude', 'alpes-maritimes': 'des Alpes-Maritimes', 'guadeloupe': 'de la Guadeloupe', 'guyane': 'de la Guyane',
      'mayotte': 'de Mayotte', 'reunion': 'de La Réunion', 'martinique': 'de la Martinique', 'saint-pierre-et-miquelon': 'de Saint-Pierre-et-Miquelon', 'saint-barth-saint-martin': 'de Saint-Barthélemy et de Saint-Martin', 'gard': 'du Gard', 'landes': 'des Landes', 'haut-rhin': 'du Haut-Rhin', 'ille-et-vilaine': 'd’Ille-et-Vilaine', 'lot-et-garonne': 'de Lot-et-Garonne', 'savoie': 'de la Savoie', 'isere': 'de l’Isère', 'haute-garonne': 'de la Haute-Garonne',
      'var': 'du Var', 'vaucluse': 'de Vaucluse', 'hautes-alpes': 'des Hautes-Alpes', 'charente-maritime': 'de la Charente-Maritime', 'vendee': 'de la Vendée', 'pas-de-calais': 'du Pas-de-Calais', 'nord': 'du Nord', 'loire': 'de la Loire', 'rhone': 'du Rhône'}
INCONNUS = set()


def organisme(u, x=''):
    d = re.sub(r'^www\.', '', urlparse(u).netloc)
    if d in NOMS: return NOMS[d]
    m = re.fullmatch(r'(.+)\.ars\.sante\.fr', d)
    if m and m[1] in ARS: return 'ARS ' + ARS[m[1]]
    m = re.fullmatch(r'(.+)\.developpement-durable\.gouv\.fr', d)
    if m and m[1] in DREAL: return 'DREAL ' + DREAL[m[1]]
    m = re.fullmatch(r'([a-z-]+)\.gouv\.fr', d)
    if m and m[1] in DE: return 'préfecture ' + DE[m[1]]
    if d == 'wallis-et-futuna.gouv.fr': return 'Administration supérieure de Wallis-et-Futuna'
    if d == 'polynesie-francaise.pref.gouv.fr': return 'Haut-commissariat en Polynésie française'
    o = re.split(r'\s+—\s+', x)[0] if ' — ' in x else ''
    if o and len(o) < 60: return re.sub(r'^Source\s*:\s*', '', o)
    INCONNUS.add(d); return d


LIGNE = re.compile(r'(<span[^>]*>\s*Sources\s*(?:&nbsp;|\xa0|\s)*:)(.*?)(</span>)', re.S)
E = lambda x: html.escape(x, quote=False)


def deplacer(t, m):
    """Les adresses écrites en texte deviennent des liens dans la section du bas."""
    x = re.sub(r'\s+', ' ', html.unescape(re.sub('<[^>]+>', '', m[2]))).strip(); L = []
    fin = 0
    for k in re.finditer(r'https?://[^\s;)]+', x):   # le nom de la source est écrit juste avant son adresse
        u = MORTES.get(k[0].rstrip('.,'), k[0].rstrip('.,')); a = re.split(r'\s*;\s*(?=[A-ZÉÈÀ«]|service Public|carsat|ville de)', x[fin:k.start()])[-1]; fin = k.end()
        if not u or 'href="%s"' % html.escape(u, quote=True) in t: continue
        q = re.search(r'consulté le [^,;]+', a); a = re.sub(r',?\s*consulté le [^,;]+', '', a).strip(' ,:;.–—-')
        if u in TITRES: a = TITRES[u]
        a = re.sub(r'^([^,–—]{3,70})(?:,| –) ', lambda m: m[1] + ' — ', a) or organisme(u); a = a[0].upper() + a[1:]; a = re.sub(r' — ([a-zà-ü])', lambda m: ' — ' + m[1].upper(), a, count=1)
        L.append('<li><a href="%s" rel="noopener">%s</a>%s</li>' % (html.escape(u, quote=True), E(a), ' (%s)' % q[0] if q else ''))
    if not L: return t
    z = re.search(r'<section[^>]*id="sources".*?</section>', t, re.S)
    if z:
        k = z.end() - 10; f = z[0].rfind('</ul>'); k = z.start() + f if f > 0 else k
        return t[:k] + (''.join(L) if f > 0 else '<ul>%s</ul>' % ''.join(L)) + t[k:]
    i = t.find('<section id="voir-aussi"'); i = i if i > 0 else t.rindex('</main>')
    return t[:i] + '<section id="sources" aria-labelledby="sources-t"><h2 id="sources-t">Sources</h2><ul>%s</ul></section>\n' % ''.join(L) + t[i:]


TITRES = {'https://sante.gouv.fr/le-reperage-de-lamiante-dans-les-batiments': 'Ministère de la Santé — Le repérage de l’amiante dans les bâtiments', 'https://fr-alert.gouv.fr/': 'Ministère de l’Intérieur — FR-Alert'}
MORTES = {'https://sante.gouv.fr/sante-et-environnement/batiments/article/le-reperage-de-l-amiante-dans-les-batiments': 'https://sante.gouv.fr/le-reperage-de-lamiante-dans-les-batiments', 'https://www.centerpointenergy.com/en-us/corp/pages/hurricane-beryl-restoration-updates.aspx': '', 'https://www.fr-alert.gouv.fr/foire-aux-questions': 'https://fr-alert.gouv.fr/'}


def main():
    n = lies = 0
    for f in sorted(glob.glob(os.path.join(ROOT, '*.html'))):
        t = t0 = open(f, encoding='utf-8').read()
        if '"@type": "Article"' not in t: continue
        m = LIGNE.search(t)
        if not m: continue
        if 'http' in m[2]: t = deplacer(t, m); lies += 1; m = LIGNE.search(t)
        c = re.search(r'<main.*?</main>', t, re.S)[0]; z = re.search(r'<section[^>]*id="sources".*?</section>', c, re.S); O = []
        for u, x in re.findall(r'<a [^>]*href="(https://[^"]+)"[^>]*>(.*?)</a>', (z[0] if z else '') + re.sub(r'<div class="share.*?</div>', '', c, flags=re.S), re.S):
            u = html.unescape(u); d = urlparse(u)
            if d.netloc.endswith('tousprets.fr') or re.search(r'whatsapp|facebook|twitter|x\.com|linkedin|play\.google|apps\.apple|github|t\.me|mailto', u) or len(d.path) < 2: continue
            if re.sub(r'^www\.', '', d.netloc) in MUETS: continue
            o = organisme(u, texte(x))
            if o not in O: O.append(o)
        if not O: continue
        l = ' ; '.join(E(o) for o in O[:4]) + (' et %d autre%s' % (len(O) - 4, 's' if len(O) > 5 else '') if len(O) > 4 else '')
        l = l[0].upper() + l[1:]; t = t.replace(m[0], m[1] + ' ' + l.replace(' ;', '\xa0;') + m[3], 1)
        if t != t0: open(f, 'w', encoding='utf-8').write(t); n += 1
    print(n, 'ligne(s) « Sources » refaite(s),', lies, 'avec adresses en texte ; domaines sans nom :', sorted(INCONNUS) or 'aucun')


if __name__ == '__main__': main()
