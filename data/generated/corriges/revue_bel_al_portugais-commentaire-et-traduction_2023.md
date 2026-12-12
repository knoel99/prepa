# BEL AL — Portugais (commentaire et traduction) 2023 · Revue

**Publication à suspendre.** Les deux réponses de la session 2023 restent à rédiger. Aucune copie source de cette épreuve n’a été retrouvée pour relecture. Le contrôle porte sur les pièces disponibles et sur les limites indiquées dans les deux fichiers.

## Vérification de la source

Le fichier `data/sources/annales/bel_al_portugais-commentaire-et-traduction_2023/sujet.txt` a été lu en entier. Il s’agit d’une notice JSON de 473 octets. Les champs `provenance` et `message` répètent « La garde commune nomme l’ENS de Lyon et l’ENS (Paris). » Le champ `lien_source` pointe vers la page 20 du fascicule de langues. La notice ne reproduit aucune ligne de l’extrait.

Dans `src/bellecopie/corpus/banques_donnees/bel_2023.py`, le portugais commence page 20 et le russe page 22. Les **pages 20 et 21** sont donc à vérifier. Le module `_bel_langues_al.py` conserve des liens et situe le début de la rubrique du rapport relative à l’écrit commun à la page 2. La page 16 indiquée pour le portugais appartient au fascicule de spécialité et concerne le thème.

L’inventaire `docs/couverture-nationale/collecte-masse/lot-E.tsv` permet de distinguer trois documents.

| Ligne | Document recensé | Contenu du relevé |
|---|---|---|
| 1607 | ENS-PSL, `2023_bel_sujet_commentaire-dun-texte-en-lve_portugais.pdf`, 2 pages | La mention sur l’extraction de la garde ne donne aucun élément du texte portugais. |
| 2962 | ENS de Lyon, `Commentaire-d-un-texte-en-LVE.pdf`, 24 pages | Le début de la garde précise le code LCU 362 et envisage une traduction partielle ou intégrale. |
| 2955 | ENS de Lyon, `Portugais-2023.pdf`, 8 pages | Le relevé du rapport se limite à son titre. |

L’inventaire donne une empreinte SHA-256 pour chaque document. Aucune des trois empreintes ne correspond aux PDF du dépôt, aux PDF des archives examinées ou aux objets Git locaux. La recherche dans les textes du dépôt n’a pas permis de retrouver une transcription de l’épreuve. Aucun accès réseau n’a été effectué.

## Contrôle des deux versions

| Repère éditorial | Lacune et gravité | Traitement |
|---|---|---|
| Q1 — Commentaire | Lacune bloquante. Le texte, sa référence et la consigne manquent. | La problématique et les citations restent indéterminées. Le guidé illustre en portugais un raisonnement sur le moment d’une découverte, indépendamment de la session. |
| Q2 — Version | Lacune bloquante. L’original et les bornes du passage manquent. | Aucune étendue de traduction n’a été présumée. Le guidé distingue trois emplois de *saber* et explicite l’hypothèse de première personne. |

La numérotation imprimée ne peut pas être vérifiée. Aucun des exemples grammaticaux n’est attribué au sujet. Aucune appréciation n’est prêtée au jury.

## Pièce nécessaire pour terminer

Pour reprendre la rédaction, il faut le sujet séparé de portugais ou la garde et les pages 20 et 21 du fascicule commun. Une transcription doit conserver les consignes, les alinéas, la ponctuation, la référence, les éventuelles notes et les marques de début et de fin de version. Il faudra alors vérifier les citations du commentaire sur l’ensemble de l’extrait et confronter la traduction au passage prescrit, phrase par phrase.
