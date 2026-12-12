# BEL AL — Japonais (commentaire et traduction) 2024 · Revue

## État du corrigé

**Publication à suspendre.** Le passage japonais et les consignes manquent. Aucun des deux exercices ne dispose d’une réponse rédigée sur l’original. Aucune copie source à relire n’a été retrouvée pour cette épreuve.

## Vérification de la source

Le fichier `data/sources/annales/bel_al_japonais-commentaire-et-traduction_2024/sujet.txt`, lu intégralement, contient une notice JSON de 499 octets. Les champs `provenance` et `message` répètent la même phrase sur les écoles nommées en couverture. Le champ `lien_source` se termine par `#page=14`. Il ne contient aucune transcription.

| Référence dans le dépôt | Constat |
|---|---|
| `src/bellecopie/corpus/banques_donnees/bel_2024.py`, lignes 115 à 131 | Le japonais commence à la page 14 du fascicule commun, le polonais à la page 16. Les pages 14 et 15 sont à contrôler ensemble. |
| `src/bellecopie/corpus/banques_donnees/_bel_langues_al.py`, lignes 23 à 34 | Le registre référence le sujet et la page 2 du rapport avec `lien_seulement=True`. |
| `docs/couverture-nationale/collecte-masse/lot-E.tsv`, ligne 2912 | L’inventaire recense un fascicule de 24 pages et signale une couverture sans texte extractible. Il ne reproduit pas les pages de japonais. |
| Même inventaire, ligne 2902 | Le relevé du rapport de japonais de 2024, long de deux pages, ne transcrit que des éléments de couverture. |

La comparaison des empreintes SHA-256 de l’inventaire avec les PDF du dépôt et de son historique Git local n’a retrouvé ni le fascicule ni le rapport. La recherche dans les fichiers texte n’a fourni aucune transcription du passage. Aucune adresse externe n’a été consultée.

## Relecture par exercice

| Repère | Lacune | Gravité | Traitement retenu |
|---|---|---|---|
| Q1 · Commentaire | Texte, référence et consigne absents | Bloquante | Aucune attribution d’œuvre, citation, problématique ou interprétation propre à la session. Le guide illustre la distinction entre appréciation et information rapportée. |
| Q2 · Traduction | Original et délimitation de la version absents | Bloquante | Aucune traduction attribuée au sujet. Les exemples du guide isolent la source de l’information et la portée de la négation. |

Les repères Q1 et Q2 sont éditoriaux. Le guide distingue explicitement ses exemples grammaticaux du texte du concours. Il n’attribue aucune recommandation au jury.

## Éléments nécessaires pour achever la correction

Il faut la couverture et les pages 14 et 15 du fascicule commun de 2024, ou une transcription conservant consignes, alinéas, référence, notes, éventuelles lectures de kanji et marques délimitant la traduction. La page 16 sert uniquement à situer le début de la langue suivante. L’étendue exacte de la version reste à vérifier sur le sujet.
