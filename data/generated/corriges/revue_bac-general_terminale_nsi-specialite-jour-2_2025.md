# Bac général Terminale — NSI (spécialité) — jour 2 2025 · Revue

## Périmètre

Les 15 pages de `sujet.txt` ont été lues. Les deux corrigés traitent les 39 questions de l’épreuve `25-NSIJ2ME1`, avec la numérotation d’origine qui reprend à 1 dans chaque exercice. La revue porte sur la rédaction des deux versions à partir de cet énoncé.

## Limites de l’extraction et vérification des figures

Le fichier texte contient les légendes des figures, mais omet leurs tracés et le contenu des deux schémas relationnels. Le PDF du même sujet, `sujet.pdf`, figure dans le même dossier du dépôt. Son extraction de texte reproduit `sujet.txt`. Les figures ont été lues dans ce PDF.

| Repère | Information accessible dans le texte | Vérification sur le PDF local |
| --- | --- | --- |
| Ex. 1, Q1–Q2 (figure 1, p. 2) | Le texte donne le principe de lecture et les codes de `c` et `d`. Les autres chemins sont nécessaires pour déterminer le code de l’espace et découper le mot binaire. | Le chemin de l’espace donne `010`. Le retour à la racine après chaque feuille donne `espion`. |
| Ex. 1, Q4–Q7 (figures 2 et 3, p. 3–4) | Les occurrences permettent de calculer la coupure à 11 et 11, puis de reconstruire un arbre en choisissant une coupure lors des égalités. L’arbre de `chiffrer` se construit à partir du mot et de la règle de découpage. | La figure 2 confirme la coupure après `j`. La figure 3 confirme la hauteur de 5 et le décompte de 75 bits. L’arbre de `chiffrer` est fourni sous forme de schéma textuel. |
| Ex. 2, Q1–Q7 (figures 1 et 2, p. 7 et 9) | Le texte fournit une partie des noms de colonnes et décrit les relations. La jointure, les filtres et les références doivent reprendre les identifiants exacts des schémas. | Les schémas donnent notamment `idAdherent`, `idEmprunt`, `anneeSortie`, `ageMinimum` et la clé primaire `evenement.nom`. |
| Ex. 3, Q1 (figure 1, p. 11) | Le tableau alphabet–rangs, la règle modulo 26 et l’exemple `HELLO` suffisent pour chiffrer `LIBRE`. | L’illustration confirme que le calcul se fait colonne par colonne. |

## Points relevés dans l’énoncé

| Repère | Gravité et constat | Traitement dans les corrigés |
| --- | --- | --- |
| Ex. 1, Q11–Q12 | Majeur. La version imprimée de `separe` contredit son contrat. Avec les poids 1 et 3, elle fournit un groupe vide. Avec les poids 2, 2, 3 et 3, elle coupe à 7 et 3 alors que 4 et 6 donnent un plus petit écart. | La preuve de terminaison indique l’hypothèse requise. Le code de Q12 teste les coupures intérieures et minimise l’écart. La première coupure optimale est retenue en cas d’égalité. |
| Ex. 1, Q12 | Cas limite. Avec un seul symbole distinct, le cas de base impose un code vide. | Le code suit la convention du sujet. Pour décoder dans ce cas, il faut aussi connaître le nombre de répétitions. |
| Ex. 2, Q4 | Cas limite. Un emprunteur peut apparaître plusieurs fois dans l’historique et deux personnes peuvent porter les mêmes nom et prénom. | Le dédoublonnage porte sur `idAdherent` avant la projection sur les noms et prénoms. |
| Ex. 2, Q5 | Mineur. Le texte indique `id_emprunt`, tandis que les schémas nomment cette colonne `idEmprunt`. | La requête suit le schéma et cible l’emprunt 1538. |
| Ex. 2, Q9 | Mineur. L’exemple fixe l’ordre des rangs et illustre un ordre possible à l’intérieur de chaque rang. | Le script conserve l’ordre du dictionnaire parmi les ex æquo et laisse vides les places sans score associé. |
| Ex. 3, Q16 | Formulation ambiguë. Le sujet emploie « attribuer » pour le décompte de toutes les adresses d’un bloc. | Les corrigés donnent 32 adresses au total et 30 attribuables à des postes après exclusion de l’adresse du sous-réseau et de l’adresse de diffusion. |
| Ex. 3, Q18 | Majeur. Le masque identifie le poste joignable directement sur le même sous-réseau. Les routeurs mentionnés permettent aussi, selon la configuration, un échange entre les sous-réseaux. | La commande n° 2 est retenue sous l’hypothèse que seul le `ping` direct aboutit. Si les deux sous-réseaux communiquent et laissent passer les requêtes et réponses, le bilan affiché est compatible avec les deux commandes. |

## Contrôles effectués

- Structure des 39 solutions dans chaque version et présence d’au moins une indication par question dans le guidé. Le guidé fait environ 2,02 fois la taille du brut en caractères.
- Décodage de l’exemple binaire, comparaison des longueurs d’encodage et vérification des coupures d’occurrences sur des tableaux de plusieurs tailles. Les fonctions Python d’encodage, de comptage, de podium, de chiffrement et de déchiffrement ont été vérifiées en mémoire.
- Exécution des requêtes sur un schéma SQLite en mémoire, avec emprunts en cours, emprunts répétés, homonymes et valeurs aux bornes des conditions. Vérification des deux sous-réseaux et de l’intervalle d’adresses attribuables.
- En-têtes, blocs de code, délimiteurs mathématiques et caractères de contrôle vérifiés sur les Markdown.
