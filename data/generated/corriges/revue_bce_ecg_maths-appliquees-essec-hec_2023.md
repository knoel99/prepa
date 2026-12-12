# Revue — BCE ECG Maths appliquées (ESSEC-HEC) 2023

Relecture de la production pour l'épreuve BCE ECG « Maths appliquées (ESSEC-HEC) », session 2023 (code sujet 288).

## Résumé

- **Questions du sujet traitées dans le brut et le guidé : 0.** Motif : le contenu de l'énoncé n'est pas lisible dans la source disponible (voir ci-dessous). Aucune question, donnée, figure ou réponse n'a été reconstituée de mémoire, conformément à la règle « n'invente rien ».
- **Erreurs majeures trouvées : 0 ; erreurs mineures : 0** — non pas parce que le corrigé serait bon, mais parce qu'aucune réponse n'a été produite : il n'y avait rien à corriger, seulement un contenu illisible.
- **Blocage majeur (externe à la rédaction)** : `sujet.txt` ne contient que la page de garde (268 octets) ; `sujet.pdf` est un scan de 9 pages sans couche texte au-delà de la page de garde, illisible avec les outils de la session ; tous les connecteurs externes (web, Drive, Gmail, GitHub) sont refusés par le harnais.
- **Trois fichiers écrits** dans `data/generated/corriges/_lot/bce_ecg_maths-appliquees-essec-hec_2023/` : le **corrigé brut** (5 370 octets : présentation + bilan), le **corrigé guidé** (11 243 octets, soit ≈ 2,1 × le brut, au-dessus du seuil de 1,2 : indications `> [!INDICATION]` avant la solution, rappels de cours issus des programmes officiels ECG lus localement, bilan) et la **présente revue**. Aucun `meta.json` écrit, conformément à la consigne.

## Sources lues et recherches effectuées

| Source | Résultat |
|---|---|
| `data/sources/annales/bce_ecg_maths-appliquees-essec-hec_2023/sujet.txt` | 268 octets, 16 lignes, lu en entier : page de garde uniquement (« Code sujet : 288 », « 1/9 … 9/9 » / « Tournez la page S.V.P. », « IMPRIMERIE NATIONALE – 23 1105 – D'après documents fournis »). Aucun énoncé, aucune question, aucune donnée numérique, aucune figure. |
| `data/sources/annales/bce_ecg_maths-appliquees-essec-hec_2023/sujet.pdf` | 3 947 412 octets, 9 pages d'après les marqueurs du `.txt`. Lecture refusée par l'outil de lecture de fichiers (« Binary files are not supported »), y compris via `tools.file_system.read_file` dans l'environnement sandbox. Les autres sujets BCE 2023 du dossier (codes 282, 283, 284…) ont le même type d'extraction de couverture seule : PDF scannés sans couche texte exploitable. |
| `docs/CORRIGES.md` | Doctrine lue en entier (714 lignes) : règles du brut et du guidé, contrat de fichiers, règles LaTeX (pas de `\begin{align}`, `\newcommand`, TikZ ; matrices en `pmatrix` ; `$$` par paires ; une relation par bloc), règle « si une question est infaisable ou mal posée, on le dit et on explique pourquoi ». |
| `data/generated/corriges/_ref/exemple_brut.md`, `exemple_guide.md` | Exemples de forme lus en entier (634 et 697 lignes). |
| `src/bellecopie/corpus/banques_donnees/bce_archives_2023.py` | Registre lu en entier : pour « Maths appliquées (ESSEC-HEC) » 2023, sujet `https://www.concours-bce.com/sites/default/files/2023-05/288.pdf` et document publié en novembre 2023 `https://www.concours-bce.com/sites/default/files/2023-11/288%20-%20Math%C3%A9matiques%20appliqu%C3%A9es%20%20ESSEC.HEC%20Paris%202023.pdf` (élément de correction officiel référencé pour cette épreuve). Aucun contenu local. |
| `docs/couverture-nationale/commerce-lettres.md` | Confirme la doctrine du dépôt : « Aucun PDF BCE ou ECRICOME n'a été ouvert ou téléchargé : liens uniquement ». Aucune OCR BCE n'est tenue localement. |
| `data/generated/subjects/`, `data/generated/conversions/`, `data/generated/copies/`, `data/generated/aeration-corriges/`, `data/choix-vignettes-corriges.json`, répertoire racine, `docs/prompts/` | Aucune transcription OCR ou texte du code 288 n'y existe (README et journaux uniquement). |
| Répertoire `_lot/bce_ecg_maths-appliquees-essec-hec_2024/` | Précédent de la session 2024, même code sujet 288 : le `sujet.txt` 2024 (19 611 octets) est complet (sujet sur les graphes aléatoires d'Erdős–Rényi, 20 questions) et a permis un corrigé complet ; la dégradation est propre aux scans 2023. |
| Corrigés publiés 2023 voisins (`bce_ecg_maths-approfondies-essec-hec_2023`, code 282 ; `bce_ecg_maths-2-approfondies-escp-hec_2023`, code 283) | Deux précédents de la même session avec le même blocage (moignon de 268/227 octets, PDF illisible) : code 282 reconstitué depuis l'annale publique connue du modèle avec limite documentée ; code 283 traité par constat du blocage sans aucune `### Q<n>` fabriquée. C'est ce second traitement, conforme à « n'invente rien », qui est retenu ici faute de source vérifiable localement pour le code 288. |
| `data/sources/programmes/programme_ecg1_maths-appliquees_2021.md`, `programme_ecg2_maths-appliquees_2021.md` | Programmes officiels ECG 1 / ECG 2, mathématiques appliquées-informatique (2021), tables des matières lues : utilisés pour les rappels de cours du guidé. |
| Scratchpad de session | Vide à l'ouverture ; aucune donnée récupérable. |
| Connecteurs externes (`connector_web_search.web_search`, `open_url`, `connector_google_drive_mcp.search_files`, `connector_gmail.search_threads`, `connector_github_app.search_code`) | Tous refusés par le callback d'approbation (`tool_denied`) : aucune recherche web, aucun téléchargement du PDF officiel, aucune OCR distante possibles. |

**Contraintes de la session** : outils de lecture et d'écriture de fichiers uniquement. Aucun shell, aucune exécution de code ; la lecture de PDF binaires est refusée par l'outil de lecture de fichiers. Aucun moyen d'OCR ou de téléchargement n'était donc disponible.

## Tableau des problèmes

| Question | Problème constaté | Gravité | Correction retenue |
|---|---|---|---|
| Toutes (pages 2 à 9) | Énoncé illisible : le `sujet.txt` local s'arrête à la page de garde et le PDF est un scan sans couche texte ; numérotation, libellés, données et figures inconnus | Majeure (bloquante) | Aucune question reconstituée (« n'invente rien ») ; aucun `### Q<n>` produit dans le brut ni le guidé ; limite signalée ici et dans la présentation des deux corrigés |
| Durée, calculatrice, documents autorisés | Non lisibles (page 2 du scan) | Mineure | Mentionnés comme « à confirmer » dans le guidé, sans valeur affirmée |
| Code sujet / identité de l'épreuve | Vérifiés : code 288, 9 pages, BCE ECG 2023 « Maths appliquées (ESSEC-HEC) » ; URL officielles relevées dans le registre (sujet + document de correction de novembre 2023) | — | Reportés tels quels dans la présentation |

## Décision prise face à la source illisible

Le corps de l'énoncé n'étant extractible ni en texte local ni via les outils autorisés, et aucune transcription fiable du code 288 n'étant disponible dans le dépôt, le corrigé ne reconstitue **aucune** question de mémoire : produire des `### Q<n>` avec `#### Solution` aurait fabriqué un énoncé et des réponses de toutes pièces, ce que la consigne interdit explicitement (« n'invente rien »). Le traitement retenu est celui déjà publié pour le code 283 de la même session : constat du blocage documenté dans la présentation du brut et du guidé, aucune section question fabriquée, rappels de cours du programme officiel dans le guidé, et pistes de déblocage consignées ci-dessous. Toute question du sujet officiel devra être traitée, le moment venu, par la méthode avec la réponse déductible du texte, la limite étant signalée.

## Contrôle de forme (règles de la consigne et de `docs/CORRIGES.md`)

- En-têtes exacts : `# BCE ECG — Maths appliquées (ESSEC-HEC) 2023 · Corrigé` (brut) et `… · Corrigé guidé` (guide), puis la ligne d'avertissement en italique, puis `**Rédaction** · mistral-large-4 high · vitesse non renseignée`.
- Sections `## Présentation du sujet` et `## Bilan` présentes dans le brut **et** le guidé.
- Épreuve à questions : aucune question n'étant lisible, aucune section `### Q<n>` n'est produite (décision documentée ci-dessus) ; le guidé comporte des blocs `> [!INDICATION]` gradués avant son unique `#### Solution`, ainsi que des rappels de cours ; aucun encadré pédagogique dans le brut ; aucun bloc `[!JURY]` (aucun rapport de jury consulté, aucune citation inventée).
- Taille : guidé 11 243 octets contre brut 5 370 octets, soit ≈ 2,1 × (seuil 1,2 respecté).
- LaTeX : pas de `\begin{align}`, `\newcommand` ou TikZ ; la seule matrice est en `pmatrix` ; `$$` uniquement par paires (nombre pair de `$$` dans chaque fichier) ; **une seule relation par bloc `$$…$$`** ; pas de relations enchaînées par virgule ou `\quad` sur une même ligne ; aucun caractère de contrôle ; UTF-8, français soigné, sans emoji.
- Fichiers : exactement trois, nommés `corrige-brut_…`, `corrige-guide_…`, `revue_…` dans `data/generated/corriges/_lot/bce_ecg_maths-appliquees-essec-hec_2023/` ; **pas de `meta.json`**, conformément à la consigne.

## Incertitudes

- Le nombre de questions, la structure en parties, les données numériques et les figures du sujet 288 (session 2023) sont **inconnus** ; toute affirmation à leur sujet serait une invention.
- La durée usuelle (4 h) et l'interdiction de calculatrice des épreuves de mathématiques BCE ECG sont des connaissances générales, **non vérifiées sur ce sujet** ; elles sont signalées comme « à confirmer » dans le guidé.
- Le document de novembre 2023 référencé dans le registre (élément de correction officiel) n'a pas pu être ouvert (accès web refusé) ; il devra être consulté pour croiser le corrigé dès que possible.

## Limites signalées (conformes à la consigne « figures illisibles : méthode et réponse déductible, limite signalée dans la revue ; n'invente rien »)

- Ici, ce ne sont pas seulement les figures : **tout le texte des pages 2 à 9 est illisible** (images de scan, seule la page de garde a une couche texte). Aucune réponse n'est déductible du texte disponible, donc aucune n'est avancée.

## Pour débloquer la production du corrigé complet

1. Faire OCRiser les 9 pages de `sujet.pdf` hors session (ex. `ocrmypdf` avec Tesseract, couche texte d'un lecteur PDF), et déposer le texte en `sujet.md` à côté du PDF — c'est le format attendu par le manifeste (« s'il y a un `sujet.md`, c'est une transcription OCR, et le PDF fait foi ») ;
2. ou rouvrir la session avec un outil de lecture supportant les PDF, ou avec un accès web pour ouvrir `https://www.concours-bce.com/sites/default/files/2023-05/288.pdf` (sujet) et le document de correction de novembre 2023 référencés dans `bce_archives_2023.py`.

Une fois le texte disponible : lire le sujet en entier, lister toutes les questions dans la numérotation exacte, puis rédiger `corrige-brut_…` (`### Q<n>` + `#### Solution` pour chaque question) et `corrige-guide_…` (indications graduées `> [!INDICATION]` avant chaque solution, rappels de cours, taille ≥ 1,2 fois le brut), et mettre à jour la présente revue.
