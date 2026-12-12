# BEL AL — Polonais (thème Lyon) 2024 · Revue

**Corrigé incomplet. Publication à suspendre.** La consigne et la totalité du texte à traduire manquent. La traduction du thème de 2024 reste à rédiger.

## Vérification de la source

Le fichier `data/sources/annales/bel_al_polonais-theme-lyon_2024/sujet.txt` a été lu en entier. Ses 458 octets forment une notice JSON. Les champs `provenance` et `message` répètent la même phrase, « La garde de l’épreuve de spécialité nomme l’ENS de Lyon. » Le champ `lien_source` désigne la [page 16 du fascicule de spécialité](https://www.ens-lyon.fr/sites/default/files/2024-11/Epreuves%20de%20sp%C3%A9cialit%C3%A9.pdf#page=16).

Dans `src/bellecopie/corpus/banques_donnees/`, l’entrée « Polonais » de `bel_2024.py` et la fonction `ecrits_de_langues` de `_bel_langues_al.py` permettent de distinguer deux pages portant le même numéro.

| Document de 2024 | Page du PDF | Épreuve ou rubrique indiquée par le registre |
|---|---|---|
| *Épreuves de spécialité* | 16 | Thème de polonais de Lyon |
| *Commentaire d’un texte en LVE et traduction* | 16 | Épreuve commune de polonais |
| Rapport de polonais | 6 | Thème |

Les lignes 2917 et 2906 de `docs/couverture-nationale/collecte-masse/lot-E.tsv` donnent les empreintes SHA-256 du fascicule de spécialité et du rapport. Aucun PDF examiné dans le dépôt ou son historique Git local ne correspond à ces empreintes. La recherche locale n’a livré aucune transcription identifiable du passage. Aucun lien distant n’a été consulté.

## Relecture de Q1

| Point contrôlé | Gravité | Traitement |
|---|---|---|
| Absence de l’original français | Bloquante | Signaler la lacune dans les deux solutions et exclure la mention de couverture du thème. |
| Fidélité de la traduction | Non évaluable | Réserver les exemples de langue aux rappels de cours du guidé. |

Q1 sert de repère pour la tâche de traduction. La notice ne permet pas de vérifier la numérotation imprimée. La problématique est générale. Aucune copie source n’a été retrouvée et aucune appréciation n’est attribuée au jury.

## Pièce nécessaire pour terminer

Il faut une reproduction lisible ou une transcription intégrale de la page 16 du fascicule de spécialité, avec la consigne, les alinéas, la référence et les notes éventuelles. Il restera à traduire le passage, à confronter chaque proposition à l’original et à insérer la même traduction dans les deux versions. Les indications du guidé pourront alors s’appuyer sur les difficultés précises du texte.
