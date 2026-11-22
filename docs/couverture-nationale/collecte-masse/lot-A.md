# Lot A — scolaire national : rapport de collecte

Session du 2026-11-21, branche `donnees/collecte-masse-lot-A`. Fichier de sortie : `lot-A.tsv`
(2 558 lignes après la réintégration du 22 novembre 2026, 20 colonnes). Le lot
n'est pas terminé. Les hôtes autres que les PDF du ministère, et la plupart des
sessions 2015 à 2017, restent ouverts.

## Réintégration du 22 novembre 2026

Les 1 661 lignes `bloque` dont `page_consultee` valait `https://www.education.gouv.fr/`
ont été remplacées par les rendus `recup-manuelle/lot-01` à `lot-17`. 163 pièces
(options, jour 2, dictée, rédaction) ont été insérées à la suite de leur ligne principale.

`collecter_manifeste.py --dossier-local` a revérifié 511 lignes `trouve` sur 487 PDF
téléchargés par curl simple depuis `www.education.gouv.fr` et
`eduscol.education.gouv.fr`. L'empreinte sha256 et le nombre de pages étaient ceux du
rendu. Aucune de ces lignes n'est repassée en `bloque`. La liste manuelle ne garde, pour
cette reprise, que 4 `incomplet`, 1 `douteux` et 1 `bloque`.

485 sujets nouveaux sont au registre, fichiers `banques_donnees/bac_dnb_2018.py` à
`bac_dnb_2026.py`, en lien seulement. Deux URL de mathématiques du DNB 2026 y étaient
déjà. Les PDF restent sur le site du ministère.

## Hôtes bloqués le 21 novembre 2026 (aucun contournement tenté)

| Hôte | Constat | Conséquence |
|---|---|---|
| `www.education.gouv.fr` | HTTP 403, page « Attention Required! \| Cloudflare » (défi), `robots.txt` seul accessible | tous les sujets et corrigés officiels DNB, bac général, bac technologique (hors STI2D/STD2A), CFG : `bloque` |
| `eduscol.education.gouv.fr` (et `eduscol.education.fr`, qui y redirige) | même défi Cloudflare | Annales du bac Éduscol : `bloque` |
| `www.legifrance.gouv.fr` | 403 Cloudflare | non utilisé |
| `cyclades.education.gouv.fr`, `www.cfg.education.gouv.fr`, `bia.education.gouv.fr` | connexion coupée / sans réponse | non utilisés |

Ce sont des états de ce poste le 2026-11-21, pas des preuves que les documents n'existent pas.

## Pages consultées (accessibles)

- `sti.eduscol.education.fr` (Éduscol STI, `robots.txt` respecté, une requête toutes les 10 s) : `/bia`, `/bimer`,
  listes de formation BIA/BIMer (pages 0 à 2), `/concours_examens/formation/49096`, pages de session BIA 2019–2025
  et BIMer 2021–2022, 21 pages de session bac STI2D/STD2A (nœuds 4854… 19060) et une fiche d'épreuve par session,
  `/rest/rest-sujets-prod.json` (flux de la page publique « Sujets d'examen et de concours »).
- `www.apmep.fr` (tiers, `robots.txt` respecté, ≥ 1 s entre requêtes) : index des annales du brevet, du bac général
  et technologique, une page par année 2015–2026. **Source de corrigés tiers seulement.**

## Ce qui est établi

- **BIA** (Éduscol STI, officiel) : sujets obligatoires 2019 à 2025 ouverts et vérifiés par page de garde (pypdf),
  sha256 consigné ; corrigés officiels 2019–2025, avec réserves (voir le TSV) ; facultatif d'anglais 2019–2025 listé
  (liens non ouverts sauf 2025 déjà au dépôt). **Un « corrigé BIA 2019 » est en réalité un document CAEA** (`douteux`).
  2015–2018 et 2026 : absents de la liste officielle consultée.
- **BIMer** : annales 2021 et 2022 seulement, sous forme d'images (statut `incomplet`) ; 2023–2026 absents des deux
  pages de liste. BIMer créé en 2020 (arrêté du 21 septembre 2020).
- **Bac STI2D / STD2A 2015–2026** (Éduscol STI) : fiches de session et d'épreuves listées ; 1 PDF vérifié par session
  (`incomplet` : les autres pièces/zones ne sont pas ouvertes). 2020 : aucune page de session (`non_applicable`,
  hypothèse sanitaire à confirmer).
- **Mathématiques DNB (séries générale et professionnelle), bac général (spécialité/S) et bac technologique
  (STMG, ST2S, STL, STI2D, STD2A…) 2015–2026** : 563 lignes de corrigés tiers APMEP issues des tableaux de leurs pages.
  Vérification sur un échantillon de 58 corrigés (1 sur 9) : **53 conformes, 5 dont la page de garde ne mentionne pas
  de corrigé** (probablement le sujet sous un nom de fichier « Corrige_… ») ; ces 5 sont `douteux`. Le taux de 9 %
  d'erreurs d'étiquetage de l'échantillon vaut avertissement pour les 538 liens `trouve_non_verifie`.
  Les sujets de ces mêmes lignes sont `bloque` (source officielle inaccessible ; le miroir APMEP est cité en remarque
  mais **n'est pas retenu comme source**).
- Les épreuves de français, histoire-géographie, sciences, philosophie, spécialités autres que maths, séries
  technologiques hors maths, CFG : une ligne par (session, épreuve) en `bloque`, sans zone ni détail.

## Comptes par statut (2395 lignes)

- `bloque` : 1666
- `trouve_non_verifie` : 538
- `absent` : 100
- `trouve` : 62
- `incomplet` : 22
- `douteux` : 6
- `non_applicable` : 1

Par type et statut : corrige_officiel/absent 2, corrige_officiel/bloque 833, corrige_officiel/douteux 1, corrige_officiel/trouve 6, corrige_officiel/trouve_non_verifie 6, corrige_tiers/absent 82, corrige_tiers/douteux 5, corrige_tiers/trouve 49, corrige_tiers/trouve_non_verifie 427, sujet/absent 16, sujet/bloque 833, sujet/incomplet 22, sujet/non_applicable 1, sujet/trouve 7, sujet/trouve_non_verifie 105.
Empreintes sha256 distinctes consignées : 88. Aucun PDF n'est committé.

## À faire

1. Réessayer `education.gouv.fr` / Éduscol depuis un poste non filtré, ou par le propriétaire qui peut ouvrir ces pages
   (aucun contournement ne sera tenté par la session). Les sujets 2026 déjà au registre portent des URL
   `education.gouv.fr/sites/default/files/document/…` (cf. `src/bellecopie/corpus/banques_donnees/dnb_2026.py`) : non revérifiables ici.
2. Pistes officielles alternatives non explorées : sites d'académies (par exemple `pedagogie.ac-strasbourg.fr` pour le CFG,
   cité au dépôt public pour 2023), ministère de l'Agriculture pour le STAV.
3. Détail par zone/jour pour les lignes agrégées (« toutes zones »), liste complète des spécialités et séries pré-2021.
4. Ouvrir les PDF restants de STI2D/STD2A (autres zones, corrigés) et le facultatif BIA 2019–2024.
5. BIA : confirmer l'absence 2015–2018 hors de la liste Éduscol STI (archives).
6. DNB 2020 et bac 2020 : établir par source officielle quelles sessions écrites ont été tenues.

## Doutes

- Les libellés « zone » des lignes APMEP reprennent la première cellule du tableau APMEP ; la série
  (générale/professionnelle, STMG/ST2S/STL…) est déduite du libellé et du nom de fichier.
- `deja_sur_site` : `oui` seulement pour les paires publiques recoupées par slug du dépôt public
  (bac général HLP 2026, bac techno philosophie 2026, BIA facultatif anglais 2025, BIMer 2022, CFG maths 2023) ;
  les DNB mathématiques 2026 sont `inconnu` (la zone n'est pas précisée dans le dépôt) ; le reste `non` sous réserve
  du registre complet.
- Aucune mention d'exhaustivité n'est faite : `absent` signifie « non vu sur la page citée ».
