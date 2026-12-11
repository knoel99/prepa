# Revue — Bac technologique STI2D — 2023-AC - Etude d'une école 2023

## Périmètre

Corrigé original : aucune copie IA source n'a été fournie, la relecture porte donc sur les deux versions rédigées dans cette session. Elles couvrent les dix questions de l'oral de contrôle 2023-19-AC (Q1 à Q5 pour les enseignements communs, Q6 à Q10 pour l'enseignement spécifique Architecture et construction) et les documents DTR1 à DTR6. L'extraction texte `data/sources/annales/bac-technologique_sti2d_2023-ac---etude-d-une-ecole_2023/sujet.txt` a été lue en entier. Les pages 2 et 5 à 10 du PDF du même dossier (`sujet.pdf`) ont été lues pour les éléments graphiques absents du texte. Aucun rapport de jury n'existe pour cet oral : les deux encadrés `[!JURY]` du guidé (Q6 et Q10) énoncent des exigences générales, sans guillemets ni attribution.

## Limites de l'extraction texte

| Questions | Élément absent ou incomplet dans l'extraction | Lecture sur le PDF |
|---|---|---|
| Q1, Q7, Q9, Q10 | Diagramme des exigences DTR1 (figure 2) : seule la légende est extraite. | Page 5, diagramme SysML imprimé pivoté, lisible. Exigences 1 (école maternelle et élémentaire de 240 personnes), 1.1 (ossature bois), 1.2 (respect de la RT2012 et du label E+C-), 1.2.1 (Bbio max = 75, Cep max = 100 kWh/m²/an), 1.2.2 (E3 avec BEPOSmax = 67,9 kWh/m²/an, C2 avec Eges max = 955,5 kg eq CO2/m²), 1.3 (VMC double flux, membrane anti-radon, produits de finition intérieure A+), 1.4 (isolation des murs et du plancher haut, plafonds rayonnants, débord de toiture sud L = 2,44 m), 1.5 (conception bioclimatique, équipement hydro-économe, eaux pluviales par noue et rétention pour l'arrosage, matériaux moins carbonés, toiture largement solarisée, chantier à faible impact), 1.6 (PMR, réglementation en vigueur), 1.7 (coût inférieur à 1,6 M€, entretien et exploitation limités, bâtiment performant, lien social, entreprises RSE). |
| Q2 | Figure 3 (niveaux du label) absente ; les encadrés de la figure 4 sont bien extraits. | Page 6 : triangle avec la RT2012 à la base, niveaux Énergie 1 à 4 et Carbone 1 et 2, Énergie 3 et Carbone 2 encadrés en rouge. |
| Q6 | Figure 5 (coupe du mur) absente ; tableau 3 extrait avec un alignement approximatif. | Page 8 : bardage 22 mm, double tasseautage 2 × 30 mm, pare-pluie, OSB 15 mm, ossature 145/45 mm avec isolant de 145 mm entre montants, membrane d'étanchéité à l'air, doublage de 100 mm dont 60 mm d'isolant ; 342 mm au total. Les valeurs du tableau 3 et les cases grisées « négligeable » sont confirmées. |
| Q8, Q9 | Figures 7 et 8 : seules la formule et la cote H = 3,10 m sont extraites. | Page 9 : rayon limite passant par l'extrémité du débord, h2 mesurée au pied du vitrage, L comptée depuis le nu du mur ; soleil d'hiver h1 plus bas ; H = 3,10 m entre le niveau 0 du rez-de-chaussée et la cote +3,10 m. |
| Q10 | Tableau 4 correctement extrait. | Page 10 : valeurs confirmées. |

Lectures incertaines, sans effet sur les réponses : le sigle qui précède « A+ » dans l'exigence 1.3 est peu lisible, les corrigés écrivent « produits de finition intérieure classés A+ » ; le libellé complet de la cote +3,10 m de la figure 8 n'est pas reproduit.

## Écarts du sujet et conventions retenues

- **Q10, intitulé du tableau 4** : la ligne de l'indicateur carbone porte l'intitulé « BEPOS3 », recopié de la ligne énergie, alors que la question parle de « Eges2 ». Les corrigés la lisent comme l'indicateur Eges du niveau C2 (maximum de 955,5 kg eq. CO₂ par m² de surface de plancher, identique à l'exigence 1.2.2 du DTR1) et signalent l'erreur.
- **Q10, formule du gain** : non donnée ; retrouvée sur les lignes Bbio et Cep déjà remplies, (max − valeur)/max, qui redonne exactement 18,80 % et 30,60 %.
- **Q10, rapprochement avec la figure 4** : le gain BEPOS de 41,1 % est présenté comme cohérent avec la description du niveau E3 pour un ERP (40 % de réduction des consommations), sans en faire le critère : les deux pourcentages n'ont pas forcément la même référence, et le critère décisif reste BEPOS ≤ BEPOSmax.
- **Q6, résistances superficielles** : le tableau 3 fournit Rse = 0,040 et Rsi = 0,13 ; elles sont incluses (6,48 m²·K·W⁻¹). La valeur sans elles (6,31) est donnée aussi ; la conclusion ne change pas. Le calcul par couches homogènes ignore les montants qui traversent l'isolant de 145 mm ; le guidé le signale sans le chiffrer, faute de données sur le bois des montants.
- **Q6, préconisation** : la figure 6 est traitée comme une préconisation de conception (R > 4 pour les murs), conformément à son titre, et non comme une exigence réglementaire par paroi.
- **Q2, les deux critères** : interprétés comme les deux axes du label absents de la RT2012, Énergie (bilan BEPOS) et Carbone (Eges), conformément aux figures 3 et 4 et au tableau 4.
- **Q5, question ouverte** : un intérêt principal (filière sèche, chantier rapide et propre) et d'autres réponses recevables, sans chiffre comparatif inventé sur la durée des chantiers.
- **Connaissances extérieures au dossier** : définitions générales seulement (trois exigences et cinq usages de la RT2012, indicateurs du label E+C-, formule du Bbio, définition du développement durable, succession par la RE2020, coefficient 2,58 de l'électricité en énergie primaire dans la RT2012, cité dans le bilan du guidé). La remarque saisonnière de Q9 dans le guidé repose sur une latitude arrondie à 47° N et sur la hauteur du soleil à midi solaire ; elle est présentée comme un ordre de grandeur. Aucune donnée chiffrée n'est ajoutée sur le projet lui-même.

## Contrôles numériques

| Grandeur | Calcul | Résultat |
|---|---|---|
| Coût | 1 584 000 € face au plafond de 1 600 000 € | sous le plafond, marge de 16 000 € |
| Rapport des GWP | 92,2/17,3 | 5,33 |
| Réduction du GWP | 74,9/92,2 | 81,2 % |
| R OSB | 0,015/0,13 | 0,1154 |
| R isolant 145 mm | 0,145/0,032 | 4,5313 |
| R isolant 60 mm | 0,060/0,037 | 1,6216 |
| R placo | 0,013/0,300 | 0,0433 |
| R paroi | 0,040 + 0,1154 + 4,5313 + 1,6216 + 0,0433 + 0,13 | 6,4816 m²·K·W⁻¹ (6,3116 sans Rsi ni Rse) |
| U | 1/6,4816 | 0,154 W·m⁻²·K⁻¹ |
| L | 3,10/tan 52° = 3,10/1,2799 | 2,422 m |
| h limite | arctan(3,10/2,44) | 51,8° |
| Gain Bbio (contrôle) | 14,1/75 | 18,80 % |
| Gain Cep (contrôle) | 30,6/100 | 30,60 % |
| Gain BEPOS | 27,9/67,9 | 41,09 % |
| Gain Eges | 58,3/955,5 | 6,10 % |

## Contrôles de forme

- En-têtes, mention non officielle et signature conformes à la consigne dans les deux versions ; `## Présentation du sujet` et `## Bilan` présents dans le brut et dans le guidé.
- Dix `### Q` et dix `#### Solution` dans chaque version ; dans le guidé, au moins un `> [!INDICATION]` précède chaque solution ; aucun encadré dans le brut.
- Blocs `$$` appariés (15 blocs dans le brut, 16 dans le guidé), aucun `$` isolé ; une relation par ligne de bloc, les calculs en plusieurs étapes passant par `aligned` ; ni `\begin{align}`, ni `\newcommand`, ni TikZ ; aucun caractère de contrôle.
- Pas de fichier `meta.json`, conformément à la consigne.
