# Lot 08 — récupération manuelle (education.gouv.fr)

Date : 22/11/2026 (heure de Paris). Lignes d'origine : 100 ; lignes rendues : 116 (dont 16 lignes de pièces supplémentaires) ; fichiers : 50 dans `fichiers/`.

## Statuts

- absent : 59
- bloque : 1
- incomplet : 4
- non_applicable : 4
- trouve : 48

## Par session

- 2022 : absent 18, trouve 11
- 2021 : absent 41, bloque 1, incomplet 4, non_applicable 4, trouve 37

## Pages consultées

- https://eduscol.education.gouv.fr/5199/annales-des-epreuves-du-baccalaureat-des-voies-generale-et-technologique : lue en direct le 22/11/2026 dans un Chrome ordinaire (liste complète des sujets 2021-2026 incluse dans la page). Une seconde visite, plus tard dans la matinée, a reçu « Attention Required! | Cloudflare » (blocage, pas une case à cocher).
- https://eduscol.education.gouv.fr/5202/preparer-le-diplome-national-du-brevet-dnb-avec-les-sujets-des-annales : bloquée par Cloudflare (« Attention Required! ») depuis cet environnement ; liste des liens lue dans l'instantané https://web.archive.org/web/20261006164411/https://eduscol.education.gouv.fr/5202/preparer-le-diplome-national-du-brevet-dnb-avec-les-sujets-des-annales ; fichiers téléchargés sur eduscol.education.gouv.fr.
- https://www.education.gouv.fr/brevet-bac-et-cap-les-sujets-des-examens-2026-504911 : liste lue dans l'instantané https://web.archive.org/web/20261106043107/https://www.education.gouv.fr/brevet-bac-et-cap-les-sujets-des-examens-2026-504911 (la page s'ouvre aussi en direct dans Chrome) ; fichiers téléchargés sur www.education.gouv.fr/sites/default/files/document/.
- Pages 2022 à 2025 d'education.gouv.fr (instantanés Wayback) : leurs liens sont de la forme /media/NNN/download, refusés par Cloudflare (403 « Attention Required! », même dans Chrome) ; ces pages renvoient elles-mêmes vers les annales eduscol, qui ont servi de source.
- Pages anciennes (instantanés Wayback) : quandjepasselebac.education.fr/bac-2019-tous-les-sujets-tombes-au-bac/, /bac-2018-tous-les-sujets-tombes-au-bac/, /annales-bac/ (sujets 2016-2018) ; leurs fichiers sont sur quandjepasselebac.education.fr, cache.media.education.gouv.fr et eduscol.education.fr/prep-exam, qui répondent tous HTTP 500 ou ne répondent pas le 22/11/2026.

## Vérifications humaines

Aucune case ni captcha rencontré. Les refus Cloudflare rencontrés étaient des blocages (« Attention Required! »), sans vérification proposée : rien n'a été contourné, la Wayback Machine a seulement servi à lire la liste des liens.

## Méthode

- Téléchargement de chaque PDF depuis le serveur officiel, avec curl (identité par défaut), au rythme d'un fichier toutes les 3,5 à 6 secondes ; journal dans `../telechargements.jsonl`.
- Identité contrôlée sur le texte des deux premières pages (pdftotext) : année de session et code du sujet (ex. `26-MATJ1ME1` : 2026, maths jour 1, Métropole). Pour les lignes datées, la date est cherchée dans le PDF ; elle n'y est souvent pas imprimée, ce que signale la remarque.
- Lignes « toutes zones » : sujet(s) de la zone Métropole (jour 1, jour 2, options, pièces), une ligne par fichier ; les autres zones de la même page ne sont pas téléchargées.
- Corrigés officiels : aucune des pages consultées n'en publie ; lignes `absent` avec la page précise.

## Réintégration

Fichier du dépôt concerné : `docs/couverture-nationale/collecte-masse/lot-A.tsv` (toutes les lignes de ce lot ont `lot` = A ; colonnes d'identification inchangées). Lignes ajoutées = pièces supplémentaires, placées juste après leur ligne principale.

```bash
.venv/bin/python -I scripts/collecter_manifeste.py docs/couverture-nationale/collecte-masse/lot-A.tsv \
    --dossier-local ~/recup-manuelle/lot-08 --sans-stockage
python3 scripts/consolider_collecte.py
```

## Reste à faire

Voir le compte rendu général : `../compte-rendu-general.md`.
