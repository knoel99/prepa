# X-ENS PC — Physique A 2025 · Revue

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · GPT-6.3 Astra ultra · vitesse standard

## Périmètre de la relecture

Les deux corrigés portent sur les **37 questions** du sujet « Miroirs à retournement temporel ». La rédaction part du texte intégral de `data/sources/annales/x-ens_pc_physique-a_2025/sujet.txt` et du PDF du même dossier pour les éléments graphiques. Il s’agit d’une rédaction originale. Le dossier de l’épreuve ne contient pas de rapport du jury. Les exemples de référence ont servi uniquement pour la forme.

## Lecture des figures et des notations

- **Q9 et Q10.** Le dessin manque dans l’extraction textuelle. La page 2 imprimée du PDF confirme l’incidence unitaire depuis la gauche et les repères des amplitudes réfléchie et transmise. La Q9 pose la situation sans autre consigne. La Q10 en demande le retournement.
- **Q17.** La légende seule ne permet pas d’identifier le mot ni l’ordre de retour des lettres. L’illustration de la page 1 imprimée montre « HELLO » revenant vers la bouche du locuteur, le O en tête. La réponse repose sur cette lecture directe.
- **Q21 et Q27.** Les fractions sont disloquées dans le texte. La page 4 imprimée confirme le terme radial du laplacien et l’aire élémentaire $\lambda^2/4$. La division de l’aire totale par cette aire donne $1600\pi$ éléments, soit 5 027 après arrondi par excès.
- **Tracés demandés.** Les schémas des Q9, Q10, Q14, Q19, Q25, Q29 et Q30 sont intégrés en texte à chasse fixe. Ils représentent des allures. Les formules précisent les positions, les échelles et les amplitudes. Les deux niveaux de la Q14 sont un choix de signal autorisé par l’énoncé.

Ces vérifications lèvent les ambiguïtés graphiques de l’extraction. Aucune donnée numérique n’a été estimée sur une figure absente.

## Points de physique contrôlés

**Q2 à Q5 — Renversement du mouvement.** La vitesse initiale et le temps changent simultanément de signe. Le frottement est pris linéaire comme le suggère la constante $K$. La solution retournée vérifie une équation avec anti-amortissement. La rédaction précise la branche de trajectoire retracée en Q2.

**Q7 à Q12 — Conventions d’amplitude.** Le signal $s$ désigne le champ à la source commun aux deux branches. Les coefficients de l’interface sont des amplitudes réelles signées. La vérification optique se fait à incidence normale, avec un même axe tangent pour le champ électrique. La division par $t_{12}$ exclut la réflexion totale.

**Q15 à Q20 — Date du foyer.** La lecture du miroir s’effectue autour de $T$. Un détail initialement émis à $a$ revient à $2T-a$. Le dessin de Q19 utilise la limite d’un pic centré en zéro et distingue les deux branches par leur sens de propagation. Pour un signal de durée finie, les branches peuvent se recouvrir. La Q20 explicite le champ du puits qui annule la contribution divergente.

**Q22 à Q26 — Onde sphérique.** Le facteur temporel est $e^{-i\omega t}$. En revenant du champ radial multiplié par $r$ au champ physique, la régularité impose deux amplitudes opposées. La limite centrale est finie. Le rayon du premier zéro vaut $\lambda/2$ et le diamètre entre les deux premiers zéros vaut $\lambda$.

**Q28 à Q33 — Trajets multiples.** La distance entre les interfaces vaut $2L$. Un aller-retour intérieur ajoute $4L$ et comporte deux réflexions depuis le milieu 2. Les résonances découlent de cette distance. Les deux descriptions de la restitution concordent, les répliques géométriques dans le temps correspondant au gain $|H|^2$ en fréquence. À durée d’enregistrement finie, les échos les plus tardifs sont tronqués. La symétrie des répliques repose sur l’approximation d’enregistrement complet demandée.

**Q34 à Q37 — Portée des résultats statistiques.** La somme de l’énoncé contient $N_t+1$ termes. Chaque trajet conserve son amplitude au retour. Les produits croisés sont nuls en moyenne et peuvent contribuer à une réalisation particulière. Aucune loi uniforme des amplitudes n’est présumée. Le contraste en amplitude d’ordre $\sqrt{N_t+1}$ suppose de nombreux échos de poids comparables. Le calcul en un point renseigne sur la focalisation temporelle.

La distinction entre impulsions séparées et gaussienne est importante en Q36. Pour la gaussienne donnée, un décalage de $\tau$ laisse une fraction $e^{-1/2}$ du maximum moyen. Supposer tous les échantillons hors centre de moyenne nulle ferait disparaître une partie du lobe focal.

## Vérifications et retouches

- **Q2, Q19 et Q30, précisions mineures.** La branche temporelle, la symétrie des positions sur le schéma et la fenêtre de contribution d’un trajet retour ont été précisées.
- **Q37, justification complétée.** Le calcul tient compte des paires de trajets qui partagent un indice et du recouvrement gaussien. La majoration des fluctuations reste valable aux extrémités du train d’échos.
- **Contrôles numériques.** Une sommation directe des couples de trajets pour quatre valeurs du facteur de réflexion par aller-retour a confirmé les poids des répliques et le gain spectral. Pour la cavité désordonnée, l’énumération de toutes les suites de signes équiprobables jusqu’à huit termes a reproduit la moyenne gaussienne attendue. Ces essais vérifient les calculs sur des cas particuliers.
- **Contrôles éditoriaux.** Les deux versions ont la même numérotation de Q1 à Q37 avec une solution par question. Le guidé contient 61 indications et représente environ deux fois la longueur du brut. Les contrôles locaux de structure, de densité des formules et de rendu KaTeX ont été effectués. Les trois tableaux du premier guidé ont été remplacés par des listes pour assurer leur lisibilité dans le lecteur du dépôt.

**Bilan de relecture.** Aucune question omise et aucune erreur majeure relevée après vérification. Les principales limites d’interprétation concernent la durée finie de l’enregistrement et le recouvrement des impulsions.
