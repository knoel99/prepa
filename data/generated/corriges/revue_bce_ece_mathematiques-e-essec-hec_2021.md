# Revue — bce_ece_mathematiques-e-essec-hec_2021

Relecture de la production pour l'épreuve BCE ECE — Mathématiques E (ESSEC-HEC), session 2021 (code sujet 288).

## Résumé

Le corrigé brut et le corrigé guidé ont été produits dans la forme imposée (en-têtes, sections `## Présentation du sujet` et `## Bilan`), mais **aucune solution question par question n'a pu être rédigée** : l'énoncé de l'épreuve n'est lisible dans aucune source locale. Aucun contenu n'a été inventé, conformément à la règle « n'inventer rien » ; la limite est signalée dans la présentation et le bilan des deux corrigés, et détaillée ci-dessous. Aucun `meta.json` n'a été produit (consigne explicite de la session).

## Inspection de la source

- `data/sources/annales/bce_ece_mathematiques-e-essec-hec_2021/sujet.txt` : **239 octets**, lu en entier, contenu intégral (sauts de page remplacés par des fins de ligne) :

```text
Code sujet : 288
Pages 1/7 à 7/7 (« Tournez la page S.V.P. » aux pages 1, 3 et 5)
IMPRIMERIE NATIONALE – 21 1230 – D'après documents fournis
```

(dans l'extraction d'origine, « IMPRIMERIE NATIONALE » apparaît en capitales espacées). Aucune autre chaîne : ni consignes de la page 1, ni exercice, ni problème, ni question numérotée, ni donnée numérique, ni figure.

- `data/sources/annales/bce_ece_mathematiques-e-essec-hec_2021/sujet.pdf` : **3 088 040 octets**, 7 pages. L'outil de lecture de fichiers refuse les binaires (« Binary files are not supported ») ; avec les seuls outils de lecture/écriture de fichiers de cette session, le corps scanné des 7 pages est illisible.
- Métadonnées du corpus (`src/bellecopie/corpus/banques_donnees/bce_archives_2021.py`) : épreuve « ECE — Mathématiques E (ESSEC-HEC) », 2021, sujet `https://www.concours-bce.com/sites/default/files/2021-05/288.pdf`, rapport `…/2021-10/288%20-%202021%20Math%C3%A9matiques%20E%20ESSEC.HEC%20Paris.pdf`. Le mois `2021-05` confirme la session de mai 2021. Le rapport de jury n'est pas présent dans le dépôt local.
- Contrôle croisé : les extractions texte des autres sessions de la même épreuve, lues directement, sont des moignons de même forme — 2018 (code 289, 5 pages, 197 octets), 2019 (code 288, 5 pages, 238 octets), 2020 (code 288, 8 pages, 699 octets, avec un unique paragraphe extrait en page 6 : « Le groupe de mineurs A est ensuite déclaré vainqueur… »). Le PDF 2021 est donc bien un scan : il ne s'agit pas d'une extraction défectueuse propre à cette session.
- Doctrine et forme lus : `docs/CORRIGES.md`, `data/generated/corriges/_ref/exemple_brut.md`, `data/generated/corriges/_ref/exemple_guide.md` ; précédent de lot `data/generated/corriges/_lot/bce_b-l_mathematiques-b-l-essec-hec_2021/` (même session 2021, même situation de source scannée) et lot publié `data/generated/corriges/_lot/bce_ece_mathematiques-e-essec-hec_2019/` (corrigé de la session 2019 lu sur les images du PDF).
- Contraintes de la session respectées : outils de lecture/écriture de fichiers uniquement ; aucun shell ni exécution utilisés ; aucun accès web.

## Tableau des problèmes

| Question | Problème | Gravité | Correction retenue |
|---|---|---|---|
| Ensemble de l'épreuve (numérotation des questions inconnue) | Énoncé illisible : `sujet.txt` réduit à la page de garde et à la pagination (239 octets) ; `sujet.pdf` = scan de 7 pages sans couche de texte lisible | majeure | Aucun corrigé question par question rédigé ; aucune section `### Q<n>` ouverte ; aucune question, donnée, figure ou réponse inventée ; limite signalée dans `## Présentation du sujet` et `## Bilan` du brut et du guidé |

## Incertitudes

- Numérotation, intitulés et texte des questions de l'exercice et du problème : non lus.
- Consignes de la page 1 (date exacte de la session 2021, durée, calculatrice, documents autorisés) : non lues ; seul repère externe à la source, le corrigé publié de la session 2019 (code 288, lu sur images : épreuve de 4 h, sans calculatrice), qui ne vaut pas pour 2021.
- Données numériques, formules et figures de l'énoncé : non lus (les figures illisibles n'ont même pas de méthode déductible, faute de texte lisible autour).
- Le rapport de jury 2021 de l'épreuve (`288 - 2021 Mathématiques E ESSEC.HEC Paris.pdf`) n'est pas présent dans le dépôt ; aucun bloc `[!JURY]` n'a donc été rédigé.

## Pour produire le corrigé complet

Fournir une transcription lisible de l'énoncé — un fichier `sujet.md` dans le dossier de l'épreuve, ou l'OCR du PDF `288.pdf` (par exemple via les outils habituellement utilisés en production, lecture du PDF page par page) — ou autoriser l'usage d'un outil d'OCR. Dès réception, le brut et le guidé seront rédigés question par question dans la numérotation exacte du sujet (`### Q<n>` puis `#### Solution`, indications graduées `> [!INDICATION]` ne donnant jamais le résultat, rappels de cours, guidé au moins 1,2 fois le brut), conformément à `docs/CORRIGES.md`.

## Erreurs de la production

- Erreurs majeures de contenu : 0 calculées (rien n'a été calculé ni affirmé sur l'énoncé).
- Erreurs mineures : 0.
- Questions non traitées : l'intégralité, pour cause de source illisible (1 blocage majeur, documenté ci-dessus) — et non par omission.
