"""Tests hors ligne du classement et de l'agrégation de scripts/audience.py."""

import importlib.util
import ipaddress
import json
import sys
from pathlib import Path

_SPEC = importlib.util.spec_from_file_location(
    "audience", Path(__file__).parents[1] / "scripts" / "audience.py"
)
audience = importlib.util.module_from_spec(_SPEC)
sys.modules["audience"] = audience
_SPEC.loader.exec_module(audience)

CHROME = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/159.0.0.0 Safari/537.36"
)
PLAGES = [(ipaddress.ip_network("192.0.2.0/24"), "chatgpt-user")]


def _ligne(chemin, ua, ip="203.0.113.1", code="200", jour="2026-12-19"):
    return {
        "timestamp": f"{jour}T10:00:00Z",
        "labels": [
            {"name": "path", "value": chemin},
            {"name": "method", "value": "GET"},
            {"name": "statusCode", "value": code},
        ],
        "message": f'clientIP="{ip}" responseTimeMS=40 userAgent="{ua}"',
    }


def test_classer():
    gptbot = "Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko; compatible; GPTBot/1.4)"
    assert audience.classer(gptbot, "1.1.1.1", PLAGES) == ("ia_entrainement", "GPTBot")
    assert audience.classer("Claude-User/1.0", "1.1.1.1", PLAGES)[0] == "ia_utilisateur"
    assert audience.classer(CHROME, "192.0.2.7", PLAGES) == ("ia_navigateur", "chatgpt-user")
    assert audience.classer(CHROME, "198.51.100.1", PLAGES) == ("navigateurs", "navigateur")
    assert audience.classer("", "1.1.1.1", PLAGES)[0] == "scripts"


def test_agreger_distingue_navigateurs_reels_et_robots_deguises():
    lignes = [
        _ligne("/epreuves/x", CHROME),  # vrai navigateur : HTML puis préchargement
        _ligne("/epreuves/y?_rsc=abc", CHROME),
        _ligne("/epreuves/z", CHROME, ip="203.0.113.2"),  # HTML seul : robot déguisé
        _ligne("/mcp", "node"),
        _ligne("/epreuves/x.md", "GPTBot/1.4"),
        _ligne("/epreuves/x", CHROME, jour="2026-12-18"),  # hors du jour demandé
        _ligne("/api/catalog/documents/a/sujet.pdf", CHROME),
        _ligne("/api/catalog/documents/b/sujet.pdf", CHROME, ip="203.0.113.2"),
    ]
    r = audience.agreger(lignes, PLAGES, "2026-12-19")
    assert r["requetes"] == 7
    assert r["humains"]["telechargements"] == 1  # le robot déguisé ne compte pas
    assert r["humains"]["visiteurs"] == 1
    assert r["humains"]["pages"] == {"/epreuves/x": 1}
    assert r["humains"]["visiteurs_plafond"] == 2
    assert r["portes_agents"] == {"/mcp GET": 1, "fiches .md": 1}
    assert r["temps_ms"] == {"p50": 40, "p95": 40}
    assert "203.0.113" not in str(r)  # aucune IP en sortie


def test_construire_tableau_remplace_un_jour_refait():
    r = audience.agreger(
        [_ligne("/epreuves/x", CHROME), _ligne("/x?_rsc=1", CHROME)], PLAGES, "2026-12-19"
    )
    base = audience.construire_tableau([r])
    assert base["jours"][0]["visiteurs"] == 1 and base["jours"][0]["navigateurs"] == 2
    r2 = dict(r, jour="2026-12-20")
    tables = audience.construire_tableau([r2, r], base)
    assert [x["jour"] for x in tables["jours"]] == ["2026-12-19", "2026-12-20"]
    assert tables["pages"] == [
        {"jour": "2026-12-19", "page": "/epreuves/x", "vues": 1},
        {"jour": "2026-12-20", "page": "/epreuves/x", "vues": 1},
    ]


def test_agreger_compte_les_appels_mcp_sans_les_compter_comme_requetes():
    app = {
        "timestamp": "2026-12-19T10:00:00Z",
        "labels": [{"name": "type", "value": "app"}],
        "message": "[mcp] tools/call outil=lire_corrige",
    }
    init = dict(app, message="[mcp] initialize client=claude-ai")
    r = audience.agreger([app, app, init, _ligne("/mcp", "node")], PLAGES, "2026-12-19")
    assert r["requetes"] == 1
    assert r["mcp"] == {"mcp_outil": {"lire_corrige": 2}, "mcp_client": {"claude-ai": 1}}
    tables = audience.construire_tableau([r])
    assert tables["jours"][0]["mcp_outils_appeles"] == 2
    assert {"famille": "mcp_outil", "agent": "lire_corrige", "requetes": 2}.items() <= next(
        a for a in tables["agents"] if a["agent"] == "lire_corrige"
    ).items()


def test_jours_a_collecter_comble_le_trou_dans_la_retention():
    assert audience.jours_a_collecter(None, "2026-12-20", recul=3) == [
        "2026-12-18",
        "2026-12-19",
        "2026-12-20",
    ]
    tables = {"jours": [{"jour": "2026-12-19"}]}
    assert audience.jours_a_collecter(tables, "2026-12-20") == ["2026-12-20"]
    assert audience.jours_a_collecter(tables, "2026-12-19") == []


def test_tableau_en_un_fichier(tmp_path):
    r = audience.agreger([_ligne("/epreuves/x", CHROME)], PLAGES, "2026-12-19")
    (tmp_path / "j.json").write_text(json.dumps(r))
    sortie = tmp_path / "tableau.json"
    for _ in range(2):  # la seconde passe repart du fichier et remplace le jour
        audience.main(
            ["tableau", str(tmp_path / "j.json"), "--base", str(sortie), "--sortie", str(sortie)]
        )
    tables = json.loads(sortie.read_text())
    assert set(tables) == set(audience.TABLES) and len(tables["jours"]) == 1


def test_api_attend_la_remise_a_zero_du_quota(monkeypatch):
    import email.message
    import urllib.error

    def entetes(**valeurs):
        m = email.message.Message()
        for k, v in valeurs.items():
            m[k.replace("_", "-")] = v
        return m

    class Reponse:
        headers = entetes(Ratelimit_Remaining="5")

        def read(self, *a):
            return b'{"ok": 1}'

        def __enter__(self):
            return self

        def __exit__(self, *a):
            return False

    refus = urllib.error.HTTPError(
        "u", 429, "trop", entetes(Retry_After="0", Ratelimit_Reset="7"), None
    )
    appels = iter([refus, refus, Reponse()])

    def ouvrir(*a, **k):
        x = next(appels)
        if isinstance(x, Exception):
            raise x
        return x

    attentes = []
    monkeypatch.setattr(audience.urllib.request, "urlopen", ouvrir)
    monkeypatch.setattr(audience.time, "sleep", attentes.append)
    assert audience._api("logs", {}) == {"ok": 1}
    assert attentes == [7, 7]  # jamais 0 malgré Retry-After: 0


def test_reseaux_retire_les_hebergeurs_des_visiteurs_sans_publier_d_ip():
    reseaux = audience.Reseaux(
        [
            "203.0.113.0\t203.0.113.127\t64500\tFR\tEXEMPLE-AS - Fournisseur Exemple\n",
            "203.0.113.128\t203.0.113.255\t136907\tHK\tHWCLOUDS-AS-AP - HUAWEI CLOUDS\n",
            "198.51.100.0\t198.51.100.255\t0\tNone\tNot routed\n",
            "2001:db8::\t2001:db8::ffff\t64501\tDE\tV6-AS\n",
        ]
    )
    assert reseaux.de("203.0.113.5") == ("EXEMPLE-AS - Fournisseur Exemple", "FR", 64500)
    assert reseaux.de("198.51.100.1") == ("inconnu", "", 0)
    assert reseaux.de("2001:db8::1") == ("V6-AS", "DE", 64501)
    assert reseaux.de("pas une ip") == ("inconnu", "", 0)
    lignes = [
        _ligne("/epreuves/x", CHROME),  # humain : deux pages
        _ligne("/epreuves/y", CHROME),
        _ligne("/epreuves/y?_rsc=abc", CHROME),
        _ligne("/", CHROME, ip="203.0.113.9"),  # humain : une page
        _ligne("/_next/static/a.js", CHROME, ip="203.0.113.9"),
        _ligne("/epreuves", CHROME, ip="203.0.113.200"),  # robot d'hébergeur qui exécute le JS
        _ligne("/epreuves?_rsc=1", CHROME, ip="203.0.113.200"),
        _ligne("/api/catalog/documents/a/sujet.pdf", CHROME, ip="203.0.113.200"),
    ]
    h = audience.agreger(lignes, PLAGES, "2026-12-19", reseaux)["humains"]
    assert (h["visiteurs"], h["robots_hebergeurs"], h["une_page"]) == (2, 1, 1)
    assert h["pages"] == {"/epreuves/x": 1, "/epreuves/y": 1, "/": 1}
    assert h["telechargements"] == 0
    fournisseur = {"reseau": "EXEMPLE-AS - Fournisseur Exemple", "pays": "FR", "hebergeur": False}
    huawei = {"reseau": "HWCLOUDS-AS-AP - HUAWEI CLOUDS", "pays": "HK", "hebergeur": True}
    assert h["reseaux"] == [fournisseur | {"visiteurs": 2}, huawei | {"visiteurs": 1}]
    assert "203.0.113" not in str(h)
    r = audience.agreger(lignes, PLAGES, "2026-12-19", reseaux)
    t = audience.construire_tableau([r], {"jours": [], "pages": [], "agents": [], "pages_ia": []})
    assert t["reseaux"][0] == {"jour": "2026-12-19"} | fournisseur | {"visiteurs": 2}
    assert (t["jours"][0]["visiteurs_une_page"], t["jours"][0]["robots_hebergeurs"]) == (1, 1)
    # Sans base des réseaux : comptage d'avant, rien de retiré.
    sans = audience.agreger(lignes, PLAGES, "2026-12-19")["humains"]
    assert (sans["visiteurs"], sans["robots_hebergeurs"], sans["reseaux"]) == (3, None, [])


def _serie(valeurs, labels=None, unit=""):
    return {
        "labels": labels or [{"field": "instance", "value": "a"}],
        "unit": unit,
        "values": [{"timestamp": t, "value": v} for t, v in valeurs],
    }


JOUR_H = "2026-12-26"


def test_points_du_jour_fusionne_les_instances_et_ignore_le_minuit_suivant():
    series = [
        _serie(
            [
                ("2026-12-26T00:00:00Z", 100),
                ("2026-12-26T01:00:00Z", 200),
                ("2026-12-27T00:00:00Z", 999),  # endTime : hors du jour
            ],
            labels=[{"field": "instance", "value": "i1"}],
        ),
        _serie(
            [
                ("2026-12-26T00:00:00Z", 150),
                ("2026-12-26T01:00:00Z", 180),
            ],
            labels=[{"field": "instance", "value": "i2"}],
        ),
        _serie([("2026-12-25T23:00:00Z", 50)]),  # veille
    ]
    points = audience.points_du_jour(series, JOUR_H)
    assert points == [("2026-12-26T00:00:00Z", 150), ("2026-12-26T01:00:00Z", 200)]


def test_agreger_hebergement_ram_multi_instances_http_et_metrique_manquante():
    mio = audience.OCTETS_PAR_MO
    mesures = {
        "cpu_avg": [_serie([("2026-12-26T00:00:00Z", 0.04), ("2026-12-26T01:00:00Z", 0.08)])],
        "cpu_max": [_serie([("2026-12-26T00:00:00Z", 0.06), ("2026-12-26T01:00:00Z", 0.09)])],
        "cpu_limit": [_serie([("2026-12-26T00:00:00Z", 0.5), ("2026-12-26T23:00:00Z", 0.5)])],
        "memory": [
            _serie(
                [("2026-12-26T00:00:00Z", 360 * mio), ("2026-12-26T01:00:00Z", 400 * mio)],
                labels=[{"field": "instance", "value": "i1"}],
                unit="bytes",
            ),
            _serie(
                [("2026-12-26T00:00:00Z", 380 * mio), ("2026-12-26T01:00:00Z", 446 * mio)],
                labels=[{"field": "instance", "value": "i2"}],
                unit="bytes",
            ),
        ],
        "memory_limit": [_serie([("2026-12-26T12:00:00Z", 536870900)], unit="bytes")],
        # bandwidth volontairement absent → null
        "http": [
            _serie(
                [("2026-12-26T00:00:00Z", 80), ("2026-12-26T01:00:00Z", 20)],
                labels=[{"field": "statusCode", "value": "200"}],
            ),
            _serie(
                [("2026-12-26T00:00:00Z", 5)],
                labels=[{"field": "statusCode", "value": "301"}],
            ),
            _serie(
                [("2026-12-26T00:00:00Z", 4)],
                labels=[{"field": "statusCode", "value": "404"}],
            ),
            _serie(
                [("2026-12-26T01:00:00Z", 1)],
                labels=[{"field": "statusCode", "value": "503"}],
            ),
        ],
        "latence_p50": [_serie([("2026-12-26T00:00:00Z", 0.12), ("2026-12-26T01:00:00Z", 0.18)])],
        "latence_p95": [
            _serie(
                [("2026-12-26T00:00:00Z", 0.003)],
                labels=[
                    {"field": "statusCode", "value": "301"},
                    {"field": "host", "value": "ancien.example"},
                ],
            ),
            _serie(
                [("2026-12-26T00:00:00Z", 0.40)],
                labels=[
                    {"field": "statusCode", "value": "200"},
                    {"field": "host", "value": "sujet-corriges.ai"},
                ],
            ),
        ],
        "instances": [_serie([("2026-12-26T00:00:00Z", 1), ("2026-12-26T10:00:00Z", 2)])],
    }
    evenements = [
        {"timestamp": "2026-12-26T03:00:00Z", "type": "server_restarted", "details": {}},
        {
            "timestamp": "2026-12-26T04:00:00Z",
            "type": "server_failed",
            "details": {"reason": "out of memory"},
        },
        {"timestamp": "2026-12-26T05:00:00Z", "type": "server_failed", "details": {"exit": 1}},
        {"timestamp": "2026-12-27T00:00:00Z", "type": "server_restarted", "details": {}},
    ]
    ligne = audience.agreger_hebergement(JOUR_H, "front", mesures, evenements)
    assert ligne["jour"] == JOUR_H and ligne["service"] == "front"
    assert ligne["cpu_moy"] == 0.06 and ligne["cpu_pic"] == 0.09
    assert ligne["cpu_limite"] == 0.5
    # À chaque instant on garde le max des instances, puis moyenne / pic du jour.
    assert ligne["ram_moy_mo"] == (380 + 446) / 2
    assert ligne["ram_pic_mo"] == 446
    assert abs(ligne["ram_limite_mo"] - 536870900 / mio) < 1e-9
    assert ligne["bande_passante_mo"] is None
    assert (ligne["http_2xx"], ligne["http_3xx"], ligne["http_4xx"], ligne["http_5xx"]) == (
        100,
        5,
        4,
        1,
    )
    assert ligne["http_5xx_taux"] == 1 / 110
    assert ligne["latence_p50_ms"] == 150
    assert ligne["latence_p95_ms"] == 400
    assert ligne["latence_p99_ms"] is None
    assert ligne["instances"] == 2
    assert (ligne["redemarrages"], ligne["echecs"], ligne["oom"]) == (1, 2, 1)


def test_agreger_hebergement_repli_limites_si_series_vides():
    ligne = audience.agreger_hebergement(JOUR_H, "api", {"cpu_limit": [], "memory_limit": []}, None)
    assert ligne["cpu_limite"] == audience.PLAN_CPU
    assert ligne["ram_limite_mo"] == audience.PLAN_RAM_MO
    assert ligne["cpu_moy"] is None
    assert ligne["redemarrages"] is None


def test_fusionner_hebergement_remplace_un_jour_refait():
    anciennes = [
        {"jour": "2026-12-25", "service": "front", "cpu_pic": 0.1},
        {"jour": "2026-12-26", "service": "front", "cpu_pic": 0.2},
        {"jour": "2026-12-26", "service": "api", "cpu_pic": 0.3},
    ]
    nouvelles = [
        {"jour": "2026-12-26", "service": "front", "cpu_pic": 0.4},
        {"jour": "2026-12-26", "service": "api", "cpu_pic": 0.5},
    ]
    tables = audience.fusionner_hebergement({"jours": [], "hebergement": anciennes}, nouvelles)
    assert [x["cpu_pic"] for x in tables["hebergement"]] == [0.1, 0.5, 0.4]


def test_construire_tableau_conserve_hebergement_si_resume_audience_seul():
    r = audience.agreger([_ligne("/epreuves/x", CHROME)], PLAGES, "2026-12-19")
    base = {
        "jours": [],
        "pages": [],
        "agents": [],
        "pages_ia": [],
        "reseaux": [],
        "hebergement": [
            {"jour": "2026-12-19", "service": "front", "cpu_pic": 0.08},
            {"jour": "2026-12-18", "service": "api", "cpu_pic": 0.07},
        ],
    }
    tables = audience.construire_tableau([r], base)
    assert tables["jours"][0]["jour"] == "2026-12-19"
    assert sorted(tables["hebergement"], key=lambda x: x["jour"]) == sorted(
        base["hebergement"], key=lambda x: x["jour"]
    )
    # Un ancien tableau sans la table se charge comme une liste vide.
    sans = audience.construire_tableau(
        [r], {"jours": [], "pages": [], "agents": [], "pages_ia": []}
    )
    assert sans["hebergement"] == []


def test_construire_tableau_remplace_hebergement_du_resume():
    r = audience.agreger([_ligne("/epreuves/x", CHROME)], PLAGES, "2026-12-19")
    r["hebergement"] = [{"jour": "2026-12-19", "service": "front", "cpu_pic": 0.11}]
    base = {
        "hebergement": [
            {"jour": "2026-12-19", "service": "front", "cpu_pic": 0.01},
            {"jour": "2026-12-18", "service": "api", "cpu_pic": 0.02},
        ]
    }
    tables = audience.construire_tableau([r], base)
    pics = {(x["jour"], x["service"]): x["cpu_pic"] for x in tables["hebergement"]}
    assert pics == {("2026-12-18", "api"): 0.02, ("2026-12-19", "front"): 0.11}


def test_collecter_hebergement_sans_cle_rend_des_lignes_nulles(monkeypatch):
    import urllib.error

    def refuse(*a, **k):
        raise urllib.error.HTTPError("u", 401, "non", {}, None)

    monkeypatch.delenv("RENDER_API_KEY", raising=False)
    monkeypatch.setattr(audience, "_api", refuse)
    lignes = audience.collecter_hebergement(JOUR_H)
    assert [x["service"] for x in lignes] == ["front", "api"]
    assert all(x["cpu_moy"] is None and x["ram_pic_mo"] is None for x in lignes)
    assert all(x["cpu_limite"] == 0.5 and x["ram_limite_mo"] == 512 for x in lignes)
    texte = json.dumps(lignes)
    assert "Bearer" not in texte and "injectee" not in texte


def test_collecter_hebergement_metrique_en_echec_laisse_le_champ_nul(monkeypatch):
    def lire(chemin, params):
        if chemin == "metrics/cpu" and params.get("aggregationMethod") == "AVG":
            return [_serie([("2026-12-26T00:00:00Z", 0.07)])]
        if chemin == "metrics/bandwidth":
            raise audience.urllib.error.HTTPError("u", 500, "panne", {}, None)
        if chemin.endswith("/events"):
            return []
        return []

    monkeypatch.setattr(audience, "_api", lire)
    monkeypatch.setattr(audience.time, "sleep", lambda *a: None)
    lignes = audience.collecter_hebergement(JOUR_H)
    front = next(x for x in lignes if x["service"] == "front")
    assert front["cpu_moy"] == 0.07
    # 500 n'est pas renvoyé par _api mocké via HTTPError 500 : _lire_api l'avale.
    # Ici _api lève directement ; collecter passe par _lire_api.
    assert front["bande_passante_mo"] is None
    assert front["cpu_limite"] == 0.5


def test_api_accepte_une_reponse_liste(monkeypatch):
    class Reponse:
        headers = {}

        def read(self, *a):
            return b'[{"unit": "mb", "values": []}]'

        def __enter__(self):
            return self

        def __exit__(self, *a):
            return False

    monkeypatch.setattr(audience.urllib.request, "urlopen", lambda *a, **k: Reponse())
    assert audience._api("metrics/cpu", {}) == [{"unit": "mb", "values": []}]


def test_jours_hebergement_manquants_dans_la_retention():
    tables = {
        "jours": [{"jour": "2026-12-01"}, {"jour": "2026-12-20"}, {"jour": "2026-12-26"}],
        "hebergement": [
            {"jour": "2026-12-20", "service": "front"},
            {"jour": "2026-12-20", "service": "api"},
        ],
    }
    assert audience.jours_hebergement_manquants(tables, "2026-12-26", recul=10) == ["2026-12-26"]
    # 2026-12-01 est hors rétention de 10 jours.


def test_horodatages_render_termines_par_z(monkeypatch):
    import datetime as dt

    instant = dt.datetime(2026, 12, 29, 0, 0, tzinfo=dt.timezone(dt.timedelta(hours=2)))
    assert audience._iso_utc(instant) == "2026-12-28T22:00:00Z"
    params = audience._params_metrique("srv-test", "2026-12-29")
    assert params["startTime"] == "2026-12-29T00:00:00Z"
    assert params["endTime"] == "2026-12-30T00:00:00Z"
    appels = []

    def faux_lire(chemin, p):
        appels.append((chemin, p))
        return []

    monkeypatch.setattr(audience, "_lire_api", faux_lire)
    assert audience._collecter_evenements("srv-test", "2026-12-29") == []
    assert appels[0][1]["startTime"] == "2026-12-29T00:00:00Z"
    assert appels[0][1]["endTime"] == "2026-12-30T00:00:00Z"


def test_jours_hebergement_manquants_detecte_lignes_nulles():
    renseigne_front = audience.ligne_hebergement_nulle("2026-12-25", "front") | {"cpu_moy": 0.0}
    renseigne_api = audience.ligne_hebergement_nulle("2026-12-25", "api") | {"http_2xx": 0.0}
    partielle_nulle = {"jour": "2026-12-24", "service": "api", "cpu_moy": None}
    tables = {
        "jours": [
            {"jour": "2026-12-24"},
            {"jour": "2026-12-25"},
            {"jour": "2026-12-26"},
        ],
        "hebergement": [
            audience.ligne_hebergement_nulle("2026-12-24", "front") | {"cpu_moy": 0.05},
            partielle_nulle,
            renseigne_front,
            renseigne_api,
            audience.ligne_hebergement_nulle("2026-12-26", "front"),
            audience.ligne_hebergement_nulle("2026-12-26", "api"),
        ],
    }
    assert audience.jours_hebergement_manquants(tables, "2026-12-26", recul=10) == [
        "2026-12-24",
        "2026-12-26",
    ]
