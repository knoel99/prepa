"""Écrits de français et de langues de l’X–ESPCI en 2010."""

from ..banques import DocumentComplementaire, EpreuveExterne

_LANGUES = (
    "https://www.alloschool.com/assets/documents/course-286/x-ens-mp-pc-2010-langues-vivantes.pdf"
)

EPREUVES = [
    EpreuveExterne(
        "X",
        "MP-PC",
        "Français",
        2010,
        "https://upls.fr/wp-content/uploads/2011/04/2010_mp-pc_sujet_ecrit_francais.pdf",
        "https://upls.fr/wp-content/uploads/2011/04/2010_mp-pc_rapport_ecrit_francais.pdf",
        sujet_provenance=(
            "Fac-similé conservé par l’UPLS. La garde nomme les deux écoles et les filières "
            "MP et PC. Admission à l’X en MP et PC et à l’ESPCI en PC. Nelly Wolf, Le Roman "
            "de la démocratie (2003), sur Molière, Zola et Simmel."
        ),
    ),
    EpreuveExterne(
        "X",
        "MP-PC",
        "Allemand",
        2010,
        _LANGUES + "#page=4",
        None,
        sujet_provenance=(
            "L’X utilise cette composition en MP et PC, l’ESPCI en PC. Le cahier reproduit "
            "par AlloSchool réunit le texte d’expression (pages 1 et 2) et la version en "
            "allemand (page 4). Garde des versions p. 3 du PDF. Version imprimée p. 2. « Der "
            "Beginn eines großen Abenteuers », Daniel Kehlmann, Die Vermessung der Welt "
            "(2005). Le rapport écrit correspondant reste à retrouver."
        ),
        documents_complementaires=(
            DocumentComplementaire(
                "sujet",
                "Expression écrite en allemand",
                _LANGUES + "#page=1",
            ),
        ),
    ),
    EpreuveExterne(
        "X",
        "MP-PC",
        "Anglais",
        2010,
        _LANGUES + "#page=5",
        None,
        sujet_provenance=(
            "L’X utilise cette composition en MP et PC, l’ESPCI en PC. Le cahier reproduit "
            "par AlloSchool réunit le texte d’expression (pages 1 et 2) et la version en "
            "anglais (page 5). Garde des versions p. 3 du PDF. Version imprimée p. 3. « A "
            "two-faced man », Paul Auster, Invisible (2009). Le rapport écrit correspondant "
            "reste à retrouver."
        ),
        documents_complementaires=(
            DocumentComplementaire(
                "sujet",
                "Expression écrite en anglais",
                _LANGUES + "#page=1",
            ),
        ),
    ),
    EpreuveExterne(
        "X",
        "MP-PC",
        "Arabe",
        2010,
        _LANGUES + "#page=6",
        None,
        sujet_provenance=(
            "L’X utilise cette composition en MP et PC, l’ESPCI en PC. Le cahier reproduit "
            "par AlloSchool réunit le texte d’expression (pages 1 et 2) et la version en "
            "arabe (page 6). Garde des versions p. 3 du PDF. Version imprimée p. 4. « في "
            "أمستردام », واسيني الأعرج, شرفات بحر الشمال (2002). Le rapport écrit "
            "correspondant reste à retrouver."
        ),
        documents_complementaires=(
            DocumentComplementaire(
                "sujet",
                "Expression écrite en arabe",
                _LANGUES + "#page=1",
            ),
        ),
    ),
    EpreuveExterne(
        "X",
        "MP-PC",
        "Espagnol",
        2010,
        _LANGUES + "#page=7",
        None,
        sujet_provenance=(
            "L’X utilise cette composition en MP et PC, l’ESPCI en PC. Le cahier reproduit "
            "par AlloSchool réunit le texte d’expression (pages 1 et 2) et la version en "
            "espagnol (page 7). Garde des versions p. 3 du PDF. Version imprimée p. 5. « Una "
            "exposición exitosa », Almudena Grandes, El corazón helado (2008). Le rapport "
            "écrit correspondant reste à retrouver."
        ),
        documents_complementaires=(
            DocumentComplementaire(
                "sujet",
                "Expression écrite en espagnol",
                _LANGUES + "#page=1",
            ),
        ),
    ),
    EpreuveExterne(
        "X",
        "MP-PC",
        "Italien",
        2010,
        _LANGUES + "#page=8",
        None,
        sujet_provenance=(
            "L’X utilise cette composition en MP et PC, l’ESPCI en PC. Le cahier reproduit "
            "par AlloSchool réunit le texte d’expression (pages 1 et 2) et la version en "
            "italien (page 8). Garde des versions p. 3 du PDF. Version imprimée p. 6. « "
            "Viaggio verso l’Antartide », Daniele Del Giudice, Orizzonte mobile (2009). Le "
            "rapport écrit correspondant reste à retrouver."
        ),
        documents_complementaires=(
            DocumentComplementaire(
                "sujet",
                "Expression écrite en italien",
                _LANGUES + "#page=1",
            ),
        ),
    ),
    EpreuveExterne(
        "X",
        "MP-PC",
        "Portugais",
        2010,
        _LANGUES + "#page=9",
        None,
        sujet_provenance=(
            "L’X utilise cette composition en MP et PC, l’ESPCI en PC. Le cahier reproduit "
            "par AlloSchool réunit le texte d’expression (pages 1 et 2) et la version en "
            "portugais (page 9). Garde des versions p. 3 du PDF. Version imprimée p. 7. « "
            "Uma nova residente na Chácara », Lúcio Cardoso, Crônica da casa assassinada "
            "(1959). Le rapport écrit correspondant reste à retrouver."
        ),
        documents_complementaires=(
            DocumentComplementaire(
                "sujet",
                "Expression écrite en portugais",
                _LANGUES + "#page=1",
            ),
        ),
    ),
    EpreuveExterne(
        "X",
        "MP-PC",
        "Russe",
        2010,
        _LANGUES + "#page=10",
        None,
        sujet_provenance=(
            "L’X utilise cette composition en MP et PC, l’ESPCI en PC. Le cahier reproduit "
            "par AlloSchool réunit le texte d’expression (pages 1 et 2) et la version en "
            "russe (page 10). Garde des versions p. 3 du PDF. Version imprimée p. 8. « Война "
            "с памятью », Андрей Кончаловский (2007). Le rapport écrit correspondant reste à "
            "retrouver."
        ),
        documents_complementaires=(
            DocumentComplementaire(
                "sujet",
                "Expression écrite en russe",
                _LANGUES + "#page=1",
            ),
        ),
    ),
]
