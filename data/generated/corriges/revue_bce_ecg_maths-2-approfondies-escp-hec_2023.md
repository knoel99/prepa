# Revue — bce_ecg_maths-2-approfondies-escp-hec_2023

Relecture de la production pour l'épreuve BCE ECG « Maths 2 approfondies (ESCP-HEC) », session 2023 (code sujet 283).

## Résumé

- **Questions du sujet traitées dans le brut et le guidé : 0.** Motif : le contenu de l'énoncé n'est pas lisible dans la source disponible (voir ci-dessous). Aucune question, donnée, figure ou réponse n'a été reconstituée de mémoire, conformément à la règle « n'invente rien ».
- **Erreurs majeures trouvées : 0 ; erreurs mineures : 0** — non pas parce que le corrigé serait bon, mais parce qu'aucune réponse n'a été produite : il n'y avait rien à corriger, seulement un contenu illisible.
- **Blocage majeur (externe à la rédaction)** : `sujet.txt` ne contient que la page de garde ; `sujet.pdf` est un scan sans couche texte, illisible avec les outils de la session.

## Sources lues et recherches effectuées

| Source | Résultat |
|---|---|
| `data/sources/annales/bce_ecg_maths-2-approfondies-escp-hec_2023/sujet.txt` | 227 octets, lu en entier : page de garde uniquement (« Code sujet : 283 », « 1/6 … 6/6 », « IMPRIMERIE NATIONALE – 23 1100 – D’après documents fournis »). Aucune question. |
| `data/sources/annales/bce_ecg_maths-2-approfondies-escp-hec_2023/sujet.pdf` | 2 719 818 octets (2,7 Mo), 6 pages. Lecture refusée par les outils de lecture de fichiers (« Binary files are not supported »). Aucune couche texte supposée au-delà de la page de garde (les autres sujets BCE du dépôt, ex. `bce_ecg_maths-2-approfondies-escp-hec_2024/sujet.txt`, ont la même extraction de couverture seule). |
| `docs/CORRIGES.md`, `data/generated/corriges/_ref/exemple_brut.md`, `exemple_guide.md` | Doctrine et forme reprises telles quelles (en-têtes, sections, règles LaTeX). |
| `data/generated/corriges/_lot/bce_ecg_maths-2-approfondies-escp-hec_2024/` | Précédent de la session 2024, même code sujet 283 et même blocage (scan sans couche texte) : brut et guidé y documentent l'ilisibilité sans fabriquer de `### Q<n>` ; structure suivie ici. |
| `data/generated/conversions/*.md` (journaux de conversion PDF → Markdown) | Ne concernent que des lots X / X-ENS et rapports ; aucune transcription BCE n'y existe. `data/generated/subjects/` ne contient qu'un README. |
| `src/bellecopie/corpus/banques_donnees/bce_archives_2023.py` | Registre des URL officielles, lu en entier : pour « Maths 2 approfondies (ESCP-HEC) » 2023, sujet `https://www.concours-bce.com/sites/default/files/2023-05/283.pdf`, **corrigé officiel : aucun référencé** (champ nul). Aucun contenu local. |
| `docs/couverture-nationale/commerce-lettres.md` | Confirme la doctrine du dépôt : « Aucun PDF BCE ou ECRICOME n'a été ouvert ou téléchargé : liens uniquement ». Aucune OCR BCE n'est tenue localement. |
| `data/sources/programmes/programme_ecg1_maths-approfondies_2021.md`, `programme_ecg2_maths-approfondies_2021.md` | Programmes officiels ECG 1 / ECG 2 maths approfondies (2021), tables des matières lues : utilisés pour les rappels de cours du guidé. |
| Recherche d'une transcription `sujet.md` ou OCR pour ce slug dans le dépôt | Aucune : le dossier `data/sources/annales/bce_ecg_maths-2-approfondies-escp-hec_2023/` ne contient que `sujet.pdf` et `sujet.txt`. |

**Contraintes de la session** : outils de lecture et d'écriture de fichiers uniquement. Aucun shell, aucune exécution de code, aucune recherche web et aucun connecteur externe n'étaient disponibles ; la lecture de PDF binaires est refusée par l'outil de lecture de fichiers. Aucun moyen d'OCR ou de téléchargement n'était donc disponible.

## Tableau des problèmes

| Question | Problème constaté | Gravité | Correction retenue |
|---|---|---|---|
| Toutes (pages 2 à 6) | Énoncé illisible : le `sujet.txt` local s'arrête à la page de garde et le PDF est un scan sans couche texte ; numérotation, libellés, données et figures inconnus | Majeure (bloquante) | Aucune question reconstituée (« n'invente rien ») ; aucun `### Q<n>` produit dans le brut ni le guidé ; limite signalée ici et dans la présentation des deux corrigés |
| Durée, calculatrice, documents autorisés | Non lisibles (page 2 du scan) | Mineure | Mentionnés comme « à confirmer » dans le guidé, sans valeur affirmée |
| Code sujet / identité de l'épreuve | Vérifiés : code 283, 6 pages, BCE ECG 2023 « Maths 2 approfondies (ESCP-HEC) » ; URL officielle relevée dans le registre | — | Reportés tels quels dans la présentation |

## Incertitudes

- Le nombre de questions, la structure en parties, les données numériques et les figures du sujet 283 (session 2023) sont **inconnus** ; toute affirmation à leur sujet serait une invention.
- La durée usuelle (4 h) et l'interdiction de calculatrice des épreuves de mathématiques BCE ECG sont des connaissances générales, **non vérifiées sur ce sujet** ; elles sont signalées comme « à confirmer » dans le guidé.
- Le registre 2023 ne référence aucun corrigé officiel pour cette épreuve (à la différence de la session 2024, code 283 également, qui en référence un) ; rien n'a donc pu être croisé localement.

## Limites signalées (conformes à la consigne « figures illisibles : méthode et réponse déductible, limite signalée dans la revue ; n'invente rien »)

- Ici, ce ne sont pas seulement les figures : **tout le texte des pages 2 à 6 est illisible** (images de scan). Aucune réponse n'est déductible du texte disponible, donc aucune n'est avancée.
- Les trois fichiers produits respectent le contrat de forme demandé : en-têtes exacts (`· Corrigé` / `· Corrigé guidé`), avertissement non officiel, signature `**Rédaction** · mistral-large-4 high · vitesse non renseignée`, sections `## Présentation du sujet` et `## Bilan` présentes dans le brut et le guidé, pas de `meta.json`, pas de sections `### Q<n>` fabriquées, `> [!INDICATION]` avant la solution du guidé, rappels de cours au programme, taille du guidé ≈ 2,2 fois celle du brut (8 838 octets contre 4 099), LaTeX réduit à des formules en ligne simples et à des blocs `$$…$$` par paires (une relation par ligne), aucun `\begin{align}`, `\newcommand` ou TikZ, aucun caractère de contrôle.

## Pour débloquer la production du corrigé complet

1. Faire OCRiser les 6 pages de `sujet.pdf` hors session (ex. `ocrmypdf` avec Tesseract, couche texte d'un lecteur PDF), et déposer le texte en `sujet.md` à côté du PDF — c'est le format attendu par le manifeste (`s'il y a un sujet.md, c'est une transcription OCR, et le PDF fait foi`) ;
2. ou rouvrir la session avec un outil de lecture supportant les PDF ;
3. ou récupérer le sujet textuel depuis l'URL officielle du registre (`https://www.concours-bce.com/sites/default/files/2023-05/283.pdf`) dans une session ayant accès au web.

Une fois le texte disponible : lire le sujet en entier, lister toutes les questions dans la numérotation exacte, puis rédiger `corrige-brut_…` (`### Q<n>` + `#### Solution` pour chaque question) et `corrige-guide_…` (indications graduées `> [!INDICATION]` avant chaque solution, rappels de cours, taille ≥ 1,2 fois le brut), et mettre à jour la présente revue.
