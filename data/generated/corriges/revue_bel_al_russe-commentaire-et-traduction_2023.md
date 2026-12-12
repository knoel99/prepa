# BEL AL — Russe (commentaire et traduction) 2023 · Revue

**Publication à suspendre.** Les deux réponses de concours restent à rédiger. La présente revue porte sur les sources et sur le contenu vérifiable du brut et du guide. Aucune copie antérieure de cette épreuve n’a été retrouvée pour comparaison.

## État du sujet

Le fichier `data/sources/annales/bel_al_russe-commentaire-et-traduction_2023/sujet.txt` a été lu en entier. Ses 465 octets forment une notice JSON. Les champs `provenance` et `message` répètent la phrase « La garde commune nomme l’ENS de Lyon et l’ENS (Paris). » Le champ `lien_source` renvoie à la page 22 du fascicule commun. Le dossier ne contient aucune page de l’épreuve.

Dans `src/bellecopie/corpus/banques_donnees/`, la ligne 21 de `bel_2023.py` et les lignes 23 à 36 de `_bel_langues_al.py` confirment le renvoi à la page 22 et situent la rubrique de l’écrit commun à la page 2 du rapport de Lyon. Le registre conserve les liens seuls. La page 17 du fascicule de spécialité concerne le thème de russe.

L’inventaire `docs/couverture-nationale/collecte-masse/lot-E.tsv` permet de distinguer quatre documents.

| Ligne | Document recensé | Ce que donne le relevé |
|---|---|---|
| 1608 | ENS-PSL, `2023_bel_sujet_commentaire-dun-texte-en-lve_russe.pdf`, 2 pages | Aucune transcription du passage |
| 1609 | ENS-PSL, `2023_bel_rapport_ecrit_russe.pdf`, 9 pages | Intitulé de l’écrit de LV1, dont la formule citée en Q2 du brut, puis début du compte rendu |
| 2956 | ENS de Lyon, `Russe-2023.pdf`, 15 pages | Titre du rapport et session |
| 2962 | ENS de Lyon, `Commentaire-d-un-texte-en-LVE.pdf`, 24 pages | Début de la couverture commune et code LCU 362 |

La comparaison des empreintes SHA-256 de ces quatre documents avec les fichiers du dépôt et les objets Git locaux n’a donné aucune correspondance. La recherche de transcriptions n’a pas livré le passage russe. Aucun lien externe n’a été ouvert.

## Relecture par exercice

| Repère | Gravité | Conséquence |
|---|---|---|
| Q1 — Commentaire en russe | Bloquante | L’extrait, sa référence et la consigne manquent. Aucune problématique, citation ou interprétation n’est attribuée au sujet de 2023. |
| Q2 — Version française | Bloquante | L’original et les bornes de la traduction manquent. L’intitulé commun laisse ouvertes les possibilités d’une version partielle et d’une version intégrale. |

Q1 et Q2 sont des repères éditoriaux. La numérotation, la durée et les éventuelles contraintes de longueur restent à vérifier. Aucune appréciation n’est attribuée au jury.

## Contrôle de l’exemple de cours

Les deux phrases russes du guide proviennent de `data/sources/annales/mines-ponts_mp-pc-psi_langue-vivante_2021/sujet.txt`, lignes 453 et 454. Les lignes 450 à 453 donnent le titre, l’auteur et le contexte. La ligne 481 date l’article du 2 septembre 2020. La citation conserve la forme « кто меня знают » de la source. Le commentaire en russe et la traduction française de ces deux phrases illustrent la méthode et sont identifiés comme étrangers à la BEL 2023.

## Pièces nécessaires pour achever les deux corrigés

Il faut les deux pages du sujet séparé de russe ou la couverture et la rubrique russe complète du fascicule commun à partir de la page 22. Une transcription fidèle doit conserver la référence du texte, les alinéas, la ponctuation, les notes, les consignes et les marques qui délimitent la version. La relecture finale devra vérifier les citations du commentaire dans leur contexte et comparer la version à l’original, proposition par proposition, dans les deux fichiers.
