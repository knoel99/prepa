# BEL AL — Version latine (Lyon) 2024 · Revue

**Corrigé incomplet. Publication à suspendre.** L’intégralité du passage latin manque. Aucune traduction de la session 2024 n’a pu être établie ou relue.

## Vérification des sources

Le fichier `data/sources/annales/bel_al_version-latine-lyon_2024/sujet.txt` a été lu en entier. Il contient une notice JSON de 467 octets. Les champs `provenance` et `message` répètent la même phrase administrative, reprise à l’identique dans les deux corrigés. Le champ `lien_source` désigne la [page 3 des épreuves de spécialité de l’ENS de Lyon](https://www.ens-lyon.fr/sites/default/files/2024-11/Epreuves%20de%20sp%C3%A9cialit%C3%A9.pdf#page=3).

Dans `src/bellecopie/corpus/banques_donnees/bel_2024.py`, les lignes 135 à 157 confirment la page 3 pour le latin, la page 4 pour le grec et le renvoi à la [page 2 du rapport de latin](https://www.ens-lyon.fr/sites/default/files/2024-11/Latin%202024.pdf#page=2). Dans le même répertoire, `_bel_specialites_al.py` enregistre ces épreuves avec `lien_seulement=True`.

Les empreintes SHA-256 du recueil et du rapport figurent dans `docs/couverture-nationale/collecte-masse/lot-E.tsv`, respectivement aux lignes 2917 et 2903. Aucune ne correspond aux PDF retrouvés dans le dépôt et les objets Git locaux. La recherche dans les textes du dépôt et dans le texte extractible des six premières pages des PDF n’a livré aucune transcription identifiable du passage. Les liens ci-dessus proviennent des fichiers locaux. Aucun accès réseau n’a été effectué.

## Contrôle de la version

| Repère | Difficulté et gravité | Traitement |
|---|---|---|
| Q1, traduction intégrale | Lacune bloquante de la source. La consigne exacte, les limites de l’extrait et le texte latin sont inconnus. | Les deux corrigés signalent cette absence. Q1 sert de repère éditorial à l’exercice de version. La problématique est générale. |
| Identification du texte | Risque majeur de confusion entre les deux filières. | L’empreinte du PDF local `bel_bl_version-latine_2024/sujet.pdf` correspond à la ligne 1503 de l’inventaire, qui le rattache à la B/L. Ce passage a été écarté. |
| Rappels du guidé | Risque d’attribuer au sujet des constructions non attestées. | Le guidé distingue les exemples de grammaire de l’extrait manquant. Aucune observation n’est attribuée au jury. |

## Pièce nécessaire

La page 3 du recueil, ou sa transcription intégrale avec la consigne et les notes éventuelles, permettra de vérifier les bornes du passage, de rédiger la traduction suivie et d’expliquer les choix de traduction sur les formes effectivement présentes.
