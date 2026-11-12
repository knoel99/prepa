"""Corps Markdown d'une copie publiée, hors du JSON de la fiche.

Le détail ne transporte que les métadonnées. ``a_texte`` vaut
``Trim(contenu) <> ''``, calculé en SQL. Sélectionner la colonne chargerait le corps.
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Literal

from django.db.models import BooleanField, ExpressionWrapper, Prefetch
from django.db.models.functions import Length, Trim
from django.db.models.lookups import GreaterThan
from django.http import Http404

from .corpus_v1 import filtrer_v1
from .models import ExamContext, GeneratedCopy, NatureCopie, ValidationCorrige

_COPIE = re.compile(r"^copie-(\d+)\Z")


@dataclass(frozen=True)
class AdresseMode:
    mode: Literal["brut", "guide"]


@dataclass(frozen=True)
class AdresseCopie:
    copie_id: int


def _a_texte():
    return ExpressionWrapper(
        GreaterThan(Length(Trim("contenu")), 0),
        output_field=BooleanField(),
    )


def copies_meta():
    """Copies publiées, sans leur texte. Validations actives préchargées."""
    return (
        GeneratedCopy.objects.filter(published=True)
        .defer("contenu", "analyse")
        .annotate(a_texte=_a_texte())
        .prefetch_related(
            Prefetch(
                "validations",
                queryset=ValidationCorrige.objects.filter(annulee_le__isnull=True).order_by(
                    "-validee_le"
                ),
                to_attr="validations_actives",
            )
        )
    )


def queryset_fiche():
    """Épreuves annotées, copies en métadonnées. Aucun texte sélectionné."""
    from .fenetre import annoter

    return filtrer_v1(annoter(ExamContext.objects.all())).prefetch_related(
        Prefetch("copies", queryset=copies_meta(), to_attr="copies_publiees")
    )


def ligne_du_mode(copies: list[GeneratedCopy], mode: str) -> GeneratedCopy | None:
    """Brut ou guidé parmi les copies qui ont un texte.

    Sans brut, si un guide existe, la copie d'origine avec rapport tient le brut.
    L'ordre est celui du modèle (provider).
    """
    avec = [copie for copie in copies if copie.a_texte]
    if mode == "guide":
        return next((copie for copie in avec if copie.nature == NatureCopie.CORRIGE_GUIDE), None)
    brut = next((copie for copie in avec if copie.nature == NatureCopie.CORRIGE_BRUT), None)
    if brut is not None:
        return brut
    guide = next((copie for copie in avec if copie.nature == NatureCopie.CORRIGE_GUIDE), None)
    if guide is None:
        return None
    return next(
        (copie for copie in avec if copie.nature == NatureCopie.COPIE and copie.avec_rapport_jury),
        None,
    )


def parser_adresse(adresse: str) -> AdresseMode | AdresseCopie:
    """``brut``, ``guide`` ou ``copie-<id>``. Le reste n'est pas une copie en base."""
    if adresse in ("brut", "guide"):
        return AdresseMode(adresse)
    correspond = _COPIE.fullmatch(adresse or "")
    if correspond is None:
        raise Http404
    return AdresseCopie(int(correspond.group(1)))


def _corps(copie_id: int) -> str:
    return GeneratedCopy.objects.only("contenu").get(pk=copie_id).contenu


def lire_texte(slug: str, adresse: AdresseMode | AdresseCopie) -> str:
    """Markdown d'une seule copie publiée de cette épreuve. Http404 sinon."""
    from .views import epreuve_par_slug

    epreuve = epreuve_par_slug(filtrer_v1(ExamContext.objects.all()), slug)
    if epreuve is None:
        raise Http404
    if isinstance(adresse, AdresseMode):
        copies = list(copies_meta().filter(epreuve=epreuve))
        ligne = ligne_du_mode(copies, adresse.mode)
        if ligne is None:
            raise Http404
        return _corps(ligne.pk)
    copie = (
        GeneratedCopy.objects.filter(
            pk=adresse.copie_id,
            epreuve=epreuve,
            published=True,
            nature=NatureCopie.COPIE,
        )
        .only("contenu")
        .first()
    )
    if copie is None:
        raise Http404
    return copie.contenu
