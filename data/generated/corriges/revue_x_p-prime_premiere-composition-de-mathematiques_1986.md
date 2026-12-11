# X P prime — Première composition de mathématiques 1986 · Revue du corrigé

## Sources et couverture

Rédaction originale à partir de l'intégralité de *sujet.txt*, confrontée au fac-similé local *sujet.pdf*. Les deux corrigés suivent les cinq questions de la partie I et les quatre de la partie II, avec toutes leurs sous-questions. La numérotation reprend en Q1 au début de la partie II, conformément au sujet.

L'extraction textuelle mêle les colonnes et perd une partie des formules. Le fac-similé a permis de rétablir les deux limites demandées dans chacun des cas de I.3b–c, les données en $x=\lambda$ en I.5, les trois expressions de II.1a, les bornes dans $T$, la récurrence et les relations croisées de II.3. Il confirme la régularité $C^2$ demandée en I.3 et la notation $\eta$ pour la valeur prescrite en $1$. Les inégalités de II.2c et II.3b sont larges. En particulier, l'égalité est atteinte dans II.2c pour une constante et, en II.3b, toutes les itérées ont la même valeur en $1$.

I.4 demande de produire un dessin à partir de l'analyse, sans fournir de figure à déchiffrer. Le schéma en texte donne la disposition des courbes, la tangente horizontale de la branche régulière et l'asymptote des branches singulières. Les hauteurs et les pentes qui y figurent sont qualitatives. Aucune question ne dépend d'une lecture graphique perdue dans l'extraction.

## Vérification mathématique

- **I.1–I.2.** Le signe du produit $x^2y'$ commande les variations. En I.2a, « distinctes » se comprend sur l'intervalle commun, comme l'exige la conclusion sur les pentes. L'équation linéaire satisfaite par la différence établit cette unicité. L'existence locale utilisée ensuite est démontrée par itération intégrale sur un intervalle court.
- **I.3–I.5.** Le sens des comparaisons à gauche est vérifié dans les deux cas. Le prolongement à une borne positive est justifié par les limites des données de Cauchy. La divergence de la pente de $\psi_2$ suit d'une minoration logarithmiquement divergente. L'homothétie de I.5 transforme l'abscisse initiale et préserve la pente, et sa réciproque établit la maximalité.
- **II.1–II.2.** La minoration de $\psi$ par $\eta$ précède les intégrations jusqu'à zéro. Les dérivées de $T(f)$ en zéro sont établies à partir des quotients et raccordées à celles calculées pour $x>0$. La constante $1/6$ de la borne uniforme est exacte.
- **II.3.** La suite est bien définie pour tout $\eta>0$. Le passage à la limite utilise l'uniformité admise dans le sujet. Le guidé donne également une preuve par contrôle commun des dérivées et maillage fini. L'estimation de continuité n'impose aucune restriction supplémentaire sur $\eta$.
- **II.4.** L'annotation UPS du fac-similé signale que la réponse à II.4c y est inconnue. La preuve rédigée utilise $v=xg$, qui satisfait la même équation linéaire que $u=x(G-g)$. Le wronskien vaut zéro en $0$, et $v(1)=\eta>0$ fixe le quotient $u/v$ à zéro. Cette étape donne la coïncidence des deux limites, puis la solution et son procédé de calcul.

La vérification a porté sur les bornes, les signes, les hypothèses de prolongement et les conditions aux extrémités. Aucun point de l'énoncé ne reste indéterminé après confrontation au fac-similé.
