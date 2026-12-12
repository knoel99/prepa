# BEL AL — Version latine (Lyon) 2023 · Revue

## État du corrigé

**Lacune bloquante en Q1. La traduction manque intégralement dans les deux versions.** Le repère Q1 désigne la version dans son ensemble. Aucune numérotation de l’épreuve ne peut être vérifiée sur la notice. Les deux fichiers sont provisoires et ne peuvent être publiés comme un corrigé complet.

## Vérification des sources

Le fichier `data/sources/annales/bel_al_version-latine-lyon_2023/sujet.txt` a été lu en entier. Il s’agit d’une notice JSON de 452 octets. Les champs `provenance` et `message` répètent la même indication administrative. Le champ `lien_source` désigne le fascicule, sans en reproduire la page.

| Repère dans le dépôt | Constat |
|---|---|
| `src/bellecopie/corpus/banques_donnees/bel_2023.py`, lignes 25 à 54 | Le registre situe la version latine [page 5 du sujet](https://www.ens-lyon.fr/sites/default/files/2023-09/Epreuve-de-specialite.pdf#page=5), entre la version grecque et l’étude de texte français. Il renvoie à la [page 2 du rapport de latin](https://www.ens-lyon.fr/sites/default/files/2023-11/Latin-2023.pdf#page=2). |
| `src/bellecopie/corpus/banques_donnees/_bel_specialites_al.py`, lignes 12 à 20 | Le registre classe l’épreuve en `lien_seulement`. |
| `docs/couverture-nationale/collecte-masse/lot-E.tsv`, lignes 2951 et 2963 | L’inventaire donne les empreintes SHA-256 du rapport de latin de 15 pages et du fascicule LC 363 de 20 pages. Les extraits conservés se limitent aux couvertures. |

Aucune des deux empreintes ne correspond aux PDF locaux ni aux fichiers de l’historique Git disponible. La recherche d’une transcription dans le dépôt n’a pas permis de retrouver l’extrait. Aucun lien externe n’a été ouvert.

## Portée de la relecture

Il n’y a pas de copie source à confronter au latin. Les omissions, les contresens et les choix de style restent donc impossibles à évaluer. Les formes de *venire* et les pronoms relatifs du guide sont des exemples de cours. Aucune construction, durée d’épreuve ou appréciation du jury n’est attribuée à la session sur cette base.

Pour achever la correction, il faut la page 5 du fascicule LC 363 ou sa transcription complète, avec la consigne, la ponctuation, les éventuelles coupes et les notes. La relecture devra vérifier la traduction de chaque proposition dans les deux fichiers et rattacher les indications du guide aux difficultés effectives du passage.
