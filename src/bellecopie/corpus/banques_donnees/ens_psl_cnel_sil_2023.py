"""Écrits du concours normalien étudiant et de la sélection internationale Lettres en 2023."""

from ..banques import EpreuveExterne

_PSL = "https://www.ens.psl.eu/sites/default/files/"

EPREUVES = [
    EpreuveExterne(
        "ENS-PSL", voie, matiere, 2023, _PSL + sujet, rapport, sujet_provenance=precision
    )
    for voie, matiere, sujet, rapport, precision in (
        (
            "CNEL Lettres",
            "Irénée de Lyon — commentaire latin",
            "sc.antiquite-cnel-1.pdf",
            None,
            "Le sujet 1 limite explicitement l’usage des deux fragments grecs au "
            "commentaire du latin.",
        ),
        (
            "CNEL Lettres",
            "La statue de Zeus à Olympie",
            "sc.antiquite-cnel-2.pdf",
            None,
            "Le dossier archéologique demande un commentaire de sources sur la statue du "
            "temple de Zeus à Olympie.",
        ),
        (
            "CNEL Lettres",
            "Le phare antique de Boulogne-sur-Mer",
            "sc.antiquite-cnel-3.pdf",
            None,
            "Le dossier archéologique porte sur le phare antique et demande aussi de "
            "relier le commentaire au projet de recherche.",
        ),
        (
            "CNEL Lettres",
            "Xénophon — l’Économique",
            "sc.antiquite-cnel-4.pdf",
            None,
            "Commentaire du dialogue entre Ischomaque et sa femme dans l’Économique, IX, 2–10.",
        ),
        (
            "CNEL Lettres",
            "Pétrone — Fortunata et les rapports entre hommes et femmes",
            "sc.antiquite-cnel-5.pdf",
            None,
            "Satiricon, chapitre 67. La consigne du sujet 5 porte sur les rapports entre "
            "hommes et femmes et la représentation de la femme.",
        ),
        (
            "CNEL Lettres",
            "Irénée de Lyon — polémique et exégèse",
            "sc.antiquite-cnel-11.pdf",
            None,
            "Les sujets 6 et 11 proposent la même consigne et les mêmes textes latin, "
            "français et grecs. Le sujet 11 présente en quatre pages le dossier numérisé "
            "en trois pages sous le numéro 6.",
        ),
        (
            "CNEL Lettres",
            "Platon — Gorgias",
            "sc.antiquite-cnel-7.pdf",
            None,
            "Le dossier part du dialogue entre Socrate et Gorgias.",
        ),
        (
            "CNEL Lettres",
            "Hérodote — le débat sur les régimes politiques",
            "sc.antiquite-cnel-8.pdf",
            None,
            "Le sujet porte sur l’argumentation de Mégabyze et d’Otanès dans le débat perse.",
        ),
        (
            "CNEL Lettres",
            "Stace — l’éloge de Priscilla",
            "sc.antiquite-cnel-9.pdf",
            None,
            "Les exemplaires 9 et 12 comportent la même consigne et le même texte des "
            "Silves, V, 1, 222–262. La position de la mention de durée diffère.",
        ),
        (
            "CNEL Lettres",
            "Cicéron — le Pro Archia",
            "sc.antiquite-cnel-10.pdf",
            None,
            "Le paragraphe 23 sert à interroger la place de la littérature dans les "
            "sociétés grecque et latine.",
        ),
        (
            "CNEL Lettres",
            "Pétrone — les ressorts du comique",
            "sc.antiquite-cnel-13.pdf",
            None,
            "Satiricon, chapitre 67. La consigne du sujet 13 porte sur le comique et tout "
            "particulièrement sur le lexique.",
        ),
        (
            "Sélection internationale Lettres",
            "Géographie — l’Anthropocène sous les tropiques",
            "consignes-ecrit-sil2023.pdf",
            None,
            "Résumé critique d’un article de Géraud Magrin et de Bénédicte Thibaud. "
            "Article distribué : "
            "https://www.ens.psl.eu/sites/default/files/geographie-ecrit-sil2023.pdf",
        ),
        (
            "Sélection internationale Lettres",
            "Histoire — villes et Révolution",
            "histoire-ecrit-sil2023.pdf",
            None,
            "Premier sujet individuel, sur l’apport de l’histoire urbaine à la "
            "connaissance de la période révolutionnaire.",
        ),
        (
            "Sélection internationale Lettres",
            "Histoire — comparaison en histoire coloniale",
            "histoire-ecrit-sil2023.pdf",
            None,
            "Deuxième sujet individuel, consacré à l’approche comparative en histoire coloniale.",
        ),
        (
            "Sélection internationale Lettres",
            "Linguistique",
            "linguistique-ecrit-sil2023.pdf",
            None,
            "Épreuve du 9 février 2023 sur des problèmes d’accentuation, de processus "
            "segmentaux et de syntaxe.",
        ),
        (
            "Sélection internationale Lettres",
            "Littérature — Paul Valéry",
            "litterature-ecrit1-sil2023.pdf",
            None,
            "Poésie et pensée abstraite. Les exemplaires 1 et 2 ont la même citation et "
            "demandent le même travail.",
        ),
        (
            "Sélection internationale Lettres",
            "Littérature — Assia Djebar",
            "litterature-sujet3-sil2023.pdf",
            None,
            "Le sujet propose un commentaire d’Écrivain/Écrivaine.",
        ),
        (
            "Sélection internationale Lettres",
            "Littérature — Lucía De Leone",
            "litterature-ecrit4-sil2023.pdf",
            None,
            "Le sujet propose un commentaire critique sur les espaces et le récit chez "
            "Samanta Schweblin.",
        ),
        (
            "Sélection internationale Lettres",
            "Littérature — Frédérique Leichter-Flack",
            "litterature-sujet5-sil2023.pdf",
            None,
            "Le sujet interroge les rapports entre fiction, raisonnement éthique et décision.",
        ),
        (
            "Sélection internationale Lettres",
            "Philosophie",
            "philosophie-ecrit-sil2023.pdf",
            None,
            "Dissertation sur le sens d’être philosophe aujourd’hui.",
        ),
        (
            "Sélection internationale Lettres",
            "Sciences sociales",
            "sc.sociales-ecrit-sil2023.pdf",
            None,
            "Essai sur l’unité de l’anthropologie, de l’histoire, de la science politique "
            "et de la sociologie.",
        ),
        (
            "Sélection internationale Lettres",
            "Études classiques",
            "et.classiques-archeologie-ecrit-sil2023.pdf",
            None,
            "Réflexion à partir des Fastes d’Ovide sur le travail de l’helléniste et du "
            "latiniste aujourd’hui.",
        ),
        (
            "Sélection internationale Lettres",
            "Études cognitives",
            "cogsci-ecrit-sil2023.pdf",
            "https://www.ens.psl.eu/sites/default/files/rapport_sil_dec_2022-2023.pdf",
            "Sept questions sur les résultats de Chung, Bade, Blanc-Cuenca et Mascarenhas."
            " Article distribué : https://escholarship.org/uc/item/9711612q",
        ),
    )
]
