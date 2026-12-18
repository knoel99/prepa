"""Retire la marque et le nom de site d'un contenu publié.

Le contenu publié (copies IA, corrigés brut et guidé, revues, sources LaTeX) doit
rester agnostique : aucune marque, aucun nom de site. Les chemins internes cités
par les revues (audit en base, ni affichées ni publiées sur R2) restent : les
réécrire changerait le sens des phrases.
L'information utile reste (« Corrigé rédigé par IA, non officiel. Signalez toute
erreur. »).

Fonction pure, sans I/O : `retirer_marque(texte) -> texte`. Elle sert à nettoyer
les données archivées (Markdown, `.tex`) et, dans le workflow de nettoyage R2,
les objets texte des copies. `contient_marque` dit s'il reste quelque chose.

    python -m bellecopie.export.sans_marque FICHIER...      # réécrit sur place
    python -m bellecopie.export.sans_marque --verifier FICHIER...  # code 1 si marque
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

# Anciennes graphies de la marque. Le nom actuel du site n'apparaît jamais dans un
# contenu publié non plus : on le traite comme les autres.
_NOMS = r"(?:La\s+Belle\s+Copie|Belle\s+Copie|Sujets\s+et\s+corrig[ée]s\.ai)"
# Le nom, nu ou mis en forme (LaTeX ou Markdown).
_MARQUE = (
    r"(?:\\(?:textit|emph|textbf|textsc)\{\s*" + _NOMS + r"\s*\}"
    r"|\*{1,2}" + _NOMS + r"\*{1,2}"
    r"|_" + _NOMS + r"_"
    r"|" + _NOMS + r")"
)
_SEPARATEUR = r"(?:---|--|—|–|-|·|:)"
_DOMAINES = (
    r"(?:https?://)?(?:www\.)?(?:labellecopie\.fr|sujet-corriges\.ai)"
    r"(?:/[^\s)\]}>`\"']*[^\s)\]}>`\"'.,;:!?])?/?"
)

_REGLES: tuple[tuple[re.Pattern[str], object], ...] = (
    # « (La Belle Copie) », « (corrigé rédigé par IA, La Belle Copie) »
    (re.compile(r"\s*\(\s*" + _MARQUE + r"\s*\)"), ""),
    (re.compile(r",\s*" + _MARQUE + r"(?=\s*[)\].,;*]|\s*$)", re.M), ""),
    # « Copie IA --- La Belle Copie »
    (re.compile(r"\s*" + _SEPARATEUR + r"\s*" + _MARQUE), ""),
    # « La Belle Copie --- copie IA » → « Copie IA »
    (
        re.compile(_MARQUE + r"\s*" + _SEPARATEUR + r"\s*(\S)"),
        lambda m: m.group(1).upper(),
    ),
    # « réalisée par IA (La Belle Copie) » déjà traité ; « par La Belle Copie » :
    (re.compile(r"\s+(?:par|de|sur|pour)\s+" + _MARQUE), ""),
    # Liens vers le site (anciens et nouveaux domaines).
    (re.compile(r"\s*<?" + _DOMAINES + r">?"), ""),
)

# Sensible à la casse : « une belle copie » (expression courante) n'est pas la marque.
_RESTE = re.compile(_NOMS + r"|labellecopie|sujet-corriges\.ai")

# Seule exception : le nom et l'adresse du site au pied des PDF de corrigés (gabarit
# `scripts/exporter/ressources/corrige.latex` du dépôt public), décision du propriétaire.
PIED_URL = r"Sujets et corrigés.ai · \href{https://sujet-corriges.ai}{https://sujet-corriges.ai}"


def retirer_marque(texte: str) -> str:
    """Le texte sans marque ni nom de site (idempotente)."""
    morceaux = texte.split(PIED_URL)  # le pied de page autorisé n'est pas retiré
    for i, morceau in enumerate(morceaux):
        for motif, remplacement in _REGLES:
            morceau = motif.sub(remplacement, morceau)
        morceaux[i] = morceau
    return PIED_URL.join(morceaux)


def contient_marque(texte: str) -> bool:
    """Vrai s'il reste une marque ou un domaine du site dans le texte."""
    return bool(_RESTE.search(texte.replace(PIED_URL, "")))


def main(argv: list[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    verifier = "--verifier" in args
    fichiers = [Path(a) for a in args if a != "--verifier"]
    restants = 0
    for chemin in fichiers:
        texte = chemin.read_text(encoding="utf-8")
        if verifier:
            if contient_marque(texte):
                print(f"marque : {chemin}")
                restants += 1
            continue
        propre = retirer_marque(texte)
        if propre != texte:
            chemin.write_text(propre, encoding="utf-8")
            print(f"nettoyé : {chemin}")
        if contient_marque(propre):
            print(f"marque restante : {chemin}", file=sys.stderr)
            restants += 1
    return 1 if restants else 0


if __name__ == "__main__":
    raise SystemExit(main())
