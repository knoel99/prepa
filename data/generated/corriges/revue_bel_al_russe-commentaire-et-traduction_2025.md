# BEL AL — Russe (commentaire et traduction) 2025 · Revue

**Corrigé incomplet, publication à suspendre.** Les deux réponses dépendent d’un texte absent du dossier. La revue porte sur les pièces disponibles et sur ce qu’elles permettent d’établir. Aucune copie source de cette épreuve n’a été retrouvée.

## Vérification des sources

Le fichier `data/sources/annales/bel_al_russe-commentaire-et-traduction_2025/sujet.txt` a été lu intégralement. Ses 465 octets forment une notice JSON sans texte russe. Les champs `provenance` et `message` répètent la mention des deux ENS sur la garde. Le champ `lien_source` renvoie à la page 20 du fascicule commun. Le répertoire ne contient aucune autre pièce.

Dans `src/bellecopie/corpus/banques_donnees/bel_2025.py`, les lignes 145 à 162 rattachent le russe à ce fascicule. La fonction `ecrits_de_langues` de `_bel_langues_al.py` conserve uniquement les liens et situe le début de la rubrique correspondante page 2 du rapport. Les renvois aux pages 17 du fascicule de spécialité et 13 du rapport concernent le thème.

Le relevé `docs/couverture-nationale/collecte-masse/lot-E.tsv` identifie trois pièces utiles.

| Ligne | Pièce référencée | Contenu effectivement lisible dans le relevé |
|---|---|---|
| 1353 | Sujet de russe A/L en trois pages, `2025_al_russe_traduction_commentaire.pdf` | Mention d’une garde sans texte extractible |
| 2861 | Rapport de russe de l’ENS de Lyon, 15 pages | Titre du rapport |
| 2863 | Fascicule commun LCU 562, 24 pages | Début de la garde, interrompu avant les consignes détaillées |

Les empreintes SHA-256 de ces trois pièces n’ont donné aucune correspondance dans les fichiers PDF du dépôt ni dans les objets Git locaux. La recherche parmi les transcriptions n’a livré aucun passage attribuable à cette épreuve. Aucun lien externe n’a été ouvert.

## Contrôle par exercice

| Repère | Gravité | Constat et traitement |
|---|---|---|
| Q1 — Commentaire | Bloquante | L’extrait et sa référence manquent. Aucune attribution, problématique ou citation n’est avancée. Les rappels sur la voix et le point de vue restent indépendants du sujet. |
| Q2 — Traduction | Bloquante | L’original et les limites de la version manquent. Le libellé commun admet une traduction partielle ou intégrale. Les exemples de datif et d’aspect du guidé illustrent uniquement la grammaire. |

Les repères Q1 et Q2 sont éditoriaux. La numérotation imprimée, les notes et les éventuelles marques typographiques restent à vérifier. La lacune porte sur l’énoncé lui-même. Aucun avis n’est attribué au jury.

## Pièces nécessaires pour achever la correction

Il faut la garde et la rubrique de russe à partir de la page 20 du fascicule LCU 562, ou le sujet séparé de trois pages recensé ligne 1353. Une transcription intégrale doit conserver la référence, les notes, les consignes et toute marque délimitant la version. La relecture pourra alors confronter chaque citation du commentaire à l’extrait et contrôler la traduction du premier au dernier mot demandé.
