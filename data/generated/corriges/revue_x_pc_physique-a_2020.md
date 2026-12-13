# X PC — Physique A 2020 · Revue du corrigé

## Périmètre

Rédaction originale à partir de l’intégralité de `data/sources/annales/x_pc_physique-a_2020/sujet.txt`, article, appendice, légendes et analyse compris. Les schémas et les graphiques ont été contrôlés sur les pages 6 et 8 du fichier `sujet.pdf` du même dossier. Les pages 9 et 10 permettent de rétablir les symboles altérés dans les questions. Les exemples publiés servent uniquement de référence de forme.

Les deux corrigés traitent les 32 questions dans l’ordre. Aucune copie antérieure ni aucun rapport de jury n’a servi de source. Les points ci-dessous concernent la lecture de l’énoncé et la vérification des solutions.

## Limites de l’extraction et décisions de lecture

| Questions | Difficulté et incidence | Traitement retenu |
|---|---|---|
| Q9, Q15 et Q19 | Les tracés des figures 1 et 2 manquent dans le texte. Une erreur de raideur changerait les deux pulsations propres. | La figure 1 du PDF confirme le forçage sur la masse 1 et les raideurs latérales diminuées de $K$. Les profils 2a, 2b et 2c sont reconstruits à partir des équations. Les hauteurs en unités arbitraires ne fournissent aucune calibration. |
| Q11, Q16 et Q18 | Les signes de comparaison sont endommagés dans l’extraction. Leur sens change les régimes à étudier. | Le PDF confirme $\Omega\ll\omega_1$ en Q11, $\Omega_r\ne0$ en Q16 et $\lvert\delta\omega\rvert\ll\Omega_r$ en Q18. |
| Q21, Q25 et Q28 | Le texte de la page 8 superpose des fragments anglais, des légendes et des graduations incompatibles. | Dans le PDF, les deux axes horizontaux de la figure 3 portent le désaccord en unités de $10^6\,\mathrm{rad\,s^{-1}}$. Les lectures utilisent cette graduation, sans conversion supplémentaire par $2\pi$. |
| Q30 | Le texte extrait contient plusieurs valeurs de temps et de vitesse provenant de la publication d’origine. | On lit la séparation des maxima des ajustements sur la figure 4, en microsecondes. La légende française de la figure 3 donne la longueur de $229\,\mu\mathrm m$. |

## Contrôles physiques

- **Q1 à Q7.** La fréquence augmente lors du rapprochement. Le bilan de quantité de mouvement compte les absorptions dirigées et le recul moyen nul des émissions spontanées. Les vitesses de sortie du four et de fin de freinage donnent environ $2\times10^4$ photons par atome. Le palier final de $500\,\mathrm{nK}$ conduit à une vitesse thermique de l’ordre de $2\times10^{-2}\,\mathrm{m\,s^{-1}}$.
- **Q8 à Q14.** L’écart relatif des transitions est d’environ $4\times10^{-6}$ à l’échelle optique. Leur assimilation reste une hypothèse de l’analogie. La convention temporelle $e^{-i\omega t}$ rend positive la contribution de la partie imaginaire à la puissance fournie. Le remplacement de $\omega$ par $\omega_1$ intervient seulement après la moyenne.
- **Q15 à Q19.** Sans couplage, la largeur de la lorentzienne vaut $\gamma_1$. Avec couplage, la masse amortie reste immobile au centre. La suppression du terme quadratique au dénominateur de Q17 ne suffit pas pour y supprimer aussi le terme d’amortissement. Les deux approximations sont distinguées en Q18.
- **Q19 et Q25.** La largeur choisie est la distance entre les deux points intérieurs à mi-hauteur du profil d’absorption. La distance des sommets vaut $\Omega_r$. La substitution dans les deux équations réduites a été vérifiée au centre, aux sommets et aux points intérieurs à mi-hauteur pour quatre rapports de couplage à l’amortissement, de $0{,}01$ à $10$.
- **Q22, Q25 et Q31.** Les lignes 126 à 131 imposent une raideur $K$ proportionnelle à l’intensité de couplage. Comme la séparation des résonances varie au premier ordre comme $K/(m\omega_1)$, elle est linéaire en intensité. La loi quadratique pour la largeur suppose un couplage faible devant l’amortissement. Celle pour la vitesse de groupe suppose un fort ralentissement et une densité fixée.

## Précision des lectures graphiques

**Q25.** Pour le rapport $0{,}2$ donné dans le sujet, la largeur complète du creux calculée dans le système réduit vaut environ $2{,}43\times10^6\,\mathrm{rad\,s^{-1}}$ avant arrondi. Son approximation de faible couplage donne $2{,}52\times10^6\,\mathrm{rad\,s^{-1}}$. Le corrigé arrondit la première valeur à un chiffre significatif. La figure 3a donne un pic vers $-0{,}6$ et des abscisses à mi-hauteur voisines de $-1{,}3$ et $+0{,}1$ dans les unités de l’axe. La largeur graphique est donc voisine de $1{,}4\times10^6\,\mathrm{rad\,s^{-1}}$. La transmission dépend exponentiellement du coefficient d’absorption. La comparaison porte sur l’ordre de grandeur.

**Q28.** Sur la figure 3b, les extremums qui bornent la remontée centrale se lisent vers $-4{,}4$ et $+3{,}6$. Les tangentes y sont horizontales. La portion de forte pente positive presque constante est estimée entre $-3{,}5$ et $+2{,}5$ dans les mêmes unités. Ces dernières bornes sont indicatives. L’énoncé ne définit aucun seuil de pente et le tracé ne permet pas d’attribuer une pulsation exacte au ralentissement maximal. La fenêtre de bonne transmission de Q25 est plus étroite.

**Q29 à Q32.** Le calcul analytique se place au centre idéal de la résonance, sans le décalage Stark signalé dans la légende. La séparation des maxima sur la figure 4 est voisine de $7\,\mu\mathrm s$. Le temps de vol dans le vide est inférieur à une picoseconde. La vitesse de groupe obtenue, environ $3\times10^1\,\mathrm{m\,s^{-1}}$, correspond à un facteur de ralentissement de l’ordre de $10^7$, cohérent avec l’article.

## Vérification éditoriale

Chaque version comporte quatre parties, une présentation, un bilan et 32 rubriques de solution. Le guidé contient 52 indications réparties sur toutes les questions. Sa longueur dépasse le double de celle du brut. Les en-têtes, la numérotation, la position des indications, les délimiteurs et l’absence de caractères de contrôle parasites ont été vérifiés. Le moteur de rendu du dépôt a traité les 511 formules des deux versions sans erreur KaTeX et a créé les 84 volets attendus dans le guidé.
