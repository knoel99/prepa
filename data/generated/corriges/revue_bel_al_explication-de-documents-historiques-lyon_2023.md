# BEL AL — Explication de documents historiques (Lyon) 2023 · Revue

**Publication à suspendre.** Les deux versions sont provisoires. Le dossier historique manque en totalité. Il n’y a pas de copie source à relire.

## Contrôle du sujet

Lecture intégrale de `data/sources/annales/bel_al_explication-de-documents-historiques-lyon_2023/sujet.txt`, seul fichier du répertoire. Cette notice JSON de 500 octets donne deux fois la même mention de provenance, dans `provenance` et `message`. Le champ `lien_source` renvoie au fascicule. Aucune consigne d’histoire, référence de document ou reproduction n’y figure.

| Pièce recherchée | Repère vérifié dans le dépôt | Portée de la vérification |
|---|---|---|
| [Épreuve de spécialité LC 363](https://www.ens-lyon.fr/sites/default/files/2023-09/Epreuve-de-specialite.pdf#page=8) | `src/bellecopie/corpus/banques_donnees/bel_2023.py`, lignes 9 à 11 et 56 à 60 | L’histoire est référencée page 8, le thème allemand page 10. Le contenu de la page 9 reste à vérifier. |
| [Rapport d’histoire](https://www.ens-lyon.fr/sites/default/files/2023-11/Histoire-2023.pdf#page=20) | Même registre, ligne 59 | Le renvoi vise la page 20. Aucune remarque n’est attribuée au jury. |
| Inventaire des PDF | `docs/couverture-nationale/collecte-masse/lot-E.tsv`, lignes 2963 et 2948 | Les extraits identifient les couvertures du fascicule de 20 pages et du rapport de 38 pages. Ils ne reproduisent pas les pages recherchées. |

Les empreintes SHA-256 de ces deux PDF n’ont donné aucune correspondance parmi les PDF du dépôt, des archives locales et des objets Git examinés. La recherche d’une transcription n’a pas abouti. Les liens ci-dessus sont repris des fichiers locaux, sans consultation réseau.

## Relecture des versions provisoires

| Point de contrôle | Gravité | Traitement |
|---|---|---|
| Consigne et corpus absents | Bloquante | Le brut s’en tient aux éléments vérifiables. Aucune période, problématique, citation de la session ou figure n’est reconstituée. |
| Confusion avec un autre écrit | Majeure | La composition commune d’histoire LCU 361, inventoriée ligne 2960, est une épreuve distincte. Sa durée et son sujet ne sont pas transposés à la spécialité. |
| Découpage de l’explication | À confirmer | Q1 est un repère éditorial unique dans les deux fichiers. La notice ne permet de connaître ni la numérotation officielle ni le nombre de pièces. |
| Exemple du guidé | Risque de fausse attribution | L’extrait de Monteil est réservé à la méthode et identifié comme extérieur à la session. La référence de l’édition, le rôle de Monfranc et les termes cités ont été vérifiés dans le texte et la note de l’extrait. |

L’exemple provient de `data/sources/annales/ens-psl_selection-internationale-lettres_histoire-monteil-et-lhistoire-des-francais-oral_2018/sujet.txt`. Il ne fournit aucun indice sur le contenu du sujet lyonnais de 2023.

## Pièces nécessaires à la reprise

Il faut la page 8 et la suite éventuelle page 9 du fascicule, avec les intitulés, références, notes, légendes et éventuelles images. Une transcription complète accompagnée des éléments visuels convient aussi. La reprise devra vérifier la consigne et le découpage, rédiger l’explication, puis rattacher chaque indication et chaque interprétation du guidé à un passage identifiable du sujet.
