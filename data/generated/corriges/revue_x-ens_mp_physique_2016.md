# X-ENS MP — Physique 2016 · Revue du corrigé

## Périmètre

Le sujet « Optomécanique en cavité » a été lu intégralement dans `data/sources/annales/x-ens_mp_physique_2016/sujet.txt`. Le PDF du même répertoire a permis de vérifier les notations, les radicaux, les fractions et les trois figures. Les exemples publiés ont servi de référence de forme.

Les deux rédactions partent du sujet. Aucune copie antérieure distincte n’a servi de base à une notation. La revue porte sur les solutions produites, sans attribution au jury. Les questions 1 à 19 et 20 à 42 ont fait l’objet de relectures séparées. **Les 42 questions sont traitées dans les deux versions.**

## Points de physique vérifiés

- **Q3 à Q6 · Signe et phase.** Les deux réflexions internes portent chacune le signe moins. Après un aller-retour, le facteur est $Re^{-2i\omega L/c}$. Les phases de propagation se simplifient à la transmission en $M_2$ puisque toutes les amplitudes sont référencées au même point. Le contrôle à résonance donne une réflexion extérieure nulle.
- **Q7 et Q8 · Ambiguïté de l’intensité.** Le profil demandé concerne la moyenne du carré du champ électrique. L’assimiler au flux net d’énergie supprimerait les franges. Les deux grandeurs sont distinguées. À $R=1$, le profil décrit un mode libre. La cavité fermée ne peut être alimentée à travers le premier miroir.
- **Q9 à Q15 · Largeur et pertes.** Le terme réel d’ordre deux du dénominateur complexe contribue au carré du module. Le développement de la transmission exacte donne la largeur locale $cT/(L\sqrt R)$. La seule linéarisation du dénominateur complexe donnerait $cT/(LR)$. Ces expressions sont équivalentes à faible transmission. Dans cette limite, la largeur totale à mi-hauteur est voisine du taux de perte d’énergie. La décroissance de l’amplitude est deux fois plus lente.
- **Q17 à Q19 · Convention et arrondis.** La dérivation temporelle multiplie le spectre par $+i\omega$. Avec les approximations numériques de l’énoncé, le mode 3000 correspond à $6\times10^{-7}\ \mathrm m$. Le calcul direct du facteur de qualité avant arrondi donne $9\times10^5$.
- **Q20 à Q24 et Q32 à Q33 · Temps caractéristiques.** Le calcul de la phase suppose une géométrie pratiquement fixe sur un aller-retour. Le remplacement du champ par sa valeur stationnaire instantanée exige en outre une réponse optique rapide devant les variations du désaccord. Le guide précise le test à effectuer si le miroir balaie plusieurs largeurs de résonance.
- **Q25 à Q31 · Débit et énergie.** Le débit des photons qui arrivent sur le miroir comprend les photons transmis. Le facteur $R$ intervient une seule fois pour obtenir le débit réfléchi. La force s’écrit $2P_{\text{réfl}}/c$. Les deux ondes intracavitaires contribuent à l’énergie stockée. Cette vérification permet d’identifier $|a|^2$ à un nombre de photons et $|a_i|^2$ à un débit.
- **Q34 à Q40 · Seuils et stabilité.** L’étude porte sur les déplacements positifs. L’égalité au désaccord critique laisse une fonction strictement croissante. Pour un désaccord plus négatif, le maximum local fixe le seuil supérieur de flux et le minimum local le seuil inférieur. Aux bornes, il reste une position simple stable et une position double qui n’est pas stable. L’intervalle est donc fermé pour plusieurs positions distinctes et ouvert pour deux positions stables.

**Contrôle algébrique des seuils.** En prenant pour test $\Delta=-2b$, avec $b\equiv\gamma/2$, on pose $x\equiv G_c\xi/b$. À un facteur positif près, la puissance incidente nécessaire à l’équilibre est alors

$$h(x)=x[1+(x-2)^2].$$

Les extrema sont en $1$ et $5/3$. Leurs hauteurs respectives sont $2$ et $50/27$. Le premier donne bien le plus grand des deux seuils. Ces valeurs servent uniquement au contrôle du calcul.

## Figures et portée de la comparaison expérimentale

- **Figures 1 et 2.** Les symboles des schémas sont brouillés dans l’extraction. Les équations et le PDF confirment le sens des ondes, l’origine sur le premier miroir et le déplacement positif du second vers les $z$ croissants.
- **Tracés des Q5, Q8 et Q37.** Les croquis en caractères sont construits à partir des expressions analytiques. Les petites valeurs positives aux minima de Q5 et Q8 sont précisées dans le texte car la résolution du tracé ne les sépare pas visuellement de zéro.
- **Figure 3, Q41 et Q42.** La courbe disparaît de l’extraction textuelle. Sur le PDF, les deux graduations de l’axe horizontal portent le même indice inférieur. La légende et la page suivante fixent le balayage de $1{,}1$ à $2{,}2\ \mathrm W$, puis en sens inverse. Les flèches confirment le saut montant à droite et le saut descendant à gauche. Les niveaux moyens de $0{,}2$ et $5\ \mathrm{mW}$ proviennent de la légende. Aucune valeur numérique de seuil n’est attribuée aux graduations.
- **Limite du modèle.** La comparaison demandée est qualitative. La raideur et le désaccord de l’expérience ne sont pas fournis pour chiffrer les seuils. Les branches d’équilibre expliquent le sens des sauts. La relaxation vers le nouvel équilibre demande une dissipation que l’équation mécanique idéale ne décrit pas. Le schéma du guide illustre le modèle, sans reproduire les fluctuations du relevé.

## Contrôle de forme

Les deux fichiers ont le même découpage, avec 42 titres de question et 42 solutions chacun. Les 63 indications du guide précèdent les solutions correspondantes. Le guide représente environ 1,93 fois la longueur du brut en caractères.

Le contrôle KaTeX en mode strict a conduit à composer en texte l’indice accentué de la puissance réfléchie aux Q27 et Q28. Le lecteur du dépôt conservait les séparateurs des tableaux Markdown. Les comparaisons ont été réécrites en listes et en schémas à chasse fixe. La vérification finale porte sur les délimiteurs, la présence d’une seule relation par ligne de formule affichée, les caractères de contrôle et le rendu des indications et solutions repliables.
