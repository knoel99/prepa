# Revue — X-ENS MP — Informatique A 2010

## Identification du sujet

Le fichier demandé, `data/sources/annales/x-ens_mp_informatique-a_2010/sujet.txt`, a été lu intégralement. C'est une fiche JSON de 767 octets. Elle identifie un cahier de quatre heures et 30 questions, sans reproduire les énoncés.

Le champ `lien_source` correspond exactement à l'adresse enregistrée pour ENS MP Informatique 2010 dans `src/bellecopie/corpus/banques_donnees/ens_informatique_2010.py`. Le test `apps/api/catalog/test_alias_ingestion.py` confirme la correspondance entre les deux identifiants. Le titre demandé est conservé. Le cahier 10.04M porte sur les systèmes d'addition de vecteurs et sa couverture indique les ENS de Paris, Lyon et Cachan.

Les huit pages de `data/sources/annales/ens_mp_informatique_2010/sujet.pdf` ont été lues sur le scan local, de la couverture à la fin de Q30. **Les figures ne figurent pas dans le texte fourni.** Les deux graphes de la page 3 sont lisibles dans le PDF. Le sens des arcs, les signes et les indices des compteurs ont donc pu être contrôlés. Aucune donnée graphique n'est restée indéterminée.

## Relecture mathématique

La relecture porte sur les deux rédactions produites à partir du sujet. Les mentions de gravité ci-dessous indiquent l'effet qu'aurait une erreur sur la solution. Les précisions et corrections retenues figurent dans les deux versions.

| Questions | Point de vigilance | Traitement retenu |
|---|---|---|
| Q1 | Convention sur la suite réduite à un seul terme | La condition sur les pas est vide. La modification qui impose l'admissibilité du terme isolé est précisée. |
| Q2 à Q6 | Risque majeur de confondre deuxième et troisième compteurs | Le tableau de Q2 reprend les quatre transitions. En Q4, les quatre derniers compteurs réalisent la multiplication après le passage de $C$ à $A$. Q6 prolonge l'étude de $\mathcal S_{\mathrm{mult}}$ sur les quadruplets de Q5. |
| Q7 et Q8 | Risque majeur de rendre une boucle accessible depuis le mauvais état | Chaque boucle est scindée avant le codage des états. Les configurations dans les états privés sont prises en compte pour la finitude. |
| Q9 à Q14 | Décalage d'une unité entre les deux longueurs | Le budget est compté en transitions. La configuration initiale compte dans la longueur d'une promenade, y compris lorsque le chemin est vide. |
| Q15 et Q16 | Risque majeur de perdre une unité à la première sortie | Si aucune couverture n'a eu lieu, la projection de la cible est absente du préfixe. Le dénombrement réserve ainsi un pas pour sortir. En Q16, le seuil uniforme est choisi avant de connaître la partie stricte restante. |
| Q17 et Q18 | Risque majeur de supposer la propriété d'extraction sans preuve | Le suffixe est choisi librement parmi les témoins minimaux sur les coordonnées encore petites. Le guidé fournit un contre-exemple à l'extraction systématique. Q18 renvoie le vecteur trouvé. |
| Q19 à Q22 | Orientation et connexité du support | Le bilan est pris dans le sens « entrées moins sorties ». L'image nulle est traitée séparément. Pour un circuit non vide, le départ est choisi dans le support. |
| Q23 et Q24 | Sens d'une inégalité stricte et support exact | La lecture ligne par ligne est explicitée ainsi que la variante de l'ordre produit. Chaque arc du sous-graphe imposé a une multiplicité au moins égale à 1. |
| Q25 à Q28 | Risque majeur de perdre le gain sur une coordonnée non surveillée | Les arcs d'étiquettes différentes restent distincts. Le support retenu est celui du pseudo-calcul donné. Le changement de variables par décalage de 1 est répercuté dans la borne des seconds membres. |
| Q29 et Q30 | Risque majeur de comparer des configurations de branches différentes ou de perdre le témoin à la sortie | Le segment de gain est rejoué depuis son extrémité. La recherche compare chaque vecteur à ses seuls ancêtres. Les cas du système vide et des transitions toutes non négatives sont explicités. |

**Seuils de Q11 et Q26 à Q29.** Le seuil de boîte est entier, conformément aux intervalles d'entiers définis en page 2 et aux seuils utilisés dans les récurrences. Avec un seuil réel, le nombre de valeurs naturelles strictement inférieures au seuil est son plafond. Q11 donne un contre-exemple à la borne littérale pour un seuil non entier.

**Longueur en Q16.** L'inégalité stricte est établie pour le chemin. Pour la promenade on a l'inégalité large. La distinction est nécessaire. En dimension 1, avec les pas $-1$ et $+1$, un départ en 0 et une cible en 1, le plus court chemin compte un pas. La promenade compte deux configurations, exactement la valeur du majorant de Q16.

## Contrôles effectués

- Un parcours exhaustif du graphe de Q2 retrouve les 12 quadruplets. Pour Q4, les valeurs du cinquième compteur couvrent exactement l'intervalle annoncé sur les 49 couples dont les deux entrées vont de 0 à 6.
- Pour Q6, la comparaison de l'énumération directe et d'un parcours exhaustif indépendant porte sur 1 029 quadruplets initiaux. Les trois premières composantes vont chacune de 0 à 6 et la quatrième de 0 à 2. Les ensembles coïncident dans tous les cas, sans doublon dans l'énumération.
- Les bornes théoriques de Q18 et Q30 sont justifiées par récurrence. Les coûts comptent les opérations arithmétiques élémentaires à coût unitaire. Les recherches aux profondeurs maximales théoriques n'ont pas été exécutées.
- Les deux versions contiennent les quatre parties et les 30 solutions dans l'ordre. Le guidé propose 62 indications, au moins une avant chaque solution. Il représente 1,92 fois la longueur du brut en caractères.
- Les formules des deux corrigés ont été vérifiées avec la version locale de KaTeX. Les délimiteurs sont appariés et les matrices sont en `pmatrix`.

**Couverture finale** — 30 questions traitées sur 30. Aucune lacune de figure et aucune erreur de fond connue à l'issue de la relecture.
