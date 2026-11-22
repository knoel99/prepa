# Lot B — enseignement professionnel (collecte du 21 novembre 2026)

Sortie : `lot-B.tsv` (4 466 lignes). Aucun corrigé rédigé, aucun PDF committé.

## Périmètre réellement couvert

**Agriculture (DGER) : couvert via chlorofil.fr**, page officielle
`https://chlorofil.fr/diplomes-et-ressources-pour-lenseignement/examens/annales`. Sa recherche
par diplôme (117 options : bac pro 31, BTSA 25, BEPA 35, CAPa 21, BTA 3, bac techno 2) a été
interrogée une fois par option, sessions 2015–2026. Choix : la recherche est un filtre public
sans accès conditionné (ni connexion, ni captcha, ni paywall) ; je l'ai utilisée comme navigation
normale, à 1,2 s d'écart par requête, `robots.txt` respecté (seul `/typo3/` est interdit).
Résultat : 8 378 résultats bruts, 1 426 PDF distincts, regroupés en 4 440 lignes
(diplôme × épreuve × session × PDF, zones fusionnées dans `zone`).

**Éducation nationale (BTS, bac pro, CAP, BP, BMA, CS/MC) via la BNSEEP : non couvert.**
- `eduscol.education.gouv.fr` et `education.gouv.fr` : HTTP 403, défi Cloudflare → `bloque`.
- `bnseep.eduscol.education.fr` : HTTP 503 (nginx) à trois essais espacés → `bloque`.
- `reseau-canope.fr/bnseep/` : redirection vers un CAS, puis 404.
Aucun contournement. Une recherche web montre que les PDF existent sous
`bnseep.eduscol.education.fr/ressources/examens/sujets/<aa>/…` ; je ne m'en sers pas comme source.
Les 15 lignes agrégées `2015-2026` (cinq familles × sujet, corrigé, rapport) disent donc
« non examiné », pas « absent ». La liste « 30 BTS + 30 bacs pro » n'a pas pu être établie.

## Comptes par statut

| Statut | Lignes |
|---|---|
| trouve (page de garde lue avec pypdf, sha256, pages) | 456 |
| trouve_non_verifie | 3 984 |
| bloque (BNSEEP/Éduscol) | 15 |
| absent (corrigé, rapport agricoles) | 12 |

Vérification : 200 PDF sur 1 426 tirés au hasard (14 %, au-dessus du 1/10 requis), téléchargés
dans des dossiers neufs hors dépôt, lus avec `python -I`. Les 200 ont répondu. Dans 36 PDF
(dont plusieurs sujets 2024–2026), la première page n'a pas de texte extractible : leurs lignes
sont `trouve_non_verifie`, avec sha256 et pages mais sans confirmation par le contenu.
Aucune incohérence d'année n'a été constatée sur les pages de garde lisibles.

## Doutes et limites

- `completude` n'est donnée que pour les PDF vérifiés. Les annexes ou documents ressources
  distincts d'un sujet n'ont pas été recherchés.
- La session `juin`/`sept` vient du libellé de la page ; les sessions de remplacement ou
  d'autres dates éventuelles ne sont pas distinguées.
- `deja_sur_site=oui` seulement pour BTSA Traitement de données 2025 (`2025-BTS103-NOR-ME-RE-MA.pdf`,
  registre et dépôt public) ; les autres sont `non` au vu du registre et du dépôt public, mais
  le rapprochement fin des fiches par filière n'a pas été fait. La page chlorofil n'affiche pas
  de licence : `licence_diffusion` = « non précisée ». Le registre marque déjà ce BTSA `lien_seulement`.
- Corrigés et rapports agricoles : `absent` signifie seulement « non listé sur cette page ».
- Aucun sujet agricole 2020 plein : la page en liste moins (396 résultats bruts), sans que je
  puisse dire si c'est la pandémie ou un défaut de la page.

## À faire

1. Rejouer la BNSEEP quand `bnseep.eduscol.education.fr` répond (ou une autorisation d'accès
   est donnée) : BTS, bac pro, CAP, BP, BMA/BNMA, CS/MC, avec les corrigés officiels.
2. Vérifier les 3 984 PDF restants (ou un échantillon plus large) ; ouvrir les 36 PDF sans texte.
3. Rapprocher `deja_sur_site` avec les fiches du dépôt public pour tous les diplômes agricoles.
4. Rechercher corrigés et rapports agricoles sur d'autres pages de la DGER.
