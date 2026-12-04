"""Concours Médecine-Humanités de l’ENS-PSL en 2019."""

from ..banques import DocumentComplementaire, EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "ENS-PSL",
        "Médecine-Humanités",
        "Intersexuation",
        2019,
        "https://web.archive.org/web/20210214092031id_/http://medecine-humanites.ens.fr/wp-content/uploads/2019/10/Sujet-1-e%CC%81crit-MH2019-ENS.tiff",
        None,
        sujet_provenance=(
            "L’index du programme présente deux dossiers écrits. La garde du 13 juin annonce "
            "trois heures et énumère cinq documents. Fac-similé conservé dans les archives du "
            "Web."
        ),
    ),
    EpreuveExterne(
        "ENS-PSL",
        "Médecine-Humanités",
        "Autisme",
        2019,
        "https://medecine-humanites.ens.fr/wp-content/uploads/2019/10/Sujet-2-e%CC%81crit-MH2019-ENS.tiff",
        None,
        sujet_provenance=(
            "L’index du programme présente deux dossiers écrits. La garde du 14 juin annonce "
            "trois heures et énumère cinq documents. Les six pages ont été retrouvées dans la "
            "version PDF du scan TIFF."
        ),
        documents_complementaires=(
            DocumentComplementaire(
                "sujet",
                "Fac-similé du sujet dans le lecteur public",
                "https://docs.google.com/viewerng/viewer?embedded=true&url=https://medecine-humanites.ens.fr/wp-content/uploads/2019/10/Sujet-2-e%CC%81crit-MH2019-ENS.tiff",
            ),
        ),
    ),
]
