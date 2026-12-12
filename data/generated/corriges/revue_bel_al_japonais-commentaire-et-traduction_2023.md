# BEL AL — Japonais (commentaire et traduction) 2023 · Revue

**Publication à suspendre.** Les deux réponses manquent faute d’énoncé. Le brut indique ce que les sources permettent d’établir. Le guide propose un travail de langue indépendant de l’extrait. Aucune copie source de cette épreuve n’a été retrouvée pour comparaison.

## Source et périmètre

Le fichier `data/sources/annales/bel_al_japonais-commentaire-et-traduction_2023/sujet.txt` a été lu en entier. Ses 471 octets forment une notice JSON. Les champs `provenance` et `message` répètent « La garde commune nomme l’ENS de Lyon et l’ENS (Paris). » Le champ `lien_source` désigne la page 16 du fascicule. Il n’y a ni transcription ni image du sujet.

Dans `src/bellecopie/corpus/banques_donnees/`, le registre `bel_2023.py` situe le japonais page 16 et le polonais page 18. On en déduit que les pages à vérifier pour le japonais sont les **pages 16 et 17**. Le module `_bel_langues_al.py` enregistre le sujet et le rapport sous forme de liens et renvoie à la page 2 du rapport pour l’écrit.

L’inventaire `docs/couverture-nationale/collecte-masse/lot-E.tsv` donne trois références utiles.

| Ligne | Document recensé | Information disponible |
|---|---|---|
| 1604 | ENS-PSL, `2023_bel_sujet_commentaire-dun-texte-en-lve_japonais.pdf`, 2 pages | Le relevé identifie le sujet séparé de l’écrit. Il ne transcrit aucun passage. |
| 2962 | ENS de Lyon, `Commentaire-d-un-texte-en-LVE.pdf`, 24 pages | Le début de la couverture donne le code LCU 362 et mentionne une traduction partielle ou intégrale. |
| 2950 | ENS de Lyon, `Japonais-2023-V2.pdf`, 3 pages | Seul le titre du rapport est transcrit. Le fichier voisin portant le suffixe `_0` concerne l’oral. |

Aucune des trois empreintes SHA-256 de l’inventaire ne correspond aux PDF retrouvés dans le dépôt ou dans les objets Git locaux. La recherche de transcriptions n’a pas permis de retrouver l’extrait. Aucun lien externe n’a été consulté.

## Relecture des deux versions

| Repère | Lacune | Gravité | Traitement retenu |
|---|---|---|---|
| Q1 — Commentaire | Extrait, référence et consigne absents | Bloquante | Aucune œuvre, problématique ou interprétation attribuée à 2023. Le guide illustre la distinction entre sujet grammatical et agent. |
| Q2 — Traduction | Original et bornes de la version absents | Bloquante | Aucune traduction présentée comme celle du concours. Les formes isolées du guide illustrent la différence entre événement et état résultant. |

Q1 et Q2 sont des repères éditoriaux. La numérotation imprimée reste à confirmer. Aucune recommandation n’est attribuée au jury.

## Éléments nécessaires pour terminer

Il faut le sujet séparé de japonais ou la garde et les pages 16 et 17 du fascicule commun. Une transcription doit conserver les consignes, la référence, les alinéas, la ponctuation, les éventuelles lectures de caractères, les notes et les signes délimitant la version. La relecture finale devra vérifier chaque citation du commentaire dans l’original et contrôler la traduction du premier au dernier mot demandé.
