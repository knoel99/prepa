# ENS MP — Mathématiques-informatique 2008 · Revue

## Identification du sujet

Le fichier `data/sources/annales/ens_mp_mathematiques-informatique_2008/sujet.txt` a été lu intégralement. Ses 718 octets constituent une notice JSON. Elle identifie le cahier commun et donne son adresse source, sans transcrire les questions.

Cette adresse est exactement celle de l’entrée « Mathématiques-informatique » du registre `src/bellecopie/corpus/banques_donnees/ens_informatique_2008.py`. Le dépôt conserve le cahier correspondant dans `data/sources/annales/ens_mp-pc_mathematiques-informatique_2008/sujet.pdf`. La garde porte le code 80.05M, la session 2008 et la mention MP, groupe I, pour Paris, Lyon et Cachan. Elle mentionne aussi PC, groupe I, pour Paris et Lyon. La durée est de quatre heures et la calculatrice est interdite.

Les sept pages du scan ont été lues, préambule et notations compris. Les 29 questions se répartissent en 5, 11, 6 et 7 questions dans les quatre parties. La garde et le registre établissent la correspondance avec la fiche MP. L’épreuve distincte intitulée « Informatique » n’intervient pas dans ces solutions.

## Portée de la relecture

Les deux versions ont été rédigées à partir du cahier commun. La revue de l’entrée MP-PC déjà présente dans le dépôt a servi au repérage des difficultés, puis les formulations ont été confrontées au scan et les preuves vérifiées. Aucun propos n’est attribué au jury. Le contrôle porte sur les solutions et les écarts du texte imprimé, sans notation d’une copie de candidat.

Q2.3 suggère de s’aider de dessins. Les inclusions de boules démontrent les propriétés demandées sans lecture de figure. Aucune donnée graphique indispensable n’est illisible. Le paragraphe après Q4.3 admet la possibilité d’implanter l’algorithme. Aucune question ne demande de programme.

## Anomalies et conventions

- **Q1.3 · Indexation, mineure.** La décomposition de l’étape 1 numérote les positions, puis l’étape 2 utilise les indices des colonnes. Les coefficients portent partout les indices des colonnes. Pour le non-cyclage, on choisit l’origine du cycle à une sortie du plus grand indice mobile. Cette précaution permet de considérer sa rentrée ultérieure même si la base initiale ne le contenait pas.
- **Q1.5 · Second membre incomplet, majeure.** Le système a cinq lignes de blocs et le second membre imprimé en a quatre. La comparaison des objectifs demande un zéro scalaire et la positivité de la variable duale un vecteur nul de dimension $n$. Les deux blocs figurent dans les deux corrigés.
- **Q2.7 · Distinction des points, mineure.** On obtient deux points distincts par deux indices différents de la partition. La différence entière est donc non nulle, condition nécessaire en Q2.8.
- **Q2.11 · Signe et majoration, majeures.** Le produit des demi-côtés ne garantit pas leur positivité. On l’impose explicitement. En dimension $n+1$, le raisonnement fournit la borne $1/(qN^{1/n})$. La borne imprimée $N^{-1-1/n}$ est réfutée dans les deux versions par $N=3^n$ et une première coordonnée située au milieu de l’intervalle entre zéro et $1/N$.
- **Définition des minima et Q3.1 · Domaine et atteinte du seuil, majeures.** Les facteurs de dilatation doivent être positifs, faute de quoi la symétrie donne un infimum égal à $-\infty$. Le minimum de jauge sur les entiers hors du sous-espace est atteint. Pour un corps ouvert, le dilaté au seuil peut ne pas contenir les vecteurs correspondants.
- **Q3.5 · Dimension 1, mineure.** La limite admise utilise un pas tendant vers zéro, ce qui exige $n\ge 2$. En dimension 1, l’intervalle symétrique de longueur inférieure à un donne directement le réseau admissible de déterminant un.
- **Q4.2, Q4.4, Q4.6 et Q4.7 · Symétrie, majeure.** La partie 4 mentionne seulement un corps convexe. Les comparaisons de jauges avec des coefficients de signe quelconque utilisent la symétrie de la partie 3. L’intervalle dissymétrique de Q4.2 et la jauge plane de Q4.4 vérifient que les conclusions indiquées peuvent échouer sans cette hypothèse. Q4.1, Q4.3 et Q4.5 restent valables en l’absence de symétrie.
- **Après Q4.3 et en Q4.5 · Dimensions, mineures.** Pour les variables et le second membre indiqués, la matrice du système polyédral aurait taille $m\times n$. Dans les changements triangulaires de base, les multiplicateurs sont des entiers scalaires.
- **Q4.7 · Intégralité implicite, majeure pour la preuve demandée.** On reprend les vecteurs entiers de Q3.1. Si l’on exige seulement l’indépendance et les valeurs de jauge, le dernier coefficient non nul peut être de module inférieur à un. Le contre-exemple en dimension deux invalide l’inégalité intermédiaire pour ce choix de vecteurs réels. La borne sur le minimum lui-même reste acquise en choisissant les vecteurs entiers.

## Contrôles effectués

Les vérifications mathématiques ont porté en particulier sur les signes des deux pivots en Q1.3, la finitude des normales même en rang déficient en Q1.4, le cas du multiplicateur nul en Q1.5 et la justification du changement d’ordre en Q2.1. En Q3.5, l’exclusion des points hors partition repose sur une borne stricte. En Q4.3, la minoration uniforme conserve une application de coordonnées fixe malgré les changements de base. En Q4.6 et Q4.7, le quotient des deux bornes est indépendant du rang.

Les deux fichiers suivent les numéros Q1.1 à Q4.7 du cahier, avec 29 titres de solution chacun. Le guide place 62 indications avant les solutions et comporte un rappel de cours par partie. Il représente environ 1,80 fois le brut en caractères. La lecture Markdown et le rendu KaTeX locaux ont reconnu les 40 blocs du brut et les 49 blocs du guide, ainsi que toutes les formules en ligne. Les contrôles ont porté aussi sur l’encodage, les délimiteurs et la séparation des relations en lignes de calcul.
