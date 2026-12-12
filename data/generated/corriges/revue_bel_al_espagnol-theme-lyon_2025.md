# BEL AL — Espagnol (thème Lyon) 2025 · Revue

**Q1 — Lacune bloquante de la source locale.** La traduction intégrale reste à rédiger. Les deux versions sont incomplètes et ne peuvent être publiées comme corrigés du texte de 2025.

## Vérification des sources

- Le fichier `data/sources/annales/bel_al_espagnol-theme-lyon_2025/sujet.txt` a été lu intégralement. Ses 428 octets forment une notice JSON. Les champs `provenance` et `message` répètent la même phrase, « La garde de l’épreuve de spécialité nomme l’ENS de Lyon. » Le champ `lien_source` renvoie à `251113.pdf#page=14`. La notice ne contient ni consigne de traduction ni extrait.
- Dans `src/bellecopie/corpus/banques_donnees/`, les fichiers `bel_2025.py` et `_bel_langues_al.py` rattachent au thème espagnol la page 14 du fascicule de spécialité et la page 12 du rapport d’espagnol. La page 10 du fascicule commun relève de l’épreuve distincte de commentaire et traduction.
- L’inventaire `docs/couverture-nationale/collecte-masse/lot-E.tsv` identifie le fascicule LC 563 à la ligne 2870 et le rapport à la ligne 2850. Il en conserve des éléments de couverture. Aucune des deux empreintes SHA-256 ne correspond à un PDF trouvé sous `data/`. La recherche locale n’a livré aucune transcription du passage.

## Portée de la relecture

Le repère Q1 désigne le travail de traduction dans les deux fichiers. La notice ne fournit aucune numérotation officielle. Aucune copie source n’était disponible pour relever des erreurs de traduction. Les exemples du guidé illustrent la grammaire espagnole et ne sont attribués ni au texte ni au jury.

Pour achever la correction, il faut la page 14 de `251113.pdf` ou une transcription intégrale avec la consigne, les bornes de l’extrait et les éventuelles notes. La relecture devra alors confronter chaque segment français à sa traduction et vérifier que les deux versions donnent le même texte espagnol.
