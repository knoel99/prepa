# ENS PC — Mathématiques-informatique 2003 · Revue

## Source et périmètre

Le fichier `data/sources/annales/ens_pc_mathematiques-informatique_2003/sujet.txt` a été lu intégralement. Il contient une notice de provenance, sans le texte des questions. La référence du document est celle de l’épreuve commune MP–PC dans le registre local `src/bellecopie/corpus/banques_donnees/ens_informatique_2003.py`.

Le corrigé repose sur la lecture des neuf pages de `data/sources/annales/ens_mp-pc_mathematiques-informatique_2003/sujet.pdf`. La garde porte les références ULC 320 et J. 5017, la session 2003 et la mention de la filière PC, groupe I, pour les ENS de Paris et de Lyon. Elle précise une durée de quatre heures et l’interdiction de la calculatrice.

Les quatre figures sont lisibles sur les pages du PDF. La réussite de la page 3, le tableau de la page 5, le détail d’insertion de la page 6 et le couple de tableaux de la page 7 ont été confrontés aux calculs. **Aucune donnée graphique ne reste indéterminée.**

Les deux textes couvrent les 17 questions du cahier, y compris les demandes successives de Q1.7, Q2.3 à Q2.6 et Q3.3 à Q3.4. Les algorithmes suivent la consigne de haut niveau de la page 2. Il s’agit d’une rédaction à partir du sujet. La revue porte sur ces deux versions, sans notation de copie antérieure ni attribution au jury.

## Points vérifiés et corrections apportées

- **Q1.1 à Q1.3 — Sens des opérations.** La multiplication à droite agit sur les positions. Le tri qui préserve une sous-suite croissante va de la pile donnée à l’identité. L’inversion des déplacements justifie le retour au sens retenu pour définir le coût.
- **Q1.4 et Q1.5 — Risque de réponse erronée.** La ligne du bas de la figure 1 contient les valeurs 1, 3, 4 aux positions initiales 5, 3, 7. La reconstruction conserve les prédécesseurs au moment de la pose et renvoie les indices 2, 3, 7, de valeurs 2, 3, 4.
- **Q1.6 et Q1.7 — Optimalité.** Le compteur des échanges est contrôlé par les inversions restantes. Pour la variante, la pile 2, 3, 1 demande un seul déplacement mais le compteur modifié en enregistre deux.
- **Q2.1 à Q2.4 — Cas limites et conventions.** La récursion compte la partition vide de zéro. Les lignes des tableaux sont comptées depuis le bas. La preuve du miroir utilise la commutation admise en page 6. La construction par blocs vaut aussi pour une pile d’une seule carte.
- **Q2.5 — Justification de la surjectivité.** La descente a été vérifiée pour une paire arbitraire. La colonne du remplacement se trouve à droite ou à l’aplomb de la précédente. La rédaction précise pourquoi la réinsertion recrée le coin supprimé, même lorsque celui-ci était sur la ligne du bas. Dans la figure 4, la première descente transporte successivement 7, 6, 5 et 4.
- **Q2.6 — Deux dénombrements.** Le résultat de Schützenberger admis en page 8 concerne la permutation inverse. Le comptage par paires inclut l’identité et tient compte des deux ordres à l’intérieur de chaque paire ainsi que de l’ordre des paires.
- **Q3.1 à Q3.3 — Portée des hypothèses.** L’orthogonal stable est pris pour le produit hermitien invariant. Pour établir l’irréductibilité sur l’hyperplan, il suffit qu’un vecteur non nul ait deux coordonnées différentes. Exiger qu’elles soient toutes distinctes laisserait une lacune.
- **Q3.4 — Base et dimensions.** Les images des vecteurs de base sont écrites en colonnes. Les dimensions se déduisent de la classification admise en page 9 et du retrait d’un coin. Les sommes de leurs carrés valent 6, 24 et 120 aux degrés 3, 4 et 5.

## Contrôles locaux

Sur les 5 913 permutations de tailles 1 à 7, un parcours en largeur depuis l’identité a donné les distances minimales pour chacun des deux jeux de déplacements. Ces valeurs concordent avec le calcul par les sous-suites et celui par les inversions. La reconstruction par prédécesseurs donne chaque fois une sous-suite de longueur maximale, contrôlée par énumération des sous-suites. L’inversion de Robinson-Schensted retrouve chaque entrée. Les identités concernant le miroir et l’inverse sont également vérifiées sur cet ensemble.

La récurrence de Q2.1 donne successivement 1, 2, 3, 5, 7, 11, 15, 22, 30 et 42 pour les tailles 1 à 10. Les six matrices de Q3.4 ont été relues dans chaque fichier et leurs 36 produits comparés aux compositions correspondantes.

**Mise en forme.** Le contrôle du rendu a conduit à rétablir les délimiteurs de bloc de la formule des indices en Q2.3 et à remplacer les tableaux Markdown dont les séparateurs restaient visibles. Le lecteur local rend les formules sans erreur KaTeX. Chaque version comporte 17 solutions. Le guidé contient 35 indications graduées et mesure environ 2,4 fois le brut en caractères. Aucun fichier de métadonnées n’a été produit.
