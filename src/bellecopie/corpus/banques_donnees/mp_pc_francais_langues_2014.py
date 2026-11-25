"""Français et langues en MP et PC, session 2014."""

from ..banques import EpreuveExterne

EPREUVES = [
    EpreuveExterne(
        "X-ENS",
        "MP-PC",
        "Composition française",
        2014,
        "https://banques-ecoles.fr/cms/wp-content/uploads/2014/10/14_mppc_suj_francais.pdf",
        "https://banques-ecoles.fr/cms/wp-content/uploads/2015/01/14_mp_pc_rap_ecrit_francais.pdf",
        sujet_provenance=(
            "Composition de quatre heures, commune aux filières MP et PC. La garde porte XEULCR "
            "pour l’X, l’ESPCI et les ENS de Paris, Lyon et Cachan ainsi que Rennes."
        ),
    ),
    EpreuveExterne(
        "X-ENS",
        "MP-PC",
        "Allemand",
        2014,
        "https://banques-ecoles.fr/cms/wp-content/uploads/2014/10/14_mppc_suj_lv_all.pdf",
        "https://banques-ecoles.fr/cms/wp-content/uploads/2015/01/14_mp_pc_rap_ecrit_lv_allemand.pdf",
        sujet_provenance=(
            "Le cahier de quatre heures comprend les parties A et B. La garde porte XEULCR pour "
            "l’X, l’ESPCI et les ENS de Paris, Lyon et Cachan ainsi que Rennes."
        ),
    ),
    EpreuveExterne(
        "X-ENS",
        "MP-PC",
        "Anglais",
        2014,
        "https://banques-ecoles.fr/cms/wp-content/uploads/2014/10/14_mppc_suj_lv_ang.pdf",
        "https://banques-ecoles.fr/cms/wp-content/uploads/2015/01/14_mp_pc_rap_ecrit_lv_anglais.pdf",
        sujet_provenance=(
            "Le cahier de quatre heures comprend les parties A et B. La garde porte XEULCR pour "
            "l’X, l’ESPCI et les ENS de Paris, Lyon et Cachan ainsi que Rennes."
        ),
    ),
    EpreuveExterne(
        "X-ENS",
        "MP-PC",
        "Arabe",
        2014,
        "https://banques-ecoles.fr/cms/wp-content/uploads/2014/10/14_mppc_suj_lv_ara.pdf",
        None,
        sujet_provenance=(
            "Le cahier de quatre heures comprend les parties A et B. La garde porte XEULCR pour "
            "l’X, l’ESPCI et les ENS de Paris, Lyon et Cachan ainsi que Rennes. Le rapport "
            "propre à cet écrit reste à retrouver."
        ),
    ),
    EpreuveExterne(
        "X-ENS",
        "MP-PC",
        "Chinois",
        2014,
        "https://banques-ecoles.fr/cms/wp-content/uploads/2014/10/14_mppc_suj_lv_chi.pdf",
        "https://banques-ecoles.fr/cms/wp-content/uploads/2015/01/14_mp_pc_rap_ecrit_lv_chinois.pdf",
        sujet_provenance=(
            "Le cahier de quatre heures comprend les parties A et B. La garde porte XEULCR pour "
            "l’X, l’ESPCI et les ENS de Paris, Lyon et Cachan ainsi que Rennes."
        ),
    ),
    EpreuveExterne(
        "X-ENS",
        "MP-PC",
        "Espagnol",
        2014,
        "https://banques-ecoles.fr/cms/wp-content/uploads/2014/10/14_mppc_suj_lv_esp.pdf",
        "https://banques-ecoles.fr/cms/wp-content/uploads/2015/01/14_mp_pc_rap_ecrit_lv_espagnol.pdf",
        sujet_provenance=(
            "Le cahier de quatre heures comprend les parties A et B. La garde porte XEULCR pour "
            "l’X, l’ESPCI et les ENS de Paris, Lyon et Cachan ainsi que Rennes."
        ),
    ),
]
