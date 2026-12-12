# Revue — Mines-Ponts MP-PC-PSI — Informatique commune 2017

Les deux corrigés reprennent les 28 questions dans l'ordre. **26 réponses sont déterminées par le texte ; 2 questions disposent d'une méthode mais pas d'une conclusion particulière vérifiable.** Aucun rapport de jury ni aucune copie antérieure n'ont été fournis.

| Questions | Vérification et limite de la source |
|---|---|
| Q2 et Q8 | La légende de 1(a) précise la longueur et les quatre indices occupés. Les dessins manquants n'empêchent ni l'initialisation de `A` ni le calcul des deux pas. |
| Q9 à Q13 | Les exemples graphiques ne sont pas lisibles, mais les règles des mouvements partiels, l'ordre des deux phases et les listes `D`, `E` sont explicites. |
| Q15 | La figure 4 ne livre pas les occupations de 4(a) et 4(b). Le calcul du premier rang d'atteinte est donné, sans lui attribuer de valeur numérique. |
| Q16 | Même lacune pour 4(a) et 4(c). Le test par stabilisation et un invariant aval sont donnés. Rien ne permet d'identifier les dessins à `debut` et `fin` de l'annexe. |

**Points de convention contrôlés.** En Q12, la longueur limite 1 est traitée en appliquant la priorité aux entrées visant l'unique case. En Q21, la dichotomie de l'énoncé n'est valide que sur une liste non vide, ce qui est garanti pour `espace`. En Q25, le nouveau contrat de retour distingue la distance nulle de l'inaccessibilité. Les noms de colonnes SQL suivent l'orthographe avec soulignements attestée en Q28.

Les deux conclusions manquantes faute de figure sont comptées comme limites de source, non comme erreurs du corrigé.

- erreurs_majeures: 0
- erreurs_mineures: 0
- questions_non_traitees_source: 2
