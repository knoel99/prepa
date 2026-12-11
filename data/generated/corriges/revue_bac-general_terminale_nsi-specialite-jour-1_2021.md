# Bac général Terminale — NSI (spécialité) — jour 1 2021 · Revue du corrigé

## Périmètre

Relecture des deux versions rédigées directement à partir de l’énoncé `21–NSIJ1ME2`. Lecture intégrale de `sujet.txt`, pages 1 à 13, et consultation du `sujet.pdf` local pour les éléments graphiques. Les cinq exercices et leurs 30 questions numérotées sont traités, avec toutes les sous-questions. L’épreuve demande au candidat d’en choisir trois.

## Limites de l’extraction texte

| Emplacement | Limite du texte | Vérification et traitement |
| --- | --- | --- |
| Exercice 1, Q1, page 2 | Le soulignement des clés primaires disparaît. | Le texte explicite les deux références étrangères. Le PDF confirme le soulignement des identifiants dans la clé primaire de `Role`. |
| Exercice 3, partie B, Q1 à Q3, page 7 | La topologie et les débits des liaisons sont absents. L’extraction déforme aussi la formule du coût. | Les sept liaisons, leurs débits et la formule $10^8/d$ ont été relus dans le PDF local. Les corrigés explicitent la règle de coût, les routes et le débit qui limite chacune des deux routes de A à F. |
| Exercice 4, partie A, page 8 | Les dessins de `lab1` et de `lab2` sont absents. | Le tableau de `lab1` suffit à retrouver son départ. Pour `lab2`, l’exemple de chemin en partie B, Q2b, donne `(1, 0)` comme premier couple. Le dessin du PDF confirme ce départ sur le bord gauche, en deuxième ligne. |

## Points vérifiés à la relecture

- **Exercice 1, Q4** — Le seuil « après 1990 » est strict. L’année la plus élevée correspond au plus jeune artiste. Les jointures utilisent les identifiants et les critères sur les personnes portent à la fois sur leur nom et sur leur prénom.
- **Exercice 2, Q2 à Q4** — Les traces se lisent du fond vers le sommet. `mystere` transfère l’occurrence recherchée avant de s’arrêter. Les deux transferts de la dernière fonction restituent l’ordre des valeurs conservées en modifiant la pile reçue. Le nom `supprime_toutes_occurences` suit l’énoncé.
- **Exercice 3, partie A, Q2 à Q5** — Les processus actifs donnés sont ceux qui figurent dans l’extrait. Le PPID distingue les commandes lancées directement par le `Bash` 1912 de celle lancée par son fils 2013. L’ordre des lancements donné en Q4 repose sur une attribution croissante des PID sur la période considérée. L’ordre de fin reste indéterminable.
- **Exercice 4, partie B, Q2** — La trace de `lab3` remonte de trois cases après l’impasse. Les marques persistent après les retraits dans `chemin` et le test de boucle détecte le `3` avant de marquer la case.
- **Exercice 5, partie A, Q2** — Le texte demande `nombre_inversion` au singulier et les exemples appellent `nombre_inversions`. L’alias permet les deux appels avec une seule implémentation.
- **Exercice 5, partie B, Q3** — Le cas de base couvre aussi le tableau vide. Les comptes internes sont calculés avant le tri. La comparaison stricte exclut les valeurs égales du décompte, y compris entre les deux moitiés.

## Contrôles locaux

Les requêtes SQL ont été exécutées sur une base de test en mémoire. Les parcours et les manipulations de piles ont été vérifiés sur les exemples du sujet et sur des cas limites. Les deux méthodes de comptage ont été comparées au comptage direct sur 1 093 tableaux, dont des tableaux contenant des doublons. Les distances RIP et OSPF ont été recalculées en énumérant les chemins simples du graphe relevé.

Les contrôles de forme couvrent les en-têtes, la numérotation, les solutions et indications, le rapport de taille du guidé au brut, l’encodage UTF-8, les caractères de contrôle et l’appariement des blocs de formules.
