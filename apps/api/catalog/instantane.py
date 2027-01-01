"""Instantané JSON du catalogue : une ligne par fiche, sans corps de document.

Contrat (version 1), lu par le front Next :
``{"version": 1, "genere_le": "<ISO 8601 UTC>", "fiches": [...]}``. Chaque fiche
porte son identité (slug, concours canonique, filière et matière stockées avec leurs
libellés, année, ``ajoute_le`` : horodatage d'ajout au catalogue, ISO 8601), puis ses
``disciplines`` (grandes matières du filtre « Matière », table
``bellecopie.corpus.disciplines`` ; liste vide si la table ne connaît pas l'épreuve, le
front devine alors) et des drapeaux : ``sujet`` et ``rapport`` (même règle que le filtre
« Documents »), ``corrige_brut`` et ``corrige_guide`` (corrigé publié de cette
nature), ``corrige_relu`` (relecture par une autre IA attestée dans le journal d'un
corrigé publié ; peut manquer sur un ancien instantané), ``copie_ia`` (au moins une
copie IA publiée ou une variante).

``construire_instantane`` est pure ; ``lire_instantane`` fait la seule requête.
"""

from __future__ import annotations

import hashlib
import json
from collections.abc import Iterable
from datetime import UTC, datetime

from django.db.models import Aggregate, Func, JSONField, Min, Q

from bellecopie.corpus.disciplines import disciplines
from bellecopie.provenance import relecture_par_autre_ia

from .concours import concours_canonique
from .fiches import annoter, document_disponible, nombre_copies
from .filieres import libelle_filiere
from .matieres import libelle_matiere
from .models import NATURES_CORRIGE, ExamContext
from .presence import cles_publiees, presence_de

VERSION = 1

_CHAMPS = (
    "slug",
    "concours",
    "filiere",
    "matiere",
    "annee",
    "has_sujet",
    "has_rapport",
    "sujet_url",
    "rapport_url",
    "cles_copies",
    "cles_annales",
    "presence",
    "created_at",
)


class _MetasCorriges(Aggregate):
    """Agrège les métadonnées sur la jointure que réutilise le comptage des copies."""

    function = "JSONB_AGG"
    arity = 1
    output_field = JSONField()

    def as_sqlite(self, compiler, connection, **extra_context):
        # SQLite stocke le JSON en texte. JSON() restitue les objets dans le tableau.
        copie = self.copy()
        copie.source_expressions = [Func(self.source_expressions[0], function="JSON")]
        return copie.as_sql(compiler, connection, function="JSON_GROUP_ARRAY", **extra_context)


def fiche_instantane(epreuve, cles: frozenset[str] = frozenset()) -> dict:
    """Ligne de l'instantané à partir des annotations de ``queryset_instantane``."""
    presence = presence_de(epreuve, cles)
    return {
        "slug": epreuve.slug,
        "concours": concours_canonique(epreuve.concours),
        "filiere": epreuve.filiere,
        "filiere_libelle": libelle_filiere(epreuve.filiere),
        "matiere": epreuve.matiere,
        "matiere_libelle": libelle_matiere(epreuve.matiere),
        "disciplines": list(disciplines(epreuve.concours, epreuve.filiere, epreuve.matiere) or ()),
        "annee": int(epreuve.annee),
        # Mise en ligne, à la seconde (un lot entier tombe le même jour : la date seule ne
        # classait plus rien) : le premier corrigé publié, sinon la création de la fiche.
        "ajoute_le": (getattr(epreuve, "premier_corrige", None) or epreuve.created_at)
        .astimezone(UTC)
        .isoformat(timespec="seconds"),
        "sujet": document_disponible(epreuve, presence, "sujet"),
        "apercu_sujet": presence.apercu_sujet,
        "apercu_corrige": presence.apercu_corrige,
        "rapport": document_disponible(epreuve, presence, "rapport"),
        "corrige_brut": bool(epreuve.has_corrige_brut_annote),
        "corrige_guide": bool(epreuve.has_corrige_guide_annote),
        "corrige_relu": any(
            relecture_par_autre_ia(meta.get("contributions"))
            for meta in epreuve.metas_corriges or ()
            if isinstance(meta, dict)
        ),
        "copie_ia": nombre_copies(epreuve.nb_copies_annote, epreuve, presence) > 0,
    }


def _ordre(fiche: dict) -> tuple:
    return (-fiche["annee"], fiche["concours"], fiche["filiere"], fiche["matiere"], fiche["slug"])


def construire_instantane(
    epreuves: Iterable, genere_le: datetime, cles: frozenset[str] = frozenset()
) -> dict:
    """Instantané complet, trié par année décroissante puis concours, filière, matière, slug."""
    fiches = sorted((fiche_instantane(epreuve, cles) for epreuve in epreuves), key=_ordre)
    horodatage = genere_le.astimezone(UTC).isoformat(timespec="seconds").replace("+00:00", "Z")
    return {"version": VERSION, "genere_le": horodatage, "fiches": fiches}


def queryset_instantane():
    """Une seule requête, avec les métadonnées des corrigés publiés qui ont un journal."""
    return (
        annoter(ExamContext.objects.only(*_CHAMPS))
        .annotate(
            metas_corriges=_MetasCorriges(
                "copies__meta",
                filter=Q(
                    copies__published=True,
                    copies__nature__in=NATURES_CORRIGE,
                    copies__meta__has_key="contributions",
                ),
            ),
        )
        .annotate(
            premier_corrige=Min(
                "copies__created_at",
                filter=Q(copies__published=True, copies__nature__in=NATURES_CORRIGE),
            ),
        )
        .order_by()
    )


def lire_instantane() -> dict:
    epreuves = list(queryset_instantane())
    # Une fiche jamais alignée relit l'inventaire du store, une fois pour tout l'instantané.
    cles = cles_publiees() if any(e.presence is None for e in epreuves) else frozenset()
    return construire_instantane(epreuves, datetime.now(UTC), cles)


def serialiser_instantane(donnees: dict) -> tuple[bytes, str]:
    """Sérialise l'instantané en JSON compact et calcule un ETag stable hors ``genere_le``."""
    version = donnees["version"]
    fiches_json = json.dumps(donnees["fiches"], separators=(",", ":"), ensure_ascii=False).encode(
        "utf-8"
    )
    empreinte = hashlib.sha256(fiches_json).hexdigest()[:16]
    etag = f'"v{version}-{empreinte}"'
    entete = json.dumps(
        {"version": version, "genere_le": donnees["genere_le"]},
        separators=(",", ":"),
        ensure_ascii=False,
    ).encode("utf-8")
    # Enveloppe JSON valide sans re-sérialiser ``fiches``.
    corps = entete[:-1] + b',"fiches":' + fiches_json + b"}"
    return corps, etag


def _nu(tag: str) -> str:
    propre = tag.strip()
    return propre[2:] if propre.startswith("W/") else propre


def etag_correspond(if_none_match: str, etag: str) -> bool:
    """Comparaison faible RFC 9110 (accepte ``W/`` ajouté par GZipMiddleware)."""
    if not if_none_match:
        return False
    cible = _nu(etag)
    for candidat in if_none_match.split(","):
        propre = candidat.strip()
        if propre == "*" or _nu(propre) == cible:
            return True
    return False
