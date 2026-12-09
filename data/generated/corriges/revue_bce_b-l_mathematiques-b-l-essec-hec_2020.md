# Revue — bce_b-l_mathematiques-b-l-essec-hec_2020

Relecture de la production pour l'épreuve BCE B/L — Mathématiques B/L (ESSEC-HEC), session 2020 (code sujet 284).

## Résumé

Le corrigé brut et le corrigé guidé ont été produits dans la forme imposée (en-têtes exacts, sections `## Présentation du sujet` et `## Bilan` présentes dans les deux fichiers), mais **aucune solution question par question n'a pu être rédigée** : l'énoncé de l'épreuve n'est lisible dans aucune source locale. Aucun contenu n'a été inventé, conformément à la règle « n'inventer rien » ; la limite est signalée dans la présentation et le bilan des deux corrigés, et détaillée ci-dessous. Aucun `meta.json` n'a été produit (consigne explicite de la session : exactement trois fichiers).

## Inspection de la source

- `data/sources/annales/bce_b-l_mathematiques-b-l-essec-hec_2020/sujet.txt` : **278 octets**, lu en entier, contenu intégral (sauts de page du fichier d'origine remplacés par des fins de ligne ; dans l'extraction, « IMPRIMERIE NATIONALE » apparaît en capitales espacées) :

```text
Code sujet : 284
Page 1/8 — Tournez la page S.V.P.
Page 2/8
Page 3/8 — Tournez la page S.V.P.
Page 4/8
Page 5/8 — Tournez la page S.V.P.
Page 6/8
Page 7/8 — Tournez la page S.V.P.
Page 8/8
IMPRIMERIE NATIONALE – 20 1071 – D'après documents fournis
```

Aucune autre chaîne : ni consignes de la page 1, ni exercice, ni problème, ni question numérotée, ni donnée numérique, ni figure.

- `data/sources/annales/bce_b-l_mathematiques-b-l-essec-hec_2020/sujet.pdf` : **3 871 331 octets**. L'outil de lecture de fichiers refuse les binaires (« Binary files are not supported ») ; avec les seuls outils de lecture/écriture de fichiers de cette session, le corps scanné des 8 pages est illisible.
- Métadonnées du corpus (`src/bellecopie/corpus/banques_donnees/bce_archives_2020.py`) : épreuve « B/L — Mathématiques B/L (ESSEC-HEC) », 2020, sujet `https://www.concours-bce.com/sites/default/files/2020-07/284.pdf`, rapport `https://www.concours-bce.com/sites/default/files/2021-02/284%20-%202020%20Maths%20BL.pdf`. Le rapport de jury n'est pas présent dans le dépôt local.
- Contrôle croisé : les extractions texte des sessions 2020, 2021, 2022, 2023, 2024 et 2025 de la même épreuve, lues directement, sont des moignons de même forme (respectivement 278, 240, 146, 243, 235 et 206 octets) ; la session 2026 (16 915 octets) est la seule à posséder une extraction intégrale (« L'énoncé comporte un exercice et un problème »). Le PDF 2020 est donc bien un scan : il ne s'agit pas d'une extraction défectueuse propre à cette session.
- Doctrine et forme lus : `docs/CORRIGES.md`, `data/generated/corriges/_ref/exemple_brut.md`, `data/generated/corriges/_ref/exemple_guide.md` ; précédents de lot `data/generated/corriges/_lot/bce_b-l_mathematiques-b-l-essec-hec_2021/` à `_2026/` (2021–2025 : même situation de source scannée ; 2026 : texte lisible, corrigé complet question par question).
- Contraintes de la session respectées : outils de lecture/écriture de fichiers uniquement ; aucun shell ni exécution utilisés pour la production ; les connecteurs externes (web, Drive) sont refusés par l'environnement, aucun accès web n'a été tenté avec succès.

## Tableau des problèmes

| Question | Problème | Gravité | Correction retenue |
|---|---|---|---|
| Ensemble de l'épreuve (numérotation des questions inconnue) | Énoncé illisible : `sujet.txt` réduit à la ligne de garde, à la pagination (278 octets) et au pied de page ; `sujet.pdf` = scan de 8 pages sans couche de texte lisible | majeure | Aucun corrigé question par question rédigé ; aucune section `### Q<n>` ouverte ; aucune question, donnée, figure ou réponse inventée ; limite signalée dans `## Présentation du sujet` et `## Bilan` du brut et du guidé |

## Incertitudes

- Numérotation, intitulés et texte des questions de l'exercice et du problème : non lus.
- Consignes de la page 1 (date exacte de la session 2020, durée, calculatrice, documents autorisés) : non lues ; seul repère externe à la source, la page de garde de la session 2026 voisine (épreuve de 4 h, calculatrice et documents interdits), qui ne vaut pas pour 2020.
- Données numériques, formules et figures de l'énoncé : non lues ; les figures étant des images sans aucun texte environnant lisible, aucune méthode ni réponse n'est déductible — la limite est signalée ici, et rien n'a été inventé à leur place.
- Le rapport de jury 2020 de l'épreuve (`284 - 2020 Maths BL.pdf`) n'est pas présent dans le dépôt ; aucun bloc `[!JURY]` n'a donc été rédigé.

## Pour produire le corrigé complet

Fournir une transcription lisible de l'énoncé — un fichier `sujet.md` dans le dossier de l'épreuve, ou l'OCR du PDF `2020-07/284.pdf` (procédure de reconversion OCR décrite dans `docs/PROMPTS-SESSIONS.md`, section 3, `src/bellecopie/conversion/ocr.py`, ou lecture du PDF page par page avec un outil de vision) — puis rédiger le brut et le guidé question par question dans la numérotation exacte du sujet (`### Q<n>` puis `#### Solution`, indications graduées `> [!INDICATION]` ne donnant jamais le résultat, rappels de cours, guidé au moins 1,2 fois le brut), conformément à `docs/CORRIGES.md`.

## Erreurs de la production

- Erreurs majeures de contenu : 0 calculées (rien n'a été calculé ni affirmé sur l'énoncé).
- Erreurs mineures : 0.
- Questions non traitées : l'intégralité, pour cause de source illisible (1 blocage majeur, documenté ci-dessus) — et non par omission.
- Forme : en-têtes conformes (`# BCE B/L — Mathématiques B/L (ESSEC-HEC) 2020 · Corrigé` / `· Corrigé guidé`, avertissement en italique, signature `**Rédaction** · mistral-large-4 high · vitesse non renseignée`) ; sections `## Présentation du sujet` et `## Bilan` présentes dans le brut et le guidé ; blocs `> [!INDICATION]` présents dans le guidé ; guidé (9 589 octets) supérieur à 1,2 fois le brut (3 962 octets) ; formules en blocs `$$…$$` avec une relation par ligne, matrice en `pmatrix` ; aucun caractère de contrôle ; aucun `meta.json` produit, conformément à la consigne.
