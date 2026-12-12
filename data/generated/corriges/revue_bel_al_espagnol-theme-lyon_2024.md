# BEL AL — Espagnol (thème Lyon) 2024 · Revue

**Lacune bloquante en Q1.** L’extrait français manque en totalité. Les deux fichiers sont incomplets et ne peuvent pas être publiés comme corrigés du thème de 2024.

## Vérification de la source

Le fichier `data/sources/annales/bel_al_espagnol-theme-lyon_2024/sujet.txt` a été lu en entier. Cette notice JSON de 458 octets renvoie à la [page 14 du fascicule de spécialité de l’ENS de Lyon](https://www.ens-lyon.fr/sites/default/files/2024-11/Epreuves%20de%20sp%C3%A9cialit%C3%A9.pdf#page=14). Les champs `provenance` et `message` répètent la même information, « La garde de l’épreuve de spécialité nomme l’ENS de Lyon. » La notice ne donne ni la consigne de traduction ni l’extrait.

Dans `src/bellecopie/corpus/banques_donnees/`, la ligne 125 de `bel_2024.py` et la fonction `ecrits_de_langues` de `_bel_langues_al.py` permettent de distinguer trois renvois.

| Document de 2024 | Page indiquée | Contenu référencé |
|---|---|---|
| Fascicule de spécialité | 14 | Thème d’espagnol de Lyon |
| Fascicule commun | 10 | Commentaire et traduction, épreuve distincte |
| Rapport d’espagnol | 15 | Rubrique du thème |

Les empreintes SHA-256 du fascicule de spécialité et du rapport figurent dans `docs/couverture-nationale/collecte-masse/lot-E.tsv`, respectivement aux lignes 2917 et 2897. Aucun PDF retrouvé dans le dépôt ou son historique Git local ne correspond à ces empreintes. La recherche dans les textes locaux n’a livré aucune transcription du passage. Aucun lien distant n’a été consulté.

## Portée de la relecture

Q1 sert de repère éditorial pour la traduction. La notice ne fournit aucune numérotation. Aucune copie source n’a été retrouvée pour évaluer les erreurs de traduction. Le brut et le guidé écartent la phrase de provenance. Les exemples de grammaire du guidé ne sont attribués ni au passage ni au jury.

Pour achever la correction, il faut une reproduction lisible ou une transcription intégrale de la page 14, avec la consigne, les limites du passage, les alinéas, la ponctuation et les éventuelles notes. La relecture devra confronter chaque segment de la traduction au français, vérifier que les deux versions donnent le même texte espagnol et rattacher les indications aux difficultés de l’extrait.
