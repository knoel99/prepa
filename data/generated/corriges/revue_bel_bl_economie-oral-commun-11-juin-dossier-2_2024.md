# BEL BL — Économie (oral commun) — 11 juin, dossier 2 2024 · Revue

**Lacune bloquante.** L’énoncé et le dossier documentaire manquent intégralement. Les deux fichiers de corrigé sont provisoires et ne doivent pas être publiés comme des solutions de l’épreuve.

## Vérification des sources locales

| Pièce consultée | Constat |
|---|---|
| `data/sources/annales/bel_bl_economie-oral-commun-11-juin-dossier-2_2024/sujet.txt`, lignes 1 à 9 | Lecture intégrale. La notice JSON identifie le tirage. Le champ `lien_officiel` vaut `null`. Les champs `provenance` et `message` signalent la même erreur HTTP 404. Aucun PDF n’accompagne la notice. |
| `data/sources/annales/bel_bl_economie-oral-commun-10-juin-dossier-2_2024/sujet.pdf`, lignes 698 à 706 | Ce fichier contient le calendrier HTML de l’ENS. Sous la date du 11 juin, le lien « Economie 2 » pointe vers `bl_sujets_oraux_economie_tc_2_11062024.pdf`. Le calendrier ne précise pas le thème. |
| `src/bellecopie/corpus/banques_donnees/bel_oraux_ulm_2024.py`, lignes 128 à 135 et 154 à 181 | Le registre distingue les dossiers du 11 juin. Il recense le lien du dossier 2 parmi ceux qui ont renvoyé une erreur 404. Aucune requête réseau n’a été effectuée lors de cette revue. |
| `data/sources/annales/bel_bl_economie-oral-commun-11-juin-dossier-3_2024/sujet.txt`, première page | L’intitulé « La souveraineté alimentaire européenne » appartient au dossier 3. Aucune de ses pièces n’a été attribuée au dossier 2. |
| `docs/couverture-nationale/collecte-masse/lot-E.tsv`, ligne 1512, colonne `preuve` | L’extrait du rapport de Nina Guyon et Mathieu Parenti confirme la question sur documents, les 90 minutes de préparation et les deux temps de 15 minutes. Il ne reproduit pas le sujet du tirage. |

## Portée de la correction

Aucune autre copie du sujet ni copie de candidat correspondant à ce tirage n’a été retrouvée dans le dépôt. Le nombre et la nature des documents, la présence éventuelle de figures et la formulation de la question restent inconnus. Il n’y a ni axe, ni légende, ni donnée dont on puisse déduire une réponse, même partielle.

Le brut se limite aux faits établis. Le guidé propose une organisation du temps et des rappels de cours généraux. La répartition des 90 minutes est une suggestion pédagogique. Aucune question numérotée, problématique, solution ou appréciation du jury n’a été reconstituée. Le nombre de questions non traitées et le décompte d’erreurs d’une copie source sont indéterminables.

## Pièce nécessaire pour achever les deux versions

Il faut le fichier `bl_sujets_oraux_economie_tc_2_11062024.pdf` ou une transcription fidèle de la question et de tous les documents, avec les sources, les notes de lecture et, le cas échéant, les tableaux et graphiques lisibles.
