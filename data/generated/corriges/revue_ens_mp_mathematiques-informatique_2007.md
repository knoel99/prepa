# ENS MP — Mathématiques-informatique 2007 · Revue du corrigé

## Source et périmètre

Le fichier demandé, `data/sources/annales/ens_mp_mathematiques-informatique_2007/sujet.txt`, a été lu intégralement. Il contient une notice de provenance et l’adresse du sujet. Il ne transcrit aucune question. Le registre local `src/bellecopie/corpus/banques_donnees/ens_informatique_2007.py` associe exactement cette adresse au cahier commun MP-PC de Mathématiques-informatique 2007.

Les huit pages du fac-similé `data/sources/annales/ens_mp-pc_mathematiques-informatique_2007/sujet.pdf` ont donc été lues, de la page de garde à l’indication finale de Q8.3. La garde porte le code 70.05M, la session 2007, la filière MP groupe I pour Paris, Lyon et Cachan, et une durée de quatre heures. Le fichier texte voisin du PDF ne contient que huit sauts de page. La lecture du scan a permis de traiter la totalité du sujet sans accès réseau.

La revue porte sur les deux rédactions établies à partir de cet énoncé. Aucune copie de candidat n’était jointe à la notice. Aucun rapport de jury n’a été utilisé et aucune appréciation n’est attribuée au jury. Les algorithmes sont exposés par leur principe, comme demandé en page 2.

## Couverture

Les deux corrigés suivent les huit parties et les **38 questions ou sous-questions** donnant lieu à une réponse.

- **1 — Préliminaires** · 4 réponses de Q1.1.1 à Q1.2.2.
- **2 — Mots réduits** · 4 réponses de Q2.1 à Q2.4.
- **3 — Groupes libres** · 4 réponses de Q3.1 à Q3.4.
- **4 — Rang d’un groupe libre** · 9 réponses couvrant Q4.1, les deux sous-questions de Q4.2, les trois de Q4.3 et les trois de Q4.4.
- **5 — Mots cycliquement réduits et conjugaison** · 4 réponses de Q5.1 à Q5.4.
- **6 — Groupe fondamental d’un graphe** · 7 réponses de Q6.1 à Q6.7.
- **7 — Sous-groupes d’un groupe libre** · 3 réponses de Q7.1 à Q7.3.
- **8 — Représentations des groupes libres** · 3 réponses de Q8.1 à Q8.3.

Les repères 1.1, 1.2, 4.2, 4.3 et 4.4 introduisent les hypothèses communes aux sous-questions qui les suivent. Ils n’appellent pas de solution supplémentaire. Aucune question ne reste en suspens.

## Points de fond vérifiés

- **Q1.1.1 à Q1.2.2.** La réciproque respecte aussi le neutre. Les arguments de minimalité incluent le produit vide. L’inversion d’un produit renverse l’ordre de ses facteurs.
- **Q2.1 à Q2.4.** Le mot de 19 lettres a été relu sur un agrandissement de la page 2. Le recalcul par pile donne sept suppressions et conserve les positions d’origine 1, 6, 13, 18 et 19. Le résultat est $a\bar b aab$. Le cas des suppressions qui se chevauchent est traité séparément. La preuve d’unicité applique la récurrence à chacun des deux premiers successeurs. L’optimalité du temps linéaire suppose une restitution explicite du mot.
- **Q3.1 et Q3.3.** La loi de groupe est définie sur les mots réduits. Pour l’identité demandée sur des mots quelconques, la notation $\odot$ désigne le calcul par concaténation suivie de réduction. Le prolongement d’une application est justifié par l’invariance de l’évaluation lors d’une suppression.
- **Q4.2.1 et Q4.2.2.** Les barres ont été vérifiées sur la page 4. Les substitutions réciproques de Q4.2.1 ont été recomposées dans les deux sens et redonnent les lettres de chaque alphabet. En Q4.2.2, la somme signée des occurrences de $a$ s’annule sur les deux images, mais vaut un sur $a$.
- **Q4.3.1 à Q4.4.3.** Le symbole $\rho$ dans le diagramme désigne la bijection entre $B$ et la base vectorielle. Pour la surjectivité de l’application linéaire, il suffit d’atteindre chaque vecteur de base. Le morphisme de comptage, lui, a des coordonnées entières. Pour l’injection de Q4.4.2, les différences d’indices consécutifs sont non nulles et le produit garde l’ordre des blocs.
- **Q5.1 à Q5.4.** L’unicité porte sur une factorisation par concaténation. Le facteur central d’un mot réduit non vide reste non vide. Dans le sens difficile de Q5.3, on raccourcit le conjugateur d’une lettre en conservant un mot cycliquement réduit. Le test algorithmique traite d’abord le neutre.
- **Q6.1 à Q6.7.** La preuve d’unicité d’un pas utilise les arêtes entrantes pour les lettres barrées. Le parcours d’arbre considère les deux sens. Le codage des seules traversées hors arbre fournit un inverse à gauche et établit la liberté de la famille obtenue. Chaque arête de l’ensemble initial est comptée une seule fois.
- **Q7.1 à Q7.3.** Le relèvement d’un lacet tient compte des raccords au sommet de base. Dans la construction par cycles, les mots vides et les boucles identiques sont pris en compte. La borne $O(n+N^2+1)$, pour $n$ mots de longueur totale $N$, comprend la recherche des conflits, les fusions, le parcours de l’arbre et la restitution des mots. Le guide vérifie la construction sur les deux générateurs de Q4.2.1.
- **Q8.1 à Q8.3.** Le choix d’un domaine initial exclut l’inverse de la dernière lettre et la première lettre du mot. Le produit matriciel agit de droite à gauche. Pour les séries, les puissances négatives sont traitées à partir de l’inverse de Q8.2. Le coefficient choisi en Q8.3 reçoit une seule contribution, même lorsque des blocs non voisins utilisent la même lettre.

**Convention de rang zéro.** Le sujet part d’alphabets et de bases non vides. Q6.7 autorise toutefois un arbre, et Q7.2 le sous-groupe trivial. Les deux versions signalent en Q4.4.3 l’extension à $F(\varnothing)=\{1\}$ de base vide. Aucune convention supplémentaire n’est requise pour les rangs positifs.

## Figures et lisibilité

Le diagramme de la page 4 est lisible et son égalité de commutation est établie en Q4.3.1. La figure 1 de la page 5 montre notamment les deux départs par $a$ depuis $s_2$. Le guide utilise ces arêtes pour expliquer l’hypothèse de Q6.1. La figure 2 de la page 8 confirme les domaines définis par les inégalités de la page 7. L’utilisation de leurs intérieurs en Q8.1 évite le recouvrement des frontières. Aucune donnée graphique n’a dû être estimée ou reconstituée.

## Contrôles de forme et de rendu

Le contrôle local a retrouvé les mêmes 38 repères, dans le même ordre, avec une solution par repère dans chaque version. Le guidé comporte 58 indications. Chaque solution est précédée d’une à trois indications. Le guide propose également des rappels de cours, neuf encadrés de méthode et neuf encadrés consacrés aux pièges. Il occupe environ 2,30 fois la taille du brut en octets.

Le rendu local du dépôt a été vérifié avec les solutions et indications repliables. Les tableaux initialement envisagés pour les étapes et les cas ont été remplacés par des listes, car le lecteur affichait les séparateurs du Markdown. Les 451 formules du brut et les 789 du guide ont été rendues sans erreur par KaTeX. Les 49 blocs du brut et les 69 du guide contiennent chacun une seule relation. Les délimiteurs sont appariés et les trois fichiers ne contiennent aucun caractère de contrôle en dehors des sauts de ligne.
