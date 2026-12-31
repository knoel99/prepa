"""Mesure d'audience du site tirée des journaux de requêtes Render (sans cookie ni traceur).

Le site ne pose aucun traceur : on compte à partir des journaux que Render garde déjà
(IP, chemin, navigateur ; cf. /confidentialite). Sous-commandes :

    python scripts/audience.py collecte --jour 2026-12-19 --sortie logs.jsonl
    python scripts/audience.py agrege logs.jsonl [--jour 2026-12-19] [--asn ip2asn.gz] > jour.json
    python scripts/audience.py tableau jour.json [...] [--base tableau.json] --sortie tableau.json
    python scripts/audience.py hebergement --jour 2026-12-19 [--sortie jour.json]
    python scripts/audience.py hebergement --depuis 2026-12-01 --jusqu-a 2026-12-19

`collecte` et `hebergement` lisent l'API Render (clé `RENDER_API_KEY`, ou injectée par le
proxy de la session) ; `agrege` est pur et produit un résumé JSON du jour, sans IP ni
navigateur. Doc : docs/AUDIENCE.md.
"""

from __future__ import annotations

import argparse
import bisect
import collections
import datetime as dt
import gzip
import ipaddress
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

PROPRIETAIRE = "tea-cspvi9ogph6c73fsqtq0"
SERVICE_FRONT = "srv-d971heks728c738gva70"  # bellecopie-front
# Services dont on relève CPU, RAM et métriques d'hébergement (forfait 0,5 vCPU / 512 Mo).
SERVICES_HEBERGEMENT = {
    "front": ("srv-d971heks728c738gva70", "bellecopie-front"),
    "api": ("srv-d971hbss728c738gv6e0", "bellecopie-api"),
}
PLAN_CPU = 0.5
PLAN_RAM_MO = 512
OCTETS_PAR_MO = 1_048_576
RETENTION_METRIQUES = 30  # jours de métriques Render
PLAGES_DIR = Path(__file__).resolve().parent / "audience_plages"

# Plages IP publiées par les éditeurs d'agents (rafraîchies par `collecte`).
SOURCES_PLAGES = {
    "chatgpt-user": "https://openai.com/chatgpt-user.json",
    "oai-searchbot": "https://openai.com/searchbot.json",
    "gptbot": "https://openai.com/gptbot.json",
    "perplexity-user": "https://www.perplexity.com/perplexity-user.json",
    "perplexitybot": "https://www.perplexity.com/perplexitybot.json",
    "google-user-triggered": "https://developers.google.com/static/search/apis/ipranges/user-triggered-fetchers-google.json",
    "google-user-triggered-cloud": "https://developers.google.com/static/search/apis/ipranges/user-triggered-fetchers.json",
}

# Ordre = priorité ; motif cherché dans le User-Agent.
FAMILLES = [
    (
        "ia_utilisateur",
        "IA : agent envoyé par un humain",
        r"ChatGPT-User|Claude-User|Perplexity-User|MistralAI-User|Gemini-User|Google-Agent|DuckAssistBot|Manus",
    ),
    (
        "ia_recherche",
        "IA : index de moteur de réponse",
        r"OAI-SearchBot|Claude-SearchBot|PerplexityBot|meta-webindexer|YouBot|Bravebot|PhindBot",
    ),
    (
        "ia_entrainement",
        "IA : collecte pour entraînement",
        r"GPTBot|ClaudeBot|anthropic-ai|CCBot|Bytespider|meta-externalagent|Amazonbot|cohere|Diffbot"
        r"|AI2Bot|PanguBot|img2dataset|Timpibot|omgili|Google-CloudVertexBot|TikTokSpider|ImagesiftBot",
    ),
    (
        "moteurs",
        "Moteurs de recherche",
        r"Googlebot|GoogleOther|Google-InspectionTool|bingbot|Applebot|YandexBot|DuckDuckBot|Qwant"
        r"|Baiduspider|SeznamBot|Ecosia|PetalBot|MojeekBot",
    ),
    (
        "seo",
        "Outils SEO",
        r"AhrefsBot|SemrushBot|DataForSeo|MJ12bot|DotBot|Barkrowler|SEOkicks|serpstat|BLEXBot|SiteAuditBot",
    ),
    (
        "apercus",
        "Aperçus de liens",
        r"facebookexternalhit|Facebot|Twitterbot|LinkedInBot|Slackbot|Discordbot|WhatsApp|TelegramBot"
        r"|Pinterest|redditbot|Iframely|Embedly",
    ),
    (
        "scripts",
        "Scripts et clients HTTP",
        r"python|curl|wget|Go-http|axios|node-fetch|undici|httpx|aiohttp|okhttp|Java/|libwww|Scrapy"
        r"|HeadlessChrome|Playwright|Puppeteer|^$",
    ),
    ("robots", "Autres robots", r"bot|crawl|spider|slurp|fetch|monitor|uptime|preview|scan"),
]
LIBELLES = {cle: libelle for cle, libelle, _ in FAMILLES} | {
    "ia_navigateur": "IA : agent sous navigateur (IP publiée)",
    "navigateurs": "Navigateurs",
}
_FAMILLES = [(cle, re.compile(motif, re.I)) for cle, _, motif in FAMILLES]
_NOM = re.compile(
    r"([A-Za-z][\w\-.]*(?:bot|User|Agent|Other|indexer|crawler|spider|fetch)[\w\-]*)", re.I
)
_STATIQUE = re.compile(
    r"^/(_next|logos|figures|favicon|icon|apple|robots\.txt|sitemap|llms\.txt|mcp|api|healthz"
    r"|epreuves/compte)|\.(js|css|png|svg|ico|webp|jpg|txt|xml|json|woff2?|md|pdf|tex)$"
)
# Lignes écrites par le serveur MCP du site (apps/web/src/lib/mcp/http.ts, `lignesJournal`).
_MCP = re.compile(r"\[mcp\] (?:tools/call outil=(\S+)|initialize client=(\S+))")
MCP_LIBELLES = {"mcp_outil": "MCP : outil appelé", "mcp_client": "MCP : client connecté"}
_MOBILE = re.compile(r"Mobile|Android|iPhone|iPad", re.I)


def charger_plages(dossier: Path = PLAGES_DIR) -> list[tuple[ipaddress._BaseNetwork, str]]:
    plages = []
    for fichier in sorted(dossier.glob("*.json")):
        for p in json.loads(fichier.read_text()).get("prefixes", []):
            reseau = p.get("ipv4Prefix") or p.get("ipv6Prefix")
            if reseau:
                plages.append((ipaddress.ip_network(reseau), fichier.stem))
    return plages


def source_ip(ip: str, plages) -> str | None:
    try:
        adresse = ipaddress.ip_address(ip)
    except ValueError:
        return None
    return next((nom for r, nom in plages if r.version == adresse.version and adresse in r), None)


# Réseau (système autonome) d'une adresse : base publique iptoasn.com (domaine public),
# téléchargée puis lue hors ligne : aucune adresse ne quitte la machine.
ASN_URL = "https://iptoasn.com/data/ip2asn-combined.tsv.gz"

# Réseaux d'hébergeurs (nuage, serveurs) : un « navigateur » qui en vient est un robot,
# même s'il exécute le JavaScript (pic du 20 décembre 2026 : Huawei et Tencent Cloud).
# Numéros vérifiés dans la base iptoasn. Exclus volontairement : Cloudflare (WARP), Akamai
# (36183) et Fastly, sorties de relais privés (iCloud Private Relay) qu'empruntent des humains.
# fmt: off
HEBERGEURS = {
    136907, 55990, 131444, 141180, 151610,  # Huawei Cloud
    132203, 45090, 133478, 137876,          # Tencent Cloud
    45102, 37963, 134963, 203513,           # Alibaba Cloud
    16509, 14618,                           # Amazon
    396982, 15169,                          # Google Cloud, Google
    8075,                                   # Microsoft (Azure)
    16276, 24940, 14061, 31898, 63949,      # OVH, Hetzner, DigitalOcean, Oracle, Linode
    12876, 51167, 20473, 60781, 9009,       # Scaleway, Contabo, Vultr, Leaseweb, M247
    212238,                                 # Datacamp
    396986, 138699, 55967,                  # ByteDance, TikTok, Baidu
}
# fmt: on


class Reseaux:
    """Plages (début, fin, pays, nom de l'opérateur) cherchées par dichotomie."""

    def __init__(self, lignes):
        plages = {4: [], 6: []}
        for ligne in lignes:
            debut, fin, asn, pays, nom = ligne.rstrip("\n").split("\t")
            if asn != "0":
                a, b = ipaddress.ip_address(debut), ipaddress.ip_address(fin)
                plages[a.version].append((int(a), int(b), pays, nom.strip()[:60], int(asn)))
        self.plages = {v: sorted(p) for v, p in plages.items()}
        self.debuts = {v: [x[0] for x in p] for v, p in self.plages.items()}

    @classmethod
    def lire(cls, chemin: Path) -> Reseaux:
        with gzip.open(chemin, "rt", encoding="utf-8") as f:
            return cls(f)

    def de(self, ip: str) -> tuple[str, str, int]:
        """(opérateur, pays, n° de réseau) d'une adresse ; (« inconnu », « », 0) hors de la base."""
        try:
            a = ipaddress.ip_address(ip)
        except ValueError:
            return "inconnu", "", 0
        i = bisect.bisect_right(self.debuts[a.version], int(a)) - 1
        if i >= 0 and int(a) <= self.plages[a.version][i][1]:
            _, _, pays, nom, asn = self.plages[a.version][i]
            return nom, pays, asn
        return "inconnu", "", 0


def classer(ua: str, ip: str, plages) -> tuple[str, str]:
    """(famille, nom court de l'agent) d'une requête."""
    for cle, motif in _FAMILLES:
        if motif.search(ua):
            nom = _NOM.search(ua)
            return cle, nom.group(1) if nom else (ua.split(" ")[0] or "(vide)")
    source = source_ip(ip, plages)
    if source:
        return "ia_navigateur", source
    return "navigateurs", "navigateur"


def _champ(message: str, nom: str) -> str:
    m = re.search(nom + r'=(?:"([^"]*)"|(\S+))', message)
    return (m.group(1) if m.group(1) is not None else m.group(2)) if m else ""


def _centile(valeurs: list[int], q: float) -> int | None:
    if not valeurs:
        return None
    valeurs = sorted(valeurs)
    return valeurs[min(len(valeurs) - 1, int(q * len(valeurs)))]


def agreger(lignes, plages, jour: str | None = None, reseaux: Reseaux | None = None) -> dict:
    """Résumé d'un jour de journaux Render (dicts de l'API /v1/logs). Aucune IP en sortie.

    Avec `reseaux`, les navigateurs sont aussi comptés par opérateur de réseau, pour
    expliquer un pic sans publier d'adresse, et ceux des hébergeurs (`HEBERGEURS`)
    sortent des visiteurs : ce sont des robots qui exécutent le JavaScript.
    """
    familles = collections.defaultdict(lambda: {"requetes": 0, "ip": set()})
    agents = collections.Counter()
    pages_ia = collections.Counter()
    pages, appareils = collections.Counter(), collections.Counter()
    pages_par = collections.defaultdict(collections.Counter)  # (ip, ua) -> pages HTML
    avec_js = set()  # (ip, ua) qui ont exécuté le JavaScript (préchargements _rsc, /_next)
    portes, statuts, temps = collections.Counter(), collections.Counter(), []
    telechargements = collections.Counter()  # (ip, ua) -> PDF et LaTeX
    total = 0
    mcp = {"mcp_outil": collections.Counter(), "mcp_client": collections.Counter()}
    for ligne in lignes:
        if jour and not ligne["timestamp"].startswith(jour):
            continue
        lab = {x["name"]: x["value"] for x in ligne["labels"]}
        message = ligne.get("message", "")
        if lab.get("type") == "app":  # journal applicatif : seuls comptent les appels MCP
            m = _MCP.search(message)
            if m:
                mcp["mcp_outil" if m.group(1) else "mcp_client"][m.group(1) or m.group(2)] += 1
            continue
        ua, ip = _champ(message, "userAgent"), _champ(message, "clientIP")
        chemin, methode, code = (
            lab.get("path", ""),
            lab.get("method", ""),
            lab.get("statusCode", ""),
        )
        base = chemin.split("?")[0]
        famille, nom = classer(ua, ip, plages)
        total += 1
        familles[famille]["requetes"] += 1
        familles[famille]["ip"].add(ip)
        statuts[(code[:1] or "?") + "xx"] += 1
        ms = _champ(message, "responseTimeMS")
        if ms.isdigit():
            temps.append(int(ms))
        if famille != "navigateurs":
            agents[f"{famille}|{nom}"] += 1
        if famille.startswith("ia_") and not _STATIQUE.search(base):
            pages_ia[base] += 1
        if base.startswith("/mcp"):
            portes[f"/mcp {methode}"] += 1
        elif base in ("/llms.txt", "/robots.txt") or base.startswith("/sitemap"):
            portes[base] += 1
        elif base.endswith(".md"):
            portes["fiches .md"] += 1
        if famille != "navigateurs":
            continue
        if base.endswith((".pdf", ".tex")):
            telechargements[(ip, ua)] += 1
        if "_rsc=" in chemin or base.startswith("/_next/"):
            avec_js.add((ip, ua))
            continue
        # Pages vues : documents HTML seulement (les requêtes _rsc sont surtout des préchargements).
        if methode == "GET" and code.startswith("2") and not _STATIQUE.search(base):
            pages_par[(ip, ua)][base] += 1
    # Un navigateur réel exécute le JS (préchargements) ; un robot déguisé en Chrome, non.
    confirmes = [k for k in pages_par if k in avec_js]
    infos = {k: reseaux.de(k[0]) for k in confirmes} if reseaux else {}
    robots = {k for k, (_, _, asn) in infos.items() if asn in HEBERGEURS}
    humains = [k for k in confirmes if k not in robots]
    for k in humains:
        pages.update(pages_par[k])
        appareils["mobile" if _MOBILE.search(k[1]) else "ordinateur"] += 1
    vues = sum(pages.values())
    operateurs = collections.Counter((n, p, a in HEBERGEURS) for n, p, a in infos.values())
    return {
        "jour": jour,
        "requetes": total,
        "familles": {
            f: {"libelle": LIBELLES[f], "requetes": v["requetes"], "ip": len(v["ip"])}
            for f, v in sorted(familles.items(), key=lambda kv: -kv[1]["requetes"])
        },
        "humains": {
            "visiteurs": len(humains),
            # Navigateurs venus d'hébergeurs, retirés des visiteurs (None sans base des réseaux).
            "robots_hebergeurs": len(robots) if reseaux else None,
            "pages_chargees": vues,
            "visiteurs_plafond": len(pages_par),
            "pages_chargees_plafond": sum(sum(c.values()) for c in pages_par.values()),
            # Ceux des navigateurs confirmés : les robots déguisés aspirent les PDF par milliers.
            "telechargements": sum(
                n for k, n in telechargements.items() if k in avec_js and k not in robots
            ),
            "appareils": dict(appareils),
            "pages": dict(pages.most_common(20)),
            # Visiteurs qui n'ont lu qu'une page : forte part = robots qui exécutent le JS.
            "une_page": sum(1 for k in humains if sum(pages_par[k].values()) == 1),
            # Navigateurs qui exécutent le JavaScript, par réseau ; hébergeurs compris (marqués).
            "reseaux": [
                {"reseau": nom, "pays": pays, "hebergeur": heb, "visiteurs": n}
                for (nom, pays, heb), n in operateurs.most_common(10)
            ],
        },
        "agents": dict(agents.most_common(30)),
        "pages_ia": dict(pages_ia.most_common(15)),
        "mcp": {cle: dict(c.most_common()) for cle, c in mcp.items()},
        "portes_agents": dict(portes),
        "http": dict(statuts),
        "temps_ms": {"p50": _centile(temps, 0.5), "p95": _centile(temps, 0.95)},
    }


def _api(chemin: str, params: dict) -> dict | list:
    cle = os.environ.get("RENDER_API_KEY", "injectee-par-le-proxy")
    url = f"https://api.render.com/v1/{chemin}?{urllib.parse.urlencode(params)}"
    derniere = "?"
    for essai in range(12):
        try:
            requete = urllib.request.Request(url, headers={"Authorization": f"Bearer {cle}"})
            with urllib.request.urlopen(requete, timeout=60) as reponse:
                donnees = json.load(reponse)
                # 30 requêtes par minute : quota épuisé, on attend sa remise à zéro.
                if reponse.headers.get("Ratelimit-Remaining") == "0":
                    time.sleep(_secondes(reponse.headers.get("Ratelimit-Reset"), 60) + 1)
                return donnees
        except urllib.error.HTTPError as e:
            if e.code != 429 and e.code < 500:
                raise
            derniere = f"HTTP {e.code}"
            # Un Retry-After nul relançait aussitôt : 12 refus en quelques secondes.
            time.sleep(
                max(
                    _secondes(e.headers.get("Retry-After")),
                    _secondes(e.headers.get("Ratelimit-Reset")),
                    min(60, 2**essai),
                )
            )
        except (urllib.error.URLError, TimeoutError) as e:  # coupure en cours de lecture
            derniere = type(e).__name__
            time.sleep(min(60, 2**essai))
    raise SystemExit(f"API Render indisponible : {chemin} ({derniere})")


def _secondes(valeur: str | None, defaut: int = 0) -> int:
    try:
        return max(0, int(valeur)) if valeur else defaut
    except ValueError:
        return defaut


def rafraichir_plages(dossier: Path = PLAGES_DIR) -> None:
    dossier.mkdir(exist_ok=True)
    for nom, url in SOURCES_PLAGES.items():
        try:
            with urllib.request.urlopen(url, timeout=30) as reponse:
                contenu = json.load(reponse)
            (dossier / f"{nom}.json").write_text(json.dumps(contenu))
        except (urllib.error.URLError, ValueError) as e:  # on garde la copie précédente
            print(f"plages {nom} non rafraîchies : {e}", file=sys.stderr)


def collecter(jour: str, sortie: Path) -> int:
    """Écrit en JSONL les requêtes du jour (UTC) au service front, puis ses lignes `[mcp]`."""
    debut = dt.datetime.fromisoformat(jour).replace(tzinfo=dt.timezone.utc)
    n = 0
    with sortie.open("w") as f:
        for filtre in ({"type": "request"}, {"type": "app", "text": "[mcp]"}):
            curseur = (debut + dt.timedelta(days=1)).isoformat()
            while True:
                r = _api(
                    "logs",
                    {
                        "ownerId": PROPRIETAIRE,
                        "resource": SERVICE_FRONT,
                        "limit": 100,
                        "direction": "backward",
                        "startTime": debut.isoformat(),
                        "endTime": curseur,
                    }
                    | filtre,
                )
                for ligne in r["logs"]:
                    f.write(json.dumps(ligne) + "\n")
                n += len(r["logs"])
                if not r.get("hasMore"):
                    break
                curseur = r["nextEndTime"]
    return n


TABLES = ("jours", "pages", "agents", "pages_ia", "reseaux", "hebergement")

# Champs numériques d'une ligne hebergement (hors jour / service).
_CHAMPS_HEBERGEMENT = (
    "cpu_moy",
    "cpu_pic",
    "cpu_limite",
    "ram_moy_mo",
    "ram_pic_mo",
    "ram_limite_mo",
    "bande_passante_mo",
    "http_2xx",
    "http_3xx",
    "http_4xx",
    "http_5xx",
    "http_5xx_taux",
    "latence_p50_ms",
    "latence_p95_ms",
    "latence_p99_ms",
    "instances",
    "redemarrages",
    "echecs",
    "oom",
)


def _instant_utc(horodatage: str) -> dt.datetime:
    return dt.datetime.fromisoformat(horodatage.replace("Z", "+00:00")).astimezone(dt.timezone.utc)


def _bornes_jour(jour: str) -> tuple[dt.datetime, dt.datetime]:
    debut = dt.datetime.fromisoformat(jour).replace(tzinfo=dt.timezone.utc)
    return debut, debut + dt.timedelta(days=1)


def _iso_utc(instant: dt.datetime) -> str:
    """Horodatage UTC terminé par Z : l'API Render refuse `+00:00` sur métriques et événements."""
    return instant.astimezone(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _dans_jour(horodatage: str, jour: str) -> bool:
    """Vrai si le point appartient au jour UTC ; le minuit suivant (endTime) est exclu."""
    debut, fin = _bornes_jour(jour)
    instant = _instant_utc(horodatage)
    return debut <= instant < fin


def _etiquette(serie: dict, champ: str) -> str | None:
    for lab in serie.get("labels") or []:
        if isinstance(lab, dict) and lab.get("field") == champ:
            return lab.get("value")
    return None


def points_du_jour(series, jour: str, fusion: str = "max") -> list[tuple[str, float]]:
    """Aplatit les séries Render, garde le jour UTC, fusionne les instances à chaque instant.

    `fusion` : `max` (CPU, RAM, instances, latence : deux instances pendant un
    déploiement, ou plusieurs hôtes / codes HTTP) ou `somme` (bande passante, HTTP).
    """
    if not series:
        return []
    if isinstance(series, dict):
        series = [series]
    par_instant: dict[str, list[float]] = collections.defaultdict(list)
    for serie in series:
        if not isinstance(serie, dict):
            continue
        for point in serie.get("values") or []:
            horodatage, valeur = point.get("timestamp"), point.get("value")
            if horodatage is None or valeur is None or not _dans_jour(horodatage, jour):
                continue
            par_instant[horodatage].append(float(valeur))
    reduire = {"somme": sum, "moyenne": lambda v: sum(v) / len(v)}.get(fusion, max)
    return sorted((horodatage, reduire(vals)) for horodatage, vals in par_instant.items())


def _moyenne(points: list[tuple[str, float]]) -> float | None:
    return sum(v for _, v in points) / len(points) if points else None


def _pic(points: list[tuple[str, float]]) -> float | None:
    return max(v for _, v in points) if points else None


def _somme(points: list[tuple[str, float]]) -> float | None:
    return sum(v for _, v in points) if points else None


def _dernier(points: list[tuple[str, float]]) -> float | None:
    return points[-1][1] if points else None


def _mo(octets: float | None) -> float | None:
    return None if octets is None else octets / OCTETS_PAR_MO


def _ms(secondes: float | None) -> float | None:
    return None if secondes is None else secondes * 1000


def http_du_jour(series, jour: str) -> dict[str, float] | None:
    """Totaux 2xx/3xx/4xx/5xx du jour ; None si la série n'a pas été lue."""
    if series is None:
        return None
    totaux = {"2xx": 0.0, "3xx": 0.0, "4xx": 0.0, "5xx": 0.0}
    if isinstance(series, dict):
        series = [series]
    for serie in series:
        if not isinstance(serie, dict):
            continue
        code = str(_etiquette(serie, "statusCode") or "")
        famille = f"{code[:1]}xx" if code[:1] in "2345" else None
        if not famille:
            continue
        for point in serie.get("values") or []:
            horodatage, valeur = point.get("timestamp"), point.get("value")
            if horodatage is None or valeur is None or not _dans_jour(horodatage, jour):
                continue
            totaux[famille] += float(valeur)
    return totaux


def _texte_details(details) -> str:
    if details is None:
        return ""
    if isinstance(details, str):
        return details.lower()
    return json.dumps(details, ensure_ascii=False).lower()


def _est_oom(evenement: dict) -> bool:
    if evenement.get("type") != "server_failed":
        return False
    texte = _texte_details(evenement.get("details"))
    return "oom" in texte or "out of memory" in texte or "memory" in texte


def ligne_hebergement_nulle(jour: str, service: str) -> dict:
    """Ligne sans métrique : jour, service et repli du forfait, le reste à null."""
    ligne = {"jour": jour, "service": service} | {c: None for c in _CHAMPS_HEBERGEMENT}
    ligne["cpu_limite"] = PLAN_CPU
    ligne["ram_limite_mo"] = PLAN_RAM_MO
    return ligne


def agreger_hebergement(
    jour: str, service: str, mesures: dict, evenements: list[dict] | None
) -> dict:
    """Une ligne (jour, service) à partir de séries déjà lues et des événements du jour.

    Une clé absente ou à None laisse le champ correspondant à null. Les limites
    retombent sur le forfait (0,5 vCPU / 512 Mo) si Render n'en donne pas.
    """
    ligne = ligne_hebergement_nulle(jour, service)
    cpu_moy = points_du_jour(mesures.get("cpu_avg"), jour)
    cpu_max = points_du_jour(mesures.get("cpu_max"), jour)
    ram = points_du_jour(mesures.get("memory"), jour)
    if mesures.get("cpu_avg") is not None:
        ligne["cpu_moy"] = _moyenne(cpu_moy)
    if mesures.get("cpu_max") is not None:
        ligne["cpu_pic"] = _pic(cpu_max)
    if mesures.get("cpu_limit") is not None:
        limite = _dernier(points_du_jour(mesures.get("cpu_limit"), jour))
        if limite is not None:
            ligne["cpu_limite"] = limite
    if mesures.get("memory") is not None:
        ligne["ram_moy_mo"] = _mo(_moyenne(ram))
        ligne["ram_pic_mo"] = _mo(_pic(ram))
    if mesures.get("memory_limit") is not None:
        limite = _dernier(points_du_jour(mesures.get("memory_limit"), jour))
        if limite is not None:
            ligne["ram_limite_mo"] = _mo(limite)
    if mesures.get("bandwidth") is not None:
        ligne["bande_passante_mo"] = _somme(points_du_jour(mesures.get("bandwidth"), jour, "somme"))
        if ligne["bande_passante_mo"] is None:
            ligne["bande_passante_mo"] = 0.0
    http = http_du_jour(mesures.get("http"), jour) if mesures.get("http") is not None else None
    if http is not None:
        ligne["http_2xx"] = http["2xx"]
        ligne["http_3xx"] = http["3xx"]
        ligne["http_4xx"] = http["4xx"]
        ligne["http_5xx"] = http["5xx"]
        total = sum(http.values())
        ligne["http_5xx_taux"] = (http["5xx"] / total) if total else None
    for cle, champ in (
        ("latence_p50", "latence_p50_ms"),
        ("latence_p95", "latence_p95_ms"),
        ("latence_p99", "latence_p99_ms"),
    ):
        if mesures.get(cle) is not None:
            # Render découpe la latence par hôte et par code : à chaque heure on garde
            # le quantile le plus élevé, pour ne pas diluer les pages lentes dans les 3xx.
            ligne[champ] = _ms(_moyenne(points_du_jour(mesures.get(cle), jour, "max")))
    if mesures.get("instances") is not None:
        pic = _pic(points_du_jour(mesures.get("instances"), jour))
        ligne["instances"] = pic
    if evenements is not None:
        du_jour = [e for e in evenements if e.get("timestamp") and _dans_jour(e["timestamp"], jour)]
        ligne["redemarrages"] = sum(1 for e in du_jour if e.get("type") == "server_restarted")
        ligne["echecs"] = sum(1 for e in du_jour if e.get("type") == "server_failed")
        ligne["oom"] = sum(1 for e in du_jour if _est_oom(e))
    return ligne


def fusionner_hebergement(tables: dict | None, lignes: list[dict]) -> dict:
    """Insère des lignes hebergement ; un jour refait remplace ses anciennes lignes."""
    tables = {t: list((tables or {}).get(t) or []) for t in TABLES}
    jours = {x["jour"] for x in lignes}
    tables["hebergement"] = [x for x in tables["hebergement"] if x["jour"] not in jours] + list(
        lignes
    )
    tables["hebergement"].sort(key=lambda x: (x["jour"], x.get("service", "")))
    return tables


_CHAMPS_MESURES = tuple(c for c in _CHAMPS_HEBERGEMENT if c not in ("cpu_limite", "ram_limite_mo"))


def _hebergement_renseigne(ligne: dict) -> bool:
    """Faux si la ligne porte des champs de mesure mais qu'ils sont tous à None."""
    cles = [c for c in _CHAMPS_MESURES if c in ligne]
    return not cles or any(ligne[c] is not None for c in cles)


def jours_hebergement_manquants(
    tables: dict | None, jusqu_a: str, recul: int = RETENTION_METRIQUES
):
    """Jours déjà dans `jours`, dans la rétention des métriques, sans les deux services."""
    if not tables or not tables.get("jours"):
        return []
    fin = dt.date.fromisoformat(jusqu_a)
    debut = fin - dt.timedelta(days=recul - 1)
    presents: dict[str, set[str]] = collections.defaultdict(set)
    for ligne in tables.get("hebergement") or []:
        if _hebergement_renseigne(ligne):
            presents[ligne["jour"]].add(ligne.get("service", ""))
    manquants = []
    for ligne in tables["jours"]:
        jour = ligne["jour"]
        date = dt.date.fromisoformat(jour)
        if debut <= date <= fin and presents[jour] != {"front", "api"}:
            manquants.append(jour)
    return sorted(set(manquants))


class _CleRefusee(Exception):
    """L'API Render a répondu 401 : clé absente ou refusée."""


def _lire_api(chemin: str, params: dict):
    """Lit l'API ; None si l'appel échoue (hors 401, qui remonte)."""
    try:
        return _api(chemin, params)
    except urllib.error.HTTPError as e:
        if e.code == 401:
            raise _CleRefusee from e
        print(f"métrique {chemin} indisponible : HTTP {e.code}", file=sys.stderr)
        return None
    except (SystemExit, urllib.error.URLError, TimeoutError, ValueError, json.JSONDecodeError) as e:
        print(f"métrique {chemin} indisponible : {e}", file=sys.stderr)
        return None


def _params_metrique(service_id: str, jour: str, **extra) -> dict:
    debut, fin = _bornes_jour(jour)
    return {
        "resource": service_id,
        "startTime": _iso_utc(debut),
        "endTime": _iso_utc(fin),
        "resolutionSeconds": 3600,
    } | extra


def _collecter_evenements(service_id: str, jour: str) -> list[dict] | None:
    debut, fin = _bornes_jour(jour)
    params: dict = {
        "startTime": _iso_utc(debut),
        "endTime": _iso_utc(fin),
        "limit": 100,
    }
    evenements: list[dict] = []
    vus: set[str] = set()
    while True:
        page = _lire_api(f"services/{service_id}/events", params)
        if page is None:
            return evenements if evenements else None
        if not isinstance(page, list) or not page:
            break
        for item in page:
            evenements.append(item.get("event") or item)
        if len(page) < 100:
            break
        curseur = page[-1].get("cursor")
        if not curseur or curseur in vus:
            break
        vus.add(curseur)
        params = params | {"cursor": curseur}
    return evenements


def _collecter_mesures(service_id: str, jour: str) -> dict:
    """Séries d'un service-jour ; une métrique en échec reste à None."""
    lectures = {
        "cpu_avg": ("metrics/cpu", {"aggregationMethod": "AVG"}),
        "cpu_max": ("metrics/cpu", {"aggregationMethod": "MAX"}),
        "cpu_limit": ("metrics/cpu-limit", {}),
        "memory": ("metrics/memory", {}),
        "memory_limit": ("metrics/memory-limit", {}),
        "bandwidth": ("metrics/bandwidth", {}),
        "http": ("metrics/http-requests", {"aggregateBy": "statusCode"}),
        "latence_p50": ("metrics/http-latency", {"quantile": 0.5}),
        "latence_p95": ("metrics/http-latency", {"quantile": 0.95}),
        "latence_p99": ("metrics/http-latency", {"quantile": 0.99}),
        "instances": ("metrics/instance-count", {}),
    }
    mesures = {}
    for cle, (chemin, extra) in lectures.items():
        mesures[cle] = _lire_api(chemin, _params_metrique(service_id, jour, **extra))
    return mesures


def collecter_hebergement(jour: str) -> list[dict]:
    """Deux lignes (front, api) pour un jour UTC. Sans clé valide, métriques à null."""
    lignes = []
    try:
        for service, (service_id, _) in SERVICES_HEBERGEMENT.items():
            mesures = _collecter_mesures(service_id, jour)
            evenements = _collecter_evenements(service_id, jour)
            lignes.append(agreger_hebergement(jour, service, mesures, evenements))
    except _CleRefusee:
        print(
            "RENDER_API_KEY absente ou refusée : métriques d'hébergement non collectées",
            file=sys.stderr,
        )
        return [ligne_hebergement_nulle(jour, service) for service in SERVICES_HEBERGEMENT]
    return lignes


def _jours_demandes(jour: str | None, depuis: str | None, jusqu_a: str | None) -> list[str]:
    if jour:
        return [jour]
    if not depuis or not jusqu_a:
        raise SystemExit("hebergement : indiquer --jour, ou --depuis et --jusqu-a")
    d0, d1 = dt.date.fromisoformat(depuis), dt.date.fromisoformat(jusqu_a)
    if d0 > d1:
        d0, d1 = d1, d0
    return [(d0 + dt.timedelta(n)).isoformat() for n in range((d1 - d0).days + 1)]


def lignes_tableau(resume: dict) -> dict[str, list[dict]]:
    """Lignes des quatre tables du tableau de bord pour un résumé quotidien."""
    j, h, portes = resume["jour"], resume["humains"], resume["portes_agents"]
    ligne = {
        "jour": j,
        "requetes": resume["requetes"],
        "visiteurs": h["visiteurs"],
        "pages_chargees": h["pages_chargees"],
        "visiteurs_plafond": h["visiteurs_plafond"],
        "telechargements": h["telechargements"],
        "visiteurs_une_page": h.get("une_page"),
        "robots_hebergeurs": h.get("robots_hebergeurs"),
        "mobile": h["appareils"].get("mobile", 0),
        "ordinateur": h["appareils"].get("ordinateur", 0),
        "mcp": sum(n for k, n in portes.items() if k.startswith("/mcp")),
        "mcp_outils_appeles": sum(resume.get("mcp", {}).get("mcp_outil", {}).values()),
        "llms_txt": portes.get("/llms.txt", 0),
        "fiches_md": portes.get("fiches .md", 0),
        "http_4xx": resume["http"].get("4xx", 0),
        "http_5xx": resume["http"].get("5xx", 0),
        "temps_p50_ms": resume["temps_ms"]["p50"],
        "temps_p95_ms": resume["temps_ms"]["p95"],
    } | {f: resume["familles"].get(f, {}).get("requetes", 0) for f in LIBELLES}
    agents = []
    for cle, n in resume["agents"].items():
        famille, nom = cle.split("|", 1)
        agents.append(
            {
                "jour": j,
                "famille": famille,
                "libelle": LIBELLES[famille],
                "agent": nom,
                "requetes": n,
            }
        )
    for famille, compte in resume.get("mcp", {}).items():
        for nom, n in compte.items():
            agents.append(
                {
                    "jour": j,
                    "famille": famille,
                    "libelle": MCP_LIBELLES[famille],
                    "agent": nom,
                    "requetes": n,
                }
            )
    return {
        "jours": [ligne],
        "pages": [{"jour": j, "page": p, "vues": n} for p, n in h["pages"].items()],
        "agents": agents,
        "pages_ia": [{"jour": j, "page": p, "requetes": n} for p, n in resume["pages_ia"].items()],
        "reseaux": [{"jour": j} | r for r in h.get("reseaux", [])],
    }


def construire_tableau(resumes: list[dict], base: dict[str, list[dict]] | None = None) -> dict:
    """Fusionne des résumés quotidiens dans les tables ; un jour refait remplace l'ancien.

    Un résumé d'audience sans clé `hebergement` conserve les lignes d'hébergement déjà
    présentes. Un résumé qui porte `hebergement` remplace les lignes de ce jour.
    Un ancien tableau sans table `hebergement` est lu comme une liste vide.
    """
    jours = {r["jour"] for r in resumes}
    base = base or {}
    tables = {
        t: [x for x in base.get(t, []) if x["jour"] not in jours]
        for t in TABLES
        if t != "hebergement"
    }
    jours_heb = {r["jour"] for r in resumes if "hebergement" in r}
    tables["hebergement"] = [
        x for x in (base.get("hebergement") or []) if x["jour"] not in jours_heb
    ]
    for resume in resumes:
        for t, lignes in lignes_tableau(resume).items():
            tables[t].extend(lignes)
        if "hebergement" in resume:
            tables["hebergement"].extend(resume["hebergement"])
    for t in TABLES:
        if t == "hebergement":
            tables[t].sort(key=lambda x: (x["jour"], x.get("service", "")))
        else:
            tables[t].sort(key=lambda x: x["jour"])
    return tables


def jours_a_collecter(tables: dict | None, hier: str, recul: int = 13) -> list[str]:
    """Jours après le dernier du tableau jusqu'à `hier`, dans la rétention de Render."""
    fin = dt.date.fromisoformat(hier)
    debut = fin - dt.timedelta(days=recul - 1)
    if tables and tables.get("jours"):
        debut = max(debut, dt.date.fromisoformat(tables["jours"][-1]["jour"]) + dt.timedelta(1))
    return [(debut + dt.timedelta(n)).isoformat() for n in range((fin - debut).days + 1)]


def main(argv=None) -> None:
    parseur = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sous = parseur.add_subparsers(dest="commande", required=True)
    c = sous.add_parser("collecte")
    c.add_argument("--jour", required=True, help="AAAA-MM-JJ (UTC)")
    c.add_argument("--sortie", type=Path, required=True)
    a = sous.add_parser("agrege")
    a.add_argument("journal", type=Path)
    a.add_argument("--jour")
    a.add_argument("--asn", type=Path, help=f"base ip2asn ({ASN_URL}) : visiteurs par réseau")
    t = sous.add_parser("tableau", help="tables du tableau de bord (JSON) depuis des résumés")
    t.add_argument("resumes", type=Path, nargs="+", help="résumés JSON produits par `agrege`")
    t.add_argument("--base", type=Path, help="tables actuelles (dossier ou .json), à compléter")
    t.add_argument("--sortie", type=Path, required=True, help="dossier, ou fichier .json unique")
    m = sous.add_parser("manquants", help="jours à collecter pour compléter un tableau .json")
    m.add_argument("--base", type=Path, required=True)
    m.add_argument("--jusqu-a", required=True, help="dernier jour voulu (AAAA-MM-JJ)")
    h = sous.add_parser("hebergement", help="métriques Render CPU/RAM d'un jour ou d'une plage")
    h.add_argument("--jour", help="AAAA-MM-JJ (UTC)")
    h.add_argument("--depuis", help="premier jour d'une plage (AAAA-MM-JJ)")
    h.add_argument("--jusqu-a", help="dernier jour d'une plage (AAAA-MM-JJ)")
    h.add_argument("--sortie", type=Path, help="fichier JSON (défaut : stdout)")
    h.add_argument("--base", type=Path, help="tableau.json à compléter (fusion des lignes)")
    hm = sous.add_parser(
        "hebergement-manquants", help="jours d'audience sans métriques d'hébergement"
    )
    hm.add_argument("--base", type=Path, required=True)
    hm.add_argument("--jusqu-a", required=True, help="dernier jour voulu (AAAA-MM-JJ)")
    args = parseur.parse_args(argv)
    if args.commande == "manquants":
        tables = json.loads(args.base.read_text()) if args.base.exists() else None
        print(*jours_a_collecter(tables, args.jusqu_a), sep="\n")
    elif args.commande == "hebergement-manquants":
        tables = json.loads(args.base.read_text()) if args.base.exists() else None
        print(*jours_hebergement_manquants(tables, args.jusqu_a), sep="\n")
    elif args.commande == "hebergement":
        lignes = []
        for jour in _jours_demandes(args.jour, args.depuis, args.jusqu_a):
            lignes.extend(collecter_hebergement(jour))
        if args.base:
            tables = json.loads(args.base.read_text()) if args.base.exists() else {}
            tables = fusionner_hebergement(tables, lignes)
            cible = args.sortie or args.base
            cible.write_text(json.dumps(tables, ensure_ascii=False))
            print({nom: len(tables.get(nom, [])) for nom in TABLES}, file=sys.stderr)
        else:
            texte = json.dumps(lignes, ensure_ascii=False)
            if args.sortie:
                args.sortie.write_text(texte)
            else:
                print(texte)
    elif args.commande == "collecte":
        rafraichir_plages()
        print(collecter(args.jour, args.sortie), "requêtes", file=sys.stderr)
    elif args.commande == "tableau":
        base = None
        # Un fichier .json réunit les quatre tables (page /statistiques) ; sinon un dossier.
        if args.base and args.base.suffix == ".json":
            base = json.loads(args.base.read_text()) if args.base.exists() else None
        elif args.base:
            base = {
                t: json.loads((args.base / f"{t}.json").read_text())
                for t in TABLES
                if (args.base / f"{t}.json").exists()
            }
        tables = construire_tableau([json.loads(p.read_text()) for p in args.resumes], base)
        if args.sortie.suffix == ".json":
            args.sortie.write_text(json.dumps(tables, ensure_ascii=False))
        else:
            args.sortie.mkdir(parents=True, exist_ok=True)
            for nom, lignes in tables.items():
                (args.sortie / f"{nom}.json").write_text(json.dumps(lignes, ensure_ascii=False))
        print({nom: len(lignes) for nom, lignes in tables.items()}, file=sys.stderr)
    else:
        with args.journal.open() as f:
            reseaux = Reseaux.lire(args.asn) if args.asn else None
            resume = agreger((json.loads(x) for x in f), charger_plages(), args.jour, reseaux)
        json.dump(resume, sys.stdout, ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
