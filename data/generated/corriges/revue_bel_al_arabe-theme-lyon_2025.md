# BEL AL — Arabe (thème Lyon) 2025 · Revue

**Corrigé incomplet. Publication à suspendre.** Le passage à traduire manque en totalité. La traduction reste à rédiger dans les deux versions.

## Contrôle de la source

Le fichier `data/sources/annales/bel_al_arabe-theme-lyon_2025/sujet.txt` a été lu en entier. Cette notice JSON de 422 octets renvoie à `251113.pdf#page=12`. Les champs `provenance` et `message` répètent une information sur la couverture. Le répertoire de l’épreuve ne contient aucun autre document.

Le registre `src/bellecopie/corpus/banques_donnees/bel_2025.py` et la fonction `ecrits_de_langues` de `_bel_langues_al.py` permettent de distinguer les trois renvois.

| Document | Page indiquée | Contenu attendu |
|---|---|---|
| Fascicule de spécialité LC 563, `251113.pdf` | 12 | Thème arabe de Lyon |
| Fascicule commun, `Commentaire et traduction.pdf` | 6 | Autre épreuve d’arabe |
| Rapport d’arabe 2025 | 4 | Rubrique consacrée au thème |

L’inventaire `docs/couverture-nationale/collecte-masse/lot-E.tsv` fournit un extrait de la couverture du fascicule à la ligne 2870 et le titre du rapport à la ligne 2842. Aucun des PDF examinés dans le dépôt et son historique local ne correspond aux empreintes SHA-256 de ces deux documents. La recherche dans les transcriptions n’a livré aucun extrait identifiable du thème. Aucun accès réseau n’a été effectué.

## Relecture

| Repère | Constat | Gravité | Traitement |
|---|---|---|---|
| Q1 — Thème | La consigne et le passage sont absents. | Bloquante | Signaler la lacune dans les deux versions. Écarter la phrase administrative de la notice. |

Q1 sert de repère éditorial. La numérotation de l’original reste inconnue. Les rappels du guide illustrent le possessif, les valeurs du passé et la négation. Ils ne constituent pas des extraits de l’épreuve. Aucune copie source n’a été retrouvée pour une comparaison et aucune appréciation n’est attribuée au jury.

## Pièce nécessaire

La page 12 de `251113.pdf` ou sa transcription intégrale doit permettre de relever la consigne, les limites du texte, les alinéas, les éventuelles notes et la référence du passage. La relecture devra confronter chaque proposition arabe au français, puis vérifier que le brut et le guidé donnent la même traduction et que les indications portent sur les difficultés du texte.
