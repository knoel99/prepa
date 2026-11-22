# Lot H3-P — post-bac (X, ENS, écoles, IEP, Concours général, olympiades), sessions 1950–1979

Relevé du 22 novembre 2026, par une session Claude. Sortie : `lot-H3-P.tsv` (34 lignes, 20 colonnes, vérifié).
Aucun corrigé rédigé, aucun PDF committé, rien publié.

## Ce qui est couvert
- **Olympiades internationales de mathématiques (IMO) 1959–1979** : 21 sujets officiels (énoncés en anglais), URL lues sur chaque page `imo-official.org/problems/<année>/` ; les 21 PDF sont téléchargés et vérifiés par `collecter_manifeste.py` (statut `trouve`, titre de la page de garde conforme à l'édition). Le robots.txt n'interdit pas ces chemins. La France n'apparaît qu'à partir de 1967 selon mes souvenirs : non vérifié, noté dans la remarque des lignes 1959–1966. Ce sont des sujets internationaux, pas un concours français ; à arbitrer avant publication.

## Absent ou bloqué (cherché, pas trouvé)
- Pages officielles actuelles de X-ENS, Mines-Ponts, Centrale-Supélec, CCINP, e3a-Polytech, Banque PT, ENS et Agro-Véto : aucune annale antérieure à 1980 (une ligne `absent` par banque, période 1950–1979). Ces pages ne prouvent rien sur l'existence de ces sujets.
- Concours général : la page APMEP (index, source de travail) commence en 1990 ; `eduscol.education.gouv.fr` refuse les sessions cloud (403) → ligne `bloque`, à récupérer à la main ; restriction `lien_seulement` déjà posée.
- Olympiades françaises, HEC/écoles de commerce, IEP : aucune source officielle joignable repérée (une ligne `absent` chacune, sans page précise).

## Hôtes et limites
- `web.archive.org`, `gallica.bnf.fr`, `eduscol.education.gouv.fr` non joignables depuis le cloud (`sources-non-joignables.md`). Les sondages d'`archive.org` (recherche avancée) et de HAL n'ont rien donné de pertinent : requêtes en langage naturel sans résultat, quelques hits sans rapport.
- `bibnum.polytechnique.fr` et `bibliotheque.polytechnique.edu` : connexion refusée. La bibliothèque de l'X garde sans doute d'anciens sujets numérisés : piste prioritaire pour la récupération manuelle.
- Les corrigés commerciaux (Vuibert, etc.) ne sont pas des sources.

## Comptes par statut
trouve 21 · absent 12 · bloque 1.

## Reste à faire
- Récupération manuelle : bibliothèque de l'École polytechnique, ENS (archives papier numérisées), Concours général (Eduscol), Gallica.
- Vérifier la première participation de la France à l'IMO et le périmètre (concours français uniquement ou non).
- Couverture 1950–1979 des écoles de commerce et IEP : sources à identifier.
