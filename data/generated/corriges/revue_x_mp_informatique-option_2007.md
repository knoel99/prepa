# X MP — Informatique (option) 2007 · Revue du corrigé

## Périmètre

Rédaction originale à partir de l'extraction intégrale des huit pages du sujet. La relecture couvre les 16 questions, les programmes en Caml et leurs bornes en opérations dans $\mathbb F_p$. Le dossier local de l'épreuve contient le sujet en PDF et en texte. La revue s'appuie sur le texte et ne cite aucun rapport de jury.

[Extraction du sujet](../../../../sources/annales/x_mp_informatique-option_2007/sujet.txt)

## Points vérifiés

| Questions | Risque pour la correction | Vérification |
|---|---|---|
| Q1–Q3 | Intermédiaires trop grands ou résultat négatif | Réduction de l'entier saisi avant Horner. La borne $p<2^{15}$ et les représentants canoniques garantissent des intermédiaires strictement inférieurs à $2^{30}$. |
| Q4–Q7 | Décalage des coefficients ou borne trop large | Cas des longueurs différentes et de la liste vide traités. Le produit ordinaire ne fait des additions que sur le recouvrement des listes. |
| Q8–Q9 | Division sur une liste qui commence par le terme constant | Parcours sur les listes renversées. Inversion unique du coefficient dominant si un tour est nécessaire. Annulation et retrait de la tête au cours de chaque tour. |
| Q10–Q11 | Appel récursif mal dimensionné quand la longueur est impaire | Les deux produits de bord et le produit du milieu respectent la taille commune de leurs opérandes. La borne de Karatsuba est étendue aux tailles quelconques. |
| Q12–Q13 | Erreur de taille du deuxième dividende ou appel récursif superflu | La preuve vérifie $\deg S\le 2(d-e)$ pour les deux parités. Le calcul par paires utilise exactement deux appels récursifs. La mise à longueur des listes laisse les polynômes inchangés. |
| Q14–Q16 | Perte de l'ordre des feuilles ou réduction rapide inadmissible chez le petit fils | Les coupures préservent l'ordre des points et équilibrent les degrés des fils. Pour un fils de degré $s$, le reste du père a degré au plus $2s$. Le parcours final préfixe les résultats gauches aux résultats droits. |

## Limites de l'extraction

- **Figure 1, Q12.** L'extraction aplatit les accolades du découpage et disperse les signes de partie entière. La coupure à $2e$ pour $U$, celle à $e$ pour $V$, et les longueurs des morceaux se déduisent des indices et du texte qui accompagne la figure.
- **Figures 2 et 3, Q14 à Q16.** La disposition des connecteurs est perdue, mais les niveaux, les produits de facteurs et les étiquettes de restes figurent dans le texte. La description guidée reprend le découpage de l'exemple à six points. La méthode et le codage se déduisent de la définition des arbres.
- **Préambule.** L'exposant dans la borne $2^{15}$ est aplati dans le texte. La justification donnée par le sujet et la borne sur les produits sont cohérentes avec cette lecture.

## Contrôles de livraison

Les deux versions suivent l'ordre des questions Q1 à Q16. Le guidé place ses indications avant chaque solution et reprend tous les programmes du brut. Les fragments Caml ont fait l'objet d'une relecture sur texte. Les algorithmes sont justifiés par leurs invariants, leurs identités polynomiales et les bornes sur les degrés.
