"""Sujet d'entraînement court, rédigé par un modèle gratuit.

Le style (concours, filière, matière) est une table locale. On n'importe pas
le moteur ``generer-sujet`` : il charge programmes et fournisseurs.
"""

from __future__ import annotations

from ia_gratuite.client import ReponseGratuite, completer

# Aligné sur ``generation.subject.EPREUVES`` pour l'identité, pas pour les PDF.
STYLES: dict[str, dict[str, str]] = {
    "A": {
        "concours": "X-ENS",
        "filiere": "MP",
        "matiere": "Maths A",
        "style": (
            "Mathématiques A, commune X-ENS, filière MP, 4 heures, "
            "calculatrice interdite. Un seul objet, difficulté conceptuelle."
        ),
    },
    "B": {
        "concours": "X",
        "filiere": "MP-MPI",
        "matiere": "Maths B",
        "style": (
            "Mathématiques B, École polytechnique, filières MP-MPI, 4 heures, "
            "calculatrice interdite. Plusieurs chapitres, difficulté technique."
        ),
    },
}

_SYSTEME = (
    "Tu rédiges un sujet d'entraînement inédit de classe préparatoire, "
    "en français, en Markdown, formules en LaTeX. "
    "Ce n'est pas une annale officielle. "
    "Cinq questions au plus, progressives, sans corrigé dans le sujet. "
    "Réponds uniquement avec trois blocs, dans cet ordre, balises comprises :\n"
    "<<<SUJET>>>\n"
    "(énoncé)\n"
    "<<<COPIE>>>\n"
    "(copie de référence courte, une piste par question)\n"
    "<<<NOTICE>>>\n"
    "(trois lignes : thème, piège, attendu)"
)
_JETONS = 1500
_PLAFOND_BLOC = 20_000


def decouper(brut: str) -> tuple[str, str, str]:
    """(sujet, copie, notice). Sans balise, tout le texte est le sujet."""
    texte = brut.strip()
    if "<<<SUJET>>>" not in texte:
        return texte[:_PLAFOND_BLOC], "", ""

    def entre(debut: str, fin: str) -> str:
        indice = texte.find(debut)
        if indice < 0:
            return ""
        indice += len(debut)
        suite = texte.find(fin, indice) if fin else len(texte)
        if suite < 0:
            suite = len(texte)
        return texte[indice:suite].strip()[:_PLAFOND_BLOC]

    sujet = entre("<<<SUJET>>>", "<<<COPIE>>>")
    copie = entre("<<<COPIE>>>", "<<<NOTICE>>>")
    notice = entre("<<<NOTICE>>>", "")
    if not sujet:
        sujet = texte[:_PLAFOND_BLOC]
    return sujet, copie, notice


def rediger_sujet(
    *, epreuve: str, annee: int, theme: str, compte: str
) -> tuple[ReponseGratuite, str, str, str]:
    """Appelle le modèle. ``epreuve`` est déjà « A » ou « B »."""
    spec = STYLES[epreuve]
    theme_propre = " ".join(theme.split()) or "laissé au modèle"
    utilisateur = (
        f"Concours : {spec['concours']}\n"
        f"Filière : {spec['filiere']}\n"
        f"Matière : {spec['matiere']}\n"
        f"Session de style : {annee}\n"
        f"Style : {spec['style']}\n"
        f"Thème demandé : {theme_propre}\n"
    )
    reponse = completer(systeme=_SYSTEME, utilisateur=utilisateur, compte=compte, jetons=_JETONS)
    sujet, copie, notice = decouper(reponse.texte)
    return reponse, sujet, copie, notice
