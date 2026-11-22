# Collecte historique H1 — lot C (Concours général et olympiades), sessions 2000–2014

Sortie : `lot-H1-C.tsv` (228 lignes, 20 colonnes contrôlées). Aucun PDF committé, rien publié, aucune PR.
Vérification des URL par `scripts/collecter_manifeste.py` (robots.txt, 1 s par hôte).

## Comptes par statut

| Statut | Lignes |
|---|---:|
| trouve | 129 |
| douteux | 30 |
| bloque | 33 |
| absent | 27 |
| lien_seulement | 9 |

(`douteux` : les 30 pages HTML de rapports Prologin.)

## Ce qui est couvert (pages officielles consultées)

- **IMO** 2000–2014 : sujets et shortlists, depuis `imo-official.org/problems/<année>/` (shortlists en ligne seulement dès 2006). En anglais.
- **POFM/Animath** (`maths-olympiques.fr`, pages 69, 71, 479) : coupes 2009–2014, envois 2011-12 à 2013-14, tests de sélection ; sujets et corrigés. Polycopiés de stage 2007–2013 non recensés (cours, pas des épreuves).
- **Prologin** (`/archives/`) : questionnaires de qualification (PDF 2007–2013, corrigés 2007–2012, quiz HTML sinon), rapports de demi-finale et finale (pages HTML, donc `douteux`).
- **Concours général de mathématiques** : sujets 2000 et 2001 en PDF (reproduction APMEP, page de garde vérifiée par le script). 2002–2014 : zip APMEP « 2002–2022 » ouvert dans un dossier neuf ; chaque année a son PDF, dont la page de garde (« Concours général des lycées – Session AAAA ») est vérifiée (13 lignes `trouve`, `partiel` : 1 à 3 pages de texte, sha256 du membre PDF).

## Blocages (rien contourné)

- `eduscol.education.gouv.fr` : 403 (défi anti-robot). Toutes les autres disciplines du Concours général et leurs rapports 2000–2014 : 30 lignes `bloque`.
- `web.archive.org` : inaccessible depuis cette session (connexion refusée par le proxy). L'archive web n'a donc pas pu servir.
- Olympiades de chimie : le site officiel n'expose rien avant 2020 (15 lignes `absent`, « cherché, non retrouvé »).

## Suite de la session (message de la session de coordination)

- Archive web : `archive.org/wayback/available` répond sans capture pour la page Eduscol du Concours général ; `web.archive.org` reste inaccessible. Aucune ligne `bloque` n'a donc de capture à récupérer à la main.
- Lignes de synthèse `2000-2014` (une par concours, ce qui a réellement été consulté) : IBO (page des éditions passées : classements et rapports finaux seulement, aucun sujet), IPhO et IChO (accueils sans archive), géosciences et olympiades de physique (hôtes injoignables), ONM (Eduscol 403), OFM avant 2011, Castor, Algoréa (non consulté).

## Non couvert, à faire

- Concours général : autres disciplines et rapports (Eduscol 403, pas de capture d'archive).
- Détail par session des olympiades internationales et nationales ci-dessus (une seule ligne de synthèse chacune) ; Algoréa non consulté ; ONM, Alkindi, olympiades de biologie nationales non détaillés.
- `deja_sur_site` = `inconnu` partout (dépôt public non comparé).
- Identité : page de garde contrôlée par le script ; l'année exacte de chaque envoi ou test POFM repose sur le nom de fichier.
