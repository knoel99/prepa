# Revue du corrigé — Centrale-Supélec PC, Physique 1, 2024

**Périmètre.** Les deux versions traitent Q1 à Q52 à partir des dix pages de texte fournies. Aucun document réponse, rapport de jury ni corrigé officiel n'a servi de source. Les valeurs présentées comme tabulaires ne sont pas des lectures attribuées aux figures.

## Résultats non identifiables sur le support

| Questions | Élément manquant | Résultat néanmoins établi |
|---|---|---|
| Q3–Q4 | Profil de température de la figure 1 : graduations visibles, tracé absent. | Seuil relatif à la température de surface et conversion de la profondeur en pression absolue. Ni une profondeur de prise ni la pression numérique correspondante ne sont affirmées. |
| Q44 | Profils des deux paquets de la figure 5. | Tests d'étalement et de mouvement des crêtes, rapport phase/groupe et sens du tri des longueurs d'onde. Impossible de diagnostiquer séparément (a) et (b). |

## Thermodynamique : origine et précision des nombres

- **Q6–Q13.** Les DR1 à DR5 ne sont pas disponibles. Les positions sur les diagrammes sont définies par leurs intersections ; le tableau d'états est reconstitué et non transcrit. Les repères numériques sont des estimations de propriétés du **R717 réel**, avec des origines d'enthalpie et d'entropie adaptées aux données de la pompe. Pour les reproduire indépendamment, on peut par exemple interroger la table de propriétés de l'ammoniac de CoolProp. Ci-dessous, les valeurs internes sont en unités SI ; les appels utilisent les enthalpies et entropies **avant** tout changement d'origine :

```python
from CoolProp.CoolProp import PropsSI

F = "Ammonia"
B, H = 6e5, 9e5

def sat(prop, p, titre):
    return PropsSI(prop, "P", p, "Q", titre, F)

h4, s4 = sat("Hmass", B, 0), sat("Smass", B, 0)
h1 = PropsSI("Hmass", "P", H, "Smass", s4, F)
h2, s2 = sat("Hmass", H, 1), sat("Smass", H, 1)
T2p = PropsSI("T", "P", B, "Hmass", h2, F)
s2p = PropsSI("Smass", "P", B, "Hmass", h2, F)
h3 = PropsSI("Hmass", "P", B, "Smass", s2, F)
# Pour exprimer les états sur les origines utilisées dans le corrigé :
decalage_h = 240000.0 - h1
decalage_s = 1150.0 - s4
```

- **Q14.** Il faut distinguer le quotient utilisant la température $T_1=12\,^\circ\mathrm C$ du tableau 2 et la capacité thermique obtenue avec des états liquides tous issus d'une même table. Le liquide saturé à 6 bar est proche de $9{,}3\,^\circ\mathrm C$ et une compression isentropique de 3 bar le réchauffe très peu. Un changement de zéro de $h$ ou de $s$ ne corrige pas cet écart de température. Le corrigé conserve la donnée imposée et signale pourquoi la capacité apparente est particulièrement sensible à cet écart.
- **Q17–Q26.** Les calculs utilisent des différences d'enthalpie arrondies. Les débits sont repérés physiquement avant d'y affecter les indices : branche principale et boucle virtuelle à $0{,}40\ \mathrm{kg\,s^{-1}}$, injection à $0{,}050\ \mathrm{kg\,s^{-1}}$. Ces affectations ne sont pas vérifiables sur les flèches de la figure 3 dans l'extraction. L'invariant est $D_C=D_E+D_I$. Si l'indice 1 repérait au contraire le débit **total** réel et l'indice 3 la branche allant à E, on aurait $D_C=0{,}40$ et $D_E=0{,}35\ \mathrm{kg\,s^{-1}}$ ; il faudrait alors utiliser ces deux débits dans les formules correspondantes (environ $+0{,}43\ \mathrm{MW}$ dans E, $72\ \mathrm{kg\,s^{-1}}$ d'eau et $-0{,}48\ \mathrm{MW}$ dans C). Le rendement virtuel, massique, ne dépend pas de cette affectation.
- **Q25.** La position du piquage est donnée par rapport à WV1, pas explicitement par rapport à P1. Les deux résultats correspondant aux deux emplacements possibles sont distingués. Le signe du travail de pompe n'est pas ambigu.

## Tracés et programme

**Q12, Q46, Q52 :** les tracés sur DR sont remplacés par des constructions orientées, une translation exacte ou une équation de front. **Q51 :** la fonction de pente et la récurrence sont données en Python exécutable ; les noms de variables et la disposition littérale des lignes 13 et 22 du DR7 ne sont pas récupérables. **Q52 :** le commentaire photographique se limite à l'effet de réfraction décrit par le sujet, sans lecture de détail du cliché.

## Compteurs

Les limites documentaires ne sont pas comptabilisées comme des erreurs de rédaction. Le compteur de questions non traitées sur source dénombre les **résultats finaux non identifiables** (Q3, Q4, Q44), et non les tracés remplacés par leur construction ou les lectures thermodynamiques remplacées par une estimation identifiée.

- erreurs_majeures : 0
- erreurs_mineures : 0
- questions_non_traitees_source : 3
