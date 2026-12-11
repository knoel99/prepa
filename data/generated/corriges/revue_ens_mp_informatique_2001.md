# ENS MP — Informatique 2001 · Revue

## Source et lisibilité

La lecture intégrale de `data/sources/annales/ens_mp_informatique_2001/sujet.txt` donne dix caractères de saut de page, sans texte exploitable. Les dix pages de `sujet.pdf`, présent dans le même dossier, ont été lues visuellement. Le diagramme (1) de la page 7, absent de l'extraction texte, est lisible dans le PDF. Ses inclusions sont toutes qualifiées dans le tableau de Q3.6. Le pseudo-code de Q2.9 et les formules ont également été lus dans le PDF. Aucune figure ne reste illisible dans la source consultée.

La rédaction est originale. La relecture porte sur les deux versions établies à partir de cet énoncé. Le dossier de l'épreuve contient le sujet et son extraction texte.

## Points vérifiés

| Questions | Vérification |
| --- | --- |
| Q1.1 à Q1.4 | Image du mot vide, conjugaison de la substitution, cinq premiers termes et preuve de non-rationalité par une boucle d'automate. La croissance géométrique exclut un D0L pour le langage unaire de Q1.4. |
| Q2.1 à Q2.10 | Comparabilité des préfixes et infinitude, rôle exact du suffixe ajouté, invariant des compteurs de mortalité et coût en occurrences. Q2.10 teste la génération avant de calculer le préfixe, y compris si sa longueur vaut zéro. |
| Q2.11 à Q2.17 | Condition de non-trivialité des points fixes, calcul de Thue-Morse par la parité des chiffres binaires, impossibilité d'une période ultime et vérification de l'identité entre les deux compositions de Q2.16. |
| Q3.1 à Q3.3 | Transfert des facteurs à l'itéré suivant, cas binaire de la substitution effaçante et conservation de la suite de sorties à un décalage près lors de la réduction d'alphabet. |
| Q3.4 à Q3.6 | Choix d'un résidu qui conserve des sorties de longueurs non bornées. Vérification de l'invariance de l'effacement et de la taille disponible pour répartir les images entre les lettres décorées. Restriction à l'alphabet effectivement utilisé pour transporter les témoins de stricte inclusion. |
| Q4.1 à Q4.9 | Coût des tests de carrés, unicité du décodage de Q4.6 et examen des trois coupures à la jointure en Q4.7. Conservation de l'ensemble des mots de $V$ sans carré. |
| Q4.10 et Q4.11 | Les premiers mots bloqués de la famille périodique de Q4.10 ont été vérifiés aux indices $4$, $6$ et $8$, ainsi que les trois ajouts possibles à chaque extrémité. La preuve générale remonte les carrés par Q4.7. En Q4.11, les deux intervalles du cube binaire se décodent en un carré ternaire, via Q2.16 et Q4.9. |

Les deux versions couvrent les 38 questions dans la numérotation du sujet. Les indications précèdent chaque solution guidée. Les vérifications de forme portent sur les titres, la signature, les sections communes, les paires de délimiteurs mathématiques, les caractères de contrôle et la longueur du guide.
