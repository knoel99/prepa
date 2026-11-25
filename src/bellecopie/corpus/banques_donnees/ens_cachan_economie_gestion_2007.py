"""Épreuves du concours de l’ENS de Cachan, archives de Rennes, session 2007."""

from ..banques import DocumentComplementaire, EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "ENS Paris-Saclay",
        "Économie-gestion option 1",
        "Mathématiques et statistiques",
        2007,
        "https://www.ens-rennes.fr/medias/fichier/annales-2007-concours-d1_1423059780504-pdf#page=15",
        None,
        sujet_provenance=(
            "Le recueil de Rennes contient aussi le cahier C1792. Cette épreuve "
            "d’économie-gestion figure aux pages 15 à 19. En 2007, l’article 12 de "
            "l’arrêté du 28 novembre 2006 rattache cet intitulé au concours économie et "
            "gestion de l’ENS de Cachan, option I."
        ),
        documents_complementaires=(
            DocumentComplementaire(
                "sujet",
                "Arrêté du 28 novembre 2006, article 12",
                "https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000000241734",
            ),
        ),
    ),
    EpreuveExterne(
        "ENS Paris-Saclay",
        "Économie-gestion option 1",
        "Épreuve à option — dominante économique",
        2007,
        "https://www.ens-rennes.fr/medias/fichier/annales-2007-concours-d1_1423059780504-pdf#page=21",
        None,
        sujet_provenance=(
            "Le recueil de Rennes contient aussi le cahier C1793. Cette épreuve "
            "d’économie-gestion figure page 21. En 2007, l’article 12 de l’arrêté du 28 "
            "novembre 2006 rattache cet intitulé au concours économie et gestion de l’ENS "
            "de Cachan, option I."
        ),
        documents_complementaires=(
            DocumentComplementaire(
                "sujet",
                "Arrêté du 28 novembre 2006, article 12",
                "https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000000241734",
            ),
        ),
    ),
    EpreuveExterne(
        "ENS Paris-Saclay",
        "Économie-gestion option 1",
        "Épreuve à option — dominante gestion",
        2007,
        "https://www.ens-rennes.fr/medias/fichier/annales-2007-concours-d1_1423059780504-pdf#page=22",
        None,
        sujet_provenance=(
            "Le recueil de Rennes contient aussi le cahier C1793. Cette épreuve "
            "d’économie-gestion figure aux pages 22 à 25. En 2007, l’article 12 de "
            "l’arrêté du 28 novembre 2006 rattache cet intitulé au concours économie et "
            "gestion de l’ENS de Cachan, option I."
        ),
        documents_complementaires=(
            DocumentComplementaire(
                "sujet",
                "Arrêté du 28 novembre 2006, article 12",
                "https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000000241734",
            ),
        ),
    ),
]
