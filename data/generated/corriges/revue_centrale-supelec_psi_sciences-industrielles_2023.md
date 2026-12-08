# Revue du corrigé — Centrale-Supélec PSI, Sciences industrielles 2023

**Source disponible :** texte extrait des 15 pages, annexes A à D comprises. Aucun rapport de jury ni copie antérieure à réviser n'a été fourni. Les 32 questions ont une rubrique dans chacune des deux versions.

## Lectures graphiques et limites

| Question | Élément exploitable | Limite |
|---|---|---|
| Q4 | Les fenêtres d'ordonnées de la figure 5 sont entièrement d'un côté ou de l'autre du seuil. | La sélection de $0{,}01\,\mathrm{rad}$ est possible ; ce n'est pas une mesure fine de maximum. |
| Q5 | Le commentaire qui suit la figure 6 indique l'insuffisance des asservissements séparés. | Ni le pic ni sa date ne sont lisibles. |
| Q20 | Le réglage et le transfert déterminent la réponse indicielle, zéro compris. | Le dépassement et le temps de réponse donnés sont **calculés**, pas lus sur la figure 10. |
| Q21 | Les échelles des écarts Mod1–Mod2 et Mod2–Mod3 permettent la comparaison demandée. | Les maximums précis et l'évolution hors des fenêtres simulées ne sont pas accessibles. |
| Q31 | La configuration de boucle, les axes et la méthode de lecture sont connus. | **Verdict de stabilité non reconstructible :** absence des courbes de gain et de phase et absence d'expression du correcteur intégral. |
| Q32 | Les raideurs déterminent les plateaux de la figure 14 ; les références de la figure 15 sont écrites. | Pas de mesure indépendante des plateaux, des dépassements ou des écarts transitoires. La conformité finale en proprioception est conditionnelle à la convergence. |

## Points de cohérence vérifiés

- **Q3–Q4 :** la sensibilité minimale déduite de l'annexe B est $0{,}70\,\mathrm{m}$ par radian, incompatible avec les ordonnées de la figure 5. Le corrigé distingue la formule géométrique de la réponse graphique et conserve le seuil imposé pour la suite.
- **Q11–Q13 :** les matrices numériques de II.B sont utilisées telles que fournies, sans prétendre les retrouver par simple substitution dans la matrice d'inertie de Q11. Par exemple, son terme croisé littéral au point indiqué vaut environ $4{,}23\,\mathrm{kg\,m^2}$, et non $2{,}6\,\mathrm{kg\,m^2}$. Le numérateur obtenu avec la matrice numérique de Q12 a pour zéros environ $1{,}69\pm5{,}38j$, et non $1{,}7\pm2{,}2j$ comme indiqué sous la forme factorisée. Cette discordance ne change pas la conclusion fondée sur le pôle réel positif.
- **Q15–Q20 :** l'inertie calculée est distinguée de l'inertie imposée ensuite. Pour la synthèse, le bloc mécanique imprimé dans l'extraction est $1/(rA_{\mathrm{eq}}p)$ ; il n'a pas été remplacé par un autre modèle d'inertie ramenée. La tolérance bilatérale sur le temps de réponse n'a pas été assimilée à une simple borne supérieure.
- **Q28 :** le renvoi à « 1.2.1.1 » dans la question sur les raideurs ne correspond pas à l'annexe A : le renforcement relève de **1.2.1.3**. La raideur employée est bien $5\,\mathrm{N\,m\,rad^{-1}}$.
- **Q29–Q32 :** découplage ne signifie pas liberté de régler la rapidité à raideur et amortissement fixés. L'absence d'intégrale n'a pas été employée comme théorème général d'erreur statique non nulle. Une précision en régime permanent n'a pas été étendue sans preuve à tout le pas de marche.

## Compteurs

Les erreurs décomptées sont celles du corrigé, non les discordances relevées dans les données du sujet. Q31 est comptée comme non traitable sur la source pour son verdict demandé ; la méthode est fournie. Les autres limites graphiques laissent une réponse déductible au moins en partie.

- erreurs_majeures: 0
- erreurs_mineures: 0
- questions_non_traitees_source: 1
