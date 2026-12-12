# ENS MP-PC — Informatique 2006 · Revue

## Sources et couverture

Le fichier [sujet.txt](../../../../sources/annales/ens_mp-pc_informatique_2006/sujet.txt) contient neuf sauts de page et aucune transcription. Les neuf pages du [PDF numérisé](../../../../sources/annales/ens_mp-pc_informatique_2006/sujet.pdf) ont été lues dans le dépôt, couverture et conventions comprises. Cette lecture a permis de récupérer les figures de Q1.1.1, Q1.4.1 et Q2.3.1, ainsi que les lignes 1 à 28 de l’algorithme de la figure 1. Les flèches et les portes nécessaires à la résolution sont lisibles dans le scan. Les réponses s’appuient sur leur lecture et transcrivent les arcs, les états des tableaux ou le calcul de la porte concernée.

Les deux corrigés traitent les quatorze questions principales et leurs sous-questions, dans l’ordre du sujet. La revue porte sur les deux rédactions originales à partir de l’énoncé. Le dossier d’annales ne comporte pas de rapport de jury.

## Points de vigilance et corrections

| Repère | Nature | Traitement retenu |
|---|---|---|
| Q1.1.1 | Notation | Les tableaux donnent le rang de chaque sommet. Pour le graphe de gauche, la lecture croissante des sommets donne l’inverse du tableau. |
| Q1.4.1–3 | Affectation et ordre des listes | La ligne 25 emploie un signe d’égalité. Elle est lue comme une affectation à faux, en accord avec la réinitialisation des marques et la correction de l’algorithme. La trace suit les préfixages exacts, en partant des listes d’adjacence triées. |
| Q1.5.1 | Propriété de la partition | La preuve traite aussi le cas de deux chaînes qui s’entrelacent. Elle repose sur le premier passage vers la seconde chaîne. |
| Q1.5.2–3 | Invariant et coût | Les minima des fils irréductibles déjà traités sont conservés à part jusqu’à la fin du balayage. Le minimum réflexif ne pollue donc pas le test d’irréductibilité. Le coût du décodage tient compte de toutes les arêtes effectivement écrites. |
| Q2.4 | Contrainte du modèle | Deux ports d’une porte binaire exigent des parents distincts et ordonnés. L’identité interne construit des copies dans l’ordre des ports. La famille complète minimale proposée est formée du ET et du NON. |
| Q3.2.2(b) | Borne potentiellement ambiguë | La formulation « plus petit que » est interprétée au sens large. Un circuit composé d’une identité puis d’un ET fournit un cas d’égalité avec une porte éliminée. Les deux solutions donnent la borne large et ce contre-exemple à la lecture stricte. |
| Q3.3 | Sens de la fixation | Dans le cas du fils unique XOR, l’entrée est fixée à la valeur de l’autre parent de cette porte. Cette valeur peut dépendre des autres bits. L’énoncé demande une fonction de la sous-classe suivante, dont les adresses garanties sont préservées puisque leur sortie est indépendante de la valeur imposée. |
| Q3.4.2 | Comptage des branchements | La preuve distingue les premiers branchements rencontrés depuis les entrées et retire les entrées isolées avant l’application du comptage de Q3.2.1. |
| Q3.5 | Borne asymptotique stricte | Le comptage inclut le choix du sommet résultat et les circuits de taille inférieure au seuil. On garde le terme logarithmique en la taille disponible jusqu’à la comparaison avec le nombre de tables de vérité. |

## Vérifications

Les preuves et les transcriptions des figures ont fait l’objet d’une relecture indépendante par partie. Pour la première partie, une vérification en mémoire a comparé les deux fermetures à l’accessibilité directe sur les 1 100 graphes à arcs croissants de zéro à cinq sommets. Elle a également contrôlé la propriété de non-fusion des paires de chaînes produites. Pour la deuxième, la vérification a porté sur les tables de vérité, le signe des spécialisations et le câblage des portes. Pour la troisième, elle a repris l’élimination des sommets, la factorisation au premier point de rencontre et l’inégalité stricte du dénombrement.
