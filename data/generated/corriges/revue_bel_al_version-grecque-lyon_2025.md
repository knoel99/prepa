# BEL AL — Version grecque (Lyon) 2025 · Revue

**Corrigé incomplet.** La lacune concerne l’intégralité du passage à traduire. Aucune traduction de la session 2025 ne peut être validée sur les pièces disponibles.

## Vérification de la source

Le fichier `data/sources/annales/bel_al_version-grecque-lyon_2025/sujet.txt` a été lu en entier. C’est une notice JSON de 439 octets. Ses champs `provenance` et `message` répètent la même phrase sur l’épreuve de spécialité. Le champ `lien_source` désigne la [page 5 de 251113.pdf](https://www.ens-lyon.fr/sites/default/files/2025-09/251113.pdf#page=5). Le dossier de l’épreuve contient uniquement cette notice.

Le registre `src/bellecopie/corpus/banques_donnees/bel_2025.py` situe la version latine page 4, la version grecque page 5 et l’étude de texte français page 6. Il renvoie séparément à la page 2 du rapport de grec. Le fichier `_bel_specialites_al.py` enregistre ces épreuves avec `lien_seulement=True`.

L’inventaire `docs/couverture-nationale/collecte-masse/lot-E.tsv` conserve les empreintes SHA-256 du rapport de grec (ligne 2852) et du fascicule LC 563 (ligne 2870). Aucun PDF retrouvé dans le dépôt ou son historique local ne correspond à ces empreintes. Les extraits de couverture de l’inventaire ne reproduisent pas le passage grec. Aucun document distant n’a été consulté.

## Contrôle du fond

| Point examiné | Gravité | Décision |
|---|---|---|
| Q1 — Texte grec absent | Bloquante | Signaler la limite dans les deux versions. L’auteur, l’œuvre, les bornes du passage et les choix de traduction restent indéterminés. |
| Risque de confusion avec la filière B/L | Majeure | Écarter le dialogue de Lucien « Zeus indulgent, mais rusé ». L’empreinte du PDF de `bel_bl_version-grecque_2025` correspond à l’entrée B/L de la ligne 1388 de l’inventaire, malgré la mention « Sujet commun ENS Ulm - Lyon » en couverture. |

Le repère Q1 désigne la version dans les deux fichiers. La notice ne permet pas d’attester une numérotation imprimée. Le guidé distingue les exemples de grammaire du passage manquant. Aucune copie source n’est disponible pour relever des erreurs de traduction et aucune observation n’est attribuée au jury.

## Pour achever la correction

Il faut la page 5 complète ou une transcription fidèle avec la consigne, les accents, les esprits, la ponctuation, les éventuelles coupures, les notes et la référence si elle figure sur la page. Vérifier les bornes de l’extrait, confronter chaque proposition française au grec, puis relire la traduction en continu. Reprendre la même traduction dans le brut et le guidé et adapter les indications aux difficultés observées.
