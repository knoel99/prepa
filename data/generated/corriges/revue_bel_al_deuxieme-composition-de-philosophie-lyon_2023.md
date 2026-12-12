# BEL AL — Deuxième composition de philosophie (Lyon) 2023 · Revue

**Publication à suspendre.** Le libellé manque en totalité. La copie et le plan commenté de la session 2023 restent à rédiger.

## Vérification de la source

Le fichier `data/sources/annales/bel_al_deuxieme-composition-de-philosophie-lyon_2023/sujet.txt` a été lu intégralement. Il contient une notice JSON de 498 octets. Les champs `provenance` et `message` répètent « Épreuve de spécialité de l’ENS de Lyon, série Sciences humaines. » Le champ `lien_source` désigne la [page 3 du fascicule de spécialité](https://www.ens-lyon.fr/sites/default/files/2023-09/Epreuve-de-specialite.pdf#page=3). Le répertoire de l’épreuve ne contient que cette notice.

| Pièce du dépôt | Constat |
|---|---|
| `src/bellecopie/corpus/banques_donnees/bel_2023.py`, lignes 25 à 35, et `_bel_specialites_al.py`, lignes 8 à 23 | Le registre référence l’épreuve par lien seul. Il confirme la page 3 pour le sujet et renvoie à la [page 9 du rapport de philosophie](https://www.ens-lyon.fr/sites/default/files/2023-11/Philosophie-2023.pdf#page=9). |
| `docs/couverture-nationale/collecte-masse/lot-E.tsv`, lignes 2963 et 2953 | L’inventaire donne les empreintes du fascicule LC 363 de 20 pages et du rapport de 27 pages. Les extraits se limitent aux couvertures. |
| Même inventaire, lignes 1541, 1542 et 2959 | Le PDF de la composition commune porte le code LCU 372. Ses deux entrées ont la même empreinte. Le libellé cité dans le rapport commun concerne cette autre épreuve. |
| Même inventaire, lignes 1543 et 1544 | L’option écrite de philosophie de l’ENS-PSL est un commentaire de texte répertorié séparément. |

Les empreintes SHA-256 des deux documents recherchés ne correspondent à aucun des PDF contrôlés dans le dépôt et ses objets Git locaux. La recherche dans les transcriptions, les textes de l’historique et le texte extractible des trois premières pages des PDF n’a livré aucun exemplaire identifiable de l’énoncé. Les liens ci-dessus proviennent des fichiers locaux. Aucun accès réseau n’a été effectué.

## Relecture

Aucune copie source n’est disponible. La relecture vérifie ce que les deux fichiers provisoires attribuent à la session 2023.

| Point contrôlé | Gravité | Traitement |
|---|---|---|
| Sujet et consignes absents | Bloquante | Les deux versions signalent la lacune. Aucune durée, problématique ou thèse n’est attribuée à la spécialité. |
| Confusion entre la série et le sujet, ou entre les deux écrits | Majeure | La mention « Sciences humaines » est rattachée à la série. Le libellé du tronc commun est écarté. |
| Portée de l’exemple de cours | Risque de fausse attribution | Le guide distingue l’exercice de méthode de l’épreuve de 2023. L’exemple de la cithare vient d’Aristote, *Éthique à Nicomaque*, II, 1. Le passage figure dans `data/sources/annales/ens-psl_selection-internationale-lettres_philosophie-aristote-et-la-vertu_2022/sujet.txt`. Aucune remarque n’est prêtée au jury. |

## Pièce nécessaire

Une reproduction lisible de la page 3 de `Epreuve-de-specialite.pdf` ou sa transcription intégrale, consigne et ponctuation comprises, permettrait de reprendre la rédaction. Il faudrait alors remplacer les deux versions provisoires, vérifier l’adéquation de chaque argument au libellé et confronter la conclusion à la question posée.
