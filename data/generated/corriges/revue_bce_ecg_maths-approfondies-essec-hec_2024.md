# Revue — bce_ecg_maths-approfondies-essec-hec_2024

*Relecture du travail de rédaction du corrigé — BCE ECG, Maths approfondies (ESSEC-HEC), session 2024.*

**Rédaction** · mistral-large-4 high · vitesse non renseignée

## Résumé

Le corrigé n’a **pas pu être rédigé** : la source textuelle de l’épreuve est vide et le PDF est illisible avec les outils autorisés (lecture/écriture de fichiers uniquement, aucune exécution). **0 question traitée**, 0 erreur de calcul à signaler (aucun calcul produit), 1 limite **bloquante** documentée ci-dessous. Aucun contenu n’a été inventé, conformément à la consigne « n’invente rien ».

## Ce qui a été lu, et dans quel état

| Élément | Chemin | État constaté |
|---|---|---|
| Doctrine | `docs/CORRIGES.md` | lue en entier (714 lignes) |
| Exemple brut | `data/generated/corriges/_ref/exemple_brut.md` | lu en entier (634 lignes) |
| Exemple guidé | `data/generated/corriges/_ref/exemple_guide.md` | lu en entier (697 lignes) |
| Sujet texte | `data/sources/annales/bce_ecg_maths-approfondies-essec-hec_2024/sujet.txt` | **239 octets, 16 lignes** : uniquement « Code sujet : 282 », marqueurs « 1/7 »–« 7/7 » / « Tournez la page S.V.P. », pied « IMPRIMERIE NATIONALE – 24 1177 – D’après documents fournis ». Aucun énoncé. |
| Sujet PDF | `data/sources/annales/bce_ecg_maths-approfondies-essec-hec_2024/sujet.pdf` | 3 646 423 octets ; **lecture refusée** par l’outil de lecture de fichiers (« Binary files are not supported »). 7 pages d’après les marqueurs du `.txt`. |
| Sujets voisins BCE ECG 2024 | codes 288 (maths appliquées), 283 (maths 2 approfondies ESCP), 245 (ESH) | code 288 : extraction **complète** (~19 600 octets, préambule + 20 questions) ; codes 283 et 245 : mêmes moignons que le 282 |
| Transcriptions de secours | `data/generated/` (copies, conversions, sujets), `docs/`, `data/sources/` | aucune transcription OCR du code 282 trouvée dans le dépôt |
| Outils disponibles | lecture/écriture de fichiers uniquement | shell refusé par le harnais (exécution interdite) ; aucun OCR, aucune requête web possibles |

## Erreurs / problèmes rencontrés

| Question | Problème | Gravité | Correction retenue |
|---|---|---|---|
| Toutes (Q1…Qn) | Énoncé illisible : le `.txt` est un moignon de 239 octets (en-tête + pieds de page seuls) et le PDF est un binaire scanné non lisible avec les outils autorisés | **bloquante** | Aucune question traitée ; aucune section `### Q<n>` créée ; limite consignée dans le brut, le guidé et cette revue |
| — | Risque de fabrication d’un « corrigé plausible » à partir du seul intitulé de l’épreuve | majeure (évité) | Aucun contenu inventé : ni questions, ni réponses, ni données numériques, ni rappels de cours spécifiques au sujet |

## Incertitudes

- La durée de l’épreuve, la présence ou non de calculatrice, le nombre exact de questions et la répartition en parties figurent dans le corps du PDF, non lisible ici : **non renseignés** dans les corrigés, volontairement.
- Le code « 24 1177 » du pied de page et le code sujet « 282 » sont les seuls éléments textuels certains ; ils servent à identifier l’édition mais ne décrivent pas le contenu.

## Ce qu’il faut pour terminer cette épreuve

1. Déposer une transcription OCR du PDF, par exemple `data/sources/annales/bce_ecg_maths-approfondies-essec-hec_2024/sujet.md` (le PDF fait foi en cas d’écart), ou
2. autoriser la lecture du PDF par un outil à vision (lecture page par page), ou
3. autoriser l’accès web aux annales officielles de la BCE (concours-bce.com, session 2024, épreuve de maths approfondies ESSEC-HEC, code 282).

Dès la source lisible : liste exhaustive des questions dans la numérotation exacte, rédaction du brut (réponses complètes, résultats encadrés, une relation par bloc `$$…$$`), puis du guidé (1 à 3 `> [!INDICATION]` graduées par question, `#### Solution`, rappels de cours, `[!METHODE]`/`[!PIEGE]`/`[!JURY]` seulement si fondés, bilan), à nouveau ≥ 1,2 fois la taille du brut.

## Fichiers écrits

- `corrige-brut_bce_ecg_maths-approfondies-essec-hec_2024.md` — constat de limite (présentation + bilan), 0 question traitée.
- `corrige-guide_bce_ecg_maths-approfondies-essec-hec_2024.md` — constat de limite + protocole de reprise (présentation, lecture de la source, traitement des questions, rappels généraux, bilan), 0 question traitée.
- `revue_bce_ecg_maths-approfondies-essec-hec_2024.md` — la présente revue.
- Aucun `meta.json` écrit, conformément à la consigne.
