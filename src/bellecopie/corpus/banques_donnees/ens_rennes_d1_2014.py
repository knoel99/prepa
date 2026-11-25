"""Concours D1, session 2014, archives de l’ENS Rennes."""

from ..banques import DocumentComplementaire, EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "ENS Rennes",
        "D1",
        "Composition d’ordre économique",
        2014,
        "https://www.ens-rennes.fr/medias/fichier/2014-d1-economie_1421747156190-pdf",
        "https://www.ens-rennes.fr/medias/fichier/rapport-d1-2014-economie-ecrit_1423045973125-pdf",
        sujet_provenance=(
            "Sujet de dissertation « Faut-il cibler l’inflation ? ». Session du concours de "
            "l’ENS Rennes."
        ),
    ),
    EpreuveExterne(
        "ENS Rennes",
        "D1",
        "Droit civil",
        2014,
        "https://www.ens-rennes.fr/medias/fichier/2014-d1-droit-civil_1421746998552-pdf",
        "https://www.ens-rennes.fr/medias/fichier/rapport-d1-2014-droit-civil_1421747236230-pdf",
        sujet_provenance=(
            "Sujet de dissertation « Propriété et titre ». Session du concours de l’ENS Rennes."
        ),
    ),
    EpreuveExterne(
        "ENS Rennes",
        "D1",
        "Droit commercial",
        2014,
        "https://www.ens-rennes.fr/medias/fichier/2014-d1-option-droit-commercial-et-droit-public_1421747263648-pdf#page=2",
        "https://www.ens-rennes.fr/medias/fichier/rapport-d1-2014-droit-commercial_1421747244391-pdf",
        sujet_provenance=(
            "Sujet de dissertation « Le patrimoine du commerçant ». Session du concours de "
            "l’ENS Rennes."
        ),
    ),
    EpreuveExterne(
        "ENS Rennes",
        "D1",
        "Droit public",
        2014,
        "https://www.ens-rennes.fr/medias/fichier/2014-d1-option-droit-commercial-et-droit-public_1421747263648-pdf#page=2",
        "https://www.ens-rennes.fr/medias/fichier/rapport-d1-2014-droit-public_1421747306282-pdf",
        sujet_provenance=(
            "Sujet de dissertation « L’ordre public ». Session du concours de l’ENS Rennes."
        ),
    ),
    EpreuveExterne(
        "ENS Rennes",
        "D1",
        "Mathématiques appliquées",
        2014,
        "https://www.ens-rennes.fr/medias/fichier/2014-d1-option-mathematiques_1421747191524-pdf",
        "https://www.ens-rennes.fr/medias/fichier/rapport-d1-2014-maths_1421747323570-pdf",
        sujet_provenance=(
            "Les exercices de mathématiques appliquées et statistiques occupent les pages 1 "
            "à 6 du PDF publié séparément. Session du concours de l’ENS Rennes."
        ),
    ),
    EpreuveExterne(
        "ENS Rennes",
        "D1",
        "Allemand",
        2014,
        "https://www.ens-rennes.fr/medias/fichier/rapport-d1-2014-allemand-ecrit_1421747223975-pdf#page=3",
        "https://www.ens-rennes.fr/medias/fichier/rapport-d1-2014-allemand-ecrit_1421747223975-pdf",
        sujet_provenance=(
            "La page 3 du rapport reproduit la question de rédaction. Le feuillet original "
            "avec la version reste à retrouver. Session du concours de l’ENS Rennes."
        ),
    ),
    EpreuveExterne(
        "ENS Rennes",
        "D1",
        "Anglais",
        2014,
        "https://www.ens-rennes.fr/medias/fichier/rapport-d1-2014-anglais-ecrit_1421747229906-pdf#page=3",
        "https://www.ens-rennes.fr/medias/fichier/rapport-d1-2014-anglais-ecrit_1421747229906-pdf",
        sujet_provenance=(
            "La page 3 du rapport reproduit la question de rédaction. Le feuillet original "
            "avec la version reste à retrouver. Session du concours de l’ENS Rennes."
        ),
    ),
    EpreuveExterne(
        "ENS Rennes",
        "D1",
        "Entretien (oral)",
        2014,
        "https://www.ens-rennes.fr/medias/fichier/2014-d1-entretien-1re-partie_1421747173541-pdf",
        "https://www.ens-rennes.fr/medias/fichier/rapport-d1-2014-oral-entretien_1421747342683-pdf",
        sujet_provenance=(
            "L’école publie deux fascicules de textes pour l’entretien, de 15 et 14 pages. "
            "Session du concours de l’ENS Rennes."
        ),
        documents_complementaires=(
            DocumentComplementaire(
                "sujet",
                "Deuxième fascicule de textes de l’entretien",
                "https://www.ens-rennes.fr/medias/fichier/2014-d1-entretien-2e-partie_1421747180064-pdf",
            ),
        ),
    ),
]
