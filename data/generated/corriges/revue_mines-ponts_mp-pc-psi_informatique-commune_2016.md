# Revue du corrigé — Mines-Ponts MP-PC-PSI, Informatique commune 2016

Le corrigé a été établi à partir du texte d’énoncé fourni, sans copie antérieure ni rapport de jury. Les 25 questions sont traitées dans chacune des deux versions.

## Limites de la source

| Source | Questions | Conséquence |
|---|---|---|
| Tables `palu` et `demographie` données par extraits | Q5–Q8 | Le couple `(iso, annee)` est proposé pour une table à un relevé par pays et par année. Les requêtes portent sur les tables entières ; aucun classement exhaustif des pays n’est inféré des exemples. |
| Figure 1 : tracés non lisibles dans l’extraction | Q12 | Les valeurs de `tmax` et de `N`, le programme et la légende suffisent pour comparer les pas, la précision et le coût. Aucune ordonnée n’est présentée comme lue sur le graphique. |
| Figure 2 : forme de la densité non exploitable numériquement | Q14 | La forme précise n’est pas requise : le sujet suppose `h` disponible et fournit la formule des rectangles à gauche. |
| Figure 3 : courbe non lisible, listes numériques non fournies | Q23 | On peut écrire et justifier la dichotomie, mais pas annoncer un seuil numérique. La question ne demande pas de lecture chiffrée. |

**Aucune question n’est rendue non traitable par l’absence d’une figure.**

## Points de vigilance

- **Q13–Q14 :** l’historique à temps négatif est constant. Les indices négatifs de Python ne doivent pas servir à le représenter ; les tableaux déjà enregistrés ne doivent pas non plus être modifiés en place.
- **Q18–Q20 :** le code de coin fourni présuppose au moins deux lignes, alors que le domaine annoncé comprend `n = 1`. La garde nécessaire figure en Q19. Pour les tirages, le test strict `< p` évite que `p = 0` soit assimilé à un succès si `random()` renvoie exactement zéro, possibilité laissée par le `<=` de l’auxiliaire imprimé.
- **Q23 :** « plus de la moitié » est interprété strictement. L’encadrement est celui permis par des échantillons croissants, sans hypothèse d’interpolation.
- **Q24–Q25 :** la vaccination n’est réalisable que dans la limite du nombre initial de cases saines. L’appel demandé respecte cette limite ; les effectifs sont déterminés, mais pas la disposition des cases.

## Compteurs

```text
erreurs_majeures: 0
erreurs_mineures: 0
questions_non_traitees_source: 0
```
