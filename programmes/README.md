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
| `programme_mpsi_maths_2021.pdf` | MPSI/MP2I 2021 — 37 p. | ≥ 2023 |
| `programme_mp_maths_2021.pdf` | MP/MPI 2021 — 62 p. | ≥ 2023 |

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
| `programme_mpsi_info_2021.pdf` | Tronc commun info 2021 MPSI+MP — 11 p. | ≥ 2023 |
| `programme_mp_info_2021.pdf` | Option info 2021 MPSI+MP — 11 p. | ≥ 2023 |

## Versions et réforme

- **Programme 2013** : applicable aux épreuves jusqu'à la session **2022** incluse.
- **Programme 2021** (réforme) : applicable à partir de la session **2023**.
  `generer_corriges_x.sh` sélectionne automatiquement le bon programme selon l'année.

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
| MP/MPI Maths 2021 | bibmath.net |
| MPSI Maths 2021 | prepas.org (doc 69) |
| MP Physique 2013 | cache.media.education.gouv.fr (BO officiel) |
| MPSI/MP Physique 2021 | prepas.org (doc 71 / 87) |
| Info option 2013 | sti.eduscol.education.fr |
| Info tronc commun 2021 | sti.eduscol.education.fr |
| Info option 2021 | prepas.org (doc 70) |

Ces fichiers ne sont pas versionnés (voir `.gitignore`).
