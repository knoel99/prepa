"""Collecte horaire des métriques matérielles Render (séries temporelles 5 min et 1 h).

Produit le fichier JSON `audience/metriques.json` déposé sur R2 par le workflow
`.github/workflows/metriques-render.yml` et servi par `/api/catalog/hebergement/`
pour les graphiques temps réel de `/statistiques`.

Sécurité :
- La clé `RENDER_API_KEY` reste confinée aux secrets GitHub Actions (jamais sur le front/API).
- Aucun identifiant interne Render (`srv-...`, `dpg-...`), aucun ID d'instance et aucun
  détail textuel brut d'événement n'est écrit dans la sortie JSON publique.
"""

from __future__ import annotations

import argparse
import collections
import datetime as dt
import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

API_RENDER = "https://api.render.com/v1"
OCTETS_PAR_MO = 1_048_576

PAS_FIN_S = 300  # 5 minutes
PAS_HORAIRE_S = 3600  # 1 heure
RETENTION_FIN_H = 48  # 48 h en pas de 5 min (≤ 576 points/service)
RETENTION_HORAIRE_J = 90  # 90 jours en pas d'1 h (≤ 2 160 points/service)
RETENTION_EVENEMENTS_J = 90

# Identifiants Render utilisés uniquement pour interroger l'API, jamais écrits dans la sortie.
SERVICES = {
    "front": {
        "id": "srv-d971heks728c738gva70",
        "nom": "bellecopie-front",
        "genre": "web",
        "limites_defaut": {"cpu": 0.5, "ram_mo": 512.0},
    },
    "api": {
        "id": "srv-d971hbss728c738gv6e0",
        "nom": "bellecopie-api",
        "genre": "web",
        "limites_defaut": {"cpu": 0.5, "ram_mo": 512.0},
    },
    "db": {
        "id": "dpg-davuuim7bikc73fi7sb0-a",
        "nom": "bellecopie-db",
        "genre": "postgres",
        "limites_defaut": {"cpu": 0.1, "ram_mo": 256.0, "disque_mo": 1024.0, "connexions": 100},
    },
}

TYPES_EVENEMENTS_AUTORISES = frozenset({"deploy", "restart", "oom"})


class CleRefusee(Exception):
    """L'API Render a répondu 401 : clé absente ou refusée."""


def _iso_utc(instant: dt.datetime) -> str:
    return instant.astimezone(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _instant_utc(horodatage: str) -> dt.datetime:
    return dt.datetime.fromisoformat(horodatage.replace("Z", "+00:00")).astimezone(dt.timezone.utc)


def aligner_instant(instant: dt.datetime, pas_s: int) -> dt.datetime:
    """Aligne un instant UTC sur le multiple inférieur de `pas_s` (grille stable sans doublon)."""
    utc = instant.astimezone(dt.timezone.utc)
    ts = int(utc.timestamp())
    return dt.datetime.fromtimestamp(ts - (ts % pas_s), tz=dt.timezone.utc)


def _arrondi(valeur: float | None, decimales: int) -> float | None:
    return None if valeur is None else round(valeur, decimales)


def _entier(valeur: float | None) -> int | None:
    return None if valeur is None else int(round(valeur))


def _mo(octets: float | None) -> float | None:
    return None if octets is None else round(octets / OCTETS_PAR_MO, 1)


def _ms(secondes: float | None) -> float | None:
    return None if secondes is None else round(secondes * 1000.0, 1)


def _etiquette(serie: dict, champ: str) -> str | None:
    for lab in serie.get("labels") or []:
        if isinstance(lab, dict) and lab.get("field") == champ:
            return lab.get("value")
    return None


def _secondes(valeur: str | None, defaut: int = 0) -> int:
    try:
        return max(0, int(valeur)) if valeur else defaut
    except ValueError:
        return defaut


def _api(chemin: str, params: dict) -> object:
    """Appel GET vers l'API Render avec reprise sur 429 / 5xx."""
    cle = os.environ.get("RENDER_API_KEY", "").strip()
    if not cle:
        raise CleRefusee("RENDER_API_KEY absente")
    qs = urllib.parse.urlencode(params)
    url = f"{API_RENDER}/{chemin}?{qs}" if qs else f"{API_RENDER}/{chemin}"
    req = urllib.request.Request(
        url,
        headers={"Authorization": f"Bearer {cle}", "Accept": "application/json"},
    )
    derniere = "erreur inconnue"
    for essai in range(5):
        try:
            with urllib.request.urlopen(req, timeout=30) as rep:
                return json.load(rep)
        except urllib.error.HTTPError as e:
            if e.code == 401:
                raise CleRefusee("HTTP 401") from e
            if e.code == 429 or e.code >= 500:
                derniere = f"HTTP {e.code}"
                attente = _secondes(e.headers.get("Retry-After"), min(30, 2**essai))
                time.sleep(min(60, max(1, attente)))
                continue
            raise
        except (urllib.error.URLError, TimeoutError) as e:
            derniere = type(e).__name__
            time.sleep(min(30, 2**essai))
    raise RuntimeError(f"API Render indisponible : {chemin} ({derniere})")


def _lire_api(chemin: str, params: dict):
    try:
        return _api(chemin, params)
    except CleRefusee:
        raise
    except (urllib.error.HTTPError, RuntimeError, ValueError, json.JSONDecodeError) as e:
        print(f"métrique {chemin} indisponible : {e}", file=sys.stderr)
        return None


def aplatir_series(series, pas_s: int, fusion: str = "max") -> dict[str, float]:
    """Fusionne les séries Render par horodatage aligné sur `pas_s`.

    Ne conserve aucune étiquette d'instance ou d'hôte.
    """
    if not series:
        return {}
    if isinstance(series, dict):
        series = [series]
    par_instant: dict[str, list[float]] = collections.defaultdict(list)
    for serie in series:
        if not isinstance(serie, dict):
            continue
        for point in serie.get("values") or []:
            horodatage, valeur = point.get("timestamp"), point.get("value")
            if horodatage is None or valeur is None:
                continue
            try:
                cle_t = _iso_utc(aligner_instant(_instant_utc(horodatage), pas_s))
                par_instant[cle_t].append(float(valeur))
            except (ValueError, TypeError):
                continue
    reduire = {"somme": sum, "moyenne": lambda v: sum(v) / len(v)}.get(fusion, max)
    return {t: reduire(vals) for t, vals in par_instant.items()}


def aplatir_http(series, pas_s: int) -> dict[str, tuple[float, float]]:
    """Somme par pas `(total_requetes, total_5xx)` à partir des séries groupées par `statusCode`."""
    if not series:
        return {}
    if isinstance(series, dict):
        series = [series]
    totaux: dict[str, list[float]] = collections.defaultdict(lambda: [0.0, 0.0])
    for serie in series:
        if not isinstance(serie, dict):
            continue
        code = str(_etiquette(serie, "statusCode") or "")
        est_5xx = code.startswith("5")
        for point in serie.get("values") or []:
            horodatage, valeur = point.get("timestamp"), point.get("value")
            if horodatage is None or valeur is None:
                continue
            try:
                cle_t = _iso_utc(aligner_instant(_instant_utc(horodatage), pas_s))
                val = float(valeur)
            except (ValueError, TypeError):
                continue
            totaux[cle_t][0] += val
            if est_5xx:
                totaux[cle_t][1] += val
    return {t: (v[0], v[1]) for t, v in totaux.items()}


def construire_points_web(mesures: dict, pas_s: int, avec_pics: bool = False) -> list[dict]:
    """Assemble des points temporels compacts pour un service web (`front` ou `api`)."""
    cpu = aplatir_series(mesures.get("cpu_avg"), pas_s, "max")
    cpu_pic = aplatir_series(mesures.get("cpu_max"), pas_s, "max") if avec_pics else {}
    ram = aplatir_series(mesures.get("memory"), pas_s, "max")
    ram_pic = aplatir_series(mesures.get("memory_max"), pas_s, "max") if avec_pics else {}
    rss = aplatir_series(mesures.get("memory_rss"), pas_s, "max")
    http = aplatir_http(mesures.get("http"), pas_s)
    p95 = aplatir_series(mesures.get("latence_p95"), pas_s, "max")

    instants = sorted({*cpu, *cpu_pic, *ram, *ram_pic, *rss, *http, *p95})
    points: list[dict] = []
    for t in instants:
        pt: dict = {"t": t}
        if t in cpu:
            pt["cpu"] = _arrondi(cpu[t], 4)
        if avec_pics and t in cpu_pic:
            pt["cpu_pic"] = _arrondi(cpu_pic[t], 4)
        if t in ram:
            pt["ram_mo"] = _mo(ram[t])
        if avec_pics and t in ram_pic:
            pt["ram_pic_mo"] = _mo(ram_pic[t])
        if t in rss:
            pt["rss_mo"] = _mo(rss[t])
        if t in http:
            total, err5 = http[t]
            pt["http"] = _entier(total)
            pt["http_5xx"] = _entier(err5)
        if t in p95:
            pt["p95_ms"] = _ms(p95[t])
        if len(pt) > 1:
            points.append(pt)
    return points


def construire_points_db(mesures: dict, pas_s: int, avec_pics: bool = False) -> list[dict]:
    """Assemble des points temporels compacts pour `bellecopie-db` (PostgreSQL)."""
    cpu = aplatir_series(mesures.get("cpu_avg"), pas_s, "max")
    cpu_pic = aplatir_series(mesures.get("cpu_max"), pas_s, "max") if avec_pics else {}
    ram = aplatir_series(mesures.get("memory"), pas_s, "max")
    disque = aplatir_series(mesures.get("disk_usage"), pas_s, "max")
    connexions = aplatir_series(mesures.get("active_connections"), pas_s, "max")

    instants = sorted({*cpu, *cpu_pic, *ram, *disque, *connexions})
    points: list[dict] = []
    for t in instants:
        pt: dict = {"t": t}
        if t in cpu:
            pt["cpu"] = _arrondi(cpu[t], 4)
        if avec_pics and t in cpu_pic:
            pt["cpu_pic"] = _arrondi(cpu_pic[t], 4)
        if t in ram:
            pt["ram_mo"] = _mo(ram[t])
        if t in disque:
            pt["disque_mo"] = _mo(disque[t])
        if t in connexions:
            pt["connexions"] = _entier(connexions[t])
        if len(pt) > 1:
            points.append(pt)
    return points


def _texte_details(details) -> str:
    if details is None:
        return ""
    if isinstance(details, str):
        return details.lower()
    return json.dumps(details, ensure_ascii=False).lower()


def filtrer_evenements(bruts: list[dict] | None) -> list[dict]:
    """Convertit les événements Render en liste blanche `{t, type}` sans texte libre ni ID."""
    if not bruts:
        return []
    vus: set[tuple[str, str]] = set()
    sortie: list[dict] = []
    for item in bruts:
        ev = item.get("event") if isinstance(item, dict) and "event" in item else item
        if not isinstance(ev, dict):
            continue
        ts = ev.get("timestamp")
        kind = ev.get("type")
        if not isinstance(ts, str) or not isinstance(kind, str):
            continue
        try:
            t_norm = _iso_utc(_instant_utc(ts))
        except ValueError:
            continue
        details = ev.get("details")
        categorie: str | None = None
        if kind == "deploy_ended":
            statut = (
                str(details.get("status") or details.get("deployStatus") or "").lower()
                if isinstance(details, dict)
                else ""
            )
            if statut in ("", "succeeded", "live"):
                categorie = "deploy"
        elif kind == "server_failed":
            texte = _texte_details(details)
            categorie = (
                "oom"
                if ("oom" in texte or "out of memory" in texte or "memory" in texte)
                else "restart"
            )
        elif kind == "server_restarted":
            categorie = "restart"
        if categorie and (t_norm, categorie) not in vus:
            vus.add((t_norm, categorie))
            sortie.append({"t": t_norm, "type": categorie})
    sortie.sort(key=lambda e: (e["t"], e["type"]))
    return sortie


def fusionner_points(anciens: list[dict], nouveaux: list[dict], coupure: dt.datetime) -> list[dict]:
    """Fusionne deux listes de points par horodatage `t` et purge avant `coupure`."""
    par_t: dict[str, dict] = {}
    for source in (anciens, nouveaux):
        for pt in source:
            t = pt.get("t")
            if not isinstance(t, str):
                continue
            try:
                if _instant_utc(t) < coupure:
                    continue
            except ValueError:
                continue
            existant = par_t.get(t)
            par_t[t] = {**existant, **pt} if existant else dict(pt)
    return [par_t[t] for t in sorted(par_t)]


def fusionner_evenements(
    anciens: list[dict], nouveaux: list[dict], coupure: dt.datetime
) -> list[dict]:
    """Déduplique les événements `{t, type}` (liste blanche stricte) et purge avant `coupure`."""
    vus: set[tuple[str, str]] = set()
    sortie: list[dict] = []
    for source in (anciens, nouveaux):
        for ev in source:
            t, typ = ev.get("t"), ev.get("type")
            if not isinstance(t, str) or typ not in TYPES_EVENEMENTS_AUTORISES:
                continue
            try:
                if _instant_utc(t) < coupure:
                    continue
            except ValueError:
                continue
            if (t, typ) not in vus:
                vus.add((t, typ))
                sortie.append({"t": t, "type": typ})
    sortie.sort(key=lambda e: (e["t"], e["type"]))
    return sortie


def _collecter_mesures_plage(
    service_id: str, genre: str, debut: dt.datetime, fin: dt.datetime, pas_s: int, avec_pics: bool
) -> dict:
    base = {
        "resource": service_id,
        "startTime": _iso_utc(debut),
        "endTime": _iso_utc(fin),
        "resolutionSeconds": pas_s,
    }
    if genre == "web":
        lectures = {
            "cpu_avg": ("metrics/cpu", {"aggregationMethod": "AVG"}),
            "memory": ("metrics/memory", {"aggregationMethod": "AVG"}),
            "memory_rss": ("metrics/memory-rss", {"aggregationMethod": "AVG"}),
            "http": ("metrics/http-requests", {"aggregateBy": "statusCode"}),
            "latence_p95": ("metrics/http-latency", {"quantile": 0.95}),
        }
        if avec_pics:
            lectures["cpu_max"] = ("metrics/cpu", {"aggregationMethod": "MAX"})
            lectures["memory_max"] = ("metrics/memory", {"aggregationMethod": "MAX"})
    else:
        lectures = {
            "cpu_avg": ("metrics/cpu", {"aggregationMethod": "AVG"}),
            "memory": ("metrics/memory", {}),
            "disk_usage": ("metrics/disk-usage", {}),
            "active_connections": ("metrics/active-connections", {}),
        }
        if avec_pics:
            lectures["cpu_max"] = ("metrics/cpu", {"aggregationMethod": "MAX"})
    return {cle: _lire_api(chemin, base | extra) for cle, (chemin, extra) in lectures.items()}


def _collecter_limites(service_id: str, genre: str, fin: dt.datetime, defaut: dict) -> dict:
    limites = dict(defaut)
    debut = fin - dt.timedelta(hours=2)
    base = {
        "resource": service_id,
        "startTime": _iso_utc(debut),
        "endTime": _iso_utc(fin),
        "resolutionSeconds": 3600,
    }
    cpu_lim = aplatir_series(_lire_api("metrics/cpu-limit", base), 3600, "max")
    if cpu_lim:
        limites["cpu"] = _arrondi(cpu_lim[max(cpu_lim)], 3)
    ram_lim = aplatir_series(_lire_api("metrics/memory-limit", base), 3600, "max")
    if ram_lim:
        limites["ram_mo"] = _mo(ram_lim[max(ram_lim)])
    if genre == "postgres":
        disque_cap = aplatir_series(_lire_api("metrics/disk-capacity", base), 3600, "max")
        if disque_cap:
            limites["disque_mo"] = _mo(disque_cap[max(disque_cap)])
    return limites


def _collecter_evenements_plage(
    service_id: str, debut: dt.datetime, fin: dt.datetime
) -> list[dict]:
    params: dict = {
        "startTime": _iso_utc(debut),
        "endTime": _iso_utc(fin),
        "limit": 100,
    }
    bruts: list[dict] = []
    vus: set[str] = set()
    for _ in range(10):
        page = _lire_api(f"services/{service_id}/events", params)
        if not isinstance(page, list) or not page:
            break
        bruts.extend(page)
        if len(page) < 100:
            break
        curseur = page[-1].get("cursor") if isinstance(page[-1], dict) else None
        if not curseur or curseur in vus:
            break
        vus.add(curseur)
        params = params | {"cursor": curseur}
    return filtrer_evenements(bruts)


def collecter_metriques(
    base: dict | None = None,
    *,
    heures_fin: int = 6,
    heures_horaire: int = 48,
    maintenant: dt.datetime | None = None,
) -> dict:
    """Met à jour le document `metriques.json` en fusionnant la fenêtre glissante Render."""
    now = (maintenant or dt.datetime.now(dt.timezone.utc)).astimezone(dt.timezone.utc)
    fin_5m = aligner_instant(now, PAS_FIN_S)
    fin_1h = aligner_instant(now, PAS_HORAIRE_S)
    debut_5m = fin_5m - dt.timedelta(hours=heures_fin)
    debut_1h = fin_1h - dt.timedelta(hours=heures_horaire)
    coupure_fin = fin_5m - dt.timedelta(hours=RETENTION_FIN_H)
    coupure_horaire = fin_1h - dt.timedelta(days=RETENTION_HORAIRE_J)
    coupure_ev = now - dt.timedelta(days=RETENTION_EVENEMENTS_J)

    anciens_services = (base or {}).get("services") or {}
    services_out: dict[str, dict] = {}

    for cle, cfg in SERVICES.items():
        sid = cfg["id"]
        genre = cfg["genre"]
        ancien = anciens_services.get(cle) or {}

        mesures_5m = _collecter_mesures_plage(sid, genre, debut_5m, fin_5m, PAS_FIN_S, False)
        mesures_1h = _collecter_mesures_plage(sid, genre, debut_1h, fin_1h, PAS_HORAIRE_S, True)
        if genre == "web":
            pts_fin = construire_points_web(mesures_5m, PAS_FIN_S, avec_pics=False)
            pts_1h = construire_points_web(mesures_1h, PAS_HORAIRE_S, avec_pics=True)
            ev_nouveaux = _collecter_evenements_plage(sid, debut_1h, now)
        else:
            pts_fin = construire_points_db(mesures_5m, PAS_FIN_S, avec_pics=False)
            pts_1h = construire_points_db(mesures_1h, PAS_HORAIRE_S, avec_pics=True)
            ev_nouveaux = []

        limites = _collecter_limites(sid, genre, fin_1h, cfg["limites_defaut"])

        services_out[cle] = {
            "nom": cfg["nom"],
            "limites": limites,
            "fin": fusionner_points(ancien.get("fin") or [], pts_fin, coupure_fin),
            "horaire": fusionner_points(ancien.get("horaire") or [], pts_1h, coupure_horaire),
            "evenements": fusionner_evenements(
                ancien.get("evenements") or [], ev_nouveaux, coupure_ev
            ),
        }

    return {
        "version": 1,
        "genere_le": _iso_utc(now),
        "services": services_out,
    }


def main(argv: list[str] | None = None) -> None:
    parseur = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parseur.add_argument("--base", type=Path, help="fichier metriques.json existant à fusionner")
    parseur.add_argument("--sortie", type=Path, required=True, help="fichier JSON de sortie")
    parseur.add_argument(
        "--heures-fin",
        type=int,
        default=6,
        help="fenêtre glissante en heures au pas de 5 min (défaut : 6 ; 48 en rattrapage)",
    )
    parseur.add_argument(
        "--heures-horaire",
        type=int,
        default=48,
        help="fenêtre glissante en heures au pas d'1 h (défaut : 48 ; 720 en rattrapage)",
    )
    args = parseur.parse_args(argv)

    base = None
    if args.base and args.base.exists():
        base = json.loads(args.base.read_text(encoding="utf-8"))

    resultat = collecter_metriques(
        base,
        heures_fin=max(1, min(RETENTION_FIN_H, args.heures_fin)),
        heures_horaire=max(1, min(RETENTION_HORAIRE_J * 24, args.heures_horaire)),
    )
    args.sortie.parent.mkdir(parents=True, exist_ok=True)
    args.sortie.write_text(
        json.dumps(resultat, ensure_ascii=False, separators=(",", ":")),
        encoding="utf-8",
    )
    resume = {
        k: {"fin": len(v["fin"]), "horaire": len(v["horaire"]), "ev": len(v["evenements"])}
        for k, v in resultat["services"].items()
    }
    print(f"Métriques Render écrites : {resume}", file=sys.stderr)


if __name__ == "__main__":
    main()
