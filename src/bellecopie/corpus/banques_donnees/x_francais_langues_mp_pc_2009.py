"""Écrits de français et de langues de l’X–ESPCI en 2009."""

from ..banques import DocumentComplementaire, EpreuveExterne

_LANGUES = (
    "https://www.alloschool.com/assets/documents/course-286/x-ens-mp-pc-2009-langues-vivantes.pdf"
)

EPREUVES = [
    EpreuveExterne(
        "X",
        "MP-PC",
        "Français",
        2009,
        "https://upls.fr/wp-content/uploads/2011/04/2009_mp-pc_sujet_ecrit_francais.pdf",
        None,
        sujet_provenance=(
            "Fac-similé conservé par l’UPLS. La garde nomme les deux écoles et les filières "
            "MP et PC. Admission à l’X en MP et PC et à l’ESPCI en PC. Pierre Jourde, « La "
            "fiction du secret » (2008), sur saint Augustin, Musset et Leiris. Le rapport de "
            "l’écrit reste à retrouver."
        ),
    ),
    EpreuveExterne(
        "X",
        "MP-PC",
        "Allemand",
        2009,
        _LANGUES + "#page=4",
        None,
        sujet_provenance=(
            "L’X utilise cette composition en MP et PC, l’ESPCI en PC. Le cahier reproduit "
            "par AlloSchool réunit le texte d’expression (pages 1 et 2) et la version en "
            "allemand (page 4). Garde des versions p. 3 du PDF. Version imprimée p. 2. « "
            "Begegnung », Dieter Wellershoff, Das normale Leben (2005). Le rapport écrit "
            "correspondant reste à retrouver."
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
        2009,
        _LANGUES + "#page=5",
        None,
        sujet_provenance=(
            "L’X utilise cette composition en MP et PC, l’ESPCI en PC. Le cahier reproduit "
            "par AlloSchool réunit le texte d’expression (pages 1 et 2) et la version en "
            "anglais (page 5). Garde des versions p. 3 du PDF. Version imprimée p. 3. « "
            "Stopping over », Cormac McCarthy, The Road (2006). Le rapport écrit "
            "correspondant reste à retrouver."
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
        2009,
        _LANGUES + "#page=6",
        None,
        sujet_provenance=(
            "L’X utilise cette composition en MP et PC, l’ESPCI en PC. Le cahier reproduit "
            "par AlloSchool réunit le texte d’expression (pages 1 et 2) et la version en "
            "arabe (page 6). Garde des versions p. 3 du PDF. Version imprimée p. 4. « الطريق "
            "إلى هوليوود », صموئيل شمعون, عراقي في باريس (2006). Le rapport écrit "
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
        2009,
        _LANGUES + "#page=7",
        None,
        sujet_provenance=(
            "L’X utilise cette composition en MP et PC, l’ESPCI en PC. Le cahier reproduit "
            "par AlloSchool réunit le texte d’expression (pages 1 et 2) et la version en "
            "espagnol (page 7). Garde des versions p. 3 du PDF. Version imprimée p. 5. « Una "
            "mujer muy atareada », Marina Mayoral, Casi perfecto (2007). Le rapport écrit "
            "correspondant reste à retrouver."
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
        2009,
        _LANGUES + "#page=8",
        None,
        sujet_provenance=(
            "L’X utilise cette composition en MP et PC, l’ESPCI en PC. Le cahier reproduit "
            "par AlloSchool réunit le texte d’expression (pages 1 et 2) et la version en "
            "italien (page 8). Garde des versions p. 3 du PDF. Version imprimée p. 6. « La "
            "nuova scuola », Paolo Giordano, La solitudine dei numeri primi (2008). Le "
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
        2009,
        _LANGUES + "#page=9",
        None,
        sujet_provenance=(
            "L’X utilise cette composition en MP et PC, l’ESPCI en PC. Le cahier reproduit "
            "par AlloSchool réunit le texte d’expression (pages 1 et 2) et la version en "
            "portugais (page 9). Garde des versions p. 3 du PDF. Version imprimée p. 7. « "
            "Encontro numa agência de turismo », João Gabriel de Lima, O Burlador de Sevilha "
            "(2000). Le rapport écrit correspondant reste à retrouver. L’index de juin 2009 "
            "omet le portugais. Le sommaire et la page du cahier attestent cette option."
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
        2009,
        _LANGUES + "#page=10",
        None,
        sujet_provenance=(
            "L’X utilise cette composition en MP et PC, l’ESPCI en PC. Le cahier reproduit "
            "par AlloSchool réunit le texte d’expression (pages 1 et 2) et la version en "
            "russe (page 10). Garde des versions p. 3 du PDF. Version imprimée p. 8. « Об "
            "Анне Ахматовой », Лидия Чуковская, Записки об Анне Ахматовой (1976). Le rapport "
            "écrit correspondant reste à retrouver."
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
