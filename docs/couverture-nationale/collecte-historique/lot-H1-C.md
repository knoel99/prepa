# Collecte historique H1 — lot C (Concours général et olympiades), sessions 2000–2014

Sortie : `lot-H1-C.tsv` (219 lignes, 20 colonnes contrôlées). Aucun PDF committé, rien publié, aucune PR.
Vérification des URL par `scripts/collecter_manifeste.py` (robots.txt, 1 s par hôte).

## Comptes par statut

| Statut | Lignes |
|---|---:|
| trouve | 116 |
| douteux | 43 |
| bloque | 30 |
| absent | 22 |
| lien_seulement | 8 |

(`douteux` : 30 pages HTML de rapports Prologin, 13 lignes Concours général maths 2002–2014.)

## Ce qui est couvert (pages officielles consultées)

- **IMO** 2000–2014 : sujets et shortlists, depuis `imo-official.org/problems/<année>/` (shortlists en ligne seulement dès 2006). En anglais.
- **POFM/Animath** (`maths-olympiques.fr`, pages 69, 71, 479) : coupes 2009–2014, envois 2011-12 à 2013-14, tests de sélection ; sujets et corrigés. Polycopiés de stage 2007–2013 non recensés (cours, pas des épreuves).
- **Prologin** (`/archives/`) : questionnaires de qualification (PDF 2007–2013, corrigés 2007–2012, quiz HTML sinon), rapports de demi-finale et finale (pages HTML, donc `douteux`).
- **Concours général de mathématiques** : sujets 2000 et 2001 en PDF (reproduction APMEP, page de garde vérifiée par le script). 2002–2014 : `douteux`, la compilation APMEP est dans un zip non ouvert.

## Blocages (rien contourné)

- `eduscol.education.gouv.fr` : 403 (défi anti-robot). Toutes les autres disciplines du Concours général et leurs rapports 2000–2014 : 30 lignes `bloque`.
- `web.archive.org` : inaccessible depuis cette session (connexion refusée par le proxy). L'archive web n'a donc pas pu servir.
- Olympiades de chimie : le site officiel n'expose rien avant 2020 (15 lignes `absent`, « cherché, non retrouvé »).

## Non couvert, à faire

- Concours général : autres disciplines et rapports (nécessite Eduscol ou l'archive web) ; ouvrir le zip APMEP 2002–2022 et localiser chaque année.
- Olympiades de géosciences, biologie, physique, IPhO, IChO, Castor, Algoréa, ONM (olympiades nationales de maths), OFM avant 2011 : non cherchés dans cette session.
- Shortlists IMO 2000–2005 : 6 lignes `absent` (non publiées sur la page de l’année) ; sujets IMO 2000–2014 tous trouvés.
- Aucune ligne `non_applicable` : aucune preuve de date de création n'a été relevée.
- `deja_sur_site` = `inconnu` partout (dépôt public non comparé).
- Vérification d'identité : la page de garde (colonne `preuve`) a été contrôlée par le script ; l'année exacte de chaque envoi ou test POFM repose sur le nom de fichier, sans relecture individuelle.
