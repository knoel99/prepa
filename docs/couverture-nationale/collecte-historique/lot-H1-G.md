# Lot H1-G — culture et arts, sessions 2014 à 2000

Relevé du 22 novembre 2026. 74 lignes (`lot-H1-G.tsv`, 20 colonnes), URL vérifiées par
`scripts/collecter_manifeste.py` (21 PDF, sha256, pages, page de garde).

## Résultat
- **La Fémis** : bilans annuels 2005 à 2014 trouvés (`femis.fr/IMG/pdf/bilan_concours_AAAA.pdf`,
  24 à 42 p.), chacun compté comme sujet des épreuves écrites et comme commentaires des jurys ;
  non ventilés par épreuve. 2000–2004 : la page officielle ne donne que les thèmes du dossier
  d'enquête et le film d'analyse (HTML), pas de bilan PDF → `absent`.
- **CNSMD Paris** : seul recueil antérieur à 2015 = « annales écriture de 2014 à 2024 » (123 p.), ligne 2014 ;
  rien avant 2014 sur la page « Les annales ».
- **ENS Paris-Saclay Design** : filtres d'année 2012–2014 présents mais « Aucun résultat » ; rien avant 2012.
- **Louvre, INP, Louis-Lumière, ENSATT, INSA Strasbourg, EnsAD, CNSAD, Beaux-Arts, ENSA** : les pages
  actuelles ne proposent rien avant 2015 (une ligne `absent` par période 2014–2000).
- **DN MADE** : `non_applicable` (créé en 2018).

## Archive web
Non exploitée : `web.archive.org` est bloqué par la politique réseau de l'environnement (seule l'API
`archive.org/wayback/available` répond, ce qui prouve l'existence d'une capture sans en donner le
contenu). Aucune ligne n'est donc fondée sur une capture. **Reste à faire** depuis un poste ayant
accès : captures des anciennes pages d'annales de l'École du Louvre, de Louis-Lumière, de l'INP,
d'ENS Cachan (Design) et des écoles d'art, 2000–2014.

## Doutes
- Fémis : le contenu des bilans 2005–2011 n'a été contrôlé que par la page de garde (police encodée) ;
  les sujets des épreuves écrites y figurent d'après le sommaire (« Les épreuves du Concours Général »).
- Le périmètre des départements CNSMD autres qu'écriture et des conservatoires, écoles d'art territoriales
  et écoles privées n'a pas été traité.
- « Absent » = cherché sur la page citée, pas « n'existe pas » ; aucun concours n'est déclaré exhaustif.
- Licences de diffusion non précisées : URL seule, rien réhébergé.
