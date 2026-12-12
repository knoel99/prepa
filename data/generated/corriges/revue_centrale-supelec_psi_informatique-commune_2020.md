# Centrale-Supélec PSI — Informatique commune 2020 · Revue

## Périmètre de la relecture

Les deux corrigés ont été rédigés à partir des huit pages de `data/sources/annales/centrale-supelec_psi_informatique-commune_2020/sujet.txt`, annexe Python et SQL comprise. Le sujet commun aux filières MP, PC, PSI et TSI porte sur les photomosaïques. La présente édition correspond à la fiche PSI.

Le dépôt ne contient ni copie préalable de cette épreuve à corriger ni rapport de jury dans son dossier source. La revue porte donc sur les réponses proposées et leur conformité à l’énoncé. Aucun avis n’est attribué au jury. **Les 32 questions sont traitées dans les deux versions.**

## Points de vigilance et décisions de rédaction

| Questions | Nature et portée | Traitement retenu |
|---|---|---|
| Q1 à Q4 | Compatibilité numérique importante en Q3 | Le calcul de 2020 réduit 280 modulo 256 avant toute opération. Le NumPy local lève `OverflowError` à la conversion directe. Les deux versions donnent les six résultats demandés et l’écriture permettant de refaire le calcul. En Q4, la moyenne précède la conversion en octet. |
| Q5 à Q9 | Risque d’inversion des axes | La largeur précède la hauteur dans les dimensions imprimées et les arguments de `procheVoisin`. Le tableau reçoit d’abord le nombre de lignes. La sélection du voisin suit la partie entière imposée, y compris en agrandissement. |
| Q10 à Q15 | Inversion de formulation en II.D, page 4 | La phrase précédant `réductionSommation1` inverse le sens de la divisibilité. Les quotients affichés, le code et II.C concordent si $h$ divise $H$ et $w$ divise $W$. C’est la convention retenue. Le coût de la table est séparé du coût d’un appel avec table fournie. |
| Q12 à Q17 | Débordement et occupation mémoire | La somme maximale vaut 12 750 000 000 pour 50 millions de pixels blancs. La table est en `np.uint64`. Les différences de la ligne 8 sont prises entre sommes emboîtées. `sred` est une vue, les résultats des différences sont de nouveaux tableaux. |
| Q18 | Domaine de validité | La préparation d’une table s’amortit sur plusieurs réductions compatibles du même original. L’interpolation reste utilisable pour des dimensions arbitraires. |
| Q19 à Q23 | Sens des jointures et cardinalités | Les clés distinguent l’auteur d’une personne présente. En Q23, le premier comptage conserve toutes les présences. Le second exige deux prénoms distincts parmi les deux recherchés. Les prénoms seuls ne permettent pas de lever une homonymie. |
| Q24 et Q25 | Modèle proposé | Un concept conserve la même clé dans toutes les langues. L’unicité du couple langue-libellé rend la recherche non ambiguë. La couverture de tous les couples concept-langue doit être contrôlée lors du chargement. |
| Q26 à Q30 | Robustesse du calcul et des écritures | La différence est calculée après conversion des deux pixels en entiers Python. La banque non vide est parcourue sans modification. Seuls les éléments des vues de la copie redimensionnée sont remplacés. |
| Q31 et Q32 | Question ouverte | La diversité est comptée par indice de banque. Si deux fichiers ont des pixels identiques, des indices distincts peuvent donc produire le même aspect. Le seuil par défaut est de deux pas de grille, diagonales voisines incluses dans la zone à éviter. En cas de conflit, la priorité va au plus grand écart minimal disponible, puis à la plus faible distance $L_1$. |

**Portée de la garantie en Q31.** Tant qu’un indice inédit existe, le nombre d’indices utilisés croît d’une unité par case. Il atteint donc $\min(q,r)$. Une fois la banque épuisée, l’écart est optimisé pour la case courante avec les décisions antérieures fixées. Aucune optimalité globale du placement ou de la ressemblance n’est revendiquée.

## Figures et limites de la source

- **Figure 1.** La photographie et le détail des vignettes ne sont pas restitués visuellement dans le texte. La légende et l’introduction suffisent pour distinguer source, pavé et vignette. Aucune mesure de l’image n’est utilisée.
- **Figures 2 et 3.** Les niveaux de gris de `img1` sont donnés par le tableau de la page 2. Les dimensions avant et après traitement sont définies page 3. L’exemple de réduction à 3 × 2 du guide est calculé à partir du tableau.
- **Figure 4.** Le texte extrait ne restitue pas fidèlement les traits de jointure ni les italiques. La description sous le schéma énumère les cinq tables, les attributs et les clés simples ou composées nécessaires aux requêtes.

Aucune réponse ne nécessite d’estimer une valeur sur une figure. Les exemples de traductions et de placement du guide illustrent les choix proposés.

## Vérifications locales

Les blocs Python et SQL des deux versions ont été relus et exécutés en mémoire. Les données des essais sont construites pour les contrôles, sauf le tableau `img1` fourni dans le sujet.

| Périmètre | Contrôle | Résultat |
|---|---|---|
| Q2 à Q6 | Type du blanc, arithmétique modulo 256 en Q3, comparaison de `gris` et `conversion` avec une moyenne entière arrondie sur 837 pixels | Conforme, avec la réserve de construction de Q3 |
| Q8 | Six essais, dont une identité et une réduction en hauteur accompagnée d’un agrandissement en largeur | Indices, type et indépendance du tableau de sortie vérifiés |
| Q10 à Q17 | Vérification des sommes préfixes et comparaison de `moyenneLocale`, `réductionSommation1` et `réductionSommation2` sur 487 réductions | Résultats identiques, y compris les moyennes demi-entières de `img1` |
| Q19 à Q25 | Six requêtes sur une base SQLite en mémoire, avec date limite, homonymes, présence d’un tiers et cas de selfie | Sélections attendues et mêmes identifiants pour « montagne », « mountain » et « Berg » |
| Q26 à Q32 | 405 constructions par version, comparées à une sélection de référence qui parcourt toutes les positions antérieures en cas de réemploi | Mosaïques identiques à la référence, y compris avec une banque d’un seul élément, une zone uniforme et des ex æquo. Source et vignettes préservées |

Les essais portent sur de petites images. Les limites de capacité de Q12 et les complexités sont justifiées par le calcul. La photomosaïque de 300 millions de pixels n’a pas été matérialisée.

Les deux versions ont les mêmes 32 repères de questions et 32 sections de solution chacune. Le guide comporte 48 indications. Les blocs de code concordent. Les formules ont été contrôlées avec KaTeX après correction du délimiteur ouvrant de la matrice de Q31.
