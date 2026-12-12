# ENS MP — Mathématiques-informatique 2010 · Revue

## Source et périmètre

Le fichier texte a été lu en entier. Il contient uniquement deux occurrences de « TOURNEZ LA PAGE S.V.P. » et les sauts de page. L'énoncé a donc été lu sur les cinq premières pages du PDF local. Les trois dernières pages sont blanches. Le scan permet de lire toutes les données utiles, notamment le détail de l'algorithme $\operatorname{Transf}$ et la matrice de Q2.8. Aucune question ne dépend d'une figure illisible. [Extraction texte](../../../../sources/annales/ens_mp_mathematiques-informatique_2010/sujet.txt) · [Énoncé PDF](../../../../sources/annales/ens_mp_mathematiques-informatique_2010/sujet.pdf)

La comparaison à l'énoncé couvre les 26 questions, y compris les deux sous-questions de Q1.1 et les quatre de Q3.3. Elle porte sur les solutions originales du brut et du guidé. Les algorithmes sont décrits en français selon la consigne du préambule.

## Formulations de l’énoncé et traitement

| Question | Nature | Constat et traitement |
|---|---|---|
| Q1.2–Q1.3 | Cas limite | Le préambule définit le PGCD comme un entier au moins égal à $1$. Pour un lot de coefficients tous nuls, il n'existe pas de plus grand diviseur commun positif. Le corrigé élimine deux termes nuls lors de la réduction et traite directement l'équation dont tous les coefficients sont nuls. |
| Q2.4 | Hypothèse manquante | La condition de génération telle qu'imprimée permet de choisir des générateurs en dehors de $S(A)$. Ainsi, les deux vecteurs unités engendrent toute solution de $x_1-x_2=0$ et leur ensemble ne contient pas $(1,1)$. Les corrigés donnent ce contre-exemple et prouvent l'assertion sous la condition $B\subseteq S(A)$. |
| Q2.5–Q2.6 | Indices du minimum | Le minimum de $A_{1,p}A_{1,q}$ doit être pris sur les indices hors de $I$. La lecture globale peut rendre l'étape impossible. Le cas de la ligne $(2,1,-1)$ avec $I=\{1\}$ est atteint en supprimant la première ligne de la matrice $\begin{pmatrix}1&0&0\\2&1&-1\end{pmatrix}$ à partir de $I=\varnothing$. La bifurcation suppose deux coefficients libres de signes stricts opposés. En leur absence, les termes libres non nuls de la ligne sont de même signe et la suppression se justifie. |
| Q3.4 | Convention | « Positif » est entendu au sens large conformément au préambule. Le représentant admissible de poids $0$ est pris pour la classe nulle. Exclure cette solution changerait le résultat. Avec les générateurs $3$ et $2$, le plus petit représentant pair strictement positif sans $2$ serait $6$, alors que $g(3,2)+2=3$. |
| Q4.5–Q4.6 | Domaine du nombre de Frobenius | La définition de $g_n$ suppose un PGCD égal à $1$ et la borne finale requiert $n\ge 2$. Le cas où l'un des générateurs vaut $1$ est traité avec $g_n=-1$. Pour $n=1$ et $a_1=1$, la fonction de Q4.5 vaut constamment $1$, ce qui réfute l'inégalité stricte hors du cadre retenu. |

## Vérifications mathématiques

- La partie 1 distingue l'invariant des diviseurs communs de la mise à jour des coefficients de Bézout. L'exemple est vérifié par substitution.
- Dans la partie 2, le rang de terminaison décroît à chaque remplacement sur chacune des branches. Le changement de paramètres couvre toutes les solutions de la contrainte initiale, y compris lorsque les deux coordonnées comparées sont égales. Les quatre vecteurs de Q2.8 satisfont les deux lignes et la preuve de minimalité traite toutes les solutions.
- Dans la partie 3, la comparaison des coûts pour les points entiers utilise le minimum de leur classe. La minoration du rayon réel reprend une classe maximisante et fait tendre chaque partie fractionnaire vers $1$.
- Dans la partie 4, l'encadrement repose sur les deux inclusions de pavés et l'inégalité stricte de Q4.5 est établie pour tout $y>0$. Quand tous les générateurs sont au moins égaux à $2$, la preuve utilise un seuil entier et compte la solution de poids zéro séparément. Le cas d'un générateur égal à $1$ utilise l'inégalité arithmético-géométrique. L'évaluation au minimum de la fonction donne une inégalité stricte, qui implique celle de l'énoncé.

Les conventions signalées ci-dessus sont explicitées dans les solutions. Les démonstrations et les résultats des deux versions ont été recoupés sur l'ensemble de l'épreuve.
