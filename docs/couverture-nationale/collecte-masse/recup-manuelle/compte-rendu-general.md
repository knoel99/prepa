# Récupération manuelle education.gouv.fr — compte rendu général (22/11/2026, heure de Paris)

1 661 lignes traitées (toutes `lot` = A, `page_consultee` = https://www.education.gouv.fr/), rendues en 1 824 lignes (163 pièces supplémentaires). Fichier du dépôt à mettre à jour pour chaque lot : `docs/couverture-nationale/collecte-masse/lot-A.tsv`.

| Lot | Sessions | Lignes d'origine | Lignes rendues | Fichiers | Statuts |
|---|---|---|---|---|---|
| lot-01 | 2026 | 58 | 71 | 36 | absent 35, trouve 36 |
| lot-02 | 2025, 2026 | 100 | 123 | 61 | absent 59, trouve 64 |
| lot-03 | 2025 | 100 | 121 | 60 | absent 60, trouve 61 |
| lot-04 | 2024, 2025 | 100 | 122 | 61 | absent 58, douteux 1, trouve 63 |
| lot-05 | 2023, 2024 | 100 | 116 | 54 | absent 58, trouve 58 |
| lot-06 | 2022, 2023 | 100 | 119 | 54 | absent 63, trouve 56 |
| lot-07 | 2022 | 100 | 113 | 58 | absent 51, trouve 62 |
| lot-08 | 2021, 2022 | 100 | 116 | 50 | absent 59, bloque 1, incomplet 4, non_applicable 4, trouve 48 |
| lot-09 | 2020, 2021 | 100 | 108 | 22 | absent 85, trouve 23 |
| lot-10 | 2019, 2020 | 100 | 100 | 6 | absent 93, trouve 7 |
| lot-11 | 2019 | 100 | 106 | 15 | absent 90, trouve 16 |
| lot-12 | 2018, 2019 | 100 | 100 | 1 | absent 99, trouve 1 |
| lot-13 | 2017, 2018 | 100 | 106 | 16 | absent 90, trouve 16 |
| lot-14 | 2017 | 100 | 100 | 0 | absent 100 |
| lot-15 | 2016, 2017 | 100 | 100 | 0 | absent 100 |
| lot-16 | 2015, 2016 | 100 | 100 | 0 | absent 100 |
| lot-17 | 2015 | 103 | 103 | 0 | absent 103 |

Total : 494 PDF. Consolidé : `a-recuperer-complete.tsv` (3 423 lignes = 3 260 d'origine + 163 pièces). Journal des téléchargements : `telechargements.jsonl`. Pages lues : `pages/`. Scripts : `outils/`.

## Reste à faire
- Sujets 2015-2020 du bac (et DNB 2015-2017) : pages officielles retirées, fichiers sur des hôtes officiels morts (HTTP 500) : il faudrait une autre source officielle.
- Annexes ZIP 2021 (arts : cinéma, musique, théâtre ; S2TMD) refusées par Cloudflare (403).
- STAV (chlorofil.fr, ministère de l'Agriculture) ; CFG : aucune source nationale trouvée.
- Sessions de septembre et novembre 2026 : pas encore publiées sur eduscol.
- Autres domaines : concours.univ-lyon1.fr 729 lignes, devenirenseignant.gouv.fr 380, sti.eduscol.education.fr 101, ens-lyon.fr 81, cng.sante.fr 64, enac.fr 43, eduscol.education.gouv.fr 29, economie.gouv.fr 29, et une quarantaine de petits domaines (1 599 lignes au total).
