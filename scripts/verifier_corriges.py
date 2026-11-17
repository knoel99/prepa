#!/usr/bin/env python3
"""Contrôle de forme des corrigés brut/guidé (docs/CORRIGES.md), sans dépendance.

    python3 scripts/verifier_corriges.py                       # tout data/generated/corriges/
    python3 scripts/verifier_corriges.py ccinp_mp_maths-1_2026  # un ou plusieurs slugs

Code de sortie 1 si une erreur bloquante est trouvée. Ne juge pas le fond : il vérifie
la présence des fichiers, la méta, la structure imposée, les constructions que KaTeX
ne rend pas, et les figures (docs/CORRIGES.md, « Figures ») : chaque image pointe vers
un `figures/<slug>/<nom>.svg` existant, pas de `<svg>`/`<img>`/`data:`/chemin absolu,
concordance avec `meta.figures`, SVG sans script, gestionnaire `on…=` ni lien externe.

Épreuves rédactionnelles (docs/CORRIGES.md, « Épreuves rédactionnelles ») : la méta
`gabarit` (`dissertation`, `synthese`, absent = `questions`) doit suivre la matière
(`bellecopie.redaction.gabarit_corrige`, chargé par son chemin) ; un gabarit rédactionnel
veut `questions: 0`, un brut sans titre `##`, les sections de son gabarit, deux ou trois
`### Partie`, et pour une synthèse le nombre de mots `*(N mots)*` (dans la tolérance de
`meta.consignes` quand elle est donnée).

Contrôle git (piège du `.gitignore`, docs/PIPELINE.md) : le bloc « Repli legacy » du
`.gitignore` ignore `data/generated/corriges/*.md|*.pdf|*.json`. Sur une branche de données,
un NOUVEAU corrigé (ou revue, BILAN…) est donc ignoré en silence par `git add`. Le script
liste les fichiers du dossier présents sur disque, ignorés et non suivis (hors
`.construction/`) : erreur bloquante sur une branche `donnees/*`, avertissement ailleurs, avec
la commande `git add -f …` (ou `make donnees-add`). Hors dépôt git (dépôt public extrait,
archive), ce contrôle est sauté.
"""

from __future__ import annotations

import json
import re
import shlex
import subprocess
import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
DOSSIER = RACINE / "data" / "generated" / "corriges"
AVERTISSEMENT = "Corrigé rédigé par IA"
INTERDITS = [
    r"\\begin\{tikzpicture\}",
    r"\\newcommand",
    r"\\usepackage",
    r"\\documentclass",
    r"\\begin\{align\*?\}",
    r"\\begin\{equation\*?\}",
    r"\\begin\{itemize\}",
    r"\\begin\{enumerate\}",
    r"\\section\{",
]
ENCADRE = re.compile(r"^> \[!(INDICATION|METHODE|PIEGE|JURY)\]", re.M)

# Figures (même motif que apps/api/catalog/corriges.py).
NOM_FIGURE = r"[a-z0-9]+(?:-[a-z0-9]+)*"
IMAGE = re.compile(r"!\[(?P<alt>(?:\\.|[^\]\\])*)\]\((?P<cible>[^)\s]*)(?:\s+\"[^\"]*\")?\)")
HTML_IMAGE = re.compile(r"<\s*(svg|img)\b", re.I)
FIGURE_ALERTE_OCTETS = 400 * 1024
SVG_INTERDITS = [
    (re.compile(r"<\s*script\b", re.I), "élément <script>"),
    (re.compile(r"<[^>]*\son[a-z]+\s*=", re.I), "gestionnaire d'événement on…="),
    (re.compile(r"<\s*foreignObject\b", re.I), "élément <foreignObject>"),
    (re.compile(r"javascript:", re.I), "URL javascript:"),
]
# href / xlink:href / src / url(...) vers autre chose qu'une ancre interne ou data:.
SVG_LIEN = re.compile(
    r"""(?:\b(?:xlink:)?href|\bsrc)\s*=\s*["'](?!\s*(?:#|data:))([^"']*)["']"""
    r"""|url\(\s*["']?(?!\s*(?:#|data:))([^)"']+)""",
    re.I,
)


def _sans_code(texte: str) -> str:
    return re.sub(r"```.*?```", "", texte, flags=re.S)


def _commun(nom: str, texte: str) -> list[str]:
    err = []
    lignes = texte.lstrip().splitlines()
    if not lignes or not lignes[0].startswith("# "):
        err.append(f"{nom} : la première ligne doit être un titre « # … »")
    if AVERTISSEMENT not in texte[:600]:
        err.append(f"{nom} : avertissement « {AVERTISSEMENT}… » absent de l'en-tête")
    corps = _sans_code(texte)
    if corps.count("$$") % 2:
        err.append(f"{nom} : nombre impair de $$ (bloc mathématique non fermé)")
    for motif in INTERDITS:
        if re.search(motif, corps):
            err.append(f"{nom} : construction non rendue par KaTeX/Markdown : {motif}")
    return err


_EN_LIGNE = re.compile(r"(?<![$\\])\$(?!\$)[^$\n]+?(?<!\\)\$(?!\$)")
_BLOC = re.compile(r"\$\$(.+?)\$\$", re.S)
_RELATION = re.compile(r"(?<![<>!\\])=|\\(?:le|ge|leq|geq|iff|Rightarrow|Longrightarrow)\b")
#: Au-delà, la ligne est trop dense (doctrine : « Formules aérées » ; un paragraphe Markdown
#: tient sur une ligne, d'où un seuil plus large que les trois formules par phrase).
MAX_EN_LIGNE = 6
MAX_RELATIONS_BLOC = 2


def densite(nom: str, texte: str) -> list[str]:
    """Alertes d'aération : formules en ligne entassées, égalités enchaînées dans un bloc."""
    alertes: list[str] = []
    corps = _sans_code(texte)
    for bloc in _BLOC.findall(corps):
        if "\\\\" in bloc or "\\begin{cases}" in bloc:
            continue
        n = len(_RELATION.findall(bloc))
        if n > MAX_RELATIONS_BLOC or (n >= 2 and re.search(r"\\q?quad", bloc)):
            extrait = " ".join(bloc.split())[:70]
            alertes.append(f"{nom} : {n} relations sur une ligne de bloc, à découper : {extrait}")
    sans_blocs = _BLOC.sub("", corps)
    for numero, ligne in enumerate(sans_blocs.splitlines(), 1):
        n = len(_EN_LIGNE.findall(ligne))
        if n > MAX_EN_LIGNE:
            alertes.append(f"{nom} : {n} formules en ligne au paragraphe {numero}, à aérer")
    return alertes


def verifier(slug: str) -> tuple[list[str], list[str]]:
    erreurs: list[str] = []
    alertes: list[str] = []
    fichiers = {
        "meta": DOSSIER / f"corrige_{slug}.meta.json",
        "brut": DOSSIER / f"corrige-brut_{slug}.md",
        "guide": DOSSIER / f"corrige-guide_{slug}.md",
        "revue": DOSSIER / f"revue_{slug}.md",
    }
    for p in fichiers.values():
        if not p.exists():
            erreurs.append(f"fichier manquant : {p.name}")
    if erreurs:
        return erreurs, alertes

    try:
        meta = json.loads(fichiers["meta"].read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        return [f"méta illisible : {exc}"], alertes
    for cle in ("slug", "epreuve", "modele", "source", "sorties", "revue", "questions"):
        if cle not in meta:
            erreurs.append(f"méta : clé « {cle} » absente")
    if meta.get("slug") != slug:
        erreurs.append(f"méta : slug {meta.get('slug')!r} ≠ {slug!r}")
    ep = meta.get("epreuve", {})
    for cle in ("concours", "filiere", "matiere", "annee"):
        if cle not in ep:
            erreurs.append(f"méta : epreuve.{cle} absent")

    brut = fichiers["brut"].read_text(encoding="utf-8")
    guide = fichiers["guide"].read_text(encoding="utf-8")
    erreurs += _commun(fichiers["brut"].name, brut)
    erreurs += _commun(fichiers["guide"].name, guide)

    if ENCADRE.search(brut):
        erreurs.append("brut : encadrés pédagogiques ([!INDICATION]…) réservés au guidé")
    gabarit = meta.get("gabarit", GABARIT_QUESTIONS)
    erreurs += controle_gabarit(gabarit, ep.get("matiere"))
    if "sujets_au_choix" in meta and gabarit != "dissertation":
        erreurs.append("méta : sujets_au_choix est réservé au gabarit dissertation")
    for titre in ("## Présentation du sujet", "## Bilan"):
        if titre not in guide:
            erreurs.append(f"guidé : section « {titre} » absente")
    n_ind = len(re.findall(r"^> \[!INDICATION\]", guide, re.M))
    n_sol = len(re.findall(r"^#### Solution", guide, re.M))
    if n_ind == 0:
        erreurs.append("guidé : aucune [!INDICATION]")
    if gabarit in GABARITS_REDACTIONNELS:
        e, a = verifier_redactionnel(gabarit, meta, brut, guide)
        erreurs += e
        alertes += a
    else:
        n_q = int(meta.get("questions") or 0)
        if n_q and n_sol < 0.9 * n_q:
            alertes.append(f"guidé : {n_sol} « #### Solution » pour {n_q} questions annoncées")
    if len(guide) < 1.2 * len(brut):
        alertes.append(
            f"guidé ({len(guide)} c.) à peine plus long que le brut ({len(brut)} c.) : "
            "indications/méthodes trop maigres ?"
        )
    # Une synthèse tient en quelques centaines de mots : son brut est court par nature.
    if len(brut) < 4000 and gabarit != "synthese":
        alertes.append(f"brut très court ({len(brut)} c.)")
    alertes += densite("brut", brut) + densite("guidé", guide)
    e, a = verifier_figures(slug, meta, {"brut": brut, "guidé": guide})
    return erreurs + e, alertes + a


#: Gabarits du corrigé guidé (docs/CORRIGES.md) : à questions, ou rédactionnel.
GABARIT_QUESTIONS = "questions"
GABARITS_REDACTIONNELS = ("dissertation", "synthese")
SECTIONS_REDACTIONNELLES = {
    "dissertation": (
        "Présentation du sujet",
        "Analyse du sujet",
        "Problématique",
        "Plan détaillé",
        "Références et exemples",
        "Bilan",
    ),
    "synthese": (
        "Présentation du sujet",
        "Analyse du dossier",
        "Problématique",
        "Plan détaillé",
        "Bilan",
    ),
}
PARTIE = re.compile(r"^### Partie\b", re.M)
TITRE_SECONDAIRE = re.compile(r"^#{2,6}\s", re.M)
NOMBRE_MOTS = re.compile(r"^\*\(\s*(\d[\d\s  ]*)\s*mots\s*\)\*\s*$", re.M)
TOLERANCE_MOTS = 0.10


def _module_redaction():
    """`bellecopie.redaction`, chargé par son chemin (module pur, sans le reste du paquet).

    None si le fichier manque (script copié hors du dépôt) : le contrôle croisé
    matière ↔ gabarit est alors sauté, les autres contrôles restent.
    """
    import importlib.util

    chemin = RACINE / "src" / "bellecopie" / "redaction.py"
    if not chemin.is_file():
        return None
    spec = importlib.util.spec_from_file_location("_bellecopie_redaction", chemin)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


_REDACTION = _module_redaction()


def controle_gabarit(gabarit: object, matiere: object) -> list[str]:
    """Gabarit connu, et cohérent avec la matière (`bellecopie.redaction.gabarit_corrige`)."""
    if gabarit not in (GABARIT_QUESTIONS, *GABARITS_REDACTIONNELS):
        return [f"méta : gabarit {gabarit!r} inconnu (questions, dissertation ou synthese)"]
    if _REDACTION is None or not isinstance(matiere, str):
        return []
    attendu = _REDACTION.gabarit_corrige(matiere)
    if attendu != gabarit:
        return [
            f"méta : la matière « {matiere} » demande le gabarit {attendu!r}, "
            f"pas {gabarit!r} (docs/CORRIGES.md, « Épreuves rédactionnelles »)"
        ]
    return []


def _titres(texte: str, niveau: int) -> set[str]:
    corps = _sans_code(texte)
    return {m.group(1).strip() for m in re.finditer(rf"^{'#' * niveau} (.+?)\s*$", corps, re.M)}


def verifier_redactionnel(
    gabarit: str, meta: dict, brut: str, guide: str
) -> tuple[list[str], list[str]]:
    """Gabarit dissertation ou synthèse (docs/CORRIGES.md, « Épreuves rédactionnelles »)."""
    if "sujets_au_choix" in meta:
        return verifier_sujets_au_choix(gabarit, meta, brut, guide)
    erreurs: list[str] = []
    alertes: list[str] = []
    if meta.get("questions") != 0:
        erreurs.append(
            f"méta : questions = {meta.get('questions')!r}, attendu 0 pour un gabarit {gabarit}"
        )
    corps_brut = _sans_code(brut)
    if TITRE_SECONDAIRE.search(corps_brut):
        erreurs.append("brut : titre « ## … » dans la copie rédigée (ni titre ni numérotation)")
    if "**Problématique**" not in corps_brut:
        alertes.append("brut : pas de ligne « **Problématique** : … » après l'avertissement")

    titres = _titres(guide, 2)
    for titre in SECTIONS_REDACTIONNELLES[gabarit]:
        if titre not in titres:
            erreurs.append(f"guidé : section « ## {titre} » absente (gabarit {gabarit})")
    corps_guide = _sans_code(guide)
    n_parties = len(PARTIE.findall(corps_guide))
    if n_parties < 2:
        erreurs.append(f"guidé : {n_parties} « ### Partie », il en faut deux ou trois")
    elif n_parties > 3:
        alertes.append(f"guidé : {n_parties} « ### Partie », deux ou trois attendues")
    n_sol = len(re.findall(r"^#### Solution", corps_guide, re.M))
    if n_sol < n_parties:
        alertes.append(f"guidé : {n_sol} « #### Solution » pour {n_parties} parties")
    if not re.search(r"^> \[!(PIEGE|JURY)\]", guide, re.M):
        alertes.append("guidé : aucun [!PIEGE] ni [!JURY]")

    if gabarit == "synthese":
        for titre in ("Références et exemples", "Introduction et conclusion rédigées"):
            if titre in titres:
                alertes.append(f"guidé : section « ## {titre} » hors gabarit synthèse")
        annonces = NOMBRE_MOTS.findall(corps_brut)
        if not annonces:
            erreurs.append("brut : nombre de mots « *(N mots)* » absent de la synthèse")
        consignes = meta.get("consignes") or {}
        cible = consignes.get("mots") if isinstance(consignes, dict) else None
        if annonces and isinstance(cible, int) and cible > 0:
            mots = int(re.sub(r"\D", "", annonces[-1]))
            tolerance = consignes.get("tolerance", TOLERANCE_MOTS)
            bas, haut = round(cible * (1 - tolerance)), round(cible * (1 + tolerance))
            if not bas <= mots <= haut:
                erreurs.append(f"brut : {mots} mots annoncés, hors de [{bas}, {haut}]")
    return erreurs, alertes


def verifier_sujets_au_choix(
    gabarit: str, meta: dict, brut: str, guide: str
) -> tuple[list[str], list[str]]:
    """Contrôle chaque dissertation proposée, sans fusionner leurs plans distincts."""
    choix = meta["sujets_au_choix"]
    if (
        gabarit != "dissertation"
        or not isinstance(choix, list)
        or len(choix) < 2
        or any(
            not isinstance(sujet, dict)
            or type(sujet.get("numero")) is not int
            or sujet["numero"] != i
            or not isinstance(sujet.get("intitule"), str)
            or not sujet["intitule"].strip()
            or (
                "repere" in sujet
                and (
                    not isinstance(sujet["repere"], str)
                    or re.fullmatch(r"[A-Z]|[1-9]\d*", sujet["repere"]) is None
                )
            )
            for i, sujet in enumerate(choix, 1)
        )
    ):
        return [
            "méta : sujets_au_choix attend au moins deux dissertations numérotées "
            "1, 2… avec un intitulé non vide"
        ], []
    erreurs, alertes = [], []
    attendus = [sujet.get("repere", str(sujet["numero"])) for sujet in choix]
    if len(set(attendus)) != len(attendus):
        return ["méta : les repères des sujets au choix doivent être distincts"], []
    motif = re.compile(r"^## Sujet ([A-Z]|[1-9]\d*)(?:\s*[—–:\-].*)?\s*$", re.M)
    blocs = {}
    for nom, texte in (("brut", brut), ("guidé", guide)):
        corps = _sans_code(texte)
        titres = list(motif.finditer(corps))
        numeros = [m.group(1) for m in titres]
        if numeros != attendus:
            erreurs.append(
                f"{nom} : sujets au choix {numeros}, attendus {attendus}, une fois chacun"
            )
        blocs[nom] = {
            m.group(1): corps[m.end() : titres[i + 1].start() if i + 1 < len(titres) else None]
            for i, m in enumerate(titres)
        }
        avant = corps[: titres[0].start()] if titres else corps
        if nom == "brut" and TITRE_SECONDAIRE.search(avant):
            erreurs.append("brut : titre secondaire hors des sujets au choix")
    if erreurs:
        return erreurs, alertes
    simple = {k: v for k, v in meta.items() if k != "sujets_au_choix"}
    for numero in attendus:
        brut_sujet = blocs["brut"][numero]
        guide_sujet = blocs["guidé"][numero]
        if not brut_sujet.strip():
            erreurs.append(f"sujet {numero} : copie rédigée absente")
        if _titres(guide_sujet, 2):
            erreurs.append(
                f"sujet {numero} : les sections du guidé doivent commencer au niveau ###"
            )
        # Les sections internes sont décalées d'un niveau sous « ## Sujet N ».
        guide_sujet = re.sub(r"^#{3,6}(?=\s)", lambda m: m.group()[1:], guide_sujet, flags=re.M)
        e, a = verifier_redactionnel(gabarit, simple, brut_sujet, guide_sujet)
        erreurs.extend(f"sujet {numero} : {message}" for message in e)
        alertes.extend(f"sujet {numero} : {message}" for message in a)
    return erreurs, alertes


def verifier_svg(chemin: Path) -> tuple[list[str], list[str]]:
    """Un SVG publiable : rien d'exécutable, rien d'externe. Poids au-delà de 400 Ko : alerte."""
    erreurs: list[str] = []
    alertes: list[str] = []
    donnees = chemin.read_bytes()
    texte = donnees.decode("utf-8", errors="replace")
    if "<svg" not in texte:
        erreurs.append(f"{chemin.name} : pas d'élément <svg>")
    for motif, libelle in SVG_INTERDITS:
        if motif.search(texte):
            erreurs.append(f"{chemin.name} : {libelle} interdit")
    for m in SVG_LIEN.finditer(texte):
        cible = (m.group(1) or m.group(2) or "").strip()
        erreurs.append(f"{chemin.name} : référence externe interdite ({cible[:60]})")
    if len(donnees) > FIGURE_ALERTE_OCTETS:
        alertes.append(f"{chemin.name} : {len(donnees) // 1024} Ko (> 400 Ko), à alléger")
    return erreurs, alertes


def verifier_figures(slug: str, meta: dict, textes: dict[str, str]) -> tuple[list[str], list[str]]:
    erreurs: list[str] = []
    alertes: list[str] = []
    attendu = re.compile(rf"figures/{re.escape(slug)}/({NOM_FIGURE})\.svg")
    citees: set[str] = set()
    for etiquette, texte in textes.items():
        corps = _sans_code(texte)
        if HTML_IMAGE.search(corps):
            erreurs.append(
                f"{etiquette} : <svg>/<img> en HTML brut interdit (le site l'affiche en texte)"
            )
        for m in IMAGE.finditer(corps):
            cible = m.group("cible")
            if cible.startswith("data:"):
                erreurs.append(f"{etiquette} : image data: interdite")
                continue
            if cible.startswith("/") or "://" in cible:
                erreurs.append(f"{etiquette} : chemin absolu ou externe interdit ({cible})")
                continue
            trouve = attendu.fullmatch(cible)
            if trouve is None:
                erreurs.append(
                    f"{etiquette} : image hors contrat ({cible}), attendu figures/{slug}/<nom>.svg"
                )
                continue
            if not (DOSSIER / cible).is_file():
                erreurs.append(f"{etiquette} : figure absente ({cible})")
            if not m.group("alt").strip():
                alertes.append(f"{etiquette} : figure sans légende ({cible})")
            citees.add(cible)

    declarees = {f.get("fichier") for f in meta.get("figures") or [] if isinstance(f, dict)}
    for manquante in sorted(citees - declarees):
        erreurs.append(f"méta : figure citée mais absente de figures[] ({manquante})")
    for orpheline in sorted(declarees - citees):
        erreurs.append(f"méta : figures[] déclare une figure non citée ({orpheline})")

    dossier = DOSSIER / "figures" / slug
    if dossier.is_dir():
        for svg in sorted(dossier.glob("*.svg")):
            e, a = verifier_svg(svg)
            erreurs += e
            alertes += a
            if f"figures/{slug}/{svg.name}" not in citees:
                alertes.append(f"{svg.name} : présent mais cité par aucun corrigé")
    return erreurs, alertes


#: Dossiers de travail jamais versionnés (sources intermédiaires de construction des figures).
HORS_DONNEES = {".construction"}
#: Préfixe des branches qui versionnent les corrigés (docs/PIPELINE.md, « Branches de données »).
PREFIXE_BRANCHE_DONNEES = "donnees/"


def _git(args: list[str], cwd: Path) -> str | None:
    """Sortie de `git <args>` lancé dans `cwd`, ou None hors dépôt git (ou sans git)."""
    try:
        res = subprocess.run(
            ["git", *args], cwd=cwd, capture_output=True, text=True, check=False, timeout=60
        )
    except (FileNotFoundError, NotADirectoryError, subprocess.TimeoutExpired):
        return None
    return res.stdout if res.returncode == 0 else None


def branche_courante(dossier: Path) -> str | None:
    """Nom de la branche (vide en HEAD détachée), None hors dépôt git."""
    sortie = _git(["branch", "--show-current"], dossier)
    return None if sortie is None else sortie.strip()


def fichiers_ignores(dossier: Path) -> list[Path] | None:
    """Fichiers de `dossier` présents sur disque, ignorés par git et non suivis.

    Exclut `.construction/`. None si `dossier` n'est pas dans un dépôt git (pas de contrôle).
    """
    if not dossier.is_dir() or _git(["rev-parse", "--is-inside-work-tree"], dossier) is None:
        return None
    sortie = _git(
        ["ls-files", "--others", "--ignored", "--exclude-standard", "-z", "--", "."], dossier
    )
    if sortie is None:
        return None
    chemins = []
    for rel in filter(None, sortie.split("\0")):
        if HORS_DONNEES & set(Path(rel).parts):
            continue
        chemins.append(dossier / rel)
    return sorted(chemins)


def controle_git(dossier: Path) -> tuple[list[str], list[str]]:
    """(erreurs, alertes) du contrôle « fichiers ignorés en silence » ; rien hors dépôt git."""
    ignores = fichiers_ignores(dossier)
    if not ignores:
        return [], []
    branche = branche_courante(dossier) or ""
    try:
        racine = Path(_git(["rev-parse", "--show-toplevel"], dossier).strip())
        rel = [str(p.relative_to(racine)) for p in ignores]
    except (AttributeError, ValueError):
        rel = [str(p) for p in ignores]
    lignes = [f"{len(rel)} fichier(s) de corrigés ignoré(s) par git et non suivi(s) :"]
    lignes += [f"     {r}" for r in rel[:20]]
    if len(rel) > 20:
        lignes.append(f"     … et {len(rel) - 20} autre(s)")
    lignes.append(
        "   à ajouter avec : make donnees-add   (ou : git add -f "
        + " ".join(shlex.quote(r) for r in rel[:5])
        + (" …)" if len(rel) > 5 else ")")
    )
    message = "\n".join(lignes)
    if branche.startswith(PREFIXE_BRANCHE_DONNEES):
        return [f"branche {branche} : {message}"], []
    return [], [message]


def main(argv: list[str]) -> int:
    slugs = argv or sorted(
        p.name[len("corrige_") : -len(".meta.json")] for p in DOSSIER.glob("corrige_*.meta.json")
    )
    if not slugs:
        print(f"Aucun corrigé dans {DOSSIER}")
        return 0
    ko = 0
    for slug in slugs:
        erreurs, alertes = verifier(slug)
        etat = "KO" if erreurs else "ok"
        print(f"[{etat}] {slug}")
        for e in erreurs:
            print(f"   ✗ {e}")
        for a in alertes:
            print(f"   ! {a}")
        ko += bool(erreurs)
    print(f"{len(slugs) - ko}/{len(slugs)} corrigé(s) conformes.")
    erreurs, alertes = controle_git(DOSSIER)
    if erreurs or alertes:
        print("[KO] git" if erreurs else "[!] git")
        for e in erreurs:
            print(f"   ✗ {e}")
        for a in alertes:
            print(f"   ! {a}")
    return 1 if ko or erreurs else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
