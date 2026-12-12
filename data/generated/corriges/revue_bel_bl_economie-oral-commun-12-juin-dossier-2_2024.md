# BEL BL — Économie (oral commun) — 12 juin, dossier 2 2024 · Revue

**Blocage majeur — énoncé absent.** Le brut et le guidé signalent cette lacune. Ils ne peuvent pas être publiés comme corrigés complets du dossier 2. Aucune copie source distincte n’a été retrouvée pour ce tirage.

## Vérification des sources locales

| Pièce | Constat |
|---|---|
| `data/sources/annales/bel_bl_economie-oral-commun-12-juin-dossier-2_2024/sujet.txt`, lu en entier | Le répertoire contient uniquement cette notice JSON. Le champ `lien_officiel` vaut `null`. Les champs `provenance` et `message` signalent la même erreur HTTP 404 pour `bl_sujets_oraux_economie_2_12062024.pdf`. |
| `src/bellecopie/corpus/banques_donnees/bel_oraux_ulm_2024.py`, lignes 154 à 196 | Le registre associe ce nom de fichier à l’oral commun d’économie du 12 juin, dossier 2. Il renvoie au calendrier pour les liens signalés en erreur. |
| `data/sources/annales/bel_bl_economie-oral-commun-10-juin-dossier-2_2024/sujet.pdf`, lignes 714 à 730 | Ce fichier contient le calendrier HTML de l’ENS. Sous la date du 12 juin, le lien « Economie 2 » est distinct du lien « Sociologie 2 ». Le calendrier ne précise aucun thème pour le dossier d’économie. |
| `data/sources/annales/bel_bl_sociologie-oral-commun-12-juin-dossier-2_2024/sujet.txt`, page de garde | « Gens du public » relève de la sociologie. La coïncidence de date et de numéro ne permet pas de reprendre ce dossier en économie. |
| `docs/couverture-nationale/collecte-masse/lot-E.tsv`, ligne 1512 | L’extrait du rapport de Nina Guyon et Mathieu Parenti atteste les durées et le format de l’oral commun. Il ne reproduit pas la question de ce tirage. |

La recherche dans les annales et l’historique local n’a livré aucune autre copie du sujet. Aucun des PDF comparés ne correspond à l’empreinte du rapport indiquée dans l’inventaire. L’erreur HTTP 404 est celle que consigne la notice. Aucune requête réseau n’a été effectuée.

## Portée de la relecture

- **Exposé non traité sur le fond.** Q1 sert de repère éditorial pour la question sur dossier mentionnée dans l’extrait du rapport. Aucun libellé, plan ou résultat n’a été attribué au jury.
- **Documents et figures.** Le sommaire lui-même manque. Le nombre et la nature des pièces, les séries, les axes, les légendes et les valeurs éventuelles sont inconnus. Aucune lecture graphique ni conclusion chiffrée n’est possible.
- **Guidé.** La répartition proposée des 90 minutes de préparation est indicative. Le rappel sur les parts et les effectifs est un calcul général, avec des dénominateurs positifs. Il ne décrit aucun document du tirage.

## Pièce nécessaire pour achever la correction

Il faut retrouver `bl_sujets_oraux_economie_2_12062024.pdf` ou une transcription fidèle comprenant la question, toutes les pages du dossier et, le cas échéant, les tableaux et figures avec leurs sources, unités et notes de lecture.
