# BEL AL — Espagnol (commentaire et traduction) 2024 · Revue

**Publication à suspendre.** Le texte espagnol et les consignes manquent. Les deux exercices restent sans réponse rédigée. La relecture porte sur les sources disponibles et sur la méthode proposée dans le guidé.

## Vérification de la source

Le fichier `data/sources/annales/bel_al_espagnol-commentaire-et-traduction_2024/sujet.txt` a été lu en entier. C’est le seul fichier de ce répertoire. Ses 499 octets forment une notice JSON. Les champs `provenance` et `message` contiennent la même phrase, « La garde commune nomme l’ENS de Lyon et l’ENS (Paris). » Le champ `lien_source` désigne la page 10 d’un PDF.

| Référence dans le dépôt | Ce qu’elle permet de vérifier |
|---|---|
| `src/bellecopie/corpus/banques_donnees/bel_2024.py`, lignes 115 à 126 | La rubrique d’espagnol commence page 10 du fascicule commun et l’italien page 12. La page 14 indiquée pour l’espagnol appartient au fascicule de spécialité. |
| `src/bellecopie/corpus/banques_donnees/_bel_langues_al.py` | Le registre conserve les liens de l’écrit commun et renvoie à la page 2 du rapport de langue. Il distingue la version du thème de spécialité. |
| `docs/couverture-nationale/collecte-masse/lot-E.tsv`, lignes 2897 et 2912 | L’inventaire identifie le rapport d’espagnol de 33 pages et le fascicule commun de 24 pages. Il n’en reproduit pas les pages utiles. |

La comparaison des empreintes SHA-256 de ces deux documents avec celles des PDF du dépôt et de l’historique Git local n’a donné aucune correspondance. La recherche dans les transcriptions n’a pas retrouvé le passage. Le PDF d’espagnol B/L 2024 concerne une autre épreuve. Aucun lien externe n’a été consulté.

## État des deux exercices

| Repère | Gravité | Limite et traitement |
|---|---|---|
| Q1 — Commentaire en espagnol | Bloquante | L’extrait, la référence et la consigne manquent. Aucune attribution, citation ou problématique n’a été supposée. Les remarques sur la voix et le point de vue sont des rappels de cours. |
| Q2 — Version française | Bloquante | L’original et les bornes de la version manquent. Les formes verbales et pronominales du guidé sont des exemples de grammaire. Elles ne proviennent pas du sujet. |

Q1 et Q2 suivent l’ordre de l’intitulé à titre de repères éditoriaux. La numérotation imprimée, la durée, les contraintes de longueur et la présence éventuelle de figures ou de notes ne peuvent pas être vérifiées. Aucune appréciation n’est attribuée au jury.

## Éléments nécessaires pour achever la correction

Il faut la garde et les pages 10 et 11 du fascicule commun de 2024, ou une transcription qui conserve les consignes, la référence bibliographique, les alinéas, les notes et les marques typographiques délimitant la version. Le repère de page ne permet pas à lui seul de savoir si la traduction porte sur tout le texte.

La relecture finale devra confronter chaque citation du commentaire espagnol à son contexte, puis contrôler la traduction française du premier au dernier mot demandé. Les deux corrigés devront rendre compte des mêmes choix de personne, de chronologie et de point de vue.
