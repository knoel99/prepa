"""Publie au registre les documents vérifiés de la récupération manuelle, vague 3.

Chaque ligne ``sujet`` / ``trouve`` devient une ``EpreuveExterne`` en lien seulement
(le PDF reste sur le site officiel). Les ``douteux`` et les ``bloque`` n'y entrent pas.
Une URL déjà au registre n'est pas reprise.

Le registre n'a pas de champ « corrigé » : un corrigé officiel vérifié devient sa
propre fiche, matière préfixée « Corrigé », pour ne pas le faire passer pour le sujet.
Un rapport de jury se rattache aux sujets de la même section quand il est le seul ;
sans sujet, il ne devient pas une fiche (une épreuve du registre a toujours un sujet).

Devenirenseignant (lots 26 à 29) et bac STI2D / STD2A (lot 30).

    python3 scripts/generer_registre_vague3.py
"""

from __future__ import annotations

import argparse
import csv
import html
import re
import subprocess
import sys
from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path
from urllib.parse import unquote, urlsplit

from bellecopie.corpus.banques import BANQUES_EXTERNES
from bellecopie.corpus.index import slug

_ANNEE = re.compile(r"^\d{4}$")
_LIEN = re.compile(r"lien « ([^»]+) »")
_SUJET_DE = re.compile(r"(?i)^sujet de (?:l'|la |le |les )?")
_SECTION = re.compile(r"(?i)^section\s+")

_CONCOURS_MAX = 64
_FILIERE_MAX = 128
_MATIERE_MAX = 128
_SLUG_MAX = 160
_MARQUEUR = "generer_registre_vague3.py"
MARQUEUR_PIECE = "pièce complémentaire"

_VOIES = {
    "Concours externe de l'agrégation": "Externe",
    "Concours interne de l'agrégation et Caer - agrégation": "Interne",
    "Concours externe spécial de l'agrégation": "Externe spécial",
    "Concours interne du Capes et CAER - Capes": "Interne",
    "Concours externe du CAPLP et Cafep - CAPLP": "Externe",
    "Concours interne du CAPLP et CAER - CAPLP": "Interne",
    "Troisième concours du CAPLP et troisième CAFEP - CAPLP": "Troisième concours",
    "Troisième concours du Capet": "Troisième concours",
}
_MOIS = {
    "sept": "septembre",
    "mars": "mars",
    "oct": "octobre",
    "nov": "novembre",
    "dec": "décembre",
}

_HOTES = {
    "agregation": "media.devenirenseignant.gouv.fr",
    "capes": "media.devenirenseignant.gouv.fr",
    "caplp": "media.devenirenseignant.gouv.fr",
    "capet": "media.devenirenseignant.gouv.fr",
    "bac_sti": "sti.eduscol.education.fr",
    "concours_general": "sti.eduscol.education.fr",
    "cgm": "eduscol.education.gouv.fr",
    "gendarmerie": "www.gendarmerie.interieur.gouv.fr",
    "police": "www.police-nationale.interieur.gouv.fr",
    "securite_civile": "www.securite-civile.interieur.gouv.fr",
    "enac": "calameo.com",
    "inspection": "travail-emploi.gouv.fr",
    "douanes": "www.economie.gouv.fr",
    "dgccrf": "www.economie.gouv.fr",
    "bts": "sti.eduscol.education.fr",
    "cpe": "www.education.gouv.fr",
    "psyen": "www.education.gouv.fr",
    "direction": "www.education.gouv.fr",
    "saenes": "www.education.gouv.fr",
    "delf": "www.france-education-international.fr",
    "bac_techno": "eduscol.education.gouv.fr",
    "bac_general": "eduscol.education.gouv.fr",
    "ensa": "ensa-bourges.fr",
    "olympiades": "mathematiques.ac-normandie.fr",
}
_INTRO = {
    "agregation": "Sujets d'agrégation vérifiés, session {annee}.",
    "capes": "Sujets du CAPES vérifiés, session {annee}.",
    "caplp": "Sujets du CAPLP vérifiés, session {annee}.",
    "capet": "Sujets du CAPET vérifiés, session {annee}.",
    "bac_sti": "Sujets et corrigés officiels du bac STI vérifiés, session {annee}.",
    "concours_general": "Sujets et corrigés du concours général STI2D vérifiés, session {annee}.",
    "cgm": "Sujets du concours général des métiers vérifiés, session {annee}.",
    "gendarmerie": "Sujets de la gendarmerie vérifiés, session {annee}.",
    "police": "Sujets de la police nationale vérifiés, session {annee}.",
    "securite_civile": "Sujets de la sécurité civile vérifiés, session {annee}.",
    "enac": "Sujets de l'ENAC vérifiés, session {annee}. Le lien ouvre le lecteur Calameo.",
    "inspection": "Sujets de l'inspection du travail vérifiés, session {annee}.",
    "douanes": "Sujets des douanes vérifiés, session {annee}.",
    "dgccrf": "Sujets de la DGCCRF vérifiés, session {annee}.",
    "bts": "Sujets de BTS STI vérifiés, session {annee}.",
    "cpe": "Sujets des concours de CPE vérifiés, session {annee}.",
    "psyen": "Sujets des concours de PsyEN vérifiés, session {annee}.",
    "direction": "Sujets des personnels de direction vérifiés, session {annee}.",
    "saenes": "Sujets de SAENES vérifiés, session {annee}.",
    "delf": "Exemples officiels du DELF vérifiés, session {annee}.",
    "bac_techno": "Sujets du bac technologique vérifiés, session {annee}.",
    "bac_general": "Sujets du bac général vérifiés, session {annee}.",
    "ensa": "Sujet d'admission de l'ENSA Bourges vérifié, session {annee}.",
    "olympiades": "Sujet des Olympiades de mathématiques vérifié, session {annee}.",
}

LOTS_VAGUE_3 = ("26", "27", "28", "29", "30")
LOTS_VAGUE_4 = ("36", "37")
LOTS_VAGUE_5 = ("38", "39", "40", "41", "42")
LOTS_VAGUE_6 = ("43", "44", "45", "46", "47", "48")
LOTS_VAGUE_7 = ("49", "50", "51")
# Le registre réécrit les fichiers marqués : il relit toutes les vagues ensemble.
LOTS_REGISTRE = LOTS_VAGUE_3 + LOTS_VAGUE_4 + LOTS_VAGUE_5 + LOTS_VAGUE_6 + LOTS_VAGUE_7


@dataclass(frozen=True)
class Fiche:
    domaine: str
    concours: str
    filiere: str
    matiere: str
    annee: int
    url: str
    rapport_url: str = ""

    def tient(self) -> bool:
        return (
            len(self.concours) <= _CONCOURS_MAX
            and len(self.filiere) <= _FILIERE_MAX
            and len(self.matiere) <= _MATIERE_MAX
            and len(slug(self.concours, self.filiere, self.matiere, self.annee)) <= _SLUG_MAX
            and "." not in slug(self.concours, self.filiere, self.matiere, self.annee)
        )


def _couper(texte: str, plafond: int) -> str:
    texte = " ".join(texte.split())
    if len(texte) <= plafond:
        return texte
    coupe = texte.rfind(" ", 0, plafond)
    if coupe < plafond // 2:
        coupe = plafond
    return texte[:coupe].rstrip(" —-,/")


def _sans_point(texte: str) -> str:
    """Retire les extensions et les points : un slug Django n'accepte pas « . »."""
    texte = re.sub(r"(?i)\.(pdf|mp3|zip|docx?|xlsx?)\b", "", texte)
    return " ".join(texte.replace(".", " ").split())


def _dequoter_champ(champ: str) -> str:
    """Retire les guillemets qui enveloppe un champ et replie les ``""``."""
    if len(champ) < 2 or champ[0] != '"' or champ[-1] != '"':
        return champ
    return champ[1:-1].replace('""', '"')


def _nettoyer(texte: str) -> str:
    texte = texte.replace('\\"', " ").replace("\\", " ").replace('"', " ")
    return " ".join(texte.split()).strip(" —-")


def _annee_mois(session: str) -> tuple[int, str]:
    annee, _, reste = session.partition("-")
    if not _ANNEE.fullmatch(annee):
        raise ValueError(f"session non annuelle : {session!r}")
    return int(annee), _MOIS.get(reste, reste)


def _domaine(ligne: dict[str, str]) -> str:
    concours = ligne["concours"]
    if concours == "Agrégation":
        return "agregation"
    if concours == "CAPES":
        return "capes"
    if concours == "CAPLP":
        return "caplp"
    if concours == "CAPET":
        return "capet"
    if concours == "Bac technologique" and ligne["voie_filiere"] in {"STI2D", "STD2A"}:
        return "bac_sti"
    if concours == "Bac technologique":
        return "bac_techno"
    if concours == "Bac général":
        return "bac_general"
    if concours == "CPE":
        return "cpe"
    if concours == "PsyEN":
        return "psyen"
    if concours.startswith("Personnels de direction"):
        return "direction"
    if concours.startswith("Secrétaire administratif"):
        return "saenes"
    if concours.startswith("DELF"):
        return "delf"
    if "ensa-bourges.fr" in (ligne.get("url") or ""):
        return "ensa"
    if concours.startswith("Olympiades nationales de mathématiques"):
        return "olympiades"
    if concours.startswith("Concours général des lycées"):
        return "concours_general"
    if concours == "Concours général des métiers":
        return "cgm"
    if concours.startswith("Gendarmerie"):
        return "gendarmerie"
    if concours.startswith("Police"):
        return "police"
    if concours.startswith("Sapeurs-pompiers"):
        return "securite_civile"
    if concours.startswith("ENAC"):
        return "enac"
    if concours.startswith("Ministere du Travail"):
        return "inspection"
    if concours.startswith("DGDDI"):
        return "douanes"
    if concours.startswith("DGCCRF"):
        return "dgccrf"
    if concours == "BTS":
        return "bts"
    raise ValueError(f"domaine inconnu : {concours!r} / {ligne['voie_filiere']!r}")


def _parties(epreuve: str) -> tuple[str, str]:
    """(section sans le mot « Section », intitulé du document)."""
    morceaux = [morceau.strip() for morceau in epreuve.split(" / ") if morceau.strip()]
    if len(morceaux) >= 2:
        section, dernier = " / ".join(morceaux[:-1]), morceaux[-1]
    else:
        section, dernier = "", morceaux[0] if morceaux else epreuve
    section = _SECTION.sub("", _nettoyer(section))
    dernier = _SUJET_DE.sub("", _nettoyer(dernier)).strip()
    return section, dernier or "épreuve"


def _est_piece(ligne: dict[str, str]) -> bool:
    return MARQUEUR_PIECE in (ligne.get("remarque") or "")


def _libelle_lien(ligne: dict[str, str]) -> str:
    trouve = _LIEN.search(ligne.get("remarque") or "")
    return " ".join(trouve.group(1).split()) if trouve else ""


def _lisible(texte: str) -> str:
    texte = " ".join(texte.split())
    texte = re.sub(r"(?i)\s*\(pdf\)\s*$", "", texte)
    texte = re.sub(r"(?i)\.pdf$", "", texte).strip()
    if not texte:
        return ""
    if " " not in texte:
        texte = re.sub(r"^\d+-", "", texte)
        texte = texte.replace("-", " ").replace("_", " ")
    return " ".join(texte.split())


def _nom_fichier(url: str) -> str:
    return unquote(Path(urlsplit(url).path).name)


def est_corrige_officiel(ligne: dict[str, str]) -> bool:
    """Vrai seulement si la colonne ``type`` du rendu dit ``corrige_officiel``.

    Un PDF dont le nom contient « corrige » mais qui reste ``sujet`` (12012 et
    11330, Nouvelle-Calédonie et Polynésie 2019) n'est pas reclassé.
    """
    return ligne.get("type") == "corrige_officiel"


def _jeton(url: str) -> str:
    nom = re.sub(r"(?i)\.(pdf|mp3|zip)$", "", _nom_fichier(url))
    nom = re.sub(r"_\d{6,}.*$", "", nom)
    mots = nom.replace("_", " ").replace("-", " ").split()
    return " ".join(mots[-3:]) or "fichier"


def _avec_mois(texte: str, mois: str) -> str:
    if mois and mois.lower() not in texte.lower():
        return f"{texte} ({mois})"
    return texte


def _queue_section(section: str) -> str:
    """Fin d'option qui sépare deux PDF, sans avaler un « et » orphelin."""
    if not section:
        return ""
    dernier = section.split(" / ")[-1]
    mots = dernier.split()
    if len(mots) <= 6:
        return dernier
    queue = mots[-4:]
    while queue and queue[0].lower() in {"et", "de", "du", "des", "la", "le", "les", "d", "l"}:
        queue = queue[1:]
    return " ".join(queue) or dernier


def _label_enseignement(ligne: dict[str, str]) -> tuple[str, str, str, int]:
    """(filière, corps, suffixe protégé, année)."""
    voie = _VOIES.get(ligne["voie_filiere"])
    if voie is None:
        raise ValueError(f"voie inconnue : {ligne['voie_filiere']!r}")
    section, intitule = _parties(ligne["epreuve"])
    annee, mois = _annee_mois(ligne["session"])
    return voie, _avec_mois(intitule, mois), _queue_section(section), annee


def _label_sti(ligne: dict[str, str]) -> tuple[str, str, str, int]:
    titre = _lisible(_libelle_lien(ligne)) or _lisible(_nom_fichier(ligne["url"]))
    titre = re.sub(r"(?i)^sujet\s+", "", titre).strip() or "enseignement de spécialité"
    annee, mois = _annee_mois(ligne["session"])
    return ligne["voie_filiere"], _avec_mois(titre, mois), "", annee


def _titre_lien(ligne: dict[str, str]) -> str:
    """Intitulé du lien, sans l'invite « Télécharger » ni la mention de poids."""
    texte = _libelle_lien(ligne)
    if not texte:
        guillemet = re.search(r"« ([^»]+) »", ligne.get("remarque") or "")
        texte = " ".join(guillemet.group(1).split()) if guillemet else ""
    texte = texte or _lisible(_nom_fichier(ligne.get("url") or ""))
    texte = texte.replace("_", " ")
    texte = re.sub(r"(?i)^(?:t[ée]l[ée]charger\s+)+", "", texte)
    texte = re.sub(r"(?i)^le sujet d[eu]\s+", "", texte)
    texte = re.sub(r"(?i)^sujet[\s_-]+", "", texte)
    texte = re.sub(r"(?i)\s*\(pdf[^)]*\)", "", texte)
    texte = re.sub(r"(?i)\s+pdf$", "", texte)
    texte = re.sub(r"(?i)^[ée]crit\s+\d{4}\s*\|\s*", "", texte)
    texte = " ".join(texte.split()).strip(" -")
    # Le test du registre ne connaît que les libellés exacts, avant la parenthèse.
    if re.search(r"(?i)culture g[ée]n[ée]rale", texte):
        reste = re.sub(r"(?i)^.*?culture g[ée]n[ée]rale", "", texte).strip(" -–,")
        texte = f"Culture générale ({reste})" if reste else "Culture générale"
    elif re.search(r"(?i)note de synth[èe]se", texte):
        reste = re.sub(r"(?i)^.*?note de synth[èe]se", "", texte).strip(" -–,")
        texte = f"Note de synthèse ({reste})" if reste else "Note de synthèse"
    return texte or "épreuve"


def _concours_filiere(ligne: dict[str, str]) -> tuple[str, str] | None:
    """Libellés courts des pages intérieures. None : le libellé du rendu tient déjà."""
    domaine = _domaine(ligne)
    concours = ligne["concours"]
    if domaine == "cgm":
        return "Concours général des métiers", "Bac pro"
    if domaine == "gendarmerie":
        filiere = "Sous-officier" if "sous-officier" in concours else "Officier"
        return "Gendarmerie", filiere
    if domaine == "police":
        if "commissaire" in concours:
            filiere = "Commissaire"
        elif "gardien" in concours:
            filiere = "Gardien de la paix"
        else:
            filiere = "Officier"
        return "Police", filiere
    if domaine == "securite_civile":
        return "Sécurité civile", "Officier"
    if domaine == "enac":
        return concours, ligne["voie_filiere"]
    if domaine == "inspection":
        return "Inspection du travail", "Inspecteur"
    if domaine == "douanes":
        if "surveillance" in concours:
            filiere = "Contrôleur — surveillance"
        elif "operations commerciales" in concours:
            filiere = "Contrôleur — opérations commerciales"
        else:
            filiere = "Inspecteur"
        return "Douanes", filiere
    if domaine == "dgccrf":
        return "DGCCRF", "Inspecteur"
    if domaine == "ensa":
        return "ENSA Bourges", "1re année"
    if domaine == "olympiades":
        return "Olympiades de mathématiques", "Première"
    if domaine == "saenes":
        return "SAENES", "Externe"
    if domaine == "bac_techno":
        return "Bac technologique", ligne["voie_filiere"]
    if domaine == "bac_general":
        return "Bac général", "Terminale"
    if domaine == "delf":
        niveau = re.search(r"(?i)\b([abc][12])\b", ligne.get("url") or "")
        return "DELF", niveau.group(1).upper() if niveau else "DELF"
    if domaine in {"cpe", "psyen", "direction"}:
        noms = {"cpe": "CPE", "psyen": "PsyEN", "direction": "Personnels de direction"}
        return noms[domaine], _voie_recrutement(ligne)
    return None


def _voie_recrutement(ligne: dict[str, str]) -> str:
    blob = f"{ligne.get('url') or ''} {ligne.get('epreuve') or ''}".lower()
    if "troisi" in blob:
        return "Troisième concours"
    if "interne" in blob:
        return "Interne"
    if "externe" in blob:
        return "Externe"
    return "Concours"


def _annee_epreuve(ligne: dict[str, str]) -> int:
    """Année lue sur le fichier, pas la plage « 2015-2026 » de la ligne d'origine.

    À défaut, l'année unique de la session, ou la fin d'une plage.
    """
    nom = unquote(urlsplit(ligne.get("url") or "").path)
    trouvees = re.findall(r"20(?:1[5-9]|2[0-6])", nom)
    if trouvees:
        return int(trouvees[-1])
    preuve = re.sub(r"(?<=\d)\s+(?=\d)", "", ligne.get("preuve") or "")
    trouvees = re.findall(r"20(?:1[5-9]|2[0-6])", preuve)
    if trouvees:
        return int(trouvees[-1])
    session = ligne.get("session") or ""
    if re.fullmatch(r"20\d\d", session):
        return int(session)
    if re.fullmatch(r"20\d\d-20\d\d", session):
        return int(session[-4:])
    raise ValueError(f"année illisible : {ligne.get('url')}")


def _titre_page(ligne: dict[str, str]) -> str:
    """Intitulé lisible : le nom du fichier, ou le numéro du PDF s'il n'a que ça."""
    if _domaine(ligne) == "bac_general":
        trouve = re.search(
            r": sujet(?: \+ annexes vidéo)? (.+?) \(libellé", ligne.get("remarque") or ""
        )
        if trouve:
            return " ".join(trouve.group(1).split())
    if _domaine(ligne) == "bac_techno":
        return "Culture et sciences chorégraphiques"
    if _domaine(ligne) == "ensa":
        return "Questionnaire d'admission"
    if _domaine(ligne) == "olympiades":
        return "Exercices nationaux"
    nom = html.unescape(html.unescape(_lisible(_nom_fichier(ligne.get("url") or ""))))
    if re.fullmatch(r"\d+", nom.replace(" ", "")):
        return f"Sujet {nom}"
    return nom or "épreuve"


def _fiche_bts(ligne: dict[str, str]) -> str:
    """Slug de la fiche sti.eduscol citée dans la remarque."""
    trouve = re.search(r"concours_examens/([^\s)]+)", ligne.get("remarque") or "")
    if not trouve:
        raise ValueError(f"fiche BTS absente : {ligne.get('url')}")
    return trouve.group(1).rstrip(".,")


def _label_bts(ligne: dict[str, str]) -> tuple[str, str, str, int]:
    """L'année est celle de la fiche, pas la plage 2015-2026 de la ligne d'origine."""
    fiche = _fiche_bts(ligne)
    annees = re.findall(r"20\d\d", fiche)
    if not annees:
        raise ValueError(f"année BTS absente : {fiche}")
    texte = fiche.replace("-", " ")
    texte = re.sub(r"\b20\d\d\b", " ", texte)
    for mot in ("toutes academies", "metropole", "session", "epreuve", "sous epreuve"):
        texte = texte.replace(mot, " ")
    brut = fiche.lower()
    if "nucleaire" in brut:
        filiere = "Environnement nucléaire"
    elif "cim" in brut:
        filiere = "CIM"
    elif "crsa" in brut:
        filiere = "CRSA"
    elif any(mot in brut for mot in ("mav", "audiovisuel", "litteraire")):
        filiere = "Audiovisuel"
    else:
        filiere = "STI"
    return filiere, " ".join(texte.split()) or "épreuve", "", int(annees[-1])


def _label(ligne: dict[str, str]) -> tuple[str, str, str, int]:
    # Le lien du concours général est générique (« Le sujet complet… ») : l'épreuve
    # du rendu est le libellé. 14188-…mame2 reste un sujet, la colonne type le dit.
    domaine = _domaine(ligne)
    if domaine == "concours_general":
        annee, mois = _annee_mois(ligne["session"])
        return ligne["voie_filiere"], _avec_mois(ligne["epreuve"], mois), "", annee
    if domaine == "enac":
        annee, mois = _annee_mois(ligne["session"])
        return ligne["voie_filiere"], _avec_mois(ligne["epreuve"], mois), "", annee
    if domaine == "inspection":
        annee, mois = _annee_mois(ligne["session"])
        texte = _titre_lien(ligne)
        if "|" in texte:
            texte = texte.split("|")[-1].strip()
        texte = re.sub(r"\s*\[.*$", "", texte).strip()
        return "Inspecteur", _avec_mois(texte, mois), "", annee
    if domaine == "bts":
        return _label_bts(ligne)
    if domaine in {
        "cpe",
        "psyen",
        "direction",
        "saenes",
        "delf",
        "bac_techno",
        "bac_general",
        "ensa",
        "olympiades",
    }:
        _concours, filiere = _concours_filiere(ligne) or (ligne["concours"], "")
        return filiere, _titre_page(ligne), "", _annee_epreuve(ligne)
    court = _concours_filiere(ligne)
    if court is not None:
        annee, mois = _annee_mois(ligne["session"])
        corps = _titre_lien(ligne)
        if (ligne.get("url") or "").lower().split("?", 1)[0].endswith(".zip"):
            corps = f"{corps} (archive)"
        return court[1], _avec_mois(corps, mois), "", annee
    if _domaine(ligne) == "bac_sti":
        return _label_sti(ligne)
    return _label_enseignement(ligne)


def _concours_pub(ligne: dict[str, str]) -> str:
    court = _concours_filiere(ligne)
    return court[0] if court is not None else ligne["concours"]


def _cle_section(ligne: dict[str, str]) -> tuple[str, str, str, str]:
    section, _dernier = _parties(ligne["epreuve"])
    return (ligne["concours"], ligne["voie_filiere"], ligne["session"], section)


def _dans_slug(
    concours: str, filiere: str, annee: int, corps: str, suffixe: str = "", prefixe: str = ""
) -> str:
    """Libellé dont le slug tient, sans rogner le préfixe ni le suffixe distinctifs."""
    corps = _sans_point(corps)
    suffixe = _sans_point(suffixe)
    prefixe = _sans_point(prefixe)
    garde_fin = f" — {suffixe}" if suffixe else ""
    garde_debut = f"{prefixe} — " if prefixe else ""
    while True:
        candidat = _couper(f"{garde_debut}{corps}{garde_fin}".strip(" —"), 120)
        slug_ok = len(slug(concours, filiere, candidat, annee)) <= _SLUG_MAX
        debut_ok = not prefixe or candidat.startswith(prefixe)
        fin_ok = not suffixe or candidat.endswith(suffixe)
        if slug_ok and debut_ok and fin_ok:
            return candidat
        if len(corps) <= 8:
            return _couper(f"{prefixe} {suffixe}".strip() or corps, 100)
        corps = _couper(corps, len(corps) - 8)


def fiches_depuis(
    lignes: list[dict[str, str]], urls_deja: set[str], slugs_deja: set[str]
) -> list[Fiche]:
    """Sujets et corrigés officiels vérifiés, rapports rattachés quand c'est univoque."""
    vues: set[str] = set()
    vues_lien: set[tuple[str, str]] = set()
    sujets: list[dict[str, str]] = []
    corriges: list[tuple[dict[str, str], dict[str, str] | None]] = []
    rapports: list[dict[str, str]] = []
    dernier: dict[str, str] | None = None
    for ligne in lignes:
        if not _est_piece(ligne):
            dernier = ligne
        if ligne.get("statut") != "trouve":
            continue
        url = (ligne.get("url") or "").strip()
        lien = _libelle_lien(ligne)
        # Cuisine et CSR : deux lignes, deux fiches, une seule URL officielle.
        partage = ligne.get("concours") == "Concours général des métiers"
        deja = url in urls_deja or url in vues
        if not url.startswith("https://") or (
            deja and not (partage and (url, lien) not in vues_lien)
        ):
            continue
        if est_corrige_officiel(ligne) or ligne.get("type") == "sujet":
            # Un même PDF de rapport couvre plusieurs options : on ne le marque pas vu.
            vues.add(url)
            vues_lien.add((url, lien))
        if est_corrige_officiel(ligne):
            corriges.append((ligne, dernier if _est_piece(ligne) else None))
            continue
        if ligne.get("type") == "sujet":
            sujets.append(ligne)
        elif ligne.get("type") == "rapport_jury":
            _, intitule = _parties(ligne["epreuve"])
            if intitule.lower().startswith("rapport"):
                rapports.append(ligne)

    prepares: list[list] = []
    for ligne in sujets:
        filiere, corps, suffixe, annee = _label(ligne)
        prepares.append([ligne, filiere, corps, suffixe, annee])

    # Un jeton de fichier sépare les libellés encore identiques après raccourci.
    groupes: dict[tuple, list[int]] = defaultdict(list)
    provisoires = []
    for index, (ligne, filiere, corps, suffixe, annee) in enumerate(prepares):
        concours = _concours_pub(ligne)
        matiere = _dans_slug(concours, filiere, annee, corps, suffixe)
        provisoires.append(matiere)
        groupes[(concours, filiere, matiere, annee)].append(index)
    for indexes in groupes.values():
        if len(indexes) < 2:
            continue
        for index in indexes:
            ligne, filiere, corps, suffixe, annee = prepares[index]
            extra = _jeton(ligne["url"])
            suffixe = f"{suffixe} {extra}".strip()
            prepares[index][3] = suffixe
            provisoires[index] = _dans_slug(_concours_pub(ligne), filiere, annee, corps, suffixe)

    occupes = set(slugs_deja)
    brouillons: list[dict] = []
    for (ligne, filiere, _corps, _suffixe, annee), matiere in zip(
        prepares, provisoires, strict=True
    ):
        concours = _concours_pub(ligne)
        numero = 2
        while slug(concours, filiere, matiere, annee) in occupes:
            matiere = _dans_slug(concours, filiere, annee, _corps, f"{_suffixe} {numero}".strip())
            numero += 1
            if numero > 30:
                raise ValueError(f"slug saturé : {ligne['url']}")
        fiche_cle = _cle_section(ligne)
        occupes.add(slug(concours, filiere, matiere, annee))
        brouillons.append(
            {
                "ligne": ligne,
                "cle": fiche_cle,
                "domaine": _domaine(ligne),
                "concours": concours,
                "filiere": filiere,
                "matiere": matiere,
                "annee": annee,
                "url": ligne["url"].strip(),
                "rapport": "",
            }
        )

    rapports_par_cle: dict[tuple, list[str]] = defaultdict(list)
    for rapport in rapports:
        url = (rapport.get("url") or "").strip()
        if url.startswith("https://"):
            rapports_par_cle[_cle_section(rapport)].append(url)
    for brouillon in brouillons:
        urls = rapports_par_cle.get(brouillon["cle"], [])
        if len(urls) == 1 and urls[0] != brouillon["url"]:
            brouillon["rapport"] = urls[0]

    # Libellé du sujet publié, pour nommer le corrigé qui le suit.
    matiere_par_url = {brouillon["url"]: brouillon["matiere"] for brouillon in brouillons}
    for ligne, parent in corriges:
        filiere, corps, suffixe, annee = _label(ligne)
        if parent is not None and parent.get("url", "").strip() in matiere_par_url:
            corps = matiere_par_url[parent["url"].strip()]
            suffixe = ""
        corps = re.sub(r"(?i)^corrig(?:é|e)?s?\s*[—:-]?\s*", "", corps).strip() or "officiel"
        concours = _concours_pub(ligne)
        matiere = _dans_slug(concours, filiere, annee, corps, suffixe, prefixe="Corrigé")
        numero = 2
        while slug(concours, filiere, matiere, annee) in occupes:
            matiere = _dans_slug(
                concours, filiere, annee, corps, f"{suffixe} {numero}".strip(), prefixe="Corrigé"
            )
            numero += 1
            if numero > 30:
                raise ValueError(f"slug saturé : {ligne['url']}")
        occupes.add(slug(concours, filiere, matiere, annee))
        brouillons.append(
            {
                "ligne": ligne,
                "cle": _cle_section(ligne),
                "domaine": _domaine(ligne),
                "concours": concours,
                "filiere": filiere,
                "matiere": matiere,
                "annee": annee,
                "url": ligne["url"].strip(),
                "rapport": "",
            }
        )

    sortie = [
        Fiche(
            brouillon["domaine"],
            brouillon["concours"],
            brouillon["filiere"],
            brouillon["matiere"],
            brouillon["annee"],
            brouillon["url"],
            brouillon["rapport"],
        )
        for brouillon in brouillons
    ]
    for fiche in sortie:
        if not fiche.tient():
            raise ValueError(f"fiche hors catalogue : {fiche}")
    return sortie


def _morceaux(texte: str, largeur: int = 78) -> list[str]:
    if len(texte) <= largeur:
        return [texte]
    coupe = max(texte.rfind("/", 0, largeur + 1), texte.rfind(" ", 0, largeur + 1))
    if coupe < 8:
        coupe = largeur
    else:
        coupe += 1
    return [texte[:coupe], *_morceaux(texte[coupe:], largeur)]


def _lignes_chaine(texte: str) -> str:
    morceaux = _morceaux(texte)
    return "\n".join(
        f"        {morceau!r}{',' if i == len(morceaux) - 1 else ''}"
        for i, morceau in enumerate(morceaux)
    )


def rendre_module(domaine: str, annee: int, fiches: list[Fiche]) -> str:
    hote = _HOTES[domaine]
    blocs = []
    for fiche in sorted(fiches, key=lambda f: (f.concours, f.filiere, f.matiere, f.url)):
        lignes = [
            "    EpreuveExterne(",
            _lignes_chaine(fiche.concours),
            _lignes_chaine(fiche.filiere),
            _lignes_chaine(fiche.matiere),
            f"        {fiche.annee},",
            _lignes_chaine(fiche.url),
        ]
        if fiche.rapport_url:
            lignes.append(_lignes_chaine(fiche.rapport_url))
        lignes.append("        lien_seulement=True,")
        lignes.append("    ),")
        blocs.append("\n".join(lignes))
    corps = "\n".join(blocs)
    intro = _INTRO[domaine].format(annee=annee)
    return (
        f'"""{intro}\n'
        "\n"
        f"Lien seulement : le fichier reste sur {hote}. Produit par\n"
        f"``scripts/{_MARQUEUR}``.\n"
        '"""\n'
        "\n"
        "from ..banques import EpreuveExterne\n"
        "\n"
        "EPREUVES = [\n"
        f"{corps}\n"
        "]\n"
    )


def ecrire_modules(fiches: list[Fiche], dossier: Path) -> list[Path]:
    par_fichier: dict[tuple[str, int], list[Fiche]] = defaultdict(list)
    for fiche in fiches:
        par_fichier[(fiche.domaine, fiche.annee)].append(fiche)
    ecrits = []
    for domaine, annee in sorted(par_fichier):
        chemin = dossier / f"{domaine}_{annee}.py"
        chemin.write_text(
            rendre_module(domaine, annee, par_fichier[(domaine, annee)]), encoding="utf-8"
        )
        ecrits.append(chemin)
    attendus = {chemin.name for chemin in ecrits}
    for chemin in dossier.glob("*.py"):
        if chemin.name.startswith("_") or chemin.name in attendus:
            continue
        if _MARQUEUR in chemin.read_text(encoding="utf-8")[:800]:
            chemin.unlink()
    return ecrits


def lire_rendus(dossier: Path, numeros: tuple[str, ...] = LOTS_VAGUE_3) -> list[dict[str, str]]:
    lignes: list[dict[str, str]] = []
    for numero in numeros:
        chemin = dossier / f"lot-{numero}.rendu.tsv"
        with chemin.open(encoding="utf-8", newline="") as fichier:
            lecteur = csv.DictReader(fichier, delimiter="\t", quoting=csv.QUOTE_NONE)
            for ligne in lecteur:
                lignes.append(
                    {colonne: _dequoter_champ(valeur) for colonne, valeur in ligne.items()}
                )
    return lignes


def identites_occupees(dossier: Path) -> tuple[set[str], set[str]]:
    """URL et slugs du registre, hors fichiers que cette commande réécrit."""
    urls = {e.sujet_url for e in BANQUES_EXTERNES if e.sujet_url}
    urls.update(e.rapport_url for e in BANQUES_EXTERNES if e.rapport_url)
    slugs = {slug(e.concours, e.filiere, e.matiere, e.annee) for e in BANQUES_EXTERNES}
    for chemin in dossier.glob("*.py"):
        if _MARQUEUR not in chemin.read_text(encoding="utf-8")[:800]:
            continue
        nom = f"bellecopie.corpus.banques_donnees.{chemin.stem}"
        import importlib

        for epreuve in importlib.import_module(nom).EPREUVES:
            if epreuve.sujet_url:
                urls.discard(epreuve.sujet_url)
            if epreuve.rapport_url:
                urls.discard(epreuve.rapport_url)
            slugs.discard(slug(epreuve.concours, epreuve.filiere, epreuve.matiere, epreuve.annee))
    return urls, slugs


def main(argv: list[str] | None = None) -> int:
    analyseur = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    analyseur.add_argument(
        "--rendus",
        type=Path,
        default=Path("docs/couverture-nationale/collecte-masse/recup-manuelle"),
    )
    analyseur.add_argument(
        "--dossier",
        type=Path,
        default=Path("src/bellecopie/corpus/banques_donnees"),
    )
    args = analyseur.parse_args(argv)
    urls, slugs = identites_occupees(args.dossier)
    fiches = fiches_depuis(lire_rendus(args.rendus, LOTS_REGISTRE), urls, slugs)
    ecrits = ecrire_modules(fiches, args.dossier)
    if ecrits:
        subprocess.run([sys.executable, "-m", "ruff", "format", *map(str, ecrits)], check=False)
    par_domaine: dict[str, int] = defaultdict(int)
    corriges = 0
    for fiche in fiches:
        par_domaine[fiche.domaine] += 1
        if fiche.matiere.startswith("Corrigé — "):
            corriges += 1
    detail = ", ".join(f"{domaine} {nombre}" for domaine, nombre in sorted(par_domaine.items()))
    print(f"{len(fiches)} fiches dont {corriges} corrigés ({detail}), {len(ecrits)} fichiers")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
