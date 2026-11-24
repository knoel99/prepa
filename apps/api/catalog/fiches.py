"""Lecture d'une fiche : recherche par slug, annotations, URL officielle, disponibilités.

Module bas (models, cles, filieres, presence, alias) : vues, sérialiseurs, texte
et instantané l'importent en tête, sans cycle. Une seule définition des
règles « sujet/rapport disponibles » et « nombre de copies ».
"""

from __future__ import annotations

from typing import Literal

from django.db.models import BooleanField, Count, Exists, ExpressionWrapper, OuterRef, Prefetch, Q
from django.db.models.functions import Length, Trim
from django.db.models.lookups import GreaterThan

from bellecopie.corpus.index import RAPPORTS_MP_REATTRIBUES, _slugify
from bellecopie.corpus.urls import urls_epreuve

from .alias_identite import identite_canonique
from .cles import assembler, cle_pdf_fiche, decouper_slug
from .filieres import decouper_liste
from .models import NATURES_CORRIGE, ExamContext, GeneratedCopy, NatureCopie
from .presence import PresenceDocuments

Role = Literal["sujet", "rapport"]


# --- Requêtes ---------------------------------------------------------------------------


def annoter(qs):
    """Drapeaux de corrigés et nombre de copies d'origine publiées, sans N+1."""
    publiees = Q(copies__published=True, copies__nature=NatureCopie.COPIE)

    def _existe(**filtre):
        return Exists(
            GeneratedCopy.objects.filter(epreuve=OuterRef("pk"), published=True, **filtre)
        )

    return qs.annotate(
        nb_copies_annote=Count("copies", filter=publiees),
        has_corrige_brut_annote=_existe(nature=NatureCopie.CORRIGE_BRUT),
        has_corrige_guide_annote=_existe(nature=NatureCopie.CORRIGE_GUIDE),
        has_corrige_annote=_existe(nature__in=NATURES_CORRIGE)
        | _existe(nature=NatureCopie.COPIE, avec_rapport_jury=True),
    )


def copies_meta():
    """Copies publiées sans leur corps, avec ``a_texte``."""
    a_texte = ExpressionWrapper(
        GreaterThan(Length(Trim("contenu")), 0), output_field=BooleanField()
    )
    return (
        GeneratedCopy.objects.filter(published=True)
        .defer("contenu", "analyse")
        .annotate(a_texte=a_texte)
    )


def queryset_fiche():
    """Fiche annotée, copies publiées préchargées dans ``copies_publiees``."""
    return annoter(ExamContext.objects.all()).prefetch_related(
        Prefetch("copies", queryset=copies_meta(), to_attr="copies_publiees")
    )


def _identite_alias(slug: str):
    """Identité canonique d'un ancien slug, ou ``None`` si le slug n'est pas un alias."""
    segments = decouper_slug(slug)
    if segments is None:
        return None
    concours, filiere, matiere, annee = segments
    canon_c, canon_f, canon_m = identite_canonique(concours, filiere, matiere, int(annee))
    if (canon_c, canon_f, canon_m) != (concours, filiere, matiere):
        return canon_c, canon_f, canon_m, int(annee)
    liste = decouper_liste(filiere)
    if liste is None:
        return None
    return concours, liste[0], matiere, int(annee)


def epreuve_par_slug(qs, slug: str):
    """Ligne de slug, ou la fiche canonique si l'adresse est un alias.

    Deux alias : identité X/X-ENS (``ALIAS_IDENTITE``) et ancienne filière
    composée. L'alias est résolu avant la ligne directe pour qu'une fiche
    orpheline du même slug ne masque pas le canonique.
    """
    alias = _identite_alias(slug)
    if alias is not None:
        concours, filiere, matiere, annee = alias
        trouve = qs.filter(slug=f"{concours}_{filiere}_{matiere}_{annee}").first()
        if trouve is None:
            # ponytail : parcours Python des fiches de l'année — à retirer après avoir
            # vérifié en production que chaque slug vaut slug(concours, filière, matière, année).
            for epreuve in qs.filter(annee=annee):
                identite = (
                    _slugify(epreuve.concours),
                    _slugify(epreuve.filiere),
                    _slugify(epreuve.matiere),
                )
                if identite == (concours, filiere, matiere):
                    trouve = epreuve
                    break
        if trouve is not None:
            return trouve
    return qs.filter(slug=slug).first()


# --- Règles sans requête ----------------------------------------------------------------


def url_officielle(epreuve, role: Role) -> str | None:
    """URL stockée sur la fiche, sinon celle du registre, sinon ``None``."""
    stockee = epreuve.sujet_url if role == "sujet" else epreuve.rapport_url
    # Les rapports C/D et les anciens miroirs de l'X subsistent sur certaines fiches
    # ingérées avant la correction du manifeste. L'original vérifié fait alors foi.
    retire = role == "rapport" and epreuve.slug in RAPPORTS_MP_REATTRIBUES
    miroir = (stockee or "").startswith(
        ("https://www.vmaths.fr/", "https://www.bibmath.net/")
    ) and epreuve.slug.startswith(("x-ens_mp_maths-a_", "x_mp_maths-b_", "x-ens_mp_maths-b_"))
    if stockee and not retire and not miroir:
        return stockee
    sujet, rapport = urls_epreuve(epreuve.concours, epreuve.filiere, epreuve.matiere, epreuve.annee)
    officielle = sujet if role == "sujet" else rapport
    return officielle or (None if retire else stockee) or None


def document_disponible(epreuve, presence: PresenceDocuments, role: Role) -> bool:
    """Drapeau stocké, URL officielle résolue, ou Markdown / PDF hébergé."""
    if role == "rapport" and epreuve.slug in RAPPORTS_MP_REATTRIBUES:
        return bool(url_officielle(epreuve, role))
    if role == "sujet":
        stocke, md, pdf = epreuve.has_sujet, presence.sujet_md, presence.sujet_pdf
    else:
        stocke, md, pdf = epreuve.has_rapport, presence.rapport_md, presence.rapport_pdf
    return bool(stocke or url_officielle(epreuve, role) or md or pdf)


def nombre_copies(publiees: int, epreuve, presence: PresenceDocuments) -> int:
    """Copies publiées en base, sinon le nombre de variantes enregistrées.

    Sans ligne publiée et sans liste, un fichier plat ``copies/<slug>.*``
    compte pour 1.
    """
    if publiees:
        return int(publiees)
    variantes = assembler(list(epreuve.cles_copies or []))
    if variantes:
        return len(variantes)
    return 1 if presence.copie_md or presence.copie_pdf else 0


def cle_pdf(epreuve, role: Role) -> str:
    """Clé du PDF hébergé de la fiche (sujet ou rapport)."""
    return cle_pdf_fiche(
        epreuve.concours,
        epreuve.filiere,
        epreuve.matiere,
        epreuve.annee,
        epreuve.cles_annales,
        role,
    )
