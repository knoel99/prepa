# Revue — bce_ecg_maths-2-approfondies-escp-hec_2024

Relecture de la production pour l'épreuve BCE ECG « Maths 2 approfondies (ESCP-HEC) », session 2024 (code sujet 283).

## Résumé

- **Questions du sujet traitées dans le brut et le guidé : 0.** Motif : le contenu de l'énoncé n'est pas lisible dans la source disponible (voir ci-dessous). Aucune question, donnée, figure ou réponse n'a été reconstituée de mémoire, conformément à la règle « n'invente rien ».
- **Erreurs majeures trouvées : 0 ; erreurs mineures : 0** — non pas parce que le corrigé serait bon, mais parce qu'aucune réponse n'a été produite : il n'y avait rien à corriger, seulement un contenu illisible.
- **Blocage majeur (externe à la rédaction)** : `sujet.txt` ne contient que la page de garde ; `sujet.pdf` est un scan sans couche texte, illisible avec les outils de la session.

## Sources lues et recherches effectuées

| Source | Résultat |
|---|---|
| `data/sources/annales/bce_ecg_maths-2-approfondies-escp-hec_2024/sujet.txt` | 239 octets, lu en entier : page de garde uniquement (« Code sujet : 283 », « 1/7 … 7/7 », « IMPRIMERIE NATIONALE – 24 1178 – D’après documents fournis »). Aucune question. |
| `data/sources/annales/bce_ecg_maths-2-approfondies-escp-hec_2024/sujet.pdf` | 3,9 Mo, 7 pages. Lecture refusée par les outils de lecture de fichiers (« Binary files are not supported »). Aucune couche texte supposée au-delà de la page de garde (les autres sujets BCE du dépôt, ex. `bce_ecs_mathematiques-2-s-escp-hec_2019/sujet.txt`, ont la même extraction de couverture seule). |
| `docs/CORRIGES.md`, `data/generated/corriges/_ref/exemple_brut.md`, `exemple_guide.md` | Doctrine et forme reprises telles quelles (en-têtes, sections, règles LaTeX). |
| `data/generated/conversions/*.md` (journaux de conversion PDF → Markdown) | Ne concernent que des clés X / X-ENS ; aucune transcription BCE n'y existe. |
| `src/bellecopie/corpus/banques_donnees/bce_archives_2024.py` | Registre des URL officielles : sujet `https://www.concours-bce.com/sites/default/files/2024-04/283.pdf`, corrigé publié `https://www.concours-bce.com/sites/default/files/2024-10/283%20-%20Math%C3%A9matiques%202%20appro%20HEC%20Paris.ESCP%20BS.pdf`. Aucun contenu local. |
| `docs/couverture-nationale/commerce-lettres.md` | Confirme la doctrine du dépôt : « Aucun PDF BCE ou ECRICOME n'a été ouvert ou téléchargé : liens uniquement ». Aucune OCR BCE n'est tenue localement. |
| `docs/audit-prod-2026.tsv`, `docs/rapports-2026.tsv` | Métadonnées de production (URL de sujet, titres) ; pas de contenu d'énoncé. |
| `data/sources/programmes/programme_ecg1_maths-approfondies_2021.md`, `programme_ecg2_maths-approfondies_2021.md` | Programmes officiels ECG 1 / ECG 2 maths approfondies (2021), lus en entier : utilisés pour les rappels de cours du guidé. |
| Recherche d'une transcription `sujet.md` ou OCR pour ce slug dans tout le dépôt | Aucune. |

**Contraintes de la session** : outils de lecture et d'écriture de fichiers uniquement. Le shell, l'exécution de code, la recherche web et les connecteurs externes (Drive, GitHub, Gmail, calendrier) ont été refusés par le callback d'approbation ; la lecture de PDF binaires est refusée par l'outil de lecture de fichiers. Aucun moyen d'OCR ou de téléchargement n'était donc disponible.

## Tableau des problèmes

| Question | Problème constaté | Gravité | Correction retenue |
|---|---|---|---|
| Toutes (pages 2 à 7) | Énoncé illisible : le `sujet.txt` local s'arrête à la page de garde et le PDF est un scan sans couche texte ; numérotation, libellés, données et figures inconnus | Majeure (bloquante) | Aucune question reconstituée (« n'invente rien ») ; aucun `### Q<n>` produit dans le brut ni le guidé ; limite signalée ici et dans la présentation des deux corrigés |
| Durée, calculatrice, documents autorisés | Non lisibles (page 2 du scan) | Mineure | Mentionnés comme « à confirmer » dans le guidé, sans valeur affirmée |
| Code sujet / identité de l'épreuve | Vérifiés : code 283, 7 pages, BCE ECG 2024 « Maths 2 approfondies (ESCP-HEC) » ; URL officielles relevées dans le registre | — | Reportés tels quels dans la présentation |

## Incertitudes

- Le nombre de questions, la structure en parties, les données numériques et les figures du sujet 283 sont **inconnus** ; toute affirmation à leur sujet serait une invention.
- La durée usuelle (4 h) et l'interdiction de calculatrice des épreuves de mathématiques BCE ECG sont des connaissances générales, **non vérifiées sur ce sujet** ; elles sont signalées comme « à confirmer » dans le guidé.
- Le document `283 - Mathématiques 2 appro HEC Paris.ESCP BS.pdf` référencé dans le registre pourrait contenir le corrigé officiel de la banque ; il n'a pas pu être ouvert (aucun accès web dans la session).

## Limites signalées (conformes à la consigne « figures illisibles : méthode et réponse déductible, limite signalée dans la revue ; n'invente rien »)

- Ici, ce ne sont pas seulement les figures : **tout le texte des pages 2 à 7 est illisible** (images de scan). Aucune réponse n'est déductible du texte disponible, donc aucune n'est avancée.
- Les trois fichiers produits respectent le contrat de forme demandé : en-têtes exacts (`· Corrigé` / `· Corrigé guidé`), avertissement non officiel, signature `**Rédaction** · mistral-large-4 high · vitesse non renseignée`, sections `## Présentation du sujet` et `## Bilan` présentes dans le brut et le guidé, pas de `meta.json`, pas de sections `### Q<n>` fabriquées, LaTeX réduit à des formules en ligne simples et à des blocs `$$…$$` par paires (une relation par ligne), aucun `\begin{align}`, `\newcommand` ou TikZ, aucun caractère de contrôle.

## Pour débloquer la production du corrigé complet

1. Faire OCRiser les 7 pages de `sujet.pdf` hors session (ex. `ocrmypdf` avec Tesseract, couche texte d'un lecteur PDF), et déposer le texte en `sujet.md` à côté du PDF — c'est le format attendu par le manifeste (`s'il y a un sujet.md, c'est une transcription OCR, et le PDF fait foi`) ;
2. ou rouvrir la session avec un outil de lecture supportant les PDF (comme les sessions cloud du prompt `docs/prompts/corriges-lot.md`) ;
3. ou récupérer le corrigé officiel publié par la banque (URL ci-dessus) comme source de vérification.

Une fois le texte disponible : lire le sujet en entier, lister toutes les questions dans la numérotation exacte, puis rédiger `corrige-brut_…` (`### Q<n>` + `#### Solution` pour chaque question) et `corrige-guide_…` (indications graduées `> [!INDICATION]` avant chaque solution, rappels de cours, taille ≥ 1,2 fois le brut), et mettre à jour la présente revue.
