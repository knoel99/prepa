"""Une fiche par épreuve du registre, sans R2 ni réseau.

Le registre (``corpus.banques`` : ``BANQUES_EXTERNES``, dont le paquet
``banques_donnees``, et ``EPREUVES_X_2026``) décrit des milliers d'épreuves. Avant ce
module, une épreuve n'avait de fiche en production que si ``sync_catalog_from_r2``
trouvait un objet R2 à son nom : une épreuve ajoutée au seul registre n'apparaissait
jamais sur le site.

``creer_fiches_registre`` crée les fiches qui manquent, **une par filière** (une
épreuve commune ``MP-MPI-PC-PSI`` donne ``…_mp_…``, ``…_mpi_…``…, jamais de fiche
composite), aux libellés du registre. Elle ne remplit **ni** ``sujet_url`` **ni**
``rapport_url`` : l'API les lit dans le registre (``docs/PIPELINE.md``, Garde-fous),
comme pour une épreuve « lien seulement » (ECRICOME) qui n'a aucun PDF. ``presence``
reste nulle : la synchro R2 qui suit au déploiement l'aligne.

Idempotente : une fiche existante (même slug, ou même identité en slug) n'est ni
modifiée ni supprimée, ses corrigés non plus. Deux requêtes de lecture au plus, puis
des ``INSERT`` en lot (``bulk_create(ignore_conflicts=True)``).
"""

from __future__ import annotations

from dataclasses import dataclass, field
from functools import cache

from bellecopie.corpus.index import _slugify
from catalog.alias_identite import est_source_alias
from catalog.filieres import identites_par_filiere

#: Session des épreuves X du registre (``EPREUVES_X_2026`` ne porte pas l'année).
_ANNEE_X = 2026
_LOT = 500


@dataclass(frozen=True)
class FicheRegistre:
    slug: str
    concours: str
    filiere: str
    matiere: str
    annee: int


@dataclass
class BilanRegistre:
    attendues: int = 0
    creees: list[str] = field(default_factory=list)
    existantes: int = 0


def entrees_registre() -> list[tuple[str, str, str, int]]:
    """``(concours, filière, matière, année)`` de chaque épreuve du registre, dans l'ordre."""
    from bellecopie.corpus.banques import BANQUES_EXTERNES, EPREUVES_X_2026, epreuves_x_historiques

    entrees = [(e.concours, e.filiere, e.matiere, int(e.annee)) for e in BANQUES_EXTERNES]
    entrees.extend(
        (e.concours, e.filiere, e.matiere, e.annee) for e in epreuves_x_historiques(2011, 2025)
    )
    entrees += [(c, f, m, _ANNEE_X) for c, f, m in EPREUVES_X_2026]
    return entrees


def fiches_du_registre() -> list[FicheRegistre]:
    """Fiches attendues, une par filière simple, dans l'ordre du registre, sans doublon.

    Une identité source d'alias (ancienne fiche à ne plus créer) est écartée.
    """
    vues: dict[str, FicheRegistre] = {}
    for entree in entrees_registre():
        for concours, filiere, matiere, annee, sg in identites_par_filiere(*entree):
            if sg in vues or est_source_alias(*_identite(concours, filiere, matiere, annee)):
                continue
            vues[sg] = FicheRegistre(sg, concours, filiere, matiere, annee)
    return list(vues.values())


@cache
def slugs_registre() -> frozenset[str]:
    """Slugs des fiches du registre (construit une fois par process)."""
    return frozenset(fiche.slug for fiche in fiches_du_registre())


def _identite(concours: str, filiere: str, matiere: str, annee: int) -> tuple:
    return (_slugify(concours or ""), _slugify(filiere or ""), _slugify(matiere or ""), int(annee))


def fiches_absentes(fiches: list[FicheRegistre] | None = None) -> list[FicheRegistre]:
    """Fiches du registre sans ligne en base (ni par slug, ni par identité). Une requête."""
    from catalog.models import ExamContext

    fiches = fiches_du_registre() if fiches is None else fiches
    slugs: set[str] = set()
    identites: set[tuple] = set()
    for sg, concours, filiere, matiere, annee in ExamContext.objects.values_list(
        "slug", "concours", "filiere", "matiere", "annee"
    ).iterator(chunk_size=2000):
        slugs.add(sg)
        identites.add(_identite(concours, filiere, matiere, annee))
    return [
        fiche
        for fiche in fiches
        if fiche.slug not in slugs
        and _identite(fiche.concours, fiche.filiere, fiche.matiere, fiche.annee) not in identites
    ]


def creer_fiches_registre(*, dry_run: bool = False) -> BilanRegistre:
    """Crée les fiches absentes. N'écrit rien avec ``dry_run``."""
    from django.db import transaction

    from catalog.concours import concours_canonique
    from catalog.models import ExamContext

    fiches = fiches_du_registre()
    absentes = fiches_absentes(fiches)
    bilan = BilanRegistre(
        attendues=len(fiches),
        creees=[fiche.slug for fiche in absentes],
        existantes=len(fiches) - len(absentes),
    )
    if dry_run or not absentes:
        return bilan
    lignes = [
        ExamContext(
            slug=fiche.slug,
            # `bulk_create` ne passe pas par `save()` : même casse canonique qu'à la main.
            concours=concours_canonique(fiche.concours),
            filiere=fiche.filiere,
            matiere=fiche.matiere,
            annee=fiche.annee,
        )
        for fiche in absentes
    ]
    with transaction.atomic():
        # `ignore_conflicts` : une fiche posée entre la lecture et l'écriture (autre
        # process) n'interrompt pas le lot et n'est pas écrasée.
        ExamContext.objects.bulk_create(lignes, batch_size=_LOT, ignore_conflicts=True)
    return bilan
