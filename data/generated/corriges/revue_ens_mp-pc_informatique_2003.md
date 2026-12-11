# ENS MP-PC — Informatique 2003 · Revue

## Source et couverture

Le fichier `sujet.txt` a été lu en entier. Ses six octets sont des sauts de page. La rédaction s’appuie sur la lecture intégrale des six pages du fac-similé `sujet.pdf` présent dans le même répertoire. Le scan a permis de lire les formules et le pseudo-code en agrandissant les passages denses. L’arborescence demandée en partie 3, Q1, est une réponse à construire. Elle est donnée en texte avec les bornes des arêtes et l’origine des feuilles.

Les deux versions couvrent les 26 questions, dans l’ordre imprimé, avec 5, 5, 11 et 5 questions dans les quatre parties. La partie 2, Q3, traite séparément les trois sous-questions. La revue porte sur une rédaction originale et sur les écarts entre les formulations de l’énoncé et les solutions.

## Écarts relevés dans l’énoncé

| Repère | Nature et incidence | Traitement dans les corrigés |
| --- | --- | --- |
| Partie 1, Q2–Q4 | Coquilles de borne. Avec des bornes inclusives, le facteur testé en recherche de motif a une lettre de trop et la définition littérale de la sous-chaîne commune impose une longueur impossible. | Un mot de longueur $\ell$ commençant en $i$ s’achève en $i+\ell-1$. Le dernier départ du motif est $n-m+1$. Q2 donne aussi les langages résultant de la lecture littérale. |
| Partie 1, Q5 et partie 4, Q3–Q4 | Convention implicite sur la longueur et ambiguïté sur la sortie. Le troisième paramètre de la partie 1 est un décalage et la formule de la partie 4 l’emploie comme une longueur. | Les répétitions sont les facteurs non vides de longueur égale au décalage augmenté de 1. Les parties 1 et 4 distinguent les mots des triplets témoins. La borne linéaire de la partie 4 porte sur les mots distincts, émis sous forme de références. |
| Partie 2, Q2 | L’indice du premier désaccord peut manquer si le suffixe est intégralement reconnu. | On prend l’indice d’arrêt correspondant à la fin du suffixe, sans accès hors limites. |
| Partie 2, Q3c | La définition imprimée de $j$ mélange les variables, commence trop tôt et compare au mauvais indice relatif. La valeur de fin imprimée empêche également de compter une réussite sur la dernière lettre. | Reprendre les comparaisons à $d_{k-1}+1$, comparer la position $r$ à la position $r-k+1$ du préfixe et employer $n+1$ en cas d’épuisement. Conserver l’ancien début en cas d’égalité du bord droit. |
| Partie 3, Q1–Q3 | L’énoncé parle d’un « nœud interne » retourné par `trouve`, alors que le cas 1 exige qu’il puisse s’agir d’une feuille. Avec deux relations de préfixe non strictes, le dernier nœud peut aussi être ambigu à un branchement. | Le dernier nœud est celui qui porte la dernière lettre lue, fin de son arête incluse. Le chemin vide finit à la racine. Le mot imprimé `mississipi`, de dix lettres, est conservé. |
| Partie 3, Q7 | La borne imprimée porte sur le nombre d’itérations, déjà quadratique dans le pseudo-code initial. | Avec les deux règles d’arrêt, le nombre de stades visités est linéaire et le temps reste au plus quadratique avec la recherche initiale. |
| Partie 3, Q8–Q10 et partie 4, Q3 | La page 4 exclut l’arête du nœud dans l’« étiquette depuis la racine ». La définition des liens suffixes requiert le mot jusqu’au point de branchement lui-même. | Le mot du sommet inclut son arête entrante. Les liens suffixes portent sur les sommets explicites munis de ce mot. En partie 4, Q3, on retrouve le libellé au sens de la page 4 en considérant les deux fils du branchement. |
| Partie 3, Q10 | L’objectif annoncé de temps constant pour `trouve` demande une précision sur le modèle de coût. | Le test d’extension depuis la position active est constant. La descente par sauts d’arêtes a un coût variable par appel et la preuve de profondeur borne le total sur la construction. |

## Vérifications

La table numérique de la partie 2 a été recalculée à partir du mot du sujet. Le calcul linéaire des préfixes, les bornes mémorisées, le balayage des répétitions et leur caractérisation par les contextes ont été confrontés aux définitions directes sur 2 047 mots binaires de longueurs 0 à 10. Une vérification indépendante de la construction de la partie 3 a comparé l’arbre obtenu par le pseudo-code du sujet à celui obtenu avec la position active et les liens suffixes sur 32 767 mots binaires de longueurs 0 à 14, avec les mêmes étiquettes et origines de feuilles.

Les en-têtes, les 26 blocs de solution de chaque version, la présence des indications avant les solutions du guidé, la taille relative des deux fichiers, les délimiteurs mathématiques et l’absence de caractères de contrôle dans les documents ont été contrôlés localement.
