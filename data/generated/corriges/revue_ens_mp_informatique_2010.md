# Revue — ENS MP — Informatique 2010

## Source et couverture

Le fichier local `sujet.txt` a été lu en entier. Il contient uniquement quatre mentions de pagination, avec des sauts de page. Les huit pages du PDF local `sujet.pdf` ont été lues directement, de la page de garde jusqu'à Q30. Les schémas de la page 3, absents de l'extraction texte, sont lisibles sur le scan. Ils ont été utilisés pour vérifier les arcs entre $A$ et $B$ et, en Q4, la boucle $t_5$ et l'arc $t_6$ au départ de $C$. Les résultats de Q2 à Q4 sont donc établis avec les données complètes. Les corrections sont originales et leur relecture porte sur les deux versions.

## Points relus

| Questions | Point vérifié |
|---|---|
| Q1, Q6 | Pour un singleton, la définition écrite par quantification sur les pas est vide. Le pseudo-code adopte la convention d'une configuration admissible, et la variante littérale est donnée. En Q6, le système est compris comme $\mathcal S_{\mathrm{mult}}$, celui étudié dans les questions voisines et le seul compatible avec l'entrée demandée. |
| Q2 à Q5 | Les sens des arcs et les mises à jour ont été confrontés au scan. La liste implicite de Q2 contient 12 quadruplets. Q3 réalise chaque produit partiel, y compris à multiplicande nul. En Q4, l'initialisation après $h$ tours en $C$ produit la borne $h(b+h)$. |
| Q7 et Q8 | La contraction des arcs auxiliaires conserve l'accessibilité aux anciens états. Pour l'encodage par vecteur unité, éliminer d'abord les boucles garantit que l'état de départ d'une transition est effectivement testé. |
| Q11 et Q26–29 | La boîte est dénombrée avec un seuil entier, comme dans les applications et la notation du sujet pour les intervalles d'entiers. Pour un seuil réel en Q11, la borne de comptage doit employer son plafond. Par exemple, avec un seuil de $1{,}1$ en dimension 2, les deux vecteurs unité sont nécessaires pour joindre $(0,0)$ à $(1,1)$ en deux pas, au-delà du carré du seuil. |
| Q15 et Q16 | Les bornes sont comptées en transitions. En Q15, l'unité nécessaire au majorant vient d'une projection absente avant la sortie, sauf si une couverture anticipée permet de s'arrêter. En Q16, le maximum sur les parties strictes s'applique aux ensembles non vides. L'ensemble vide se traite avec le chemin vide. |
| Q17 et Q18 | La propriété $(\star)$ n'est pas déduite de la finitude de $f(I)$. En dimension 1, avec les transitions $-1$, $+1$ et $+2$ et la cible 2, la valeur minimale maximale est de deux configurations, mais le chemin qui applique deux fois $+1$ n'a aucun sous-chemin couvrant d'un seul pas depuis 0. La preuve de Q17 choisit librement un suffixe minimal sur les coordonnées restées petites. Le budget de Q18 traduit la borne en configurations en une borne en transitions. |
| Q22 et Q26 | Le chemin vide est traité explicitement. Dans le cas eulérien fermé, on choisit un sommet incident au support. En Q26, le sommet initial appartient à ce support et les arcs parallèles gardent des étiquettes distinctes. |
| Q29 et Q30 | La première sortie de la boîte peut se produire après le début du segment qui prouve l'auto-couverture. Rejouer ce segment depuis sa fin donne un témoin utilisable depuis la sortie. L'algorithme final compare une configuration aux seuls ancêtres de sa branche. Il traite aussi les transitions toutes non négatives et le système sans transition. |

Les 30 questions figurent dans les deux versions avec leurs solutions, et toutes ont une indication préalable dans le guidé.

- erreurs_majeures: 0
- erreurs_mineures: 0
- questions_non_traitees_source: 0
