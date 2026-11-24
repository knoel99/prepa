"""Archives des concours de l’ENS-PSL, session 2016."""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne("ENS-PSL", voie, matiere, 2016, sujet, rapport, sujet_provenance=precision)
    for voie, matiere, sujet, rapport, precision in (
        (
            "Sélection internationale Lettres",
            "Langue française — le conspirationnisme",
            "https://www.ens.psl.eu/IMG/file/admission/SI_2016/L.FRANCAISE.pdf",
            None,
            "Questions de compréhension, de langue et de commentaire autour du texte de "
            "Gérald Bronner.",
        ),
        (
            "Sélection internationale Lettres",
            "Étude de documents — la violence",
            "https://www.ens.psl.eu/IMG/file/admission/SI_2016/CO.DOC.pdf",
            "https://www.ens.psl.eu/IMG/file/admission/SI_2016/Rapport-etude-documents.pdf",
            "Commentaire synthétique d’un dossier réunissant sept documents, dont les "
            "œuvres d’Annette Messager.",
        ),
        (
            "Sélection internationale Lettres",
            "Études cognitives — culture et détection des erreurs",
            "https://www.ens.psl.eu/IMG/file/admission/SI_2016/sujet%20e%CC%81crits%20SIL%202016.pdf",
            None,
            "Deux questionnaires, sur les articles de Sperber et Hirschfeld puis de Logan"
            " et Crump.",
        ),
        (
            "Sélection internationale Lettres",
            "Histoire — rationalité et démarche historique",
            "https://www.ens.psl.eu/IMG/file/admission/SI_2016/HISTOIRE.pdf",
            "https://www.ens.psl.eu/IMG/file/admission/SI_2016/Rapport%20S.I.%20Histoire%202016.pdf",
            "Discuter la démarche de l’histoire à partir d’une intervention de Reinhart "
            "Koselleck sur l’analyse rationnelle du matériau historique.",
        ),
        (
            "Sélection internationale Lettres",
            "Droit — la justice administrative",
            "https://www.ens.psl.eu/IMG/file/admission/SI_2016/DROIT-Ecrit.pdf",
            "https://www.ens.psl.eu/IMG/file/admission/SI_2016/Rapport-Hist.Philo.DROIT.pdf",
            "Quatre questions sur son origine, la séparation des juridictions, ses effets"
            " et la responsabilité de l’État.",
        ),
        (
            "Sélection internationale Lettres",
            "Littérature — Modiano et le lecteur",
            "https://www.ens.psl.eu/IMG/file/admission/SI_2016/LITTERATURE.pdf",
            None,
            "Commenter le rapport entre le roman et son lecteur en s’appuyant sur des "
            "lectures littéraires et critiques.",
        ),
        (
            "Sélection internationale Lettres",
            "Linguistique",
            "https://www.ens.psl.eu/IMG/file/admission/SI_2016/Ecrit_Linguistique.pdf",
            None,
            "Le dossier s’ouvre sur le système phonologique du lango. Les consignes et "
            "les documents distribués sont réunis dans quatorze pages.",
        ),
        (
            "Sélection internationale Lettres",
            "Histoire de l’art — l’optique dans l’art occidental",
            "https://www.ens.psl.eu/IMG/file/admission/SI_2016/DHTA.pdf",
            "https://www.ens.psl.eu/IMG/file/admission/SI_2016/RApport%20jury%20HA%202016.pdf",
            "Dissertation sur l’optique dans l’art occidental de la fin du Moyen Âge au "
            "XXe siècle. Les reproductions suivent la consigne.",
        ),
        (
            "Sélection internationale Lettres",
            "Philosophie — histoire, nécessité et hasard",
            "https://www.ens.psl.eu/IMG/file/admission/SI_2016/PHILO.pdf",
            None,
            "Expliquer et commenter le passage sur les conditions qui rendent possible "
            "une histoire proprement dite.",
        ),
        (
            "Sélection internationale Lettres",
            "Sociologie — Marcel Mauss et les relations économiques",
            "https://www.ens.psl.eu/IMG/file/admission/SI_2016/SOCIO-ANTHROPO.pdf",
            None,
            "Discuter à partir de l’Essai sur le don et d’exemples empiriques les "
            "rapports entre relations économiques et relations sociales.",
        ),
        (
            "Sélection internationale Lettres",
            "Études politiques — la professionnalisation de la vie politique",
            "https://www.ens.psl.eu/IMG/file/admission/SI_2016/ET.POLITIQUES.pdf",
            None,
            "Commenter le rapport entre recrutement, rémunération et indépendance des "
            "représentants à partir de Max Weber.",
        ),
        (
            "Sélection internationale Lettres",
            "Économie — les discriminations",
            "https://www.ens.psl.eu/IMG/file/admission/SI_2016/ECO-ecrit-SIL2016.pdf",
            "https://www.ens.psl.eu/IMG/file/admission/SI_2016/rapport%20SIL%20Economie%202016.pdf",
            "Développer le sujet « Les discriminations » à partir de connaissances en économie.",
        ),
    )
]
