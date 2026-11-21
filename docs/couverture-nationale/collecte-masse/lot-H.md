# Lot H — autres secteurs (collecte de masse 2015–2026)

Session du 21 novembre 2026. Fichier de données : `lot-H.tsv` (229 lignes, 20 colonnes vérifiées).
Les PDF n'ont pas été committés : URL, pages, sha256 et début de page de garde sont dans le TSV
(téléchargement et vérification par `scripts/collecter_manifeste.py`, agent identifié, robots.txt respecté).

## Comptes par statut

trouve 86 · trouve_non_verifie 32 · absent 68 · non_applicable 20 · bloque 9 · douteux 9 · non_publie 4 · lien_seulement 1.

## Périmètre réellement couvert

- **Comptabilité (solide)** : docuthèque officielle du SIEC (Maison des examens).
  Rapports du jury DCG 2017–2025, DSCG 2017–2022, 2024, 2025 ; DEC : 19 rapports (mai 2017 → mai 2026) et
  30 sujets (déontologie + révision, mai 2018 → novembre 2025). Les 63 PDF ont été téléchargés ; la page de garde
  confirme la session de chacun.
- **Santé** : internat de pharmacie et d'odontologie (CNG), ECN 2016–2024, EVC, psychomotricité (Sorbonne).
  Voies sans écrit national (IFSI, orthophonie, orthoptie, audioprothèse, ergothérapie, manip radio, kiné,
  puériculture, DE sociaux, BPJEPS/DEJEPS) : `non_applicable` avec citation Onisep.
- **Journalisme** : CFJ (annales 2020–2024 en PDF), CUEJ, ESJ Lille, IJBA, IPJ, Celsa, EJCAM consultés.
- **MAF/MOF** : deux sujets boulangerie (MAF 2023, MOF 2018) ; WorldSkills (référentiels seulement, pas de sujets).
- **Langues** : trois sujets d'exemple déjà au registre (DELF A1 2022, DALF C1 2022, TCF 2022).

## Hôtes bloqués ou injoignables

- `enseignementsup-recherche.gouv.fr` (pages) : défi Cloudflare ; seuls des PDF directs répondent. Touche DCG/DSCG (sujets) et IFSI/PACES.
- `eduscol.education.fr`, `education.gouv.fr` : 403 / Cloudflare. Non contourné.
- `crcf.expert-comptable.com`, `ciep.fr`, `tcf-fei.fr`, `siec.education.fr` (sous-domaine `www`) : injoignables via le proxy.
- `france-education-international.fr` : pages d'exemples derrière un anti-robot (même pour le lecteur web) ; quelques PDF `/document/` répondent.
- `cpnej.fr` (échec TLS), `concoursjournalisme.fr` (connexion et frais), hôte académique de Versailles (MAF table/primeur).

## Ce qui reste à faire

- **Sujets DCG et DSCG** (UE 1 à 13) et leurs éléments de corrigé : probablement chez le CRCF ; à relever depuis un poste autorisé.
- **Journalisme** : EPJT, IFP, EJT, Lannion, Nice, Sciences Po, Cergy, EJDG, Lorraine, ainsi que ENAC, ENSM et certificats maritimes ne sont **pas cherchés** :
  leurs lignes `absent` portent la mention « NON CHERCHÉ » et ne prouvent rien.
- Écrits locaux 2015–2018 (orthophonie, ergothérapie, IFSI…) : une ligne `absent` par voie, sans inventaire par institut.
- DELF/DALF/TCF : seuls les exemples existent ; reprendre les listes d'exemples A1–C2 par un accès autorisé.
- Notariat, expertise (hors DEC), DEJEPS/BPJEPS en certification, EDN/ECOS : peu ou pas couverts (EDN/ECOS `absent`, page sans sujet).

## Doutes

- Internat pharmacie/odontologie : PDF « scan sans texte » ; sessions et corrigés (réponses dans le même PDF) non confirmés, donc `trouve_non_verifie`.
- ECN 2016 : fichier daté du 30/11/2017, `douteux`.
- Psychomotricité Sorbonne : les « sujets » 2024–2026 sont des notices de 3–4 pages (`douteux`).
- EVC : souvent des ZIP non ouverts. IFCS Nantes : URL du registre en 404.
- `deja_sur_site` est `inconnu` presque partout : le croisement avec le dépôt public n'a été fait que pour DELF/DALF/TCF.
- Le script classe `trouve` tout PDF lisible : j'ai rétrogradé en `trouve_non_verifie` les lignes dont la page de garde ne porte pas la session.
