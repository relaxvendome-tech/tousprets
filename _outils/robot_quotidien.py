# -*- coding: utf-8 -*-
"""Robot quotidien (GitHub Actions, une fois par jour).
1. Contrôle le dépôt (controle.py) et le site en ligne : HTTP, redirections, robots.txt, sitemap publié identique au dépôt.
2. Détecte les régressions par rapport au dernier passage réussi : URL disparues, nombre de guides en baisse.
3. Signale à IndexNow seulement les pages nouvelles ou dont la date a changé depuis ce passage. Rien de changé : rien d'envoyé.
Écrit rapport-robot.json et un résumé lisible dans l'onglet Actions.

Signaler n'est pas être indexé : IndexNow informe Bing, Yandex, Seznam, Naver et Yep qu'une page a changé ; chaque moteur
décide ensuite d'explorer et d'indexer. Google n'utilise pas IndexNow, et son API Indexing est réservée aux offres d'emploi
et aux vidéos en direct : elle n'est pas employée ici. Le nombre de pages indexées se lit dans Search Console."""
import concurrent.futures, json, os, re, subprocess, sys, time, urllib.error, urllib.request

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..')); os.chdir(ROOT)
B, CLE = 'https://tousprets.fr/', 'aea1717efb494432bd8e77addca31ca4'
erreurs, infos = [], []
env = os.environ.get

def git(*a): return subprocess.run(('git',) + a, capture_output=True, text=True).stdout
def urls(xml): return dict(re.findall(r'<url><loc>([^<]+)</loc><lastmod>([^<]+)</lastmod>', xml))

class SansRedirection(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a): return None
opener = urllib.request.build_opener(SansRedirection)

def http(url, methode='GET', essais=3):
    """(code, adresse de redirection, corps). Nouvel essai après une panne passagère."""
    for i in range(essais):
        try:
            r = opener.open(urllib.request.Request(url, method=methode, headers={'User-Agent': 'TousPretsRobot/1.1 (+https://tousprets.fr/)'}), timeout=30)
            return r.status, '', r.read() if methode == 'GET' else b''
        except urllib.error.HTTPError as e:
            if e.code < 500 and e.code != 429: return e.code, e.headers.get('Location', ''), b''
            code = e.code
        except Exception as e: code = str(e)
        time.sleep(3 * (i + 1))
    return code, '', b''

def dernier_succes():
    """Commit du dernier passage réussi de ce robot ; à défaut, le dernier commit d'il y a plus de 25 h."""
    if env('GITHUB_TOKEN') and env('GITHUB_REPOSITORY'):
        try:
            u = 'https://api.github.com/repos/%s/actions/workflows/robot-indexation.yml/runs?status=success&branch=main&per_page=1' % env('GITHUB_REPOSITORY')
            j = json.load(urllib.request.urlopen(urllib.request.Request(u, headers={'Authorization': 'Bearer ' + env('GITHUB_TOKEN'), 'Accept': 'application/vnd.github+json'}), timeout=30))
            if j.get('workflow_runs'): return j['workflow_runs'][0]['head_sha']
        except Exception as e: infos.append('Dernier passage introuvable (%s) : comparaison sur 25 h.' % e)
    return git('rev-list', '-1', '--before=25 hours ago', 'HEAD').strip()

def main():
    # 1. dépôt
    r = subprocess.run([sys.executable, '_outils/controle.py', '--json', 'rapport-robot.json'], capture_output=True, text=True); print(r.stdout, r.stderr)
    rap = json.load(open('rapport-robot.json', encoding='utf-8')) if os.path.exists('rapport-robot.json') else {'erreurs': {'controle.py': [r.stderr[-500:]]}}
    erreurs.extend('%s : %s' % (k, x) for k, v in rap['erreurs'].items() for x in v)
    # 2. régressions
    ref = dernier_succes(); sm = open('sitemap.xml', encoding='utf-8').read(); neuf = urls(sm); vieux = urls(git('show', ref + ':sitemap.xml')) if ref else {}
    for u in sorted(set(vieux) - set(neuf)): erreurs.append('URL disparue du sitemap : ' + u)
    try:
        g0 = json.loads(git('show', ref + ':_outils/catalogue.json'))['compteurs']['guides']
        if rap.get('compteurs', {}).get('guides', g0) < g0: erreurs.append('Nombre de guides en baisse : %d -> %d' % (g0, rap['compteurs']['guides']))
    except (ValueError, KeyError): infos.append('Pas encore de compteur de référence.')
    # 3. site en ligne
    with concurrent.futures.ThreadPoolExecutor(6) as ex:
        for u, (c, vers, _) in zip(neuf, ex.map(lambda u: http(u, 'HEAD'), neuf)):
            if c != 200: erreurs.append('HTTP %s : %s%s' % (c, u, ' -> ' + vers if vers else ''))
    for u in ('http://tousprets.fr/', 'https://www.tousprets.fr/', 'http://www.tousprets.fr/'):
        c, vers, _ = http(u, 'HEAD')
        if c not in (301, 308) or not vers.startswith(('https://tousprets.fr', 'https://www.tousprets.fr', 'http://tousprets.fr')): erreurs.append('Redirection attendue vers %s : %s répond %s %s' % (B, u, c, vers))
    for f in ('robots.txt', 'llms.txt', 'flux.xml', CLE + '.txt'):
        c, _, _ = http(B + f)
        if c != 200: erreurs.append('HTTP %s : %s%s' % (c, B, f))
    en_ligne = http(B + 'sitemap.xml')[2].decode('utf-8', 'replace') == sm
    if not en_ligne: infos.append('Le sitemap publié diffère du dépôt (publication en cours ?) : signalement reporté au prochain passage.')
    # 4. IndexNow
    envoi = [u for u in neuf if vieux.get(u) != neuf[u]] if vieux else []
    if envoi and en_ligne and not erreurs:
        corps = json.dumps({'host': 'tousprets.fr', 'key': CLE, 'keyLocation': B + CLE + '.txt', 'urlList': envoi}).encode()
        for ep in ('https://api.indexnow.org/indexnow', 'https://www.bing.com/indexnow'):  # le second seulement si le premier échoue : les moteurs se transmettent les signalements
            try: c = urllib.request.urlopen(urllib.request.Request(ep, data=corps, headers={'Content-Type': 'application/json; charset=utf-8'}), timeout=30).status
            except urllib.error.HTTPError as e: c = e.code
            except Exception as e: c = str(e)
            infos.append('IndexNow %s : HTTP %s, %d URL signalées (signalées, pas indexées)' % (ep.split('/')[2], c, len(envoi)))
            if c in (200, 202): break
        else: erreurs.append('IndexNow : aucun point d’accès n’a accepté l’envoi')
    elif not envoi: infos.append('IndexNow : aucune page nouvelle ou modifiée, rien envoyé.')
    elif erreurs: infos.append('IndexNow : %d page(s) en attente, envoi suspendu tant qu’il reste une erreur.' % len(envoi))
    # journal
    rap.update(reference=ref, urls_en_ligne=len(neuf), indexnow=envoi, problemes=erreurs, infos=infos)
    json.dump(rap, open('rapport-robot.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    md = '## Robot Tous prêts\n\n%s\n\n**%d problème(s)** · %d URL vérifiées en ligne\n\n%s\n\n%s\n' % (
        ' · '.join('%s : %s' % x for x in rap.get('compteurs', {}).items()), len(erreurs), len(neuf),
        '\n'.join('- ❌ ' + e for e in erreurs[:60]) or '- ✅ Aucun problème', '\n'.join('- ' + i for i in infos))
    print(md)
    if env('GITHUB_STEP_SUMMARY'): open(env('GITHUB_STEP_SUMMARY'), 'a', encoding='utf-8').write(md)
    return 1 if erreurs else 0

if __name__ == '__main__': sys.exit(main())
