# Collecte historique : des origines à 2014

> Suite de la collecte de masse 2015–2026 (`docs/couverture-nationale/collecte-masse/`).
> Même doctrine : sources officielles, aucune URL de mémoire, aucun contournement, `absent`
> veut dire « cherché, pas trouvé ». Ce plan est une estimation, pas un recensement.

## Bornes

Aucun concours ni examen français n'existe avant le XVIIIe siècle. Les origines retenues :
agrégation (1766, refondée 1821), École polytechnique (1794), baccalauréat (1808), École
normale (1810), concours administratifs (XIXe), brevet (1947 sous sa forme BEPC), CAPES (1950).
« Origines » veut donc dire, selon l'épreuve, de la fin du XVIIIe siècle à sa date de création.

## Quatre périodes, quatre natures de source

| Période | Où sont les documents | Forme attendue | Droits |
|---|---|---|---|
| H1 2000–2014 | sites officiels encore en ligne, pages officielles archivées (archive web), APMEP, banques et écoles | PDF par épreuve | sujets officiels ; corrigés tiers en lien seulement |
| H2 1980–1999 | APMEP (bac, brevet), écoles et banques qui gardent leurs annales, rapports de jury d'agrégation/CAPES numérisés | PDF, souvent scannés | idem |
| H3 1950–1979 | bulletins et rapports numérisés, annales d'associations, quelques écoles | scans, parfois extraits de recueils | à vérifier pièce par pièce ; recueils commerciaux en lien seulement |
| H4 origines–1949 | Gallica (BnF) : périodiques qui publiaient les énoncés (questions de concours, rapports d'agrégation), bulletins administratifs | pages d'un périodique numérisé, pas un PDF par sujet | domaine public pour l'essentiel |

Une page d'archive web d'une page officielle est notée comme telle (`remarque` : « archive web
de <URL officielle>, capture du <date> ») : c'est une copie fidèle d'une source officielle, pas
une source tierce. Un extrait de périodique est noté avec l'identifiant du document numérisé et
les pages (`url` = document, `remarque` = « pages 12–14 »).

## Volumétrie estimée

Base : 27 044 lignes pour 2015–2026, soit environ 2 250 documents attendus par session. Plus on
remonte, moins il y a d'épreuves (concours de la fonction publique et écoles plus récents) et
moins ce qui existe est en ligne.

| Période | Sessions | Lignes attendues | Taux trouvé estimé | Documents trouvés |
|---|---:|---:|---:|---:|
| H1 2000–2014 | 15 | ~22 000 | 50 % | ~11 000 |
| H2 1980–1999 | 20 | ~12 000 | 25 % | ~3 000 |
| H3 1950–1979 | 30 | ~6 000 | 15 % | ~900 |
| H4 origines–1949 | ~150 | ~8 000 | 30 % (périodiques) | ~2 400 |
| **Total** | | **~48 000** | | **~17 000** |

Ordre de grandeur, à ±50 %. Les lots scolaires (bac, brevet) et post-bac (X, ENS, agrégation)
font l'essentiel avant 1980 ; la fonction publique (lot F, le plus gros en 2015–2026) devient
marginale avant 2000. Le taux H4 est meilleur que H3 parce que Gallica numérise
systématiquement les périodiques du domaine public, alors que 1950–1979 tombe dans un creux :
ni en ligne d'origine, ni libre de droits.

## Modèles

- **Haiku** : relevé d'index structurés (listes d'annales d'un site, sommaires de
  périodiques). Le pilote a montré qu'il rate la complétude d'un sujet en plusieurs pièces : ses
  lignes `trouve` passent par le script et par un échantillon relu.
- **Sonnet** : recherche archivistique (H2–H4), identification d'un énoncé dans un périodique,
  datation, complétude. C'est le modèle par défaut des lots historiques.
- **Opus** : orchestration, relecture des cas douteux et consolidation, pas de collecte.
- **Script** (`scripts/collecter_manifeste.py`) : vérification de chaque URL (PDF, sha256,
  page de garde), comme pour 2015–2026. Il faut lui apprendre les extraits de périodiques
  (document numérisé + pages) avant H4.

## Découpage en sessions

| Vague | Sessions | Modèle | Contenu |
|---|---:|---|---|
| H1 | 8 (lots A–H) | Haiku relevé, Sonnet contrôle | même découpage qu'en 2015–2026 |
| H2 | 4 | Sonnet | scolaire ; post-bac ; enseignement et fonction publique ; autres |
| H3 | 3 | Sonnet | scolaire ; post-bac et agrégation ; reste |
| H4 | 4 | Sonnet | bac ; X, ENS et écoles ; agrégation ; concours administratifs |
| Vérification | continue | script | par lot, avec reprise |
| Consolidation | 1 | Opus | tables, synthèse, liste manuelle |

Environ 20 sessions. Coût de collecte estimé : la vague 2015–2026 a coûté environ 61 $ pour
27 000 lignes ; la recherche historique demande plus de lecture par document trouvé (scans,
sommaires) et un modèle plus cher, d'où une estimation de **150 à 300 $** pour les quatre
vagues. Vérification par script : ~17 000 URL à ~55 par minute, soit 5 à 6 heures, découpées
en tâches de moins de deux heures.

## Ce qui change dans les fichiers

- Nouveau dossier `docs/couverture-nationale/collecte-historique/`, un TSV par vague et par lot
  (`h1-lot-A.tsv`…), même schéma de 20 colonnes que 2015–2026.
- `consolider_collecte.py` lit ce dossier avec `--dossier` ; une table des manquants par vague.
- Le statut `non_applicable` couvre « l'épreuve n'existait pas encore » (avec la date de
  création citée), pour ne pas compter de faux manques.

## H5 : Moyen Âge et Ancien Régime (exploratoire)

Avant les concours modernes, des examens existaient, surtout ecclésiastiques et universitaires.
Pistes à vérifier sur sources, pas encore établies :

- Université de Paris (XIIIe–XVIIIe siècles) : grades ès arts, droit, médecine, théologie,
  passés à l'oral par la dispute ; ce qui subsiste, ce sont des questions disputées et des
  quodlibets, en latin, dans des manuscrits et des éditions savantes.
- Concours pour les cures : après le concile de Trente, des diocèses pourvoient certaines cures
  par un examen ; à chercher dans les archives diocésaines et les statuts synodaux numérisés.
- Concours de chaires des facultés de droit et de médecine (XVIIe–XVIIIe siècles).

Ce sont surtout des épreuves orales, sans sujet écrit conservé : beaucoup de lignes seront
`oral_seulement`, et une question disputée n'est pas un sujet de concours au sens du site. Une
session Sonnet de recensement (quelques centaines de lignes au plus, coût de l'ordre de 10 à 20
$) dira ce qui existe et sous quelle forme, avant toute décision de publication.

## Ordre de lancement

1. H1 (le plus rentable, ~11 000 documents), puis vérification par script.
2. Adaptation du script aux extraits de périodiques.
3. H2, H3 et H4 en parallèle (sources distinctes, aucun recouvrement d'hôte).
4. Consolidation, liste de récupération manuelle, bilan.

La rédaction de corrigés pour ces sessions n'est pas planifiée ici : elle se décidera sur la
liste des documents trouvés, épreuve par épreuve (programmes anciens, notations d'époque).
