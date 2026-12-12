# X-ENS MP — Physique 2010 · Revue

## Identification du sujet

Le fichier demandé, `data/sources/annales/x-ens_mp_physique_2010/sujet.txt`, a été lu intégralement. Il contient une notice JSON de huit lignes. Son champ `lien_source` correspond exactement à l’adresse de l’épreuve **ENS MP, Physique MPI, 2010** dans `src/bellecopie/corpus/banques_donnees/physique_mp_2010.py`. La provenance mentionne dans les deux cas le microrésonateur optomécanique et la référence 10.02M.

Le texte intégral utilisé est `data/sources/annales/ens_mp_physique-mpi_2010/sujet.txt`, de la couverture à la fin de la page 16. Le PDF `sujet.pdf` du même répertoire a servi à contrôler la garde, les formules sensibles et les figures. **La garde attribue cet écrit de cinq heures aux ENS de Paris, Lyon et Cachan.** Les titres et les noms de fichiers conservent le libellé X-ENS demandé. La composition de physique de l’École polytechnique sur les particules et les pores nanométriques est une autre épreuve de la session 2010.

Les deux versions ont été rédigées à partir de l’énoncé. La revue porte sur leurs réponses, sans attribution au jury ni notation d’une copie source. La signature de rédaction reproduit le libellé demandé.

## Figures et limites de la transcription

La transcription textuelle perd des flèches, des connexions et certaines barres de moyenne. Les dessins nécessaires aux réponses ont pu être lus sur le PDF du dépôt. Aucune valeur numérique n’a été déduite d’une échelle graphique illisible.

| Questions | Élément à vérifier | Conclusion du contrôle |
|---|---|---|
| Q1 à Q11 | Figures 1 à 4, pages 2 à 5 | Le modèle est unidimensionnel. Le tracé de Q3 est construit avec la solution du mouvement libre et les conditions de lâcher. Il illustre un amortissement faible, sans attribuer de valeur expérimentale à $\gamma$. |
| Q12 à Q16 | Figures 5 et 6, page 6 | Le circulateur envoie le retour vers $Ph_2$. Les deux faces de la séparatrice portent des signes opposés. À différence de marche nulle, $Ph_1$ est sombre et $Ph_2$ reçoit toute l’intensité. |
| Q18 à Q22 | Figures 7 et 8, pages 8 et 10 | La platine déplace $M_1$. Le déplacement commandé se retranche de la différence des bras. Le signal de mesure est prélevé avant le filtre du trajet de retour. |
| Q26 à Q30 | Figures 9 à 11, pages 10 et 11 | Le photocourant de la diode supérieure entre au nœud du suiveur. Celui de la diode inférieure en sort. Les deux capacités rejoignent des potentiels fixes et donnent une capacité dynamique de $2C$. |
| Q31 et Q32 | Figure 12, page 12 | Les deux diodes sont reliées au rail négatif. Les résistances de rétroaction des convertisseurs valent $R'$. Les quatre résistances du soustracteur sont égales, la voie 2 rejoignant l’entrée non inverseuse. |
| Q37 à Q44 | Figure 13, page 13, et notations des pages 13 et 14 | $P_{\mathrm{in}}$ est la puissance qui arrive sur le miroir avant. Après Q38, $\overline P$ désigne la puissance moyenne émise. |
| Q45 à Q56 | Figure 14 et équations (15) à (19), pages 15 et 16 | Le paquet $n$ précède le paquet $n+1$ et le recul est positif dans le sens incident. Les barres sur $\overline x$, $\overline k$ et $\overline d$ distinguent les références moyennes des valeurs individuelles. |

## Points de fond et corrections retenues

### Oscillateur et mesure

- **Q2 et Q3 — Coquille confirmée sur la page 3.** Le rapport imprimé $\lambda/\omega_0$ est dimensionné. Le petit paramètre pertinent est $\gamma/\omega_0$. La résonance en amplitude sous excitation sinusoïdale fait intervenir $\omega_0^2-\gamma^2/2$ sous la racine. Pour le lâcher sans vitesse, on utilise $\omega_0^2-\gamma^2/4$. La différence est du second ordre. Le terme en sinus de Q3 annule exactement la pente initiale.
- **Q5 à Q11 — Portée de la moyenne.** La force fluctuante est statistiquement centrée. Sa moyenne temporelle sur une période est nulle dans l’approximation périodique du sujet. La puissance moyenne dépend du produit de la force et de la vitesse. L’hypothèse d’une puissance injectée inchangée est propre à la commande idéale. Le calcul de Q7 retient $300\,\mathrm K$ pour la température ambiante.
- **Q14 à Q20 — Sens de la pente et critère de durée.** La pente positive maximale exige une différence de bras égale à $-\lambda/8$ modulo $\lambda/2$. La dérive de $\lambda/8$ annule cette pente. Le premier zéro, à $t_d/8$, fournit seulement une échelle de temps. L’énoncé ne chiffre pas la variation acceptable. Le choix de $1\,\%$ illustre le calcul pour une tolérance explicite. En Q19, l’estimation de vingt minutes extrapole le modèle linéaire à l’échelle de sortie. À seuil résiduel fixé, le facteur de prolongation est $1+\beta\alpha_{\max}$.
- **Q21 et Q22 — Effet du gain.** Avec $G=\beta\alpha_{\max}$, une faible réponse du filtre seul ne garantit pas la pleine sensibilité. Il faut que $G|H(\omega_0)|$ soit petit devant 1. La coupure proposée est un exemple compatible avec cette contrainte. Le guidé vérifie également la réponse à une rampe de dérive.

### Photodétection et statistique

- **Q27 — Arrondi à une borne.** Avec les constantes données, la photosensibilité idéale vaut environ $0{,}5091\,\mathrm{A\,W^{-1}}$. La borne de résistance est proche de $982\,\Omega$. Le choix de $980\,\Omega$ maintient les deux tensions inverses au-dessus de $10\,\mathrm V$. Arrondir à $1\,\mathrm{k}\Omega$ abaisserait l’une des tensions à environ $9{,}91\,\mathrm V$ dans le cas extrême.
- **Q28 à Q32 — Contrôle des signes et de la bande passante.** La constante de temps du premier montage vaut $2RC$. Chaque convertisseur du second montage fixe la tension de sa diode grâce à la masse virtuelle. Le signe des sorties a été vérifié en n’éclairant que la voie 2.
- **Q36 — Données d’estimation.** Le sujet fournit les puissances. La distance d’un mètre, le diamètre pupillaire de trois millimètres, la focale oculaire de dix-sept millimètres et la dimension du filament sont des hypothèses explicites pour comparer des ordres de grandeur. Aucune de ces dimensions ne provient d’une figure.
- **Q37 à Q44 — Loi et limites.** La durée de vie néglige le premier trajet partiel devant de nombreux allers-retours. La variance exacte du comptage binomial vaut $NT(1-T)$. Les incertitudes numériques utilisent la limite de Poisson demandée, avec un nombre moyen proportionnel à la durée de mesure.

### Paquets réfléchis

- **Q47 à Q51 — Deux durées distinctes.** La durée d’interaction du paquet avec le miroir diffère de sa durée de passage devant un observateur fixe. La variation de position intervient une fois dans la première durée et deux fois dans la longueur réfléchie. La force moyenne sur l’interaction est affectée à l’instant final par hypothèse de l’énoncé.
- **Q49 et Q53 — Position initiale.** L’argument qualitatif compare un paquet fluctuant à un précédent paquet moyen, hypothèse explicitée juste avant Q50. Pour une position initiale quelconque, le signe de la variation de densité se déduit du déplacement effectif. La formule de Q53 néglige les positions devant $c\tau$ dans le facteur qui multiplie $x_{n+1}$.
- **Q55 — Nature de la moyenne.** La conservation du flux assure l’égalité des moyennes temporelles en régime stationnaire. La durée de passage dépend de la longueur du paquet réfléchi. Dans la formule (18), la moyenne non pondérée sur les paquets coïncide avec $\overline d$ au premier ordre en fluctuation. Une correction relative d’ordre $A/\overline k$ peut subsister au-delà.
- **Q56 — Ordres du développement.** En notant $\delta_n$ la fluctuation relative incidente, le terme $-A\delta_n$ fournit la réduction cherchée. Négliger tous les produits de petites quantités supprimerait cet effet. Les égalités approchées des corrigés indiquent l’ordre de validité des résultats (17) à (19).

## Vérifications numériques et éditoriales

| Repère | Résultat contrôlé |
|---|---|
| Q7 | Raideur proche de $3{,}95\times10^6\,\mathrm{N\,m^{-1}}$ et amplitude de $46\,\mathrm{fm}$ |
| Q16 | Environ $0{,}113\,\mathrm s$ pour la tolérance illustrative de $1\,\%$ et une dérive de temps caractéristique $10\,\mathrm s$ |
| Q29 et Q30 | Coupure voisine de $81\,\mathrm{kHz}$ et amplitude relative de $0{,}081$ à $1\,\mathrm{MHz}$ |
| Q38 | Puissance intracavité de $0{,}20\,\mathrm W$ et durée de vie voisine de $27\,\mathrm{ns}$ |
| Q44 | Incertitudes relatives de $5{,}6\times10^{-9}$ en une seconde et de $1{,}8\times10^{-4}$ en une nanoseconde |

Les quatre parties couvrent les 56 questions dans l’ordre de l’énoncé. Chaque version comporte 56 solutions. Le guidé ajoute 76 indications et six rappels de cours. Les contrôles locaux portent sur les titres, l’appariement des délimiteurs mathématiques, l’unicité de la relation dans chaque formule en bloc, le rendu KaTeX et l’absence de caractères de contrôle parasites.
