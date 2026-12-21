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
