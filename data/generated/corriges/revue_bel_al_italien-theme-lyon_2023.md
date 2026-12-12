# BEL AL — Italien (thème Lyon) 2023 · Revue

**Corrigé incomplet. Publication à suspendre.** La consigne et l’intégralité du passage français manquent. La traduction italienne reste à rédiger.

## Contrôle de la source

Le fichier `data/sources/annales/bel_al_italien-theme-lyon_2023/sujet.txt` a été lu en entier. Cette notice JSON de 441 octets est le seul fichier du dossier. Les champs `provenance` et `message` répètent la phrase « La garde de l’épreuve de spécialité nomme l’ENS de Lyon. » Le champ `lien_source` désigne la [page 14 du fascicule de spécialité](https://www.ens-lyon.fr/sites/default/files/2023-09/Epreuve-de-specialite.pdf#page=14).

Le registre `src/bellecopie/corpus/banques_donnees/bel_2023.py` (lignes 8, 9 et 17) et la fonction `ecrits_de_langues` de `_bel_langues_al.py` permettent de distinguer les deux pages 14 et la rubrique du rapport.

| Document référencé | Page du PDF | Contenu indiqué par le registre |
|---|---|---|
| `Epreuve-de-specialite.pdf` (LC 363) | 14 | Thème d’italien de l’ENS de Lyon |
| `Commentaire-d-un-texte-en-LVE.pdf` | 14 | Commentaire et traduction, épreuve distincte |
| `Italien-2023.pdf` | 7 | Début de la rubrique du rapport consacrée au thème |

L’inventaire `docs/couverture-nationale/collecte-masse/lot-E.tsv` recense le fascicule de spécialité à la ligne 2963 et le rapport d’italien à la ligne 2949. Ses extraits se limitent aux couvertures. Aucune des deux empreintes SHA-256 ne correspond aux PDF du dépôt ni aux fichiers de l’historique Git local. La recherche dans les textes disponibles n’a livré aucune transcription identifiable de l’extrait. Aucun lien distant n’a été consulté.

## Relecture des deux versions

| Repère | Constat | Gravité et traitement |
|---|---|---|
| Q1 — Traduction | Le passage et ses limites sont absents. | Lacune bloquante signalée dans les deux solutions. La mention de provenance est exclue de la traduction. |
| Q1 — Guidé | Les difficultés propres à l’extrait restent inconnues. | Les deux exemples de grammaire sont explicitement indépendants du sujet. Aucune appréciation n’est attribuée au jury. |

Q1 sert de repère éditorial pour la tâche de traduction. La notice ne donne aucune numérotation. Aucune copie source de cette épreuve n’a été retrouvée pour une comparaison.

## Pièce nécessaire pour terminer

Il faut une reproduction lisible ou une transcription intégrale de la page 14 du fascicule de spécialité, avec la consigne, les alinéas, la référence et les éventuelles notes. Il restera à confronter chaque phrase italienne à l’original, à vérifier que les deux versions proposent la même traduction intégrale et à adapter les indications aux difficultés du passage.
