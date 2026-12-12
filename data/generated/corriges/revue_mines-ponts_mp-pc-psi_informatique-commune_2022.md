# Revue du corrigé — Mines-Ponts MP-PC-PSI, Informatique commune 2022

**Périmètre.** Les 24 questions sont traitées dans les deux versions, à partir du texte fourni. Aucun rapport de jury ni aucune copie antérieure distincte ne sont fournis. Les solutions ne sont pas présentées comme officielles.

## Limites de la source

- Les figures 1 à 7 ne sont pas lisibles comme images dans l’extraction. La figure 1 n’appelle pas de lecture chiffrée. Les descriptions des figures 2 à 4 suffisent à reconstruire l’état uniforme, le damier à inversion globale près et les quatre voisins périodiques.
- En Q21, la conclusion qualitative se déduit de la loi d’acceptation et de la définition des phases. Aucune proportion de spins ni aucune température propre à un panneau de la figure 5 n’a été supposée.
- Les figures 6 et 7 illustrent les domaines et leur étiquetage ; leur nombre exact sur ces images n’est pas demandé. **Aucune question n’est bloquée par l’absence des figures.**
- Les tables SQL ne sont que des extraits. Les requêtes sont déterminées par le schéma, mais pas la liste effective des offres optimales ni les moyennes numériques de la base complète.

## Points d’interprétation et contrôles

- **Q3–Q4 :** la continuité et l’unicité ne garantissent pas un changement de signe. Le code traite les zéros aux bornes et signale un encadrement inadéquat. La complexité et la garantie d’erreur se rapportent au même critère de largeur, avec une précision arithmétique suffisante pour la tolérance demandée.
- **Q5 :** la mention de l’équation (1) est interprétée en variables réduites, donc via l’équation (2). La borne $0{,}001$ peut exclure la racine positive juste sous la transition. Elle est essayée en premier, puis abaissée seulement si nécessaire. La valeur en $t=0$ est explicitement un prolongement.
- **Q15–Q20 :** le paramètre `T` du test représente déjà l’énergie thermique. La complexité annoncée en Q19 utilise la seconde méthode de Q16 ; celle de Q20 distingue la sommation directe de l’optimisation possible pour des couplages tous identiques.
- **Q22–Q24 :** le voisinage reste périodique. Le parcours itératif marque au dépilement et ignore les entrées déjà traitées ; la pile est vide entre deux domaines.

## Compteurs

erreurs_majeures: 0  
erreurs_mineures: 0  
questions_non_traitees_source: 0
