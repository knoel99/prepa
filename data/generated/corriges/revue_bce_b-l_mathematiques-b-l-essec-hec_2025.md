# Revue — bce_b-l_mathematiques-b-l-essec-hec_2025

Relecture de la production pour l'épreuve BCE B/L — Mathématiques B/L (ESSEC-HEC), session 2025 (code sujet 284).

## Résumé

Le corrigé brut et le corrigé guidé ont été produits dans la forme imposée (en-têtes, sections `## Présentation du sujet` et `## Bilan`), mais **aucune solution question par question n'a pu être rédigée** : l'énoncé de l'épreuve n'est lisible dans aucune source locale. Aucun contenu n'a été inventé, conformément à la règle « n'invente rien » ; la limite est signalée dans la présentation et le bilan des deux corrigés, et détaillée ci-dessous. Aucun `meta.json` n'a été produit (consigne explicite de la session).

## Inspection de la source

- `data/sources/annales/bce_b-l_mathematiques-b-l-essec-hec_2025/sujet.txt` : **206 octets**, contenu intégral (sauts de page remplacés par des fins de ligne) :

```text
Code sujet : 284
Pages 1/5 à 5/5 (« Tournez la page S.V.P. »)
IMPRIMERIE NATIONALE – 25 1178 – D'après documents fournis
```

- `data/sources/annales/bce_b-l_mathematiques-b-l-essec-hec_2025/sujet.pdf` : **2 358 363 octets**, 5 pages. L'outil de lecture de fichiers refuse les binaires (« Binary files are not supported »). Un agent lecteur délégué a confirmé qu'il s'agit d'un **scan : chaque page est une image JPEG pleine page (compression DCTDecode, environ 2480 px de large, niveaux de gris), sans couche de texte** — aucun énoncé n'est extractible en texte.
- Métadonnées du corpus (`src/bellecopie/corpus/banques_donnees/bce_archives_2025.py`) : épreuve « B/L — Mathématiques B/L (ESSEC-HEC) », 2025, sujet `https://www.concours-bce.com/sites/default/files/2025-04/284.pdf`, rapport `…/2025-10/284%20-%20Maths%20BL%20ESSEC.HEC%20Paris%202025.pdf`. Le mois `2025-04` confirme la session d'avril 2025.
- Comparaison : les sujets B/L maths des sessions 2020 à 2025 sont tous des scans (fichiers texte de 206 à 278 octets) ; la session 2026 de la même épreuve (`…_2026/sujet.txt`, 16 915 octets) dispose d'une couche de texte complète, ce qui montre ce que l'extraction aurait dû donner pour 2025 (page de garde, « un exercice et un problème », questions numérotées, formules).
- Outils indisponibles dans la session (refusés par le callback d'approbation) : recherche web, ouverture d'URL, connecteurs Google Drive et GitHub. Aucun shell ni exécution utilisés, conformément à la consigne.

## Tableau des problèmes

| Question | Problème | Gravité | Correction retenue |
|---|---|---|---|
| Ensemble de l'épreuve (numérotation des questions inconnue) | Énoncé illisible : `sujet.txt` réduit à la page de garde et à la pagination (206 octets) ; `sujet.pdf` = scan de 5 images pleine page sans couche de texte | majeure | Aucun corrigé question par question rédigé ; aucune section `### Q<n>` ouverte ; aucune question, donnée, figure ou réponse inventée ; limite signalée dans `## Présentation du sujet` et `## Bilan` du brut et du guidé |

## Incertitudes

- Numérotation, intitulés et texte des questions de l'exercice et du problème : non lus.
- Données numériques, formules et figures de l'énoncé : non lus (les figures illisibles n'ont même pas de méthode déductible, faute de texte lisible autour).
- Modalités exactes de l'épreuve 2025 (durée, calculatrice) : non lues ; seul repère externe à la source, la page de garde de la session 2026 voisine (4 h, calculatrice interdite).
- Le rapport de jury 2025 de l'épreuve (`284 - Maths BL ESSEC.HEC Paris 2025.pdf`) n'est pas présent dans le dépôt ; aucun bloc `[!JURY]` n'a donc été rédigé.

## Pour produire le corrigé complet

Fournir une transcription lisible de l'énoncé — un fichier `sujet.md` dans le dossier de l'épreuve, ou l'OCR du PDF `284.pdf` (par exemple via les outils habituellement utilisés en production, lecture du PDF page par page) — ou autoriser l'usage d'un outil d'OCR. Dès réception, le brut et le guidé seront rédigés question par question dans la numérotation exacte du sujet (`### Q<n>` puis `#### Solution`, indications graduées `> [!INDICATION]` ne donnant jamais le résultat, rappels de cours, bilan), conformément à `docs/CORRIGES.md`.

## Erreurs de la production

- Erreurs majeures de contenu : 0 calculées (rien n'a été calculé ni affirmé sur l'énoncé).
- Erreurs mineures : 0.
- Questions non traitées : l'intégralité, pour cause de source illisible (1 blocage majeur, documenté ci-dessus) — et non par omission.
