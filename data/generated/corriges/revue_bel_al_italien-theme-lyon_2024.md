# BEL AL — Italien (thème Lyon) 2024 · Revue

**Publication à suspendre.** La consigne et le passage français manquent en totalité. Les deux versions signalent cette lacune. Aucune traduction du sujet de 2024 n’a pu être établie.

## Contrôle des sources

Lecture intégrale de `data/sources/annales/bel_al_italien-theme-lyon_2024/sujet.txt`. Cette notice JSON de 456 octets répète dans les champs `provenance` et `message` la phrase « La garde de l’épreuve de spécialité nomme l’ENS de Lyon. » Le champ `lien_source` renvoie à la [page 15 du fascicule de spécialité](https://www.ens-lyon.fr/sites/default/files/2024-11/Epreuves%20de%20sp%C3%A9cialit%C3%A9.pdf#page=15).

Dans `src/bellecopie/corpus/banques_donnees/`, la ligne 126 de `bel_2024.py` et la fonction `ecrits_de_langues` de `_bel_langues_al.py` permettent de distinguer les trois renvois du registre.

| Document | Page indiquée | Épreuve ou rubrique |
|---|---|---|
| Fascicule de spécialité | 15 | Thème d’italien de Lyon |
| Rapport d’italien | 9 | Rubrique consacrée au thème |
| Fascicule commun | 12 | Commentaire et traduction, épreuve distincte |

Les empreintes SHA-256 du fascicule de spécialité et du rapport figurent dans `docs/couverture-nationale/collecte-masse/lot-E.tsv`, aux lignes 2917 et 2901 respectivement. Aucun PDF examiné dans le dépôt, ses archives ou son historique Git local ne correspond à ces empreintes. La recherche dans les textes locaux n’a livré aucune transcription du passage. Aucun lien distant n’a été consulté.

## Relecture des deux versions

Le repère **Q1** désigne la tâche de traduction dans les deux fichiers. La notice ne donne aucune numérotation. Aucune copie antérieure de ce thème n’a été retrouvée.

| Point contrôlé | Gravité | Décision |
|---|---|---|
| Q1 — Absence de la consigne, du passage et de ses limites | Bloquante | Signaler l’absence de traduction dans les deux solutions. Exclure la mention de provenance. |
| Q1 — Fidélité au texte et choix de langue | Non évaluables | Distinguer les exemples grammaticaux du guidé de toute citation de l’épreuve. Ne rien attribuer au jury. |

## Élément nécessaire pour terminer

Il faut une reproduction lisible ou une transcription intégrale de la page 15, avec la consigne, la ponctuation, les alinéas et les éventuelles notes. La relecture devra confronter chaque proposition italienne au passage français, vérifier l’identité de la traduction dans les deux versions et rattacher les indications aux difficultés réelles de l’extrait.
