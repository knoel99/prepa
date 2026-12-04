"""Épreuves écrites de langues A/L présentées dans les deux fascicules de la BEL Lyon."""

from ..banques import DocumentComplementaire, EpreuveExterne

_LYON = "https://www.ens-lyon.fr/sites/default/files"


def ecrits_de_langues(
    annee: int,
    fascicule_commun: str,
    fascicule_specialite: str,
    langues: list[tuple[str, int, str, int | None, int | None]],
) -> list[EpreuveExterne]:
    """Rattacher chaque option aux pages de son sujet et, si elle existe, de sa rubrique du jury."""
    epreuves = []
    for langue, page_commune, fichier_rapport, page_theme, page_rapport_theme in langues:
        rapport = f"{_LYON}/{fichier_rapport}"
        precision_anglais = (
            " La garde mentionne aussi l’ENS Paris-Saclay pour l’anglais."
            if langue == "Anglais"
            else ""
        )
        epreuves.append(
            EpreuveExterne(
                "BEL",
                "AL",
                f"{langue} (commentaire et traduction)",
                annee,
                f"{_LYON}/{fascicule_commun}#page={page_commune}",
                f"{rapport}#page=2",
                lien_seulement=True,
                sujet_provenance="La garde commune nomme l’ENS de Lyon et l’ENS (Paris)."
                + precision_anglais,
            )
        )
        if page_theme is None:
            continue
        lien_theme = f"{rapport}#page={page_rapport_theme}" if page_rapport_theme else None
        complements = (
            ()
            if lien_theme
            else (
                DocumentComplementaire(
                    "rapport", "Rapport de langue consacré au commentaire et à la version", rapport
                ),
            )
        )
        epreuves.append(
            EpreuveExterne(
                "BEL",
                "AL",
                f"{langue} (thème Lyon)",
                annee,
                f"{_LYON}/{fascicule_specialite}#page={page_theme}",
                lien_theme,
                lien_seulement=True,
                sujet_provenance="La garde de l’épreuve de spécialité nomme l’ENS de Lyon."
                + precision_anglais,
                documents_complementaires=complements,
            )
        )
    return epreuves
