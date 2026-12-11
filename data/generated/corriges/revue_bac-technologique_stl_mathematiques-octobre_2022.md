# Revue — Bac technologique STL (BBB) — Mathématiques (octobre) 2022

Relecture du corrigé brut et du corrigé guidé contre le sujet
`data/sources/annales/bac-technologique_stl_mathematiques-octobre_2022/sujet.txt`
(source texte sans OCR, 12 pages, code 22-TL3BNC1). Aucun rapport de jury n'est
disponible pour cette épreuve : aucun bloc `[!JURY]` ne cite ni n'attribue de
propos ; les deux blocs présents (Q15, Q16 du guidé) formulent des exigences
générales de rédaction sans guillemets ni attribution, conformément à la
doctrine (`docs/CORRIGES.md`, « Pas de fausse citation du jury »).

## Limites de la source (documents images non lisibles)

Le sujet a été extrait en texte sans OCR. Les documents suivants sont des
images sans texte exploitable :

| Document | Contenu illisible | Questions concernées | Traitement retenu |
|---|---|---|---|
| Document 1 | Figure du cycle de vie (numérotation des étapes) | Q1 | Les deux étapes sont identifiées à partir du texte du document 1 (sporulation en conditions défavorables, germination en conditions favorables) ; la correspondance avec la numérotation 1/2 de la figure est donnée comme la lecture la plus cohérente avec le texte et l'introduction du sujet, et la limite est signalée en regard de la question. |
| Document 3 | Courbe de croissance (seule l'étiquette de l'axe « Ln (cN(bactéries ; suspension)) » est du texte) | Q5, Q6 | La forme canonique d'une courbe de croissance (latence, exponentielle, stationnaire, déclin) est la seule déductible ; les allures sont décrites, aucune valeur numérique n'est inventée. |
| Document 4 | Photographies microscopiques des prélèvements 1 et 2 | Q5 | Attribution des formes sporulées au prélèvement 2 justifiée par le critère textuel (« la spore ne fixe pas les colorants de la coloration Gram »), la courbe du document 3 et la cohérence avec Q6/Q10 ; la limite est signalée. |
| Document 5a | Schéma des symboles (cupule, anticorps, toxine, substrat, produit coloré) | Q7 | L'édifice moléculaire est reconstitué en bloc `text` à partir de la liste des réactifs (document 5a) et de l'ordre du protocole (document 5b), tous deux intégralement textuels ; rien d'autre n'était nécessaire. |
| Document 7 | Schéma de la démarche de production du maïs transgénique (étapes 1 à 6, sites de coupure) | Q12, Q13, Q14 | Arguments donnés à partir du texte de l'énoncé (étapes 2 et 3, EcoRI, ampicilline, herbicide) et des critères standard du clonage ; positions exactes des sites non vérifiables, limite signalée sur Q12 et Q13. |

Aucune réponse n'est inventée sur ces figures : les réponses portent sur ce que
le texte du sujet permet d'établir, et chaque question concernée porte sa
mention de limite dans le brut comme dans le guidé.

## Incohérences et particularités de la source

1. **Dilutions du document 6 contre protocole du document 5b (majeure, source).**
   Le protocole indique que les deux surnageants sont « dilué[s] au 1/100 » ;
   l'en-tête du tableau du document 6 porte « Surnageant du prélèvement 1
   **dilué au 1/10** » et « Surnageant du prélèvement 2 dilué au 1/100 ». Le
   corrigé retient les dilutions du document 6 (Fd = 10 et Fd = 100), le
   document des résultats étant celui qui porte les données à exploiter pour la
   question Q9. Avec l'hypothèse alternative (1/100 pour les deux), c₁ vaudrait
   0,49 µmol·L⁻¹ au lieu de 0,049 ; le résultat du prélèvement 2 et tout le
   raisonnement de Q10 sont inchangés. Point à signaler au lecteur ; aucune
   correction du sujet n'est possible à ce stade.
2. **Libellé de matière (mineure, source).** Le slug de l'épreuve porte
   « mathématiques » mais le document source est l'épreuve de spécialité STL
   « Biochimie, biologie et biotechnologies » (code 22-TL3BNC1, page de garde
   et contenu). Le titre imposé par la consigne a été conservé tel quel ; la
   présentation des deux corrigés décrit l'épreuve réelle (BBB), sans la
   renommer.
3. **Absorbance du prélèvement 1 (mineure, attendue).** A₁ = 0,001 est à la
   limite de détection (blanc = 0,000). C'est interprété dans Q10 comme une
   concentration quasi nulle, ce qui est l'objet même de la question.
4. **Sessions 2020/2021** : sans objet, la session portée par le sujet est 2022.

## Contrôles de forme

- En-tête, avertissement et signature conformes : `# Bac technologique STL —
  Mathématiques (octobre) 2022 · Corrigé` / `· Corrigé guidé`,
  `*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*`,
  `**Rédaction** · DeepSeek V4.1 Flash via Fireworks Nexus high · vitesse
  standard`, identiques dans les deux fichiers.
- Sections `## Présentation du sujet` et `## Bilan` présentes dans le brut et
  le guidé ; gabarit à questions (`### Q<n>` puis `#### Solution`) pour les
  16 questions, dans la numérotation exacte du sujet (Q1 à Q16, titres de
  parties repris). Aucun gabarit rédactionnel : l'épreuve est à questions
  (Q16, bien que « question de synthèse », est numérotée dans le sujet et
  traitée en `### Q16`).
- Longueur : le guidé contient indications graduées (1 à 3 par question),
  rappels de cours par partie, blocs `[!METHODE]`, `[!PIEGE]` et `[!JURY]`
  non systématiques, et dépasse 1,2 fois la taille du brut.
- LaTeX : pas de `\begin{align}`, `\newcommand` ni TikZ ; pas de matrices ;
  blocs `$$…$$` par paires, une relation par ligne (Q9 : équation puis valeur
  sur deux blocs distincts) ; unités en `\mu\mathrm{mol}\cdot\mathrm{L}^{-1}`.
- Aucun caractère de contrôle ; encodage UTF-8 ; pas d'emoji ; aucune marque
  ni nom de site dans le contenu.
- Figures : aucune figure SVG produite (aucun document source lisible ne le
  justifie ; les schémas demandés — Q7, Q13, Q11 — sont des réponses en bloc
  `text` fidèles aux symboles décrits par le texte, comme le permet le format
  technique de `docs/CORRIGES.md`). Pas de méta.json, conformément à la
  consigne du lot.
- Choix du candidat : le système de choix (Q1\*–Q4\*, Q5\*\*/Q7\*\*/Q13\*\*/Q15\*\*,
  Q6\*\*\*–Q14\*\*\*) est restitué dans les deux présentations ; le corrigé traite
  les seize questions, sans laisser croire qu'un candidat doit toutes les
  traiter.

## Vérifications de fond

- **Q2** : seuils de 60 °C (formes végétatives) et 80 °C (formes sporulées)
  repris mot pour mot de la remarque du document 2 ; le raisonnement de
  sélection est complet (destruction, survie, germination).
- **Q4** : rôle de la L-sérine déduit de la seule différence de composition
  entre les milieux (document 2b) et des observations (document 2c) : milieu
  sélectif inhibant les autres bactéries du sol.
- **Q9** : équation aux grandeurs recopiée du document 6 ; application
  numérique refaite : 0,001/0,510 × 2,50 × 10 = 0,049 µmol·L⁻¹ ;
  0,420/0,510 × 2,50 × 100 = 205,9 ≈ 2,1 × 10² µmol·L⁻¹ ; domaine de
  linéarité [0,000 ; 1,200] vérifié pour les quatre absorbances.
- **Q10** : rapport des concentrations ≈ 4 200 (206/0,049) ; le corrigé dit
  « environ 4 000 fois », ordre de grandeur exact.
- **Q14** : le gène de résistance à l'herbicide, porté par le vecteur, n'est
  pas nommé par le sujet (document 7 illisible) : la réponse le présente
  comme porté par le vecteur, ce qui est l'hypothèse standard du clonage
  végétal et la seule cohérente avec la sélection par l'herbicide.
- **Q16** : tous les faits mobilisés (dates 2007–2011, avis du 23 novembre
  2012, espèces prédatrices citées, refuge, lutte « de confort », pH alcalin
  / acide, 48 h) proviennent du document 8 ou de l'introduction du sujet ;
  aucune référence extérieure n'est ajoutée.

## Synthèse

- Erreurs bloquantes : 0.
- Erreurs majeures : 0 dans les corrigés (une incohérence **de la source**,
  dilutions du document 6, documentée ci-dessus avec le choix retenu).
- Erreurs mineures : 0 ; une réserve de lecture (numérotation des étapes de la
  figure du document 1) signalée en regard de Q1.
- Questions non traitées : 0 sur 16.
- Limites documentées : cinq documents images non lisibles, traités par
  méthode et éléments déductibles, limites signalées dans les deux corrigés.
