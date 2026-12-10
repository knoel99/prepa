# X-ENS PSI — Physique PSI 2019 · Revue du corrigé

Les deux corrigés couvrent les 40 questions de la composition de physique (XCR), dans l’ordre de l’énoncé. La relecture s’appuie sur l’intégralité de `data/sources/annales/x-ens_psi_physique-psi_2019/sujet.txt` et sur les pages utiles du PDF associé.

## Écarts entre le texte extrait et le PDF

| Repère | Limite de l’extraction et traitement |
|---|---|
| Page de garde | Le texte extrait omet la durée et la consigne sur les calculatrices. Le PDF indique quatre heures et interdit leur usage. |
| Figures 1 à 4, Q1 à Q8 | Les schémas sont fragmentés dans l’extraction. Les deux faces de la section de rupture et la conversion de la torsion en déplacement axial sont décrites à partir du modèle et de la géométrie. Le bras de levier $D/2$ et le segment radial utilisé à la Q7 ont été vérifiés sur le PDF. |
| Figure 5, Q9 | L’encadré est illisible dans le texte extrait. Le PDF confirme la formule obtenue par bilan thermique. La quantité $P$ de la figure est donnée en kilogrammes et le logarithme est naturel. |
| Figure 6, Q15 et Q16 | Le texte ne conserve pas les courbes. Les intersections du PDF avec les niveaux $+1\,\mathrm A$ et $-1\,\mathrm A$ donnent environ $-0{,}30\,\mathrm V$ à l’anode et $-1{,}60\,\mathrm V$ à la cathode pour le dépôt seul. La précision est celle du graphique. La lecture du PDF rétablit aussi les unités $10\,\mu\mathrm m$ et $5\,\Omega$ dans les données de Q15. |
| Figures 7 et 8, Q21 à Q23 | La forme des boucles est mal restituée par l’extraction. Le sens de parcours de la figure 7 et l’aire énergétique sont établis par les équations. Pour la figure 8, seules les propriétés du cycle données dans l’énoncé sont utilisées. |

## Correction de l’énoncé en Q40

Le signe moins devant $\mu g\ell_0/\alpha$ figure dans le PDF. Avec l’axe vertical ascendant, la pente statique à la base vaut $-\mu g\ell_0/\alpha$. La réaction du sol est l’opposé de la pente totale multipliée par $\alpha$. Pour une réaction continue, la perte de contact correspond donc à

$$\partial_x\varepsilon(0,t_d)=+\frac{\mu g\ell_0}{\alpha}$$

Le signe imprimé donnerait une réaction de deux fois le poids. Pour le lâcher instantané de l’énoncé, le modèle à base fixe donne un saut de la réaction à l’arrivée du front de décompression. La réaction calculée passe de $Mg+ka$ à $Mg-ka$, avec $M$ la masse du ressort. Le seuil est $a_{\min}=Mg/k$. Il faut le dépasser strictement pour obtenir la séparation dans le modèle idéal. À l’égalité, la réaction nulle reste compatible avec le contact.

## Vérifications de fond

- **Q1 à Q8.** Le calcul de rupture compte les deux faces créées. Le seuil théorique correspond à une déformation d’environ $0{,}36$, ce qui éclaire la limite du modèle harmonique. Le paramètre de maille du fer vaut environ $2{,}9\times10^{-10}\,\mathrm m$, la charge de rupture théorique $3{,}8\times10^5\,\mathrm N$ et la raideur du ressort de Q8 $5{,}1\times10^2\,\mathrm{N\,m^{-1}}$.
- **Q9 à Q12.** Pour un fil cylindrique, le volume par unité de surface latérale vaut $d/4$. La distance de diffusion jusqu’au cœur est de l’ordre de $d/2$. On retrouve ainsi les exposants $-1$ et $-2$ et les domaines de validité par comparaison du rapport $\alpha d/\lambda_\mathrm{Fe}$ à l’unité.
- **Q13 à Q16.** Deux électrons sont consommés par ion de zinc déposé, ce qui fixe la charge minimale à transférer. À $1\,\mathrm A$, le calcul idéal donne environ $2{,}9\,\mathrm h$. Les potentiels de la figure 6 et la chute ohmique de $5\,\mathrm V$ donnent environ $6{,}3\,\mathrm V$ aux bornes de la cuve et $66\,\mathrm{kJ}$ dans ce modèle. À pH 5, sous la convention d’une pression de dihydrogène de $1\,\mathrm{bar}$, le seuil estimé sur le fer est d’environ $-0{,}95\,\mathrm V$. La courbe de réduction de l’eau sur le fer et la cinétique sur le zinc déposé manquent pour chiffrer le partage du courant, la durée réelle ou l’énergie effective.
- **Q17 à Q28.** La raideur multipliée par la longueur à vide a la dimension d’une force. L’effort de la Q18 tire la portion droite vers la gauche en traction. Le cycle de frottement est parcouru dans le sens horaire et fournit une énergie dissipée positive. La convention temporelle $e^{i\omega t}$ conduit à une partie imaginaire négative pour le nombre d’onde de la branche progressive amortie. Un retard commun et une atténuation accrue des harmoniques élevées expliquent la forme sinusoïdale à grande distance, pour une onde sans retour réfléchi.
- **Q29 à Q39.** Le problème avec masse terminale retrouve la pulsation usuelle lorsque la masse du ressort est petite devant la masse suspendue. Dans le problème vertical, le raccourcissement statique correspond à la moitié du poids du ressort divisé par sa raideur. Les conditions de base fixe et de sommet libre imposent un nombre impair de quarts de longueur d’onde entre les extrémités. La somme modale restitue le profil initial. Le changement instantané de condition au sommet explique le front de décompression.

## Contrôles de forme

Les deux versions ont chacune 40 sections `### Q<n>` et 40 sections `#### Solution`. Le guidé comporte des indications avant chaque solution et mesure environ 1,68 fois la longueur du brut en caractères. Les blocs mathématiques sont appariés et contiennent une seule relation chacun. Les textes sont en UTF-8. Le lot contient les deux corrigés et cette revue.
