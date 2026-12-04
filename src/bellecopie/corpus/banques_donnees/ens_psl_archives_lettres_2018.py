"""Archives des concours de l’ENS-PSL, session 2018."""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne("ENS-PSL", voie, matiere, 2018, sujet, rapport, sujet_provenance=precision)
    for voie, matiere, sujet, rapport, precision in (
        (
            "Sélection internationale Lettres",
            "Langue française — intelligence artificielle et transhumanisme",
            "https://www.ens.psl.eu/sites/default/files/SIL%202018%20-%20Sujet%20Langue%20francaise.pdf",
            None,
            "Questions de compréhension, de langue et de rédaction à partir du texte distribué.",
        ),
        (
            "Sélection internationale Lettres",
            "Étude de documents — la démocratie en débat",
            "https://www.ens.psl.eu/sites/default/files/Epreuve%20sur%20documents%20SIL%202018.pdf",
            None,
            "Commentaire synthétique des pièces du dossier en quatre heures.",
        ),
        (
            "Sélection internationale Lettres",
            "Anthropologie — être anthropologue chez soi",
            "https://www.ens.psl.eu/sites/default/files/Sujets%20SIL%202018%20anthropologie%20ecrit.pdf",
            None,
            "Discuter le passage d’André Béteille sur la position sociale du chercheur et"
            " son point de vue.",
        ),
        (
            "Sélection internationale Lettres",
            "Économie — redistribuer",
            "https://www.ens.psl.eu/sites/default/files/ECO-ecrit.pdf",
            "https://www.ens.psl.eu/sites/default/files/rapport_sil_economie_2018.pdf",
            "Un même sujet est présenté en français et en anglais.",
        ),
        (
            "Sélection internationale Lettres",
            "Études classiques — les philosophes rois",
            "https://www.ens.psl.eu/sites/default/files/LettresClassiquesEcrit-SIL2018.pdf",
            "https://www.ens.psl.eu/sites/default/files/rapport-sil18-etudes-classiques.pdf",
            "Commenter l’argument du livre V de la République de Platon sur le pouvoir et"
            " la philosophie.",
        ),
        (
            "Sélection internationale Lettres",
            "Cinéma — la caméra-stylo d’Alexandre Astruc",
            "https://www.ens.psl.eu/sites/default/files/Sujet%20ecrit%20cinema%20SIL.pdf",
            None,
            "Commentaire d’un extrait de « Naissance d’une nouvelle avant-garde : la "
            "caméra-stylo », publié en 1948.",
        ),
        (
            "Sélection internationale Lettres",
            "Études cognitives — coordination et présuppositions",
            "https://www.ens.psl.eu/sites/default/files/CogSci_sujet%20ecrit%20SIL%202018.pdf",
            None,
            "Les deux parties portent sur les travaux de Grueneisen, Wyman et Tomasello "
            "puis de Chemla et Bott. Les annexes distribuées figurent au registre.",
        ),
        (
            "Sélection internationale Lettres",
            "Études politiques — Tocqueville et l’expérience politique",
            "https://www.ens.psl.eu/sites/default/files/Ecrit-SIL%202018%20etudes%20politiques.pdf",
            None,
            "Commenter le passage de De la démocratie en Amérique sur les habitudes et "
            "l’expérience pratique des Américains.",
        ),
        (
            "Sélection internationale Lettres",
            "Histoire — le point de vue de l’historien",
            "https://www.ens.psl.eu/sites/default/files/Sujet%20ecrit%20specialite%20histoire%202018.pdf",
            "https://www.ens.psl.eu/sites/default/files/rapport_2018_histoire.pdf",
            "Discuter la notion de point de vue à partir de Patrick Boucheron et "
            "d’exemples historiques.",
        ),
        (
            "Sélection internationale Lettres",
            "Histoire de l’art — collectionner",
            "https://www.ens.psl.eu/sites/default/files/SIL-Histoire%20de%20l_Art%20sujet%20ecrit%202018.pdf",
            "https://www.ens.psl.eu/sites/default/files/sil_2018_rapport_ha.pdf",
            "Dissertation de quatre heures à partir des reproductions jointes et d’autres"
            " exemples.",
        ),
        (
            "Sélection internationale Lettres",
            "Linguistique",
            "https://www.ens.psl.eu/sites/default/files/Epreuve_ecrite_linguistique_2018.pdf",
            None,
            "Trois exercices sont réunis dans un cahier de quatorze pages.",
        ),
        (
            "Sélection internationale Lettres",
            "Philosophie — la traduction",
            "https://www.ens.psl.eu/sites/default/files/ecrit-philo-SIL2018.pdf",
            None,
            "Le sujet demande de développer et commenter la notion de traduction.",
        ),
        (
            "Sélection internationale Lettres",
            "Sociologie — la division du travail contrainte",
            "https://www.ens.psl.eu/sites/default/files/Ecrit-SIL%202018%20sociologie.pdf",
            None,
            "À partir de Durkheim, mettre en relation le droit, les inégalités et la "
            "justice sociale.",
        ),
    )
]

EPREUVES.append(
    EpreuveExterne(
        "ENS-PSL",
        "Sélection internationale Lettres",
        "Littérature — Todorov et le pouvoir de la littérature",
        2018,
        "https://web.archive.org/web/20201230063138id_/https://www.ens.psl.eu/sites/default/files/SIL%202018%20Sujet%20ecrit%20litt.pdf",
        "https://www.ens.psl.eu/sites/default/files/rapport_sil_litterature_ecrit_2018.pdf",
        sujet_provenance=(
            "Le feuillet de la session reproduit l’extrait de La littérature en péril et "
            "demande de le commenter à partir des œuvres, des textes critiques et des "
            "expériences de lecture. Le rapport commente le même écrit."
        ),
    )
)
