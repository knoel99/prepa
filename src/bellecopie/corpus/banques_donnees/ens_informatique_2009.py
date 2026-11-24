"""Écrits d’informatique de Polytechnique et des ENS, session 2009."""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "ENS",
        "MP",
        "Informatique",
        2009,
        "https://banques-ecoles.fr/cms/wp-content/data/filiere-mp/annales-de-la-banque-mp/session-2009/ecrit-sujet-2009-mp_informatique.pdf",
        "https://www.ens.psl.eu/IMG/file/concours/2009/MP/mp2009_ecrit_Info.pdf",
        sujet_provenance=(
            "Le cahier de quatre heures est commun aux ENS de Paris, Lyon et Cachan pour le "
            "groupe I de MP. Le sujet étudie les rotations et les repliages de mots. Le "
            "rapport du jury de 2009 est conservé par l’ENS de Paris."
        ),
    ),
    EpreuveExterne(
        "ENS",
        "MP",
        "Mathématiques-informatique",
        2009,
        "https://banques-ecoles.fr/cms/wp-content/data/filiere-mp/annales-de-la-banque-i/session-2009/sujet-ecrit-2009-i_mathematiques_informatique.pdf",
        "https://banques-ecoles.fr/cms/wp-content/data/filiere-mp/rapports-des-jurys-de-la-banque-i/session-2009/rapport-2009-i_ecrit_mathematique_informatique.pdf",
        sujet_provenance=(
            "Le cahier de quatre heures est commun aux ENS de Paris, Lyon et Cachan pour le "
            "groupe I de MP."
        ),
    ),
]
