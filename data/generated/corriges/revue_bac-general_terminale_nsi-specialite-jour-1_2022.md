# Revue — Bac général Terminale — NSI (spécialité) — jour 1 2022

## Sources et couverture

La relecture s’appuie sur les 14 pages de `sujet.txt` et sur les passages correspondants du `sujet.pdf` local, tous deux identifiés par le code 22-NSIJ1ME1. Le brut et le guidé traitent les cinq exercices, soit 25 questions numérotées et 36 réponses en comptant les sous-questions. La consigne de choisir trois exercices est rappelée dans les deux présentations.

## Limites de l’extraction texte

| Passage | Limite de l’extraction | Vérification et réponse |
| --- | --- | --- |
| Exercice 1, Q4, page 4 | Le dessin de la pile illustre un exemple de balisage incorrect. Ses cases sont absentes du texte. | L’algorithme écrit suffit pour reconstituer la pile de l’expression demandée. Les cinq états, de la pile initiale à la pile finale vide, sont donnés en tableau. |
| Exercice 2, schéma, page 5 | Les soulignements signalant les clés primaires ont disparu. | Lecture du schéma dans le PDF. Les clés primaires sont `id_ind`, `id_rea` et `id_emp` dans leurs tables respectives. |
| Exercice 3, Q3, page 8 | L’extraction dégrade la fraction et omet les exposants de conversion des débits. | Le PDF donne la métrique comme quotient de 10 puissance 8 par le débit en bps. Les conversions utilisent 10 puissance 3 pour les kbps et 10 puissance 6 pour les Mbps. |
| Exercice 3, Q4, page 8 | L’extraction donne la table partielle et omet les liaisons pondérées. | Les onze liaisons et leurs coûts ont été relevés dans le PDF. La somme des coûts permet de justifier le trajet vers I, de compléter la table et d’analyser la panne F–H. |
| Exercice 4, Q1 à Q3 et Q7, pages 9 et 10 | Les dessins de l’arbre, les flèches A à E et les cadres des sous-arbres sont absents du texte. | Les propositions de Q3 donnent les sept valeurs nécessaires au calcul de la somme. Le PDF confirme la racine 3, les fils 6 et 2, les feuilles 7, 4, 9 et 1, et l’association des cinq lettres. La relation de Q7 découle du partage des nœuds entre la racine et les deux sous-arbres. |

## Choix de correction

- **Exercice 1, Q2 et Q3.** B finit avec deux ouvertures en attente. C revient à zéro après un passage à −1. Les deux conditions du code traitent ces cas séparément.
- **Exercice 2, Q3a.** Le titre « Casino Imperial » dans l’extrait et « Casino Impérial » dans la question désignent la réalisation d’identifiant 105. Les insertions utilisent cet identifiant et celui de Ciel tombant, 325.
- **Exercice 3, Q1b.** Le libellé demande le nombre d’adresses de la forme indiquée. Les deux corrigés donnent 256 valeurs encodables et précisent que 254 sont attribuables à des hôtes si l’on considère un sous-réseau /24 avec ses adresses de réseau et de diffusion réservées.
- **Exercice 3, Q4c.** La panne de F–H laisse I–F disponible. Le trajet I → K → J → G → F coûte 19, ce qui rend la liaison directe de coût 20 sous-optimale pour toute arrivée vers F.
- **Exercice 5, Q4.** Le bonus appartient au bloc qui contrôle l’équipe du participant, après la boucle des tirs reçus. Il est ainsi accordé une seule fois pour la collecte d’un participant de l’équipe ayant tiré plus de 500 fois, y compris lorsque sa liste de tirs reçus est vide.

## Vérifications locales

- Les extraits Python des deux versions ont été exécutés en mémoire, avec les lignes à compléter replacées dans leur fonction. Les essais couvrent le parenthésage, la liste vide, l’arbre vide et l’arbre du sujet, ainsi que la réactivation du joueur et le bonus autour du seuil de 500 tirs.
- Les requêtes SQL ont été exécutées dans SQLite en mémoire, avec les clés étrangères activées. Les essais vérifient les colonnes retournées, la borne stricte de 2020, les insertions et les deux cas de rejet liés aux clés.
- Les tables RIP, les coûts OSPF et le dernier saut vers F après la panne ont été vérifiés par énumération des chemins simples.
- Les en-têtes, la numérotation, les 25 solutions dans chaque version, les 26 indications du guidé, l’encodage et les blocs LaTeX ont été contrôlés. Le guidé représente 2,50 fois la longueur du brut en caractères.
