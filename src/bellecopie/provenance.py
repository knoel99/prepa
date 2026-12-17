"""Provenance publique d'un corrigé et signatures lisibles dans ses différents formats."""

from __future__ import annotations

import hashlib
import json
import re
import subprocess
from itertools import groupby
from pathlib import Path

CHAMPS = ("provider", "model", "effort", "service_tier")
AVERTISSEMENT = "*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*"
PHASES = {
    "lecture_rapport_jury": "Lecture du rapport du jury",
    "redaction": "Rédaction",
    "relecture_corrige": "Révision",
    "revision": "Révision",
    "retouches": "Retouches",
    "autocontrole": "Autocontrôle",
    "verification_gel": "Vérification finale",
}
_NOMS_PHASES = "|".join(map(re.escape, set(PHASES.values())))
LIGNE_SIGNATURE = re.compile(
    rf"\*\*(?:{_NOMS_PHASES}|Contribution \([^)]+\))(?: \(tour [^)]+\))?\*\* · [^\n]*"
)


def parametres(donnees: object) -> dict[str, str | None]:
    """Ne publier que les quatre valeurs textuelles de la signature."""
    source = donnees if isinstance(donnees, dict) else {}
    valeurs = {
        cle: " ".join(valeur.split())
        if isinstance(valeur := source.get(cle), str) and valeur.strip()
        else None
        for cle in CHAMPS
    }
    famille = source.get("famille_modele")
    # Des données versées avec le premier gabarit qualifient la famille dans la valeur.
    famille_annotee = re.fullmatch(r"(.+?)\s*\(famille\)", valeurs["model"] or "", re.I)
    if famille_annotee:
        valeurs["model"] = None
        famille = famille or famille_annotee[1].strip()
    if not valeurs["model"] and isinstance(famille, str) and famille.strip():
        valeurs["famille_modele"] = " ".join(famille.split())
    return valeurs


def identite_historique(donnees: object) -> dict[str, str | None]:
    """Les réglages historiques du harnais peuvent être des valeurs par défaut locales."""
    source = donnees if isinstance(donnees, dict) else {}
    return parametres({cle: source.get(cle) for cle in ("provider", "model")})


def provenance_corrige(meta: dict, copie_source: dict | None = None) -> dict:
    """Distinguer la rédaction de la copie source et le travail de sa révision."""
    explicite = meta.get("provenance") or {}
    source = copie_source or {}
    signature_source = (source.get("provenance") or {}).get("redaction")
    redaction = (
        parametres(explicite.get("redaction", signature_source))
        if ("redaction" in explicite or signature_source is not None)
        else identite_historique(source.get("modele"))
    )
    signatures = {"redaction": redaction}
    if "revision" in explicite:
        signatures["revision"] = parametres(explicite["revision"])
    elif isinstance(meta.get("revision"), dict):
        ancienne = meta["revision"].get("modele")
        signatures["revision"] = identite_historique(
            ancienne if isinstance(ancienne, dict) else {"model": ancienne}
        )
    elif (meta.get("source") or {}).get("copie") and "revue" in meta:
        signatures["revision"] = identite_historique(meta.get("modele"))
    return signatures


def contribution(
    phase: str, param: dict, date: str | None = None, perimetre: str | None = None
) -> dict:
    """Construire une entrée du journal historique à partir d’une intervention attestée."""
    return {
        "phase": phase,
        "modele": param.get("model"),
        **({"famille_modele": param["famille_modele"]} if param.get("famille_modele") else {}),
        "vitesse": param.get("service_tier"),
        "effort": param.get("effort"),
        "date": date,
        "modifications": True if phase == "redaction" else None,
        "perimetre": perimetre,
    }


def contributions_redaction(
    param: dict, continuations: list[dict], date: str, modele_demande: str | None = None
) -> list[dict]:
    """Associer le modèle et la vitesse de chaque partie de la copie au même appel."""
    if not continuations:
        return [contribution("redaction", param, date, "Copie générée")]
    interventions = []
    debut = 1
    for reglage, groupe in groupby(continuations):
        fin = debut + sum(1 for _ in groupe) - 1
        perimetre = f"partie {debut}" if debut == fin else f"parties {debut} à {fin}"
        parametres_partie = {**param, **reglage, "model": reglage.get("model") or modele_demande}
        interventions.append(
            contribution("redaction", parametres_partie, None, f"Copie générée, {perimetre}")
        )
        debut = fin + 1
    return interventions


def contributions_corrige(
    meta: dict, copie_source: dict | None = None, publiees: list[dict] | None = None
) -> list[dict]:
    """Garder le journal éditorial dans son ordre d’origine et compléter les rôles absents."""
    source = copie_source or {}
    journal = list(publiees or [])
    # Une copie déjà versée peut contenir des tours de relecture absents de la source privée.
    # Comparer des occurrences entières garde aussi les éventuelles entrées identiques répétées.
    deja_publiees = journal.copy()
    for entree in meta.get("contributions") or []:
        if entree in deja_publiees:
            deja_publiees.remove(entree)
        else:
            journal.append(entree)
    roles_anciens = provenance_corrige(meta, source)
    phases = {entree.get("phase") for entree in journal}
    if "redaction" not in phases:
        auteurs = [e for e in source.get("contributions", []) if e.get("phase") == "redaction"]
        if auteurs:
            journal = auteurs + journal
        else:
            param = roles_anciens["redaction"]
            journal.insert(0, contribution("redaction", param, source.get("horodatage")))
    if not phases.intersection({"revision", "relecture_corrige"}):
        param = roles_anciens.get("revision")
        if param is not None:
            journal.append(
                contribution("relecture_corrige", param, (meta.get("revision") or {}).get("date"))
            )
    return journal


def _identifiants_contribution(entree: dict) -> dict[str, str]:
    return {
        champ: re.sub(r"[\W_]+", " ", texte.casefold()).strip()
        for champ in ("modele", "famille_modele", "agent", "session")
        if isinstance(texte := entree.get(champ), str)
    }


def _ia_distinctes(auteur: dict[str, str], relecteur: dict[str, str]) -> bool:
    if not (auteur.get("modele") or auteur.get("famille_modele")):
        return False
    if not (relecteur.get("modele") or relecteur.get("famille_modele")):
        return False
    # Comparer les champs de même nature : une famille seule ne précise pas le modèle exact.
    return any(
        valeur and relecteur.get(champ) and valeur != relecteur[champ]
        for champ, valeur in auteur.items()
    )


def relecture_par_autre_ia(journal: object) -> bool:
    """Une relecture explicite attribuée à une IA distincte des auteurs précédents."""
    if not isinstance(journal, list):
        return False
    auteurs = []
    for entree in journal:
        if not isinstance(entree, dict):
            continue
        phase = entree.get("phase")
        if phase == "redaction":
            auteurs.append(_identifiants_contribution(entree))
        elif phase in ("relecture", "relecture_corrige", "revision") and auteurs:
            relecteur = _identifiants_contribution(entree)
            if all(_ia_distinctes(auteur, relecteur) for auteur in auteurs):
                return True
    return False


def _libelle_modele(identifiant: str) -> str:
    """Afficher la version et la déclinaison archivées sans compléter un identifiant inconnu."""
    modele = re.fullmatch(
        r"gpt-(\d+(?:\.\d+)*)(?:-(astra|sol|terra|luna))?(?:-(\d{4}-\d{2}-\d{2}))?",
        identifiant,
        re.I,
    )
    if modele:
        version, variante, date = modele.groups()
        nom = f"GPT-{version}" + (f" {variante.capitalize()}" if variante else "")
        return nom + (f" ({date})" if date else "")
    claude = re.fullmatch(
        r"claude-([a-z]+)-(\d{1,2})(?:-(\d{1,2}))?(?:-(\d{8}))?", identifiant, re.I
    )
    if claude:
        variante, majeure, mineure, date = claude.groups()
        nom = f"Claude {variante.capitalize()} {majeure}" + (f".{mineure}" if mineure else "")
        return nom + (f" ({date})" if date else "")
    return identifiant


def signature_contribution(entree: dict, *, nom_phase: str | None = None) -> tuple[str, str]:
    """Libellé du rôle et réglages attestés pour les différentes éditions publiques."""
    phase = str(entree.get("phase") or "non renseignée")
    nom = nom_phase or PHASES.get(phase) or f"Contribution ({phase.replace('_', ' ')})"
    if entree.get("tour") is not None:
        nom += f" (tour {entree['tour']})"
    modele = entree.get("modele")
    famille = entree.get("famille_modele")
    if modele:
        texte = _libelle_modele(modele)
    elif famille:
        texte = f"modèle exact non renseigné (famille {_libelle_modele(famille)})"
    else:
        texte = "modèle non renseigné"
    effort = entree.get("effort")
    vitesse = entree.get("vitesse")
    if effort:
        texte += " " + (
            effort.capitalize()
            if effort.lower() in {"low", "medium", "high", "xhigh", "max", "ultra"}
            else effort
        )
    if vitesse:
        texte += " " + (
            vitesse.lower() if vitesse.lower() in {"standard", "ultrafast", "fast"} else vitesse
        )
    if not effort:
        texte += " · effort non renseigné"
    if not vitesse:
        texte += " · vitesse non renseignée"
    return nom, texte


_EFFORTS = {"low", "medium", "high", "xhigh", "max", "ultra"}
_VITESSES = {"standard", "ultrafast", "fast"}
DEPOT_PUBLIC = "https://github.com/knoel99/corriges-concours"


def adresses_diff(chemin: str, etapes: list[tuple[str, int]], nb: int) -> list[str | None]:
    """Lien GitHub vers le diff de chaque contribution sur le fichier `chemin` publié.

    `etapes` : commits qui touchent l'épreuve, du plus ancien au plus récent, avec le nombre
    de contributions de leur meta.json. La contribution k pointe vers le premier commit qui
    la contient, ancré sur le fichier (hachage SHA-256 du chemin, convention de GitHub).
    Arrivée avec la première publication : pas de diff. Pas encore commitée (versement en
    cours) : l'historique du fichier, où elle sera en tête.
    """
    if not etapes:
        return [None] * nb
    ancre = "diff-" + hashlib.sha256(chemin.encode()).hexdigest()
    adresses: list[str | None] = [None]
    for k in range(1, nb):
        i = next((i for i, (_, n) in enumerate(etapes) if n > k), None)
        if i is None:
            adresses.append(f"{DEPOT_PUBLIC}/commits/master/{chemin}")
        else:
            adresses.append(f"{DEPOT_PUBLIC}/commit/{etapes[i][0]}#{ancre}" if i else None)
    return adresses


def etapes_depot(depot: Path, dossier: str) -> list[tuple[str, int]] | None:
    """Commits du dépôt public qui touchent `dossier`, avec le nombre de contributions de leur
    meta.json. None hors dépôt git ou si l'historique est tronqué : mieux vaut pas de lien."""

    def git(*args: str, entree: str | None = None) -> str:
        return subprocess.run(
            ["git", "-C", str(depot), *args],
            input=entree,
            capture_output=True,
            text=True,
            check=True,
        ).stdout

    verif = subprocess.run(
        ["git", "-C", str(depot), "rev-parse", "--is-shallow-repository"],
        capture_output=True,
        text=True,
    )
    if verif.returncode or verif.stdout.strip() == "true":
        return None  # pas un dépôt git, ou historique tronqué
    commits = git("log", "--reverse", "--format=%H", "--", dossier).split()
    if not commits:
        return []
    sortie = git(
        "cat-file", "--batch", entree="".join(f"{c}:{dossier}/meta.json\n" for c in commits)
    )
    etapes, reste = [], sortie
    for c in commits:
        entete, _, reste = reste.partition("\n")
        if entete.endswith("missing"):
            etapes.append((c, 0))
            continue
        taille = int(entete.rsplit(" ", 1)[1])
        # Taille en octets : le texte est découpé après réencodage.
        brut = reste.encode()
        contenu, reste = brut[:taille].decode(), brut[taille + 1 :].decode()
        etapes.append((c, len(json.loads(contenu).get("contributions") or [])))
    return etapes


ENTETE_TABLEAU = "| Rôle | Modèle | Réglages | Date | Modifications |"
LIGNE_TABLEAU = re.compile(r"\|[^\n]*\|")


def _date_lisible(date: object) -> str:
    """Date ISO (AAAA-MM-JJ) en JJ/MM/AAAA, telle quelle sinon."""
    m = re.match(r"(\d{4})-(\d{2})-(\d{2})(?:$|T)", str(date or ""))
    return f"{m[3]}/{m[2]}/{m[1]}" if m else "non renseignée"


def tableau_contributions(contributions: list[dict], diffs: list[str | None] | None = None) -> str:
    """Tableau Markdown des contributions : rôle, modèle, réglages, date, lien vers le diff.

    `diffs` : une adresse de diff GitHub (sur le fichier) par contribution, ou None ; sans
    elle, et pour la rédaction initiale, la colonne porte un tiret.
    """

    def cellule(valeur: str) -> str:
        return re.sub(r"([\\`*_{}\[\]<>$|])", r"\\\1", valeur)

    lignes = [ENTETE_TABLEAU, "|:--|:--|:--|:--|:--|"]
    for rang, entree in enumerate(contributions):
        nom, libelle = signature_contribution(entree)
        effort = entree.get("effort")
        vitesse = entree.get("vitesse")
        effort = effort.lower() if effort and effort.lower() in _EFFORTS else effort
        vitesse = vitesse.lower() if vitesse and vitesse.lower() in _VITESSES else vitesse
        reglages = " · ".join(
            (effort or "effort non renseigné", vitesse or "vitesse non renseignée")
        )
        modele = libelle.split(" · ")[0]
        for suffixe in (vitesse, effort):
            if suffixe:
                modele = re.sub(rf"\s+{re.escape(suffixe)}\s*$", "", modele, flags=re.I)
        adresse = diffs[rang] if diffs and rang < len(diffs) else None
        lien = f"[voir le diff]({adresse})" if adresse else "—"
        lignes.append(
            "| "
            + " | ".join(
                cellule(c) for c in (nom, modele, reglages, _date_lisible(entree.get("date")))
            )
            + f" | {lien} |"
        )
    return "\n".join(lignes)


def signer_markdown(
    texte: str, contributions: list[dict], diffs: list[str | None] | None = None
) -> str:
    """Actualiser les signatures placées sous la mention non officielle de l’en-tête."""

    tableau = tableau_contributions(contributions, diffs)
    titre = re.match(r"\A(?:[^\S\n]*\n)*#[ \t]+[^\n]*(?:\n|$)", texte)
    position = titre.end() if titre else 0
    avant = texte[:position].rstrip("\n")
    # Seul le bloc éditorial au début est géré (anciennes lignes ou tableau, avant ou après la
    # mention). Le reste peut citer la signature.
    ligne = "(?:" + LIGNE_SIGNATURE.pattern + "|" + LIGNE_TABLEAU.pattern + ")"
    bloc = re.compile(r"\A(?:\n*" + ligne + r"(?:\n|$))*")
    apres = bloc.sub("", texte[position:]).lstrip("\n")
    mention, _, suite = apres.partition("\n")
    italique = mention.strip()
    if (
        italique.startswith(("*", "_"))
        and italique.endswith(italique[0])
        and "Corrigé rédigé par IA, non officiel." in italique
    ):
        apres = bloc.sub("", suite).lstrip("\n")
    else:
        mention = ""
    return "\n\n".join(partie for partie in (avant, mention, tableau, apres) if partie) + (
        "" if apres else "\n"
    )


def signer_latex(document: str, contributions: list[dict]) -> str:
    """Ajouter la signature au début du document autonome, en échappant les valeurs."""
    substitutions = {
        "\\": r"\textbackslash{}",
        "{": r"\{",
        "}": r"\}",
        "$": r"\$",
        "&": r"\&",
        "#": r"\#",
        "%": r"\%",
        "_": r"\_",
        "~": r"\textasciitilde{}",
        "^": r"\textasciicircum{}",
        "→": r"\ensuremath{\to}",
        "·": r"\ensuremath{\cdot}",
    }

    def proteger(texte: str) -> str:
        return "".join(substitutions.get(c, c) for c in texte)

    lignes = [
        r"\noindent\textbf{" + proteger(nom) + r"} $\cdot$ " + proteger(libelle) + r"\par"
        for nom, libelle in map(signature_contribution, contributions)
    ]
    debut = r"\begin{document}"
    signature = "\n".join(lignes) + "\n"
    if debut in document:
        return document.replace(debut, debut + "\n" + signature, 1)
    # Le modèle peut fournir le corps seul, éventuellement entre des bornes Markdown.
    ouverture = re.match(r"\s*`{3}[^\n]*\n", document)
    position = ouverture.end() if ouverture else 0
    return document[:position] + signature + document[position:]


def jumeau_copie(dossier: Path, slug: str, nom: object) -> Path | None:
    """Résoudre le jumeau dans le seul répertoire des copies du lot."""
    if not isinstance(nom, str):
        return None
    fichier = Path(nom)
    if not fichier.name.startswith(f"copie_{slug}_") or fichier.suffix not in (".md", ".tex"):
        return None
    jumeau = (dossier.parent / "copies" / fichier.name).with_suffix(".meta.json")
    return jumeau if jumeau.is_file() else None
