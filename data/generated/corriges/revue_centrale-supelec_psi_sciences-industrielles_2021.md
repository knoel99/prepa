# Revue du corrigé — Centrale-Supélec PSI, Sciences industrielles 2021

Rédaction originale à partir du texte du sujet et du document réponse. Aucun rapport de jury ni corrigé officiel fourni. Les exigences A et B, les notations cinématiques, les sommateurs et l'aide de `odeint` sont exploitables. Les graduations d'un graphe ne remplacent pas ses courbes.

| Questions | Limite de source | Traitement retenu |
|---|---|---|
| Q1 | Figure 3 : pics et courbes temporelles invisibles | Association marche/course attendue, critère de décision explicite ; aucune amplitude ni fréquence de pic présentée comme mesurée. |
| Q11–Q12 | Figure 5 : ordonnées d'équilibre absentes ; pas de données numériques de raideur, de longueur à vide et de tension initiale | Calcul littéral des équilibres et calcul numérique de l'intervalle **admissible** pour le débattement. La tenue de 1.1 est indiquée par la suite de l'énoncé, pas vérifiée par deux lectures fictives. |
| Q16 | Figure 6 : ni les mesures ni les simulations ne sont tracées dans l'extraction | Grandeur de comparaison, critères de validation et effet physique manquant précisés. L'accord expérimental reste indéterminé. |
| Q17 | Figure 7 : conditions d'essai connues, excursions inconnues | Seuils de $17{,}7$ et $3{,}96\ \mathrm{mm}$ calculés pour une entrée de $25\ \mathrm{mm}$. Conclusion globale étayée par la transition du sujet ; pas d'amplitudes attribuées aux six cas. |
| Q24–Q25 | Figure C : absence du Bode de $H$ filtrée ; loi du filtrage non fournie | Droite et phase de $-\tau p$, trois points de construction, translation de gain et formules de bornes fournis. Le complément graphique et la valeur numérique de $\tau_{\max}$ ne sont pas reconstituables. |
| Q26 | Figure 14 : réponses temporelles invisibles | Délais calculés séparément pour le modèle chiffré à couple instantané. Ils ne sont pas attribués aux courbes absentes. Distinction entre réserve de gain vers les gains décroissants et marge d'un système avec dynamique d'actionneur. |
| Q27 | Figure 15 : légendes et axes, sans les quatre tracés | Bandes converties en pulsations, transfert passif linéarisé et test du modèle actif à $1/T$. Les résultats analytiques ne constituent pas une lecture du Bode de réalisation. |

**Contrôles de cohérence.** Le signe de $F_r$ correspond à un ressort qui tire B vers A'. La loi dynamique retrouve l'équilibre pour une accélération nulle. La fonction de transfert testée pour le filtrage actif porte sur $Z_G$, et non sur $\Delta Z$. Le choix final ne suppose ni une atténuation mesurée ni un coût absent de l'énoncé.

**Compteurs.** Les 28 numéros sont abordés dans les deux versions. Le compteur de limitation de source recense, une fois chacune, les neuf questions dont une lecture ou une vérification demandée sur figure ne peut pas être intégralement restituée ; il ne s'agit pas de neuf questions omises.

- erreurs_majeures : 0
- erreurs_mineures : 0
- questions_non_traitees_source : 9
