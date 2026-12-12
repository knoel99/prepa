# BEL AL — Version grecque (Lyon) 2023 · Revue

**Correction incomplète. La traduction de Q1 manque en totalité.** Les deux fichiers sont provisoires.

## Vérification de la source

Le fichier `data/sources/annales/bel_al_version-grecque-lyon_2023/sujet.txt` a été lu en entier. Seule pièce du dossier, cette notice JSON de 636 octets répète dans les champs `provenance` et `message` les renseignements sur la série et la durée. Le champ `lien_source` désigne la [page 4 du fascicule de spécialité LC 363](https://www.ens-lyon.fr/sites/default/files/2023-09/Epreuve-de-specialite.pdf#page=4).

Le registre `src/bellecopie/corpus/banques_donnees/bel_2023.py` situe la version grecque page 4, entre la philosophie et la version latine. Il renvoie aussi à la [page 2 du rapport de grec](https://www.ens-lyon.fr/sites/default/files/2023-11/Grec-2023.pdf#page=2). Le fichier `_bel_specialites_al.py` indique que ces références sont enregistrées par lien seul.

L’inventaire `docs/couverture-nationale/collecte-masse/lot-E.tsv` donne les empreintes SHA-256 du fascicule de 20 pages (ligne 2963) et du rapport de 10 pages (ligne 2946). Aucune des deux ne correspond aux PDF contrôlés dans le dépôt, les archives locales ou les objets Git. Les extraits de l’inventaire se limitent aux couvertures. La recherche dans les textes disponibles n’a livré aucune transcription identifiable du passage. Aucun accès réseau n’a été effectué.

## Contrôle des deux versions

| Point vérifié | Gravité | Traitement |
|---|---|---|
| Q1 — Consigne et grec absents | Bloquante | La lacune est signalée dans les deux fichiers. Q1 est un repère éditorial pour la version. La numérotation imprimée reste inconnue. |
| Identification de l’épreuve | Majeure | L’extrait intitulé « Prodige » figure sous l’écrit commun A/L de l’ENS-PSL aux lignes 1558 et 1559 de l’inventaire. La ligne 1645 concerne la filière B/L. Aucun de ces documents ne permet d’identifier l’extrait de spécialité de Lyon. |
| Durée | Importante | Les deux corrigés distinguent les 3 heures imprimées et le passage à 4 heures en 2023. Cette précision vient de la notice. Le rapport lui-même n’a pas été consulté. |

Les deux phrases du rappel de cours viennent de Platon, *Le Banquet*, 215a-b, texte 3 de `data/sources/annales/ens-psl_selection-internationale-lettres_etudes-classiques-la-poesie-chez-platon-oral_2017/sujet.txt`, lignes 62-63 et 72-73. Elles illustrent deux fonctions de l’accusatif. Leur traduction est réservée au guide et ne vaut pas réponse à Q1.

## Pièce nécessaire pour achever la version

Il faut une reproduction lisible de la page 4 ou sa transcription intégrale, avec la consigne, les accents, les esprits, la ponctuation, les éventuelles coupures, les notes et la référence si elle figure sur la page. Il restera à contrôler chaque proposition française sur le grec, à reporter la même traduction intégrale dans les deux corrigés et à adapter les indications aux difficultés du passage.
