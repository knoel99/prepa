# Lot H3-S — scolaire, sessions 1950 à 1979

Session de collecte historique (vague H3, lot S). Sortie : `lot-H3-S.tsv` (20 colonnes vérifiées).

## Périmètre réellement couvert

- **Baccalauréat, mathématiques seulement** : 1 227 sujets relevés sur les 30 pages « Année 19xx » de l'APMEP (séries C et « mathématiques », toutes académies et sessions juin/septembre/autres).
- **Brevet (BEPC, brevet élémentaire, brevet d'études du premier cycle, brevet des collèges), mathématiques seulement** : 1 521 sujets, pages « Brevet 1951 » à « Brevet 1979 ».
- Les 2 748 PDF ont été téléchargés et lus par `collecter_manifeste.py` (robots.txt, 1 s par hôte). Une première passe a reçu des 503 (limitation de débit) ; elle a été relancée avec succès.
- Corrigés tiers APMEP : 2 liens seulement (jamais republiés).

## Comptes par statut

| Type | Statut | Lignes |
|---|---|---|
| sujet | `douteux` (ressaisie APMEP) | 2 746 |
| corrige_tiers | `trouve` | 2 |
| sujet | `bloque` | 4 |
| sujet | `absent` | 1 (404 sur un sujet A.E.F. 1956) |
| sujet | `non_applicable` | 1 |

## Choix et doutes

- **Aucun sujet officiel n'est `trouve`.** Tous les PDF APMEP sont des ressaisies (modèle de page APMEP, préambule `decofour`), donc `douteux`, remarque « ressaisie », comme en H1. Ils servent de piste, pas de sujet publiable comme officiel. Le nom de fichier `_DV` (Denis Vergès) va dans le même sens.
- Seules les mathématiques sont couvertes : aucune source joignable trouvée pour les autres épreuves.
- CAP/BEP : aucun sujet antérieur à 1980 sur la page APMEP ; le BEP date de 1967.
- Bac technologique : ligne `non_applicable` à confirmer (créé après 1965, première ligne APMEP après 1980).

## Hôtes bloqués

`education.gouv.fr` et `eduscol.education.gouv.fr` (403, cf. `sources-non-joignables.md`) : quatre lignes `bloque`, « à récupérer à la main ». `web.archive.org` et `gallica.bnf.fr` n'ont pas été tentés (refus connus).

## Reste à faire

- Sources joignables non explorées : UdPPC (physique-chimie), sociétés savantes, HAL, archive.org hors Wayback, sites d'académies et d'associations pour français, philosophie, sciences ; Concours général hors lot (lot P).
- Rechercher l'original officiel des sujets APMEP (scans intégraux) pour les transformer en `sujet`.
- CAP/BEP, brevet de technicien, BEPC 1950 : sources à trouver.
