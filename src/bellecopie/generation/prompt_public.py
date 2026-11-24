"""Prompt public : de quoi reproduire nos corrigés avec sa propre IA.

Fonction pure, sans réseau ni base : `prompt_public(...)` reçoit l'épreuve, les liens
des documents officiels et les métadonnées de production, et rend :

- `documents` : les pièces à joindre (sujet, rapport du jury s'il existe, programmes
  officiels du bon millésime et de la bonne filière), avec leurs liens ;
- `prompts` : un prompt « brut » et un prompt « guidé », prêts à copier ;
- `production` / `conseils` : comment nous avons produit ce corrigé, et comment s'y prendre.

Les prompts **dérivent** des vrais prompts du dépôt, sans les recopier :

- l'en-tête, les règles de rédaction et la fidélité au rapport viennent de
  `bellecopie.prompts.copy` (balises `<regles_de_redaction>`, `<fidelite_au_rapport>`) ;
- les règles du corrigé brut, la structure et les règles du guidé, et le format commun
  viennent de `docs/CORRIGES.md` (sections « Corrigé brut — règles », « Corrigé guidé —
  structure imposée », « Format technique »).

Épreuve rédactionnelle (`bellecopie.redaction.genre_epreuve`) : une dissertation ou une
synthèse reçoit une variante **sans numérotation de questions**, dérivée de la section
« Épreuves rédactionnelles » de `docs/CORRIGES.md` (copie rédigée, gabarit dissertation ou
synthèse). Pour une synthèse, le prompt dit que le dossier documentaire fait partie du sujet
et entre en entier. Une étude de cas (management) garde la numérotation de ses dossiers.

Le texte rendu est agnostique : ni marque, ni nom de site, ni chemin ou outil interne
(`_nettoyer` retire les renvois au dépôt ; les tests le vérifient).

La chaîne réelle est consignée dans `docs/PROMPT-PUBLIC.md`.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from functools import lru_cache
from pathlib import Path

from .. import config
from ..corpus.banques import provenance_sujet
from ..corpus.index import slug
from ..corpus.manifest import CORPUS
from ..prompts import copy as prompts_copy
from ..provenance import AVERTISSEMENT
from ..redaction import (
    DISSERTATION,
    ETUDE_DE_CAS,
    GABARITS_REDACTIONNELS,
    SYNTHESE,
    est_resume,
    genre_epreuve,
)

DOCTRINE = Path(__file__).resolve().parents[3] / "docs" / "CORRIGES.md"


#: Pièce « rapport » d'une banque qui publie rapport et corrigé officiel dans un même PDF
#: d'annales (ECRICOME) : l'utilisateur n'en joint que les pages du rapport.
AVERTISSEMENT_CORRIGE_OFFICIEL = (
    "Attention : ce PDF contient le corrigé officiel. Ne le joignez pas tel quel : extrayez-en "
    "seulement les pages du rapport du jury (remarques des correcteurs), sans le corrigé ni le "
    "barème, et joignez ces pages. Sinon, ne joignez aucun rapport."
)
#: Consigne au modèle quand le rapport vient de telles annales (sans point final).
CONSIGNE_SANS_CORRIGE = (
    "Aucun corrigé officiel n'est joint : si une page jointe en contient un, ne la lis pas et ne "
    "t'en sers pas, rédige ton propre corrigé"
)

#: Section de la doctrine propre aux dissertations et synthèses.
SECTION_REDACTION = "Épreuves rédactionnelles : dissertation et synthèse"

# Matière → code de programme (même table que `corpus.millesime`, sans lecture disque).
_LIBELLE_CODE = {
    "maths": "mathématiques",
    "physique": "physique-chimie",
    "info": "informatique",
    "info-tc": "informatique (tronc commun)",
    "chimie": "chimie",
    "si": "sciences industrielles de l'ingénieur",
    "maths-approfondies": "mathématiques approfondies",
    "maths-appliquees": "mathématiques appliquées",
    "esh": "ESH",
    "hggmc": "HGGMC",
    "management": "management",
    "eco-droit": "économie-droit",
    "svt": "SVT",
    "biotech": "biotechnologies",
    "procedes": "génie des procédés",
}
_NIVEAUX = {
    "touriste": "à partir du sujet seul",
    "programme": "à partir du sujet et des programmes officiels, sans rapport du jury",
    "annales": "à partir du sujet, des programmes officiels et des annales antérieures",
    "jury": (
        "à partir du sujet, des programmes officiels, des annales antérieures et du "
        "rapport du jury de l'épreuve"
    ),
}


@dataclass(frozen=True)
class Lien:
    """Un document à joindre."""

    type: str  # sujet | rapport | rapport_anterieur | programme
    libelle: str
    url: str | None
    note: str = ""
    #: Le PDF lié contient le corrigé officiel (annales ECRICOME) : ne joindre que les pages
    #: du rapport, extraites par l'utilisateur.
    contient_corrige: bool = False
    #: Format explicitement déclaré au registre ; absent pour le parcours historique.
    format_source: str | None = None

    def en_dict(self) -> dict:
        return {"type": self.type, "libelle": self.libelle, "url": self.url, "note": self.note}


@dataclass
class Production:
    """Métadonnées utiles de la copie IA source et du corrigé (sous-ensemble des métas)."""

    copie_modele: str = ""
    copie_niveau: str = ""
    copie_effort: str = ""
    corrige_modele: str = ""
    rapport_reference: bool = False
    figures: int = 0
    a_corrige: bool = False
    autres: dict = field(default_factory=dict)


# --------------------------------------------------------------------------- dérivation


def _balise(texte: str, nom: str) -> str:
    m = re.search(rf"<{nom}>\n?(.*?)\n?</{nom}>", texte, re.S)
    if m is None:
        raise ValueError(f"balise <{nom}> introuvable dans le prompt du moteur")
    return m.group(1).strip()


def _items_numerotes(bloc: str) -> list[str]:
    """Items « N. texte » d'une liste numérotée (texte replié sur une ligne)."""
    items: list[str] = []
    for ligne in bloc.splitlines():
        m = re.match(r"^\s*\d+\.\s+(.*)$", ligne)
        if m:
            items.append(m.group(1).strip())
        elif items and ligne.strip():
            items[-1] += " " + ligne.strip()
    return items


@lru_cache(maxsize=1)
def _doctrine() -> str:
    return DOCTRINE.read_text(encoding="utf-8")


def _section(titre: str) -> str:
    """Corps d'une section `## titre` de la doctrine, blocs de code compris."""
    lignes = _doctrine().splitlines()
    dedans, dans_code, corps = False, False, []
    for ligne in lignes:
        if ligne.startswith("```"):
            dans_code = not dans_code
        if not dans_code and ligne.startswith("## ") and not ligne.startswith("```"):
            if dedans:
                break
            dedans = ligne[3:].strip() == titre
            continue
        if dedans:
            corps.append(ligne)
    if not corps:
        raise ValueError(f"section « {titre} » introuvable dans {DOCTRINE.name}")
    return "\n".join(corps).strip()


def _sous_section(corps: str, titre: str) -> str:
    """Corps d'une sous-section `### titre` (blocs de code compris, jusqu'au `###` suivant)."""
    dedans, dans_code, lignes = False, False, []
    for ligne in corps.splitlines():
        if ligne.startswith("```"):
            dans_code = not dans_code
        if not dans_code and ligne.startswith("### "):
            if dedans:
                break
            dedans = ligne[4:].strip() == titre
            continue
        if dedans:
            lignes.append(ligne)
    if not lignes:
        raise ValueError(f"sous-section « {titre} » introuvable dans {DOCTRINE.name}")
    return "\n".join(lignes).strip()


def _structure(bloc: str, concours: str, filiere: str, matiere: str, annee: int) -> str:
    """Premier bloc de code d'une section, gabarit paramétré par l'épreuve."""
    m = re.search(r"```\n(.*?)```", bloc, re.S)
    if m is None:
        raise ValueError("structure de corrigé guidé introuvable dans la doctrine")
    return (
        m.group(1)
        .replace("<Concours>", concours)
        .replace("<Filière>", filiere)
        .replace("<Matière>", matiere)
        .replace("<Année>", str(annee))
        .rstrip()
    )


def _puces(bloc: str) -> list[str]:
    """Puces `- …` (texte replié sur une ligne), hors blocs de code."""
    puces: list[str] = []
    dans_code = False
    for ligne in bloc.splitlines():
        if ligne.startswith("```"):
            dans_code = not dans_code
            continue
        if dans_code:
            continue
        if ligne.startswith("- "):
            puces.append(ligne[2:].strip())
        elif puces and ligne.startswith("  ") and ligne.strip():
            puces[-1] += " " + ligne.strip()
    return puces


_RENVOIS_INTERNES = re.compile(
    r"\s*\((?:[^()]|\([^()]*\))*?(?:manifeste|tests?/|scripts/|data/|\.py\b|skill|"
    r"sessions?\b)(?:[^()]|\([^()]*\))*\)"
)


def _nettoyer(texte: str, millesime: str) -> str:
    """Retire les renvois au dépôt et adapte le millésime du programme."""
    texte = _RENVOIS_INTERNES.sub("", texte)
    texte = re.sub(r"Les rapports 20\d\d n'existent pas encore\.\s*", "", texte)
    # Renvois au rendu du site (vue Source, front) : sans objet pour une autre IA.
    texte = re.sub(r"\s*Le texte reste lisible[^.]*\.", "", texte)
    texte = re.sub(r"\s*\(voir plus bas\)", "", texte)
    texte = texte.replace("(programme 2021)", f"(programme {millesime})")
    return texte


# --------------------------------------------------------------------------- documents


def _code_matiere(matiere: str) -> str | None:
    from ..corpus.millesime import _normaliser_matiere

    try:
        return _normaliser_matiere(matiere)
    except ValueError:
        return None


def _lien_manifeste(niveau: str, code: str, recent: bool) -> tuple[str, str, str, str] | None:
    """(niveau, code, millésime, URL publique) d'un programme du manifeste, ou None."""
    suffixe, mill = ("_2021", "2021") if recent else ("", "2013")
    url = CORPUS.get(f"programmes/programme_{niveau}_{code}{suffixe}.pdf")
    return (niveau, code, mill, url) if url else None


def programmes(filiere: str, matiere: str, annee: int) -> list[Lien]:
    """Programmes officiels (première et seconde année) du bon millésime, avec lien.

    Même résolution que le moteur (`corpus.millesime.selection`, partagée) : programme
    2021 après la bascule, repli 2013 du même niveau, tronc commun pour l'informatique,
    physique-chimie pour la chimie hors PC, jamais le programme d'une autre filière.
    Sans lecture disque : le lien est l'URL publique du manifeste. Filière ou
    matière hors table : aucun lien, une note dit quoi joindre.
    """
    from ..corpus import millesime

    genre = genre_epreuve(matiere)
    if genre == SYNTHESE:
        return [
            Lien(
                "programme",
                "Programme officiel",
                None,
                "Aucun programme à joindre : l'épreuve porte sur le dossier documentaire du "
                "sujet, et rien d'autre.",
            )
        ]
    code = _code_matiere(matiere)
    if genre == DISSERTATION and not code:
        # Culture générale : pas de programme au Bulletin officiel, un thème annuel.
        return [
            Lien(
                "programme",
                "Thème de l'année",
                None,
                "À joindre : le texte officiel du thème au programme l'année du concours, "
                "publié par la banque.",
            )
        ]
    # Code vide : épreuve sans programme officiel (français, langues), cf. `millesime`.
    selection = (
        millesime.selection(annee, matiere, filiere, _lien_manifeste, lambda doc: doc[3])
        if code
        else None
    )
    if selection is None:
        return [
            Lien(
                "programme",
                f"Programme officiel de la filière {filiere}",
                None,
                "À joindre : le programme officiel de la filière en vigueur l'année du "
                "concours (Bulletin officiel), s'il porte sur cette matière.",
            )
        ]
    liens = [
        Lien(
            "programme",
            f"Programme officiel {niveau.upper()} — {_LIBELLE_CODE.get(trouve, trouve)} ({mill})",
            url,
        )
        for niveau, trouve, mill, url in selection[0]
    ]
    if not liens:
        disciplines = " et ".join(_LIBELLE_CODE.get(c, c) for c in code.split("+"))
        liens.append(
            Lien(
                "programme",
                f"Programme officiel {filiere} — {disciplines}",
                None,
                "À joindre : le programme officiel en vigueur l'année du concours.",
            )
        )
    return liens


#: Note de la pièce « sujet » : ce qui, dans le PDF, fait partie du sujet et entre en entier.
_DOSSIER_ENTIER = {
    SYNTHESE: (
        "Le dossier documentaire fait partie du sujet : joindre le PDF complet, "
        "tous les documents compris."
    ),
    DISSERTATION: (
        "Si le sujet comporte des documents, ils en font partie : joindre le PDF complet."
    ),
    ETUDE_DE_CAS: (
        "Le contexte et toutes les annexes font partie du sujet : joindre le PDF complet."
    ),
}


def documents(
    *,
    concours: str | None = None,
    filiere: str,
    matiere: str,
    annee: int,
    sujet_url: str | None,
    rapport_url: str | None,
    rapport_anterieur_url: str | None = None,
    rapport_avec_corrige: bool = False,
    sujet_format: str | None = None,
) -> list[Lien]:
    """Pièces à joindre : sujet, rapport du jury (ou son absence), programmes officiels.

    `rapport_avec_corrige` : le « rapport » lié est un PDF d'annales qui contient aussi le
    corrigé officiel (ECRICOME, banque « lien seulement »). Le lien reste, pour que
    l'utilisateur y prenne le rapport, mais la pièce dit de n'en joindre que les pages du
    rapport, sans le corrigé : un corrigé officiel n'est jamais donné au modèle.
    """
    notes = [] if sujet_url else ["Énoncé officiel à récupérer sur le site de la banque."]
    html = sujet_format == "html"
    identifiant = slug(concours, filiere, matiere, annee) if concours else None
    provenance = provenance_sujet(sujet_url, identifiant)
    if provenance and sujet_url and ".pdf" not in sujet_url.rsplit("/", 1)[-1]:
        notes.append(
            "Utiliser l’intitulé de la session indiqué ici. "
            "Les copies proposées sur la page ne font pas partie du sujet."
        )
    elif html:
        notes.append(
            "Copier le texte de cette épreuve en entier, ses consignes et tous les sujets "
            "au choix séparés par OU, ou joindre cette extraction en fichier texte. "
            "Ne pas joindre le code HTML ni les autres épreuves de la page."
        )
    elif (complet := _DOSSIER_ENTIER.get(genre_epreuve(matiere))) is not None:
        notes.append(complet)
    pieces = [
        Lien(
            "sujet",
            provenance or ("Sujet officiel (page HTML)" if html else "Sujet officiel (PDF)"),
            sujet_url,
            " ".join(notes),
            format_source=sujet_format,
        )
    ]
    if rapport_url and rapport_avec_corrige:
        pieces.append(
            Lien(
                "rapport",
                "Annales officielles de l'épreuve (PDF : sujet, corrigé officiel, rapport du jury)",
                rapport_url,
                AVERTISSEMENT_CORRIGE_OFFICIEL,
                contient_corrige=True,
            )
        )
    elif rapport_url:
        pieces.append(Lien("rapport", "Rapport du jury de l'épreuve (PDF)", rapport_url))
    elif rapport_anterieur_url and rapport_avec_corrige:
        pieces.append(
            Lien(
                "rapport_anterieur",
                f"Annales officielles {annee - 1} de la même épreuve (PDF : sujet, corrigé "
                "officiel, rapport du jury)",
                rapport_anterieur_url,
                "Le rapport de cette session n'est pas encore paru. "
                + AVERTISSEMENT_CORRIGE_OFFICIEL,
                contient_corrige=True,
            )
        )
    elif rapport_anterieur_url:
        pieces.append(
            Lien(
                "rapport_anterieur",
                f"Rapport du jury {annee - 1} de la même épreuve (PDF)",
                rapport_anterieur_url,
                "Le rapport de cette session n'est pas encore paru.",
            )
        )
    else:
        pieces.append(
            Lien(
                "rapport",
                "Rapport du jury",
                None,
                "Pas de rapport du jury publié pour cette session : le prompt s'en passe.",
            )
        )
    return [*pieces, *programmes(filiere, matiere, annee)]


# --------------------------------------------------------------------------- prompts


def _support_sujet(pieces: list[Lien]) -> str:
    """Le texte extrait d'une page officielle n'est jamais présenté comme un PDF."""
    if any(p.type == "sujet" and p.format_source == "html" for p in pieces):
        return "Le texte officiel du sujet"
    return "Le PDF du sujet"


def _libelle_documents(pieces: list[Lien]) -> str:
    noms = []
    for p in pieces:
        if p.type == "sujet":
            noms.append("le sujet officiel (il fait foi)")
        elif p.contient_corrige and p.url:
            session = "de cette épreuve" if p.type == "rapport" else "de la session précédente"
            noms.append(
                f"les seules pages du rapport du jury {session}, extraites des annales "
                "officielles sans le corrigé officiel"
            )
        elif p.type == "rapport" and p.url:
            noms.append("le rapport du jury de cette épreuve")
        elif p.type == "rapport_anterieur" and p.url:
            noms.append(p.libelle.replace(" (PDF)", "").replace("Rapport", "le rapport", 1))
        elif p.type == "programme" and p.url:
            noms.append(p.libelle.replace("Programme officiel", "le programme officiel"))
    libelle = " ; ".join(noms) if noms else "le sujet officiel (il fait foi)"
    if any(p.contient_corrige and p.url for p in pieces):
        libelle += f". {CONSIGNE_SANS_CORRIGE}"
    return libelle


def _regles(matiere: str, programmes_joints: list[str]) -> list[str]:
    regles = _items_numerotes(_balise(prompts_copy._SYSTEM_BODY, "regles_de_redaction"))
    if genre_epreuve(matiere) == ETUDE_DE_CAS:
        # Étude de cas : citer les questions antérieures, nommer les notions, signaler une
        # coquille ; puis les règles de la copie rédigée sur les références et les annexes.
        regles = [r for i, r in enumerate(regles, 1) if i in {2, 8, 10}]
        return regles + _regles_copie_redigee(("Références", "Le dossier"))
    if _code_matiere(matiere) != "maths":
        # Les règles 1, 3, 5, 6 et 7 sont propres à l'analyse et à l'algèbre.
        regles = [r for i, r in enumerate(regles, 1) if i in {2, 4, 8, 9, 10}]
    perimetre = ", ".join(programmes_joints) if programmes_joints else "officiels de la filière"
    return [
        re.sub(r"programmes MPSI et MP fournis", f"programmes {perimetre} joints", r)
        for r in regles
    ]


def _regles_copie_redigee(tetes: tuple[str, ...] | None = None) -> list[str]:
    """Règles « Corrigé brut — copie rédigée » ; `tetes` : seulement celles dont le gras
    commence ainsi (« Références », « Exemples »…)."""
    bloc = _sous_section(_section(SECTION_REDACTION), "Corrigé brut — copie rédigée")
    regles = _items_numerotes(bloc)
    if tetes is None:
        return regles
    return [r for r in regles if any(r.startswith(f"**{t}") for t in tetes)]


def _format_commun(millesime: str, redactionnel: bool = False) -> list[str]:
    puces = _puces(_section("Format technique (commun aux deux)"))
    gardees = []
    for p in puces:
        if redactionnel and p.startswith("**Formules aérées**"):
            continue
        if p.startswith("**Figures**"):
            gardees.append(
                "**Figures** : un schéma indispensable est décrit en texte précis, en tableau "
                "Markdown ou en bloc ` ```text `."
            )
        elif "avertissement" in p:
            gardees.append(
                f"Une première ligne de titre `# …`, puis une ligne d'avertissement en "
                f"italique : `{AVERTISSEMENT}`"
            )
        else:
            gardees.append(_nettoyer(p, millesime))
    return gardees


def _bloc(nom: str, contenu: str) -> str:
    return f"<{nom}>\n{contenu.strip()}\n</{nom}>"


def _liste(items: list[str], numerotee: bool = False) -> str:
    if numerotee:
        return "\n".join(f"{i}. {t}" for i, t in enumerate(items, 1))
    return "\n".join(f"- {t}" for t in items)


def _fidelite(pieces: list[Lien], annee: int) -> str:
    """Bloc sur le rapport du jury : fidélité au rapport joint, rapport antérieur, ou aucun."""
    if any(p.type == "rapport" and p.url for p in pieces):
        return _bloc(
            "fidelite_au_rapport", _balise(prompts_copy._SYSTEM_BODY, "fidelite_au_rapport")
        )
    if any(p.type == "rapport_anterieur" and p.url for p in pieces):
        return _bloc(
            "rapport_du_jury",
            f"Le rapport du jury {annee - 1} de la même épreuve est joint. Il renseigne sur les "
            "attentes et les erreurs fréquentes, pas sur ce sujet : cite-le « rapport "
            f"{annee - 1} » et n'en tire aucune statistique pour ce sujet.",
        )
    return _bloc(
        "rapport_du_jury",
        "Aucun rapport du jury n'est joint. N'attribue au jury aucune statistique, "
        "aucune remarque et aucune citation : les mises en garde sont les tiennes.",
    )


#: Ce que le sujet joint contient, et la consigne de lecture intégrale, par genre.
_LECTURE_INTEGRALE = {
    DISSERTATION: (
        "Le PDF du sujet fait foi pour l'intitulé, les consignes et, s'il y en a, les documents "
        "proposés : ces documents font partie du sujet, lis-les en entier."
    ),
    SYNTHESE: (
        "Le PDF du sujet fait foi pour les consignes et le dossier documentaire. Le dossier "
        "fait partie du sujet et entre en entier : lis chaque document en totalité, sans en "
        "écarter ni en résumer aucun d'avance."
    ),
}

_TACHE_BRUT = {
    DISSERTATION: (
        "Rédige la copie complète du sujet joint, en Markdown : introduction, développement "
        "en deux ou trois parties, conclusion, sans titre ni numérotation apparente."
    ),
    SYNTHESE: (
        "Rédige la synthèse complète du dossier joint, en Markdown : une confrontation "
        "problématisée de tous les documents, sans avis personnel ni connaissance extérieure, "
        "dans la limite de mots fixée par le sujet, avec le nombre de mots en dernière ligne "
        "`*(N mots)*`."
    ),
}

#: Résumé (ou contraction) de texte : gabarit synthèse, un seul texte, suivi dans son ordre.
_TACHE_BRUT_RESUME = (
    "Rédige le résumé complet du texte joint, en Markdown : sa thèse et le mouvement de son "
    "argumentation, dans l'ordre du texte, reformulés sans citation, sans avis personnel ni "
    "connaissance extérieure, à la place de l'auteur (pas de « l'auteur dit »), dans la limite "
    "de mots fixée par le sujet, avec le nombre de mots en dernière ligne `*(N mots)*`."
)
_VERIFICATION_RESUME = (
    "Avant de rendre, vérifie que chaque étape de l'argumentation est restituée dans l'ordre et "
    "sans contresens, que rien n'est ajouté au texte, et compte les mots."
)

_VERIFICATION_REDACTION = {
    DISSERTATION: (
        "Avant de rendre, vérifie chaque référence (auteur, titre, date) et retire celle dont "
        "tu n'es pas sûr ; vérifie que chaque partie répond à la problématique et que la "
        "conclusion y répond."
    ),
    SYNTHESE: (
        "Avant de rendre, vérifie que chaque auteur est nommé et fidèlement restitué, qu'aucun "
        "propos n'est attribué au mauvais auteur, et compte les mots."
    ),
}


def _prompts_redactionnels(
    *,
    genre: str,
    concours: str,
    filiere: str,
    matiere: str,
    annee: int,
    pieces: list[Lien],
) -> dict[str, str]:
    """Variante sans numérotation (dissertation, synthèse), dérivée de la doctrine."""
    millesime = "2021" if annee > config.MILLESIME_BASCULE else "2013"
    section = _section(SECTION_REDACTION)
    entete = prompts_copy._ENTETES["concours"].format(
        concours=concours, matiere=matiere, filiere=filiere
    )
    titre = f"{concours} {filiere} — {matiere} {annee}"
    joints = _bloc(
        "documents",
        f"Je joins à ce message : {_libelle_documents(pieces)}. "
        + _LECTURE_INTEGRALE[genre].replace("Le PDF du sujet", _support_sujet(pieces)),
    )
    fidelite = _fidelite(pieces, annee)
    format_commun = _bloc("format", _liste(_format_commun(millesime, redactionnel=True)))
    resume = genre == SYNTHESE and est_resume(matiere)
    copie = [_nettoyer(r, millesime) for r in _regles_copie_redigee()]
    if resume:
        # Un seul texte : la « confrontation » de la synthèse devient le fil du texte.
        copie = [
            re.sub(
                r"Synthèse : une confrontation problématisée de tous les documents",
                "Résumé : la thèse et le mouvement du texte, dans son ordre",
                r,
            )
            for r in copie
        ]
    nom = "dissertation" if genre == DISSERTATION else "synthèse"
    structure = _structure(
        _sous_section(section, f"Corrigé guidé — gabarit {nom}"), concours, filiere, matiere, annee
    )
    regles_guide = [
        _nettoyer(p, millesime)
        for p in _puces(_sous_section(section, "Règles du guidé rédactionnel"))
    ]
    if genre == DISSERTATION:
        regles_guide = [p for p in regles_guide if not p.startswith("**Synthèse**")]
        tetes: tuple[str, ...] = ("Références", "Exemples", "Respect", "Le dossier")
    else:
        # Synthèse : pas de références extérieures au dossier, pas d'exemples à apporter.
        regles_guide = [p for p in regles_guide if not p.startswith("**Références vérifiables")]
        tetes = ("Références", "Respect", "Le dossier")
    exigences = _bloc("regles_de_redaction", _liste(_regles_copie_redigee(tetes), True))
    verification = _VERIFICATION_RESUME if resume else _VERIFICATION_REDACTION[genre]
    tache_brut = _TACHE_BRUT_RESUME if resume else _TACHE_BRUT[genre]
    plan = (
        "les deux ou trois mouvements du texte, commentés"
        if resume
        else "un plan possible en deux ou trois parties, commenté"
    )
    brut = "\n\n".join(
        [
            entete,
            joints,
            fidelite,
            _bloc("copie_redigee", _liste(copie, True)),
            format_commun,
            _bloc(
                "tache",
                f"{tache_brut} Première ligne : `# {titre} · Corrigé brut`, puis la "
                f"ligne `{AVERTISSEMENT}`, la signature et la ligne `**Problématique** : …`. "
                f"{verification}",
            ),
        ]
    )
    guide = "\n\n".join(
        [
            entete,
            joints,
            exigences,
            fidelite,
            _bloc(
                "corrige_guide",
                f"Structure imposée :\n\n```\n{structure}\n```\n\nRègles :\n"
                + _liste(regles_guide),
            ),
            format_commun,
            _bloc(
                "tache",
                f"Rédige le corrigé guidé du sujet joint, en Markdown, selon la structure "
                f"imposée : {plan}. Première ligne : "
                f"`# {titre} · Corrigé guidé`, puis la ligne `{AVERTISSEMENT}`. {verification}",
            ),
        ]
    )
    return {"brut": brut, "guide": guide}


def construire_prompts(
    *,
    concours: str,
    filiere: str,
    matiere: str,
    annee: int,
    pieces: list[Lien],
) -> dict[str, str]:
    """Les deux prompts (brut, guidé), dérivés du moteur et de la doctrine."""
    genre = genre_epreuve(matiere)
    if genre in GABARITS_REDACTIONNELS:
        return _prompts_redactionnels(
            genre=genre,
            concours=concours,
            filiere=filiere,
            matiere=matiere,
            annee=annee,
            pieces=pieces,
        )
    millesime = "2021" if annee > config.MILLESIME_BASCULE else "2013"
    noms_programmes = [
        p.libelle.removeprefix("Programme officiel ").split(" — ")[0]
        for p in pieces
        if p.type == "programme" and p.url
    ]
    entete = prompts_copy._ENTETES["concours"].format(
        concours=concours, matiere=matiere, filiere=filiere
    )
    titre = f"{concours} {filiere} — {matiere} {annee}"
    complet = (
        " Le contexte et toutes les annexes font partie du sujet et entrent en entier : "
        "lis-les en totalité avant de répondre."
        if genre == ETUDE_DE_CAS
        else ""
    )
    joints = _bloc(
        "documents",
        f"Je joins à ce message : {_libelle_documents(pieces)}. {_support_sujet(pieces)} fait foi "
        f"pour l'énoncé, la numérotation et les données.{complet}",
    )
    regles = _bloc("regles_de_redaction", _liste(_regles(matiere, noms_programmes), True))
    fidelite = _fidelite(pieces, annee)
    format_commun = _bloc("format", _liste(_format_commun(millesime)))

    brut_section = _section("Corrigé brut — règles")
    regles_brut = _nettoyer(_liste(_items_numerotes(brut_section), True), millesime)
    guide_section = _section("Corrigé guidé — structure imposée")
    structure = re.search(r"```\n(.*?)```", guide_section, re.S)
    if structure is None:
        raise ValueError("structure du corrigé guidé introuvable dans la doctrine")
    regles_guide = [_nettoyer(p, millesime) for p in _puces(guide_section.split("Règles :", 1)[-1])]
    verification = (
        "Avant de clore chaque question, refais les calculs (au besoin avec un outil de "
        "calcul), vérifie les hypothèses de chaque théorème et la cohérence des unités. "
        "Traite la dernière question avec le même soin que la première."
    )

    brut = "\n\n".join(
        [
            entete,
            joints,
            regles,
            fidelite,
            _bloc("corrige_brut", regles_brut),
            format_commun,
            _bloc(
                "tache",
                f"Rédige le corrigé brut intégral du sujet joint, en Markdown. Première ligne : "
                f"`# {titre} · Corrigé brut`, puis la ligne `{AVERTISSEMENT}`. Toutes les "
                f"questions, dans l'ordre et la numérotation exacte du sujet. {verification}",
            ),
        ]
    )
    guide = "\n\n".join(
        [
            entete,
            joints,
            regles,
            fidelite,
            _bloc(
                "corrige_guide",
                "Structure imposée :\n\n```\n"
                + structure.group(1)
                .replace("<Concours>", concours)
                .replace("<Filière>", filiere)
                .replace("<Matière>", matiere)
                .replace("<Année>", str(annee))
                .rstrip()
                + "\n```\n\nRègles :\n"
                + _liste(regles_guide),
            ),
            format_commun,
            _bloc(
                "tache",
                f"Rédige le corrigé guidé intégral du sujet joint, en Markdown, selon la "
                f"structure imposée. Première ligne : `# {titre} · Corrigé guidé`, puis la "
                f"ligne `{AVERTISSEMENT}`. Toutes les questions, dans la numérotation exacte "
                f"du sujet. {verification}",
            ),
        ]
    )
    return {"brut": brut, "guide": guide}


# --------------------------------------------------------------------------- production


def libelle_modele(identifiant: str) -> str:
    """`claude-opus-4-8` → `Claude Opus 4.8` ; identifiant inconnu rendu tel quel."""
    m = re.fullmatch(r"claude-([a-z]+)-(\d+)(?:-(\d+))?(?:-\d{8})?", identifiant or "")
    if m is None:
        return identifiant
    version = m.group(2) + (f".{m.group(3)}" if m.group(3) else "")
    return f"Claude {m.group(1).capitalize()} {version}"


def decrire_production(p: Production) -> list[str]:
    """Étapes réellement suivies pour cette épreuve, d'après les métadonnées."""
    if not p.a_corrige:
        return [
            "Aucun corrigé n'est encore publié pour cette épreuve : les prompts ci-dessus "
            "sont ceux que nous utiliserions."
        ]
    etapes = []
    modele = libelle_modele(p.copie_modele) if p.copie_modele else ""
    niveau = _NIVEAUX.get(p.copie_niveau, "")
    copie = "1. Une première copie IA a été rédigée"
    copie += f" par {modele}" if modele else ""
    copie += f", {niveau}" if niveau else ""
    if p.copie_effort:
        copie += f", effort de réflexion « {p.copie_effort} »"
    manquants = [
        nom for nom, val in (("le modèle", modele), ("les documents fournis", niveau)) if not val
    ]
    if manquants:
        pluriel = len(manquants) > 1 or not niveau
        verbe = "ne sont pas consignés" if pluriel else "n'est pas consigné"
        copie += f" ; {' et '.join(manquants)} {verbe} dans nos métadonnées"
    etapes.append(copie + ".")
    relecture = "2. Cette copie a été relue question par question"
    relecture += f" par {libelle_modele(p.corrige_modele)}" if p.corrige_modele else ""
    relecture += (
        " : chaque raisonnement refait indépendamment, les calculs vérifiés, puis réécrit en "
        "corrigé brut et en corrigé guidé"
    )
    if p.rapport_reference:
        relecture += ", avec le rapport du jury d'une session antérieure de la même épreuve"
    etapes.append(relecture + ".")
    if p.figures:
        etapes.append(
            f"3. {p.figures} schéma{'s' if p.figures > 1 else ''} "
            f"{'ont' if p.figures > 1 else 'a'} ensuite été dessiné{'s' if p.figures > 1 else ''}"
            " et inséré" + ("s" if p.figures > 1 else "") + " dans les deux corrigés."
        )
    etapes.append(
        "Les prompts ci-dessus condensent ces étapes en une seule demande : ils reprennent "
        "nos règles de rédaction et le format publié, pas mot pour mot nos consignes internes."
    )
    return etapes


CONSEILS = [
    "Joignez les PDF eux-mêmes plutôt qu'un lien : l'IA doit lire l'énoncé, ses figures et "
    "ses données.",
    "Si la fenêtre de contexte est courte, traitez le sujet partie par partie : même prompt, "
    "en ajoutant « Ne traite que la partie N » et en recollant les réponses.",
    "Demandez ensuite une relecture : « Refais chaque calcul indépendamment et signale toute "
    "divergence avec ta première réponse ». C'est l'étape qui corrige le plus d'erreurs.",
    "Vérifiez vous-même les applications numériques et les résultats encadrés ; une IA peut "
    "se tromper avec assurance.",
    "Le corrigé guidé se lit dans l'ordre : chercher seul, ouvrir une indication, réessayer, "
    "puis seulement lire la solution.",
]


CONSEILS_REDACTION = [
    "Joignez le PDF du sujet en entier, documents et annexes compris : ils font partie du sujet.",
    "Demandez ensuite une relecture : « Vérifie chaque référence (auteur, titre, date) et "
    "signale celles dont tu n'es pas sûr ». Une IA peut inventer une citation avec assurance.",
    "Lisez le corrigé guidé dans l'ordre : analysez le sujet seul, ouvrez une indication, "
    "proposez votre problématique et votre plan, puis seulement lisez la solution.",
    "Le plan proposé est un plan possible, pas le seul : le jury valorise toute démarche "
    "justifiée par une problématique cohérente.",
]


def prompt_public(
    *,
    concours: str,
    filiere: str,
    matiere: str,
    annee: int,
    sujet_url: str | None,
    rapport_url: str | None,
    rapport_anterieur_url: str | None = None,
    production: Production | None = None,
    rapport_avec_corrige: bool | None = None,
    sujet_format: str | None = None,
) -> dict:
    """Tout le contenu de l'onglet « Prompt » d'une fiche (voir le module).

    `rapport_avec_corrige` None : lu au registre (`corpus.banques.lien_seulement`). Une
    banque « lien seulement » (ECRICOME) publie rapport et corrigé officiel dans un même
    PDF d'annales : la pièce le dit, et le prompt n'annonce que les pages du rapport.
    """
    if rapport_avec_corrige is None:
        from ..corpus.banques import lien_seulement

        rapport_avec_corrige = lien_seulement(concours, filiere, matiere, annee)
    if sujet_format is None:
        from ..corpus.banques import format_sujet

        sujet_format = format_sujet(concours, filiere, matiere, annee)
    pieces = documents(
        concours=concours,
        filiere=filiere,
        matiere=matiere,
        annee=annee,
        sujet_url=sujet_url,
        rapport_url=rapport_url,
        rapport_anterieur_url=rapport_anterieur_url,
        rapport_avec_corrige=rapport_avec_corrige,
        sujet_format=sujet_format,
    )
    prompts = construire_prompts(
        concours=concours, filiere=filiere, matiere=matiere, annee=annee, pieces=pieces
    )
    conseils = list(
        CONSEILS_REDACTION if genre_epreuve(matiere) in GABARITS_REDACTIONNELS else CONSEILS
    )
    if sujet_format == "html":
        conseils[0] = (
            "Copiez le texte de l'épreuve depuis la page officielle, consignes et sujets au "
            "choix compris, ou joignez cette extraction en fichier texte."
        )
    return {
        "documents": [p.en_dict() for p in pieces],
        "prompts": prompts,
        "production": decrire_production(production or Production()),
        "conseils": conseils,
    }
