"""Compositions de mathématiques de Polytechnique, voie MP, sessions 1997 à 1999."""

from ..banques import EpreuveExterne


def compositions(annee: int) -> list[EpreuveExterne]:
    """Les deux fac-similés conservés par la collection Sujets et Corrigés."""
    return [
        EpreuveExterne(
            "X",
            "MP",
            matiere,
            annee,
            f"https://www.sujetsetcorriges.fr/dl/X/Maths/MP/sec-x-{annee}-maths{numero}-MP.pdf",
            sujet_provenance=(
                "Fac-similé de la composition de l’École polytechnique, filière MP, "
                "conservé dans la collection Sujets et Corrigés."
            ),
        )
        for numero, matiere in (
            (1, "Première composition de mathématiques"),
            (2, "Deuxième composition de mathématiques"),
        )
    ]
