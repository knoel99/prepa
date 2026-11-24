"""Sujets oraux A/L publiés par l’ENS de Lyon pour la session 2026."""

from ..banques import EpreuveExterne

_LYON = "https://www.ens-lyon.fr/sites/default/files"

EPREUVES = []

for matiere, fichier, page, rapport, description in (
    (
        "Allemand (oral)",
        "2026-11/Allemand%202026.pdf",
        2,
        "2026-10/Allemand%202026.pdf",
        "Le fascicule distingue les exercices effectivement passés et les séries. "
        "Les références de presse et de littérature y sont indiquées selon la "
        "langue.",
    ),
    (
        "Anglais (oral)",
        "2026-11/Anglais%202026.pdf",
        2,
        "2026-10/Anglais%202026.pdf",
        "Le fascicule distingue les exercices effectivement passés et les séries. "
        "Les références de presse et de littérature y sont indiquées selon la "
        "langue.",
    ),
    (
        "Arabe (oral)",
        "2026-11/Arabe%202026.pdf",
        2,
        "2026-10/Arabe%202026.pdf",
        "Le fascicule distingue les exercices effectivement passés et les séries. "
        "Les références de presse et de littérature y sont indiquées selon la "
        "langue.",
    ),
    (
        "Chinois (oral)",
        "2026-11/Chinois%202026.pdf",
        2,
        "2026-10/Chinois%202026.pdf",
        "Le fascicule distingue les exercices effectivement passés et les séries. "
        "Les références de presse et de littérature y sont indiquées selon la "
        "langue.",
    ),
    (
        "Espagnol (oral)",
        "2026-11/Espagnol%202026.pdf",
        2,
        "2026-10/Espagnol%202026.pdf",
        "Les références sont réparties par série. Une annexe officielle de 44 pages "
        "reproduit une sélection des textes espagnols.",
    ),
    (
        "Grec (oral)",
        "2026-11/Grec%202026_0.pdf",
        2,
        "2026-11/Grec%202026.pdf",
        "Le fascicule identifie les passages distribués par série, avec les "
        "références des textes anciens.",
    ),
    (
        "Géographie (oral)",
        "2026-11/G%C3%A9ographie%202026.pdf",
        2,
        "2026-10/G%C3%A9ographie%202026.pdf",
        "Le fascicule donne les titres des cartes IGN, leurs échelles et les "
        "références des documents complémentaires.",
    ),
    (
        "Histoire (oral)",
        "2026-11/Histoire%202026.pdf",
        2,
        "2026-10/Histoire%202026.pdf",
        "Les pages 2 à 4 donnent les sujets proposés en histoire dans la série sciences humaines.",
    ),
    (
        "Italien (oral)",
        "2026-11/Italien%202026.pdf",
        2,
        "2026-10/Italien%202026.pdf",
        "Le fascicule distingue les exercices effectivement passés et les séries. "
        "Les références de presse et de littérature y sont indiquées selon la "
        "langue.",
    ),
    (
        "Japonais (oral)",
        "2026-11/Japonais%202026.pdf",
        2,
        None,
        "Le fascicule distingue les exercices effectivement passés et les séries. "
        "Les références de presse et de littérature y sont indiquées selon la "
        "langue.",
    ),
    (
        "Latin (oral)",
        "2026-11/Latin%202026.pdf",
        2,
        "2026-10/Latin%202026.pdf",
        "Le fascicule identifie les passages distribués par série, avec les "
        "références des textes anciens.",
    ),
    (
        "Philosophie (oral)",
        "2026-11/Philosophie%202026.pdf",
        2,
        "2026-10/Philosophie%202026.pdf",
        "Le fascicule donne les bornes des extraits philosophiques et les sujets de "
        "la série sciences humaines.",
    ),
    (
        "Portugais (oral)",
        "2026-11/Portugais%202026.pdf",
        2,
        "2026-10/Portugais%202026.pdf",
        "Le fascicule distingue les exercices effectivement passés et les séries. "
        "Les références de presse et de littérature y sont indiquées selon la "
        "langue.",
    ),
    (
        "Russe (oral)",
        "2026-11/Russe%202026.pdf",
        2,
        "2026-10/Russe%202026.pdf",
        "Le fascicule distingue les exercices effectivement passés et les séries. "
        "Les références de presse et de littérature y sont indiquées selon la "
        "langue.",
    ),
    (
        "Cinéma (oral 1)",
        "2026-11/Arts%202026.pdf",
        2,
        "2026-10/Arts%20-%20Cin%C3%A9ma%202026.pdf",
        "Baisers volés, de François Truffaut. Analyse du passage délimité et "
        "proposition de scénario.",
    ),
    (
        "Cinéma (oral 2)",
        "2026-11/Arts%202026.pdf",
        4,
        "2026-10/Arts%20-%20Cin%C3%A9ma%202026.pdf",
        "Mister Freedom, de William Klein. Analyse du passage délimité et proposition de scénario.",
    ),
    (
        "Cinéma (oral 3)",
        "2026-11/Arts%202026.pdf",
        7,
        "2026-10/Arts%20-%20Cin%C3%A9ma%202026.pdf",
        "India Song, de Marguerite Duras. Analyse du passage délimité et proposition de scénario.",
    ),
    (
        "Cinéma (oral 4)",
        "2026-11/Arts%202026.pdf",
        8,
        "2026-10/Arts%20-%20Cin%C3%A9ma%202026.pdf",
        "Sois belle et tais-toi, de Delphine Seyrig. Analyse du passage délimité et "
        "proposition de scénario.",
    ),
    (
        "Cinéma (oral 5)",
        "2026-11/Arts%202026.pdf",
        10,
        "2026-10/Arts%20-%20Cin%C3%A9ma%202026.pdf",
        "Maso et Miso vont en bateau, des Insoumuses. Analyse du passage délimité et "
        "proposition de scénario.",
    ),
    (
        "Études théâtrales (oral)",
        "2026-11/Arts%202026.pdf",
        13,
        "2026-10/Arts%20-%20Th%C3%A9%C3%A2tre%202026.pdf",
        "Passages de Noëlle Renaude à commenter et consigne de présentation des "
        "connaissances pratiques.",
    ),
    (
        "Histoire des arts (oral 1)",
        "2026-11/Arts%202026.pdf",
        14,
        "2026-10/Arts%20-%20Histoire%20des%20arts%202026.pdf",
        "Les femmes dans le surréalisme et présentation de l’exil dans le surréalisme.",
    ),
    (
        "Histoire des arts (oral 2)",
        "2026-11/Arts%202026.pdf",
        14,
        "2026-10/Arts%20-%20Histoire%20des%20arts%202026.pdf",
        "L’inconscient et la question de l’exposition du surréalisme.",
    ),
    (
        "Histoire des arts (oral 3)",
        "2026-11/Arts%202026.pdf",
        15,
        "2026-10/Arts%20-%20Histoire%20des%20arts%202026.pdf",
        "Rébellion et engagements, puis le musée imaginaire du surréalisme.",
    ),
    (
        "Écriture musicale (oral Boccherini)",
        "2026-11/Arts%202026.pdf",
        16,
        "2026-10/Arts-%20Musique%202026.pdf",
        "Réalisation pour quatuor à cordes d’après le Quatuor op. 9 n° 4 de Luigi "
        "Boccherini. Les portées sont reproduites dans le fascicule.",
    ),
    (
        "Écriture musicale (oral Gossec)",
        "2026-11/Arts%202026.pdf",
        18,
        "2026-10/Arts-%20Musique%202026.pdf",
        "Réalisation pour quatuor à cordes d’après le premier mouvement du Quatuor "
        "op. 14 n° 1 de François-Joseph Gossec. Les portées sont reproduites dans le "
        "fascicule.",
    ),
):
    EPREUVES.append(
        EpreuveExterne(
            "ENS de Lyon",
            "Séries A/L",
            matiere,
            2026,
            f"{_LYON}/{fichier}#page={page}",
            f"{_LYON}/{rapport}" if rapport else None,
            sujet_provenance=description,
        )
    )
