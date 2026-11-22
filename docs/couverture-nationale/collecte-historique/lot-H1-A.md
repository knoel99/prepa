# H1 lot A — scolaire national, sessions 2014 à 2000 : rapport de collecte

Session du 2026-11-22, branche `donnees/collecte-historique-h1-lot-A`. Sortie : `lot-H1-A.tsv`
(3 683 lignes, 20 colonnes vérifiées). **Lot partiel** : les sources officielles du ministère
et l'archive web n'étaient pas accessibles depuis cet environnement.

## Hôtes bloqués (aucun contournement)

| Hôte | Constat |
|---|---|
| `www.education.gouv.fr`, `eduscol.education.gouv.fr` | HTTP 403 (défi Cloudflare) |
| `web.archive.org` (pages et API CDX) | connexion coupée (`Connection reset by peer`) : aucune capture consultée, donc aucune ligne « archive web » |

## Pages consultées

- `www.apmep.fr` (tiers, robots.txt respecté, ≥ 1,3 s entre requêtes) : index annales du brevet,
  Terminale générale et technologique, et une page par année et série 2000–2014 (brevet, TS, TES, TL,
  STI/STI2D, STL, ST2S/SMS, STMG/STG). 2 330 PDF ouverts par `collecter_manifeste.py`.
- `sti.eduscol.education.fr` (officiel, Crawl-delay 10 s respecté) : flux `rest-sujets-prod.json`,
  59 pages de nœud (bac technologique STI et bac S option SI, hors Concours général), 165 pages
  d'épreuve listées. Leurs archives ZIP n'ont pas été ouvertes : lignes `trouve_non_verifie`.

## Décisions

- **Sujets APMEP = `douteux`** : leurs PDF sont ressaisis par l'APMEP (macros de mise en page APMEP,
  mathématiques seulement), ce qui n'est pas la reproduction intégrale du sujet officiel au sens du
  prompt. Le fichier est ouvert et lisible (sha256 et page de garde consignés), mais ne vaut pas sujet
  officiel. 345 ont une page de garde illisible (scans).
- **Corrigés APMEP = `corrige_tiers`** (`trouve` : 752, ouverts), lien seulement, jamais republiés.
  « Absent » = pas de PDF de corrigé sur la ligne APMEP (687).
- DNB : seuls les sujets de mathématiques sont relevés ; les recueils « l'année » sont ignorés.
- Épreuves non mathématiques, CFG : une ligne `bloque` par session et par groupe d'épreuves (zones,
  séries non détaillées). BIA : `absent` (liste officielle Éduscol STI à partir de 2015 seulement).
  BIMer : une ligne `non_applicable` (créé en 2020).
- Renommages non lignés séparément : STG → STMG (2014), SMS → ST2S (2009), STI → STI2D (2013),
  brevet → DNB (nom actuel), nommés sous l'intitulé de l'époque.

## Comptes par statut

douteux 1 578 · trouve 752 · absent 722 · trouve_non_verifie 330 · bloque 300 · non_applicable 1.

## À faire

1. Rejouer depuis un poste non filtré : sujets/corrigés officiels (education.gouv.fr, Éduscol), archive web.
2. Ouvrir les ZIP Éduscol STI ; relever les sujets officiels 2000–2014 des autres épreuves.
3. Sessions du bac général/technologique, DNB hors maths, CFG, BIA avant 2015 (vérifier l'existence du BIA).
4. Un faible nombre de lignes de l'index APMEP a pu être mal étiqueté (sujet/corrigé) : contrôle par échantillon à faire.

## Doutes

Une ligne du manifeste portait une cellule en trop dans l'index APMEP, écartée à l'assemblage.
`deja_sur_site` vaut `non` partout, sans recoupement avec le dépôt public (non fait).
