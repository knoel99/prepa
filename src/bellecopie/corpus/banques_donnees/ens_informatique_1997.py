"""Écrits d’informatique de Polytechnique et des ENS, session 1997."""

from ..banques import DocumentComplementaire, EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "ENS",
        "Groupes C/S, M et I",
        "Informatique",
        1997,
        "https://info.faidherbe.org/~informatique/Oldies/pdf/option/ds1%2B_mp1_sujet.pdf",
        None,
        sujet_provenance=(
            "Le cahier de dix pages nomme les groupes C/S, M et I. L’ENS de Paris et l’ENS "
            "de Lyon partagent cette épreuve de quatre heures sur les formes arborescentes. "
            "Le fac-similé est conservé au lycée Faidherbe."
        ),
        documents_complementaires=(
            DocumentComplementaire(
                "sujet",
                "Autre exemplaire du cahier conservé par l’UPS (10 pages)",
                "https://prepas.org/index.php?module=Sujets&voir=get&file=doc-0e2ca7ecd5e5d82a9451",
            ),
            DocumentComplementaire(
                "sujet",
                "Corrigé de Schauber conservé par l’UPS (12 pages)",
                "https://prepas.org/index.php?module=Sujets&voir=get&file=doc-819d8fe7b848736dc235",
            ),
            DocumentComplementaire(
                "sujet",
                "Corrigé de Genoud conservé par l’UPS (12 pages)",
                "https://prepas.org/index.php?module=Sujets&voir=get&file=doc-fc0455f7c01a5912a892",
            ),
            DocumentComplementaire(
                "sujet",
                "Corrigé de Éric Détrez conservé par l’UPS (6 pages)",
                "https://prepas.org/index.php?module=Sujets&voir=get&file=doc-65d0b025bfd3720614c2",
            ),
        ),
    ),
    EpreuveExterne(
        "X",
        "MP",
        "Informatique (option)",
        1997,
        "https://prepas.org/index.php?module=Sujets&voir=get&file=doc-1024310950ce7e7a1a40",
        None,
        sujet_provenance=(
            "Le sujet de trois heures porte sur la simulation gravitationnelle à plusieurs corps "
            "et les arbres quaternaires. L’Union des professeurs de classes préparatoires "
            "scientifiques conserve le cahier de huit pages."
        ),
        documents_complementaires=(
            DocumentComplementaire(
                "sujet",
                "Corrigé de Schauber conservé par l’UPS (6 pages)",
                "https://prepas.org/index.php?module=Sujets&voir=get&file=doc-d0938c3d739d97da1a4f",
            ),
            DocumentComplementaire(
                "sujet",
                "Corrigé de Michel Quercia conservé par l’UPS (7 pages)",
                "https://prepas.org/index.php?module=Sujets&voir=get&file=doc-26f23fc22c9719b07ab8",
            ),
        ),
    ),
]
