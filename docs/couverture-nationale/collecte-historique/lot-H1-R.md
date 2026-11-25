# Lot H1-R — reprise (olympiades, banques post-bac, jurys), sessions 2000–2014

Session du 2026-11-22, branche `donnees/collecte-historique-h1-reprise`. Sortie : `lot-H1-R.tsv`
(33 lignes, 20 colonnes vérifiées). Aucune ligne dupliquée avec un `lot-H1-*.tsv` existant.
Aucun corrigé rédigé, aucun fichier committé hors TSV et rapport.

## Résultat

| Statut | Lignes |
|---|---:|
| trouve | 18 (14 ZIP IPhO 2001–2014, 4 PDF IChO 2012) |
| douteux | 1 (ZIP IPhO 2000 : pages HTML et figures, aucun PDF) |
| bloque | 8 |
| absent | 5 |
| non_applicable | 1 |

- **IPhO 2000–2014** (`ipho-new.org/documentations/`, section « Past IPhO problems and solutions ») :
  un ZIP officiel par année, ouvert dans un dossier neuf ; les noms de membres portent l'année et
  l'épreuve (expérimentale, théorique, avec solutions). Anglais. Complétude non relue pièce par pièce.
- **IChO 2012** (site de l'édition de Washington, lié depuis `ichosc.org`) : sujets théorique et pratique,
  et leurs versions avec solutions (4 PDF, vérifiés par `collecter_manifeste.py`). Les autres années
  2000–2011 et 2013–2014 : `icho-official.org` ne donne que des classements ; rien trouvé.
- **Olympiades de chimie nationales** : la page « Ressources et annales » ne remonte qu'à 2024.
  **Castor** : résultats dès 2015 seulement. **Algoréa** : présentation seule. **Olympiades de physique
  France** : concours de projets, sans sujet écrit.
- **Banques post-bac** : Advance et Puissance Alpha ne donnent leurs annales que par formulaire de
  coordonnées (`bloque`, non contourné) ; Fesic : le site actuel n'a aucune annale (`absent`).
- **Hôtes injoignables depuis le cloud** (`bloque`, « non consulté », ni trouvé ni absent) :
  `concours-avenir.fr`, `enac.gouv.fr`, `ecole-air.fr`, `olympiades-geosciences.fr`, `capes-math.org`.
- **Agrégation de chimie** : `agregation-chimie.fr` répond sur l'accueil, mais ses pages `/PDF` et
  `/PDF/Rapports_de_Jury/` répondent 403 (`bloque`, à récupérer à la main).

## Non repris, et pourquoi

- ENS 2000–2006, agrégations de mathématiques et de physique 2000–2004 : les pages officielles
  actuelles ne les listent pas (déjà constaté par H1-D et H1-F) ; rien de nouveau trouvé.
- ONM : `onm.fr` est un autre organisme (sans rapport) ; le site réel des olympiades nationales de
  mathématiques n'a pas été identifié par un lien officiel. IBO, Concours général : déjà traités en H1-C.
- IPhO : `ipho-new.org` donne aussi des procès-verbaux, non repris (pas des sujets).
- SESAME, IEP, BCE, secteurs santé/social/sport/langues du lot H : non rouverts (aucune source
  nouvelle joignable identifiée dans le temps de la session).
- `scav.org` est un site vétérinaire américain sans rapport ; le concours SCAV visé n'a pas été
  identifié.

## Doutes

`deja_sur_site` = `inconnu` partout (dépôt public non comparé). `absent` = cherché sur la page citée,
pas « n'existe pas ». Les pages de garde des ZIP IPhO ne sont pas lues ; l'identité vient des noms de
fichiers et du dossier d'année.
