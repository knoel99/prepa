# BEL AL — Russe (thème Lyon) 2024 · Revue

**Corrigé incomplet. La traduction russe manque en totalité.** Les deux versions ne peuvent pas être publiées comme corrigés complets de la session.

## Vérification de la source

Lecture intégrale de `data/sources/annales/bel_al_russe-theme-lyon_2024/sujet.txt`. Ce fichier de 452 octets est une notice JSON. Ses champs `provenance` et `message` répètent la même phrase, « La garde de l’épreuve de spécialité nomme l’ENS de Lyon. » Le champ `lien_source` indique la page du fascicule. Le dossier de l’épreuve ne contient aucune reproduction de cette page.

L’entrée « Russe » de `src/bellecopie/corpus/banques_donnees/bel_2024.py` (ligne 130), lue avec la fonction `ecrits_de_langues` de `_bel_langues_al.py`, distingue trois renvois pour la session 2024.

| Document | Page du PDF | Contenu désigné par le registre |
|---|---|---|
| [Épreuves de spécialité](https://www.ens-lyon.fr/sites/default/files/2024-11/Epreuves%20de%20sp%C3%A9cialit%C3%A9.pdf#page=17) | 17 | Thème de russe demandé |
| [Rapport de russe](https://www.ens-lyon.fr/sites/default/files/2024-11/Russe%202024%20OK.pdf#page=12) | 12 | Rubrique consacrée au thème |
| Fascicule commun de langues | 20 | Commentaire et traduction, épreuve distincte |

Le relevé `docs/couverture-nationale/collecte-masse/lot-E.tsv` donne les empreintes SHA-256 du rapport (ligne 2908) et du fascicule de spécialité (ligne 2917). Aucun des PDF examinés dans le dépôt et ses objets Git locaux ne correspond à ces empreintes. La recherche locale n’a fourni ni transcription du passage ni copie source à relire. Les liens ont été relevés sans accès réseau.

## Relecture

| Repère | Constat | Gravité | Décision |
|---|---|---|---|
| Q1 — Thème | La consigne et le texte français sont absents. | Bloquante | Signaler la lacune dans les deux solutions. Écarter la phrase de provenance du texte à traduire. |

Q1 désigne ici la tâche de traduction. La notice ne précise aucune numérotation. La problématique et les rappels du guidé sont généraux. Les exemples sur la lecture d’un livre illustrent la grammaire russe sans préjuger du contenu du thème. Aucune observation n’est attribuée au jury.

## Pièce nécessaire pour terminer

Une reproduction lisible ou une transcription intégrale de la page 17 doit inclure la consigne, les limites du passage, les alinéas, la ponctuation, la référence et les éventuelles notes. Il restera à traduire le passage, à vérifier chaque proposition sur le français, puis à reprendre la même traduction dans les deux versions en adaptant les indications aux difficultés de l’extrait.
