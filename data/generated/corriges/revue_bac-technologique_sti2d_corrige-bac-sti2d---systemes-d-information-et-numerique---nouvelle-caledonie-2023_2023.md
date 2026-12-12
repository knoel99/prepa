# Revue du corrigé — Bac technologique STI2D, systèmes d’information et numérique, Nouvelle-Calédonie 2023

## Périmètre de la relecture

Le fichier `sujet.txt` désigné pour cette épreuve contient les **15 pages du corrigé 23-2D2IDSINNC1C**. Plusieurs réponses se réduisent à un renvoi vers un document réponse. La relecture porte sur ce corrigé fourni et sur les deux rédactions, sans copie de candidat distincte.

Les libellés, données et schémas ont été confrontés aux documents de la même session présents dans le dépôt.

- Le texte intégral et le PDF du corrigé 23-2D2IDSINNC1C fournissent en particulier les DR1 à DR4, pages 6 à 9, et les DRS1 à DRS5, pages 13 à 15.
- Le texte et le PDF de l’énoncé 23-2D2IDSINNC1, dans le dossier `bac-technologique_sti2d_bac-sti2d---systemes-d-information-et-numerique---nouvelle-caledonie-2023_2023`, donnent les consignes, les documents techniques et les schémas vierges. Les pages citées ci-dessous sont celles imprimées sur les documents.

Les deux versions suivent les **21 questions communes et les 14 questions spécifiques**. Les tracés demandés sur papier sont restitués par des grilles de valeurs, des flèches et des parcours ordonnés.

## Écarts qui modifient la réponse ou sa portée

- **Q3.9 — Portée du contrôle de parité, erreur de fond.** La conclusion du corrigé fourni attribue au seul bit de parité une garantie de fiabilité. L’octet `0x11` est bien compatible avec le DR3 et ferme la trappe orange sur la chaîne n° 3. Un nombre pair d’inversions parmi les neuf bits contrôlés peut toutefois passer inaperçu. Les deux versions distinguent l’ordre attendu du contrôle réalisé.
- **Q4.3 et Q4.4 — Contradiction numérique et hypothèses économiques, erreur de fond.** La valeur de 3 886 kg calculée en Q4.3 représente 3,886 tonnes. La conclusion de la page 5 annonce à tort plus de quatre tonnes par an. L’énoncé ne donne ni le prix payé par le centre pour sa propre consommation, ni une durée de vie des panneaux ou de l’onduleur. La comparaison des tarifs et l’hypothèse d’une durée de vie inférieure à 16 ans ont été écartées. Le délai calculé est un retour simple hors frais.
- **QB.2 — Référence et définition d’image, incohérence documentaire.** La page 11 du corrigé donne `LGX-20CP`. Le tableau du DTS2, page 25 de l’énoncé, identifie la caméra comme `LXG-20CP`. C’est la seule proposition Raw Bayer à 50 images/s. Le DTS1, page 24, demande 2 048 × 1 048 pixels, tandis que le DTS2 et le corrigé indiquent 2 048 × 1 088 pixels. Le choix attendu est conservé avec une réserve sur les 40 lignes supplémentaires. Un recadrage permettrait d’obtenir le format demandé, mais la fiche ne précise pas si le système le permet.
- **QB.5 — Conclusion incomplète.** La question porte aussi sur le temps de traitement. Les solutions reprennent le temps maximal et distinguent les trois tests sur le triplet moyen du critère de proportion. Il faut au moins 145 600 pixels verts sur 182 000. Le dossier ne donne pas le nombre de pixels effectivement classés en vert. Le contre-exemple du guidé illustre cette limite avec une répartition fictive explicitement signalée.
- **QC.5 et QC.6 — Négations disparues à l’extraction, risque de contresens majeur.** La page 23 du PDF de l’énoncé montre deux barres distinctes, une sur To, l’autre sur Tf. Le texte extrait de l’énoncé les perd. Leur rétablissement donne bien la suite `0 1 0 1 0 1` du DRS5. Dans les six situations étudiées, le défaut suit Imax. La sortie signale un blocage accompagné d’un dépassement du seuil. Le DRS2 seul ne démontre ni la détection d’un blocage sans surintensité ni l’arrêt effectif du moteur.

## Figures et limites de lecture

- **Q1.2 à Q1.4.** La figure 1 du sujet, page 3, relie l’usine de méthanisation au camion. Le DT3, page 10, se lit avec une précision limitée. Les valeurs du DR1 corrigé ont été conservées comme lectures approchées sur 50 ans. Le crédit de production concerne l’indicateur d’énergie non renouvelable. Il ne suffit pas à établir un bilan de tous les impacts environnementaux.
- **Q2.1 à Q2.4.** Le symbole de pi et l’exposant du rayon sont dégradés dans le texte. Le calcul utilise la formule de la sphère. Les 1 384 sacs théoriques sont donnés page 4 de l’énoncé. Le résultat majoré de 1 730 sacs est distinct des 1 800 imposés pour la suite. La cote de 1,5 m et la référence du motoréducteur ont été lues sur la figure 2, page 5.
- **Q3.2 à Q3.8.** Le DT6, page 12, fixe les adresses et les ordres. La figure 4 et le DR3 confirment que le bit 0 est transmis en premier. La durée de 104,16 µs est lisible sur le DR3 vierge, page 17. La précision de cette cote explique le léger écart entre son inverse et le débit configuré. Le champ de contrôle `XX` est laissé tel que fourni.
- **Q4.1 et Q4.2.** Les images du DT7 et du DT8, pages 13 et 14, distinguent le rendement des modules et la production annuelle en courant alternatif. La somme des douze productions mensuelles redonne 48 575 kWh. Les 9 229 € du corrigé fourni sont l’arrondi à l’euro des 9 229,25 € utilisés pour calculer le temps de retour.
- **QA.1 à QA.3.** Seul le titre du DRS1 subsiste dans le texte fourni. Le trait vert du corrigé, page 13, passe sous la branche de reconnaissance du vert. Le diagramme vierge, page 26 de l’énoncé, permet de suivre la flèche à droite dès le premier test de couleur. Pour dix échecs, les quatre décisions sont comptées à chaque essai et le test de présence une seule fois. Le DRS1 attribue 0,6 s à l’ouverture. Cette donnée suffit au calcul du cycle global, mais ne prouve pas à elle seule le respect de l’exigence distincte d’évacuation en moins de 0,6 s.
- **QC.1 à QC.4.** Le DRS2 est absent de l’extraction au-delà de son titre. Le PDF corrigé, page 14, permet de rétablir le sens des liaisons. La tension de référence y est repérée Vmax à la sortie du bloc de référence. Les solutions reprennent la notation Vref des DRS3 et DRS4, également utilisée sur le schéma du potentiomètre à la page 22 de l’énoncé. L’égalité des tensions appartient au cas sans dépassement.

## Contrôles des deux versions

Les deux corrigés traitent les 35 questions dans l’ordre du dossier. Le rendu local reconnaît les 35 solutions repliables du guidé et ses 45 indications. Les grilles de réponse sont composées en texte aligné pour préserver les colonnes. KaTeX a validé les 123 formules des deux versions, dont 94 en bloc avec une seule relation par ligne.
