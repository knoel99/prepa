# BEL AL — Explication de documents historiques (Lyon) 2025 · Revue

**Corrigé incomplet. Publication à suspendre.** La consigne et toutes les pièces historiques manquent. Aucune explication du dossier de 2025 n’a pu être rédigée.

## Contrôle de la source

Le fichier `data/sources/annales/bel_al_explication-de-documents-historiques-lyon_2025/sujet.txt` a été lu intégralement. Cette notice JSON de 485 octets est le seul fichier du répertoire de l’épreuve. Les champs `provenance` et `message` répètent la même phrase administrative. Le champ `lien_source` renvoie à `251113.pdf#page=8`.

Le registre `src/bellecopie/corpus/banques_donnees/bel_2025.py` et les fonctions de `_bel_specialites_al.py` et `_bel_langues_al.py` permettent de distinguer les repères suivants.

| Pièce | Repère | Vérification |
|---|---|---|
| Fascicule de spécialité LC 563, `251113.pdf` | Page 8 | Début de la rubrique d’explication de documents historiques. Vérifier la page 9 pour une éventuelle suite. Le thème allemand est référencé page 10. |
| Rapport d’histoire de Lyon, session 2025 | Page 7 | Renvoi à la rubrique de spécialité. Le texte du rapport manque également. |
| Composition d’histoire de la même session | Écrit commun, LCU 561 | Épreuve distincte, à écarter pour cette correction. |

L’inventaire `docs/couverture-nationale/collecte-masse/lot-E.tsv` donne le titre du rapport à la ligne 2853, la référence de la composition commune à la ligne 2866 et un extrait de la couverture du fascicule de spécialité à la ligne 2870. Les empreintes SHA-256 du fascicule et du rapport ne correspondent à aucun des PDF examinés dans le dépôt et son historique local. La recherche dans les transcriptions n’a livré aucun extrait identifiable de l’écrit de spécialité. Aucun accès réseau n’a été effectué.

## Relecture des deux versions

| Point contrôlé | Gravité | Traitement |
|---|---|---|
| Consigne, références, textes et éventuelles illustrations absents | Bloquante | Signaler la lacune dans les deux versions. L’absence du dossier empêche même de déterminer si une figure intervient. |
| Nombre et ordre des pièces et des questions inconnus | Bloquante pour la vérification de couverture | Employer Q1 comme repère éditorial pour l’explication entière. Aucune numérotation officielle n’est attestée. |
| Risque de prendre l’année du concours et le siège de l’école pour le cadre historique | Majeure | Distinguer les données du concours des informations à tirer des pièces. Ne proposer ni thème, ni auteur, ni datation du dossier. |

Le guide contient un exercice de méthode indépendant, expressément séparé du sujet. Les deux extraits se lisent dans `data/sources/annales/ena_interne_droit-public_2018/sujet.txt` aux lignes 106 à 114 et dans `data/sources/annales/ena_troisieme-concours_question-contemporaine_2017/sujet.txt` aux lignes 52 à 66 et 81 à 96. Ils illustrent la comparaison de deux emplois d’une même formule. Aucune de ces pièces n’est attribuée à l’épreuve de Lyon. Aucun avis n’est attribué au jury.

## Éléments nécessaires pour achever la correction

Il faut disposer de la rubrique d’histoire complète à partir de la page 8 du fascicule, ou d’une transcription fidèle avec les consignes, titres, références, coupures, notes et éventuelles légendes. Vérifier la fin du dossier avant d’en arrêter le découpage. Reprendre ensuite l’introduction, l’explication argumentée et la conclusion dans le brut, puis fonder les indications, les rappels et la solution du guide sur les mêmes passages. Contrôler chaque citation et chaque renvoi sur les pièces.
