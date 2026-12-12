# BEL AL — Allemand (thème Lyon) 2023 · Revue

**Corrigé incomplet, publication à suspendre.** Le texte français manque en totalité. Aucune traduction de la session 2023 ne peut être vérifiée ou proposée sur les seules pièces disponibles.

## Vérification du sujet

Le fichier `data/sources/annales/bel_al_allemand-theme-lyon_2023/sujet.txt` a été lu intégralement. C’est une notice JSON de 443 octets. Les champs `provenance` et `message` contiennent la même observation sur la page de garde. Le champ `lien_source` désigne la [page 10 du fascicule de spécialité LC 363](https://www.ens-lyon.fr/sites/default/files/2023-09/Epreuve-de-specialite.pdf#page=10). Cette page manque dans le dossier.

Le registre `src/bellecopie/corpus/banques_donnees/bel_2023.py` et la fonction `ecrits_de_langues` de `_bel_langues_al.py` permettent de distinguer les trois renvois pour l’allemand.

| Document | Page du PDF | Contenu indiqué par le registre |
|---|---|---|
| `Epreuve-de-specialite.pdf` | 10 | Thème de l’ENS de Lyon |
| `Allemand-2023.pdf` | 16 | Début de la rubrique du rapport consacrée au thème |
| `Commentaire-d-un-texte-en-LVE.pdf` | 2 | Épreuve distincte de commentaire et traduction |

L’inventaire `docs/couverture-nationale/collecte-masse/lot-E.tsv` recense le sujet à la ligne 2963 et le rapport à la ligne 2935. Ses extraits se limitent aux couvertures. Les empreintes SHA-256 de ces deux documents ne correspondent à aucun PDF retrouvé dans le dépôt ou ses objets Git locaux. La recherche d’une transcription n’a pas permis de retrouver l’extrait. Aucun lien externe n’a été consulté.

## Relecture

| Repère | Nature et gravité | Traitement |
|---|---|---|
| Q1 — Thème allemand | Lacune bloquante de la source. L’intégralité de la traduction reste à rédiger. | Les deux versions signalent l’absence du passage. La phrase de provenance est exclue du thème. |

Q1 est un repère éditorial pour l’exercice de traduction. La numérotation imprimée reste inconnue. Les exemples du guidé illustrent la grammaire allemande sans attribution au sujet ni au jury. Aucune copie source n’a été retrouvée pour une comparaison phrase par phrase.

## Pièce nécessaire pour achever le corrigé

Il faut la page 10 ou sa transcription complète, avec la consigne, les alinéas, la référence et les notes éventuelles. La relecture devra ensuite confronter chaque phrase allemande au passage français, vérifier les reprises pronominales, les temps et le registre, puis contrôler que la traduction intégrale est identique dans les deux versions.
