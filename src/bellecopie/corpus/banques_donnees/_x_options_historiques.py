"""Sujets de mathématiques de Polytechnique avant la réforme des filières."""

from ..banques import DocumentComplementaire, EpreuveExterne

_NOTICES = {
    1985: "JORFTEXT000000697778",
    1986: "JORFTEXT000000330227",
    1987: "JORFTEXT000000516456",
    1988: "JORFTEXT000000697782",
    1989: "JORFTEXT000000884199",
    1990: "JORFTEXT000000697970",
    1991: "JORFTEXT000000353010",
    1992: "JORFTEXT000000357550",
    1993: "JORFTEXT000000345466",
    1994: "JORFTEXT000000180352",
    1995: "JORFTEXT000000185476",
    1996: "JORFTEXT000000191386",
}


def _sujet_ups(document: str) -> str:
    return f"https://prepas.org/index.php?module=Sujets&voir=get&file=doc-{document}"


def _notice_annuelle(annee: int) -> DocumentComplementaire:
    nature = "Notice officielle" if annee < 1990 else "Calendrier officiel"
    return DocumentComplementaire(
        "sujet",
        f"{nature} du concours de {annee} (Légifrance)",
        f"https://www.legifrance.gouv.fr/jorf/id/{_NOTICES[annee]}",
    )


def composition(annee: int, option: str, numero: int, document_ups: str) -> EpreuveExterne:
    """Rattache le fac-similé, les autres exemplaires et le texte officiel de la session."""
    rubriques = {"M": "MP", "P": "PC", "M-P": "MP et PC"}
    options = {"M": "M prime", "P": "P prime", "M-P": "M prime-P prime"}
    rubrique = rubriques[option]
    intitule = {1: "Première", 2: "Deuxième"}[numero] + " composition de mathématiques"
    ups = _sujet_ups(document_ups)
    sujet = ups
    complements = []
    notice = f"m{annee % 100:02}x{option[0].lower()}{numero}"
    if annee >= 1991:
        collection = f"https://www.sujetsetcorriges.fr/dl/X/Maths/{rubrique}"
        reproduction = f"{collection}/sec-x-{annee}-maths{numero}-{rubrique}.pdf"
        if annee >= 1995 and option == "P":
            sujet, second, origine = reproduction, ups, f"l’UPS, notice {notice}"
        else:
            second, origine = reproduction, "Sujets et Corrigés"
        complements.append(DocumentComplementaire("sujet", f"Second exemplaire, {origine}", second))
    if annee >= 1995:
        provenance = (
            f"École polytechnique, option {option}′ du concours de {annee}. "
            f"Le calendrier officiel nomme cette option. L’UPS classe la notice {notice} "
            f"dans la rubrique {rubrique}."
        )
    else:
        libelle = {"M": "M′", "P": "P′", "M-P": "M′ et P′"}[option]
        provenance = (
            f"École polytechnique, concours de {annee}. Le fac-similé de la notice UPS "
            f"{notice} porte la mention {libelle}."
        )
        if (annee, option) == (1987, "M-P"):
            provenance += (
                " Les questions II.3 et une partie de III diffèrent selon l’option. "
                "Les feuillets 2 à 5 indiquent les deux parcours."
            )
        elif (annee, option) == (1989, "M-P"):
            provenance += (
                " Le fac-similé réserve 1.d, 2.c, 8.c, 9.b et 12 aux candidats M′. "
                "En 10.b la consigne supplémentaire de distinction de cas est réservée à P′."
            )
        elif option == "M-P":
            provenance += " La garde précise les parties à traiter selon l’option."
    return EpreuveExterne(
        "X",
        options[option],
        intitule,
        annee,
        sujet,
        sujet_provenance=provenance,
        documents_complementaires=(*complements, _notice_annuelle(annee)),
        modalite="écrit" if annee <= 1989 else None,
    )


def epreuve_ta(annee: int, rang: str, document_ups: str) -> EpreuveExterne:
    """Épreuve du concours commun dont la garde attribue le recrutement T.A. à l’X."""
    intitule = {
        "1": "Première épreuve de mathématiques",
        "2": "Deuxième épreuve de mathématiques",
        "p": "Épreuve pratique de mathématiques",
    }[rang]
    notice = f"m{annee % 100:02}mi{rang}"
    provenance = (
        f"Mines-Ponts (X, option T.A.). Le fac-similé UPS de la notice {notice} "
        "désigne l’École polytechnique dans la liste des écoles pour l’option T.A."
    )
    if rang != "2":
        provenance += " L’épreuve est commune aux options M, P′ et T.A. du concours commun."
    return EpreuveExterne(
        "X",
        "TA",
        intitule,
        annee,
        _sujet_ups(document_ups),
        sujet_provenance=provenance,
        documents_complementaires=(_notice_annuelle(annee),),
        modalite="pratique" if rang == "p" else "écrit",
    )
