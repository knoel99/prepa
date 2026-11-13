# Familles de concours et année par défaut (`/epreuves?famille=…`)

## Sub-features
- Rangée « Famille de concours » au-dessus de la recherche : « Tous les concours », puis les familles qui ont au moins une épreuve publiée (Ingénieurs, Commerce ; Enseignement et Fonction publique masquées tant qu'elles sont vides). Des liens : le choix marche sans JavaScript. Mapping banque → famille : `apps/web/src/lib/banques.ts`.
- Sans famille ni banque, la liste reste en 2026 et la pastille « Année » est allumée. Avec une famille ou une banque, pas d'année d'office : la liste, triée par année décroissante, montre aussi les sessions 2025 (BCE).

## How to get to it (user POV)
Ouvrir « Annales », cliquer « Commerce ».

## Driving it with Playwright
`parcours.mjs familles` : pose dans la base de l'instance une fiche temporaire `bce_ecg_verification_2025` (BCE, ECG, 2025, sans URL), vérifie sans JavaScript qu'elle n'est pas sur `/epreuves` (2026), puis qu'elle est listée après un clic sur Commerce ; avec JavaScript, clique Ingénieurs et vérifie la démo 2024 et la pastille Année éteinte ; enfin, à 375 px, la rangée est visible sans défilement horizontal.

## Gotchas
- Les appels au catalogue sont mis en cache 60 s par Next : le parcours recharge `/epreuves` jusqu'à voir « Commerce ». Une page `?famille=commerce` chargée avant l'insertion reste vide jusqu'à 60 s.
- Avec JavaScript, l'URL change avant le rendu et les couleurs du sélecteur ont une transition de 200 ms : attendre `aria-current` puis un court délai avant la capture.
