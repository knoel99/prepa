# Lot G — culture et arts (collecte de masse 2015–2026)

Relevé du 21 novembre 2026. 429 lignes (`lot-G.tsv`, 20 colonnes), vérifiées par
`scripts/collecter_manifeste.py` (sha256, pages, page de garde) pour toutes les lignes avec URL.

## Périmètre réellement couvert
- **Documents trouvés** : École du Louvre (annales 2022–2026, avec questions corrigées), La Fémis
  (bilans 2015–2026 contenant les sujets écrits), ENS Louis-Lumière (cinéma, photo, son 2019–2026,
  corrigés de sciences et rapports d'oraux 2025–2026), ENSATT (2024–2026), CNSMD Paris et Lyon,
  ENS Paris-Saclay Design (2015–2026), INSA Strasbourg architecture (sujets 2018–2025, rapports
  2023–2025), ENSAD Paris (2022–2026), INP (rapports 2018–2025), ENSA Bourges (2026).
- **Catalogue de modalités** : CNSAD, Beaux-Arts, ENSP Arles, ENSBA Lyon, écoles d'art nationales,
  Fresnoy, CNAC, conservatoires CRR/CRD, ENSA (5 vérifiées, 16 non vérifiées sur leur site),
  ESA, DEP paysagiste, DN MADE, ENSCI.
- Non traités : autres conservatoires et pôles supérieurs, écoles territoriales d'art, écoles de
  design privées (aucune page consultée).

## Hôtes bloqués
`ensad-limoges.fr` (sujet derrière identifiant), `ecole-paysage.fr` (HTTP 418), ministères
(Cloudflare, 403) : non contournés. Quelques hôtes d'écoles ont échoué au proxy ; les pages ont été
lues sur les hôtes officiels alternatifs.

## Comptes par statut
Voir `lot-G.tsv` : environ 308 `trouve`, 80 `absent`, 25 `oral_seulement`, 10 `non_applicable`,
2 `bloque`, 2 `incomplet`, 1 `lien_seulement`, 1 `non_publie`, et quelques `douteux`.

## Reste à faire et doutes
- Beaucoup de documents sont des productions artistiques, partitions ou programmes d'audition :
  « trouvé » ne signifie pas « corrigeable ». Les CNSMD et ENSATT sont à qualifier épreuve par épreuve.
- Les bilans Fémis mêlent sujets et analyses de jury, pages non ventilées.
- Louvre 2015–2021, Louis-Lumière 2015–2018, ENSAD 2015–2021 : « cherché sur la page, non trouvé ».
- ENSCI : sujets non datés (douteux). Licences de diffusion non précisées sur les pages consultées.
- `deja_sur_site=oui` seulement pour les six paires déjà au dépôt public ; autres lots non croisés
  avec `inventorier_couverture.py`.
- Arrêté CRR/CRD du 2 mai 2023 non retrouvé. ENSA : les 16 autres écoles à vérifier.
