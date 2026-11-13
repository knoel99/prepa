"""Concours Centrale-Supélec, session 2023 : 28 épreuves écrites.

Sujets : concours-centrale-supelec.fr/sujets-rapports (onglet de chaque filière), page de garde
contrôlée (« <épreuve> <filières> 2023 ») ; un sujet commun à plusieurs onglets porte la
filière composée, comme en 2026. Rapport de jury : un document par filière couvrant toutes ses
épreuves (MP 126 p., MPI 100 p., PC 141 p., PSI 150 p., TSI 106 p.) ; une épreuve commune
reçoit celui de sa première filière.
"""

from ._centrale import centrale

_RAPPORTS = {
    "MP": "https://www.concours-centrale-supelec.fr/sites/default/files/documents/Rapport%20des%20%C3%A9preuves%20du%20concours%20Centrale-Sup%C3%A9lec%20pour%20la%20fili%C3%A8re%20MP%20en%202023.pdf",
    "MPI": "https://www.concours-centrale-supelec.fr/sites/default/files/documents/Rapport%20des%20%C3%A9preuves%20du%20concours%20Centrale-Sup%C3%A9lec%20pour%20la%20fili%C3%A8re%20MPI%20en%202023.pdf",
    "PC": "https://www.concours-centrale-supelec.fr/sites/default/files/documents/Rapport%20des%20%C3%A9preuves%20du%20concours%20Centrale-Sup%C3%A9lec%20pour%20la%20fili%C3%A8re%20PC%20en%202023.pdf",
    "PSI": "https://www.concours-centrale-supelec.fr/sites/default/files/documents/Rapport%20des%20%C3%A9preuves%20du%20concours%20Centrale-Sup%C3%A9lec%20pour%20la%20fili%C3%A8re%20PSI%20en%202023.pdf",
    "TSI": "https://www.concours-centrale-supelec.fr/sites/default/files/documents/Rapport%20des%20%C3%A9preuves%20du%20concours%20Centrale-Sup%C3%A9lec%20pour%20la%20fili%C3%A8re%20TSI%20en%202023.pdf",
}


def _e(filiere: str, matiere: str, chemin: str):
    return centrale(2023, filiere, matiere, chemin, _RAPPORTS.get(filiere.split("-")[0]))


EPREUVES = [
    _e("MP", "Physique-chimie 1", "documents/P056%2BDR.pdf"),
    _e("MP", "Physique-chimie 2", "documents/P059.pdf"),
    _e("MP", "Informatique", "documents/I014.pdf"),
    _e("MP", "Sciences industrielles", "documents/S017.pdf"),
    _e("MP-MPI", "Maths 1", "2025-01/M048.pdf"),
    _e("MP-MPI", "Maths 2", "documents/M049.pdf"),
    _e("MP-MPI-PC-PSI", "Rédaction", "documents/R083.pdf"),
    # Recueil de toutes les langues (29 p.), l'anglais en tête.
    _e("MP-MPI-PC-PSI", "Anglais", "documents/Langues%20vivantes%20MP-MPI-PC-PSI%202023.pdf"),
    _e("MPI", "Physique-chimie 1", "documents/P062.pdf"),
    _e("MPI", "Physique-chimie 2", "documents/P061%2BDR.pdf"),
    _e("MPI", "Informatique", "documents/I012.pdf"),
    _e("PC", "Maths 1", "documents/M061.pdf"),
    _e("PC", "Maths 2", "documents/M045.pdf"),
    _e("PC", "Physique 1", "documents/P052.pdf"),
    _e("PC", "Physique 2", "documents/P032.pdf"),
    _e("PC", "Chimie", "documents/X007.pdf"),
    _e("PSI", "Maths 1", "documents/M056.pdf"),
    _e("PSI", "Maths 2", "documents/M014.pdf"),
    _e("PSI", "Physique-chimie 1", "documents/P054.pdf"),
    _e("PSI", "Physique-chimie 2", "documents/P066%2BDR.pdf"),
    _e("PSI", "Sciences industrielles", "documents/S018.pdf"),
    _e("TSI", "Maths 1", "documents/M058.pdf"),
    _e("TSI", "Maths 2", "documents/M059.pdf"),
    _e("TSI", "Physique-chimie 1", "documents/P065%2BDR.pdf"),
    _e("TSI", "Physique-chimie 2", "documents/P046.pdf"),
    _e("TSI", "Sciences industrielles", "documents/S019%2BDR.pdf"),
    _e("TSI", "Rédaction", "documents/R097.pdf"),
    # Recueil de toutes les langues (29 p.), l'anglais en tête.
    _e("TSI", "Anglais", "documents/Langues%20vivantes%20TSI%202023.pdf"),
]
