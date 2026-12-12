# BEL AL — Anglais (commentaire et traduction) 2024 · Revue

**État de la relecture — Corrigé incomplet, publication à suspendre.** Les deux exercices restent sans réponse rédigée. Le dépôt ne contient aucune copie source à confronter à l’énoncé.

## Vérification des sources

- Lecture intégrale de `data/sources/annales/bel_al_anglais-commentaire-et-traduction_2024/sujet.txt` (624 octets). Les champs `provenance` et `message` répètent une observation sur les établissements nommés en couverture. Le champ `lien_source` renvoie à la page 4 d’un PDF. La notice ne reproduit ni le texte anglais ni les consignes.
- Dans `src/bellecopie/corpus/banques_donnees/bel_2024.py`, lignes 115 à 123, le fascicule commun place l’anglais page 4 et l’arabe page 6. Les **pages 4 et 5** sont donc celles à vérifier. La page 11 concerne le thème de spécialité dans un autre fascicule.
- Le fichier `src/bellecopie/corpus/banques_donnees/_bel_langues_al.py`, lignes 23 à 35, indique que seuls les liens sont conservés pour l’écrit commun. La rubrique correspondante du rapport d’anglais est référencée à partir de la page 2.
- Le relevé `docs/couverture-nationale/collecte-masse/lot-E.tsv` identifie le rapport d’anglais de 65 pages et le fascicule commun de 24 pages. Les empreintes SHA-256 de ces documents ne correspondent à aucun des PDF retrouvés dans les fichiers du dépôt ou dans son historique Git local. La recherche de transcriptions n’a pas livré le texte. Aucun accès réseau n’a été effectué.

## Contrôle des deux exercices

| Repère | Gravité | Élément manquant | Conséquence pour le corrigé |
|---|---|---|---|
| Q1 — Commentaire en anglais | Bloquante | Extrait intégral, référence et consigne de commentaire | Aucune attribution d’auteur, problématique, citation ou interprétation ne peut être vérifiée. Le guide présente une démarche de lecture. |
| Q2 — Version française | Bloquante | Texte anglais et consigne délimitant la traduction | On ignore où commence et où finit la version. Le guide explique des choix grammaticaux possibles sans présumer des formes présentes dans le passage. |

Les deux corrigés suivent le gabarit des épreuves de langue. Q1 et Q2 sont des repères éditoriaux. La numérotation imprimée, la durée et les éventuelles contraintes de longueur restent à vérifier. Aucun avis n’est attribué au jury.

## Contrôles à reprendre sur l’original

Conserver la référence bibliographique, les alinéas et les éventuelles marques qui délimitent la version lors de la lecture des pages 4 et 5. Vérifier chaque citation du commentaire anglais dans son contexte. Comparer ensuite la version française à la totalité du passage demandé, en contrôlant particulièrement les deux bornes, les référents des pronoms et les changements de voix. Effectuer cette vérification dans le brut et dans le guidé.
