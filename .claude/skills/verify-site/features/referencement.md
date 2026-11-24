# Référencement (SEO et agents IA)

Ce que voient Google et les agents IA qui n'exécutent pas JavaScript.

## Sub-features
- Chaque vue de fiche est indexable avec sa canonique (`lib/seo.ts`, `referencementEpreuve`) : vue par défaut à l'adresse nue, corrigé guidé à `?doc=corrige&mode=guide`, sujet et rapport à `?doc=…` ; `vue=source` pointe vers la vue Lecture ; l'onglet Prompt reste hors index.
- `<title>` par vue (« Corrigé … », « Corrigé guidé … », « Sujet … », « Rapport du jury … »), JSON-LD `LearningResource` et `<link rel="alternate" type="text/markdown">`.
- `/epreuves/<slug>.md` (`?mode=guide`) : fiche en Markdown (identité, liens officiels, sujet, corrigé, rapport), en-tête `Link` canonique ; 404 pour une épreuve inconnue.
- `/llms.txt` généré depuis l'instantané : adresses Markdown, serveur MCP, concours et filières avec effectifs.
- `/sitemap.xml` : XML valide (`&` échappé), fiche nue et corrigé guidé, pages de catalogue banque, banque × filière, banque × filière × session.
- Catalogue filtré : canonique = part banque × filière × session (`etatReferencable`), titre `titreRecherche` ; recherche par mot-clé ou sans résultat en `noindex`.

## How to get to it (user POV)
Un robot lit `/sitemap.xml`, `/llms.txt`, puis les fiches et leur `.md`, sans JavaScript.

## Driving it with Playwright
`parcours.mjs referencement` ouvre les vues de la fiche de démo sans JavaScript et relit `canonical`, `robots`, `<title>`, le JSON-LD et le lien Markdown, puis la route `.md` (200 et 404), `/llms.txt`, `/sitemap.xml` et deux pages de catalogue filtré (`concours=Démo&filiere=MP`, avec et sans `q`).

## Gotchas
- Fiches et catalogue filtré sont en ISR (`lib/cleVue.ts`) : en `next start`, `x-nextjs-cache` passe de MISS à HIT, y compris quand l'ordre des paramètres change ou qu'un paramètre inconnu (`utm_…`) s'ajoute ; `?q=` reste dynamique. `next dev` ne met pas les pages en cache.
- Le plan du site et `llms.txt` sont prérendus au build sans API (liste réduite aux pages fixes) jusqu'à la première régénération (60 s).
- La démo n'a pas de famille : sa page de catalogue n'a pas de `famille=` dans sa canonique.
