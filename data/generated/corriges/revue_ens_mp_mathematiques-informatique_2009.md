# ENS MP — Mathématiques-informatique 2009 · Revue

## Source et périmètre

L’extraction `sujet.txt` a été lue intégralement. Elle contient sept sauts de page et aucun énoncé exploitable. Les sept pages du `sujet.pdf` fourni dans le même dossier ont donc été lues sur le scan, de la couverture à la fin de l’épreuve. La figure 1 est lisible dans le PDF. Elle illustre les graphes $G_0$, $C_6$ et $W_5$ et ne fournit aucune donnée indispensable aux démonstrations. La revue porte directement sur le sujet et sur les 31 réponses de la rédaction originale. Le dossier local de l’épreuve ne fournit pas de rapport de jury.

## Rectifications de l’énoncé

| Questions | Gravité | Constat et traitement |
|---|---|---|
| Q1.2 | Terminologie | Les valeurs propres sont réelles **positives ou nulles**. Le vecteur constant fournit la valeur propre nulle pour tout graphe non vide. |
| Partie 3, puis partie 4 | Majeure | La page 5 indique une stabilité à hauteur $u_i\le d_i$. L’éboulement défini juste avant est déjà autorisé à hauteur $d_i$, ce que confirme l’algorithme de la page 7. Les preuves utilisent donc $0\le u_i<d_i$ hors du puits. Avec la borne faible, sur une arête avec un grain hors du puits, la suite vide et l’éboulement donnent deux configurations prétendument stables en Q3.2. |
| Q3.3(b) et récurrence | Majeure | Le puits ne s’éboule jamais. Un ajout non nul situé au puits, ou cantonné à certaines composantes du graphe privé du puits, ne peut alimenter les autres. La propagation exige un grain initial dans chaque composante hors du puits. La récurrence utilisée ensuite exige cette même condition pour le témoin. Le contre-exemple ci-dessous montre pourquoi elle est nécessaire. |
| Q3.6 et Q4.5 | Majeure | Les tests de retour caractérisent la récurrence parmi les configurations stables. Pour $n\ge 2$, $\delta$ est instable et vérifie le test avec $\varepsilon$ par Q3.5. Elle vérifie aussi le test avec $\beta$ car on peut ébouler chaque sommet hors du puits une fois, tous étant éboulables avant leur premier passage. Le puits est exclu de la conclusion sur le nombre d’éboulements de Q4.5. |
| Q3.8, Q4.8–Q4.10 | Majeure | L’addition au puits seul conserve toutes les décisions d’éboulement. Avant normalisation, la masse totale distingue des configurations qui ont même image dans le groupe critique et même arbre thermique. Le groupe est représenté à masse totale nulle. Le dénombrement des arbres vaut à toute masse totale fixée. |
| Q4.3 | Majeure | À la phase $i=\ell$, on a $S_{>i}=\varnothing$ alors qu’un sommet de $S_i$ peut être éboulable. Une arête et un grain hors du puits suffisent à contredire la borne imprimée. La preuve donne la borne de phase $\mu_{\ge i}(1+\lvert S_{>i}\rvert)$ et la borne globale $\ell np$. |
| Q4.7–Q4.10 | Majeure | La définition imprimée de cycle simple autorise littéralement l’aller-retour sur une arête. Dans un graphe simple non orienté, on entend ici par cycle simple un cycle de longueur au moins trois. Sinon tout sous-graphe avec une arête possède un cycle simple au sens imprimé. |
| Parties 3 et 4, $n=1$ | Cas limite | Le seul sommet est le puits. Tout mouvement est vide, de sorte que le témoin de retour est nécessairement nul. Le modèle corrigé autorise cet ajout nul dans ce seul cas. À masse fixée, il y a alors une configuration, et le graphe a un unique arbre couvrant sans arête. |

## Contre-exemple pour le témoin de récurrence

Prendre le chemin $1$–$4$–$3$–$2$, avec $4$ pour puits. La configuration nulle revient à elle-même après l’ajout $x_1-x_4$ et l’éboulement de $1$. Elle est donc récurrente au sens imprimé. Pourtant une configuration de la forme $u'+\delta$ avec $u'$ positive a initialement des grains aux sommets $2$ et $3$. Pour atteindre zéro aux deux sommets, il faudrait les ébouler tous les deux. Le dernier de ces éboulements laisserait au moins un grain à l’autre. Cela contredit Q3.3(c) au sens imprimé. Le même ajout $x_1-x_4$ contredit Q3.3(b) car aucun de ses multiples n’apporte de grain en $2$ ou en $3$.

À masse totale nulle, la configuration $x_3-x_4$ revient après l’ajout de $\beta$ en éboulant $1$, $3$ puis $2$. Elle est dans la même classe que la configuration nulle pour le sous-groupe des éboulements, puisque

$$x_3-x_4=\Delta_2+\Delta_3$$

Les deux configurations vérifient la définition imprimée, ce qui contredit l’unicité de Q3.7 et le dénombrement de Q4.10 pour ce chemin, même à masse fixée. La stabilisation du double de $x_3-x_4$ s’obtient en éboulant $3$ puis $2$ et redonne $x_3-x_4$. Avec $0$, cela fait deux idempotents distincts pour $\oplus$, ce qui exclut la structure de groupe annoncée en Q3.8 sous la définition imprimée. Pour la configuration nulle, l’ajout de $\beta$ n’éboule que $1$ et laisse un grain en $3$. Le test de Q4.5 échoue donc sous cette même définition.

## Points relus dans les démonstrations

- **Q1.4–Q2.7.** Le Laplacien à coordonnée neutralisée est défini positif. La preuve de finitude du quotient utilise ensuite des coefficients rationnels à dénominateur commun et la division euclidienne. L’indépendance de la racine repose sur un changement de base entier.
- **Q3.2 et Q3.7.** La terminaison vient d’un potentiel lexicographique borné le long des éboulements. L’unicité de la stabilisation vient de la comparaison des compteurs au premier dépassement possible. Le passage des éboulements formels aux éboulements licites se fait par une translation qui rend positives toutes les configurations intermédiaires.
- **Q4.3–Q4.6.** La borne de phase compte les vagues de la couche courante et les éboulements des couches plus éloignées. Le test thermique compte les éboulements hors du puits. Une implémentation avec une file et des listes d’adjacence traite aussi la mise à jour des voisins en temps $O(n+m)$.
- **Q4.7–Q4.10.** Chaque arête retenue relie un sommet à un parent brûlé à la vague précédente. La reconstruction utilise la distance dans l’arbre donné, puis le rang du parent parmi ses voisins de la couche précédente. Le contenu du puits est déterminé par la masse choisie.

## Vérification éditoriale

Les deux versions suivent le découpage et les 31 numéros du scan. Le guidé offre 40 indications, dont au moins une par question, et représente environ 1,55 fois la longueur du brut en nombre de mots. Les délimiteurs des blocs mathématiques et l’encodage UTF-8 ont été contrôlés.
