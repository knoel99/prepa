# X MP — Informatique (option) 2002 · Revue

## Source et périmètre

Les 320 lignes de `data/sources/annales/x_mp_informatique-option_2002/sujet.txt` ont été lues. L'extraction comporte des caractères de contrôle à la place de nombreux glyphes. Les six pages du PDF du même répertoire ont permis de vérifier le texte, la numérotation, les signatures et les formules. Le PDF est lisible et ne contient aucune figure nécessaire à la résolution. La revue porte sur les douze questions et leurs sous-questions dans les deux versions.

## Points relevés

| Repère | Nature et gravité | Traitement |
| --- | --- | --- |
| Q6–Q7 | Incohérence de définition, majeure pour l'initialisation | La somme vide signale à la fois le paiement de zéro et un prix impossible. Au sens littéral, $T(0)$ est infini. Q6 donne ce domaine et Q7 initialise sa liste finie avec le seul prix réalisable de taille zéro, en laissant les prix impossibles implicites dans le tableau. |
| Q7a | Risque d'erreur algorithmique, majeur | Prolonger les représentants optimaux du tableau peut manquer des paiements. Le portefeuille $(9,7,4,3,3,1)$ et le prix $18$ fournissent un contre-exemple indépendant du choix des représentants. La programmation dynamique fixe d'abord les occurrences disponibles, puis extrait chaque niveau de paiements optimaux. |
| Q7a–b | Convention d'implantation, importante pour la terminaison | Le tableau donné n'est garanti que jusqu'au prix demandé. Les listes de niveaux comprennent tous les prix réalisables, y compris au-delà de cette borne. En bornant aussi les listes, on pourrait rencontrer un niveau vide avant la fin. Pour le même portefeuille jusqu'au prix $18$, le niveau quatre est vide alors que le niveau cinq contient $18$. |
| Introduction de III | Renvoi interne incomplet, mineur | Le PDF imprime « cf. question ?? ». Le contexte identifie la Q2, qui traite du glouton à stock illimité. |
| Q12b–c | Vérification de la décision et de l'application | Comparer strictement le nombre d'espèces suffit, car le glouton est déjà maximal pour l'ordre lexicographique. Un recalcul des 36 candidats du système européen confirme les montants et les écarts des deux versions. |

## Contrôles

- Numérotation continue de Q1 à Q12 et un bloc de solution par question. Les titres de parties et le rattachement de Q8 à la partie III ont été contrôlés dans le PDF.
- Les dix blocs Caml sont identiques dans les deux versions. Leur syntaxe et leurs invariants ont été relus. Une vérification indépendante de la récurrence de Q7 a comparé les minima à l'énumération des extraits sur 1 716 petits portefeuilles. La compilation OCaml n'a pas été effectuée, faute de compilateur local.
- Le guidé comporte 24 indications, avec au moins une indication avant chaque solution. Il mesure 1,80 fois le brut en nombre d'éléments séparés par des espaces. Les délimiteurs mathématiques et l'absence de caractères de contrôle hors sauts de ligne ont également été vérifiés.
