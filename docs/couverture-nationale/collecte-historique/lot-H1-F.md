# Lot H1-F — fonction publique et enseignement, sessions 2000–2014

Relevé **partiel** : quatre sources officielles seulement. Ne pas lire ce fichier comme un
recensement du lot F.

## Couvert
- Agrégation externe de mathématiques (`agreg.org`, page des archives) : sujets MG et AP 2000–2014, rapports 2005–2014 ; rapports 2000–2004 absents de la page (2004 existe en HTML, non retenu).
- Agrégation externe de sciences physiques (`agregation-physique.org`, pages annales et rapports) : trois compositions (physique, chimie, problème de physique) 2005–2014, avec corrigés publiés par le site du jury (`corrige_tiers`, non republiés) ; rapports 2003–2014 ; sujets 2000–2004 absents de la page.
- Sénat, administrateur-adjoint externe : écrits des sessions « 2010-2011 » et « 2012-2013 ».
- Sénat, administrateur externe : sujets des écrits des sessions 2005-2006, 2007-2008, 2010-2011, 2012 et 2013-2014 (43 documents, tous vérifiés).
- Assemblée nationale : administrateur-adjoint 2014 (annales, rapport), rédacteur des comptes rendus 2011-2012 (annales seules).

## Non couvert (à faire)
CRPE, contenu réel des CAPES/CAPET/CAPLP/CAPEPS et autres agrégations (lignes `bloque` seulement), INSP/ENA, IRA, DGFiP, douanes,
Insee, justice, ENM, CNFPT/CDG, CNG. Le site `devenirenseignant.gouv.fr` ne remonte pas avant 2015.

## Blocages
- 10 lignes `bloque` (CAPES, CAPET, CAPLP, CAPEPS, autres agrégations, sujets et rapports 2000-2014) : l'url est la capture d'archive.org d'une page officielle disparue, à récupérer à la main.
- Archive web : `web.archive.org` répond 403 et l'API CDX est refusée par la politique réseau de la session : aucune capture exploitée.
- Hôtes injoignables ou refusant l'accès (non consultés, donc pas « absents ») : `ena.fr`, `education.gouv.fr`, `interieur.gouv.fr`, `agregation-chimie.fr`, `capes-math.org`.

## Doutes
- `absent` = non listé sur la page consultée, pas « n'existe pas ».
- Annales de l'Assemblée : recueil unique, complétude par pièces non contrôlée.
- Les statuts viennent de `collecter_manifeste.py` : 217 lignes, dont 168 `trouve` (PDF lisibles, sha256 et page de garde enregistrés) et 39 `absent` (non listés sur la page consultée). L'identité de chaque page de garde n'a pas été relue ligne à ligne.
