# Revue du corrigé — BCE ECE, Mathématiques E (ESSEC-HEC), 2020

Relecture de la production pour l'épreuve BCE ECE — Mathématiques E (ESSEC-HEC), session 2020 (code sujet 288).

## Résumé

Le corrigé brut et le corrigé guidé ont été produits dans la forme imposée (en-têtes exacts, signature, sections `## Présentation du sujet` et `## Bilan` dans les deux fichiers), mais **aucune solution question par question n'a pu être rédigée** : l'énoncé de l'épreuve n'est lisible dans aucune source locale. Aucun contenu n'a été inventé, conformément à la règle « n'inventer rien » ; la limite est signalée dans la présentation et le bilan des deux corrigés, et détaillée ci-dessous. Aucun `meta.json` n'a été produit (consigne explicite de la session) ; exactement trois fichiers ont été écrits dans `data/generated/corriges/_lot/bce_ece_mathematiques-e-essec-hec_2020/`.

## Inspection de la source

- `data/sources/annales/bce_ece_mathematiques-e-essec-hec_2020/sujet.txt` : **699 octets**, lu en entier. Contenu intégral (sauts de page remplacés par des fins de ligne ; « IMPRIMERIE NATIONALE » apparaît en capitales espacées dans l'extraction d'origine) :

```text
Code sujet : 288
Pages 1/8 à 8/8 (« Tournez la page S.V.P. » aux pages 1, 3, 5 et 7)
Page 6 : « Le groupe de mineurs A est ensuite déclaré vainqueur s’il se trouve un instant t' ≥ t où le
nombre de problèmes résolus par A dans la liste des problèmes résolus depuis le début
du jeu, est strictement supérieur au nombre de ceux résolus par B dans cette même liste.
On note Gn cet événement. »
IMPRIMERIE NATIONALE – 20 1075 – D’après documents fournis
```

Aucun autre caractère : ni consignes de la page 1, ni exercice, ni problème, ni question numérotée, ni donnée numérique, ni figure. Dans l'extraction, « Gn » apparaît sans indice (lu $G_n$ dans les deux corrigés) et le paragraphe de la page 6 est le seul texte continu extrait.

- `data/sources/annales/bce_ece_mathematiques-e-essec-hec_2020/sujet.pdf` : **3 898 807 octets**, 8 pages. L'outil de lecture de fichiers refuse les binaires (« Binary files are not supported ») ; avec les seuls outils de lecture/écriture de fichiers de cette session, le corps scanné des 8 pages est illisible.
- Métadonnées du corpus (`src/bellecopie/corpus/banques_donnees/bce_archives_2020.py`) : épreuve « BCE — ECE — Mathématiques E (ESSEC-HEC) », 2020, sujet `https://www.concours-bce.com/sites/default/files/2020-07/288.pdf`, rapport `https://www.concours-bce.com/sites/default/files/2020-10/288%20-%202020%20Maths%20E.pdf`. Le mois `2020-07` confirme la session 2020. Le rapport de jury n'est pas présent dans le dépôt local.
- Contrôle croisé : les extractions texte des autres sessions de la même épreuve, lues directement, sont des moignons de même forme — 2018 (code 289, 5 pages, 197 octets), 2019 (code 288, 5 pages, 238 octets), 2021 (code 288, 7 pages, 239 octets). Le paragraphe extrait en page 6 de la session 2020 confirme que ces PDF sont des scans : la couche de texte ne contient presque rien, et ce qui en sort (définition de l'événement $G_n$) provient d'une page où un bloc de texte a été reconnu. Il ne s'agit pas d'une extraction défectueuse propre à cette session.
- Doctrine et forme lus : `docs/CORRIGES.md`, `data/generated/corriges/_ref/exemple_brut.md`, `data/generated/corriges/_ref/exemple_guide.md` ; précédent de lot `data/generated/corriges/_lot/bce_ece_mathematiques-e-essec-hec_2021/` (même situation de source scannée, même conduite) et lot publié `data/generated/corriges/_lot/bce_ece_mathematiques-e-essec-hec_2019/` (corrigé de la session 2019 lu sur les images du PDF : épreuve à questions, exercice + problème, 4 h, sans calculatrice).
- Contraintes de la session respectées : outils de lecture/écriture de fichiers uniquement ; aucun shell ni exécution utilisés ; aucun accès web. Forme appliquée : en-têtes `# BCE ECE — Mathématiques E (ESSEC-HEC) 2020 · Corrigé` / `· Corrigé guidé`, mention non officielle en italique, signature `**Rédaction** · mistral-large-4 high · vitesse non renseignée` ; sections `## Présentation du sujet` et `## Bilan` dans le brut et le guidé ; blocs `> [!INDICATION]`, `[!PIEGE]`, `[!METHODE]` et rappels de cours dans le guidé (10 961 octets, soit 2,16 fois le brut de 5 063 octets, au-delà du ratio de 1,2 exigé) ; LaTeX limité à des blocs `$$…$$` par paires, une relation par ligne, matrices en `pmatrix`, aucun `\begin{align}`, `\newcommand` ou TikZ ; aucun caractère de contrôle (les sauts de page de la source sont remplacés par des fins de ligne dans les citations).

## Tableau des problèmes

| Question | Problème | Gravité | Correction retenue |
|---|---|---|---|
| Ensemble de l'épreuve (numérotation des questions inconnue) | Énoncé illisible : `sujet.txt` réduit à la page de garde, à la pagination et à un paragraphe de la page 6 (699 octets) ; `sujet.pdf` = scan de 8 pages sans couche de texte lisible | majeure | Aucun corrigé question par question rédigé ; aucune section `### Q<n>` ouverte ; aucune question, donnée, figure ou réponse inventée ; limite signalée dans `## Présentation du sujet` et `## Bilan` du brut et du guidé |
| Page 6, paragraphe sur $G_n$ | Seul contenu mathématique lisible : définition de l'événement $G_n$ (A déclaré vainqueur s'il existe $t' \geq t$ où son cumul de problèmes résolus dépasse strictement celui de B depuis le début du jeu) ; le modèle aléatoire (loi des résolutions, indépendance, probabilités) est sur les pages illisibles | majeure pour toute question portant sur $G_n$ | Définition citée telle quelle dans les deux corrigés ; méthode déductible : comparer des cumuls de problèmes résolus à un instant donné ; aucune probabilité $\mathbb{P}(G_n)$ ni aucun résultat numérique calculé, faute de modèle lisible |

## Incertitudes

- Numérotation, intitulés et texte des questions de l'exercice et du problème : non lus.
- Consignes de la page 1 (date exacte de la session 2020, durée, calculatrice, documents autorisés) : non lues ; seul repère externe à la source, le corrigé publié de la session 2019 (code 288, lu sur images : épreuve de 4 h, sans calculatrice), qui ne vaut pas pour 2020.
- Données numériques, formules et figures de l'énoncé : non lues (les figures illisibles n'ont même pas de méthode déductible, faute de texte lisible autour).
- Le rapport de jury 2020 de l'épreuve (`288 - 2020 Maths E.pdf`) n'est pas présent dans le dépôt ; aucun bloc `[!JURY]` n'a donc été rédigé.

## Pour produire le corrigé complet

Fournir une transcription lisible de l'énoncé — un fichier `sujet.md` dans le dossier de l'épreuve, ou l'OCR du PDF `288.pdf` (par exemple via les outils habituellement utilisés en production, lecture du PDF page par page) — ou autoriser l'usage d'un outil d'OCR. Dès réception, le brut et le guidé seront rédigés question par question dans la numérotation exacte du sujet (`### Q<n>` puis `#### Solution`, indications graduées `> [!INDICATION]` ne donnant jamais le résultat, rappels de cours, guidé au moins 1,2 fois le brut), conformément à `docs/CORRIGES.md`.

## Erreurs de la production

- Erreurs majeures de contenu : 0 calculées (rien n'a été affirmé sur l'énoncé au-delà du paragraphe lisible de la page 6, cité sans interprétation).
- Erreurs mineures : 0.
- Questions non traitées : l'intégralité, pour cause de source illisible (1 blocage majeur, documenté ci-dessus) — et non par omission.
