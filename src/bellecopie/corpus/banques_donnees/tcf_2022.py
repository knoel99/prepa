"""Expression écrite du TCF tout public, exemple officiel EE00demo2022."""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "TCF",
        "Tout public",
        "Expression écrite",
        2022,
        "https://www.france-education-international.fr/document/tcf-tp-qc-ca-exemple-epreuve-ee",
        lien_seulement=True,
    ),
]
