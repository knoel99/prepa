# ENS Paris-Saclay Économie-gestion option 1 — Analyse économique générale 2020 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · GPT-6.2 Sol max · vitesse standard

## Revue du corrigé

Relecture interne de la rédaction originale à partir de l’intégralité de **sujet.txt**, confronté à l’extraction du PDF local. Les deux versions couvrent les 34 sous-questions dans l’ordre exact de l’énoncé. Les repères 1.1.10 et 2.2.7 introduisent leurs sous-questions respectives.

## Points d’interprétation de l’énoncé

| Question | Point vérifié | Traitement dans les deux corrigés |
|---|---|---|
| Q1.2.1 à Q1.2.6 | Le PDF donne la CES non normalisée avec la seule restriction $\rho\ne1$. Appliquer la tangence sur tout cet ensemble serait une erreur majeure. | Les deux versions signalent que la formule est indéfinie à $\rho=0$, justifient l’optimum intérieur pour $\rho<1$ et $\rho\ne0$, et traitent les solutions de coin pour $\rho>1$, y compris l’égalité des prix. |
| Q2.1.1 à Q2.1.4 | Le calcul de référence suppose un dé équilibré. L’objectif d’achat de whisky de la Q2.1.4 donne un autre seuil que l’espérance de richesse. | Le plafond de 20 cigarettes est obtenu par la condition d’achat dans l’état favorable. Il devient le prix de réserve si la probabilité d’obtenir le whisky est le seul critère. L’espérance de richesse donne un prix de réserve de 10 cigarettes. |
| Q2.2.7.1 | La formule extraite affiche un coefficient dégradé. Le PDF imprime $k=-0{,}01$ et le confirme dans la fonction d’évaluation. | Le prix de réserve de l’acheteur est calculé avec une pénalité de variance de 5 cigarettes. |
| Q2.2.7.3 | La formulation sur le « 6 » laisse deux lectures. Si « ne sorte » se lit comme une négation, réduire la probabilité de ne pas obtenir 6 accroît le coût de la vente. L’information donnée à l’acheteur change aussi la conclusion. | Les deux lectures du sens de variation sont explicitées. Avec un acheteur qui croit le dé équilibré, le seuil d’accord est $(8-\sqrt{59})/6$, soit environ 5,31 %. Avec une probabilité commune, l’écart entre les prix de réserve est strictement positif pour toute loterie qui reste risquée. |
| Q2.3.1 et Q2.3.2 | L’exposant de la fonction d’utilité est altéré dans le texte extrait. Le PDF confirme $u(w)=-e^{-\delta w}$, avec $\delta>0$ et une richesse initiale de 60 cigarettes de chaque côté. | Les expressions générales en fonction de la probabilité sont spécialisées au dé équilibré de la loterie initiale. La division par l’utilité certaine négative inverse l’inégalité d’acceptation. |

## Contrôles de fond

- Les paniers entiers abordables ont été énumérés pour chaque budget. Les maxima sont uniques. Le score vaut 1 372 pour 7 bouteilles et 2 boîtes à 1 000 cigarettes, puis 2 048 pour 8 bouteilles et 2 boîtes à 1 050. Les reliquats correspondants sont de 40 et 10 cigarettes.
- Les demandes de la CES intérieure ont été vérifiées par réinjection dans l’utilité cible, le budget et la condition de tangence. La fonction de dépense et l’utilité indirecte se retrouvent l’une à partir de l’autre. Le cas de coin est établi par une borne sur le coût minimal que le panier de coin atteint.
- Les moments de la loterie ont été recalculés. Le gain moyen vaut 10 cigarettes et la variance vaut 500 cigarettes au carré. Les trois prix de réserve du vendeur sous le critère espérance-variance valent 35, 15 et 5 cigarettes. Les prix exponentiels ont été réinjectés dans les égalités d’indifférence. Le prix du vendeur est supérieur à 10 et celui de l’acheteur lui est inférieur.

## Source et contrôles de forme

Les réponses reposent sur les données textuelles et les formules du sujet. La lecture du PDF a permis de lever les difficultés de transcription des symboles. Le guide comporte 44 indications placées avant les solutions et dépasse deux fois la longueur du brut en caractères. Les deux textes ont été contrôlés pour les sections requises, l’encodage UTF-8, les délimiteurs appariés et les caractères de contrôle parasites. Les formules ont été rendues avec KaTeX et les blocs respectent une relation par ligne.
