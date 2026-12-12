# BEL BL — Économie (oral commun) — 12 juin, dossier 3 2024 · Revue

**Statut — Corrigé de fond bloqué par l’absence de l’énoncé et des documents.** Les deux versions sont provisoires. Elles ne constituent pas une correction complète de ce tirage.

## Vérification des sources du dépôt

| Pièce consultée | Ce qu’elle établit |
|---|---|
| `data/sources/annales/bel_bl_economie-oral-commun-12-juin-dossier-3_2024/sujet.txt`, lu intégralement | La notice JSON identifie le tirage. Le champ `lien_officiel` vaut `null`. Les champs `provenance` et `message` signalent la même erreur HTTP 404 pour `bl_sujets_oraux_economie_3_12062024.pdf`. Le répertoire ne contient aucune autre pièce. |
| `data/sources/annales/bel_bl_economie-oral-commun-10-juin-dossier-2_2024/sujet.pdf`, lignes 706 et 714 à 728 | Malgré son extension, ce fichier contient le calendrier en HTML. Sous le 12 juin, « Economie 3 » renvoie au nom de fichier attendu. Le dossier 3 d’économie du 11 juin et le dossier 3 de sociologie du 12 juin ont chacun leur propre lien. |
| `src/bellecopie/corpus/banques_donnees/bel_oraux_ulm_2024.py`, lignes 154 à 196 | Le registre rattache ce tirage aux liens signalés en erreur et conserve le calendrier comme source. Le code 404 est celui consigné dans le dépôt. Aucune vérification réseau n’a été effectuée. |
| `docs/couverture-nationale/collecte-masse/lot-E.tsv`, ligne 1512 | L’extrait du rapport de Nina Guyon et Mathieu Parenti sur l’oral commun d’économie de 2024 atteste le format, les 90 minutes de préparation et la répartition des 30 minutes de passage. Il ne précise pas le thème du dossier 3. |

## Portée de la relecture

- **Lacune majeure sur l’ensemble du sujet.** Aucun libellé, sommaire, extrait, tableau ou graphique ne figure dans la notice. On ignore jusqu’au nombre de documents. Il est donc impossible de déduire une problématique, une réponse chiffrée ou une lecture de figure. Le nombre de questions éventuellement non traitées est indéterminable.
- **Risque de confusion entre tirages.** Le numéro du calendrier n’est pas un numéro de question. Aucune numérotation fictive n’a été ajoutée. Aucune pièce d’une autre séance ou d’une autre discipline n’a été utilisée pour construire une réponse économique.
- **Contenu vérifiable.** Le brut expose les limites de la source. Le guidé distingue les durées attestées de la répartition conseillée du travail. Le rappel sur l’effet de composition est un exercice de méthode indépendant. La différence de moyennes pondérées est calculée à taux de groupe constants. Aucun thème ni résultat de cet exercice n’est attribué au tirage.

## Complément indispensable

Pour achever les deux corrigés, il faut disposer dans le dépôt du PDF `bl_sujets_oraux_economie_3_12062024.pdf` ou d’une transcription intégrale permettant de lire le libellé, les textes et les éventuels tableaux et figures avec leurs unités, légendes, sources et notes. La couverture et l’exactitude des réponses devront alors être vérifiées pièce par pièce.
