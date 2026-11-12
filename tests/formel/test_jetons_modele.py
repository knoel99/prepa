"""Modèle des liens à usage unique, vérifié sur tous les entrelacements.

Code couvert : apps/api/comptes/jeton_mdp.py (emettre_jeton, appliquer) et
apps/api/comptes/jeton_email.py (emettre_jeton, consommer_jeton). Exploration
exhaustive en Python pur, sans dépendance, lancée par pytest. Mode d'emploi et
correspondance pas ↔ code : .claude/skills/verify-formel-jetons/SKILL.md.

Bornes : deux demandes de lien pour le même compte, deux clics concurrents.
Chaque pas ci-dessous est une instruction SQL indivisible du code :

- Prendre    : début de transaction.atomic() + select_for_update() du compte ;
- Invalider  : UPDATE … SET utilise_le WHERE user AND utilise_le IS NULL
               (READ COMMITTED : seules les lignes validées sont vues) ;
- Creer      : INSERT du jeton, invisible aux autres jusqu'au COMMIT ;
- Valider    : COMMIT (le jeton devient ouvert, le verrou est rendu) ;
- Lire       : _ouvrir() lit la ligne, utilise_le IS NULL ;
- Ecrire     : UPDATE … WHERE pk AND utilise_le IS NULL, succès si une ligne est prise.

Propriétés :
- AuPlusUnOuvert : « un nouveau lien invalide les précédents encore ouverts »
  (comptes/models.py). Sans verrou, deux demandes simultanées laissent deux liens.
- UsageUnique : un lien ne pose le mot de passe / ne confirme l'adresse qu'une fois.
"""

from __future__ import annotations

from collections import deque
from dataclasses import dataclass

DEMANDES = ("d1", "d2")
CLICS = ("c1", "c2")


@dataclass(frozen=True)
class Etat:
    pc_demande: tuple[str, ...]  # debut | invalider | creer | valider | fin
    jeton: tuple[str, ...]  # absent | insere | ouvert | utilise
    verrou: str | None
    pc_clic: tuple[str, ...]  # pret | lu | fini
    cible: tuple[int, ...]
    succes: tuple[int, ...]


def _remplacer(t: tuple, i: int, v) -> tuple:
    return t[:i] + (v,) + t[i + 1 :]


def _suivants(e: Etat, verrou: bool, cas: bool):
    for i, nom in enumerate(DEMANDES):
        pc = e.pc_demande[i]
        if pc == "debut" and (not verrou or e.verrou is None):
            yield (
                f"{nom} : début de transaction" + (" + verrou du compte" if verrou else ""),
                Etat(
                    _remplacer(e.pc_demande, i, "invalider"),
                    e.jeton,
                    nom if verrou else e.verrou,
                    e.pc_clic,
                    e.cible,
                    e.succes,
                ),
            )
        elif pc == "invalider":
            jetons = tuple("utilise" if j == "ouvert" else j for j in e.jeton)
            yield (
                f"{nom} : UPDATE des liens ouverts",
                Etat(
                    _remplacer(e.pc_demande, i, "creer"),
                    jetons,
                    e.verrou,
                    e.pc_clic,
                    e.cible,
                    e.succes,
                ),
            )
        elif pc == "creer":
            yield (
                f"{nom} : INSERT du nouveau lien",
                Etat(
                    _remplacer(e.pc_demande, i, "valider"),
                    _remplacer(e.jeton, i, "insere"),
                    e.verrou,
                    e.pc_clic,
                    e.cible,
                    e.succes,
                ),
            )
        elif pc == "valider":
            yield (
                f"{nom} : COMMIT",
                Etat(
                    _remplacer(e.pc_demande, i, "fin"),
                    _remplacer(e.jeton, i, "ouvert"),
                    None if verrou else e.verrou,
                    e.pc_clic,
                    e.cible,
                    e.succes,
                ),
            )
    for k, nom in enumerate(CLICS):
        if e.pc_clic[k] == "pret":
            for i, j in enumerate(e.jeton):
                if j == "ouvert":
                    yield (
                        f"{nom} : _ouvrir() lit le lien de {DEMANDES[i]}",
                        Etat(
                            e.pc_demande,
                            e.jeton,
                            e.verrou,
                            _remplacer(e.pc_clic, k, "lu"),
                            _remplacer(e.cible, k, i),
                            e.succes,
                        ),
                    )
        elif e.pc_clic[k] == "lu":
            i = e.cible[k]
            fini = _remplacer(e.pc_clic, k, "fini")
            if not cas or e.jeton[i] == "ouvert":
                yield (
                    f"{nom} : UPDATE, lien de {DEMANDES[i]} consommé",
                    Etat(
                        e.pc_demande,
                        _remplacer(e.jeton, i, "utilise"),
                        e.verrou,
                        fini,
                        e.cible,
                        _remplacer(e.succes, i, e.succes[i] + 1),
                    ),
                )
            else:
                yield (
                    f"{nom} : UPDATE, aucune ligne prise (JetonInvalide)",
                    Etat(e.pc_demande, e.jeton, e.verrou, fini, e.cible, e.succes),
                )


def _invariants(e: Etat) -> list[str]:
    violes = []
    if e.jeton.count("ouvert") > 1:
        violes.append("AuPlusUnOuvert")
    if any(s > 1 for s in e.succes):
        violes.append("UsageUnique")
    return violes


def explorer(verrou: bool, cas: bool) -> tuple[int, dict[str, list[str]]]:
    """Parcours en largeur : nombre d'états, et plus court contre-exemple par invariant."""
    init = Etat(
        ("debut",) * len(DEMANDES),
        ("absent",) * len(DEMANDES),
        None,
        ("pret",) * len(CLICS),
        (0,) * len(CLICS),
        (0,) * len(DEMANDES),
    )
    chemin: dict[Etat, list[str]] = {init: []}
    file = deque([init])
    contre_exemples: dict[str, list[str]] = {}
    while file:
        e = file.popleft()
        for viole in _invariants(e):
            contre_exemples.setdefault(viole, chemin[e])
        for pas, suivant in _suivants(e, verrou, cas):
            if suivant not in chemin:
                chemin[suivant] = chemin[e] + [pas]
                file.append(suivant)
    return len(chemin), contre_exemples


def test_le_code_tient_les_deux_promesses():
    """Code actuel : verrou du compte à l'émission, UPDATE conditionnel au clic."""
    nb_etats, contre_exemples = explorer(verrou=True, cas=True)
    assert contre_exemples == {}
    assert nb_etats > 100  # le modèle explore bien des entrelacements


def test_sans_verrou_deux_liens_restent_ouverts():
    """Avant le select_for_update : deux demandes simultanées gardent deux liens valides."""
    _, contre_exemples = explorer(verrou=False, cas=True)
    assert "UsageUnique" not in contre_exemples
    # Le scénario tient en une phrase : les deux UPDATE passent avant le premier COMMIT.
    pas = contre_exemples["AuPlusUnOuvert"]
    assert pas.index("d2 : UPDATE des liens ouverts") < pas.index("d1 : COMMIT")


def test_sans_condition_un_lien_sert_deux_fois():
    """L'invariant UsageUnique sait échouer : sans `utilise_le IS NULL` dans l'UPDATE."""
    _, contre_exemples = explorer(verrou=True, cas=False)
    pas = contre_exemples["UsageUnique"]
    assert sum("consommé" in p for p in pas) == 2
