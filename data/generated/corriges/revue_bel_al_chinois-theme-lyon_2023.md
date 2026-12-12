# BEL AL — Chinois (thème Lyon) 2023 · Revue

**Corrigé incomplet. Publication à suspendre.** Le texte français manque en totalité. La traduction de la session 2023 reste à rédiger.

## Vérification des sources

Le fichier `data/sources/annales/bel_al_chinois-theme-lyon_2023/sujet.txt` a été lu en entier. Cette notice JSON de 441 octets est le seul fichier du dossier. Les champs `provenance` et `message` répètent la même phrase sur la couverture. Le champ `lien_source` renvoie à la [page 12 du fascicule LC 363](https://www.ens-lyon.fr/sites/default/files/2023-09/Epreuve-de-specialite.pdf#page=12).

Le registre `src/bellecopie/corpus/banques_donnees/bel_2023.py` (lignes 6 à 14) et la fonction `ecrits_de_langues` de `_bel_langues_al.py` permettent de distinguer trois documents.

| Document | Page du PDF | Contenu indiqué par le registre |
|---|---|---|
| `Epreuve-de-specialite.pdf` | 12 | Thème chinois de l’ENS de Lyon |
| `Chinois-2023.pdf` | 5 | Rubrique du rapport relative au thème |
| `Commentaire-d-un-texte-en-LVE.pdf` | 8 | Épreuve distincte de commentaire et traduction |

L’inventaire `docs/couverture-nationale/collecte-masse/lot-E.tsv` recense le sujet à la ligne 2963 et le rapport à la ligne 2943. Les extraits se limitent aux couvertures. Aucune des deux empreintes SHA-256 ne correspond aux PDF du dépôt ou aux fichiers de l’historique Git local. La recherche dans les textes disponibles n’a livré aucune transcription identifiable du thème. Aucun lien externe n’a été consulté.

## Relecture des deux versions

| Repère | Nature et gravité | Traitement |
|---|---|---|
| Q1 — Traduction | Lacune bloquante de la source | Les deux versions signalent l’absence de la consigne et du passage. La phrase sur la couverture est écartée. |
| Guide — Rappels de cours | Risque de confusion avec le texte du concours | Les exemples de grammaire sont signalés comme indépendants du sujet. Aucune formulation n’est attribuée au jury. |

Q1 sert de repère pour l’exercice de thème. La numérotation imprimée reste inconnue. Aucune copie source n’a été retrouvée pour une comparaison.

## Pièce nécessaire

Il faut une reproduction lisible ou une transcription intégrale de la page 12, avec la consigne, les alinéas et les éventuelles notes. Il restera à confronter la traduction à chaque proposition française, à adapter les indications aux difficultés du passage et à vérifier que les deux versions donnent la même traduction intégrale.
