# BEL AL — Espagnol (thème Lyon) 2023 · Revue

**Publication à suspendre.** La source présente une lacune bloquante en Q1. Le passage français manque intégralement et aucune traduction de la session 2023 ne peut être vérifiée.

## Vérification de la source

Le fichier `data/sources/annales/bel_al_espagnol-theme-lyon_2023/sujet.txt`, lu en entier, est une notice JSON de 443 octets. C’est le seul fichier du dossier. Les champs `provenance` et `message` répètent « La garde de l’épreuve de spécialité nomme l’ENS de Lyon. » Le champ `lien_source` désigne la [page 13 du fascicule de spécialité](https://www.ens-lyon.fr/sites/default/files/2023-09/Epreuve-de-specialite.pdf#page=13).

Le registre `src/bellecopie/corpus/banques_donnees/bel_2023.py` et la fonction `ecrits_de_langues` de `_bel_langues_al.py` distinguent les trois références suivantes.

| Document | Page du PDF | Contenu référencé |
|---|---|---|
| `Epreuve-de-specialite.pdf` | 13 | Thème d’espagnol de l’ENS de Lyon |
| `Espagnol-2023.pdf` | 13 | Rubrique du rapport du jury consacrée au thème |
| `Commentaire-d-un-texte-en-LVE.pdf` | 10 | Épreuve distincte de commentaire et traduction |

L’inventaire `docs/couverture-nationale/collecte-masse/lot-E.tsv` donne les empreintes SHA-256 du fascicule LC 363 et du rapport d’espagnol aux lignes 2963 et 2944. Les extraits de l’inventaire se limitent aux couvertures. Aucune des deux empreintes ne correspond aux PDF du dépôt ni aux fichiers de l’historique Git local. La recherche d’une transcription n’a pas permis de retrouver le passage. Aucun lien externe n’a été consulté.

## Relecture des deux versions

Q1 sert de repère éditorial pour le thème. La notice ne donne aucune numérotation imprimée. Le brut et le guidé signalent la lacune et écartent la phrase de provenance. Le guidé distingue les rappels de grammaire du contenu de l’épreuve. Aucune traduction ni remarque n’est attribuée au jury.

## Pièce nécessaire pour terminer la correction

Une reproduction lisible ou une transcription intégrale de la page 13 du fascicule de spécialité doit inclure la consigne, les alinéas, la référence du passage et les notes éventuelles. Il restera à rédiger la traduction, à adapter les indications aux difficultés du texte et à vérifier phrase par phrase la fidélité des deux versions.
