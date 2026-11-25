# Lot H1-H — autres secteurs, sessions 2000–2014

Session du 22 novembre 2026. Données : `lot-H1-H.tsv` (47 lignes, 20 colonnes vérifiées). Aucun PDF committé ;
vérification par `scripts/collecter_manifeste.py` (robots.txt, 1 s par hôte).

**Collecte partielle, honnêtement : seule la santé (CNG) a été relevée en profondeur.**

## Comptes par statut

trouve_non_verifie 13 · absent 23 · douteux 10 · non_applicable 1. Aucun `trouve` : les PDF du CNG
sont des scans sans texte extractible, donc session et épreuve ne sont confirmées que par la page officielle
et le nom de fichier, pas par la page de garde.

## Ce qui a été relevé

- **Internat en odontologie (CNG)** : sujets 2010 à 2014 (10 PDF). Pièce manquante : grandes questions 2013, donc 2013 est incomplet. Aucun rapport de jury 2010–2014.
- **EVC (praticiens hors UE)** : fondamentales 2009–2014 et pratiques 2009–2013 (6 PDF/ZIP non ouverts ou scannés). Pratiques 2014 non listées. Les ZIP sont `douteux` (non ouverts).
- **ECN** : la page « archives ECN » du CNG commence en 2016 ; 2004–2015 non trouvé chez le CNG.
- **Pharmacie (internat)** : page CNG sans aucun PDF ; archives non trouvées.
- **DCG/DSCG/DEC (SIEC)** : docuthèque consultée, documents à partir de 2017 seulement.

## Hôtes et limites

- **Archive web** : seule l'API `archive.org/wayback/available` répond ; les pages `web.archive.org` et l'API CDX sont injoignables via le proxy. Aucune capture n'a donc été consultée, et aucune ligne ne vient de l'archive.
- Lien CNG « dissertation » sur `cng.cegedim.cloud` (nom « 20018 », année incertaine) : `douteux`.

## Ce qui reste à faire

Lignes `absent` marquées **NON CHERCHÉ** : DELF/DALF/TCF, IFSI, paramédical, social, sport/animation (sans écrit national), journalisme, MOF/MAF/WorldSkills, maritime/aéronautique, notariat. Elles ne prouvent rien. À reprendre depuis un poste qui atteint l'archive web, en commençant par le SIEC pré-2017 (DECF/DESCF, DCG 2008–2014), les sujets MOF 2004/2007/2011, et les épreuves écrites des DE sociaux.

## Doutes

La date de création des épreuves (ECN 2004, DELF/DALF 2005, TCF 2002, DCG 2008) vient de ma connaissance générale, non d'une page consultée ; la ligne ECN 2000–2003 `non_applicable` doit être prouvée par un texte officiel avant usage.

## Complément (consigne de la session de coordination)

Script relancé : résultats identiques (les PDF du CNG restent des scans, donc `trouve_non_verifie`). L'API `archive.org/wayback/available` donne des captures pour le site des MOF (2012-01-11) et France Éducation international (2020-09-03 seulement) ; aucune pour la docuthèque SIEC et `education.gouv.fr/siec`. Ces captures sont posées en `bloque` (« à récupérer à la main », pages `web.archive.org` injoignables) et ne contiennent aucun sujet identifié. Les autres secteurs n'ont pas été étendus.
