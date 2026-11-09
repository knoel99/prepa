# Audit : sujets et corrigés 2026, dépôt ↔ production

Relevé du **2026-11-09** (16 h 20 – 16 h 40 UTC), fait par une routine automatique sans accès à la
base, à R2 ni au secret du front. Côté prod, seules les pages publiques ont servi : `/sitemap.xml`,
`/epreuves/<slug>?doc=sujet|corrige&mode=brut|guide`, les liens PDF/LaTeX qu'elles proposent et
`/figures/corriges/…`. Données brutes : [`audit-prod-2026.tsv`](audit-prod-2026.tsv), une ligne
par fiche.

> **Domaine.** Pendant le relevé, `labellecopie.fr` s'est mis à répondre `301` vers
> `sujet-corriges.ai` sur tous les chemins (accueil, fiches, sitemap, figures). L'accueil y est
> rebrandé (« Sujets et corrigés.ai », canonique `https://sujet-corriges.ai`), ce qui correspond à
> la branche `marque-sujets-corriges` (master + 1 commit, poussée à 16 h 31). Les fiches, elles,
> annonçaient encore « — La Belle Copie » et un canonique `labellecopie.fr`. Le relevé a suivi les
> redirections : même API, même R2, mêmes résultats.

## Périmètre

- **148 épreuves attendues** : union du registre `corpus/banques.py` de la branche
  `corpus/banques-2026` (#273, 136 épreuves hors X), des 12 épreuves X / X-ENS (`EPREUVES_X_2026`,
  manifeste de campagne) et des 140 slugs des tags `archive/corriges-2026-lot-*`. Les 140 slugs des
  tags sont tous dans le registre. Les 8 épreuves du registre sans corrigé sont des langues : Anglais
  Agro-Véto BCPST et TB, ATS, CCINP (commune), Centrale MP-MPI-PC-PSI (commune) et TSI, LV A et B
  Banque PT.
- **176 fiches en prod** : les 10 épreuves communes (filière composée) n'ont pas de fiche
  composite. Leur slug composite redirige, et elles sont rattachées à **38 fiches par filière**.
  138 épreuves simples + 38 = 176. Ce sont exactement les 176 fiches 2026 du sitemap.
- **Dépôt** : Markdown, méta et SVG des tags `archive/figures-2026-lot-*` (ceux que publie
  `publication-r2.yml`) ; `.tex`/`.pdf` de `archive/corriges-pdf-2026` ; sujets LaTeX de
  `archive/sujets-latex-2026`.

## Synthèse chiffrée

| Contrôle | Dépôt | Prod |
|---|---|---|
| Fiche en ligne (200) et dans le sitemap | — | **176/176** fiches |
| URL officielle du sujet dans le registre / manifeste | 148/148 | — |
| … qui répond (GET partiel, redirections suivies) | **148/148** (206) | — |
| URL officielle du rapport | **0/148** (aucune) | 0/176 onglet Rapport |
| Lien « Ouvrir le sujet (banque) » sur la fiche | — | **11/176** (X seulement) |
| Sujet PDF consultable | — | 176/176 |
| Sujet LaTeX (« Source LaTeX ») | 140/140 épreuves à corrigé | **160/160** fiches attendues |
| Corrigé brut et guidé affichés | 140/140 | **160/160** |
| PDF + `.tex` du brut et du guidé | 140 × 4 | **160 × 4**, tous 200/206 |
| Figures citées par le Markdown | 561 SVG | **561/561** répondent 200, aucune manquante |
| Libellé de matière propre sur la fiche | — | 132/176 (44 en slug, ex. « informatique-b ») |

**Épreuves complètes** (fiche, sujet PDF et LaTeX, brut et guidé, PDF/tex, figures) : **140/140**
épreuves à corrigé, sur toutes leurs fiches. Les 8 épreuves de langue ont leur fiche et leur sujet
PDF, sans corrigé ni sujet LaTeX (par choix éditorial). **Aucun fichier du dépôt ne manque sur R2** :
pas de publication à relancer.

**Écarts par type** (en fiches) :

| Écart | Fiches | Épreuves | Cause | Classement |
|---|---|---|---|---|
| Pas de lien officiel du sujet, hors X | 162 | 136 | registre 2026 non fusionné (#273) ; pour les 38 fiches par filière, en plus, résolution par slug exact | corrigé ici (code) + fusion par le propriétaire |
| Pas de lien officiel du sujet, X Informatique B | 3 | 1 | fiches créées depuis R2 avec libellés en slug (`x-ens`, `informatique-b`) | corrigé ici (code), fusion par le propriétaire |
| Pas de rapport 2026 | 176 | 148 | aucune URL de rapport 2026 au registre ni au manifeste | propriétaire (veille éditoriale) |
| Matière affichée en slug | 44 | 16 | `sync_catalog_from_r2` crée la fiche à partir des segments de clé R2 | propriétaire (base) |
| URL officielle morte | 0 | 0 | — | — |
| Fichier manquant sur R2 | 0 | 0 | — | — |

Un premier passage signalait 12 corrigés bruts absents. C'était un faux positif du relevé : ces 12
bruts sont titrés « · Corrigé » et non « · Corrigé brut ». Une seconde vérification sur la ligne de
titre exacte du Markdown les trouve tous affichés.

## Écarts

### Corrigeable ici (fait sur `alignement-prod-2026`)

1. **Lien officiel des fiches par filière d'une épreuve commune** (`src/bellecopie/corpus/urls.py`).
   `urls_epreuve` ne cherchait dans le registre que le slug exact. Une fois #273 fusionnée, les
   38 fiches `…_mp_…`, `…_pc_…` des épreuves communes (Français-philosophie et Anglais CCINP ;
   Maths 1/2, Rédaction, Anglais Centrale ; Français, LV, Informatique commune Mines-Ponts) seraient
   restées sans lien. Correctif : repli sur l'épreuve commune dont la filière composée contient
   celle de la fiche. Vérifié avec le registre de #273 : `centrale-supelec_mp_maths-1_2026` →
   `M098.pdf`, `ccinp_tsi_francais-philosophie_2026` → `2026_FP4.pdf`.
2. **Lien officiel des fiches aux libellés en slug** (même fichier). En prod, les fiches créées
   par `sync_catalog_from_r2` portent `concours="x-ens"`, `matiere="informatique-b"`. La branche X
   exigeait `X-ENS`/`X` à la casse près, et `chemins_epreuve` refusait `informatique-b`. D'où
   l'absence de lien sur `x-ens_{mp,pc,psi}_informatique-b_2026`. Correctif : comparaison du
   concours sans casse et repli sur la matière aux tirets remplacés par des espaces. Les banques
   externes passent déjà par le slug canonique.

Tests : `tests/engine/test_urls_officielles.py`. `ruff`, `pytest` et `manage.py test` passent,
sur master comme sur la branche #273.

### Nécessite le propriétaire

1. **Fusionner #273** (registre des 136 épreuves hors X), puis cette PR. Sans #273,
   `BANQUES_EXTERNES` ne contient que HEC 2025 : `urls_officielles` ne trouve rien, et 162 fiches
   restent sans lien vers la banque. Le repli du sérialiseur s'applique ensuite **sans écriture en
   base**, car l'URL est résolue à la lecture.
2. **Rapports de jury 2026** : aucune URL au registre (`rapport_url=None` partout) ni au manifeste X
   (`""`). Le registre note « parution à l'automne ». À relever banque par banque, avec vérification
   de la page de garde, avant de les ajouter (#273 ou suite). C'est aussi une décision éditoriale :
   les `[!JURY]` des corrigés citent les rapports 2025.
3. **Libellés en slug sur 44 fiches** (« CCINP MP francais-philosophie 2026 », « X-ENS PC
   informatique-b 2026 »…) : les 38 fiches par filière des épreuves communes et 6 fiches de langue
   (Anglais Agro-Véto BCPST/TB, ATS, Centrale TSI ; LV A/B Banque PT). `sync_catalog_from_r2`
   (`catalog/sync_r2.py`, `_poser_ligne` → `Creation`) reprend les segments de la clé R2. Il faut
   remettre les libellés en base (`concours`, `matiere` ; liste dans le TSV, colonne
   `matiere_en_slug`), et décider si la sync doit reprendre les libellés de la fiche composite
   qu'elle remplace. Une modification de la sync de prod n'a pas été tentée ici : elle tourne toutes
   les 15 min et écrit en base.
4. **Langues sans corrigé** : 8 épreuves (voir Périmètre), alors que la LV commune Mines-Ponts en a
   un. Décision éditoriale.
5. **Domaine** : la redirection `labellecopie.fr` → `sujet-corriges.ai` est en place alors que la
   branche `marque-sujets-corriges` n'est pas sur master. Vérifier que c'est voulu. Les fiches et
   le sitemap annoncent encore `labellecopie.fr` en canonique.

## Méthode

- Registre : `banques.py` et `index.slug` de `origin/corpus/banques-2026`. URL X : manifeste
  (`manifest.py`, 2026).
- URL officielles : `curl -L -r 0-1023`, une requête à la fois, 1 s de pause, au plus 2 essais.
  La partie `#membre` des archives `.zip` Mines-Ponts (SI) est retirée avant l'appel.
- Prod : pour chaque fiche, `?doc=sujet`, `?doc=corrige&mode=brut` et `&mode=guide`, puis un GET
  partiel de chaque lien PDF/`.tex` et de chaque figure trouvés dans la page. Un corrigé est compté
  « affiché » quand le titre de son Markdown est présent dans la page. Les figures attendues sont
  celles que cite le Markdown du dépôt, comparées à celles de la page.
- Lien officiel : présence de « Ouvrir le sujet (hôte) » dans l'onglet Sujet. Rapport : présence de
  l'onglet `?doc=rapport`.

## Tableau détaillé

✓ présent et 200/206 · — absent · ✗ en erreur. Colonne « Épreuve » : slug composite de l'épreuve
commune, quand la fiche en est une déclinaison par filière.

| Fiche prod | Épreuve (registre) | Page · sitemap | URL sujet registre | Lien sujet prod | Rapport | Sujet PDF | Sujet LaTeX | Brut | Guidé | PDF/tex brut | PDF/tex guidé | Figures dépôt → prod | Matière en slug |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `agro-veto_bcpst_anglais_2026` |  | 200 · ✓ | 206 | — | — | ✓ | — | — | — | —/— | —/— | 0 → 0 | oui |
| `agro-veto_bcpst_biologie_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 6 → 6 |  |
| `agro-veto_bcpst_chimie_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 5 → 5 |  |
| `agro-veto_bcpst_humanites_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 0 → 0 |  |
| `agro-veto_bcpst_maths_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 4 → 4 |  |
| `agro-veto_bcpst_modelisation-mathematique-et-informatique_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 4 → 4 |  |
| `agro-veto_bcpst_physique_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 2 → 2 |  |
| `agro-veto_bcpst_svt_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 6 → 6 |  |
| `agro-veto_tb_algorithmique-et-informatique_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 4 → 4 |  |
| `agro-veto_tb_anglais_2026` |  | 200 · ✓ | 206 | — | — | ✓ | — | — | — | —/— | —/— | 0 → 0 | oui |
| `agro-veto_tb_biotechnologies_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 4 → 4 |  |
| `agro-veto_tb_composition-francaise_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 0 → 0 |  |
| `agro-veto_tb_methodes-de-calcul-et-raisonnement_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 3 → 3 |  |
| `agro-veto_tb_physique-chimie_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 4 → 4 |  |
| `agro-veto_tb_svt_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 4 → 4 |  |
| `ats_ats_anglais_2026` |  | 200 · ✓ | 206 | — | — | ✓ | — | — | — | —/— | —/— | 0 → 0 | oui |
| `ats_ats_francais_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 0 → 0 |  |
| `ats_ats_genie-civil_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 4 → 4 |  |
| `ats_ats_maths_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 4 → 4 |  |
| `ats_ats_physique_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 5 → 5 |  |
| `ats_ats_sciences-industrielles_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 5 → 5 |  |
| `banque-pt_pt_francais-a_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 0 → 0 |  |
| `banque-pt_pt_francais-b_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 0 → 0 |  |
| `banque-pt_pt_informatique-et-modelisation_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 3 → 3 |  |
| `banque-pt_pt_langue-vivante-a_2026` |  | 200 · ✓ | 206 | — | — | ✓ | — | — | — | —/— | —/— | 0 → 0 | oui |
| `banque-pt_pt_langue-vivante-b_2026` |  | 200 · ✓ | 206 | — | — | ✓ | — | — | — | —/— | —/— | 0 → 0 | oui |
| `banque-pt_pt_maths-a_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 1 → 1 |  |
| `banque-pt_pt_maths-b_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 4 → 4 |  |
| `banque-pt_pt_maths-c_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 1 → 1 |  |
| `banque-pt_pt_physique-a_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 6 → 6 |  |
| `banque-pt_pt_physique-b---chimie_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 3 → 3 |  |
| `banque-pt_pt_physique-b---thermodynamique_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 5 → 5 |  |
| `banque-pt_pt_sciences-industrielles-a_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 4 → 4 |  |
| `banque-pt_pt_sciences-industrielles-b_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 5 → 5 |  |
| `banque-pt_pt_sciences-industrielles-c_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 6 → 6 |  |
| `ccinp_mp_anglais_2026` | `ccinp_mp-mpi-pc-psi-tpc-tsi_anglais_2026` | 200 · ✓ | 206 | — | — | ✓ | — | — | — | —/— | —/— | 0 → 0 | oui |
| `ccinp_mpi_anglais_2026` | `ccinp_mp-mpi-pc-psi-tpc-tsi_anglais_2026` | 200 · ✓ | 206 | — | — | ✓ | — | — | — | —/— | —/— | 0 → 0 | oui |
| `ccinp_pc_anglais_2026` | `ccinp_mp-mpi-pc-psi-tpc-tsi_anglais_2026` | 200 · ✓ | 206 | — | — | ✓ | — | — | — | —/— | —/— | 0 → 0 | oui |
| `ccinp_psi_anglais_2026` | `ccinp_mp-mpi-pc-psi-tpc-tsi_anglais_2026` | 200 · ✓ | 206 | — | — | ✓ | — | — | — | —/— | —/— | 0 → 0 | oui |
| `ccinp_tpc_anglais_2026` | `ccinp_mp-mpi-pc-psi-tpc-tsi_anglais_2026` | 200 · ✓ | 206 | — | — | ✓ | — | — | — | —/— | —/— | 0 → 0 | oui |
| `ccinp_tsi_anglais_2026` | `ccinp_mp-mpi-pc-psi-tpc-tsi_anglais_2026` | 200 · ✓ | 206 | — | — | ✓ | — | — | — | —/— | —/— | 0 → 0 | oui |
| `ccinp_mp_francais-philosophie_2026` | `ccinp_mp-mpi-pc-psi-tpc-tsi_francais-philosophie_2026` | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 0 → 0 | oui |
| `ccinp_mpi_francais-philosophie_2026` | `ccinp_mp-mpi-pc-psi-tpc-tsi_francais-philosophie_2026` | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 0 → 0 | oui |
| `ccinp_pc_francais-philosophie_2026` | `ccinp_mp-mpi-pc-psi-tpc-tsi_francais-philosophie_2026` | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 0 → 0 | oui |
| `ccinp_psi_francais-philosophie_2026` | `ccinp_mp-mpi-pc-psi-tpc-tsi_francais-philosophie_2026` | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 0 → 0 | oui |
| `ccinp_tpc_francais-philosophie_2026` | `ccinp_mp-mpi-pc-psi-tpc-tsi_francais-philosophie_2026` | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 0 → 0 | oui |
| `ccinp_tsi_francais-philosophie_2026` | `ccinp_mp-mpi-pc-psi-tpc-tsi_francais-philosophie_2026` | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 0 → 0 | oui |
| `ccinp_mp_informatique_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 4 → 4 |  |
| `ccinp_mp_maths-1_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 3 → 3 |  |
| `ccinp_mp_maths-2_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 2 → 2 |  |
| `ccinp_mp_physique-chimie_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 5 → 5 |  |
| `ccinp_mp_physique_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 5 → 5 |  |
| `ccinp_mp_sciences-industrielles_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 5 → 5 |  |
| `ccinp_mpi_informatique_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 5 → 5 |  |
| `ccinp_mpi_maths-1_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 4 → 4 |  |
| `ccinp_mpi_maths-2_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 3 → 3 |  |
| `ccinp_mpi_physique-chimie_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 6 → 6 |  |
| `ccinp_pc_chimie_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 6 → 6 |  |
| `ccinp_pc_informatique_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 6 → 6 |  |
| `ccinp_pc_maths_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 2 → 2 |  |
| `ccinp_pc_modelisation-de-systemes-physiques-ou-chimiques_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 6 → 6 |  |
| `ccinp_pc_physique_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 6 → 6 |  |
| `ccinp_psi_informatique_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 3 → 3 |  |
| `ccinp_psi_maths_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 3 → 3 |  |
| `ccinp_psi_modelisation-et-ingenierie-numerique_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 5 → 5 |  |
| `ccinp_psi_physique-chimie_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 5 → 5 |  |
| `ccinp_psi_sciences-industrielles_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 4 → 4 |  |
| `ccinp_tpc_chimie_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 6 → 6 |  |
| `ccinp_tpc_informatique_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 4 → 4 |  |
| `ccinp_tpc_maths_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 2 → 2 |  |
| `ccinp_tpc_modelisation-de-systemes-physiques-ou-chimiques_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 5 → 5 |  |
| `ccinp_tpc_physique_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 5 → 5 |  |
| `ccinp_tsi_informatique_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 6 → 6 |  |
| `ccinp_tsi_maths_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 4 → 4 |  |
| `ccinp_tsi_modelisation_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 6 → 6 |  |
| `ccinp_tsi_physique-chimie_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 6 → 6 |  |
| `ccinp_tsi_sciences-industrielles_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 5 → 5 |  |
| `centrale-supelec_mp_anglais_2026` | `centrale-supelec_mp-mpi-pc-psi_anglais_2026` | 200 · ✓ | 206 | — | — | ✓ | — | — | — | —/— | —/— | 0 → 0 | oui |
| `centrale-supelec_mpi_anglais_2026` | `centrale-supelec_mp-mpi-pc-psi_anglais_2026` | 200 · ✓ | 206 | — | — | ✓ | — | — | — | —/— | —/— | 0 → 0 | oui |
| `centrale-supelec_pc_anglais_2026` | `centrale-supelec_mp-mpi-pc-psi_anglais_2026` | 200 · ✓ | 206 | — | — | ✓ | — | — | — | —/— | —/— | 0 → 0 | oui |
| `centrale-supelec_psi_anglais_2026` | `centrale-supelec_mp-mpi-pc-psi_anglais_2026` | 200 · ✓ | 206 | — | — | ✓ | — | — | — | —/— | —/— | 0 → 0 | oui |
| `centrale-supelec_mp_redaction_2026` | `centrale-supelec_mp-mpi-pc-psi_redaction_2026` | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 0 → 0 | oui |
| `centrale-supelec_mpi_redaction_2026` | `centrale-supelec_mp-mpi-pc-psi_redaction_2026` | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 0 → 0 | oui |
| `centrale-supelec_pc_redaction_2026` | `centrale-supelec_mp-mpi-pc-psi_redaction_2026` | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 0 → 0 | oui |
| `centrale-supelec_psi_redaction_2026` | `centrale-supelec_mp-mpi-pc-psi_redaction_2026` | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 0 → 0 | oui |
| `centrale-supelec_mp_maths-1_2026` | `centrale-supelec_mp-mpi_maths-1_2026` | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 4 → 4 | oui |
| `centrale-supelec_mpi_maths-1_2026` | `centrale-supelec_mp-mpi_maths-1_2026` | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 4 → 4 | oui |
| `centrale-supelec_mp_maths-2_2026` | `centrale-supelec_mp-mpi_maths-2_2026` | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 4 → 4 | oui |
| `centrale-supelec_mpi_maths-2_2026` | `centrale-supelec_mp-mpi_maths-2_2026` | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 4 → 4 | oui |
| `centrale-supelec_mp_informatique_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 6 → 6 |  |
| `centrale-supelec_mp_physique-chimie-1_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 5 → 5 |  |
| `centrale-supelec_mp_physique-chimie-2_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 5 → 5 |  |
| `centrale-supelec_mp_sciences-industrielles_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 4 → 4 |  |
| `centrale-supelec_mpi_informatique_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 4 → 4 |  |
| `centrale-supelec_mpi_physique-chimie-1_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 6 → 6 |  |
| `centrale-supelec_mpi_physique-chimie-2_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 5 → 5 |  |
| `centrale-supelec_pc_chimie_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 4 → 4 |  |
| `centrale-supelec_pc_maths-1_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 4 → 4 |  |
| `centrale-supelec_pc_maths-2_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 4 → 4 |  |
| `centrale-supelec_pc_physique-1_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 4 → 4 |  |
| `centrale-supelec_pc_physique-2_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 6 → 6 |  |
| `centrale-supelec_psi_maths-1_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 4 → 4 |  |
| `centrale-supelec_psi_maths-2_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 3 → 3 |  |
| `centrale-supelec_psi_physique-chimie-1_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 6 → 6 |  |
| `centrale-supelec_psi_physique-chimie-2_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 4 → 4 |  |
| `centrale-supelec_psi_sciences-industrielles_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 4 → 4 |  |
| `centrale-supelec_tsi_anglais_2026` |  | 200 · ✓ | 206 | — | — | ✓ | — | — | — | —/— | —/— | 0 → 0 | oui |
| `centrale-supelec_tsi_maths-1_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 5 → 5 |  |
| `centrale-supelec_tsi_maths-2_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 3 → 3 |  |
| `centrale-supelec_tsi_physique-chimie-1_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 4 → 4 |  |
| `centrale-supelec_tsi_physique-chimie-2_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 5 → 5 |  |
| `centrale-supelec_tsi_redaction_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 0 → 0 |  |
| `centrale-supelec_tsi_sciences-industrielles_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 5 → 5 |  |
| `e3a-polytech_mp_maths_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 1 → 1 |  |
| `e3a-polytech_mp_physique-chimie_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 5 → 5 |  |
| `e3a-polytech_mpi_maths_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 1 → 1 |  |
| `e3a-polytech_mpi_physique-chimie_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 5 → 5 |  |
| `e3a-polytech_pc_maths_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 3 → 3 |  |
| `e3a-polytech_pc_physique-chimie_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 5 → 5 |  |
| `e3a-polytech_psi_maths_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 2 → 2 |  |
| `e3a-polytech_psi_physique-chimie_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 4 → 4 |  |
| `g2e_bcpst_biologie_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 5 → 5 |  |
| `g2e_bcpst_chimie_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 4 → 4 |  |
| `g2e_bcpst_composition-francaise_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 0 → 0 |  |
| `g2e_bcpst_geologie_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 6 → 6 |  |
| `g2e_bcpst_maths_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 5 → 5 |  |
| `g2e_bcpst_physique_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 5 → 5 |  |
| `mines-ponts_mp_francais_2026` | `mines-ponts_mp-mpi-pc-psi_francais_2026` | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 0 → 0 | oui |
| `mines-ponts_mpi_francais_2026` | `mines-ponts_mp-mpi-pc-psi_francais_2026` | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 0 → 0 | oui |
| `mines-ponts_pc_francais_2026` | `mines-ponts_mp-mpi-pc-psi_francais_2026` | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 0 → 0 | oui |
| `mines-ponts_psi_francais_2026` | `mines-ponts_mp-mpi-pc-psi_francais_2026` | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 0 → 0 | oui |
| `mines-ponts_mp_langue-vivante_2026` | `mines-ponts_mp-mpi-pc-psi_langue-vivante_2026` | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 0 → 0 | oui |
| `mines-ponts_mpi_langue-vivante_2026` | `mines-ponts_mp-mpi-pc-psi_langue-vivante_2026` | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 0 → 0 | oui |
| `mines-ponts_pc_langue-vivante_2026` | `mines-ponts_mp-mpi-pc-psi_langue-vivante_2026` | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 0 → 0 | oui |
| `mines-ponts_psi_langue-vivante_2026` | `mines-ponts_mp-mpi-pc-psi_langue-vivante_2026` | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 0 → 0 | oui |
| `mines-ponts_mp_informatique-commune_2026` | `mines-ponts_mp-pc-psi_informatique-commune_2026` | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 4 → 4 | oui |
| `mines-ponts_pc_informatique-commune_2026` | `mines-ponts_mp-pc-psi_informatique-commune_2026` | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 4 → 4 | oui |
| `mines-ponts_psi_informatique-commune_2026` | `mines-ponts_mp-pc-psi_informatique-commune_2026` | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 4 → 4 | oui |
| `mines-ponts_mp_chimie_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 5 → 5 |  |
| `mines-ponts_mp_informatique_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 4 → 4 |  |
| `mines-ponts_mp_maths-1_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 4 → 4 |  |
| `mines-ponts_mp_maths-2_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 3 → 3 |  |
| `mines-ponts_mp_physique-1_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 4 → 4 |  |
| `mines-ponts_mp_physique-2_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 6 → 6 |  |
| `mines-ponts_mp_sciences-industrielles_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 5 → 5 |  |
| `mines-ponts_mpi_informatique-1_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 5 → 5 |  |
| `mines-ponts_mpi_informatique-2_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 3 → 3 |  |
| `mines-ponts_mpi_maths-1_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 4 → 4 |  |
| `mines-ponts_mpi_maths-2_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 3 → 3 |  |
| `mines-ponts_mpi_physique-1_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 5 → 5 |  |
| `mines-ponts_mpi_physique-2_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 5 → 5 |  |
| `mines-ponts_pc_chimie_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 5 → 5 |  |
| `mines-ponts_pc_maths-1_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 3 → 3 |  |
| `mines-ponts_pc_maths-2_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 1 → 1 |  |
| `mines-ponts_pc_physique-1_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 5 → 5 |  |
| `mines-ponts_pc_physique-2_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 5 → 5 |  |
| `mines-ponts_psi_chimie_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 6 → 6 |  |
| `mines-ponts_psi_maths-1_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 3 → 3 |  |
| `mines-ponts_psi_maths-2_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 4 → 4 |  |
| `mines-ponts_psi_physique-1_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 5 → 5 |  |
| `mines-ponts_psi_physique-2_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 6 → 6 |  |
| `mines-ponts_psi_sciences-industrielles_2026` |  | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 6 → 6 |  |
| `x-ens_mp_informatique-b_2026` | `x-ens_mp-pc-psi_informatique-b_2026` | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 3 → 3 | oui |
| `x-ens_pc_informatique-b_2026` | `x-ens_mp-pc-psi_informatique-b_2026` | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 3 → 3 | oui |
| `x-ens_psi_informatique-b_2026` | `x-ens_mp-pc-psi_informatique-b_2026` | 200 · ✓ | 206 | — | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 3 → 3 | oui |
| `x-ens_mp_informatique-a_2026` |  | 200 · ✓ | 206 | ✓ | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 4 → 4 |  |
| `x-ens_mp_maths-a_2026` |  | 200 · ✓ | 206 | ✓ | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 2 → 2 |  |
| `x-ens_mp_physique_2026` |  | 200 · ✓ | 206 | ✓ | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 6 → 6 |  |
| `x-ens_mpi_informatique-c_2026` |  | 200 · ✓ | 206 | ✓ | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 4 → 4 |  |
| `x-ens_mpi_physique-mpi_2026` |  | 200 · ✓ | 206 | ✓ | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 6 → 6 |  |
| `x-ens_pc_chimie-a_2026` |  | 200 · ✓ | 206 | ✓ | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 3 → 3 |  |
| `x-ens_pc_maths-pc_2026` |  | 200 · ✓ | 206 | ✓ | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 6 → 6 |  |
| `x-ens_pc_physique-b_2026` |  | 200 · ✓ | 206 | ✓ | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 6 → 6 |  |
| `x_mp_maths-b_2026` |  | 200 · ✓ | 206 | ✓ | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 3 → 3 |  |
| `x_mp_physique-et-si_2026` |  | 200 · ✓ | 206 | ✓ | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 5 → 5 |  |
| `x_pc_physique-a_2026` |  | 200 · ✓ | 206 | ✓ | — | ✓ | ✓ | ✓ | ✓ | ✓/✓ | ✓/✓ | 6 → 6 |  |
