# Revue — Centrale-Supélec TSI — Sciences industrielles 2022

## Source et numérotation

Le corrigé exploite le texte du sujet et du document réponse transmis dans la demande. Aucun rapport de jury, aucune copie antérieure et aucun relevé graphique indépendant n’ont été fournis. Les doublons de pagination et de texte autour de Q27 à Q30 ne définissent pas des questions supplémentaires. Les deux versions comportent **36 questions distinctes**.

## Résultats non entièrement restituables sur la source

| Questions | Limite | Traitement retenu |
|---|---|---|
| Q2 | Adresses du schéma domestique en figure 3 absentes | Plage exacte sous forme paramétrée et exclusions réseau, diffusion, adresses attribuées ou réservées |
| Q3–Q5 | Trace spectrale de A absente | Constructions, formule d’identification du canal, tests de largeur et de puissance ; aucun canal ni niveau attribué arbitrairement |
| Q7 | Courbe de la figure 8 absente | Projection à 950 kPa, sans valeur inventée de $C_R$ |
| Q10 | Points d’essais de la figure 9 absents | Recalage exprimé à partir de la pente ; les $0{,}22\ \mathrm{m^2}$ de Q8 ne sont pas présentés comme un résultat d’essai |
| Q11 et Q13 | Enveloppe de la figure 10 et caractéristique de la figure 13 absentes | Maximum défini sur le domaine représenté ; conversion avec le rayon réel de 0,35 m et inversion de la caractéristique à 25 km/h |
| Q14 | Paramétrage graphique absent | Fermeture par conservation de la longueur de biellette dans des notations explicites ; correspondance exacte des cotes et zéros d’angle non restituable |
| Q15 | Caractéristiques des figures 13 et 15 illisibles | Composition et gain de linéarisation explicités, sans coefficient numérique extrapolé des graduations |
| Q35 | La synthèse dépend de mesures manquantes et les calculs de IV ne contrôlent pas toute la course | Validations partielles explicites, sans assimiler « indéterminé » à « non conforme » |

## Vérifications et points d’interprétation

- **Q4–Q5 :** l’extrait ne précise pas de convention graphique plus fine pour les bords du lobe. La bande à mi-puissance, la largeur au-dessus du seuil absolu de réception et l’espacement entre canaux ont été distingués.
- **Q6 :** deux conventions de distance sont explicitées. Pour un pas sur un tronçon rectiligne incliné, la pente routière exacte fait intervenir sa projection horizontale ; pour un pas planimétrique, on divise directement le dénivelé par le pas.
- **Q16 :** 1024 niveaux et code maximal 1023 ne sont pas confondus. Les deux conventions de gain du modèle linéaire sont indiquées.
- **Q21 :** le plateau absolu et la trace de B ne sont pas lisibles. La constante de temps et la **variation** de tension sont néanmoins imposées par la FTBO fournie ultérieurement et par la chaîne de retour.
- **Q23–Q27 :** les bornes sont calculables sans les courbes C et D. La marge de phase et la pulsation minimale imposent des inégalités strictes ; la limite de dépassement est inclusive. Le temps à 5 % est contrôlé en boucle fermée et non assimilé à l’inverse de la pulsation de coupure.
- **Q33 :** 5,75 mm/s est le majorant avant projection ; 5,2 mm/s est la vitesse du cas défavorable donnée dans le texte suivant, non une lecture directe de la figure 22.
- **Q35 :** discordance de libellé entre « axe transversal » en figure 2 et « axe longitudinal » en figure F. L’inclinaison avant-arrière relève de la première formulation. La stabilité latérale et la puissance disponible ne prouvent pas à elles seules le débattement de $\pm20\,\%$ sans basculement.

## Compteurs

Les erreurs comptées sont les erreurs identifiées restant dans les corrigés, et non les lacunes du document fourni. Le compteur de source dénombre les questions dont **au moins un résultat spécifique demandé** reste indéterminé, y compris le verdict de synthèse : Q2, Q3, Q4, Q5, Q7, Q10, Q11, Q13, Q14, Q15 et Q35. Toutes reçoivent une démarche ou un résultat conditionnel. Q21 et Q33 ne sont pas comptées car leurs résultats numériques sont déductibles indirectement.

erreurs_majeures: 0  
erreurs_mineures: 0  
questions_non_traitees_source: 11
