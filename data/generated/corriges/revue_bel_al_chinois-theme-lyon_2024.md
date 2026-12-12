# BEL AL — Chinois (thème Lyon) 2024 · Revue

**Corrigé incomplet, publication à suspendre.** Le passage français manque en totalité. Les deux versions signalent cette limite à l’emplacement de la traduction.

## Contrôle de la source

Le fichier `data/sources/annales/bel_al_chinois-theme-lyon_2024/sujet.txt` a été lu en entier. Ses 456 octets contiennent une notice JSON. Les champs `provenance` et `message` répètent la phrase « La garde de l’épreuve de spécialité nomme l’ENS de Lyon. » Le champ `lien_source` renvoie à la page 13 du fascicule. La notice ne transcrit aucune ligne de cette page.

L’entrée « Chinois » de `src/bellecopie/corpus/banques_donnees/bel_2024.py` (ligne 124) et la fonction `ecrits_de_langues` de `_bel_langues_al.py` permettent de distinguer trois repères.

| Document de 2024 | Page indiquée | Contenu référencé |
|---|---|---|
| Fascicule des épreuves de spécialité | 13 | Thème de chinois de l’ENS de Lyon |
| Fascicule commun de langues | 8 | Commentaire et traduction, épreuve distincte |
| Rapport de chinois de l’ENS de Lyon | 5 | Rubrique du thème |

Les lignes 2917 et 2895 de `docs/couverture-nationale/collecte-masse/lot-E.tsv` donnent respectivement les empreintes SHA-256 du fascicule de spécialité et du rapport. Aucun PDF retrouvé dans le dépôt ou dans les objets Git locaux ne correspond à ces empreintes. La recherche locale n’a livré aucune transcription du passage. Aucun accès réseau n’a été effectué.

## Relecture

| Repère | Constat | Gravité | Traitement |
|---|---|---|---|
| Q1 — Thème | La consigne, les limites de l’extrait et le texte à traduire sont absents. | Bloquante | Écarter la phrase de provenance et signaler l’absence de traduction dans les deux versions. |

Q1 sert de repère éditorial pour la tâche de traduction. La notice ne donne aucune numérotation officielle. Les exemples autour de 读 illustrent des points de grammaire indépendants du sujet. Aucun choix de traduction n’a pu être vérifié sur l’original et aucune appréciation n’est attribuée au jury.

## Pour achever le corrigé

Il faut une reproduction lisible de la page 13 ou sa transcription fidèle, avec la consigne, les alinéas et les éventuelles notes. Il restera à traduire tout le passage, à confronter chaque proposition au français et à reprendre la même traduction dans les deux versions. Les indications du guidé pourront alors porter sur les difficultés propres à l’extrait.
