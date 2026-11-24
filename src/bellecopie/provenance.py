"""Provenance publique d'un corrigé et signatures lisibles dans ses différents formats."""

from __future__ import annotations

import re
from pathlib import Path

CHAMPS = ("provider", "model", "effort", "service_tier")
AVERTISSEMENT = "*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*"
LIGNE_SIGNATURE = re.compile(r"\*\*(?:Rédaction|Révision)\*\* · Modèle : [^\n]*")
ROLES = {"redaction": "Rédaction", "revision": "Révision"}
_INCONNU = "non renseigné"


def parametres(donnees: object) -> dict[str, str | None]:
    """Ne publier que les quatre valeurs textuelles de la signature."""
    source = donnees if isinstance(donnees, dict) else {}
    return {
        cle: " ".join(valeur.split())
        if isinstance(valeur := source.get(cle), str) and valeur.strip()
        else None
        for cle in CHAMPS
    }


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


def _libelles(valeurs: dict):
    return (
        ("Modèle", valeurs.get("model") or _INCONNU),
        ("Effort de raisonnement", valeurs.get("effort") or _INCONNU),
        ("Mode de vitesse", valeurs.get("service_tier") or _INCONNU),
    )


def signer_markdown(texte: str, provenance: dict) -> str:
    """Actualiser les signatures placées sous la mention non officielle de l’en-tête."""

    def proteger(valeur: str) -> str:
        return re.sub(r"([\\`*_{}\[\]<>$|])", r"\\\1", valeur)

    lignes = [
        f"**{nom}** · "
        + " · ".join(
            f"{libelle} : {proteger(valeur)}" for libelle, valeur in _libelles(provenance[role])
        )
        for role, nom in ROLES.items()
        if role in provenance
    ]
    titre = re.match(r"\A(?:[^\S\n]*\n)*#[ \t]+[^\n]*(?:\n|$)", texte)
    position = titre.end() if titre else 0
    avant = texte[:position].rstrip("\n")
    # Seul le bloc éditorial au début est géré. Le reste peut citer la signature.
    bloc = re.compile(r"\A(?:\n*" + LIGNE_SIGNATURE.pattern + r"(?:\n|$))*")
    apres = bloc.sub("", texte[position:]).lstrip("\n")
    mention, _, suite = apres.partition("\n")
    if mention.rstrip() == AVERTISSEMENT:
        apres = bloc.sub("", suite).lstrip("\n")
    else:
        mention = ""
    return "\n\n".join(partie for partie in (avant, mention, *lignes, apres) if partie) + (
        "" if apres else "\n"
    )


def signer_latex(document: str, provenance: dict) -> str:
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
    }
    lignes = []
    for role, nom in ROLES.items():
        if role in provenance:
            champs = [
                libelle + " : " + "".join(substitutions.get(c, c) for c in valeur)
                for libelle, valeur in _libelles(provenance[role])
            ]
            lignes.append(
                r"\noindent\textbf{" + nom + r"} $\cdot$ " + r" $\cdot$ ".join(champs) + r"\par"
            )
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
