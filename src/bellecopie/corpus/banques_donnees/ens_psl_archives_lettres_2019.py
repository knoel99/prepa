"""Archives des concours de l’ENS-PSL, session 2019."""

from ..banques import DocumentComplementaire, EpreuveExterne

EPREUVES = [
    EpreuveExterne("ENS-PSL", voie, matiere, 2019, sujet, rapport, sujet_provenance=precision)
    for voie, matiere, sujet, rapport, precision in (
        (
            "Sélection internationale Lettres",
            "Langue française — la surveillance",
            "https://www.ens.psl.eu/sites/default/files/sil_2019_-_sujet_langue_francaise.pdf",
            None,
            "Les questions de compréhension, de langue et de rédaction se rapportent au "
            "texte du dossier.",
        ),
        (
            "Sélection internationale Lettres",
            "Économie — à quoi sert l’épargne",
            "https://www.ens.psl.eu/sites/default/files/economie-ecrit-sil2019.pdf",
            None,
            "Un même sujet est présenté en français et en anglais.",
        ),
        (
            "Sélection internationale Lettres",
            "Études classiques — l’héritage grec et latin",
            "https://www.ens.psl.eu/sites/default/files/lettres-classiques-archeologie-ecrit-sil2019.pdf",
            None,
            "Discussion du « bien pour toujours » de Thucydide et des héritages de l’Antiquité.",
        ),
        (
            "Sélection internationale Lettres",
            "Cinéma — les arts selon Alain Badiou",
            "https://www.ens.psl.eu/sites/default/files/cinema-sil2019.pdf",
            None,
            "Illustrer et commenter le propos de Badiou sur les emprunts du septième art "
            "aux six autres arts.",
        ),
        (
            "Sélection internationale Lettres",
            "Études cognitives — conscience et action conjointe",
            "https://www.ens.psl.eu/sites/default/files/cogsci_sujet_ecrit_sil_2019.pdf",
            None,
            "Deux séries de questions accompagnent les articles de Dehaene, Lau et "
            "Kouider puis de Bolt et Loehr.",
        ),
        (
            "Sélection internationale Lettres",
            "Études politiques — citoyenneté et nationalité",
            "https://www.ens.psl.eu/sites/default/files/etudes_politiques-ecrit-sil2019.pdf",
            None,
            "Dissertation de la session de février 2019.",
        ),
        (
            "Sélection internationale Lettres",
            "Histoire — les figures de l’historien",
            "https://www.ens.psl.eu/sites/default/files/histoire-ecrit-sil2019.pdf",
            None,
            "Discuter la distinction de Jacques Revel à partir des lectures historiques "
            "du candidat.",
        ),
        (
            "Sélection internationale Lettres",
            "Littérature — Beauvoir et la liberté du lecteur",
            "https://www.ens.psl.eu/sites/default/files/litterature-ecrit-sil2019.pdf",
            None,
            "Commenter les rapports entre lecture, liberté et valeurs de l’œuvre à partir"
            " du passage de Simone de Beauvoir.",
        ),
        (
            "Sélection internationale Lettres",
            "Philosophie — le mépris",
            "https://www.ens.psl.eu/sites/default/files/philosophie-ecrit-sil2019.pdf",
            None,
            "Développer et commenter la notion de mépris.",
        ),
        (
            "Sélection internationale Lettres",
            "Sociologie — les inégalités scolaires",
            "https://www.ens.psl.eu/sites/default/files/sociologie-ecrit-sil2019.pdf",
            None,
            "Commenter une proposition de Bourdieu et Passeron tirée des Héritiers à "
            "partir d’exemples empiriques.",
        ),
        (
            "CNEL Lettres",
            "Littérature — Germaine de Staël et les fictions",
            "https://www.ens.psl.eu/sites/default/files/cnel_2019_lila_sujet_litterature_francaise.pdf",
            None,
            "Deux questions sur les effets de la fiction et de la lecture à partir de "
            "l’Essai sur les fictions.",
        ),
        (
            "Sélection internationale Lettres",
            "Géographie — la production de la ville latino-américaine",
            "https://www.ens.psl.eu/sites/default/files/geographie-ecrit-sil2019.pdf",
            None,
            "L’école identifie comme sujet l’article d’Adrián Gorelik, traduit par "
            "Marie-France Prévôt-Schapira. Le PDF présente l’article intégral. La consigne"
            " précise adressée aux candidats reste à retrouver.",
        ),
    )
]

EPREUVES.append(
    EpreuveExterne(
        "ENS-PSL",
        "Sélection internationale Lettres",
        "Linguistique",
        2019,
        "https://www.ens.psl.eu/sites/default/files/sil_linguistique_2019_ecrit_eng.pdf",
        sujet_provenance=(
            "Versions française et anglaise des deux parties du même sujet. La première "
            "partie étudie notamment les deux lectures de « The towel dried again »."
        ),
        documents_complementaires=(
            DocumentComplementaire(
                "sujet",
                "Version française du sujet écrit",
                "https://web.archive.org/web/20240804223531id_/https://www.ens.psl.eu/sites/default/files/sil_linguistique_2019_ecrit_fr.pdf",
            ),
        ),
    )
)
