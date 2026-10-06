# Journal — conversion PDF → Markdown, copies plates (2026-10-06)

Issue [#92](https://github.com/knoel99/prepa/issues/92).
Hors production : écriture R2 uniquement, clés `copies/<nom>.md` à côté des PDF plats. Aucun Markdown déjà présent réécrit, aucune clé supprimée. Catalogue, front, base et Render non touchés. Les rapports 2026 restent hors périmètre ([#141](https://github.com/knoel99/prepa/issues/141)).

## Méthode

Relevé R2 du préfixe `copies/` au début du passage : 139 PDF plats sans Markdown frère, 3 PDF plats qui en avaient déjà un.

Chaque PDF plat est identique, taille et ETag MD5, à un PDF déjà rangé sous `copies/<concours>/<filière>/<matière>/<année>/`. Ce dossier porte le Markdown source du même nom de fichier que ce PDF (`claude-code.md`, ou `opus.md` pour sept copies X / X-ENS). Le lot recopie ce Markdown, octets pour octets, vers la clé plate. Le contrôle se fait à l'envoi : MD5 de la source, relecture de la clé créée, ETag égal au MD5.

Lecture de contrôle sur la première page de `copies/mines-ponts_mp_maths-1_2026.pdf` (pdfTeX, 23 pages) : titre « Mines-Ponts 2026 — Maths 1 — filière MP », intégrale d'Euler-Lagrange et fonction plateau \(x \mapsto e^{-1/x}\). Le Markdown envoyé reprend ces formules en LaTeX.

## Lot envoyé

Créés : 139. Déjà présents (skip) : 3. Échecs : 0. Somme des Markdown créés : 11 609 685 octets.

Skips (Markdown plat déjà là, non réécrit) :

- `copies/test-demo_mp_maths-a_2019.md`
- `copies/test-demo_mp_maths-a_2020.md`
- `copies/test-demo_x-ens_mp_maths-a_2021.md`

Huit PDF mutualisés portent dans le nom plat plusieurs filières, alors que le jumeau archivé est rangé sous la première filière. Les octets du PDF coïncident ; le Markdown envoyé est celui de ce jumeau.

- `copies/ccinp_mp-mpi-pc-psi-tpc-tsi_francais-philosophie_2026.md` ← `copies/ccinp/mp/francais-philosophie/2026/claude-code.md` (PDF jumeau `copies/ccinp/mp/francais-philosophie/2026/claude-code.pdf`, 197211 octets, ETag `d93eeb4e87c63ff581a38fde0ec142d6`)
- `copies/centrale-supelec_mp-mpi-pc-psi_redaction_2026.md` ← `copies/centrale-supelec/mp/redaction/2026/claude-code.md` (PDF jumeau `copies/centrale-supelec/mp/redaction/2026/claude-code.pdf`, 134919 octets, ETag `d001794f25939e1a118a8ee52f803410`)
- `copies/centrale-supelec_mp-mpi_maths-1_2026.md` ← `copies/centrale-supelec/mp/maths-1/2026/claude-code.md` (PDF jumeau `copies/centrale-supelec/mp/maths-1/2026/claude-code.pdf`, 431493 octets, ETag `77c0bf7820e5f22ca3247f0ebc20e954`)
- `copies/centrale-supelec_mp-mpi_maths-2_2026.md` ← `copies/centrale-supelec/mp/maths-2/2026/claude-code.md` (PDF jumeau `copies/centrale-supelec/mp/maths-2/2026/claude-code.pdf`, 447925 octets, ETag `11d1546ecd250278af95bd439dc60e76`)
- `copies/mines-ponts_mp-mpi-pc-psi_francais_2026.md` ← `copies/mines-ponts/mp/francais/2026/claude-code.md` (PDF jumeau `copies/mines-ponts/mp/francais/2026/claude-code.pdf`, 293869 octets, ETag `7fa9b3ad5a5381813575e2b520e4897e`)
- `copies/mines-ponts_mp-mpi-pc-psi_langue-vivante_2026.md` ← `copies/mines-ponts/mp/langue-vivante/2026/claude-code.md` (PDF jumeau `copies/mines-ponts/mp/langue-vivante/2026/claude-code.pdf`, 422734 octets, ETag `bd26c0e127c14da95bfb260846af581f`)
- `copies/mines-ponts_mp-pc-psi_informatique-commune_2026.md` ← `copies/mines-ponts/mp/informatique-commune/2026/claude-code.md` (PDF jumeau `copies/mines-ponts/mp/informatique-commune/2026/claude-code.pdf`, 326707 octets, ETag `56ed61d58438238068ade1e604f437ab`)
- `copies/x-ens_mp-pc-psi_informatique-b_2026.md` ← `copies/x-ens/mp/informatique-b/2026/opus.md` (PDF jumeau `copies/x-ens/mp/informatique-b/2026/opus.pdf`, 254071 octets, ETag `2a1d5fa01286d1e378d89b324acbac07`)

| Clé créée | Octets | Source recopiée |
|---|---:|---|
| `copies/agro-veto_bcpst_biologie_2026.md` | 59725 | `copies/agro-veto/bcpst/biologie/2026/claude-code.md` |
| `copies/agro-veto_bcpst_chimie_2026.md` | 110206 | `copies/agro-veto/bcpst/chimie/2026/claude-code.md` |
| `copies/agro-veto_bcpst_humanites_2026.md` | 62580 | `copies/agro-veto/bcpst/humanites/2026/claude-code.md` |
| `copies/agro-veto_bcpst_maths_2026.md` | 88680 | `copies/agro-veto/bcpst/maths/2026/claude-code.md` |
| `copies/agro-veto_bcpst_modelisation-mathematique-et-informatique_2026.md` | 140590 | `copies/agro-veto/bcpst/modelisation-mathematique-et-informatique/2026/claude-code.md` |
| `copies/agro-veto_bcpst_physique_2026.md` | 95310 | `copies/agro-veto/bcpst/physique/2026/claude-code.md` |
| `copies/agro-veto_bcpst_svt_2026.md` | 135061 | `copies/agro-veto/bcpst/svt/2026/claude-code.md` |
| `copies/agro-veto_tb_algorithmique-et-informatique_2026.md` | 55615 | `copies/agro-veto/tb/algorithmique-et-informatique/2026/claude-code.md` |
| `copies/agro-veto_tb_biotechnologies_2026.md` | 137797 | `copies/agro-veto/tb/biotechnologies/2026/claude-code.md` |
| `copies/agro-veto_tb_composition-francaise_2026.md` | 60019 | `copies/agro-veto/tb/composition-francaise/2026/claude-code.md` |
| `copies/agro-veto_tb_methodes-de-calcul-et-raisonnement_2026.md` | 69563 | `copies/agro-veto/tb/methodes-de-calcul-et-raisonnement/2026/claude-code.md` |
| `copies/agro-veto_tb_physique-chimie_2026.md` | 98812 | `copies/agro-veto/tb/physique-chimie/2026/claude-code.md` |
| `copies/agro-veto_tb_svt_2026.md` | 131465 | `copies/agro-veto/tb/svt/2026/claude-code.md` |
| `copies/ats_ats_francais_2026.md` | 70642 | `copies/ats/ats/francais/2026/claude-code.md` |
| `copies/ats_ats_genie-civil_2026.md` | 134979 | `copies/ats/ats/genie-civil/2026/claude-code.md` |
| `copies/ats_ats_maths_2026.md` | 96280 | `copies/ats/ats/maths/2026/claude-code.md` |
| `copies/ats_ats_physique_2026.md` | 104061 | `copies/ats/ats/physique/2026/claude-code.md` |
| `copies/ats_ats_sciences-industrielles_2026.md` | 111149 | `copies/ats/ats/sciences-industrielles/2026/claude-code.md` |
| `copies/banque-pt_pt_francais-a_2026.md` | 18854 | `copies/banque-pt/pt/francais-a/2026/claude-code.md` |
| `copies/banque-pt_pt_francais-b_2026.md` | 65714 | `copies/banque-pt/pt/francais-b/2026/claude-code.md` |
| `copies/banque-pt_pt_informatique-et-modelisation_2026.md` | 64365 | `copies/banque-pt/pt/informatique-et-modelisation/2026/claude-code.md` |
| `copies/banque-pt_pt_maths-a_2026.md` | 59992 | `copies/banque-pt/pt/maths-a/2026/claude-code.md` |
| `copies/banque-pt_pt_maths-b_2026.md` | 57291 | `copies/banque-pt/pt/maths-b/2026/claude-code.md` |
| `copies/banque-pt_pt_maths-c_2026.md` | 53138 | `copies/banque-pt/pt/maths-c/2026/claude-code.md` |
| `copies/banque-pt_pt_physique-a_2026.md` | 110792 | `copies/banque-pt/pt/physique-a/2026/claude-code.md` |
| `copies/banque-pt_pt_physique-b---chimie_2026.md` | 40514 | `copies/banque-pt/pt/physique-b---chimie/2026/claude-code.md` |
| `copies/banque-pt_pt_physique-b---thermodynamique_2026.md` | 54127 | `copies/banque-pt/pt/physique-b---thermodynamique/2026/claude-code.md` |
| `copies/banque-pt_pt_sciences-industrielles-a_2026.md` | 104475 | `copies/banque-pt/pt/sciences-industrielles-a/2026/claude-code.md` |
| `copies/banque-pt_pt_sciences-industrielles-b_2026.md` | 92573 | `copies/banque-pt/pt/sciences-industrielles-b/2026/claude-code.md` |
| `copies/banque-pt_pt_sciences-industrielles-c_2026.md` | 113235 | `copies/banque-pt/pt/sciences-industrielles-c/2026/claude-code.md` |
| `copies/ccinp_mp-mpi-pc-psi-tpc-tsi_francais-philosophie_2026.md` | 32281 | `copies/ccinp/mp/francais-philosophie/2026/claude-code.md` |
| `copies/ccinp_mp_informatique_2026.md` | 92787 | `copies/ccinp/mp/informatique/2026/claude-code.md` |
| `copies/ccinp_mp_maths-1_2026.md` | 60285 | `copies/ccinp/mp/maths-1/2026/claude-code.md` |
| `copies/ccinp_mp_maths-2_2026.md` | 54803 | `copies/ccinp/mp/maths-2/2026/claude-code.md` |
| `copies/ccinp_mp_physique-chimie_2026.md` | 97225 | `copies/ccinp/mp/physique-chimie/2026/claude-code.md` |
| `copies/ccinp_mp_physique_2026.md` | 102726 | `copies/ccinp/mp/physique/2026/claude-code.md` |
| `copies/ccinp_mp_sciences-industrielles_2026.md` | 94732 | `copies/ccinp/mp/sciences-industrielles/2026/claude-code.md` |
| `copies/ccinp_mpi_informatique_2026.md` | 99087 | `copies/ccinp/mpi/informatique/2026/claude-code.md` |
| `copies/ccinp_mpi_maths-1_2026.md` | 58995 | `copies/ccinp/mpi/maths-1/2026/claude-code.md` |
| `copies/ccinp_mpi_maths-2_2026.md` | 51661 | `copies/ccinp/mpi/maths-2/2026/claude-code.md` |
| `copies/ccinp_mpi_physique-chimie_2026.md` | 80589 | `copies/ccinp/mpi/physique-chimie/2026/claude-code.md` |
| `copies/ccinp_pc_chimie_2026.md` | 131464 | `copies/ccinp/pc/chimie/2026/claude-code.md` |
| `copies/ccinp_pc_informatique_2026.md` | 68798 | `copies/ccinp/pc/informatique/2026/claude-code.md` |
| `copies/ccinp_pc_maths_2026.md` | 77624 | `copies/ccinp/pc/maths/2026/claude-code.md` |
| `copies/ccinp_pc_modelisation-de-systemes-physiques-ou-chimiques_2026.md` | 87982 | `copies/ccinp/pc/modelisation-de-systemes-physiques-ou-chimiques/2026/claude-code.md` |
| `copies/ccinp_pc_physique_2026.md` | 83417 | `copies/ccinp/pc/physique/2026/claude-code.md` |
| `copies/ccinp_psi_informatique_2026.md` | 83566 | `copies/ccinp/psi/informatique/2026/claude-code.md` |
| `copies/ccinp_psi_maths_2026.md` | 91756 | `copies/ccinp/psi/maths/2026/claude-code.md` |
| `copies/ccinp_psi_modelisation-et-ingenierie-numerique_2026.md` | 95375 | `copies/ccinp/psi/modelisation-et-ingenierie-numerique/2026/claude-code.md` |
| `copies/ccinp_psi_physique-chimie_2026.md` | 82067 | `copies/ccinp/psi/physique-chimie/2026/claude-code.md` |
| `copies/ccinp_psi_sciences-industrielles_2026.md` | 102147 | `copies/ccinp/psi/sciences-industrielles/2026/claude-code.md` |
| `copies/ccinp_tpc_chimie_2026.md` | 78334 | `copies/ccinp/tpc/chimie/2026/claude-code.md` |
| `copies/ccinp_tpc_informatique_2026.md` | 61941 | `copies/ccinp/tpc/informatique/2026/claude-code.md` |
| `copies/ccinp_tpc_maths_2026.md` | 93761 | `copies/ccinp/tpc/maths/2026/claude-code.md` |
| `copies/ccinp_tpc_modelisation-de-systemes-physiques-ou-chimiques_2026.md` | 88272 | `copies/ccinp/tpc/modelisation-de-systemes-physiques-ou-chimiques/2026/claude-code.md` |
| `copies/ccinp_tpc_physique_2026.md` | 82210 | `copies/ccinp/tpc/physique/2026/claude-code.md` |
| `copies/ccinp_tsi_informatique_2026.md` | 62826 | `copies/ccinp/tsi/informatique/2026/claude-code.md` |
| `copies/ccinp_tsi_maths_2026.md` | 110504 | `copies/ccinp/tsi/maths/2026/claude-code.md` |
| `copies/ccinp_tsi_modelisation_2026.md` | 126182 | `copies/ccinp/tsi/modelisation/2026/claude-code.md` |
| `copies/ccinp_tsi_physique-chimie_2026.md` | 107244 | `copies/ccinp/tsi/physique-chimie/2026/claude-code.md` |
| `copies/ccinp_tsi_sciences-industrielles_2026.md` | 100995 | `copies/ccinp/tsi/sciences-industrielles/2026/claude-code.md` |
| `copies/centrale-supelec_mp-mpi-pc-psi_redaction_2026.md` | 24510 | `copies/centrale-supelec/mp/redaction/2026/claude-code.md` |
| `copies/centrale-supelec_mp-mpi_maths-1_2026.md` | 110283 | `copies/centrale-supelec/mp/maths-1/2026/claude-code.md` |
| `copies/centrale-supelec_mp-mpi_maths-2_2026.md` | 83675 | `copies/centrale-supelec/mp/maths-2/2026/claude-code.md` |
| `copies/centrale-supelec_mp_informatique_2026.md` | 113035 | `copies/centrale-supelec/mp/informatique/2026/claude-code.md` |
| `copies/centrale-supelec_mp_physique-chimie-1_2026.md` | 101432 | `copies/centrale-supelec/mp/physique-chimie-1/2026/claude-code.md` |
| `copies/centrale-supelec_mp_physique-chimie-2_2026.md` | 98161 | `copies/centrale-supelec/mp/physique-chimie-2/2026/claude-code.md` |
| `copies/centrale-supelec_mp_sciences-industrielles_2026.md` | 91995 | `copies/centrale-supelec/mp/sciences-industrielles/2026/claude-code.md` |
| `copies/centrale-supelec_mpi_informatique_2026.md` | 106400 | `copies/centrale-supelec/mpi/informatique/2026/claude-code.md` |
| `copies/centrale-supelec_mpi_physique-chimie-1_2026.md` | 103569 | `copies/centrale-supelec/mpi/physique-chimie-1/2026/claude-code.md` |
| `copies/centrale-supelec_mpi_physique-chimie-2_2026.md` | 80983 | `copies/centrale-supelec/mpi/physique-chimie-2/2026/claude-code.md` |
| `copies/centrale-supelec_pc_chimie_2026.md` | 113048 | `copies/centrale-supelec/pc/chimie/2026/claude-code.md` |
| `copies/centrale-supelec_pc_maths-1_2026.md` | 84548 | `copies/centrale-supelec/pc/maths-1/2026/claude-code.md` |
| `copies/centrale-supelec_pc_maths-2_2026.md` | 92007 | `copies/centrale-supelec/pc/maths-2/2026/claude-code.md` |
| `copies/centrale-supelec_pc_physique-1_2026.md` | 104154 | `copies/centrale-supelec/pc/physique-1/2026/claude-code.md` |
| `copies/centrale-supelec_pc_physique-2_2026.md` | 100295 | `copies/centrale-supelec/pc/physique-2/2026/claude-code.md` |
| `copies/centrale-supelec_psi_maths-1_2026.md` | 98615 | `copies/centrale-supelec/psi/maths-1/2026/claude-code.md` |
| `copies/centrale-supelec_psi_maths-2_2026.md` | 92818 | `copies/centrale-supelec/psi/maths-2/2026/claude-code.md` |
| `copies/centrale-supelec_psi_physique-chimie-1_2026.md` | 95553 | `copies/centrale-supelec/psi/physique-chimie-1/2026/claude-code.md` |
| `copies/centrale-supelec_psi_physique-chimie-2_2026.md` | 96329 | `copies/centrale-supelec/psi/physique-chimie-2/2026/claude-code.md` |
| `copies/centrale-supelec_psi_sciences-industrielles_2026.md` | 80713 | `copies/centrale-supelec/psi/sciences-industrielles/2026/claude-code.md` |
| `copies/centrale-supelec_tsi_maths-1_2026.md` | 133948 | `copies/centrale-supelec/tsi/maths-1/2026/claude-code.md` |
| `copies/centrale-supelec_tsi_maths-2_2026.md` | 90926 | `copies/centrale-supelec/tsi/maths-2/2026/claude-code.md` |
| `copies/centrale-supelec_tsi_physique-chimie-1_2026.md` | 92415 | `copies/centrale-supelec/tsi/physique-chimie-1/2026/claude-code.md` |
| `copies/centrale-supelec_tsi_physique-chimie-2_2026.md` | 82356 | `copies/centrale-supelec/tsi/physique-chimie-2/2026/claude-code.md` |
| `copies/centrale-supelec_tsi_redaction_2026.md` | 24425 | `copies/centrale-supelec/tsi/redaction/2026/claude-code.md` |
| `copies/centrale-supelec_tsi_sciences-industrielles_2026.md` | 99693 | `copies/centrale-supelec/tsi/sciences-industrielles/2026/claude-code.md` |
| `copies/e3a-polytech_mp_maths_2026.md` | 60435 | `copies/e3a-polytech/mp/maths/2026/claude-code.md` |
| `copies/e3a-polytech_mp_physique-chimie_2026.md` | 52454 | `copies/e3a-polytech/mp/physique-chimie/2026/claude-code.md` |
| `copies/e3a-polytech_mpi_maths_2026.md` | 68199 | `copies/e3a-polytech/mpi/maths/2026/claude-code.md` |
| `copies/e3a-polytech_mpi_physique-chimie_2026.md` | 58438 | `copies/e3a-polytech/mpi/physique-chimie/2026/claude-code.md` |
| `copies/e3a-polytech_pc_maths_2026.md` | 47606 | `copies/e3a-polytech/pc/maths/2026/claude-code.md` |
| `copies/e3a-polytech_pc_physique-chimie_2026.md` | 71582 | `copies/e3a-polytech/pc/physique-chimie/2026/claude-code.md` |
| `copies/e3a-polytech_psi_maths_2026.md` | 65118 | `copies/e3a-polytech/psi/maths/2026/claude-code.md` |
| `copies/e3a-polytech_psi_physique-chimie_2026.md` | 71324 | `copies/e3a-polytech/psi/physique-chimie/2026/claude-code.md` |
| `copies/g2e_bcpst_biologie_2026.md` | 159405 | `copies/g2e/bcpst/biologie/2026/claude-code.md` |
| `copies/g2e_bcpst_chimie_2026.md` | 89810 | `copies/g2e/bcpst/chimie/2026/claude-code.md` |
| `copies/g2e_bcpst_composition-francaise_2026.md` | 58236 | `copies/g2e/bcpst/composition-francaise/2026/claude-code.md` |
| `copies/g2e_bcpst_geologie_2026.md` | 132635 | `copies/g2e/bcpst/geologie/2026/claude-code.md` |
| `copies/g2e_bcpst_maths_2026.md` | 92178 | `copies/g2e/bcpst/maths/2026/claude-code.md` |
| `copies/g2e_bcpst_physique_2026.md` | 92950 | `copies/g2e/bcpst/physique/2026/claude-code.md` |
| `copies/mines-ponts_mp-mpi-pc-psi_francais_2026.md` | 68386 | `copies/mines-ponts/mp/francais/2026/claude-code.md` |
| `copies/mines-ponts_mp-mpi-pc-psi_langue-vivante_2026.md` | 69173 | `copies/mines-ponts/mp/langue-vivante/2026/claude-code.md` |
| `copies/mines-ponts_mp-pc-psi_informatique-commune_2026.md` | 47404 | `copies/mines-ponts/mp/informatique-commune/2026/claude-code.md` |
| `copies/mines-ponts_mp_chimie_2026.md` | 85183 | `copies/mines-ponts/mp/chimie/2026/claude-code.md` |
| `copies/mines-ponts_mp_informatique_2026.md` | 103566 | `copies/mines-ponts/mp/informatique/2026/claude-code.md` |
| `copies/mines-ponts_mp_maths-1_2026.md` | 82812 | `copies/mines-ponts/mp/maths-1/2026/claude-code.md` |
| `copies/mines-ponts_mp_maths-2_2026.md` | 94360 | `copies/mines-ponts/mp/maths-2/2026/claude-code.md` |
| `copies/mines-ponts_mp_physique-1_2026.md` | 72953 | `copies/mines-ponts/mp/physique-1/2026/claude-code.md` |
| `copies/mines-ponts_mp_physique-2_2026.md` | 76688 | `copies/mines-ponts/mp/physique-2/2026/claude-code.md` |
| `copies/mines-ponts_mp_sciences-industrielles_2026.md` | 73212 | `copies/mines-ponts/mp/sciences-industrielles/2026/claude-code.md` |
| `copies/mines-ponts_mpi_informatique-1_2026.md` | 108115 | `copies/mines-ponts/mpi/informatique-1/2026/claude-code.md` |
| `copies/mines-ponts_mpi_informatique-2_2026.md` | 115555 | `copies/mines-ponts/mpi/informatique-2/2026/claude-code.md` |
| `copies/mines-ponts_mpi_maths-1_2026.md` | 82144 | `copies/mines-ponts/mpi/maths-1/2026/claude-code.md` |
| `copies/mines-ponts_mpi_maths-2_2026.md` | 84827 | `copies/mines-ponts/mpi/maths-2/2026/claude-code.md` |
| `copies/mines-ponts_mpi_physique-1_2026.md` | 99303 | `copies/mines-ponts/mpi/physique-1/2026/claude-code.md` |
| `copies/mines-ponts_mpi_physique-2_2026.md` | 68000 | `copies/mines-ponts/mpi/physique-2/2026/claude-code.md` |
| `copies/mines-ponts_pc_chimie_2026.md` | 166255 | `copies/mines-ponts/pc/chimie/2026/claude-code.md` |
| `copies/mines-ponts_pc_maths-1_2026.md` | 91240 | `copies/mines-ponts/pc/maths-1/2026/claude-code.md` |
| `copies/mines-ponts_pc_maths-2_2026.md` | 68343 | `copies/mines-ponts/pc/maths-2/2026/claude-code.md` |
| `copies/mines-ponts_pc_physique-1_2026.md` | 85967 | `copies/mines-ponts/pc/physique-1/2026/claude-code.md` |
| `copies/mines-ponts_pc_physique-2_2026.md` | 93129 | `copies/mines-ponts/pc/physique-2/2026/claude-code.md` |
| `copies/mines-ponts_psi_chimie_2026.md` | 86943 | `copies/mines-ponts/psi/chimie/2026/claude-code.md` |
| `copies/mines-ponts_psi_maths-1_2026.md` | 79094 | `copies/mines-ponts/psi/maths-1/2026/claude-code.md` |
| `copies/mines-ponts_psi_maths-2_2026.md` | 76925 | `copies/mines-ponts/psi/maths-2/2026/claude-code.md` |
| `copies/mines-ponts_psi_physique-1_2026.md` | 87259 | `copies/mines-ponts/psi/physique-1/2026/claude-code.md` |
| `copies/mines-ponts_psi_physique-2_2026.md` | 94462 | `copies/mines-ponts/psi/physique-2/2026/claude-code.md` |
| `copies/mines-ponts_psi_sciences-industrielles_2026.md` | 99945 | `copies/mines-ponts/psi/sciences-industrielles/2026/claude-code.md` |
| `copies/x-ens_mp-pc-psi_informatique-b_2026.md` | 28783 | `copies/x-ens/mp/informatique-b/2026/opus.md` |
| `copies/x-ens_mp_informatique-a_2026.md` | 36736 | `copies/x-ens/mp/informatique-a/2026/opus.md` |
| `copies/x-ens_mp_physique_2026.md` | 44803 | `copies/x-ens/mp/physique/2026/opus.md` |
| `copies/x-ens_mpi_informatique-c_2026.md` | 48556 | `copies/x-ens/mpi/informatique-c/2026/opus.md` |
| `copies/x-ens_mpi_physique-mpi_2026.md` | 32471 | `copies/x-ens/mpi/physique-mpi/2026/opus.md` |
| `copies/x-ens_pc_chimie-a_2026.md` | 66510 | `copies/x-ens/pc/chimie-a/2026/claude-code.md` |
| `copies/x-ens_pc_maths-pc_2026.md` | 55173 | `copies/x-ens/pc/maths-pc/2026/claude-code.md` |
| `copies/x-ens_pc_physique-b_2026.md` | 43860 | `copies/x-ens/pc/physique-b/2026/claude-code.md` |
| `copies/x_mp_maths-b_2026.md` | 42927 | `copies/x/mp/maths-b/2026/opus.md` |
| `copies/x_mp_physique-et-si_2026.md` | 48792 | `copies/x/mp/physique-et-si/2026/opus.md` |
| `copies/x_pc_physique-a_2026.md` | 44335 | `copies/x/pc/physique-a/2026/claude-code.md` |

## Échantillons relus après envoi

| Clé | Octets | MD5 |
|---|---:|---|
| `copies/mines-ponts_mp_maths-1_2026.md` | 82812 | `45b1c773b7afd0dcad3832c0c5a559ae` |
| `copies/banque-pt_pt_francais-a_2026.md` | 18854 | `ad61e5853cad7a180f2bdd30f8445789` |
| `copies/x-ens_mp-pc-psi_informatique-b_2026.md` | 28783 | `9598212e9d68ea0df9db1a3c3a736a9b` |
| `copies/agro-veto_bcpst_biologie_2026.md` | 59725 | `eb7ee4e73b975b27a6f3c7460e5c64fe` |

Contrôle inchangé : `annales/x-ens/mp/maths-a/2025/rapport.md`, 8828 octets, ETag `b8051574072c699e23379e88e3d966f0` avant et après le lot.

## Reste après ce lot

Relevé R2 du préfixe `copies/` : 606 clés (467 avant, plus 139). PDF plats sans Markdown : **0**. PDF plats avec Markdown : 142 (139 créés et 3 démos déjà présentes).

Les sujets d'annales étaient déjà à 0 (lot du 2026-10-05). Ce passage n'ouvre pas `annales/`.
