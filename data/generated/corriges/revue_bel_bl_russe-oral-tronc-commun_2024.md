# BEL BL — Russe (oral, tronc commun) 2024 · Revue

## Résumé

**Corrigé incomplet faute de sujet.** Le fichier `data/sources/annales/bel_bl_russe-oral-tronc-commun_2024/sujet.txt`, lu en entier, contient une notice de neuf lignes. Le champ `lien_officiel` vaut `null`. Les champs `provenance` et `message` contiennent tous deux la mention « La rubrique du rapport n’a pas d’hyperlien. Les tirages effectifs restent à établir. »

Le dossier de l’épreuve ne contient aucun texte russe, aucune consigne et aucune figure. Aucune copie source n’est disponible pour relecture. Le nombre de tirages et de questions est indéterminé. Q1 est un repère de travail commun aux deux versions pour la vérification du support. Il ne désigne ni un tirage attesté ni une question officielle.

## Vérifications dans le dépôt

| Point vérifié | Constat | Gravité | Décision |
|---|---|---|---|
| Oral de tronc commun | L’entrée « Russe (oral, tronc commun) » de `src/bellecopie/corpus/banques_donnees/bel_oraux_ulm_2024.py` renvoie au sommaire et n’indique aucun lien de rapport. | Bloquante | Ne proposer ni sujet reconstitué ni exposé attribué à 2024. |
| Écrit de russe de 2024 | L’empreinte SHA-256 du fichier `data/sources/annales/bel_bl_russe_2024/sujet.pdf` correspond à celle du sujet écrit recensé dans `docs/couverture-nationale/collecte-masse/lot-E.tsv`, ligne 1533. | Risque majeur de confusion | Écarter ce dossier d’analyse et de commentaire. |
| Sessions voisines | Les lignes 1672 et 1420 du même inventaire concernent respectivement les rapports d’oral de 2023 et de 2025. | Risque d’attribution erronée | Ne transposer à 2024 ni durée, ni consigne, ni appréciation du jury. |

## Incertitudes

La notice ne permet de déterminer ni le nombre de candidats ni les documents qu’ils auraient reçus. Les exemples russes du guide reformulent la notice à des fins linguistiques. Ils ne proviennent d’aucun sujet de concours.

**Pour achever le corrigé**, il faudra retrouver les supports de l’oral de tronc commun B/L 2024 ou leurs transcriptions intégrales avec les consignes, puis traiter chaque tirage identifié. En l’état, les deux fichiers ne doivent pas être présentés comme un corrigé complet de la session.
