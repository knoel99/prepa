"""Épreuve orale d’espagnol du concours économie-gestion de Paris-Saclay en 2025."""

from ..banques import DocumentComplementaire, EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "ENS Paris-Saclay",
        "Économie-gestion option 1",
        "Espagnol (oral)",
        2025,
        "https://ens-paris-saclay.fr/sites/default/files/CONCOURS/ANNALES_1C/1C_D2_1/2025/rapports/2025_EcoG1_Rapport_Espagnol_oral.pdf#page=1",
        "https://ens-paris-saclay.fr/sites/default/files/CONCOURS/ANNALES_1C/1C_D2_1/2025/rapports/2025_EcoG1_Rapport_Espagnol_oral.pdf",
        sujet_provenance=(
            "Le jury cite trois émissions de BBC News Mundo, CNN en Español et DW "
            "Español. Pour les "
            "disparitions au Mexique, DW affiche le 17 janvier et le rapport indique le "
            "18 janvier. "
            "Les bornes et la durée des extraits écoutés restent inconnues."
        ),
        documents_complementaires=(
            DocumentComplementaire(
                "sujet",
                "BBC News Mundo — DANA en Valencia. ¿Qué falló 3 razones que explican lo "
                "mortales que fueron las inundaciones",
                "https://www.youtube.com/watch?v=I3KajSdJZ14",
            ),
            DocumentComplementaire(
                "sujet",
                "CNN en Español — Javier Milei retira a Argentina de la OMS",
                "https://www.youtube.com/watch?v=8sWABJQmW50",
            ),
            DocumentComplementaire(
                "sujet",
                "DW Español — Más 121.000 desaparecidos se cuentan en México, según cifras "
                "oficiales",
                "https://www.youtube.com/watch?v=3FvHL1Nd_sk",
            ),
        ),
    ),
]
