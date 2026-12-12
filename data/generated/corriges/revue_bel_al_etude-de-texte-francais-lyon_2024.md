# BEL AL — Étude de texte français (Lyon) 2024 · Revue

**Publication à suspendre.** Le passage et la consigne manquent. Le corrigé brut signale cette lacune et le guide fournit des rappels de cours. L’étude de l’extrait reste intégralement à rédiger.

## Contrôle des sources

Le fichier `data/sources/annales/bel_al_etude-de-texte-francais-lyon_2024/sujet.txt` a été lu en entier. Ses 485 octets contiennent une notice JSON. Le champ `lien_officiel` vaut `null`. Le champ `lien_source` renvoie à la [page 6 du fascicule de spécialité de 2024](https://www.ens-lyon.fr/sites/default/files/2024-11/Epreuves%20de%20sp%C3%A9cialit%C3%A9.pdf#page=6). Les champs `provenance` et `message` reproduisent la même indication administrative.

| Référence dans le dépôt | Résultat du contrôle |
|---|---|
| `src/bellecopie/corpus/banques_donnees/bel_2024.py`, lignes 135 à 169 | L’étude de texte français est indexée page 6 et l’explication de documents historiques page 8. Le [rapport de lettres modernes](https://www.ens-lyon.fr/sites/default/files/2024-11/Lettres%20Modernes%202024.pdf#page=2) est référencé à la page 2. |
| `src/bellecopie/corpus/banques_donnees/_bel_specialites_al.py`, lignes 8 à 23 | Ces épreuves sont enregistrées avec `lien_seulement=True`. |
| `docs/couverture-nationale/collecte-masse/lot-E.tsv`, lignes 2904 et 2917 | L’inventaire donne les empreintes SHA-256 du rapport de 11 pages et du fascicule de 20 pages. Il ne transcrit pas l’énoncé. |

Aucune des deux empreintes ne correspond aux 2 399 PDF distincts vérifiés dans les fichiers du dépôt et les objets Git locaux. La recherche dans les transcriptions et dans le texte extractible des sept premières pages des PDF n’a pas permis de retrouver le sujet. Aucun lien distant n’a été ouvert.

## Relecture des deux versions

| Périmètre | Gravité et certitude | Traitement |
|---|---|---|
| Q1 — Ensemble de l’étude | Blocage certain dans la source fournie | Les deux versions signalent l’absence de l’énoncé. Aucune attribution d’auteur, citation littéraire, problématique ou interprétation du passage n’a été avancée. |
| Q1 — Forme de la réponse | Numérotation officielle inconnue | Le repère Q1 désigne l’étude dans son ensemble selon le gabarit du dépôt pour le français. Les indications et les exemples de langue du guide sont généraux. |

La citation du brut a été contrôlée sur la notice. La recherche locale n’a livré ni copie source de cette épreuve ni texte du rapport de 2024. Aucune appréciation n’est attribuée au jury.

## Éléments nécessaires pour achever le corrigé

Lire la page 6 et contrôler la page 7 avant de fixer les limites de l’extrait. Conserver la consigne, la référence de l’œuvre, les éventuelles coupes et notes, la ponctuation, les alinéas ou les vers. Vérifier ensuite le découpage demandé, rédiger l’étude complète, puis confronter chaque citation et chaque interprétation des deux versions au passage.
