# H2 lot S — scolaire (bac, brevet, CAP/BEP), sessions 1999 à 1980 : rapport de collecte

Session du 2026-11-22, branche `donnees/collecte-historique-h2-lot-S`. Sortie : `lot-H2-S.tsv`
(810 lignes, 20 colonnes vérifiées). **Lot très partiel** : seule la mathématique est couverte,
et uniquement par une source tierce (APMEP).

## Hôtes

| Hôte | Constat |
|---|---|
| `www.education.gouv.fr`, `eduscol.education.gouv.fr` | HTTP 403 (défi anti-robot) : trois lignes `bloque` par groupe d'épreuves |
| `web.archive.org`, `gallica.bnf.fr` | non joignables (cf. `sources-non-joignables.md`), non tentés |
| `www.apmep.fr` | joignable, robots.txt respecté, ≥ 1,2 s entre requêtes : pages `Brevet-AAAA` (1980–1999) et `Annee-AAAA` (bac) |
| `archive.org` (hors Wayback) | joignable, mais ne contient pour la période que des recueils commerciaux (Vuibert, Nathan) : jamais une source, aucune ligne |
| `www.udppc.asso.fr`, `www.sujetdebac.fr` | joignables, rien pour 1980–1999 trouvé |

## Décisions

- Les sujets APMEP (fichiers `_DV`, ressaisis en LaTeX) sont `douteux`, remarque « ressaisie APMEP » ;
  les PDF ont été ouverts et lus par le script (sha256, page de garde). Ce ne sont pas des sujets
  officiels au sens du prompt.
- Les corrigés APMEP sont `corrige_tiers`, lien seulement.
- Les recueils annuels APMEP (« l'année 19xx ») ne sont pas des sujets : ignorés.
- Brevet : BEPC avant 1987, nommé sous l'intitulé de l'époque. Bac : série non lue dans l'en-tête
  → déduite du nom de fichier, signalé dans la colonne `voie_filiere`.
- Aucun `deja_sur_site` recoupé avec le dépôt public (`non` partout).

## Comptes (type / statut)

sujet douteux 794 · corrigé tiers trouvé 8 · corrigé tiers douteux 2 · sujet bloqué 3 ·
sujet absent 2 · non_applicable 1.

## À faire

1. Récupérer à la main les sujets officiels (education.gouv.fr, Éduscol) : bac toutes épreuves, brevet hors maths, CAP/BEP.
2. Sessions bac maths sans page APMEP : 1980, 1986, 1987, 1994, 1999.
3. La ligne `non_applicable` du bac professionnel repose sur ma connaissance générale, **sans preuve consultée** : à confirmer ou supprimer.
4. Le bac maths APMEP ne couvre que les séries C/S dans ce relevé (93 lignes) ; D, E, ES, L, technologiques non recensés.
