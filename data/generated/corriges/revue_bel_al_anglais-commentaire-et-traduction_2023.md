# BEL AL — Anglais (commentaire et traduction) 2023 · Revue

**État — Corrigé incomplet, publication à suspendre.** Le texte anglais et les consignes manquent pour les deux exercices. Aucune copie source de cette épreuve n’a été retrouvée dans le dépôt.

## Vérification des pièces locales

Lecture intégrale de `data/sources/annales/bel_al_anglais-commentaire-et-traduction_2023/sujet.txt` (596 octets). Le fichier contient une notice JSON. Les champs `provenance` et `message` répètent la même observation sur les écoles nommées en couverture. Le champ `lien_source` renvoie à la page 4 du fascicule commun.

Dans `src/bellecopie/corpus/banques_donnees/bel_2023.py`, lignes 6 à 13, l’anglais débute page 4 et l’arabe page 6. Les pages à examiner pour l’anglais sont donc les **pages 4 et 5**. Le renvoi à la page 11 concerne le thème de spécialité dans un autre fascicule. Le fichier `_bel_langues_al.py` du même répertoire, lignes 23 à 35, confirme que le registre conserve les liens seuls et situe la rubrique du rapport de l’écrit commun à partir de la page 2.

Le relevé `docs/couverture-nationale/collecte-masse/lot-E.tsv` permet d’identifier trois documents.

| Ligne | Document | Contenu disponible dans le relevé |
|---|---|---|
| 2962 | Fascicule commun de l’ENS de Lyon, 24 pages | Début de la couverture, code LCU 362 et intitulé commun |
| 1575 | Sujet d’anglais de l’ENS-PSL, 2 pages | Référence du fichier `2023_bel_sujet_commentaire-dun-texte-en-lve_anglais.pdf`, sans transcription |
| 2936 | Rapport d’anglais de l’ENS de Lyon, 54 pages | Titre du rapport et session |

Aucune des trois empreintes SHA-256 consignées dans ce relevé ne correspond aux PDF trouvés dans le dépôt ou aux objets de son historique Git local. La recherche dans les fichiers texte n’a livré aucune transcription de la section anglaise. Aucun accès réseau n’a été effectué.

## Relecture par exercice

| Repère | Gravité | Constat et traitement |
|---|---|---|
| Q1 — Commentaire en anglais | Bloquante | Sans l’extrait et sa référence, aucune problématique ni analyse de détail ne peut être étayée. Le guide propose une démarche pour distinguer voix, point de vue et jugement. |
| Q2 — Version française | Bloquante | L’intitulé commun laisse indéterminée l’étendue de la traduction. Le texte à traduire manque entièrement. Les exemples grammaticaux du guide sont signalés comme extérieurs au sujet. |

Les deux fichiers suivent le gabarit des épreuves de langue. Q1 et Q2 reprennent l’ordre de l’intitulé à titre éditorial. La numérotation originale, la durée et les éventuelles contraintes de longueur restent à vérifier. Aucun avis n’est attribué au jury.

## Éléments nécessaires pour achever la correction

Les deux pages d’anglais ou leur transcription fidèle doivent comprendre la référence bibliographique, les consignes et les marques qui délimitent la traduction. Conserver les alinéas et les éventuels numéros de ligne. Une fois les deux solutions rédigées, contrôler les citations anglaises dans leur contexte et confronter la version au passage demandé, proposition par proposition, dans le brut comme dans le guidé.
