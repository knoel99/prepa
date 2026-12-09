# Revue — BCE B/L — Sciences sociales B/L (Audencia-ESSEC-HEC) 2025

Relecture des deux corrigés produits (`corrige-brut_…md`, `corrige-guide_…md`) contre la source
(`data/sources/annales/bce_b-l_sciences-sociales-b-l-audencia-essec-hec_2025/`) et la doctrine
(`docs/CORRIGES.md`, section « Épreuves rédactionnelles »). Aucun `meta.json` n’a été produit (hors
périmètre demandé).

## Source

- `sujet.txt` (183 octets, 7 lignes) : lu en entier. Il ne contient que l’en-tête administratif
  « Code sujet : 286 » et le pied « IMPRIMERIE NATIONALE – 25 1180 – D’après documents fournis ».
  **Aucune question de dissertation, aucun dossier documentaire, aucune consigne** (date, durée,
  documents autorisés, calculatrice) n’y figure : l’extraction textuelle du PDF a échoué. Les
  `sujet.txt` des sessions 2020 à 2024 de la même épreuve, lus en lecture, sont dans le même état
  (183 octets, en-tête seul) ; celui de la session 2026 (1 279 octets) contient en revanche la
  question complète.
- `sujet.pdf` (environ 302 Ko) : fichier binaire, non lisible avec les outils de lecture de
  fichiers seuls (lecture refusée : « Binary files are not supported »), sans OCR disponible dans le
  périmètre autorisé (lecture/écriture de fichiers uniquement).
- Métadonnées lues en lecture seule dans le catalogue du corpus
  (`src/bellecopie/corpus/banques_donnees/bce_archives_2025.py`) : épreuve « BCE », filière « B/L »,
  matière « Sciences sociales B/L (Audencia-ESSEC-HEC) », année 2025, sujet
  `https://www.concours-bce.com/sites/default/files/2025-04/286.pdf`, document de corrigé/rapport
  `https://www.concours-bce.com/sites/default/files/2025-09/286%20-%20Sciences%20sociales%20BL%202025.pdf`
  (non lisibles en local, ce sont des URL externes).
- **Conséquence, appliquée selon la règle « n’inventer rien »** : le libellé de la dissertation 2025
  et son dossier ne sont ni cités ni reconstruits. Le pied « D’après documents fournis » permet
  seulement de conclure à la nature de l’épreuve : dissertation de sciences sociales **avec dossier
  documentaire** (épreuve rédactionnelle, gabarit rédactionnel, sans `### Q`). Les corrigés donnent
  la méthode complète de cette épreuve, qui est la réponse déductible de la source ; la limite est
  signalée ici et dans la présentation des deux fichiers.

## Contrôles effectués

- **En-tête et mentions.** Titre `# BCE B/L — Sciences sociales B/L (Audencia-ESSEC-HEC) 2025 · Corrigé` (brut) / `· Corrigé guidé` (guide), suivi de la ligne en italique `*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*` et de la signature `**Rédaction** · mistral-large-4 high · vitesse non renseignée`. Conforme.
- **Sections obligatoires.** `## Présentation du sujet` et `## Bilan` présents dans le brut et dans le guide. Conforme.
- **Gabarit rédactionnel (brut).** Pas de questions numérotées (`### Q`), pas de titre `##` dans le corps au-delà des deux sections obligatoires, pas de copie rédigée sur un sujet non lisible (aucun libellé inventé), pas de ligne `**Problématique** : …` fictive, zéro bloc d'encadré pédagogique (`[!INDICATION]` etc.) dans le brut. Conforme.
- **Gabarit rédactionnel (guide).** `## Présentation du sujet`, `## Analyse du sujet`, `## Problématique`, `## Plan détaillé` avec trois `### Partie` (chacune avec indications graduées puis `#### Solution` en puces gras `**I.1 — …**` et transition), `## Références et exemples` (tableau), `## Introduction et conclusion rédigées`, `## Pièges à éviter` (`[!PIEGE]` × 4, `[!JURY]` × 1), `## Bilan`. Chaque `#### Solution` est précédée d’au moins une `> [!INDICATION]` graduée ; aucune indication ne livre une problématique ou un plan figés. Rappels de cours présents (« Rappel de cours — la dissertation de sciences sociales “d’après documents fournis” », « Compléments de cours — lire un dossier documentaire », « Compléments de cours — construire une démonstration de dissertation »). Conforme.
- **Taille.** Brut ≈ 5,9 Ko ; guide ≈ 16,0 Ko ; ratio ≈ 2,7 (≥ 1,2 demandé). Conforme.
- **Références.** Tableau du guide limité à un réservoir de références vérifiables du programme ENS B/L, avec auteur, titre et date exacts (Durkheim 1893, Weber 1905, Mauss 1923-1924, Marx 1867, Polanyi 1944, Elias 1939, Bourdieu 1997, Granovetter 1985, Smith 1776, Keynes 1936) ; aucune n’est attribuée au dossier 2025 (non lisible) ; aucune citation entre guillemets attribuée à un auteur. Conforme.
- **Bloc [!JURY].** Le document de corrigé/rapport 2025 indexé dans le catalogue n’étant pas lisible en local, le bloc s’appuie sur les exigences générales des rapports BCE des épreuves de dissertation (documentées dans `docs/BAREME-DISSERTATION.md`, rapports 2025), formulées sans guillemets ni attribution nominative ; aucune phrase de rapport n’est citée mot pour mot. Conforme à la règle « pas de fausse citation du jury ».
- **Formules et LaTeX.** Les trois fichiers sont entièrement en prose : aucun bloc `$$`, aucun `\begin{align}`, aucun `\newcommand`, aucun TikZ, aucune matrice `pmatrix`. Aucun caractère de contrôle ; UTF-8, français soigné, sans emoji. Conforme.
- **Figures.** Aucune figure : la source textuelle n’en contient pas et le PDF n’est pas lisible ; aucun SVG produit, rien d’inventé. Conforme.

## Erreurs trouvées et corrigées pendant la relecture

Aucune erreur majeure ni mineure à signaler : les deux corrigés ont été relus ligne à ligne après
rédaction (coquilles, doublons, accords). Les dates et titres du tableau de références ont été
revérifiés (1893, 1905, 1923-1924, 1867, 1944, 1939, 1997, 1985, 1776, 1936). Les URL du catalogue
2025 (sujet `2025-04/286.pdf`, corrigé/rapport `2025-09/286 - Sciences sociales BL 2025.pdf`) ont été
recopiées telles quelles depuis `bce_archives_2025.py`.

## Limites signalées

- **Énoncé non lisible dans la source textuelle** : la question de dissertation, le dossier et les
  consignes (date, durée, documents autorisés, calculatrice) ne figurent pas dans `sujet.txt` et le
  PDF n’est pas lisible avec les outils autorisés. Ils n’ont pas été inventés : les corrigés
  fournissent la méthode complète de l’épreuve. À compléter en ouvrant le PDF officiel
  `2025-04/286.pdf` et le document de corrigé/rapport `2025-09/286 - Sciences sociales BL 2025.pdf`
  (concours-bce.com).
- **Date et durée** : non lisibles dans la source 2025 ; la gestion du temps est donnée pour 4 h,
  durée usuelle de cette famille d’écrits BCE, en le signalant comme tel.
- **Plan et problématique** : présentés comme un plan de méthode et une forme de problématique,
  pas comme le corrigé type d’un sujet précis.
- **Aucune figure illisible** dans la source textuelle ; la règle « méthode donnée, limite signalée,
  n’inventer rien » s’applique à l’énoncé entier (question + dossier + consignes), traité comme
  non lisible.

## Bilan de la revue

- Erreurs majeures : 0.
- Erreurs mineures : 0.
- Éléments du sujet non traités faute de lisibilité de la source : l’énoncé complet (question +
  dossier + consignes), signalé ci-dessus ; méthode fournie à la place, rien d’inventé.
- Fichiers produits : exactement trois (`corrige-brut_…`, `corrige-guide_…`, `revue_…`) dans
  `data/generated/corriges/_lot/bce_b-l_sciences-sociales-b-l-audencia-essec-hec_2025/` ; pas de
  `meta.json`.
