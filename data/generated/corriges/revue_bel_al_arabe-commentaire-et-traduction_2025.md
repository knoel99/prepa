# BEL AL — Arabe (commentaire et traduction) 2025 · Revue

**Publication à suspendre.** Le texte arabe et les consignes propres à cette langue manquent. Aucun des deux exercices ne dispose d’une réponse rédigée. La revue porte sur les sources et sur les limites des deux fichiers de travail.

## Vérification de la source

Le fichier `data/sources/annales/bel_al_arabe-commentaire-et-traduction_2025/sujet.txt` a été lu intégralement. Ses 464 octets forment une notice JSON. Le champ `lien_source` pointe vers la page 6 du fascicule commun. Les champs `provenance` et `message` répètent la mention des deux ENS sur la garde. Le fichier ne contient aucun caractère arabe. Il est seul dans son répertoire.

- Dans `src/bellecopie/corpus/banques_donnees/bel_2025.py`, les lignes 145 à 154 situent le début de l’arabe page 6 et celui du chinois page 8. La fonction `ecrits_de_langues` de `_bel_langues_al.py` rattache le commentaire et la version au fascicule commun et signale que les documents sont référencés par lien. La page 12 indiquée pour le thème d’arabe appartient à un autre fascicule.
- Dans `docs/couverture-nationale/collecte-masse/lot-E.tsv`, la ligne 2863 identifie le fascicule LCU 562 de 24 pages. La transcription de la garde s’interrompt au début des consignes. La ligne 2842 identifie le rapport d’arabe de l’ENS de Lyon, dont seul le titre est retranscrit. La ligne 1330 signale que la collecte de la version séparée du sujet sur le site de l’ENS-PSL avait échoué.
- La comparaison des empreintes SHA-256 du fascicule et du rapport avec les PDF locaux n’a donné aucune correspondance. La recherche dans les textes du dépôt et l’historique Git disponible n’a pas permis de retrouver l’extrait. Aucun lien externe n’a été consulté.

## Contrôle des deux exercices

| Repère de travail | Lacune et gravité | Conséquence pour le corrigé |
|---|---|---|
| Q1 — Commentaire | Texte et référence absents. Lacune bloquante. | Impossible de vérifier une attribution, une citation ou une lecture du passage. Le guide expose une méthode d’analyse de l’énonciation. |
| Q2 — Traduction | Original et délimitation absents. Lacune bloquante. | La garde autorise une traduction partielle ou intégrale selon le sujet. Le guide traite des pronoms, du temps et de la négation sans proposer de version de substitution. |

Q1 et Q2 sont des repères éditoriaux. La numérotation de l’énoncé reste inconnue. Les exemples grammaticaux du guide sont indépendants du sujet. Aucun propos n’est attribué au jury. Aucune copie source n’était disponible pour une comparaison. La lacune porte sur l’énoncé lui-même, y compris les éventuelles marques typographiques qui bornent la version.

## Pièces nécessaires à la reprise

Il faut la garde et les pages 6 et 7 du fascicule LCU 562, ou une transcription fidèle reprenant la référence du passage, le texte arabe intégral, les éventuelles notes, les consignes et les marques de traduction. Le passage à traduire ne se déduit pas du seul changement de langue page 8.

La relecture devra confronter chaque citation du commentaire à l’original, vérifier que l’analyse couvre tout le texte et contrôler la version française du premier au dernier mot demandé.
