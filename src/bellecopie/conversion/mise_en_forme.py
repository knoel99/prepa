"""Mise en forme d'un corrigé Markdown, sans réécriture du fond.

Les règles préparent le Markdown déjà présent sous une clé ``copies/`` pour
un rendu Pandoc (gabarit ``pandoc/corrige.latex``) :

- un titre, puis une hiérarchie stable : ``##`` pour une partie, un exercice
  ou un ``I.`` / ``II.`` au-dessus des questions ; ``### Question …`` pour la
  question ; ``####`` pour une sous-question ``(a)`` / ``(b)`` ou ``1.1``.
  On n'aplatit pas tout au même niveau, et une question ne devient jamais
  un titre ``#``. La ligne de titre est un seul heading ATX : la phrase qui
  suit reste dans le corps. Les questions restent dans l'ordre du fichier
  (l'ordre du sujet tel qu'il a été rédigé ; on ne réordonne pas).
  ``**Question Q1**`` devient ``### Question Q1`` : le ``Q`` déjà écrit devant
  le numéro est conservé, aucun numéro n'est inventé.
  ``**Question 6** (*)`` (espaces optionnels, astérisque échappé ou non)
  devient ``### Question 6 (*)`` : le marqueur sort du gras, rien n'est ajouté.
  ``**Question I.1**``, ``**Question A1.1**``, ``**Q8 — libellé**``,
  ``**Questions 8 et 9**`` et ``**Question 12 — libellé**`` suivent la même
  règle : le libellé déjà écrit est recopié. Une phrase qui continue après
  le gras n'entre pas dans le titre ;
- le dernier résultat porteur d'un ``=`` avant le carré de fin de rédaction,
  dans ``\\boxed{}`` (à défaut de carré, la dernière égalité du bloc) ;
- le ``d`` de dérivation ou d'intégration en ``\\mathrm{d}`` (ISO 80000-2 :
  l'opérateur, pas l'indice ni la constante) ;
- virgule décimale et tranches de trois chiffres du SI en français, là où
  le nombre n'est pas une numérotation (question, partie, année).

La prose est conservée. Une question réduite à des formules est signalée,
pas complétée : aucune justification n'est inventée.

Aucun envoi R2. Les six clés de corrections ponctuelles sont refusées à
l'écriture.
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
import tempfile
from dataclasses import asdict, dataclass, field
from pathlib import Path

# Corrections ponctuelles déjà posées sur ces clés. Ne pas les réécrire.
CLES_PROTEGEES = frozenset(
    {
        "copies/mines-ponts/pc/chimie/2026/claude-code.md",
        "copies/x-ens/mpi/informatique-c/2026/opus.md",
        "copies/agro-veto/tb/algorithmique-et-informatique/2026/claude-code.md",
        "copies/ccinp/mp/sciences-industrielles/2026/claude-code.md",
        "copies/x-ens/mp/maths-a/2022/sonnet-programme.md",
        "copies/x-ens/mp/maths-a/2022/haiku-annales.md",
    }
)

_GABARIT = Path(__file__).resolve().parent / "pandoc" / "corrige.latex"

_NUM = r"\d+(?:\.\d+)*(?:[a-zA-Z]|\.[a-zA-Z])?"
# « Question Q1 » : le Q fait partie de l'identifiant. « ### Q1 » : le Q est le
# marqueur abrégé, il ne reste pas dans l'identifiant.
_ID = rf"(?:[Qq][ \t]*)?{_NUM}"
# I, II, III… jusqu'à XIII. Le « ? » de tête interdit le mot vide.
_ROMAIN = r"(?=[IVX])(?:X{0,3})(?:IX|IV|V?I{0,3})"
_SOUS_QUESTION = (
    rf"(?:[ \t]*\.?[ \t]*\([ \t]*[a-zA-Z][ \t]*\)|[ \t]*[.\-][ \t]*[a-zA-Z]\)?)"
)
# « **Question 6** (*) » : le marqueur est hors du gras. Espaces optionnels,
# astérisque échappé (\*) ou non. Il est recopié, pas réécrit.
_MARQUEUR_ETOILE = re.compile(r"^\([ \t]*\\?\*[ \t]*\)$")
_LIGNE_TITRE = re.compile(
    rf"^(?P<hashes>#{{1,4}})[ \t]+(?P<corps>[^\n]+)$"
)
# Bloc question, y compris « ### Partie 1 — Question 2 » et « #### Question 1.1 ».
_BLOC_QUESTION = re.compile(
    r"^#{3,4} (?:Partie[ \t]+.+?[—–-][ \t]+)?Question "
)
_LIGNE_GRAS_BRUTE = re.compile(
    r"^(?P<indent>[ \t]*)\*\*(?P<body>.*?)\*\*(?P<apres>[^\n]*)$"
)
_LIGNE_ROMAINE_NUE = re.compile(rf"^Question[ \t]+(?P<id>{_ROMAIN}[ \t]*\.?[ \t]*{_NUM})[ \t]*$")
_PLAGE = re.compile(
    r"^Questions[ \t]+(?P<plage>\d+(?:[ \t]*,[ \t]*\d+)*[ \t]+et[ \t]+\d+)[ \t]*$"
)
_GREC = (
    "alpha|beta|gamma|delta|epsilon|varepsilon|zeta|eta|theta|vartheta|"
    "iota|kappa|lambda|mu|nu|xi|pi|varpi|rho|varrho|sigma|varsigma|tau|"
    "upsilon|phi|varphi|chi|psi|omega|ell|"
    "Gamma|Delta|Theta|Lambda|Xi|Pi|Sigma|Upsilon|Phi|Psi|Omega"
)
# Le d n'est pas une lettre de mot, ni le début d'une commande, ni un indice.
_DIFF = re.compile(
    rf"(?P<pref>\\,|[ \t])?(?<![A-Za-z\\^_])d[ \t]*"
    rf"(?P<var>[A-Za-z](?![A-Za-z])|\\(?:{_GREC})\b)"
)
_NOMBRE = re.compile(r"(?<![\w\\.,])(\d+)(?:([.,])(\d+))?(?![\w.,])")
_UNITES = re.compile(
    r"\s*(?:mm|cm|dm|km|nm|mg|kg|mol|mmol|Hz|kHz|MHz|eV|keV|MeV|"
    r"°C|K|Pa|kPa|MPa|bar|rad|sr|ohm|Ω|W|kW|J|kJ|N|V|kV|A|mA|s|ms|h|"
    r"L|mL|m|g|%)(?!['’\w])",
    re.IGNORECASE,
)
_RENVOI = re.compile(r"(?i)(?:questions?|parties?|exercices?|sections?|§|q\.|(?:^|\s)en)\s*$")
_LETTRES = re.compile(r"[A-Za-zÀ-ÿ]")
_MIN_JUSTIFICATION = 40


class CleProtegeeError(RuntimeError):
    """La clé fait partie des corrections ponctuelles : on n'écrit pas."""

    def __init__(self, cle: str):
        self.cle = cle
        super().__init__(f"Clé protégée, non réécrite : {cle}")


@dataclass
class Rapport:
    """Ce que les règles ont fait, et ce qu'elles ont refusé de deviner."""

    titre: str | None
    cle: str | None
    questions: list[str] = field(default_factory=list)
    ordre_sujet: bool = True
    resultats_encadres: int = 0
    differentiels: int = 0
    nombres_si: int = 0
    sans_justification: list[str] = field(default_factory=list)
    avertissements: list[str] = field(default_factory=list)


@dataclass
class MiseEnForme:
    """Markdown publié (site) et Markdown Pandoc (YAML + corps sans le H1)."""

    markdown: str
    pandoc: str
    rapport: Rapport


def cle_copie(nom: str) -> str | None:
    """Clé ``copies/…/*.md`` déduite du nom de fichier, ou ``None``."""
    base = Path(nom).name
    prefixe = next((p for p in ("copie_", "corrige_") if base.startswith(p)), None)
    if prefixe is None or not base.lower().endswith(".md"):
        return None
    corps = base[len(prefixe) : -3]
    if corps.endswith("_latex"):
        corps = corps[: -len("_latex")]
    morceaux = [m for m in corps.split("_") if m]
    index = next(
        (i for i, m in enumerate(morceaux) if re.fullmatch(r"\d{4}", m) and i >= 3),
        None,
    )
    if index is None:
        return None
    concours = "_".join(morceaux[: index - 2])
    filiere = morceaux[index - 2]
    matiere = morceaux[index - 1]
    annee = morceaux[index]
    if not concours or not filiere or not matiere:
        return None
    reste = "_".join(morceaux[index + 1 :])
    if reste.endswith("_latex"):
        reste = reste[: -len("_latex")]
    variante = reste.strip("_-").replace("_", "-")
    if not variante:
        return None
    return f"copies/{concours}/{filiere}/{matiere}/{annee}/{variante}.md"


def exiger_non_protegee(chemin: str | Path) -> str | None:
    """Lève si le nom vise une des six clés. Ne lit pas le fichier."""
    cle = cle_copie(str(chemin))
    if cle in CLES_PROTEGEES:
        raise CleProtegeeError(cle)
    return cle


def appliquer(markdown: str, *, cle: str | None = None) -> MiseEnForme:
    """Applique les règles. Ne écrit rien, n'appelle aucun réseau."""
    texte, titre = _joindre_titre(markdown)
    texte, questions = _titres_questions(texte)
    texte, n_diff, n_nombres = _typo(texte)
    texte, n_cadres, sans_prose = _questions(texte, questions)
    ordre = _ordre_ok(questions)
    avertissements: list[str] = []
    if not ordre and questions:
        avertissements.append(
            "Questions hors de l'ordre du fichier après lecture des numéros : "
            + ", ".join(questions)
            + ". Le texte n'a pas été réordonné."
        )
    if not titre:
        avertissements.append("Pas de titre de niveau 1 en tête de document.")
    if sans_prose:
        avertissements.append(
            "Questions sans phrase de justification (signalées, non complétées) : "
            + ", ".join(sans_prose)
            + "."
        )
    rapport = Rapport(
        titre=titre,
        cle=cle,
        questions=questions,
        ordre_sujet=ordre,
        resultats_encadres=n_cadres,
        differentiels=n_diff,
        nombres_si=n_nombres,
        sans_justification=sans_prose,
        avertissements=avertissements,
    )
    return MiseEnForme(markdown=texte, pandoc=markdown_pandoc(texte, titre), rapport=rapport)


def markdown_pandoc(markdown: str, titre: str | None, *, engine: str = "pdflatex") -> str:
    """Front matter lu par le gabarit. Le H1 n'est pas répété sous le titre."""
    lignes = ["---"]
    if titre:
        lignes.append(f"title: {_yaml(titre)}")
    lignes.append("lang: fr-FR")
    lignes.append("geometry:")
    lignes.append("- margin=2.2cm")
    lignes.append('linestretch: "1.5"')
    if engine == "pdflatex":
        lignes.append("fontenc:")
        lignes.append("- T1")
        lignes.append("inputenc: utf8")
        lignes.append("lmodern: true")
    lignes.append("---")
    lignes.append("")
    return "\n".join(lignes) + _retirer_premier_h1(markdown)


def gabarit_pandoc() -> Path:
    """Chemin du gabarit LaTeX versionné."""
    return _GABARIT


def rendre_pdf(
    source_pandoc: str,
    pdf: Path,
    *,
    engine: str = "pdflatex",
    pdfstandard: str | None = None,
) -> None:
    """Compile le Markdown Pandoc. N'écrit pas le Markdown source."""
    if not shutil.which("pandoc"):
        raise RuntimeError("pandoc introuvable")
    if not shutil.which(engine):
        raise RuntimeError(f"moteur LaTeX introuvable : {engine}")
    pdf.parent.mkdir(parents=True, exist_ok=True)
    # Fichier temporaire : ne pas réutiliser le .md jumeau du PDF, qui peut
    # être le Markdown publié que l'appelant vient d'écrire.
    with tempfile.NamedTemporaryFile(
        mode="w",
        suffix=".md",
        prefix="corrige-",
        dir=pdf.parent,
        delete=False,
        encoding="utf-8",
    ) as tampon:
        tampon.write(source_pandoc)
        travail = Path(tampon.name)
    cmd = [
        "pandoc",
        str(travail),
        "-o",
        str(pdf),
        f"--pdf-engine={engine}",
        "--template",
        str(_GABARIT),
        "--highlight-style=tango",
    ]
    if pdfstandard:
        cmd.extend(["-V", f"pdfstandard={pdfstandard}"])
    try:
        proc = subprocess.run(cmd, capture_output=True, text=True)
    finally:
        travail.unlink(missing_ok=True)
    if proc.returncode != 0:
        detail = (proc.stderr or proc.stdout or "").strip()
        raise RuntimeError(detail[-1200:] or f"pandoc a quitté avec {proc.returncode}")


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(
        prog="bellecopie mettre-en-forme",
        description=(
            "Met en forme un corrigé Markdown (titres, \\boxed, d romain, SI). "
            "N'envoie rien vers R2 et refuse les clés de corrections ponctuelles."
        ),
    )
    ap.add_argument("sources", nargs="+", type=Path, help="fichiers Markdown")
    ap.add_argument(
        "--sortie",
        type=Path,
        help="fichier .md (une source) ou dossier",
    )
    ap.add_argument("--pdf", action="store_true", help="compile aussi le PDF via le gabarit")
    ap.add_argument("--engine", default="pdflatex", help="moteur LaTeX (défaut : pdflatex)")
    ap.add_argument(
        "--pdfstandard",
        default=None,
        help="valeur Pandoc pdfstandard, ex. ua-2 (LuaLaTeX seulement ; pas le défaut)",
    )
    args = ap.parse_args(argv)
    if args.sortie and len(args.sources) != 1 and args.sortie.suffix == ".md":
        ap.error("--sortie fichier.md exige une seule source.")

    erreurs = 0
    for source in args.sources:
        try:
            cle = exiger_non_protegee(source)
        except CleProtegeeError as exc:
            print(exc, file=sys.stderr)
            erreurs += 1
            continue
        if not source.is_file():
            print(f"introuvable : {source}", file=sys.stderr)
            erreurs += 1
            continue
        resultat = appliquer(source.read_text(encoding="utf-8"), cle=cle)
        destination = _destination(source, args.sortie)
        try:
            exiger_non_protegee(destination)
        except CleProtegeeError as exc:
            print(exc, file=sys.stderr)
            erreurs += 1
            continue
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(resultat.markdown, encoding="utf-8")
        rapport_path = destination.with_suffix(".rapport.json")
        rapport_path.write_text(
            json.dumps(asdict(resultat.rapport), ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )
        print(
            f"[écrit] {destination.name}  "
            f"{len(resultat.rapport.questions)} questions, "
            f"{resultat.rapport.resultats_encadres} encadrés, "
            f"{resultat.rapport.differentiels} d, "
            f"{resultat.rapport.nombres_si} nombres"
        )
        for avertissement in resultat.rapport.avertissements:
            print(f"  {avertissement}", file=sys.stderr)
        if args.pdf:
            pdf = destination.with_suffix(".pdf")
            try:
                rendre_pdf(
                    markdown_pandoc(resultat.markdown, resultat.rapport.titre, engine=args.engine),
                    pdf,
                    engine=args.engine,
                    pdfstandard=args.pdfstandard,
                )
            except RuntimeError as exc:
                print(f"[pdf] échec {pdf.name} : {exc}", file=sys.stderr)
                erreurs += 1
            else:
                print(f"[pdf] {pdf.name}")
    return 1 if erreurs else 0


def decouper(texte: str) -> list[tuple[str, str]]:
    """Segments ``texte``, ``math`` ou ``code``. Les délimiteurs restent dans le segment."""
    n = len(texte)
    i = 0
    segs: list[tuple[str, str]] = []
    buf: list[str] = []

    def flush() -> None:
        if buf:
            segs.append(("texte", "".join(buf)))
            buf.clear()

    while i < n:
        if texte.startswith("```", i):
            flush()
            j = texte.find("```", i + 3)
            if j < 0:
                segs.append(("code", texte[i:]))
                return segs
            segs.append(("code", texte[i : j + 3]))
            i = j + 3
            continue
        if texte[i] == "`":
            flush()
            j = texte.find("`", i + 1)
            if j < 0:
                buf.append(texte[i:])
                break
            segs.append(("code", texte[i : j + 1]))
            i = j + 1
            continue
        if texte.startswith(r"\$", i):
            buf.append(r"\$")
            i += 2
            continue
        if texte.startswith("$$", i):
            flush()
            j = texte.find("$$", i + 2)
            if j < 0:
                buf.append(texte[i:])
                break
            segs.append(("math", texte[i : j + 2]))
            i = j + 2
            continue
        if texte[i] == "$":
            j = texte.find("$", i + 1)
            if j < 0 or "\n" in texte[i + 1 : j]:
                buf.append("$")
                i += 1
                continue
            flush()
            segs.append(("math", texte[i : j + 1]))
            i = j + 1
            continue
        buf.append(texte[i])
        i += 1
    flush()
    return segs


def _joindre_titre(markdown: str) -> tuple[str, str | None]:
    """Recolle les H1 consécutifs du début (titre coupé par la lecture PDF)."""
    lignes = markdown.split("\n")
    i = 0
    while i < len(lignes) and not lignes[i].strip():
        i += 1
    titres: list[str] = []
    j = i
    while j < len(lignes) and lignes[j].startswith("# ") and not lignes[j].startswith("##"):
        titres.append(lignes[j][2:].strip())
        j += 1
    if not titres:
        return markdown, None
    titre = re.sub(r"\s+", " ", " ".join(titres)).strip()
    return "\n".join([*lignes[:i], f"# {titre}", *lignes[j:]]), titre


def _titres_questions(markdown: str) -> tuple[str, list[str]]:
    lignes = markdown.split("\n")
    ids: list[str] = []
    fence = False
    for i, ligne in enumerate(lignes):
        if ligne.startswith("```"):
            fence = not fence
            continue
        if fence:
            continue
        nouvelle, identifiant = _ligne_question(ligne)
        if identifiant:
            lignes[i] = nouvelle
            ids.append(identifiant)
            continue
        partie = _ligne_partie(ligne)
        if partie is not None:
            lignes[i] = partie
    return "\n".join(lignes), ids


def _couper_id(reste: str, *, q_abrege: bool) -> tuple[str, str] | None:
    """Identifiant recopié, puis le libellé qui suit. ``None`` si ça n'en est pas un."""
    if not q_abrege:
        romain = re.match(rf"{_ROMAIN}[ \t]*\.?[ \t]*{_NUM}", reste)
        if romain and re.match(_ROMAIN + r"$", romain.group(0).split(".")[0].strip()):
            return romain.group(0), reste[romain.end() :]
        lettre = re.match(rf"[A-HJ-Z][ \t]*{_NUM}", reste)
        if lettre:
            return lettre.group(0), reste[lettre.end() :]
        numerique = re.match(rf"(?:[Qq][ \t]*)?{_NUM}(?:{_SOUS_QUESTION})?", reste)
        if numerique:
            return numerique.group(0), reste[numerique.end() :]
        return None
    numerique = re.match(rf"{_NUM}(?:{_SOUS_QUESTION})?", reste)
    if numerique and numerique.group(0):
        return numerique.group(0), reste[numerique.end() :]
    return None


def _suffixe_de_titre(reste: str, *, phrase_apres: bool) -> str | None:
    """Libellé à recopier, ou ``None`` si c'est une phrase à ne pas absorber."""
    if reste.strip() in ("", "."):
        return ""
    if re.match(r"^[ \t]*[—–][ \t]*\S", reste) or re.match(r"^[ \t]+-[ \t]+\S", reste):
        return reste.rstrip()
    if re.fullmatch(r"[ \t]*\([^)\n]{1,80}\)[ \t]*", reste):
        return " " + reste.strip()
    if re.fullmatch(r"[ \t]+Stratégie\.?[ \t]*", reste):
        return " " + reste.strip()
    if phrase_apres:
        return None
    libelle = reste.strip()
    if ". " in libelle[2:] or ":" in libelle or len(libelle) > 120:
        return None
    return reste.rstrip()


def _classe_apres(apres: str) -> tuple[str, str]:
    brut = apres.strip()
    if not brut:
        return "vide", ""
    if _MARQUEUR_ETOILE.fullmatch(brut):
        return "etoile", brut
    if brut == ".":
        return "point", ""
    if re.fullmatch(r"\([^()\n]{1,80}\)", brut) and "." not in brut and ":" not in brut:
        return "paren", brut
    if re.fullmatch(r"(?:\$[^$\n]+\$|[ \t])+", brut):
        return "math", brut
    return "phrase", brut


def _est_sous_question(identifiant: str) -> bool:
    """``(a)``, ``1.a``, ``26-a``, ``4.a)`` ou ``1.1``. ``I.1`` et ``A1.1`` restent des questions."""
    idn = identifiant.strip()
    if re.search(r"\([ \t]*[a-zA-Z][ \t]*\)\s*$", idn):
        return True
    if re.search(r"\d[ \t]*[.\-][ \t]*[a-zA-Z]\)?\s*$", idn):
        return True
    return bool(re.fullmatch(r"\d+(?:\.\d+)+", idn))


def _niveau_question(identifiant: str) -> str:
    """``####`` sous la question, ``###`` pour la question. Jamais ``#``."""
    if _est_sous_question(identifiant):
        return "####"
    return "###"


def _rendre_titre(mot: str, identifiant: str, suffixe: str, extras: list[str]) -> str:
    base = f"{_niveau_question(identifiant)} {mot} {identifiant}{suffixe}".rstrip()
    suite = [extra.strip() for extra in extras if extra.strip()]
    return " ".join([base, *suite])


def _phrase_hors_maths(texte: str) -> bool:
    nu = re.sub(r"\$\$[\s\S]*?\$\$|\$[^$\n]*\$", "", texte)
    return ". " in nu


def _est_entete_partie(texte: str) -> bool:
    """Partie, exercice ou ``I —`` / ``II.1 —``, pas une phrase ni un tableau."""
    if not texte or len(texte) > 200 or re.search(r"\bQuestions?\b", texte):
        return False
    if re.match(
        r"(?i)^partie[ \t]+(?:principale|[A-Z](?![A-Za-zÀ-ÿ])|\d+|" + _ROMAIN + r")\b",
        texte,
    ):
        if "—" not in texte and "–" not in texte:
            return bool(re.match(r"(?i)^partie[ \t]+(?:principale|[A-Z]|\d+|" + _ROMAIN + r")$", texte))
        return not _phrase_hors_maths(texte)
    if re.match(r"(?i)^exercice[ \t]+(?:\d+|d['’]|\S+[ \t]*[—–-])", texte):
        return not _phrase_hors_maths(texte)
    if re.match(r"(?i)^problème[ \t]+(?:\d+|[A-Z]|" + _ROMAIN + r")\b", texte):
        return not _phrase_hors_maths(texte)
    if re.match(rf"^(?:{_ROMAIN})(?:\.\d+)?[ \t]*[—–][ \t]+\S", texte):
        return not _phrase_hors_maths(texte)
    return False


def _est_romain_point(texte: str) -> bool:
    """``I. Libellé`` court, sans seconde phrase. Réservé au gras (plan), pas à la prose."""
    morceau = re.match(rf"^(?:{_ROMAIN})\.[ \t]+(\S.*)$", texte)
    if not morceau or len(texte) > 140:
        return False
    reste = morceau.group(1).strip()
    # Un intitulé de plan, pas une cellule de tableau (« I. Apparte- », « II. Altérité »).
    if len(reste) < 25 or reste.endswith("-"):
        return False
    if re.search(r"\.\s+\S", reste):
        return False
    return True


def _ligne_question_prefacee(ligne: str) -> tuple[str, str | None]:
    """``Partie 1 — Question 2 (a)`` : le texte reste, le niveau suit la sous-question."""
    brut = re.sub(r"^#{1,4}[ \t]+", "", ligne.strip())
    gras = _LIGNE_GRAS_BRUTE.match(brut)
    suite = ""
    extras: list[str] = []
    if gras and gras.group("indent") == "":
        genre, charge = _classe_apres(gras.group("apres"))
        body = gras.group("body").strip()
        if genre == "phrase":
            suite = charge
        elif genre in {"etoile", "paren", "math"}:
            extras.append(charge)
    elif brut.startswith("**"):
        return ligne, None
    else:
        body = brut
    q = re.match(r"^Partie[ \t]+\S.+?[—–-][ \t]+(?P<q>Question[ \t]+.+)$", body)
    if not q:
        return ligne, None
    analyse = _analyser_corps(q.group("q"), phrase_apres=False)
    if not analyse:
        return ligne, None
    _mot, identifiant, _suffixe = analyse
    titre = " ".join([f"{_niveau_question(identifiant)} {body}", *[e.strip() for e in extras if e.strip()]])
    if suite:
        return f"{titre}\n\n{suite}", identifiant
    return titre, identifiant


def _ligne_partie(ligne: str) -> str | None:
    """Ramène une partie, un exercice ou un ``I —`` au niveau ``##``. ``None`` si rien à faire."""
    brut = ligne.strip()
    if not brut or brut.startswith("## ") or brut.startswith("##\t"):
        return None
    corps = re.sub(r"^#{1,6}[ \t]+", "", brut)
    if re.match(r"(?:Questions|Question|question|Q)(?:[ \t]|\d)", corps.replace("**", "").lstrip()):
        return None
    gras = _LIGNE_GRAS_BRUTE.match(corps)
    if gras and gras.group("indent") == "" and gras.group("apres").count("**") >= 2:
        # Titre coupé par une formule (« I — … ** $S$ ** suite »). Deux plans
        # romains sur la même ligne sont un tableau, pas une partie.
        tout = corps.replace("**", "").strip()
        if _est_entete_partie(tout) and not _phrase_hors_maths(tout):
            rendu = f"## {tout}"
            return None if rendu == brut else rendu
        return None
    titre, suite = _separer_partie(corps)
    if titre is None:
        return None
    rendu = f"## {titre}"
    if suite:
        rendu = f"{rendu}\n\n{suite}"
    return None if rendu == brut else rendu


def _separer_partie(corps: str) -> tuple[str | None, str]:
    gras = _LIGNE_GRAS_BRUTE.match(corps)
    if gras and gras.group("indent") == "":
        genre, charge = _classe_apres(gras.group("apres"))
        body = gras.group("body").strip()
        if genre == "math":
            candidat = f"{body} {charge}".strip()
            if _est_entete_partie(candidat) or _est_entete_partie(body):
                return (candidat if _est_entete_partie(candidat) else body), ""
        if genre == "phrase":
            if _est_entete_partie(body) or _est_romain_point(body):
                return body, charge
        if genre in {"vide", "point"} and (_est_entete_partie(body) or _est_romain_point(body)):
            return body, ""
        return None, ""
    if _est_entete_partie(corps.strip()):
        return corps.strip(), ""
    return None, ""


def _analyser_corps(corps: str, *, phrase_apres: bool) -> tuple[str, str, str] | None:
    """``(mot, identifiant, suffixe)`` ou ``None``. Le mot est Question ou Questions."""
    plage = _PLAGE.match(corps.strip())
    if plage and not phrase_apres:
        return "Questions", plage.group("plage"), ""
    mot = re.match(r"(?P<mot>Questions|Question|question|Q)(?P<suite>.*)$", corps.strip())
    if not mot:
        return None
    suite = mot.group("suite")
    abrege = mot.group("mot") == "Q"
    if abrege:
        if not suite or suite[0].isspace() and not suite.lstrip()[:1].isdigit():
            return None
        if suite[0].isspace():
            suite = suite.lstrip()
    elif not suite.startswith((" ", "\t")):
        return None
    else:
        suite = suite.lstrip()
    coupe = _couper_id(suite, q_abrege=abrege)
    if not coupe:
        return None
    identifiant, reste = coupe
    suffixe = _suffixe_de_titre(reste, phrase_apres=phrase_apres)
    if suffixe is None:
        return None
    return "Question", identifiant, suffixe


def _ligne_question(ligne: str) -> tuple[str, str | None]:
    nue = _LIGNE_ROMAINE_NUE.match(ligne.strip())
    if nue and not ligne.lstrip().startswith("#"):
        identifiant = nue.group("id")
        return f"{_niveau_question(identifiant)} Question {identifiant}", identifiant
    prefacee, identifiant = _ligne_question_prefacee(ligne)
    if identifiant:
        return prefacee, identifiant
    gras = _LIGNE_GRAS_BRUTE.match(ligne)
    if gras and gras.group("indent") == ligne[: len(gras.group("indent"))]:
        genre, charge = _classe_apres(gras.group("apres"))
        phrase = genre == "phrase"
        analyse = _analyser_corps(gras.group("body"), phrase_apres=phrase)
        # Un numéro seul suivi d'une phrase est un renvoi, pas un titre.
        if analyse and phrase and analyse[2] == "":
            analyse = None
        if analyse:
            mot, identifiant, suffixe = analyse
            extras: list[str] = []
            suite = ""
            if genre in {"etoile", "paren", "math"}:
                extras.append(charge)
            elif phrase:
                suite = charge
            titre = _rendre_titre(mot, identifiant, suffixe, extras)
            if suite:
                return f"{titre}\n\n{suite}", identifiant
            return titre, identifiant
    titre = _LIGNE_TITRE.match(ligne)
    if not titre:
        return ligne, None
    corps = titre.group("corps").lstrip()
    if not re.match(r"(?:Questions|Question|question|Q)(?:[ \t]|\d)", corps):
        return ligne, None
    analyse = _analyser_corps(corps, phrase_apres=False)
    if not analyse:
        return ligne, None
    mot, identifiant, suffixe = analyse
    return _rendre_titre(mot, identifiant, suffixe, []), identifiant


def _ordre_ok(ids: list[str]) -> bool:
    cles = [_cle_ordre(identifiant) for identifiant in ids]
    return all(gauche <= droite for gauche, droite in zip(cles, cles[1:], strict=False))


def _cle_ordre(identifiant: str) -> tuple:
    cle = []
    for morceau in re.findall(r"\d+|[A-Za-z]+", identifiant):
        if morceau.isdigit():
            cle.append((0, int(morceau)))
        else:
            cle.append((1, morceau.lower()))
    return tuple(cle)


def _typo(markdown: str) -> tuple[str, int, int]:
    diffs = 0
    nombres = 0
    avant = ""
    morceaux: list[str] = []
    for genre, contenu in decouper(markdown):
        if genre == "math":
            ouvert, coeur, ferme = _coeur_math(contenu)
            coeur, n_diff = _differentielles(coeur)
            renvoi = _math_est_renvoi(avant, coeur)
            coeur, n_nombres = _nombres_math(coeur, renvoi=renvoi)
            diffs += n_diff
            nombres += n_nombres
            morceaux.append(ouvert + coeur + ferme)
        elif genre == "texte":
            texte, n_nombres = _nombres(contenu, "texte", renvoi=False)
            nombres += n_nombres
            morceaux.append(texte)
        else:
            morceaux.append(contenu)
        avant += contenu
    return "".join(morceaux), diffs, nombres


def _coeur_math(segment: str) -> tuple[str, str, str]:
    if segment.startswith("$$") and segment.endswith("$$"):
        return "$$", segment[2:-2], "$$"
    return "$", segment[1:-1], "$"


def _differentielles(math: str) -> tuple[str, int]:
    """Opérateur d de df/dx et de l'intégrale. Laisse ``\\mathrm{d}``, ``\\dim``, ``x_d``."""
    protege, trous = _masquer_texte(math)
    compte = 0

    def repl(m: re.Match[str]) -> str:
        nonlocal compte
        compte += 1
        var = m.group("var")
        pref = m.group("pref") or ""
        if pref in (" ", "\t") and protege[: m.start()].endswith("\\,"):
            # Le \, est déjà là : on ne fait que romain du d (« t \, dt »).
            return rf"\mathrm{{d}}{var}"
        if pref:
            return rf"\, \mathrm{{d}}{var}"
        i = m.start()
        avant = protege[i - 1] if i else ""
        if avant in ")]}" or avant.isdigit():
            return rf"\, \mathrm{{d}}{var}"
        return rf"\mathrm{{d}}{var}"

    sortie = _DIFF.sub(repl, protege)
    return _demasquer(sortie, trous), compte


def _masquer_texte(math: str) -> tuple[str, list[str]]:
    """Retire ``\\text{…}`` et ``\\mbox{…}`` le temps du passage sur le d."""
    trous: list[str] = []
    sortie: list[str] = []
    i = 0
    while i < len(math):
        masque = False
        for nom in ("text", "mbox", "textrm", "operatorname"):
            marque = "\\" + nom + "{"
            if math.startswith(marque, i):
                fin = _ferme_accolade(math, i + len(marque) - 1)
                if fin is None:
                    break
                trous.append(math[i : fin + 1])
                sortie.append(f"\x00{len(trous) - 1}\x00")
                i = fin + 1
                masque = True
                break
        if masque:
            continue
        sortie.append(math[i])
        i += 1
    return "".join(sortie), trous


def _ferme_accolade(texte: str, ouverture: int) -> int | None:
    profondeur = 0
    for i in range(ouverture, len(texte)):
        if texte[i] == "{":
            profondeur += 1
        elif texte[i] == "}":
            profondeur -= 1
            if profondeur == 0:
                return i
    return None


def _demasquer(texte: str, trous: list[str]) -> str:
    def repl(m: re.Match[str]) -> str:
        return trous[int(m.group(1))]

    return re.sub(r"\x00(\d+)\x00", repl, texte)


def _math_est_renvoi(avant: str, coeur: str) -> bool:
    if not re.fullmatch(r"\s*\d+\.\d+\s*", coeur):
        return False
    return bool(_RENVOI.search(avant[-48:]))


def _nombres_math(math: str, *, renvoi: bool) -> tuple[str, int]:
    """Nombres du mode maths. L'intérieur de ``\\text`` suit la règle du texte."""
    protege, trous = _masquer_texte(math)
    compte = 0
    trous_finis: list[str] = []
    for trou in trous:
        nouveau, n = _nombres_dans_commande_texte(trou)
        compte += n
        trous_finis.append(nouveau)
    protege, n = _nombres(protege, "math", renvoi=renvoi)
    return _demasquer(protege, trous_finis), compte + n


def _nombres_dans_commande_texte(commande: str) -> tuple[str, int]:
    ouverture = commande.find("{")
    if ouverture < 0 or not commande.endswith("}"):
        return commande, 0
    interieur, n = _nombres(commande[ouverture + 1 : -1], "texte", renvoi=False)
    return commande[: ouverture + 1] + interieur + "}", n


def _dans_titre(texte: str, debut: int) -> bool:
    """Un nombre dans un heading ATX est une numérotation, pas une mesure."""
    debut_ligne = texte.rfind("\n", 0, debut) + 1
    return bool(re.match(r"#{1,6}[ \t]", texte[debut_ligne:]))


def _nombres(texte: str, genre: str, *, renvoi: bool) -> tuple[str, int]:
    if renvoi:
        return texte, 0
    compte = 0

    def repl(m: re.Match[str]) -> str:
        nonlocal compte
        if _dans_titre(texte, m.start()):
            return m.group(0)
        entier, sep, frac = m.group(1), m.group(2), m.group(3)
        suite = texte[m.end() :]
        if sep == "," and _est_separateur(texte, m.start(), m.end()):
            return m.group(0)
        if genre == "texte" and sep and _est_numerotation(entier, frac, suite):
            return m.group(0)
        forme = _formater_nombre(entier, sep, frac, genre)
        if forme == m.group(0):
            return m.group(0)
        compte += 1
        return forme

    return _NOMBRE.sub(repl, texte), compte


def _est_separateur(texte: str, debut: int, fin: int) -> bool:
    """Virgule d'intervalle ou d'argument : ``[0,1]``, ``]0,1[``, ``f(1,2)``."""
    avant = texte[debut - 1] if debut else ""
    apres = texte[fin] if fin < len(texte) else ""
    return avant in "[(]" and apres in "])["


def _est_numerotation(entier: str, frac: str, suite: str) -> bool:
    """``2.2`` ou ``question 7.1`` : pas une mesure. ``0.5`` et ``9.81 m`` si."""
    return not (entier.startswith("0") or len(frac) >= 2 or _UNITES.match(suite))


def _formater_nombre(entier: str, sep: str | None, frac: str | None, genre: str) -> str:
    espace = r"\," if genre == "math" else "\u00a0"
    virgule = "{,}" if genre == "math" else ","
    gauche = _tranches(entier, depuis_la_droite=True)
    if frac is None:
        return espace.join(gauche)
    droite = _tranches(frac, depuis_la_droite=False)
    return espace.join(gauche) + virgule + espace.join(droite)


def _tranches(chiffres: str, *, depuis_la_droite: bool) -> list[str]:
    """Tranches de trois à partir de la virgule. Quatre chiffres restent groupés ou non :
    on ne groupe qu'à partir de cinq, les deux écritures étant admises pour quatre.
    """
    if len(chiffres) < 5:
        return [chiffres]
    if depuis_la_droite:
        groupes: list[str] = []
        reste = chiffres
        while reste:
            groupes.append(reste[-3:])
            reste = reste[:-3]
        return list(reversed(groupes))
    return [chiffres[i : i + 3] for i in range(0, len(chiffres), 3)]


def _questions(markdown: str, ids: list[str]) -> tuple[str, int, list[str]]:
    """Encadre le dernier résultat de chaque question et note l'absence de prose."""
    if not ids:
        return markdown, 0, []
    parties = re.split(
        r"(?m)(?=^#{3,4} (?:Partie[ \t]+.+?[—–-][ \t]+)?Question )",
        markdown,
    )
    cadres = 0
    sans: list[str] = []
    rang = 0
    sortie: list[str] = []
    for partie in parties:
        if not _BLOC_QUESTION.match(partie):
            sortie.append(partie)
            continue
        identifiant = ids[rang] if rang < len(ids) else "?"
        rang += 1
        titre, _, corps = partie.partition("\n")
        nouveau, n = _encadrer(corps)
        cadres += n
        if not _a_une_justification(corps):
            sans.append(identifiant)
        sortie.append(titre + "\n" + nouveau)
    return "".join(sortie), cadres, sans


def _encadrer(corps: str) -> tuple[str, int]:
    """Dernière égalité avant le carré de fin de rédaction, sinon la dernière du bloc."""
    segs = decouper(corps)
    if any(genre == "math" and r"\boxed" in contenu for genre, contenu in segs):
        return corps, 0
    limite = len(segs)
    for i, (genre, contenu) in enumerate(segs):
        if (genre == "math" and r"\square" in contenu) or (genre == "texte" and "□" in contenu):
            limite = i
            break
    index = None
    for i, (genre, contenu) in enumerate(segs[:limite]):
        if genre == "math" and "=" in contenu:
            index = i
    if index is None:
        return corps, 0
    genre, contenu = segs[index]
    segs[index] = (genre, _poser_cadre(contenu))
    return "".join(morceau for _, morceau in segs), 1


def _poser_cadre(segment: str) -> str:
    if segment.startswith("$$") and segment.endswith("$$"):
        return "$$\\boxed{" + segment[2:-2].strip() + "}$$"
    if segment.startswith("$") and segment.endswith("$"):
        return "$\\boxed{" + segment[1:-1].strip() + "}$"
    return segment


def _a_une_justification(corps: str) -> bool:
    lettres = []
    for genre, contenu in decouper(corps):
        if genre == "texte":
            lettres.extend(_LETTRES.findall(contenu))
    return len(lettres) >= _MIN_JUSTIFICATION


def _retirer_premier_h1(markdown: str) -> str:
    lignes = markdown.split("\n")
    i = 0
    while i < len(lignes) and not lignes[i].strip():
        i += 1
    if i < len(lignes) and lignes[i].startswith("# ") and not lignes[i].startswith("##"):
        del lignes[i]
        if i < len(lignes) and lignes[i] == "":
            del lignes[i]
    return "\n".join(lignes)


def _yaml(valeur: str) -> str:
    echappe = valeur.replace("\\", "\\\\").replace('"', '\\"')
    return f'"{echappe}"'


def _destination(source: Path, sortie: Path | None) -> Path:
    if sortie is None:
        return source.with_name(source.stem + ".forme.md")
    if sortie.suffix == ".md":
        return sortie
    return sortie / (source.stem + ".forme.md")


if __name__ == "__main__":
    raise SystemExit(main())
