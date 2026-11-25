# Collecte historique H1, lot E (commerce, IEP, lettres), sessions 2000–2014

Session autonome, branche `donnees/collecte-historique-h1-lot-E`. Aucun corrigé rédigé, rien publié.
Sortie : `lot-H1-E.tsv` (2 658 lignes, 20 colonnes, vérifié).

## Périmètre réellement couvert

Relevé **complet des pages officielles** (sujets et rapports), puis vérification par
`collecter_manifeste.py` (PDF ouvert, sha256, page de garde) :

- ENS-PSL BEL A/L et BLSES B/L, 2002–2014 (`ens.psl.eu`) ;
- ENS de Lyon, lettres et SES, 2001–2014 ;
- ENS Rennes (D1, ex-ENS Cachan), 2005–2014 ;
- ENS-PSL sélection internationale lettres, 2007–2014 ;
- Réseau ScPo, concours commun 1re année : sujets 2008–2014, rapport 2014 ;
- ENS Paris-Saclay (ex-Cachan) : 2 documents de 2014 (filtre du site vide pour 2012 et 2013).

Les autres concours du lot (BCE, ECRICOME, Bordeaux, Lyon 2A, Grenoble, Paris, SESAME, ACCÈS,
Passerelle, Tremplin, TAGE, SIM, GMAT, GRE…) : pages officielles actuelles consultées, aucune
annale antérieure à 2015 listée → lignes `absent` ou `non_publie` (« cherché sur cette page, pas
trouvé », pas « n'existe pas »). BCE : une ligne par session, voie et type.

## Comptes par statut

| Statut | Lignes |
|---|---:|
| trouve | 2 473 |
| absent | 87 |
| bloque | 82 (archive web, à récupérer à la main) |
| douteux | 13 |
| non_publie | 3 |

## Hôtes bloqués et limites

- **Archive web : `web.archive.org` est inaccessible depuis cet environnement** (tunnel du proxy
  de sortie fermé). Seule l'API de disponibilité (`archive.org/wayback/available`) répond : elle
  indique des captures de 2013 pour concours-bce.com, ecricome.org, concours-sesame.net,
  concours-acces.com, passerelle-esc.com, tagemage.fr, sciencespo-grenoble.fr, iae-message.fr.
  Les lignes concernées portent « à tenter depuis un poste avec accès ». Aucun contournement.
- `ens-lyon.fr` a répondu 429 sur 60 PDF au premier passage ; relancés avec un délai de 4 s,
  tous sont `trouve`.

## Doutes

- 67 lignes `trouve` (surtout ENS de Lyon, sujets) : la page de garde ne porte pas le millésime ;
  la session vient de la page officielle de la session (signalé dans `remarque`).
- 13 lignes `douteux` (sélection internationale 2013–2014) : fichiers Word, pas des PDF.
- 7 URL listées par les pages officielles répondent 404 (`absent`).
- Saclay 2014 : le fichier « 2014 – Rapport oral D2 » porte 2012 dans son nom, session à confirmer.
- Les sujets 2008–2014 du Réseau ScPo sont des PDF par matière ; leur complétude (pièces
  annexes) n'a pas été relue document par document. Pas d'échantillon relu à la main au-delà de
  la vérification de page de garde par le script.
- Les épreuves BEL/BLSES comprennent aussi des sujets d'oraux (planches) : non distingués des écrits.

## Reste à faire

Archive web des sites BCE, ECRICOME, SESAME, ACCÈS, Passerelle, Grenoble ; sessions 2000–2001
des ENS (aucune page officielle) ; Sciences Po Paris avant 2013 et autres IEP avant 2008
(sujets propres à chaque IEP) ; écoles de commerce hors BCE/ECRICOME ; ENS Cachan D2 avant 2012.
