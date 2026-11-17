"""ENM, concours de recrutement d'auditeurs de justice, session 2025 : épreuves d'admissibilité.

Relevé du 2026-11-17 sur https://www.enm.justice.fr/concours/ressources-utiles (« Annales concours
2025 », « Rapport de la présidente du jury session 2025 »). Les annales sont un ZIP qui contient un
ZIP (`ANNALES CRAJ 2025.zip`) plus `Droit public 1ersCA2025.pdf` : la notation `a.zip#b.zip#c.pdf`
descend dans l'archive imbriquée. Pages de garde lues : « (Premiers | Deuxième | Troisième)
concours de recrutement d'auditeurs de justice, session 2025 ». La filière nomme les concours
couverts par le sujet (1er, 2e, 3e) ; un sujet commun n'est déclaré qu'une fois, dans la matière.

Archive interne à répertoire central périmé (fichier modifié après coup) : `zipfile` ne lit que 4
des 8 PDF ; `download._extraire_membre` relit les autres par leurs en-têtes locaux (2026-11-17).
Le rapport de la présidente du jury (67 pages, extrait de la délibération du CA du 16 mars 2026)
est commun à tous les concours et épreuves de la session.
"""

from ..banques import EpreuveExterne

_ZIP = (
    "https://www.enm.justice.fr/api/getFile/sites/default/files/2026-03/1-ANNALES%20CRAJ%202025.zip"
)
_DOSSIER = "1-ANNALES%20CRAJ%202025"
_INTERNE = f"{_ZIP}#{_DOSSIER}/ANNALES%20CRAJ%202025.zip#"
_RAPPORT = (
    "https://www.enm.justice.fr/api/getFile/sites/default/files/2026-03/"
    "Rapport%20psdte%20jury%20concours%20ADJ%202025%20-%20CA%2016%2003%202026.pdf"
)

EPREUVES = [
    EpreuveExterne("ENM", "Auditeurs", f"{matiere} ({filiere})", 2025, sujet, _RAPPORT)
    for filiere, matiere, sujet in (
        (
            "1er concours",
            "Composition de droit civil",
            f"{_INTERNE}composition%20sujet%20principal%201ersCA2025.pdf",
        ),
        (
            "1er concours",
            "Cas pratique de droit pénal",
            f"{_INTERNE}CP%20principal%201er%20CA2025.pdf",
        ),
        (
            "1er concours",
            "Droit public",
            f"{_ZIP}#{_DOSSIER}/Droit%20public%201ersCA2025.pdf",
        ),
        (
            "1er-2e concours",
            "Question de société",
            f"{_INTERNE}CMC%20sujet%20principal%201ers2eCA2025.pdf",
        ),
        (
            "2e-3e concours",
            "Cas pratique de droit pénal",
            f"{_INTERNE}CP%20p%C3%A9nal%20%202e3eme%20CA%202025.pdf",
        ),
        ("2e-3e concours", "Cas pratique de droit civil", f"{_INTERNE}CPC%202e3eCA2025.pdf"),
        (
            "1er-2e-3e concours",
            "Note de synthèse",
            f"{_INTERNE}Note%20de%20synth%C3%A8se%20-%201ers2e3eCA2025.pdf",
        ),
        ("3e concours", "QRC de droit civil", f"{_INTERNE}QRC%20civil%203eCA2025.pdf"),
        ("3e concours", "QRC de droit pénal", f"{_INTERNE}QRC%20p%C3%A9nal%203eCA2025.pdf"),
    )
]
