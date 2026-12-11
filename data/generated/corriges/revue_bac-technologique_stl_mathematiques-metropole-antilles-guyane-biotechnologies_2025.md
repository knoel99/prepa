# Revue du corrigé — Bac technologique STL — Mathématiques — Métropole — Antilles-Guyane Biotechnologies 2025

## Périmètre

Relecture des deux versions (brut et guidé) rédigées directement à partir du sujet 25-TL3BME1 (épreuve de Biochimie, Biologie et Biotechnologies). Le fichier `sujet.txt` a été lu en entier : les énoncés des 17 questions, les données et le texte des huit documents. Le `sujet.pdf` du même dossier a servi à lire les éléments graphiques et les schémas (documents 2 à 7), que l'extraction texte ne restitue pas. La relecture porte sur la fidélité des réponses au dossier et sur les lectures graphiques.

Nota : le dossier et l'intitulé de la fiche portent « Mathématiques », mais le sujet lui-même est l'épreuve **Biochimie, Biologie et Biotechnologies** (code 25-TL3BME1). L'en-tête imposé pour ce corrigé a été conservé tel quel ; le contenu traité est celui du sujet réel.

## Limites du texte extrait et vérification dans le PDF

| Pages et questions | Éléments absents ou dégradés dans `sujet.txt` | Lecture retenue et méthode |
| --- | --- | --- |
| Page 7, document 2, Q2–Q3 | La courbe $\ln D = f(t)$ est une image ; l'extraction ne garde que les graduations des axes. | Phase exponentielle (partie rectiligne) lue d'environ 60 min à 135 min. Pour $\mu$, deux points de la droite : $(75\ \text{min}\,;\,-0{,}45)$ et $(135\ \text{min}\,;\,1{,}35)$, soit $\mu \approx 0{,}030\ \text{min}^{-1}$ et $G \approx 23\ \text{min}$. Lecture graphique : les bornes de la phase exponentielle et la pente ont une incertitude ; une lecture voisine (début 60–75 min) donnerait $G$ dans la fourchette 23–25 min. L'ordre de grandeur et la conclusion (≈ 330 fois plus rapide que *C. metallidurans*) sont robustes. |
| Page 8, document 3, Q5–Q6 | Les cartes du plasmide pET-28a et des amplicons sont des images ; le texte garde les séquences du site de clonage et la mention « *merA* ne contient pas le site EcoRI ». | Lecture dans le PDF : site EcoRI unique dans le SCM, gène $\mathrm{Kan^{R}}$, origine OriC, extrémités cohésives GAATTC/CTTAAG de part et d'autre de l'amplicon. Raisonnement de clonage établi sur ces éléments. |
| Page 9, document 4, Q8 | L'électrophorégramme est une image ; le texte conserve la légende (PM, pistes 1–4, contrôle) et l'amplicon attendu de 741 pb. | Lecture du gel dans le PDF : bandes à ~741 pb (entre les repères 500 et 1000 pb) dans les **pistes 1 et 3** ; pistes 2, 4 et contrôle sans bande. D'où colonies 1 et 3 recombinantes, 2 et 4 non. Lecture graphique de la position des bandes signalée. |
| Page 10, document 5, Q10 | Le schéma des trois étapes et la légende (protéine d'intérêt, contaminants, compétiteur, anticorps immobilisés) sont dans une image. | Lecture dans le PDF : étape 1 = fixation spécifique de l'enzyme, fraction A = contaminants ; étape 2 = lavage, fraction B = contaminants résiduels ; étape 3 = élution par un **compétiteur**, fraction C = enzyme purifiée. La mention explicite du compétiteur vient du schéma. |
| Page 11, document 6, Q11–Q14 | Le spectre NADP⁺/NADPH et la courbe $c(\mathrm{NADPH}) = f(t)$ sont des images. | Spectre : à 340 nm seul le NADPH absorbe ; à 260 nm les deux formes absorbent — confirmé dans le PDF. Cinétique : $c$ part de $0{,}25\ \mathrm{mmol·L}^{-1}$ à $t=0$, période initiale rectiligne ≈ 2 min, $c(2\ \text{min}) \approx 0{,}08\ \mathrm{mmol·L}^{-1}$, d'où $v_i \approx 0{,}085\ \mathrm{mmol·L}^{-1}\mathrm{·min}^{-1}$. Lectures graphiques (durée de la période initiale et $\Delta c$) signalées. |
| Page 12, document 7, Q15 | La courbe $v_i = f(c(\mathrm{Hg}^{2+}))$ est une image. | Palier (saturation) lu à $v_{\max} \approx 0{,}165\ \mathrm{mmol·L}^{-1}\mathrm{·min}^{-1}$ (points : $c=1 \to 0{,}113$ ; $c=2 \to 0{,}144$ ; plateau au-delà de $c=5$). Supérieur à $0{,}134$ de *C. metallidurans* : enzyme recombinante au moins aussi efficace. Lecture graphique de l'ordonnée du palier signalée. |

## Points de fond contrôlés

- **Q1.** Lecture croisée du document 1 confirmée : *C. metallidurans* ne pousse qu'en milieu C anaérobiose (nitrates / $\mathrm{CO_2}$) → chimioautotrophe ; *E. coli* ne pousse qu'en milieu B (glucose, aéro- et anaérobiose) → chimiohétérotrophe. La correspondance avec le tableau des types trophiques (bas du document 1) est respectée.
- **Q3.** Le calcul applique les formules du document 2 ($\mu_{\text{expo}}$ et $G = \ln 2/\mu$). La conversion $128\ \text{h} = 7680\ \text{min}$ est explicite ; le rapport $\approx 330$ est cohérent avec l'ordre de grandeur attendu entre une entérobactérie à division rapide et une bactérie environnementale lente.
- **Q6 et Q9.** La cohérence entre les deux questions est vérifiée : le « plasmide vide » (vecteur religué sans insert) de la Q6 est bien réutilisé en Q9 pour expliquer les colonies résistantes sans amplicon. Le nombre « au moins trois plasmides » (vide, sens, antisens) est conforme au fait que la même enzyme coupe les deux bornes.
- **Q10.** La composition des trois fractions (contaminants, contaminants résiduels, enzyme purifiée) suit l'ordre fixer → laver → éluer et la légende du document 5 (compétiteur à l'élution).
- **Q11–Q12.** La spécificité du suivi à 340 nm et le sens de décroissance (NADPH réactif, oxydé en NADP⁺ ; absorbance proportionnelle à $c(\mathrm{NADPH})$ par Beer-Lambert) sont cohérents avec l'équation de réaction et la courbe du document 6.
- **Q14.** L'enchaînement « équation aux grandeurs → aux unités → aux valeurs numériques » répond littéralement à la consigne. La valeur absolue est explicitée (vitesse positive malgré $\Delta c < 0$). L'unité demandée ($\mathrm{mmol·L}^{-1}\mathrm{·min}^{-1}$) est respectée.
- **Q15.** La conclusion compare bien les deux $v_{\max}$ et ne se limite pas à la lecture du palier ; elle valide la fonctionnalité de l'enzyme recombinante, objectif de la démarche.
- **Q17.** La définition de la bioremédiation et les trois volets du document 8 (phyto-/mycoremédiation, valorisation par éco-catalyse, métaremédiation) sont exploités avec leurs données chiffrées (~50 % en six mois, coût en millions d'euros) et leurs auteurs. Aucune référence ni donnée n'est ajoutée au dossier.

## Choix de rédaction

- L'épreuve est traitée au **gabarit à questions** (`### Q`, `#### Solution`) : Q16 (diagramme opérationnel) et Q17 (question de synthèse) sont des réponses rédigées à l'intérieur de ce gabarit, et non une épreuve rédactionnelle distincte.
- Les schémas demandés (Q6, ligation ; Q16, diagramme opérationnel) et le diagramme de purification (Q10) sont rendus en **blocs texte** (` ```text `), le site ne rendant pas les figures TikZ et aucune figure SVG n'ayant été produite.
- Les valeurs issues des graphiques sont présentées comme des **lectures** et, lorsqu'une incertitude de lecture existe (phase exponentielle, période initiale, palier), une fourchette ou un ordre de grandeur est indiqué dans la solution.
- Aucune valeur, référence ni citation n'a été inventée ; les lectures graphiques reposent sur le PDF du sujet.

## Bilan de la revue

- Erreurs majeures : 0.
- Erreurs mineures : 0.
- Questions non traitées : 0 (les 17 questions sont traitées dans les deux versions).
- Réserves : lectures graphiques des documents 2, 4, 6 et 7, par nature approchées ; les méthodes et les conclusions ne dépendent pas d'une lecture au point près.
