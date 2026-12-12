# BEL AL — Portugais (thème Lyon) 2023 · Revue

**Q1 — Lacune bloquante.** Le texte français manque intégralement. Les deux versions restent incomplètes et ne peuvent pas être publiées comme corrigés du thème de 2023.

## Source examinée

Le fichier `data/sources/annales/bel_al_portugais-theme-lyon_2023/sujet.txt`, lu en entier, est une notice JSON de 445 octets. C’est le seul fichier du dossier. Les champs `provenance` et `message` répètent « La garde de l’épreuve de spécialité nomme l’ENS de Lyon. » Le champ `lien_source` renvoie à la page 16 du fascicule de spécialité. La notice ne donne ni les bornes de l’extrait, ni son auteur, ni sa teneur.

## Vérification des références

La ligne consacrée au portugais dans `src/bellecopie/corpus/banques_donnees/bel_2023.py` se lit à l’aide de la fonction `ecrits_de_langues` du fichier voisin `_bel_langues_al.py`. Le registre distingue trois références.

| Document référencé | Page du PDF | Objet |
|---|---|---|
| [Épreuve de spécialité LC 363](https://www.ens-lyon.fr/sites/default/files/2023-09/Epreuve-de-specialite.pdf#page=16) | 16 | Thème de portugais de l’ENS de Lyon |
| [Rapport de portugais 2023](https://www.ens-lyon.fr/sites/default/files/2023-11/Portugais-2023.pdf#page=7) | 7 | Rubrique du rapport relative au thème |
| [Fascicule commun de langues](https://www.ens-lyon.fr/sites/default/files/2023-09/Commentaire-d-un-texte-en-LVE.pdf#page=20) | 20 | Épreuve distincte de commentaire et traduction |

L’inventaire `docs/couverture-nationale/collecte-masse/lot-E.tsv` contient des extraits des couvertures et les empreintes SHA-256 du fascicule de spécialité (ligne 2963) et du rapport (ligne 2955). Aucune des deux empreintes ne correspond aux PDF examinés dans le dépôt ou dans l’historique Git local. La recherche d’une transcription n’a pas permis de retrouver le passage. Les liens ci-dessus proviennent du dépôt et n’ont pas été ouverts.

## Relecture et suite du travail

Q1 est un repère éditorial pour la traduction entière. La numérotation imprimée demeure inconnue. Les deux versions signalent l’absence du texte et écartent la mention de provenance. Les formes du verbe *escrever* illustrent des rappels de cours indépendants du sujet. Aucun propos n’est attribué au jury.

Pour achever la correction, il faut disposer dans le dépôt de la page 16 lisible ou de sa transcription intégrale, avec la consigne, les alinéas, la ponctuation et les notes éventuelles. Il restera à traduire le passage, à fonder les indications sur ses difficultés réelles et à confronter chaque phrase des deux versions au français.
