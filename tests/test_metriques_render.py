"""Tests de la collecte horaire des métriques Render (`scripts/metriques_render.py`)."""

from __future__ import annotations

import datetime as dt
import json
import sys
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import metriques_render as mr


def test_alignement_grille_sans_doublon():
    instant = dt.datetime(2027, 1, 1, 19, 17, 43, tzinfo=dt.timezone.utc)
    assert mr.aligner_instant(instant, 300) == dt.datetime(
        2027, 1, 1, 19, 15, 0, tzinfo=dt.timezone.utc
    )
    assert mr.aligner_instant(instant, 3600) == dt.datetime(
        2027, 1, 1, 19, 0, 0, tzinfo=dt.timezone.utc
    )


def test_aplatissement_et_construction_web_et_db():
    mesures_web = {
        "cpu_avg": [
            {
                "labels": [{"field": "instance", "value": "srv-secret-1"}],
                "values": [{"timestamp": "2027-01-01T19:07:12Z", "value": 0.045123}],
            },
            {
                "labels": [{"field": "instance", "value": "srv-secret-2"}],
                "values": [{"timestamp": "2027-01-01T19:08:45Z", "value": 0.081234}],
            },
        ],
        "memory": [{"values": [{"timestamp": "2027-01-01T19:07:12Z", "value": 250 * 1_048_576}]}],
        "memory_rss": [
            {"values": [{"timestamp": "2027-01-01T19:07:12Z", "value": 180 * 1_048_576}]}
        ],
        "http": [
            {
                "labels": [{"field": "statusCode", "value": "200"}],
                "values": [{"timestamp": "2027-01-01T19:07:12Z", "value": 410}],
            },
            {
                "labels": [{"field": "statusCode", "value": "502"}],
                "values": [{"timestamp": "2027-01-01T19:07:12Z", "value": 2}],
            },
        ],
        "latence_p95": [{"values": [{"timestamp": "2027-01-01T19:07:12Z", "value": 0.145}]}],
    }
    pts = mr.construire_points_web(mesures_web, 300)
    assert pts == [
        {
            "t": "2027-01-01T19:05:00Z",
            "cpu": 0.0812,
            "ram_mo": 250.0,
            "rss_mo": 180.0,
            "http": 412,
            "http_5xx": 2,
            "p95_ms": 145.0,
        }
    ]
    # Aucun identifiant d'instance dans la sortie.
    assert "srv-secret" not in json.dumps(pts)

    mesures_db = {
        "cpu_avg": [{"values": [{"timestamp": "2027-01-01T19:07:12Z", "value": 0.0114}]}],
        "memory": [{"values": [{"timestamp": "2027-01-01T19:07:12Z", "value": 120 * 1_048_576}]}],
        "disk_usage": [
            {"values": [{"timestamp": "2027-01-01T19:07:12Z", "value": 300 * 1_048_576}]}
        ],
        "active_connections": [{"values": [{"timestamp": "2027-01-01T19:07:12Z", "value": 4}]}],
    }
    pts_db = mr.construire_points_db(mesures_db, 300)
    assert pts_db == [
        {
            "t": "2027-01-01T19:05:00Z",
            "cpu": 0.0114,
            "ram_mo": 120.0,
            "disque_mo": 300.0,
            "connexions": 4,
        }
    ]


def test_evenements_liste_blanche_sans_detail_brut():
    bruts = [
        {
            "event": {
                "id": "evt-interne-1",
                "timestamp": "2026-12-31T09:09:30Z",
                "type": "server_failed",
                "details": {"reason": "Container killed: OOM on instance gxlcw"},
            }
        },
        {
            "event": {
                "id": "evt-interne-2",
                "timestamp": "2026-12-31T11:43:00Z",
                "type": "deploy_ended",
                "details": {"status": "succeeded", "commit": "b39a940secret"},
            }
        },
        {
            "event": {
                "id": "evt-interne-3",
                "timestamp": "2026-12-31T11:44:00Z",
                "type": "deploy_ended",
                "details": {"status": "canceled"},
            }
        },
        {
            "event": {
                "timestamp": "2026-12-31T12:00:00Z",
                "type": "build_started",
                "details": {"secret": "ne-pas-exposer"},
            }
        },
    ]
    filtres = mr.filtrer_evenements(bruts)
    assert filtres == [
        {"t": "2026-12-31T09:09:30Z", "type": "oom"},
        {"t": "2026-12-31T11:43:00Z", "type": "deploy"},
    ]
    texte = json.dumps(filtres)
    for interdit in ("evt-interne", "gxlcw", "b39a940", "ne-pas-exposer"):
        assert interdit not in texte


def test_fusion_et_purge_fenetres():
    coupure = dt.datetime(2027, 1, 1, 0, 0, 0, tzinfo=dt.timezone.utc)
    anciens = [
        {"t": "2026-12-31T23:55:00Z", "ram_mo": 250.0},
        {"t": "2027-01-01T00:00:00Z", "ram_mo": 240.0},
    ]
    nouveaux = [
        {"t": "2027-01-01T00:00:00Z", "ram_mo": 241.0, "cpu": 0.05},
        {"t": "2027-01-01T00:05:00Z", "ram_mo": 235.0},
    ]
    fusion = mr.fusionner_points(anciens, nouveaux, coupure)
    assert fusion == [
        {"t": "2027-01-01T00:00:00Z", "ram_mo": 241.0, "cpu": 0.05},
        {"t": "2027-01-01T00:05:00Z", "ram_mo": 235.0},
    ]


def test_collecter_metriques_sans_fuite_id_render():
    now = dt.datetime(2027, 1, 1, 19, 12, 0, tzinfo=dt.timezone.utc)

    def faux_lire(chemin: str, params: dict):
        if chemin.endswith("/events"):
            return [
                {
                    "event": {
                        "timestamp": "2027-01-01T18:00:00Z",
                        "type": "deploy_ended",
                        "details": {"status": "live"},
                    }
                }
            ]
        if chemin == "metrics/cpu-limit":
            return [{"values": [{"timestamp": "2027-01-01T19:00:00Z", "value": 0.5}]}]
        if chemin == "metrics/memory-limit":
            return [{"values": [{"timestamp": "2027-01-01T19:00:00Z", "value": 512 * 1_048_576}]}]
        if chemin == "metrics/disk-capacity":
            return [{"values": [{"timestamp": "2027-01-01T19:00:00Z", "value": 1024 * 1_048_576}]}]
        if chemin == "metrics/http-requests":
            return [
                {
                    "labels": [{"field": "statusCode", "value": "200"}],
                    "values": [{"timestamp": "2027-01-01T19:10:00Z", "value": 100}],
                }
            ]
        return [{"values": [{"timestamp": "2027-01-01T19:10:00Z", "value": 10}]}]

    with mock.patch.object(mr, "_lire_api", side_effect=faux_lire):
        out = mr.collecter_metriques(None, heures_fin=1, heures_horaire=2, maintenant=now)

    assert out["version"] == 1
    assert set(out["services"]) == {"front", "api", "db"}
    brut = json.dumps(out)
    for cfg in mr.SERVICES.values():
        assert cfg["id"] not in brut
    assert out["services"]["front"]["evenements"] == [
        {"t": "2027-01-01T18:00:00Z", "type": "deploy"}
    ]
