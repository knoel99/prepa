# Revue — Robot SINTESI Pharmathek, Centrale-Supélec TSI 2024

**Périmètre.** Les 40 questions sont présentes, dans l'ordre, dans les deux corrigés. La source disponible est le texte extrait de l'énoncé. Aucun rapport de jury, fichier de mesures, document réponse exploitable ni copie IA antérieure distincte n'est fourni. Les valeurs de simulation ne sont pas présentées comme des mesures.

## Limites affectant un résultat demandé

| Question | Donnée manquante | Résultat conservé et limite |
|---|---|---|
| Q3 | Dentures, rayon primitif et disposition des brins sur A | Rapports littéraux et unité ; $0{,}01\ \mathrm{m\,rad^{-1}}$ est une valeur imposée pour la suite. Pas de valeur reconstruite de $\rho_1$. |
| Q7 | Courbes de la figure 7 ou vecteurs numériques | Extraction des maxima par pente et par intégration ; $2{,}32\ \mathrm{m\,s^{-1}}$ est une pointe théorique, pas une lecture. |
| Q18 | Montée de vitesse et courant de la figure 13 | Identification par constante de temps ou par couple et accélération ; $1{,}98\ \mathrm{ms}$ est le temps prévu à partir de l'inertie constructeur, non un temps mesuré. |
| Q32 | Actions et synchronisations dans les états de D | Méthode de cumul, garde E3 et exemple de séquence. Les durées de E2, E3 et E4 ne découlent pas du tableau 6 seul. |
| Q33 | Tableau de D et temps des états | Itinéraire, durées de trajet, décisions liées au rang et dates symboliques fournis. Les dates absolues de toutes les transitions ne sont pas connues. |
| Q34 | Temps de manipulation EUCLID3D | Décomposition du temps total et gain de $2{,}9\ \mathrm s$ sur les seuls trajets. Pas de gain global chiffré. |
| Q35 | Chronogrammes et zones à compléter de E | Justification des paliers par la puissance prélevée nulle ; bornes temporelles non inventées. |
| Q36 | Ordonnées finales de la figure 24 et de E | Formules des économies absolue et relative ; la graduation de $2000\ \mathrm J$ n'est pas assimilée à une énergie finale. |
| Q37 | Courbes de la figure 25 | Demi-tour justifié, limites converties et critère de pente fourni ; conformité de l'essai non certifiée. |
| Q40 | Valeurs extrêmes des réponses de la figure 26 | Effet au déport de 15 cm repris du texte, seuil angulaire et solution de conception fournis ; dépassements non chiffrés. |

## Reconstructions et points d'attention

- **Q2 et Q39 :** le fond de dessin manque, mais les raccordements cinématiques et la branche de perturbation sont entièrement spécifiés en texte. Le signe de Q39 est celui de l'équation résolue en accélération.
- **Q12–Q15 :** la constante entre phases est convertie en constante de couple par phase avant de passer au modèle continu. Les calculs suivants utilisent successivement les valeurs imposées $K=0{,}9\ \mathrm{Wb}$ et $r=8\ \Omega$, pas des valeurs supposées lues sur un schéma.
- **Q16–Q18 :** les inscriptions du modèle causal de la figure 12 ne sont pas lisibles. Les deux formes, inductance négligée ou conservée, sont distinguées. Le courant de $40\ \mathrm A$ est une échelle résistive, pas une discontinuité physique dans une inductance.
- **Q21–Q22 :** l'allure et les puissances sont reconstruites avec le profil triangulaire, l'inertie imposée et la course de $2{,}7\ \mathrm m$. La moyenne d'environ $29\ \mathrm W$ correspond à la répétition de la fenêtre de $15\ \mathrm s$ ; la formule en fonction de la période est donnée. Ce n'est pas une numérisation de B.
- **Q25 et Q29 :** les paramètres de vitesse sont ceux explicitement adoptés dans le sujet, pas une lecture indépendante de la figure 17. Le réglage de marge de phase est calculable sans C par le module et la phase de la boucle ouverte.
- **Portée des conclusions :** la résolution du codeur n'est pas la précision de l'axe ; la distance parcourue n'est pas l'énergie prélevée ; un suivi qualitativement bon n'est pas une mesure de dépassement.

## Compteurs

Les erreurs désignent des erreurs majeures ou mineures identifiées et restant dans les corrigés. Le compteur de source compte une fois chaque question du premier tableau dont **une partie du résultat demandé** reste inaccessible, même si sa méthode et ses autres résultats sont fournis. Il ne compte pas comme manquante une simple annotation graphique intégralement remplacée par un équivalent textuel ou analytique.

- erreurs_majeures : 0
- erreurs_mineures : 0
- questions_non_traitees_source : 10
