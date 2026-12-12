# Revue du corrigé — Centrale-Supélec MP, Sciences industrielles 2019

Les 25 questions sont abordées, dans l’ordre, dans les deux versions. La source est l’extraction du sujet et de son document réponse. Aucun rapport de jury ni corrigé de référence n’a été fourni.

## Productions graphiques limitées par la source

| Question | Résultat conservé ou reconstitué | Ce qui ne peut pas être vérifié sur l’extrait |
|---|---|---|
| Q2 | Domaine admissible et non-conformité du bateau explicitement confirmée par I.B | Franchissements du seuil par la courbe de la figure A |
| Q5 | Boucle bâti–vérin–bras et organes extérieurs à cette chaîne | Raccordement aux ports précis des icônes de B |
| Q6 | Course géométrique attendue : environ $3\,428\ \mathrm{mm}$ | Lecture indépendante de la différence d’ordonnées de la figure 7 |
| Q15 | $\zeta\simeq0{,}54$ par le calcul exact du pic ; $\omega_n$ et $V_{G0}$ exprimés en fonction de $\lambda_*$ | Valeur de $\lambda_*$ sur le second abaque de la figure 11, donc application numérique absolue incomplète |
| Q16 | Cassures, pentes, position relative du pic et maximum $+3\ \mathrm{dB}$ | Calage absolu en pulsation sur C, tributaire de Q15 |
| Q17 | Produit des transferts et reports d’ordonnées caractéristiques pour la courbe rouge | Tracé point par point sans la courbe de gain du bateau |
| Q18 | Test d’admissibilité des quatre réglages | Identification du ou des numéros satisfaisant le seuil sur la figure 12 ; les volumes ne suffisent pas |
| Q22 | Seuil fréquentiel, bornes temporelles à 5 % et règle de sélection conjointe | Numéro du correcteur et temps de réponse observés, faute des traits des figures 16, 17 et D |

## Points d’interprétation contrôlés

- **Q7–Q8 — Longueur du bras et convention d’effort.** La ligne de paramétrage porte $CE=d$, alors que la cote fournie et la question d’effort désignent $h$. Le calcul identifie $CE$ à $h=9{,}2\ \mathrm m$. L’effort positif est une poussée de A vers B. Les efforts numériques de Q8 proviennent du modèle analytique, pas d’une lecture supposée de la figure 8. La majoration de 100 % et le partage entre deux vérins sont appliqués chacun une seule fois.
- **Q8 et Q11 — Arrondis.** Avec $g=9{,}81\ \mathrm{m\,s^{-2}}$ au lieu de $10$, la pression maximale est voisine de $90\ \mathrm{bar}$ au lieu de $92$, et la surface de Q11 d’environ $0{,}0142\ \mathrm{m^2}$ au lieu de $0{,}0145$. Cela ne modifie pas les conclusions. Q24 emploie le $g=10$ imposé.
- **Q13 — Incompressibilité.** Pris à la lettre avec conditions initiales nulles, l’énoncé « dérivée de $\Delta p_E$ nulle » imposerait une pression sans variation et ne permettrait pas d’obtenir (III.4). La réduction cohérente consiste à annuler le terme de stockage $(V_E/K)\,\mathrm d\Delta p_E/\mathrm dt$ dans la continuité, en conservant une pression variable.
- **Q15 — Pas de loi inventée pour l’abaque.** La pulsation de houle choisie n’est pas identifiée arbitrairement à la pulsation du pic ou à une coupure à $-3\ \mathrm{dB}$.
- **Q19 — Homogénéité.** Une lecture du facteur de longueur comme $1/(2L)$ dans la formule transcrite de l’inertie donnerait la dimension d’une masse. L’intégration sur le cylindre donne le facteur $L/2$. Le rayon utilisé pour la vitesse du câble reste $D_{\max}/2$ et non $R_{\max}$.
- **Q23–Q25 — Essai final.** Le modèle de tension et la période sont fournis dans le texte : le calcul du déplacement ne nécessite pas de reconstituer la figure 18. L’essai ponctuel et la conformité sur toute la bande sont distingués.

## Compteurs

Les compteurs d’erreurs concernent les erreurs identifiées dans les réponses rédigées, non les ambiguïtés de transcription signalées ci-dessus. Le compteur de source recense les questions dont **au moins une production demandée** reste non restituable intégralement à cause de l’extraction, même lorsque la méthode ou la conclusion est disponible.

- erreurs_majeures : 0
- erreurs_mineures : 0
- questions_non_traitees_source : 8 (Q2, Q5, Q6, Q15, Q16, Q17, Q18, Q22)
