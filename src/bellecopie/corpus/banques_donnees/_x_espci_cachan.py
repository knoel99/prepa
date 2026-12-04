"""Mathématiques des concours X–ESPCI (PC) et X–ENS Cachan (PSI), 1997 à 1999."""

from ..banques import DocumentComplementaire, EpreuveExterne
from ._x_ens_psi import ecrit_psi

_COLLECTION = "https://www.sujetsetcorriges.fr/dl/X/Maths"
_UPS = "https://prepas.org/index.php?module=Sujets&voir=get&file=doc-"


def exemplaire_ups(notice: str, document: str) -> DocumentComplementaire:
    return DocumentComplementaire(
        "sujet",
        f"Second exemplaire de l’énoncé conservé par l’UPS (notice {notice})",
        f"{_UPS}{document}",
    )


def compositions_pc(annee: int, premier: str, deuxieme: str) -> list[EpreuveExterne]:
    return [
        EpreuveExterne(
            "X",
            "PC",
            intitule,
            annee,
            f"{_COLLECTION}/PC/sec-x-{annee}-maths{numero}-PC.pdf",
            sujet_provenance=(
                "La garde nomme l’École polytechnique et l’ESPCI, option PC. "
                "Le fac-similé provient de la collection Sujets et Corrigés."
            ),
            documents_complementaires=(exemplaire_ups(f"m{annee % 100:02}xp{numero}", document),),
        )
        for numero, intitule, document in (
            (1, "Première composition de mathématiques", premier),
            (2, "Deuxième composition de mathématiques", deuxieme),
        )
    ]


def composition_psi(
    annee: int, document: str, provenance: str, reference: DocumentComplementaire
) -> EpreuveExterne:
    return ecrit_psi(
        annee,
        "Maths PSI",
        f"{_COLLECTION}/PSI/sec-x-{annee}-maths-PSI.pdf",
        provenance=provenance,
        complements=(exemplaire_ups(f"m{annee % 100:02}hsu", document), reference),
    )
