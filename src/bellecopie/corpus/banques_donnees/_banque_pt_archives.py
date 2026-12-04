"""Épreuves de la Banque PT documentées par les archives officielles."""

from urllib.parse import urljoin

from ..banques import DocumentComplementaire, EpreuveExterne
from ..supports_anglais_pt import SUPPORTS_ANGLAIS_PT


def ecrits(
    annee: int,
    grille: str,
    sujets: tuple[tuple[str, str, str, str], ...],
    *,
    rapports_par_matiere: dict[str, tuple[tuple[str, str], ...]] | None = None,
) -> list[EpreuveExterne]:
    base = "https://www.banquept.fr/documents"
    coefficients = DocumentComplementaire("sujet", "Coefficients et phases du concours", grille)
    documents_par_matiere = {
        matiere: tuple(DocumentComplementaire("rapport", titre, url) for titre, url in rapports)
        for matiere, rapports in (rapports_par_matiere or {}).items()
    }
    return [
        EpreuveExterne(
            "Banque PT",
            "PT",
            matiere,
            annee,
            urljoin(f"{base}/{annee}/", sujet),
            urljoin(f"{base}/ecrit/rapport/{annee}/", rapport),
            lien_seulement=True,
            sujet_provenance=f"Épreuve retenue par {ecoles}.",
            documents_complementaires=(coefficients, *documents_par_matiere.get(matiere, ())),
        )
        for matiere, sujet, rapport, ecoles in sujets
    ]


def mathematiques_i(
    annee: int, rapport: str, page: int, constat: str, grille: str
) -> EpreuveExterne:
    return EpreuveExterne(
        "Banque PT",
        "PT",
        "Mathématiques I (oral)",
        annee,
        f"{rapport}#page={page}",
        rapport,
        modalite="oral",
        lien_seulement=True,
        sujet_provenance=(
            f"Extrait du rapport du jury, p. {page}. {constat} "
            "Les planches complètes de la session restent à retrouver."
        ),
        documents_complementaires=(
            DocumentComplementaire("sujet", "Coefficients des épreuves orales", grille),
        ),
    )


def anglais_obligatoire(annee: int, rapport: str) -> list[EpreuveExterne]:
    base = f"https://www.banquept.fr/documents/{annee}/oral_lv_ang/"
    oraux = []
    for reference, titre, feuillet, mp3 in SUPPORTS_ANGLAIS_PT[annee]:
        enregistrement = base + mp3
        if feuillet:
            sujet = base + feuillet
            provenance = f"Feuillet de l’oral d’anglais obligatoire, document {reference}. {titre}"
            complements = (DocumentComplementaire("sujet", "Enregistrement (MP3)", enregistrement),)
        else:
            sujet = enregistrement
            provenance = (
                f"Enregistrement de l’oral d’anglais obligatoire, document {reference}. "
                "La Banque PT répertorie uniquement le MP3 pour ce document."
            )
            complements = ()
        oraux.append(
            EpreuveExterne(
                "Banque PT",
                "PT",
                f"Anglais (oral obligatoire, {reference})",
                annee,
                sujet,
                rapport,
                lien_seulement=True,
                sujet_provenance=provenance,
                documents_complementaires=complements,
                modalite="oral",
            )
        )
    return oraux
