# Revue — Bac technologique STL — Mathématiques — Métropole — Antilles-Guyane Biotechnologies 2024

Relecture des deux corrigés (brut et guidé) contre le sujet source `data/sources/annales/bac-technologique_stl_mathematiques-metropole-antilles-guyane-biotechnologies_2024/sujet.txt` (lu en entier). Aucun rapport de jury de cette épreuve n'était disponible : les blocs `[!JURY]` du guidé reposent sur des exigences générales de rédaction, sans citation ni attribution (conforme à la doctrine de `docs/CORRIGES.md`).

## Couverture des questions

- **20 questions** (Q1 à Q20) traitées dans les deux corrigés, dans la numérotation exacte du sujet, avec les titres de parties et de sous-parties (1., 1.1, 1.2, 1.3, 2., 3., 3.1, 3.2, 4., Partie II).
- Aucune question sautée ; les deux questions de calcul (Q2, Q17) sont traitées intégralement.
- Sections `## Présentation du sujet` et `## Bilan` présentes dans les deux fichiers ; signature conforme à la consigne.

## Limites de la source (documents images)

Le sujet a été extrait en texte : les documents suivants sont des images, non reproductibles ni relues pixel par pixel :

| Question | Document | Effet sur le corrigé |
|---|---|---|
| Q8 | Document 4 — électronographie de *C. acnes* annotée A/B/C | La **correspondance exacte des lettres n'est pas établie** (elle dépend de l'image). Le corrigé donne la méthode et les trois structures attendues d'un bacille Gram positif (paroi/peptidoglycane, membrane plasmique, cytoplasme/nucléoïde). **Ne pas publier une légende A/B/C affirmée sans relecture de l'image.** |
| Q9, Q10 | Document 5 — graphiques métagénomiques (images) | Les réponses (perte de diversité sur peau acnéique ; bascule IA1 majoritaire / IA2 et II minoritaires) s'appuient sur les résultats publiés des deux sources citées par le sujet (Rozas et al. 2021 ; Dréno et al. 2020), cohérentes avec les questions suivantes du sujet lui-même (Q11, Q12, Q18). Les valeurs chiffrées des barres ne sont pas données. |
| Q14 | Document 6 — étapes de formation du bouton d'acné (image) | Le corrigé reconstitue la démonstration attendue (sébum → prolifération → TLR → interleukines → signes inflammatoires) à partir du texte de la partie 3.1 et du contexte ; le contenu fin du schéma n'a pas été relu. |
| Q16 | Représentations schématiques moléculaires du sujet (images) | La structure logique de l'édifice ELISA (anticorps de capture / interleukine-1 / anticorps de détection couplé à E) est établie par le protocole du document 7 ; la forme graphique exacte attendue (symboles imposés du sujet) n'a pas été relue. |
| Q17 | Document 7 — courbe d'étalonnage (image) | **La valeur numérique de la concentration IA1 n'est pas donnée** : le corrigé donne la méthode (projection de $A = 0{,}349$ sur la courbe, lecture en pg·mL⁻¹) et la borne de comparaison (résultat supérieur aux 40 et 30 pg·mL⁻¹ de IA2 et II, hiérarchie exploitée par Q18). **La valeur exacte lue sur la courbe doit être vérifiée avant toute publication** ; elle est volontairement omise plutôt qu'inventée. |

Aucune figure SVG n'a été produite (aucun schéma n'est reconstituable fidèlement depuis la source texte) ; les schémas nécessaires (Q13, Q16) sont donnés en blocs ` ```text ` conformes à la doctrine.

## Décisions de rédaction

- **Titre** : l'intitulé imposé par la consigne (« Mathématiques ») est conservé dans le titre des fichiers ; la présentation précise d'emblée qu'il s'agit de l'épreuve de spécialité STL **Biochimie, Biologie et Biotechnologies** (le contenu du sujet est biologique, aucun exercice de mathématiques n'y figure — écart probable entre le slug du fichier source et le contenu réel de l'épreuve, à signaler à l'ingestion).
- **Q7** : le sujet ne précise pas le mode d'apparition de la modification génétique ; le corrigé retient le mécanisme génétique du tableau (modification de la cible, lignée macrolide) et mentionne mutation spontanée et transfert horizontal comme voies possibles, sans trancher.
- **Q8** : la démarche attendue (identifier des structures) est donnée ; l'appariement des lettres est explicitement renvoyé à l'image.
- **Q17/Q18** : l'argument de Q18 est formulé en termes de hiérarchie (IA1 > IA2 > II), ce qui reste valable quelle que soit la valeur exacte lue ; la valeur absolue de IA1 reste à compléter à partir de la courbe.
- **Q19/Q20** : rédaction en chaîne causale numérotée et en synthèse organisée par idées, conformément aux attentes des compétences C4/C5 ; tous les extraits du document 8 sont cités avec auteur et date.

## Contrôles de forme

- Titres `#` et lignes d'avertissement et de signature conformes ; aucune marque ni nom de site dans le contenu.
- LaTeX : `$$` par paires, une relation par ligne de bloc, pas de `\begin{align}`, `\newcommand` ni TikZ ; pas de matrices.
- Pas de caractères de contrôle ; encodage UTF-8 ; français soigné, sans emoji.
- Brut : aucune indication ni encadré pédagogique. Guidé : une à trois indications avant chaque solution, rappels de cours en tête de chaque grande partie, blocs `[!METHODE]`, `[!PIEGE]`, `[!JURY]` non systématiques, taille ≥ 1,2 × le brut.
- Pas de `meta.json` (hors périmètre de la consigne) ; les métadonnées d'ingestion restent à produire par la chaîne habituelle.

## Bilan de la relecture

- **Erreurs bloquantes** : aucune.
- **Erreurs majeures** : aucune.
- **Points à vérifier avant publication** : (1) la légende A/B/C de la Q8 sur l'électronographie réelle ; (2) la valeur numérique de la concentration IA1 (Q17) lue sur la courbe d'étalonnage réelle ; (3) l'intitulé exact de la matière à l'ingestion (slug « mathematiques » vs contenu BBB).
