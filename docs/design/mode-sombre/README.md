# Mode sombre

Trois choix : **Système** (défaut, suit `prefers-color-scheme`), **Clair**, **Sombre**.

## Fonctionnement

- Sélecteur : `components/SelecteurTheme.tsx`, un seul, dans le pied de page : groupe nommé
  « Thème d'affichage » de trois boutons `aria-pressed` (clavier : Tab + Entrée/Espace), en
  icônes (libellés lus par les lecteurs d'écran).
- Mémoire : `localStorage`, clé `theme` = `systeme | clair | sombre`. Toute autre valeur vaut
  `systeme` (`lib/theme.ts`, testé dans `lib/theme.test.ts`). Rien ne part au serveur : le site
  ne pose aucun cookie, et les pages sans paramètres restent statiques (ISR).
- Premier rendu : un script inline du `<head>` (`SCRIPT_THEME`, guide Next « Preventing flash
  before hydration ») lit le choix et pose `data-theme="light"` ou `"dark"` sur `<html>` avant la
  première peinture ; en mode Système, aucun attribut, et le bloc
  `@media (prefers-color-scheme: dark)` de `globals.css` s'applique.
- Le layout pose `theme-color` (deux couleurs avec `media`) et la méta `color-scheme` du mode
  Système ; la CSS pose `color-scheme` sur `<html>` (contrôles natifs, barres de défilement). Le
  sélecteur ajuste ces méta au chargement et au clic, sans recharger.
- Jetons : toutes les couleurs passent par `globals.css`. Le bloc sombre est écrit deux fois
  (choix forcé, préférence système) ; le parcours `theme` de verify-site vérifie qu'ils donnent
  les mêmes couleurs. Nouveaux jetons :
  `--color-sur-encre`, `--color-encre-survol`, `--color-sur-accent`, `--color-voile`,
  `--shadow-barre-basse` (remplacent les `#fff`, `#262626` et `rgba(...)` en dur).
- Exceptions voulues : les **figures des corrigés** restent sur carte blanche (SVG dessinés
  pour fond clair) ; l'image Open Graph (`opengraph-image.tsx`) garde ses couleurs fixes ; les
  PDF s'ouvrent dans le lecteur du navigateur, inchangés. `.katex-error` force
  `var(--color-gris)` (KaTeX pose `#6b6b6b` en style inline, 3,6:1 seulement en sombre).

## Contraste (WCAG 2.1, calculé)

Texte ≥ 4,5:1, éléments non textuels utiles (anneau de focus, filets d'encadrés, icônes) ≥ 3:1.

| Paire | Clair | Sombre |
|---|---|---|
| encre / fond | 18,97 | 15,74 |
| encre / surface | 19,80 | 14,58 |
| encre / survol | 17,22 | 12,46 |
| gris / fond | 5,11 | 7,37 |
| gris / surface | 5,33 | 6,83 |
| gris / surface douce | 4,89 | 6,38 |
| gris / survol | 4,63 | 5,84 |
| gris / pressé | 4,72 | 5,45 |
| encre douce / surface | 6,58 | 8,04 |
| accent-encre / accent-doux (pastilles, lien actif) | 5,07 | 8,01 |
| accent-encre / surface | 5,48 | 9,64 |
| danger / surface | 6,57 | 7,54 |
| sanguine / sanguine-doux (sélection des blocs) | 8,72 | 7,34 |
| sur-encre / encre (capsule, option choisie) | 19,80 | 15,74 |
| sur-encre / encre-survol (capsule survolée) | 15,13 | 12,84 |
| sur-accent / accent-encre (pastille pleine) | 5,48 | 10,41 |
| accent / fond (anneau de focus) | 4,22 | 7,90 |
| gris pâle / fond (icônes) | — | 4,90 |
| filet focus / surface | (1,88, inchangé) | 3,33 |
| Encadré Indication : titre / fond | ≥ 17 | 13,66 |
| Encadré Méthode : titre / fond — filet / fond | 5,07 — | 9,46 — 6,65 |
| Encadré Piège : titre / fond — filet / fond | — | 9,30 — 6,37 |
| Encadré Jury : titre / fond — filet / fond | 8,72 — | 9,04 — 5,26 |
| Légende de figure / fond | 6,58 | 11,23 |
| marge / surface (filet de marge du spécimen, accueil) | 3,03 | 3,03 |

Le thème clair n'a pas été retouché : ses valeurs sont celles de `master`. Les filets décoratifs
(`--color-filet*`) ne portent pas d'information seuls et restent sous 3:1, comme avant.

## Captures

`avant-*` = `master`, `clair-*` / `sombre-*` = cette branche (Chromium, mode Système avec
`prefers-color-scheme` émulé), bureau 1280 px et téléphone 390 px : accueil, catalogue, fiche
en onglet Corrigé IA mode guidé (épreuve de démo `seed_demo`, figures et encadrés), Tarifs,
Connexion.

Fichiers : `{clair,sombre}-{bureau,390}-{accueil,epreuves,fiche-corrige-guide,fiche-corrige-deplie,tarifs,connexion}.png`,
plus `sombre-390-menu-theme.png` (sélecteur dans le menu) et `sombre-bureau-epreuves-filtre.png`
(popover de filtre, case native). La fiche demandée (`ccinp_pc_physique_2026`) n'existe pas dans
l'API locale : captures sur l'épreuve de démo `demo_mp_maths-a_2024`.

Non-régression du thème clair : comparaison pixel à pixel avec `master` (mêmes pages, mêmes
tailles). Au téléphone, les 6 captures sont identiques ; au bureau, la seule zone qui diffère est
le sélecteur ajouté dans la barre (x 879–973, y 11–45). Les captures `master` ne sont pas versionnées.

Vérifié aussi dans Chromium (parcours `theme` de verify-site) : un clic sur Sombre pose
`aria-pressed` et `data-theme` ; après rechargement, le script d'en-tête rend directement
`data-theme="dark"`, sans cookie.
