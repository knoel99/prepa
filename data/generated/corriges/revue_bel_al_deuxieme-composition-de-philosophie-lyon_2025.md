# BEL AL — Deuxième composition de philosophie (Lyon) 2025 · Revue

**Énoncé absent. Corrigé incomplet, publication à suspendre.** Aucune copie de cette épreuve n’a pu être relue. Le contrôle porte sur l’identification de la source et sur les limites des deux fichiers provisoires.

## Vérification de la source

Le fichier `data/sources/annales/bel_al_deuxieme-composition-de-philosophie-lyon_2025/sujet.txt` a été lu intégralement. Cette notice JSON de 483 octets donne un identifiant, des liens et une indication de provenance. Les champs `provenance` et `message` contiennent tous deux « Épreuve de spécialité de l’ENS de Lyon, série Sciences humaines. » Le champ `lien_source` renvoie à `251113.pdf#page=3`. Aucun champ ne reproduit l’énoncé.

| Repère dans le dépôt | Résultat |
|---|---|
| `src/bellecopie/corpus/banques_donnees/bel_2025.py`, lignes 165 à 175, et `_bel_specialites_al.py` | Le registre associe la deuxième composition à la page 3 du fascicule de spécialité et à la page 11 du rapport de philosophie. L’épreuve est référencée par lien seul. |
| `docs/couverture-nationale/collecte-masse/lot-E.tsv`, ligne 2870 | La fiche du fascicule LC 563 donne le nombre de pages (20), l’empreinte du fichier et un extrait de la couverture. Elle s’interrompt avant le texte de l’épreuve. |
| Même inventaire, ligne 2858 | La fiche du rapport de philosophie de Lyon (36 pages) reproduit le titre de couverture. Le contenu de la page 11 manque. |
| Même inventaire, lignes 1290 et 2865 | Les deux entrées portent la même empreinte et le code LCU 572. Le sujet « Tu dois » relève du tronc commun A/L. |

Les empreintes SHA-256 répertoriées pour le fascicule et le rapport ne correspondent à aucun des PDF examinés dans le dépôt et les objets Git locaux. La recherche dans les transcriptions et les premières pages des annales locales n’a fourni aucun autre exemplaire identifiable. Aucun accès réseau n’a été effectué.

## Relecture des deux versions

| Point contrôlé | Gravité | Traitement |
|---|---|---|
| Libellé et consignes de spécialité absents | Bloquante | Lacune indiquée dès le début des deux versions. La problématique, le plan propre au sujet et la copie restent à rédiger. |
| Confusion possible avec le tronc commun | Majeure | Le guide distingue les deux codes d’épreuve pour éviter d’attribuer à la spécialité le libellé ou la durée du tronc commun. |
| Portée des indications | Limite pédagogique | Les rappels sur la preuve et l’objection sont généraux. Le guide ne prête au jury aucune interprétation ni recommandation. |

## Pièce nécessaire

La page 3 de `251113.pdf` ou une transcription intégrale permettra de vérifier le libellé, sa ponctuation, les consignes et les éventuels textes d’accompagnement. Il restera à rédiger la copie et le plan commenté à partir de ces éléments, puis à confronter la conclusion et les références des deux versions au sujet exact.
