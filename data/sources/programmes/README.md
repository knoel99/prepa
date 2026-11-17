# Programmes officiels

Programmes officiels des classes préparatoires (Bulletin officiel / prepas.org / eduscol),
fournis au modèle comme cadre de référence du corrigé.

## Fichiers

Pour chaque programme : le **`.pdf`** (entrée de l'OCR) et le **`.md`** (sortie Mistral OCR,
équations en LaTeX). Régénérer le `.md` avec `python scripts/programme_ocr_mistral.py --batch`.

### Mathématiques

| Fichier | Contenu | Épreuves |
|---------|---------|----------|
| `programme_mpsi_maths.pdf` | MPSI 2013 — 99 p. (inclut aussi physique-chimie p.37-84) | ≤ 2022 |
| `programme_mp_maths.pdf` | MP 2013 — 31 p. | ≤ 2022 |
| `programme_mpsi_maths_2021.pdf` | MPSI/MP2I 2021 — 37 p. (même PDF que `programme_mp2i_maths_2021.pdf`) | ≥ 2023 |
| `programme_mp_maths_2021.pdf` | MP 2021 — 29 p. | ≥ 2023 |
| `programme_mpi_maths_2021.pdf` | MPI 2021 — même PDF que `programme_mp_maths_2021.pdf` (prepas.org, doc 85) | ≥ 2023 |

### Physique-Chimie

| Fichier | Contenu | Épreuves |
|---------|---------|----------|
| `programme_mpsi_physique.pdf` | MPSI 2013 (même fichier que programme_mpsi_maths.pdf, 99 p.) | ≤ 2022 |
| `programme_mp_physique.pdf` | MP 2013 — 36 p. | ≤ 2022 |
| `programme_mpsi_physique_2021.pdf` | MPSI 2021 — 43 p. | ≥ 2023 |
| `programme_mp_physique_2021.pdf` | MP 2021 — 33 p. | ≥ 2023 |

### Informatique

| Fichier | Contenu | Épreuves |
|---------|---------|----------|
| `programme_mpsi_info.pdf` | Option info 2013 MPSI+MP — 10 p. | ≤ 2022 |
| `programme_mp_info.pdf` | Option info 2013 MPSI+MP — 10 p. (même fichier) | ≤ 2022 |
| `programme_mpsi_info_2021.pdf` | Tronc commun info 2021 MPSI, PCSI, PTSI, MP, PC, PSI, PT — 11 p. | ≥ 2023 |
| `programme_mp_info_2021.pdf` | Option info 2021 MPSI+MP — 11 p. | ≥ 2023 |

### Agrégation et CAPES (session 2026)

| Fichier | Contenu | Épreuves |
|---------|---------|----------|
| `programme_agreg_{maths,physique,chimie}_2026.pdf` | Programme de l'agrégation externe 2026 | Agrégation (filière = discipline) |
| `programme_capes_{maths,physique,chimie}_2026.pdf` | Programme du CAPES externe 2026 (bac+5) | CAPES, épreuve « bac+5 » |
| `programme_capes-bac3_{maths,physique,chimie}_2026.pdf` | Programme du CAPES externe 2026 (bac+3) | CAPES, épreuve « bac+3 » |

Le niveau (`agreg`, `capes`, `capes-bac3`) est choisi par le concours et, pour le CAPES, par
« bac+3 » dans la matière (`millesime.niveau_enseignement`) ; la discipline est la filière du
registre. Suffixe `_2026` quelle que soit l'année de l'épreuve (un seul millésime). Les `.md`
sont à produire par OCR (`bellecopie convert --batch`, payant : Mistral).

## Versions et réforme

- **Programme 2013** : applicable aux épreuves jusqu'à la session **2022** incluse.
- **Programme 2021** (réforme) : applicable à partir de la session **2023**.
  `generer_copies_x.sh` sélectionne automatiquement le bon programme selon l'année.

## Workflow complet

```bash
# 1. Télécharger tous les PDFs de programmes
python scripts/download_corpus.py --only programmes

# 2. Convertir en Markdown via Mistral OCR (traitement unique, ~0.002 $/page)
python scripts/programme_ocr_mistral.py --batch
```

## Sources

| Programme | Source |
|-----------|--------|
| MPSI Maths/Physique 2013 | bibmath.net |
| MP Maths 2013 | louboutin.org |
| MP Maths 2021 | prepas.org (doc 85 ; même PDF que l'ancienne source bibmath.net) |
| MPSI/MP2I Maths 2021 | prepas.org (doc 69), page de garde 2021 relue le 2026-11-12 |
| MP Physique 2013 | cache.media.education.gouv.fr (BO officiel) |
| MPSI/MP Physique 2021 | prepas.org (doc 71 / 87), page de garde 2021 relue le 2026-11-12 |
| Info option 2013 | sti.eduscol.education.fr |
| Info tronc commun 2021 | sti.eduscol.education.fr |
| Info option 2021 | prepas.org (doc 70) |
| PCSI maths 2021 | prepas.org (doc 14), page de garde 2021 |
| BCPST 2021 | BO n° 26 du 1er juillet 2021 |
| ECG et ECT 2021 | BO spécial n° 1 du 11 février 2021 |
| TB 2021 | BO n° 30 du 29 juillet 2021 |
| ATS ingénierie industrielle, session 2026 | JO du 23 août 2025, arrêté du 21 juillet 2025 (eduscol) |
| ATS métiers de la chimie | prepas.org, BO n° 24 du 11 juin 2015 |

Les PDF et les Markdown OCR sont versionnés (documents publics). Les annales des banques ne le sont pas.

## Filières ajoutées en 2026

Nomenclature inchangée : `programme_<niveau>_<matiere>[_2021].pdf`. Le niveau `tsi` est la seconde année TSI. `tsi1` est la première année. Le sigle `ATS` injecte maths, physique et informatique du JO du 23 août 2025. Les SII et les métiers de la chimie restent sous `ats-ii`, `ats-gc` et `ats-chimie`.

| Fichiers | Source contrôlée le 2026-11-12 |
|---|---|
| PCSI physique, chimie, SI. PSI maths, physique-chimie, SI. PTSI/PT. TPC. TSI 2. SI MPSI/MP. Info tronc commun | prepas.org (table `rubrique=53`) et eduscol pour les SII |
| `programme_pcsi_maths_2021.pdf` | prepas.org document 14, « Mathématiques – PCSI », 2021. L'ancien `.md` de ce nom était le texte 2013 : il est maintenant `programme_pcsi_maths.md`. |
| `programme_tsi1_maths_2021.pdf`, `programme_tsi1_physique_2021.pdf` | prepas.org documents 20 et 21, première année |
| BCPST (SVT, physique-chimie, maths, info) | BO n° 26 du 1er juillet 2021, arrêté du 16 avril 2021, annexes extraites |
| ECG (maths appliquées, maths approfondies, ESH, HGG) et ECT (maths, droit-économie, management) | BO spécial n° 1 du 11 février 2021. L'informatique ECG est dans les annexes de maths, pas dans un PDF à part. |
| TB (maths, physique-chimie, SVT, biotechnologies, info) | BO n° 30 du 29 juillet 2021, arrêté du 9 juillet 2021 |
| `programme_ats_{maths,physique,info}_2021.pdf` | JO n° 195 du 23 août 2025, arrêté du 21 juillet 2025, annexes III, V et IV. Même texte en génie civil pour ces trois annexes. Les SII diffèrent et restent dans les fichiers `ats-ii` et `ats-gc`. |
| ATS métiers de la chimie | prepas.org. Couvertures du BO n° 24 du 11 juin 2015. Pas d'arrêté 2025 trouvé pour cette voie. |

Les nouveaux PDF n'ont pas de `.md` jumeau : `MISTRAL_API_KEY` est absente, l'OCR reste à lancer (`bellecopie convert --batch`).

## Concours externes : agrégation et CAPES (session 2026)

Source : devenirenseignant.gouv.fr (programmes de la session 2026, contrôlés le 2026-11-17). Nomenclature `programme_<niveau>_<matiere>_2026.pdf`, niveaux `agreg`, `capes` (bac+5) et `capes-bac3` ; le suffixe `_2026` désigne la session. Les programmes bac+5 sont prorogés pour la session 2027 (arrêté du 18 septembre 2026) ; les versions 2027 de l'agrégation et du bac+3 ne sont pas déposées. Les fichiers `*_chimie_*` du CAPES sont des doublons du PDF de physique-chimie. Les programmes CAPES bac+5 (1 à 2 pages) renvoient aux programmes du secondaire et de la licence sans les reproduire.

| Fichier | Document officiel |
|---|---|
| `programme_agreg_maths_2026.pdf` | agrégation externe de mathématiques (11 p.) |
| `programme_agreg_physique_2026.pdf` | agrégation externe de physique-chimie, option physique (6 p.) |
| `programme_agreg_chimie_2026.pdf` | agrégation externe de physique-chimie, option chimie (5 p.) |
| `programme_capes_maths_2026.pdf` | CAPES et CAFEP de mathématiques, bac+5 (2 p.) |
| `programme_capes_physique_2026.pdf`, `programme_capes_chimie_2026.pdf` | CAPES et CAFEP de physique-chimie, bac+5 (1 p.) |
| `programme_capes-bac3_maths_2026.pdf` | CAPES bac+3 de mathématiques (3 p.) |
| `programme_capes-bac3_physique_2026.pdf`, `programme_capes-bac3_chimie_2026.pdf` | CAPES bac+3 de physique-chimie (4 p.) |

Ces PDF n'ont pas encore de `.md` (OCR à lancer) et ne sont pas encore branchés dans `corpus/millesime.py`.
