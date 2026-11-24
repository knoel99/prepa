"""Archives des concours de l’ENS-PSL, session 2017."""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne("ENS-PSL", voie, matiere, 2017, sujet, rapport, sujet_provenance=precision)
    for voie, matiere, sujet, rapport, precision in (
        (
            "Sélection internationale Lettres",
            "Études cognitives — Fodor et le problème corps-esprit (oral)",
            "https://www.ens.psl.eu/sites/default/files/etudes-cognitives-oral.pdf",
            None,
            "Le questionnaire bilingue demande de lire The Mind-Body Problem jusqu’à la "
            "page 122. Le texte de Jerry A. Fodor paru en janvier 1981 est identifié par "
            "son DOI 10.1038/scientificamerican0181-114.",
        ),
        (
            "Sélection internationale Lettres",
            "Études politiques — Brabant et la recherche en ONG (oral)",
            "https://www.ens.psl.eu/sites/default/files/et.politiques-oral-si17.pdf",
            None,
            "Commenter le passage de Justine Brabant sur la position du chercheur dans "
            "une organisation non gouvernementale.",
        ),
        (
            "Sélection internationale Lettres",
            "Histoire — les réfugiés arméniens en France (oral)",
            "https://www.ens.psl.eu/sites/default/files/histoire-oral1.pdf",
            "https://www.ens.psl.eu/sites/default/files/rapport_s.i._histoire_2017.pdf",
            "Commenter les rapports entre réfugiés arméniens et administration française "
            "dans les années 1920.",
        ),
        (
            "Sélection internationale Lettres",
            "Histoire — la vie religieuse à Buenos Aires (oral)",
            "https://www.ens.psl.eu/sites/default/files/histoire-oral2.pdf",
            "https://www.ens.psl.eu/sites/default/files/rapport_s.i._histoire_2017.pdf",
            "Commenter le document sur la vie religieuse à Buenos Aires au XVIIIe siècle.",
        ),
        (
            "Sélection internationale Lettres",
            "Histoire — le géographe Ibn Hawqal (oral)",
            "https://www.ens.psl.eu/sites/default/files/histoire-oral3.pdf",
            "https://www.ens.psl.eu/sites/default/files/rapport_s.i._histoire_2017.pdf",
            "Commenter les objectifs, les sources et les méthodes du géographe au Xe siècle.",
        ),
        (
            "Sélection internationale Lettres",
            "Philosophie — Comment se passe-t-on de la notion de race (oral)",
            "https://www.ens.psl.eu/sites/default/files/philo-oral-sil17-sujet1.pdf",
            None,
            "Développer la question « Comment se passe-t-on de la notion de race ? ».",
        ),
        (
            "Sélection internationale Lettres",
            "Philosophie — Le pouvoir est-il un théâtre (oral)",
            "https://www.ens.psl.eu/sites/default/files/philo-oral-sil17-sujet2.pdf",
            None,
            "Développer la question « Le pouvoir est-il un théâtre ? ».",
        ),
        (
            "Sélection internationale Lettres",
            "Philosophie — Qu’est-ce qui fait le monde (oral)",
            "https://www.ens.psl.eu/sites/default/files/philo-oral-sil17-sujet3.pdf",
            None,
            "Développer la question « Qu’est-ce qui fait le monde ? ».",
        ),
        (
            "Sélection internationale Lettres",
            "Philosophie — Pourquoi doute-t-on (oral)",
            "https://www.ens.psl.eu/sites/default/files/philo-oral-sil17-sujet4.pdf",
            None,
            "Développer la question « Pourquoi doute-t-on ? ».",
        ),
        (
            "Sélection internationale Lettres",
            "Philosophie — Comment une communauté trouve-t-elle son identité (oral)",
            "https://www.ens.psl.eu/sites/default/files/philo-oral-sil17-sujet5.pdf",
            None,
            "Développer la question « Comment une communauté trouve-t-elle son identité ? ».",
        ),
        (
            "Sélection internationale Lettres",
            "Sociologie — Fresia et les fonctionnaires du HCR (oral)",
            "https://www.ens.psl.eu/sites/default/files/sociologie-oralsi2017.pdf",
            None,
            "Pages 1 et 2 du recueil. Commenter le passage sur la construction d’une "
            "identité professionnelle transnationale.",
        ),
        (
            "Sélection internationale Lettres",
            "Sociologie — Casella Colombeau et le contrôle des frontières (oral)",
            "https://www.ens.psl.eu/sites/default/files/sociologie-oralsi2017.pdf",
            None,
            "Pages 3 et 4 du recueil. Étudier la frontière à partir du travail des policiers.",
        ),
    )
]
