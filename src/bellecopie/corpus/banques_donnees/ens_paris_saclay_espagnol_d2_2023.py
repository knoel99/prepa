"""Épreuve orale d’espagnol du concours économie-gestion de Paris-Saclay en 2023."""

from ..banques import DocumentComplementaire, EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "ENS Paris-Saclay",
        "Économie-gestion option 1",
        "Espagnol (oral)",
        2023,
        "https://ens-paris-saclay.fr/sites/default/files/CONCOURS/ANNALES_1C/1C_D2_1/2023_EcoG1_rapport_oral_Espagnol.pdf#page=1",
        "https://ens-paris-saclay.fr/sites/default/files/CONCOURS/ANNALES_1C/1C_D2_1/2023_EcoG1_rapport_oral_Espagnol.pdf",
        sujet_provenance=(
            "Le jury annonce quatre textes et quatre enregistrements, puis en compte trois de "
            "chaque. Il nomme trois sujets audio et reproduit les trois textes de presse aux "
            "pages 3 à 6. DW Español conserve les émissions sur Félix Maradiaga et sur le conflit "
            "institutionnel en Colombie. Les bornes d’écoute restent inconnues."
        ),
        documents_complementaires=(
            DocumentComplementaire(
                "sujet",
                "Article 1 de Ignacio Martín, pages 3 et 4",
                "https://ens-paris-saclay.fr/sites/default/files/CONCOURS/ANNALES_1C/1C_D2_1/2023_EcoG1_rapport_oral_Espagnol.pdf#page=3",
            ),
            DocumentComplementaire(
                "sujet",
                "Article 2 de Renzo Gómez Vega, pages 4 et 5",
                "https://ens-paris-saclay.fr/sites/default/files/CONCOURS/ANNALES_1C/1C_D2_1/2023_EcoG1_rapport_oral_Espagnol.pdf#page=4",
            ),
            DocumentComplementaire(
                "sujet",
                "Article 3 de Camila Osorio, pages 5 et 6",
                "https://ens-paris-saclay.fr/sites/default/files/CONCOURS/ANNALES_1C/1C_D2_1/2023_EcoG1_rapport_oral_Espagnol.pdf#page=5",
            ),
            DocumentComplementaire(
                "sujet",
                "DW Español · El activista político nicaragüense Félix Maradiaga "
                "ha sido galardonado con el Premio al Valor 2023",
                "https://www.youtube.com/watch?v=vvkuaOOOxfY",
            ),
            DocumentComplementaire(
                "sujet",
                "DW Español · Disputa entre el presidente y el fiscal general de Colombia",
                "https://www.youtube.com/watch?v=Lt6lQDLmXRc",
            ),
        ),
    ),
]
