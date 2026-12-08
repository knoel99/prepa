# Revue du corrigé — Centrale-Supélec TSI, Sciences industrielles 2025

**Périmètre.** Corrigé original établi à partir de l’énoncé et du document réponse extraits en texte. Les pages répétées du document réponse ne constituent pas des données supplémentaires. Aucun rapport de jury ni aucune copie de référence à corriger n’ont été fournis.

## Questions dont le résultat graphique ne peut pas être intégralement restitué

| Question | Élément manquant | Réponse qui reste établie |
|---|---|---|
| Q10 | Courbes de puissance à 0, 50 et 75 °C ; seules les graduations et légendes subsistent. | Méthode des sommets et intersections à 55 V, formule des rendements et ligne complète à 25 °C. La position des textes de légende n’est pas une mesure. |
| Q23 | Chronogramme exploitable de la figure 11, notamment l’instant de retour au seuil. | Justification de la précision dans le modèle, définition du seuil et du délai. Le délai de la simulation n’est pas déduit de celui de l’estimateur. |
| Q28 | Ordonnées signées de traînée, de portance et de couple à 25° sur la figure 17. | Torseur projeté dans la bonne base, coefficients numériques de rotation et unités. La figure donne au couple une légende dimensionnellement suspecte : un moment résultant s’exprime en kN·m, pas en kN/m. |

## Vérifications et points d’incertitude

- **Q2 et Q36 — périmètre de la construction.** Le symbole du béton est répété pour les « autres matériaux ». L’addition de ces matériaux, du béton et du chantier donne 3,802 millions de kg CO₂e. Après retrait du liège et division par la surface habitable, on retrouve les 730 kg CO₂e/m² du document réponse. Cette vérification permet de ne compter le liège qu’une fois.
- **Q7 — dessin.** Les flèches sont décrites par trajet et intensité, sans supposer de dimensions de dalle ni calculer un flux local absent du modèle 1D.
- **Q12 et Q21 — lectures récupérables.** La tangente de Q12 est déterminée par la condition de maximum de $UI$. Les lectures de Bode sont recalculées à partir de la FTBO, avec les valeurs arrondies imposées de $L,C$. Le réglage est donné relativement au gain unitaire du document réponse. Si $p$ est exprimé en $\mathrm{s^{-1}}$, le coefficient d’une intégration temporelle de l’erreur en $\mathrm{W/V}$ vers un rapport cyclique porte dimensionnellement un facteur $\mathrm{s^{-1}}$ en plus de $\mathrm{V/W}$.
- **Q22–Q24 — performances.** L’annulation de l’ondulation est celle du premier ordre en amplitude de porteuse. L’annexe « 25° sud » est employée sans correction non documentée pour le décalage d’azimut. La suffisance annuelle n’est pas une preuve d’autonomie instantanée.
- **Q34 — incohérence interne significative de la source.** Avec les deux coefficients $+0{,}7$ de la troisième ligne de $F$, les valeurs annoncées pour les tubes 5 et 7 donnent $+51{,}8\ \mathrm{kN}$ suivant $\vec z_1$ au lieu de zéro. Aucun signe de coefficient ni d’effort n’a été modifié arbitrairement. Le classement et la contrainte de Q34–Q35 sont conditionnels au vecteur explicitement fourni.
- **Q35 — portée de la validation.** La comparaison à la rupture est une vérification en contrainte normale ; ce n’est ni une étude de flambement ni un calcul de la variation angulaire de la plaque.
- **Q36–Q37 — convention de synthèse.** Calcul sur l’énergie consommée, sans crédit pour injection de surplus, avec les facteurs d’émission fournis. Les totaux utilisent le socle arrondi à 730 du document réponse. Le stockage comprend dix jeux, et non dix remplacements en plus du premier jeu.

## Compteurs

Les deux premiers compteurs concernent les erreurs identifiées restant dans le corrigé, non les anomalies de l’énoncé. Le dernier dénombre les questions non **intégralement** traitables sur la source extraite (Q10, Q23, Q28) ; aucune des 37 questions n’est omise.

- erreurs_majeures : 0
- erreurs_mineures : 0
- questions_non_traitees_source : 3
