"""Huit sujets de l’oral d’espagnol LV2 de l’ENS Paris-Saclay en 2019."""

from ..banques import DocumentComplementaire, EpreuveExterne

ARCHIVES = "https://ens-paris-saclay.fr/sites/default/files/CONCOURS"
PREMIERE_ANNEE = f"{ARCHIVES}/ANNALES_1C/1C_LE_Anglais"
CYCLE_MASTER = f"{ARCHIVES}/ANNALES_2C/2C_Anglais"
RAPPORT = f"{PREMIERE_ANNEE}/2019_Rapport_Oraux_LE_Anglais_LV2_Espagnol.pdf"
SUJETS_COMMUNS = {1, 2, 4, 5, 6, 7}

TIRAGES = (
    (1, "El Estado"),
    (2, "Perdón es una palabra castellana"),
    (3, "Cuba tiene secuestrada a Venezuela"),
    (4, "El miedo no es tonto"),
    (5, "La paz colombiana es demasiado valiosa como para abandonarla"),
    (6, "Europa protege"),
    (7, "Formación del espíritu supremacista"),
    (8, "México: el violento país que AMLO no tiene bajo control"),
)


def _oral(numero: int, titre: str) -> EpreuveExterne:
    provenance = (
        f"Le sujet {numero} donne le texte « {titre} ». Le rapport de première année "
        "décrit le compte rendu, le commentaire et l’échange avec le jury."
    )
    complements = ()
    if numero in SUJETS_COMMUNS:
        provenance += " Le cycle master anglais publie le même PDF."
        complements = (
            DocumentComplementaire(
                "sujet",
                "Même texte dans les annales du cycle master",
                f"{CYCLE_MASTER}/2019_Sujet_2Canglais_LV2_Espagnol{numero:02}.pdf",
            ),
        )
    return EpreuveExterne(
        "ENS Paris-Saclay",
        "BEL anglais",
        f"Espagnol LV2 (oral, sujet {numero})",
        2019,
        f"{PREMIERE_ANNEE}/2019_Sujet_oraux_LE_Anglais_LV2_Espagnol_{numero:02}.pdf",
        RAPPORT,
        sujet_provenance=provenance,
        documents_complementaires=complements,
    )


EPREUVES = [_oral(numero, titre) for numero, titre in TIRAGES]
