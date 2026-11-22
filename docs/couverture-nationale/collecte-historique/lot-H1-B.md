# Lot H1-B — enseignement professionnel, sessions 2000–2014 (collecte du 22 novembre 2026)

Sortie : `lot-H1-B.tsv` (1 516 lignes). Aucun corrigé rédigé, aucun PDF committé.

## Périmètre réellement couvert

**Agriculture (DGER) : couvert via chlorofil.fr**, page officielle
`https://chlorofil.fr/diplomes-et-ressources-pour-lenseignement/examens/annales`. Même méthode que
le lot B 2015–2026 : une requête de recherche par diplôme (117 options), 1,2 s d'écart,
`robots.txt` respecté, aucun contournement. La page ne liste **rien avant la session 2011** :
les sessions 2011 à 2014 donnent 1 480 PDF distincts (2011 : 246, 2012 : 435, 2013 : 383,
2014 : 416 ; zones fusionnées dans `zone`).

**Éducation nationale (BTS, bac pro, CAP, BP, BMA/BNMA, CS/MC) via la BNSEEP : non couvert.**
`bnseep.eduscol.education.fr` répond HTTP 503, `eduscol.education.gouv.fr` HTTP 403 (défi
Cloudflare) → `bloque`, une ligne agrégée 2000-2014 par famille × (sujet, corrigé, rapport).
L'archive web n'a pas été exploitée : aucune URL officielle de sujet n'a été trouvée pendant ce
travail pour servir de point de départ. Ces lignes disent « non examiné », pas « absent ».

## Comptes par statut

| Statut | Lignes |
|---|---|
| trouve (PDF téléchargé, sha256, pages, page de garde) | 1 480 |
| absent (agriculture : sujets 2000–2010, corrigés, rapports : non listés sur la page) | 18 |
| bloque (BNSEEP/Éduscol) | 18 |

Les 1 480 URL ont été vérifiées par `collecter_manifeste.py` (508 empreintes distinctes : un même
PDF sert plusieurs lignes quand il est commun à plusieurs diplômes). Aucune page de garde lisible
ne contredit l'année de la ligne ; 45 PDF n'ont pas de texte extractible en page 1 (scan) : leur
identité n'est pas confirmée par le contenu.

## Doutes et limites

- Complétude des annexes ou pièces séparées non contrôlée.
- `absent` = « non listé sur cette page », pas « n'existe pas ». Les sessions 2000–2010 des
  diplômes agricoles ne sont pas sur chlorofil ; d'autres sources (archive web) restent à tenter.
- Le libellé de diplôme d'une option peut recouvrir un ancien et un nouveau référentiel.
- Aucun rapprochement avec le dépôt public (`deja_sur_site=non` par défaut).

## À faire

1. Rejouer la BNSEEP quand elle répond, ou trouver une URL officielle ancienne pour l'archive web.
2. Chercher les sujets agricoles 2000–2010 (archive web de chlorofil, anciennes adresses DGER).
3. Ouvrir les 45 PDF sans texte ; rapprocher avec le dépôt public.
