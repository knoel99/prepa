"""Français et langues des ENS, écrits communs aux filières MP et PC en 2010."""

from ..banques import EpreuveExterne

_ARCHIVE = "https://www.ens.psl.eu/IMG/file/concours/2010/"
EPREUVES = [
    EpreuveExterne(
        "ENS",
        "MP-PC",
        "Français",
        2010,
        _ARCHIVE + "MPI/mp-sujet-francais.pdf",
        _ARCHIVE + "MPI/mp-ecrit-francais.pdf",
        sujet_provenance=(
            "La garde 10.08M&P attribue la dissertation de quatre heures aux ENS de Paris, "
            "Lyon et Cachan. Elle invite à discuter Gobseck à partir de Molière, Zola et Simmel."
        ),
    ),
]

for langue, option, page, rapport in (
    ("Allemand", "LV1", 2, None),
    ("Anglais", "LV1", 3, None),
    ("Espagnol", "LV1", 4, None),
    ("Italien", "LV1", 5, "MPI/mp-ecrit-italien-lv1.pdf"),
    ("Russe", "LV1", 6, None),
    ("Allemand", "LE2", 2, "MPI/mp-ecrit-allemand-le2.pdf"),
    ("Anglais", "LE2", 3, None),
    ("Arabe", "LE2", 4, None),
    ("Chinois", "LE2", 5, "MPI/mp-ecrit-chinois-le2.pdf"),
    ("Espagnol", "LE2", 6, None),
    ("Italien", "LE2", 7, None),
    ("Japonais", "LE2", 8, None),
    ("Portugais", "LE2", 9, "PC/pc-ecrit-portugais-le2.pdf"),
    ("Russe", "LE2", 10, None),
    ("Grec ancien", "LE2", 11, "PC/pc-ecrit-grec.pdf"),
    ("Latin", "LE2", 12, "MPI/mp-ecrit-latin-le2.pdf"),
):
    ecoles = "Paris, Lyon et Cachan" if option == "LV1" else "Paris et Cachan"
    divergence = (
        " Le rapport placé sous « Italien LE2 » dans l’index PC porte sur la télévision "
        "interactive. Le texte de la page 7 traite des produits agroalimentaires de terroir."
        if (langue, option) == ("Italien", "LE2")
        else ""
    )
    EPREUVES.append(
        EpreuveExterne(
            "ENS",
            "MP-PC",
            f"{langue} ({option})",
            2010,
            _ARCHIVE + f"MPI/mp-sujet-{option.lower()}.pdf#page={page}",
            _ARCHIVE + rapport if rapport else None,
            sujet_provenance=(
                f"La garde du fascicule attribue cette épreuve de deux heures aux ENS de {ecoles}. "
                f"Le sujet de {langue.lower()} figure page {page}.{divergence}"
            ),
        )
    )
