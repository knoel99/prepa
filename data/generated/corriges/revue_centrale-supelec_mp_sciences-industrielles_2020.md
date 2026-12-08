# Revue du corrigé — Voile solaire de la Seine Musicale

**Périmètre.** Les deux versions couvrent Q1 à Q31. Le document fourni est une extraction textuelle du sujet et du document réponse, sans copie antérieure à corriger ni rapport de jury. Aucune valeur n’est attribuée à une lecture graphique lorsque seuls les axes ont été conservés.

## Limites de restitution

| Questions | Limite et traitement retenu |
|---|---|
| Q1–Q3 | La courbe d’azimut de la figure 3 manque. La pente maximale ne se mesure pas sur les seules graduations. Les valeurs proches de $0{,}009^\circ/\mathrm{s}$ et de $8^\circ$ sont un **recoupement** avec la course de 3,20 m mentionnée plus loin, non une lecture indépendante. Les formules de durée et le seuil de $10{,}26^\circ$ ne dépendent pas de ce recoupement. |
| Q4, Q6 | Les annotations de position suffisent à invalider Id 1.1 par une borne sur la vitesse, puis Id 1.5 par l’écart terminal de 18 mm. Le pic exact de vitesse et l’éventuel excès de séparation transitoire au-delà de 18 mm ne sont pas lisibles. |
| Q5, Q8, Q21–Q22 | Le câblage et les cases des documents réponse sont spécifiés par leurs bornes, signaux et fonctions de transfert plutôt que par un dessin supposé reproduire la mise en page originale. |
| Q9–Q12 | La surface élémentaire donnée impose la convention polaire employée dans l’intégration. Les axes des figures 13 et 14 ne sont pas reproduits. Le méridien médian est donc explicité : moment en sinus pour une origine suivant $\vec x_v$, en cosinus avec signe opposé pour $\vec y_v$. La direction physique du vent le plus défavorable et l’effort maximal de 17,0 kN sont indépendants de cette convention. |
| Q26–Q28 | Le tracé du PI est restitué par ses droites, points et pentes. La FTBO fournie permet de reconstituer le zoom absent de la figure 16 : phase de $-135^\circ$ vers 229 rad/s, gain unitaire de réglage à abaisser d’environ 2,2 dB. |
| Q30–Q31 | L’ordonnée terminale de la figure 17 n’est pas lisible. Aucun résidu numérique ni nombre de cycles avant alarme n’est inventé. La correction de synchronisation est explicitée par ses deux termes de comparaison ; son signe favorable n’est pas présenté comme une certification numérique des 15 mm. |

## Points de cohérence de l’énoncé

- **Q17.** $J_g$ est décrit comme une inertie totale, mais le terme d’énergie donné est $J_g\omega_r^2$, sans facteur $1/2$. L’identification a été faite à partir de **l’énergie imposée**. Elle conduit à environ $0{,}0761\,\mathrm{kg\,m^2}$ et non à la valeur fournie ultérieurement pour l’automatique.
- **Q22–Q25.** L’inertie de la partie automatique est imprimée avec l’unité $\mathrm{kg\,mm^2}$. Le modèle en unités SI requiert des $\mathrm{kg\,m^2}$ ; l’ordre de grandeur mécanique ne permet pas de prendre littéralement le nombre imprimé en $\mathrm{kg\,mm^2}$ tout en reproduisant les transferts donnés.
- **Q20–Q25, signe.** Le sommateur de B et l’équation dynamique ajoutent le couple algébrique $AF_{\mathrm{vent}}+BM_{\mathrm{glob}}$. Le signe moins exigé en Q24 correspond à un **couple résistant positif**, opposé à ce couple algébrique. Les deux transferts sont distingués. Pour Q25, le signe et le gain statique sont ceux de la fonction imposée.
- **Q24, coefficients.** Avec $R_e=1\,\Omega$ et $L=0{,}0035$ H, le numérateur issu des équations est proportionnel à $1+0{,}0035p$, et non à $1+1{,}0035p$. Les coefficients dynamiques du dénominateur numérique ne reproduisent pas non plus exactement ceux issus de l’inertie annoncée. Le gain continu est en revanche cohérent à l’arrondi près. Q26–Q29 utilisent la FTBO spécifiquement fournie pour le réglage.

## Compteurs

Les compteurs d’erreurs portent sur le corrigé, non sur les incohérences signalées du texte fourni. Aucune question n’est entièrement laissée sans traitement ; les lectures partielles non vérifiables sont identifiées ci-dessus.

- erreurs_majeures : 0
- erreurs_mineures : 0
- questions_non_traitees_source : 0
