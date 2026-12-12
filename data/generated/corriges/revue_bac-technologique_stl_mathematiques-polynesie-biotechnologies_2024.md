# Revue — Bac technologique STL — Mathématiques — Polynésie Biotechnologies 2024

Relecture des deux corrigés (brut et guidé) contre le sujet source `data/sources/annales/bac-technologique_stl_mathematiques-polynesie-biotechnologies_2024/sujet.txt`, lu en entier. Les documents du sujet sont des **images** dans l'extraction texte ; le PDF source (`sujet.pdf`, pages 6 à 13) a donc été lu en complément pour relever les figures : métabolisme hépatique (document 2), carte du plasmide (document 6), électrophorégramme (document 7) et courbes de bioluminescence (document 8). Aucun rapport de jury de cette épreuve n'était disponible : les blocs `[!JURY]` du guidé reposent sur des exigences générales de rédaction, sans citation ni attribution (conforme à `docs/CORRIGES.md`).

## Couverture des questions

- **19 questions** (Q1 à Q19) traitées dans les deux corrigés, dans la numérotation exacte du sujet, avec les titres de parties et de sous-parties (1., 1.1, 1.2, 1.3, 2., 2.1, 2.2, 2.3, 3., Partie II).
- Aucune question sautée ; les questions de calcul (Q1–Q3, Q13) sont traitées intégralement.
- Sections `## Présentation du sujet` et `## Bilan` présentes dans les deux fichiers ; signature conforme à la consigne.

## Données chiffrées rétablies depuis les figures

| Question | Document | Donnée retenue |
|---|---|---|
| Q5–Q6 | Document 2 (schéma) | Trois réactions : As → AsH₂ (As réductase, 2 GSH → GSSG) ; AsH₂ → AsCH₃ (As méthyl-transférase, X-CH₃ → XH₂) ; AsCH₃ → AsH₂-CH₃ (As réductase, 2 GSH → GSSG). Bilan : As + 4 GSH + X-CH₃ → AsH₂-CH₃ + 2 GSSG + XH₂. |
| Q13 | Document 6 (carte) | pBArsLuxAB = 7 355 pb ; sites PciI aux positions 125 et 6 138 → fragments de 6 013 pb et 1 342 pb. |
| Q14–Q15 | Document 7 (gel) | Piste 1 : deux bandes (≈ 6 000 pb et ≈ 1 300 pb) ; piste 2 : une bande (entre 6 000 et 8 000 pb). |
| Q16 | Document 8 (courbe) | Bactéries fraîches : ≈ 20 U.A. à 30 µmol·L⁻¹, ≈ 52 U.A. à 50, ≈ 95 U.A. à 80 ; seuil de 20 U.A. |
| Q17 | Document 8 (courbe) | Bactéries lyophilisées : maximum ≈ 15 U.A. vers 50 µmol·L⁻¹, toujours sous le seuil de 20 U.A. |

## Limites de la source

- Les valeurs lues sur les courbes (Q16, Q17) et sur l'électrophorégramme (Q15) sont des **lectures graphiques**, données à l'unité près. Elles sont cohérentes entre elles (somme des fragments = 7 355 pb ; seuil de 20 U.A. imposé par le sujet) mais restent à confronter au document original avant publication.
- Le point de franchissement du seuil de 20 U.A. par la courbe des bactéries fraîches se situe au voisinage de 30 µmol·L⁻¹ : la formulation « de l'ordre de 20 U.A. à 30 µmol·L⁻¹ » traduit cette lecture, sans affirmer une valeur exacte.
- Aucune figure SVG n'a été produite : les schémas nécessaires (Q11, Q18) sont donnés en blocs ` ```text ` conformes à la doctrine, et les schémas du sujet ne sont pas reconstitués.

## Décisions de rédaction

- **Titre** : l'intitulé imposé par la consigne (« Mathématiques ») est conservé dans le titre des fichiers ; la présentation précise qu'il s'agit de l'épreuve de spécialité STL **Biochimie, Biologie et Biotechnologies** (le contenu du sujet est biologique, aucun exercice de mathématiques n'y figure — écart probable entre le slug du fichier source et le contenu réel de l'épreuve, à signaler à l'ingestion).
- **Q3** : le sujet écrit `T(créatine; urine)` ; il s'agit d'une coquille, le taux demandé est celui de l'**arsenic** rapporté à la créatinine. Le corrigé le signale sans modifier la numérotation.
- **Q5** : la demi-équation d'oxydation est écrite avec les ions H⁺ ($2\,\text{GSH} \to \text{GSSG} + 2\,\text{H}^+ + 2\,\text{e}^-$), dans le formalisme simplifié du sujet (As / AsH₂). La demi-équation de réduction est donnée en complément pour expliciter le transfert d'électrons.
- **Q6** : les trois réactions du document 2 sont additionnées ; le bilan de matière est présenté en tableau avec la convention « négatif = consommé, positif = produit ».
- **Q13** : les tailles de fragments sont calculées à partir des positions de la carte (125 et 6 138) et de la taille totale (7 355 pb), avec contrôle de la somme.
- **Q17** : la conclusion est **négative** (bactéries lyophilisées inutilisables en l'état), justifiée par le maximum ≈ 15 U.A. inférieur au seuil de 20 U.A. ; une piste d'amélioration du protocole est mentionnée.
- **Q19** : traitée comme une question de synthèse argumentée organisée en idées (risques → évaluation → suivi), et non selon le gabarit « synthèse de textes » de `docs/CORRIGES.md`, qui ne s'applique pas à cette épreuve à questions.

## Contrôles de forme

- Titres `#` et lignes d'avertissement et de signature conformes ; aucune marque ni nom de site dans le contenu.
- LaTeX : `$$` par paires, **une seule relation par ligne de bloc**, pas de `\begin{align}`, `\newcommand` ni TikZ ; pas de matrices.
- Pas de caractères de contrôle ; encodage UTF-8 ; français soigné, sans emoji.
- Brut : aucune indication ni encadré pédagogique. Guidé : une à deux indications avant chaque solution, rappels de cours en tête de chaque grande partie, blocs `[!METHODE]`, `[!PIEGE]`, `[!JURY]` non systématiques, taille supérieure à 1,2 × le brut.
- Pas de `meta.json` (hors périmètre de la consigne) ; les métadonnées d'ingestion restent à produire par la chaîne habituelle.

## Bilan de la relecture

- **Erreurs bloquantes** : aucune.
- **Erreurs majeures** : aucune.
- **Points à vérifier avant publication** : (1) les valeurs lues sur les courbes du document 8 (Q16, Q17) ; (2) les tailles des bandes de l'électrophorégramme (Q15) ; (3) l'intitulé exact de la matière à l'ingestion (slug « mathematiques » vs contenu BBB).
