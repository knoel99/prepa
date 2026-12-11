# Revue — Bac technologique STL — Mathématiques (septembre) 2022

Relecture du corrigé brut et du corrigé guidé (`corrige-brut_…`, `corrige-guide_…`) contre le sujet `data/sources/annales/bac-technologique_stl_mathematiques-septembre_2022/sujet.txt`, lu en entier. Corrigé **original** (pas de copie IA source à relire) : la revue vérifie donc l'exactitude des réponses, les calculs, la cohérence avec le sujet et les limites de la source.

## Vérifications effectuées

**Conformité au sujet** :

- les 18 questions Q1–Q18 sont traitées, dans l'ordre et la numérotation exactes du sujet, y compris les questions laissées au choix du candidat (C1 : Q1, Q11, Q14, Q17 ; C3 : Q5, Q8, Q9, Q13, Q15 ; C4 : Q3, Q6, Q7, Q10) — la doctrine impose de traiter toutes les questions ;
- les titres de partie du sujet sont conservés (« 1. Utilisation des BALOs par action directe… », « 2. Activité antibactérienne… », « Partie 2 – Question de synthèse ») ;
- le brut ne contient aucun encadré pédagogique ; le guidé suit le gabarit à questions (indications graduées, `#### Solution`, `[!METHODE]`/`[!PIEGE]`/`[!JURY]` non systématiques, rappels de cours par section, Présentation et Bilan dans les deux) ; le guidé est nettement plus long que le brut (≥ 1,2×) ;
- aucune donnée du sujet n'est contredite ; les unités et le vocabulaire du sujet sont respectés (atténuance, cellules·mL⁻¹, cN, HRP, TMB).

**Calculs (vérifiés indépendamment)** :

- Q4 : $0{,}700 \times 1{,}2\cdot 10^{9} = 8{,}4\cdot 10^{8}$ (cohérent avec le tableau du document 3) ; $0{,}124 \times 1{,}2\cdot 10^{9} = 1{,}488\cdot 10^{8} \approx 1{,}5\cdot 10^{8}$ cellules·mL⁻¹ ; facteur $8{,}4/1{,}488 = 5{,}65 \approx 5{,}6$ ; domaine de validité de la relation (0,050–0,800) vérifié pour les deux atténuances ;
- Q5 : rapports recalculés — 2,0 ; ≈ 2,0 ; 2,0 ; ≈ 2,0 ; ≈ 2,4 ; tous ≥ 2, aucun inventé ;
- Q16 : cohérence vérifiée dans les deux sens — pour la fraction 2, $v_{i,2} = 3{,}24\cdot 10^{-6}$ mol·L⁻¹·s⁻¹ correspond à la pente $3{,}24\cdot 10^{-6} \times 1100 = 3{,}56\cdot 10^{-3}$ s⁻¹, et l'équation aux unités aboutit bien à mol·L⁻¹·s⁻¹ ;
- aucune référence externe inventée : l'argumentation de Q18 ne mobilise que le document 8 (note du Sénat n° 24 de mars 2021, note France Stratégie n° 299 de novembre 2012, communication LEEM du 24/11/2017), sans ajout de faits non sourcés.

## Limites de la source (sujet extrait en texte sans OCR)

Le sujet textuel ne contient ni le cycle du document 1 (schéma), ni la courbe du document 2, ni les symboles du document 4c, ni l'histogramme du document 5, ni la gélose du document 6, ni les droites du document 7c. Règle appliquée : méthode donnée, réponse déductible du texte indiquée, rien inventé.

| Question | Limite | Traitement retenu |
|---|---|---|
| Q1 | cycle du document 1 en image | les légendes textuelles du document (périplasme, multiplication et lyse, forme intermédiaire) suffisent à établir le parasitisme ; aucun détail du schéma n'est invoqué qui ne soit dans le texte |
| Q2 | courbe du document 2 en image | l'argument sur l'échelle semi-log et la méthode ($t_g$ lu par doublement de $D$) sont complets ; l'estimation reste à l'**ordre de grandeur** (« quelques dizaines de minutes », valeur type ≈ 30 min pour *S. aureus* en milieu riche à 30 °C), explicitement présentée comme non lisible dans la source — **aucune valeur précise inventée** |
| Q3 | idem Q2 | conclusion (croissance inchangée) déductible de la suite du sujet (Q5–Q6 et le critère du document 3) ; le mécanisme Gram + / Gram − s'appuie sur le document 1 et l'introduction du sujet, pas sur la courbe |
| Q8 | symboles du document 4c en image | l'édifice est décrit en texte (ordre antigène → anticorps anti-BALOs → anti-Ig humaines–HRP) avec un schéma ASCII minimal ; les symboles exacts du document ne sont pas reproduits |
| Q11 | histogramme du document 5 en image | conclusion qualitative (barre « surnageant » très inférieure à « milieu standard ») ; **aucun pourcentage chiffré inventé** |
| Q14 | gélose du document 6 en image | lecture (halo pour la fraction 1, pas de halo pour la fraction 2) cohérente avec l'ensemble du sujet : la fraction 2 garde une vitesse non nulle sur le petit substrat L-BAPNA (donnée du document 7), nuance explicitée pour éviter la contradiction |
| Q16 | droites du document 7c en image | équations aux grandeurs, unités et valeurs numériques complètes (ε = 1100 L·mol⁻¹·cm⁻¹, l = 1 cm) ; seule manque la **lecture de la pente** $p_1$ ; la réponse finale est donnée sous forme $v_{i,1} = p_1/1100 > 3{,}24\cdot 10^{-6}$ mol·L⁻¹·s⁻¹, **aucune pente inventée** |

## Points de vigilance signalés

- **Q2 (mineur)** — l'ordre de grandeur « 30 min » du temps de génération est une valeur de référence usuelle, pas une lecture du document : elle est présentée comme telle dans le corrigé et dans cette revue. À remplacer par la lecture réelle si le document 2 devient disponible.
- **Q8 (mineur)** — la question demande l'édifice « pour un sérum contenant des anticorps anti-BALOs » ; le corrigé interprète (comme le sous-entend l'exercice, qui isole la spécificité de fixation) un sérum **ne contenant pas** d'anticorps anti-tétaniques. Strictement, les 25 sérums contiennent tous des anti-tétaniques (Q7 : 51 µg·mL⁻¹, vaccination obligatoire) : l'interprétation retenue est celle qu'exige la logique de la question (montrer la spécificité de l'édifice dans chaque cupule), et elle est cohérente avec la conclusion demandée en Q9. Un candidat peut mentionner les deux cas ; le corrigé pourrait le préciser d'une phrase en Q8.
- **Q14/Q16 (mineur)** — la nuance « activité d'une fraction sur les protéines du lait vs sur un petit substrat synthétique » est un apport du corrigé (non demandé explicitement) : elle est nécessaire pour rendre cohérentes la donnée $v_{i,2} = 3{,}24\cdot 10^{-6}$ du document 7 et l'absence de halo de la fraction 2 sur la gélose au lait. Elle est présentée comme nuance, pas comme donnée du sujet.
- **En-tête (mineur)** — le titre imposé « Mathématiques (septembre) 2022 » suit le libellé du registre et le slug (`bac-technologique_stl_mathematiques-septembre_2022`) ; le contenu du sujet (code 22-TL3BME3) est l'épreuve d'enseignement de spécialité de la série STL (Biochimie, Biologie et Biotechnologies), à dominante biologie/biochimie. La Présentation des deux corrigés décrit le sujet tel qu'il est (spécialité STL, 3 h, 13 pages), sans corriger le libellé officiel du registre.
- **Q9 (aucun défaut)** — la comparaison 8 vs 51 µg·mL⁻¹ et le seuil à 1 µg·mL⁻¹ sont exactement les données du document 4b ; la conclusion d'immunogénicité (faible) suit les données.

## Bilan de la relecture

- **Erreurs bloquantes** : 0.
- **Erreurs majeures** : 0.
- **Défauts mineurs** : 4 (les points de vigilance ci-dessus : ordre de grandeur Q2, interprétation du sérum Q8, nuance Q14/Q16, libellé de l'en-tête).
- **Questions non traitées** : 0 sur 18.
- **Limite principale** : six documents fournis en images (1, 2, 4c, 5, 6, 7c) ; les lectures numériques exactes exigées par trois questions (Q2 : temps de génération ; Q11 : pourcentages ; Q16 : pente de la fraction 1) ne sont pas relevables depuis la source texte et sont explicitement signalées comme telles dans les deux corrigés — rien n'est inventé pour combler ces lacunes.
