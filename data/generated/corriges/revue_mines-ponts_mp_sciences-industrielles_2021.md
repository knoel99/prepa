# Revue du corrigé — Mines-Ponts MP, Sciences industrielles 2021

**Périmètre.** Les 26 numéros sont présents dans les deux versions. La source est l'extraction textuelle du sujet, sans cahier réponses exploitable, sans le contenu lisible du fascicule d'annexes et sans rapport de jury. Aucune copie antérieure distincte n'a été fournie pour comparaison.

## Résultats limités par la source

| Question | Élément manquant | Résultat conservé |
|---|---|---|
| Q8 | Fraction numérique du rapport du réducteur de levage | Trois blocs identifiés ; $V_T=0{,}080|k_L|\ \mathrm{m\,s^{-1}}$. |
| Q9 | Même rapport et borne de l'exigence 3.3.2 | $T_V=0{,}125/|k_L|$ en secondes et condition de conformité. |
| Q13 | Libellé complet des critères de l'exigence 1.2 | Impossibilité démontrée d'un écart statique nul avec le proportionnel ; aucune tolérance inventée. |
| Q14 | Seuil de marge de phase de l'exigence 1.2.2 ; Bode du cahier réponses | Borne analytique en fonction du seuil ; marge calculable pour le gain choisi. |
| Q17 | Réponse temporelle à lire et délai maximal imposé | Bande et méthode graphique indiquées ; $2{,}07\ \mathrm s$ calculé avec le modèle, non présenté comme une lecture. |
| Q22 | Frontières de la figure 12 et grille des produits | Règle de sélection ; produit d'environ $0{,}32\ \mathrm{m\,s^{-1}}$ pour les paramètres annoncés ensuite. Pas de croix ou d'arrondi de cellule inventés. |
| Q23 | Ordonnée du diagramme de gain à $4\ \mathrm{rad\,s^{-1}}$ | Forme sinusoïdale et formule de conversion en amplitude ; pas de valeur numérique attribuée au gain. |

## Points de lecture et contrôles

- **Q2–Q6.** Les points ont été désignés par leur fonction : $O_i$ centre, $I_i$ contact. Le bilan donne $Y_{01}+Y_{02}=64\,000\ \mathrm N$ et retrouve les deux rapports d'adhérence annoncés.
- **Q10.** Les gains de vitesse positifs de la chaîne sont distingués des relations algébriques sur l'axe de rotation utilisé en dynamique.
- **Q16–Q17.** Le réglage pratique $C=0{,}25$ est distingué de la limite théorique du premier dépassement de 5 % ($C\simeq0{,}26$). Pour le gain retenu, le dépassement est bien inférieur à 5 %.
- **Q20–Q24.** L'extraction perd des exposants et des préfacteurs fractionnaires. La loi de pression est explicitée avec $c_p$ : en convention $\Delta p=\rho V^2/2$, l'intégration donne le coefficient $\rho Lh^4/(8b^3)$. Une lecture $\Delta p=\rho V^2$ doublerait les forces élémentaires et les puissances de Q20–Q21. En 4.4, la donnée numérique indépendante fixe sans ambiguïté la puissance à employer : $\rho K V_V^3$ vaudrait $12\ \mathrm{kW}$, alors que $\rho K V_V^3/2$ redonne les **$6\ \mathrm{kW}$ explicitement imposés**. L'effort de Q24 et le bilan de Q26 utilisent cette dernière valeur.
- **Q25–Q26.** L'effort maximal est calculé avec le rendement du vérin seul ; le besoin électrique avec le produit des trois rendements. Vérification en sortie : $90\times0{,}30=27\ \mathrm{kW}$ disponibles pour $24\ \mathrm{kW}$ requis.

## Compteurs

Le compteur de source recense les sept questions du tableau dont une lecture, une valeur numérique ou une validation demandée ne peut pas être intégralement documentée. Aucune question n'est omise. Les pertes d'extraction ne sont pas comptées comme erreurs du corrigé.

erreurs_majeures: 0  
erreurs_mineures: 0  
questions_non_traitees_source: 7
