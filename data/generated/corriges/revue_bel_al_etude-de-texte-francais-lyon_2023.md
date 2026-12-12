# BEL AL — Étude de texte français (Lyon) 2023 · Revue

**Publication à suspendre.** La consigne et le passage littéraire manquent. L’étude de la session 2023 reste intégralement à rédiger. Il s’agit d’une lacune documentaire qui touche toute l’épreuve.

## Contrôle des sources

Le fichier `data/sources/annales/bel_al_etude-de-texte-francais-lyon_2023/sujet.txt` a été lu en entier. Il contient une notice JSON de 470 octets. Les champs `provenance` et `message` répètent « Épreuve de spécialité de l’ENS de Lyon, série Lettres et arts. » Le champ `lien_source` renvoie à la [page 6 du fascicule de spécialité](https://www.ens-lyon.fr/sites/default/files/2023-09/Epreuve-de-specialite.pdf#page=6). Aucun autre fichier n’accompagne cette notice dans le dossier de l’épreuve.

| Référence locale | Élément vérifié |
|---|---|
| `src/bellecopie/corpus/banques_donnees/bel_2023.py`, lignes 50 à 60 | L’étude est indexée page 6, l’explication de documents historiques page 8 et le [rapport de lettres modernes](https://www.ens-lyon.fr/sites/default/files/2023-11/Lettres-Modernes-2023.pdf#page=2) à la page 2 de son propre fichier. Le contenu de la page 7 demeure inconnu. |
| `src/bellecopie/corpus/banques_donnees/_bel_specialites_al.py`, lignes 12 à 21 | Le registre conserve les adresses de ces documents avec `lien_seulement=True`. |
| `docs/couverture-nationale/collecte-masse/lot-E.tsv`, lignes 2952 et 2963 | L’inventaire donne les empreintes du rapport de 11 pages et du fascicule LC 363 de 20 pages. Les extraits enregistrés se limitent aux couvertures. |
| Même inventaire, lignes 1537, 1538 et 2958 | L’option de français de l’ENS de Paris et la composition française commune LCU 371 sont des épreuves distinctes de la spécialité de Lyon. |

Les empreintes SHA-256 du fascicule et du rapport ont été comparées à celles de 2 615 PDF distincts dans les fichiers du dépôt, les archives locales et les objets Git disponibles. Aucune ne correspond. La recherche dans les transcriptions et le texte extractible des premières pages des PDF hors archives n’a pas permis d’identifier une autre version du sujet. Aucun lien distant n’a été ouvert.

## Relecture du brut et du guide

| Périmètre | Gravité et constat | Traitement |
|---|---|---|
| Ensemble de l’étude | Blocage certain. Aucun texte ne permet de contrôler une attribution, une problématique, un découpage ou une citation littéraire de 2023. | Les deux versions annoncent leur caractère incomplet. Elles ne proposent aucune interprétation du texte absent et ne prêtent aucun avis au jury. |
| Numérotation | La consigne originale est inconnue. | Q1 est un repère éditorial pour l’étude entière, conformément au gabarit du français dans `src/bellecopie/redaction.py`. Le nombre de questions imprimées reste à vérifier. |
| Guide | Risque de confusion entre l’exemple de méthode et le passage du concours. | L’exercice de méthode porte sur un sonnet de Du Bellay reproduit dans une annale de 2016. Le guide le distingue explicitement de l’épreuve de 2023. |

Les vers cités pour l’exercice de méthode se lisent dans `data/sources/annales/ens-psl_selection-internationale-lettres_litterature-romain-rolland-et-tolstoi-oral_2016/sujet.txt`, lignes 72 à 92. Le retour à la ligne entre les vers 5 et 6 fonde l’analyse de l’enjambement. Le mot *si* est proposé pour une substitution grammaticale et ne figure pas dans les vers étudiés.

## Pièce nécessaire pour achever le corrigé

Il faut disposer de la page 6 et vérifier la page 7 du fascicule LC 363. Une transcription intégrale doit conserver la consigne, la référence de l’œuvre, les éventuelles notes et coupes, la ponctuation et les divisions en alinéas ou en vers. Il restera à rédiger l’étude selon la consigne exacte, à construire les indications sur les difficultés du passage et à vérifier chaque citation des deux versions.
