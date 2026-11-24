"""Archives des concours de l’ENS-PSL, session 2016."""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne("ENS-PSL", voie, matiere, 2016, sujet, rapport, sujet_provenance=precision)
    for voie, matiere, sujet, rapport, precision in (
        (
            "Sélection internationale Lettres",
            "Études cognitives — la modularité de l’esprit (oral)",
            "https://www.ens.psl.eu/IMG/file/admission/SI_2016/ORAL-SC.COG.pdf",
            None,
            "Préparer les questions sur la modularité massive à partir de Dan Sperber. Le"
            " texte distribué est joint.",
        ),
        (
            "Sélection internationale Lettres",
            "Histoire — les Croquants de Saintonge (oral)",
            "https://www.ens.psl.eu/IMG/file/admission/SI_2016/ORAL-HIST1.pdf",
            "https://www.ens.psl.eu/IMG/file/admission/SI_2016/Rapport%20S.I.%20Histoire%202016.pdf",
            "Commenter le document sur les Croquants de Saintonge en 1636.",
        ),
        (
            "Sélection internationale Lettres",
            "Histoire — la publication du Monologion (oral)",
            "https://www.ens.psl.eu/IMG/file/admission/SI_2016/ORAL-HIST2.pdf",
            "https://www.ens.psl.eu/IMG/file/admission/SI_2016/Rapport%20S.I.%20Histoire%202016.pdf",
            "Commenter la correspondance entre Anselme du Bec et Lanfranc autour de la "
            "publication du traité.",
        ),
        (
            "Sélection internationale Lettres",
            "Histoire — Bède et l’évêque d’York (oral)",
            "https://www.ens.psl.eu/IMG/file/admission/SI_2016/ORAL-HIST3.pdf",
            "https://www.ens.psl.eu/IMG/file/admission/SI_2016/Rapport%20S.I.%20Histoire%202016.pdf",
            "Commenter la lettre de Bède à Egbert, évêque d’York, du 5 novembre 734.",
        ),
        (
            "Sélection internationale Lettres",
            "Droit — Kelsen et l’État (oral)",
            "https://www.ens.psl.eu/IMG/file/admission/SI_2016/DROIT-Oral.pdf",
            "https://www.ens.psl.eu/IMG/file/admission/SI_2016/Rapport-Hist.Philo.DROIT.pdf",
            "Analyser et commenter le passage de la Théorie générale du droit et de l’État.",
        ),
        (
            "Sélection internationale Lettres",
            "Littérature — Romain Rolland et Tolstoï (oral)",
            "https://www.ens.psl.eu/IMG/file/admission/SI_2016/ORAUX-LITTERATURE-SIL2016.pdf",
            None,
            "Pages 1 et 2 du recueil. Commenter en une vingtaine de minutes le passage de"
            " la Vie de Tolstoï.",
        ),
        (
            "Sélection internationale Lettres",
            "Littérature — Du Bellay et le retour d’Ulysse (oral)",
            "https://www.ens.psl.eu/IMG/file/admission/SI_2016/ORAUX-LITTERATURE-SIL2016.pdf",
            None,
            "Pages 3 du recueil. Commenter, dans sa langue originale, le sonnet « Heureux"
            " qui, comme Ulysse ».",
        ),
        (
            "Sélection internationale Lettres",
            "Littérature — Giono et L’Homme qui plantait des arbres (oral)",
            "https://www.ens.psl.eu/IMG/file/admission/SI_2016/ORAUX-LITTERATURE-SIL2016.pdf",
            None,
            "Pages 4 du recueil. Commenter l’extrait du récit de Jean Giono.",
        ),
        (
            "Sélection internationale Lettres",
            "Littérature — Villon et la Ballade des pendus (oral)",
            "https://www.ens.psl.eu/IMG/file/admission/SI_2016/ORAUX-LITTERATURE-SIL2016.pdf",
            None,
            "Pages 5 et 6 du recueil. Commenter le poème qui s’ouvre sur « Frères humains"
            " ». Le document présente le texte ancien et une version en français moderne.",
        ),
        (
            "Sélection internationale Lettres",
            "Linguistique — erreurs phonologiques et sujet silencieux (oral)",
            "https://www.ens.psl.eu/IMG/file/admission/SI_2016/Oral_Linguistique.pdf",
            None,
            "Le même oral associe la phonologie des productions d’un locuteur aphasique "
            "et un exercice de syntaxe sur le sujet des infinitifs.",
        ),
        (
            "Sélection internationale Lettres",
            "Philosophie — Foucault et les rapports de pouvoir (oral)",
            "https://www.ens.psl.eu/IMG/file/admission/SI_2016/ORAUX-PHILO-SIL2016.pdf",
            None,
            "Pages 1 du recueil. Expliquer et commenter le passage attribué au candidat.",
        ),
        (
            "Sélection internationale Lettres",
            "Philosophie — Foucault et l’archéologie du savoir (oral)",
            "https://www.ens.psl.eu/IMG/file/admission/SI_2016/ORAUX-PHILO-SIL2016.pdf",
            None,
            "Pages 2 du recueil. Expliquer et commenter le passage attribué au candidat.",
        ),
        (
            "Sélection internationale Lettres",
            "Philosophie — Kant et le jugement de goût (oral)",
            "https://www.ens.psl.eu/IMG/file/admission/SI_2016/ORAUX-PHILO-SIL2016.pdf",
            None,
            "Pages 3 du recueil. Expliquer et commenter le passage attribué au candidat.",
        ),
        (
            "Sélection internationale Lettres",
            "Philosophie — Simone Weil et le passé (oral)",
            "https://www.ens.psl.eu/IMG/file/admission/SI_2016/ORAUX-PHILO-SIL2016.pdf",
            None,
            "Pages 4 du recueil. Expliquer et commenter le passage attribué au candidat.",
        ),
        (
            "Sélection internationale Lettres",
            "Philosophie — Merleau-Ponty et la science (oral)",
            "https://www.ens.psl.eu/IMG/file/admission/SI_2016/ORAUX-PHILO-SIL2016.pdf",
            None,
            "Pages 5 du recueil. Expliquer et commenter le passage attribué au candidat.",
        ),
        (
            "Sélection internationale Lettres",
            "Histoire de l’art — art et fin de l’histoire (oral)",
            "https://www.ens.psl.eu/IMG/file/admission/SI_2016/DHTA-ORAL.pdf",
            "https://www.ens.psl.eu/IMG/file/admission/SI_2016/RApport%20jury%20HA%202016.pdf",
            "Le recueil porte un millésime 2014 et présente cinq œuvres, dont une "
            "installation de 2015. Le rapport de 2016 confirme le thème et identifie les "
            "quatre premières œuvres.",
        ),
        (
            "Sélection internationale Lettres",
            "Économie — la santé a-t-elle un prix (oral)",
            "https://www.ens.psl.eu/IMG/file/admission/SI_2016/ECO-oral.pdf",
            "https://www.ens.psl.eu/IMG/file/admission/SI_2016/rapport%20SIL%20Economie%202016.pdf",
            "Traiter la question sur le prix de la santé. Le sujet comporte trois documents.",
        ),
        (
            "Sélection internationale Lettres",
            "Sociologie — Biland et les cadres territoriaux (oral)",
            "https://www.ens.psl.eu/IMG/file/admission/SI_2016/ORAUX-SOCIO-SIL2016.pdf",
            None,
            "Pages 1 et 2 du recueil. Commenter le passage sur les transformations "
            "générationnelles de la politisation. La rubrique études politiques reprend "
            "le même extrait et la même question.",
        ),
        (
            "Sélection internationale Lettres",
            "Sociologie — Jouanneau et les vocations d’imams (oral)",
            "https://www.ens.psl.eu/IMG/file/admission/SI_2016/ORAUX-SOCIO-SIL2016.pdf",
            None,
            "Pages 3 et 4 du recueil. Commenter le passage sur les vocations d’imams "
            "bénévoles en France.",
        ),
        (
            "Sélection internationale Lettres",
            "Sociologie — Mainsant et les pratiques policières (oral)",
            "https://www.ens.psl.eu/IMG/file/admission/SI_2016/ORAUX-SOCIO-SIL2016.pdf",
            None,
            "Pages 5 et 6 du recueil. Commenter l’extrait sur les catégories "
            "d’intervention et le genre des pratiques policières.",
        ),
        (
            "Sélection internationale Lettres",
            "Sociologie — Schotté et les excellences corporelles (oral)",
            "https://www.ens.psl.eu/IMG/file/admission/SI_2016/ORAUX-SOCIO-SIL2016.pdf",
            None,
            "Pages 7 à 9 du recueil. Commenter le passage de Manuel Schotté sur la "
            "construction des excellences corporelles.",
        ),
        (
            "Sélection internationale Lettres",
            "Sociologie — Inda et la communauté villageoise (oral)",
            "https://www.ens.psl.eu/IMG/file/admission/SI_2016/ORAUX-SOCIO-SIL2016.pdf",
            None,
            "Pages 10 et 11 du recueil. Commenter le passage sur l’action publique et les"
            " recompositions identitaires dans un village mexicain.",
        ),
    )
]
