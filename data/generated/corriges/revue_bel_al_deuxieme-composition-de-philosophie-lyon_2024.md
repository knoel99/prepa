# BEL AL — Deuxième composition de philosophie (Lyon) 2024 · Revue

**Énoncé absent. Corrigé incomplet, publication à suspendre.** La difficulté porte sur l’intégralité du libellé. Aucune copie source de cette épreuve n’a été retrouvée pour relecture.

## Vérification de la source

Lecture intégrale de `data/sources/annales/bel_al_deuxieme-composition-de-philosophie-lyon_2024/sujet.txt`. Cette notice JSON de 513 octets comporte sept champs. Les champs `provenance` et `message` répètent « Épreuve de spécialité de l’ENS de Lyon, série Sciences humaines. » Le champ `lien_source` désigne la [page 2 du fascicule de spécialité 2024](https://www.ens-lyon.fr/sites/default/files/2024-11/Epreuves%20de%20sp%C3%A9cialit%C3%A9.pdf#page=2). Aucun champ ne donne la question posée.

| Source locale | Constat |
|---|---|
| `src/bellecopie/corpus/banques_donnees/bel_2024.py`, lignes 135 à 145, et `_bel_specialites_al.py` | Le registre référence la spécialité par lien seul. Il confirme la page 2 du fascicule et renvoie à la [page 11 du rapport de philosophie](https://www.ens-lyon.fr/sites/default/files/2024-11/Philosophie%202024%20OK.pdf#page=11). |
| `docs/couverture-nationale/collecte-masse/lot-E.tsv`, lignes 2917 et 2905 | L’inventaire donne les empreintes du fascicule de 20 pages et du rapport de 35 pages. La première entrée signale une couverture sans texte extractible. La seconde reproduit le titre de couverture du rapport. Il manque le contenu des pages recherchées. |
| `bel_2024.py`, ligne 27, et `lot-E.tsv`, ligne 2914 | La composition commune de philosophie est répertoriée séparément dans un document d’une page. Elle partage avec la spécialité la référence au rapport de philosophie. |

La comparaison des empreintes SHA-256 avec les PDF du dépôt et des objets Git locaux n’a donné aucune correspondance pour le fascicule ou le rapport. Les recherches dans les transcriptions et dans le texte extractible des premières pages des PDF locaux n’ont pas permis d’identifier une copie séparée de l’énoncé. Les liens ci-dessus sont repris des fichiers locaux. Aucun accès réseau n’a été effectué.

## Relecture des deux versions

| Point contrôlé | Gravité | Traitement |
|---|---|---|
| Absence du libellé et des consignes | Bloquante | Les deux versions annoncent la lacune. La problématique, la dissertation et son plan commenté restent à rédiger. |
| Confusion entre la série et le thème philosophique | Majeure | La mention « Sciences humaines » identifie la série. Aucun thème n’en a été déduit. |
| Portée des indications et du rappel de cours | Limite pédagogique | Le guide illustre une méthode d’argumentation à partir de Descartes. Cette illustration est indépendante de l’épreuve. Aucune attente particulière n’est attribuée au jury. |

## Pièce nécessaire

Une reproduction lisible de la page 2 du fascicule des épreuves de spécialité 2024 ou sa transcription fidèle, avec la ponctuation, les consignes et les éventuelles indications annexes, permettra de rédiger les deux versions. La relecture devra alors confronter le problème, chaque étape du raisonnement et la conclusion au libellé original.
