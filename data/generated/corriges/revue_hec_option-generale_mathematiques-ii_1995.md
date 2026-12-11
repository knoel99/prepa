# Revue — hec_option-generale_mathematiques-ii_1995

Relecture de la production IA pour l'épreuve HEC, option générale, Mathématiques II, session 1995
(slug `hec_option-generale_mathematiques-ii_1995`). Il n'y a pas de copie IA source (.tex) pour ce
sujet : la revue porte donc sur la source elle-même et sur les deux corrigés produits.

## Résumé

La source textuelle du sujet est illisible : `data/sources/annales/hec_option-generale_mathematiques-ii_1995/sujet.txt`
ne fait que 6 octets (six caractères de contrôle « form feed », 0x0C, et aucun texte), et
`sujet.pdf` (28 086 076 octets) est un scan dont aucune couche de texte n'est extractible à la
lecture (images pleine page CCITTFax 300 dpi, flux de contenu FlateDecode, signets et xref dans des
objets compressés). **0 question lisible, 0 question traitée.** Conformément à la consigne
« n'invente rien », les deux corrigés ne contiennent aucun énoncé, aucune numérotation, aucun
résultat ni aucune valeur numérique fabriqués ; ils constatent le blocage et la limite est signalée
ici. Aucune erreur de calcul à corriger puisqu'aucun calcul n'a été produit.

## Tableau des problèmes

| Question | Problème | Gravité | Correction retenue |
|---|---|---|---|
| Toutes (Q1…Qn, n inconnu) | Source illisible : le texte extrait ne contient que des caractères de contrôle ; le PDF est un scan sans couche de texte. Aucune question, donnée ou figure n'est identifiable. | Majeure (blocage, cause externe : extraction OCR non effectuée dans ce dossier) | Aucune section `### Q<n>` produite ; le constat est écrit dans la présentation et le bilan du brut et du guidé ; aucune réponse inventée. |
| — | Risque de fabrication d'un corrigé « vraisemblable » à partir d'annales HEC voisines (1989, 1992) ou de mémoire. | Majeure si commis | Écarté explicitement : piège signalé dans le guidé (`[!PIEGE]`). |

## Vérifications effectuées

- Lecture en entier de `sujet.txt` : 6 octets, contenu = six caractères 0x0C, aucun caractère de
  texte (pas de titre d'épreuve, pas d'énoncé, pas de question).
- Lecture du PDF par tranches : en-tête PDF 1.7 ; pages composées d'une image pleine page
  (CCITTFaxDecode, 300 dpi, plusieurs résolution d'images selon les pages) et de flux de contenu
  compressés en FlateDecode ne contenant aucun texte ; table de xref en xref stream et objets
  (dont les signets) en ObjStm compressés. Aucune chaîne de l'énoncé n'est lisible.
- Recherche d'une autre extraction dans le dépôt : `data/generated/subjects/` (vide, README seul),
  `data/sources/annales/_autres-banques/` (README seul), `data/generated/conversions/` (journaux de
  lots 2026, sans ce sujet), dossiers HEC voisins (1989, 1992, 1994, 1996… : sujets différents). Aucun
  doublon textuel du sujet 1995.
- Contrôle de forme des deux fichiers produits : en-têtes conformes, sections
  `## Présentation du sujet` et `## Bilan` présentes dans le brut et le guidé, aucun bloc
  `[!INDICATION]` dans le brut, indications présentes avant chaque `#### Solution` du guidé,
  taille du guidé ≈ 2,2 fois celle du brut (≥ 1,2 requis), aucun caractère de contrôle, aucune
  formule `$$` isolée (aucune formule bloc utilisée).

## Incertitudes

- Le nombre de questions, la durée exacte de l'épreuve, les données numériques et les figures du
  sujet 1995 sont inconnus : ils ne figurent dans aucune source lisible de ce dossier. Rien n'en a
  été déduit.
- On ne peut pas exclure que le PDF contienne une couche de texte cachée illisible à la lecture
  seule (polices sans table ToUnicode) ; à la lecture effectuée, aucune chaîne n'est accessible.

## Limite signalée

Texte et figures illisibles : ici, **l'intégralité du texte du sujet est illisible** (extraction
vide + scan sans couche de texte). Méthode et réponse ne sont déductibles d'aucun passage ; selon la
consigne, rien n'a été inventé. Pour produire un corrigé complet, il faut d'abord une transcription
lisible du scan (OCR page par page) ou le PDF texte officiel de la banque, puis régénérer
`sujet.txt` et rédiger brut et guidé à partir de la liste exacte des questions.
