# BEL AL — Russe (thème Lyon) 2023 · Revue

**Publication à suspendre.** Le passage français manque en totalité. Les deux versions sont incomplètes et ne contiennent aucune traduction du thème de 2023.

## Vérification de la source

Le fichier `data/sources/annales/bel_al_russe-theme-lyon_2023/sujet.txt` a été lu en entier. Seul fichier du dossier, il contient une notice JSON de 437 octets. Les champs `provenance` et `message` répètent « La garde de l’épreuve de spécialité nomme l’ENS de Lyon. » Le champ `lien_source` désigne la page 17.

L’entrée « Russe » de `src/bellecopie/corpus/banques_donnees/bel_2023.py` (lignes 6 à 21), lue avec la fonction `ecrits_de_langues` de `_bel_langues_al.py`, distingue trois renvois.

| Document | Page du PDF | Contenu indiqué par le registre |
|---|---|---|
| [Épreuve de spécialité LC 363](https://www.ens-lyon.fr/sites/default/files/2023-09/Epreuve-de-specialite.pdf#page=17) | 17 | Thème de russe de l’ENS de Lyon |
| [Rapport de russe 2023](https://www.ens-lyon.fr/sites/default/files/2023-11/Russe-2023.pdf#page=11) | 11 | Début de la rubrique consacrée au thème |
| `Commentaire-d-un-texte-en-LVE.pdf` | 22 | Épreuve distincte de commentaire et traduction |

L’inventaire `docs/couverture-nationale/collecte-masse/lot-E.tsv` donne les empreintes SHA-256 du rapport et du fascicule aux lignes 2956 et 2963. Aucune ne correspond aux PDF examinés dans le dépôt ni aux fichiers de l’historique Git local. Les liens ont été relevés sans accès réseau.

La recherche dans les annales a retrouvé une rubrique « THÈME RUSSE » dans `data/sources/annales/bel_al_version-latine-lyon_2022/sujet.txt`. L’empreinte du PDF associé correspond à la ligne 3008 du même inventaire. Il s’agit du fascicule LC 163 de **2022**. Le passage de Marguerite Duras et les consignes de cette session ont été écartés.

## Relecture des deux versions

| Repère | Nature et gravité | Traitement |
|---|---|---|
| Q1 — Traduction | Lacune bloquante de la source | Signaler dans les deux solutions l’absence du texte et de la consigne. Exclure la phrase de provenance. |
| Q1 — Rappels de cours | Risque de confusion avec le passage du concours | Présenter les exemples de grammaire russe séparément et préciser leur indépendance à l’égard du sujet. |

Q1 sert de repère éditorial pour l’ensemble du thème. La notice ne permet pas de vérifier la numérotation imprimée. Aucune copie source n’a été retrouvée pour une comparaison. Aucun conseil n’est attribué au jury.

## Pièce nécessaire pour achever le corrigé

Il faut une reproduction lisible ou une transcription intégrale de la page 17 du fascicule LC 363, avec la consigne, les limites du passage, les alinéas, la ponctuation, la référence et les notes éventuelles. Il restera à traduire l’extrait en continu, à vérifier chaque proposition sur le français et à reprendre la même traduction dans les deux versions, avec des indications adaptées aux difficultés du texte.
