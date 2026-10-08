# Référence Experiential `/models` : analyse et cahier des charges

> Étape 1 sur 3 (analyse). L'étape 2 implémente à partir de ce dossier, l'étape 3 relit.
> Collecte du 8 octobre 2026. Référence choisie par Kim le 3 octobre 2026 :
> <https://platform.experientiallabs.ai/models>. On reprend **le style**, pas le produit :
> fond gris clair, rail à gauche, pastilles, tableau dense. Pas d'offres, pas de prix.

Légende utilisée partout :

- **[O]** observé à l'exécution (REA, Playwright, captures, styles calculés) ;
- **[D]** déduit (raisonnement à partir d'observations, non vérifié directement).

Règle de transposition : on **réécrit**. Rien ne passe de la référence à `apps/web` : ni code,
ni asset (logo, icônes, images), ni texte, ni fichier de police. Les captures de ce dossier
servent de preuve et ne doivent jamais être réutilisées dans le produit.

## Sommaire

1. [En bref](#1-en-bref)
2. [Méthode, outils et périmètre](#2-méthode-outils-et-périmètre)
3. [Structure et mise en page](#3-structure-et-mise-en-page)
4. [Tokens mesurés](#4-tokens-mesurés)
5. [Composants et états](#5-composants-et-états)
6. [Responsive](#6-responsive)
7. [Interactions et animations](#7-interactions-et-animations)
8. [Accessibilité](#8-accessibilité)
9. [Stack front observée](#9-stack-front-observée)
10. [Ce qu'on ne reprend pas](#10-ce-quon-ne-reprend-pas)
11. [Notre front actuel](#11-notre-front-actuel)
12. [Tableau des écarts P0/P1/P2](#12-tableau-des-écarts-p0p1p2)
13. [Tokens cibles et classes à créer](#13-tokens-cibles-et-classes-à-créer)
14. [Plan d'implémentation et vérifications](#14-plan-dimplémentation-et-vérifications)
15. [Annexes : reproductibilité et fichiers](#15-annexes--reproductibilité-et-fichiers)

---

## 1. En bref

1. **REA a fonctionné pour l'observation passive et l'analyse statique du bundle**, pas pour
   le reste. Il a capturé le DOM, l'arbre d'accessibilité, les ressources et une capture
   d'écran, et a identifié Next.js (Turbopack) et React. Il a confirmé qu'**aucune source map
   n'est publiée** : la reconstruction de sources est donc impossible, et c'est en soi un
   résultat. REA ne clique pas, ne défile pas et ne lit pas les styles calculés (choix de
   conception). Ces mesures-là ont été faites avec Playwright en headless (§2).
2. **Notre palette est déjà presque la leur** [O] : `#fafafa`, `#ededed`, `#e0e0e0`,
   `#efefef`, `#168a49`, `#eafaf0` et `#737373` figurent déjà dans `globals.css` et les
   composants. Les écarts sont **structurels** (coque, rail, en-têtes de colonnes,
   popover de filtre, cartes), pas chromatiques.
3. **La coque est l'écart n° 1** [O]. La référence est une grille plein écran : rail collant
   de 240 px à gauche, puis contenu qui défile. Chez nous, un bandeau de 69 px surmonte un
   aside de 160 px présent **seulement sur l'accueil**. La fiche, la copie et le compte n'ont
   pas de rail et ont un fond blanc.
4. **Au téléphone, la référence consomme 47 px de chrome avant la recherche, nous 198 px** [O]
   (bandeau 105 px + aside 93 px). Sous 900 px, leur rail devient une barre supérieure.
5. **Les en-têtes de tableau diffèrent nettement** [O] : 13 px, graisse 500, encre, casse
   normale, 40 px de haut chez eux ; 10 px mono capitales grises `#8a8a8a`, 23 px chez nous.
   Leurs lignes font 45 px, les nôtres 27 px (compactage voulu en #118, à arbitrer).
6. **Le filtre s'ouvre en popover ancré sous la pastille et s'applique immédiatement** [O]. La
   pastille passe à l'accent avec un compteur (« Fournisseur 1 ») et un lien « × Effacer »
   apparaît. Chez nous, un panneau pleine largeur pousse le tableau et exige « Valider ».
7. **Mêmes faiblesses d'accessibilité des deux côtés** [O] : gris de petit texte sous AA
   (`#8f8f8f` 3,10:1 chez eux, `#8a8a8a` 3,45:1 chez nous), vert d'accent sur fond vert pâle
   à 4,08:1, aucun lien d'évitement, focus laissé au navigateur. Il faut faire **mieux** que
   la référence ici, pas la copier (§8, §13).
8. **Un défaut de la référence à ne pas reproduire** [O] : à **exactement 900 px** de large,
   le contenu disparaît sous le rail. Le CSS emploie `max-[900px]` et `min-[901px]`, ce qui
   laisse une zone morte entre 900 et 901 px. Nous utiliserons **un seul seuil** (900 px) en
   `min-width` / `max-width: 899.98px`.
9. **La stack est la nôtre** [O] : Next.js + React + Tailwind CSS v4 (variables `--tw-*`,
   tokens `@theme`, Lightning CSS). La transposition est directe : des tokens dans
   `@theme`, des classes dans `globals.css`, des composants serveur.
10. **La police Geist est sous licence libre (SIL OFL)** [O nom de famille ; licence connue].
    Elle est autorisée, mais seulement depuis le paquet officiel, jamais depuis les fichiers de
    la référence. C'est facultatif (P1) et soumis à un essai sous Turbopack (§12, T4).

Bilan des écarts : **12 P0, 22 P1, 13 P2** (47 au total, §12).

---

## 2. Méthode, outils et périmètre

### 2.1 Outils

| Outil | Version | Rôle |
|---|---|---|
| REA (`rea-agents`) | 5.0.0 (npm, global) | Observation CDP passive, analyse statique du bundle, source maps, capture |
| Node.js | 22.22.2 (nvm) | Requis par REA : `engines: ^22.19.0 \|\| ^24.11.0 \|\| >=26` |
| Google Chrome | 148.0.7778.96, headless | Navigateur cible (profil jetable `/tmp/rea-profile`) |
| playwright-core | 1.64.0 (dans `/tmp/pw`, hors dépôt) | Repli pour ce que REA ne fait pas |

**Installation REA.** Le Node actif de la VM (`/exec-daemon/node`, v22.14.0) est **trop
ancien** pour REA (≥ 22.19). `nvm use` n'a pas suffi parce que `/exec-daemon` précède nvm dans
le `PATH`. Correctif : `export PATH="$HOME/.nvm/versions/node/v22.22.2/bin:$PATH"`, puis
`npm install --global rea-agents@latest` (131 paquets, sans erreur). `rea --version` répond
`5.0.0`. On n'a pas lancé `rea setup` : aucune intégration d'agent n'était nécessaire,
la CLI suffit.

### 2.2 Ce que REA a fait (et pas fait)

Chrome a été lancé par nous avec `--remote-debugging-address=127.0.0.1
--remote-debugging-port=9222`. REA s'y attache **sans piloter la page** : il n'envoie ni clic,
ni saisie, ni navigation, ni `Runtime.evaluate`.

| Commande REA | Évidence | Résultat |
|---|---|---|
| `rea list-browser-targets` | `ev_c66a0a2d…` | 1 page `/models`, titre « Models · Experiential » [O] |
| `rea inspect-web-page --observation-ms 3000 --include-accessibility-text --include-script-sources` | `ev_d9a47ff6…` | 2 365 nœuds DOM, 1 811 nœuds d'accessibilité, 47 scripts, 30 ressources de même origine ; complétude `policy_filtered` + `attach_limited` [O] |
| `rea analyze-web-bundle --observation-ms 2000 --fetch-source-maps` | `ev_e8f2b702…` | 27 scripts analysés sans échec d'analyse, empreintes **Next.js (haute)** et **React (moyenne)**, paramètres d'URL lus (`sort`, `dir`, `grain`, `range`, `from`, `to`, `models`), **0 source map demandée, statut `unavailable`** [O] |
| `rea capture-web-screenshot` | `ev_88550b8a…` | Viewport 1440×813 : la modale de connexion s'ouvre seule [O] ([capture](experiential-rea/reference/00-rea-capture-modale-auto.png)) |

**Source maps.** Aucun script ne déclare de `sourceMappingURL`, donc REA n'en a demandé
aucune. Le volet « reconstruction JS/source maps bornée » s'arrête là : il n'y a rien à
reconstruire au-delà du code minifié, et nous ne l'avons pas exploité (règle : on ne copie pas
le code).

**Limites propres à REA**, qui justifient le repli :

- il n'expose ni saisie, ni défilement, ni navigation, ni évaluation : pas de styles
  calculés, pas d'états survol/focus/actif, pas de fermeture de modale ;
- il ne change pas la taille du viewport, le schéma de couleurs ou la préférence de
  mouvement réduit du navigateur auquel il s'attache ;
- la capture réseau ne commence qu'à l'attache, donc 0 requête dans la fenêtre
  (`prior_activity_available: false`).

`rea observe-web-session` n'a pas été utilisé : il attend une action humaine pendant la fenêtre
d'observation.

### 2.3 Repli Playwright (signalé)

Tout ce qui relève des **styles calculés, des états d'interaction, du responsive, du mode
sombre et du mouvement réduit** vient de Playwright headless (`playwright-core` piloté par le
Chrome système). Les scripts sont dans [`experiential-rea/scripts/`](experiential-rea/scripts/)
et les mesures brutes dans [`experiential-rea/preuves/`](experiential-rea/preuves/).

### 2.4 Périmètre et sobriété

- Page publique `/models` uniquement. Le `robots.txt` de la référence autorise `/` et
  n'exclut que `/api/` et `/auth/` [O].
- **Aucune connexion.** La modale de connexion qui s'ouvre seule a été fermée avec son propre
  bouton « Close sign in ». Aucun contournement (le défi Cloudflare de la modale n'a pas été
  touché).
- Environ **15 chargements de page** en une dizaine de minutes, plus quelques clics
  d'interface (tri, groupe, filtre, repli du rail). Pas de boucle, pas de parallélisme.
- Le code minifié capturé par REA (≈ 6 Mo d'évidence) **est resté hors dépôt** (`/tmp`). Seule
  une synthèse sans code est versionnée ([`preuves/rea-synthese.json`](experiential-rea/preuves/rea-synthese.json)).

Notre front a été capturé **sur le site live** <https://labellecopie.fr> (lecture seule,
anonyme), en 1440×900 et 390×844 (DPR 2, tactile).

---

## 3. Structure et mise en page

![Référence, bureau 1440×900](experiential-rea/reference/01-desktop-1440.png)

### 3.1 Grille de page [O]

- `body` : `flex min-h-dvh flex-col`, fond `#fafafa`.
- Conteneur : **grille plein écran** `h-dvh overflow-hidden`. Sous 901 px, une colonne et
  deux rangées (`auto` puis `minmax(0,1fr)`). À partir de 901 px, deux colonnes (`auto`
  puis `minmax(0,1fr)`).
- **La page ne défile jamais** : c'est `main` (`overflow-y: auto`) qui défile, et le tableau
  défile dans son propre cadre (`overflow: auto`, `scrollbar-gutter: stable`). Nous faisons
  déjà pareil (`body overflow-hidden`, `main overflow-y-auto`).
- `main` : fond `#fafafa`. Son cadre intérieur a des marges fluides :
  `padding-inline: clamp(1rem, 3vw, 1.75rem)` et
  `padding-block: clamp(1.25rem, 4vh, 1.875rem)` (soit 28 et 30 px à 1440×900). Il déclare
  `container-type: inline-size` (requêtes de conteneur possibles) [O].

### 3.2 Rail [O]

| Propriété | Valeur mesurée |
|---|---|
| Largeur | **240 px** à partir de 1280 px ; **208 px** de 901 à 1279 px ; **64 px** replié |
| Position | `sticky; top: 0; height: 100dvh`, bordure droite 1 px `#ededed`, fond `#fafafa` |
| Padding | 20 px en haut et en bas (`clamp(1rem, 3vh, 1.25rem)`), 16 px sur les côtés (12 px replié) |
| Rangée marque | grille `1fr 30px` : logo + nom en 13 px semi-gras, puis bouton « replier » 28×28, rayon 6 px, gris `#8f8f8f` qui passe à l'encre au survol ; 16 px de marge basse |
| Navigation principale | liens empilés avec 1 px d'écart ; chaque lien fait 34 px (`min-height` 32), padding 7/10 px, rayon 6 px, 13 px graisse 400, gris `#737373`, icône 16 px + libellé, 10 px d'écart |
| Lien actif | fond **accent à 8 %** (`oklab(… / 0.08)`, soit environ `#eaf3ed` sur `#fafafa`) ; `aria-current` absent [O, défaut] |
| Survol d'un lien | fond `#efefef`, texte `#0a0a0a`, transition couleurs 150 ms `cubic-bezier(.4,0,.2,1)` |
| Bas du rail | `mt-auto` : liens secondaires (GitHub avec compteur, Docs, Réglages), puis filet `border-top #ededed` + 12 px, puis bouton compte (34 px, rayon 8 px, 13 px graisse 500, encre à 70 %) |
| Replier | animation de `width` et `padding` en 160 ms `cubic-bezier(0,0,.2,1)` ; libellés masqués, icônes seules, info-bulle au survol ; état mémorisé dans un **cookie** (`explabs-sidebar-collapsed`) |

![Rail replié à 64 px](experiential-rea/reference/10-rail-replie.png)

[D] Le cookie (plutôt que `localStorage`) permet au serveur de rendre directement la bonne
largeur, sans saut au chargement.

### 3.3 En-tête de contenu (barre d'outils) [O]

Il n'y a **pas d'en-tête de page** ni de `h1` visible. Le contenu commence par une barre
d'outils sur deux rangées espacées de 12 px (`gap-3`) :

1. **Rangée 1** (`flex-wrap`, 8 px d'écart) : recherche (`grow`, max 320 px), puis à droite
   (`ml-auto`) un contrôle segmenté et deux boutons secondaires.
2. **Rangée 2** (6 px d'écart) : 7 pastilles de filtre, puis à droite un compteur 12 px
   (« 1,104 models »).
3. Puis le **cadre du tableau** (`grow`), qui occupe le reste de la hauteur et défile en
   interne. L'en-tête de colonnes est collant.

---

## 4. Tokens mesurés

Les tokens viennent des propriétés personnalisées déclarées sur `:root` (109 variables) et
des styles calculés. Les noms de la référence sont cités pour traçabilité ; les nôtres
seront en français (§13).

### 4.1 Couleurs (thème clair) [O]

| Rôle | Valeur | Usage observé |
|---|---|---|
| Fond de page, rail | `#fafafa` | `body`, `aside`, `main` |
| Surface | `#ffffff` | cadre du tableau, recherche, pastilles, popover, boutons |
| Surface douce | `#f5f5f5` | pastille neutre, tuiles d'icônes, lignes de groupe (à 60 % d'opacité : `oklab(0.970 0 0 / .6)` mesuré) |
| Surface creuse | `#f7f7f7` | (variable `--surface-sunk`, peu employée sur `/models`) |
| Survol | `#efefef` | ligne de tableau, lien du rail |
| Pressé | `#f1f1f1` | (variable `--active`) |
| Filet | `#ededed` | bordures : rail, tableau, recherche, pastilles au repos |
| Filet fort | `#e0e0e0` | boutons secondaires, pastille survolée ou ouverte |
| Filet focus | `#bdbdbd` | (variable `--line-focus`) |
| Encre | `#0a0a0a` | texte principal, fond du segment actif |
| Encre douce | encre à 66 % (≈ `#5d5d5d` sur blanc) | texte des pastilles de filtre et des options |
| Gris | `#737373` | liens du rail, pastille neutre |
| Gris pâle | `#8f8f8f` | compteur, bouton replier, nombre dans les groupes |
| Accent | `#168a49` | groupe mis en avant, pastille de statut, focus de la recherche, filtre actif |
| Accent doux | `#eafaf0` | fond de pastille accent et de filtre actif |
| Ambre | `#f5a623` | étoile « recommandé » |
| Danger, avertissement, info, violet | `#dc3c3c`, `#b45309`, `#1d4ed8`, `#7850c8` | états (peu visibles sur `/models`) |
| Voile | `#0a0a0a` à 20 % | fond derrière la modale |

**Mode sombre** [O] : chaque token a une variante (`--lightningcss-light/dark`), appliquée
selon `prefers-color-scheme: dark` (fond `#0f0f0f`, texte `#f2f2f2`).
[Capture](experiential-rea/reference/11-sombre.png).

### 4.2 Typographie [O]

| Élément | Famille | Taille / interligne | Graisse | Autres |
|---|---|---|---|---|
| Corps | Geist (variable 100–900) | 16 / 24 px | 400 | `antialiased` |
| Interface (liens, cellules, recherche, boutons, en-têtes) | Geist | **13 / 19,5 px** | 400 ; 500 en-têtes ; 600 boutons et noms | |
| Pastilles de filtre, segments, options | Geist | 12,5 / 18,75 px | 500 ; 600 segments | |
| Compteur | Geist | 12 / 18 px | 400 | `tabular-nums` |
| Pastilles de statut | Geist | 11 px | 500 | |
| Micro-libellés (séparateur « ou », intertitres de la modale) | Geist Mono | 10–11 px | 400–600 | capitales, `letter-spacing: .15em` |
| Glyphes dans les tuiles | Geist Mono | 8–9 px | 600 | |
| Titre de modale | Geist | 17 px | 600 | `tracking-tight` (−0,025 em) |

Les chiffres sont **alignés à droite en `tabular-nums`**.
Échelle Tailwind conservée (`--text-xs` 12 px à `--text-2xl` 24 px), interlignes
`--leading-tight` 1,25, `--leading-snug` 1,375 et `--leading-relaxed` 1,625.

### 4.3 Espacements et dimensions [O]

- Unité Tailwind : `--spacing: .25rem`.
- Hauteurs d'éléments interactifs : **34 px** (recherche, liens du rail, bouton compte) ;
  **30 px** (pastilles de filtre, boutons secondaires, cadre segmenté) ; **24 px**
  (option de segment) ; **28 px** (bouton replier) ; 32 px par icône dans la barre mobile.
- Tableau : en-tête 40 px (padding 10/12) ; **ligne 45 px** (padding 10/12, avec une tuile
  d'icône de 24 px) ; ligne de groupe 32,5 px (bouton pleine largeur, padding 6/16).
- Écarts : 6 px (pastilles), 8 px (rangée 1), 12 px (rangées de la barre), 10 px (icône et
  libellé du rail).

### 4.4 Rayons [O]

`4px` (tuiles d'icônes), **`6px`** (boutons, liens du rail, segments), **`8px`** (cadre du
tableau, popover, cadre segmenté, modale, bouton compte), **pilule `9999px`** (recherche,
pastilles de filtre, pastilles de statut, bouton flottant). Ce sont les valeurs par défaut de
Tailwind v4 (`rounded-sm`, `rounded-md`, `rounded-lg`, `rounded-full`) : **aucun token de rayon
n'est à créer** chez nous.

### 4.5 Ombres [O]

- Popover : `0 6px 20px rgb(20 20 18 / .08)`.
- Modale : `0 18px 50px rgb(20 20 18 / .14)`.
- Aucune ombre sur le tableau, les boutons ou les pastilles : la hiérarchie passe par les
  filets et le contraste fond `#fafafa` / surface `#fff`.

### 4.6 Mouvement [O]

- Par défaut : `150ms cubic-bezier(.4,0,.2,1)` sur les couleurs (fond, texte, bordure,
  contour).
- Segments : 200 ms. Rail : 160 ms `cubic-bezier(0,0,.2,1)` sur `width` et `padding`.
- Voile de la modale : opacité 500 ms. Bouton flottant : opacité 200 ms `ease-out` avec 320 ms
  de délai.
- 14 `@keyframes` déclarées, dont `expand`, `collapse`, `reveal`, `skeleton-shimmer`,
  `pulse-soft`, `spin`, `chipPulse`, `attention-ring`, `plan-tier-sheen`.
  [D] Elles servent au squelette de chargement, au dépliage et aux effets marketing des offres.

---

## 5. Composants et états

### 5.1 Recherche [O]

34 px, **pilule**, fond blanc, filet `#ededed`, texte 13 px, padding 36 px à gauche (loupe
16 px en absolu) et 12 px à droite, largeur `grow` plafonnée à 320 px (`sm:max-w-80`), min.
176 px. **Focus** : pas de contour (`outline: none`), la bordure passe à l'accent `#168a49`.
Le filtrage est **instantané, côté client** (75 lignes ramenées à 7 en tapant « claude »),
et **l'URL ne change pas**.

![Focus de la recherche](experiential-rea/reference/04-focus-recherche.png)

### 5.2 Contrôle segmenté [O]

Cadre blanc, filet `#ededed`, rayon 8 px, padding 2 px, hauteur 30 px. Options de 24 px,
rayon 6 px, 12,5 px graisse 600, padding 0/14 px. L'option active a un fond **encre
`#0a0a0a`** et un texte blanc ; les autres sont en gris `#737373`. Sémantique
`nav[aria-label]` + `button[aria-pressed]`. Transition 200 ms.

### 5.3 Boutons secondaires [O]

30 px, rayon 6 px, fond blanc, filet `#e0e0e0`, 13 px graisse 600, padding 0/12 px, icône 16
px + 8 px d'écart. **Aucun changement mesurable au survol** (fond, bordure et texte
identiques).

### 5.4 Pastilles de filtre [O]

| État | Fond | Bordure | Texte |
|---|---|---|---|
| Repos | `#fff` | `#ededed` | encre 66 %, 12,5 px graisse 500 |
| Survol | `#fff` | `#e0e0e0` | encre `#0a0a0a` |
| Ouverte (`aria-expanded=true`) | `#fff` | `#e0e0e0` | encre |
| **Active** (≥ 1 valeur) | **`#eafaf0`** | **accent à 40 %** | **`#168a49`**, plus un compteur (« Fournisseur 1 ») |

Dimensions : 30 px, pilule, padding 0/12 px, chevron 12 px, 6 px d'écart. Sémantique
`button[aria-expanded][aria-haspopup=listbox]`. Après une sélection, un lien « × Clear »
(12,5 px, gris) apparaît après les pastilles et le compteur devient « 29 matching ».

### 5.5 Popover de filtre [O]

![Popover ouvert](experiential-rea/reference/06-filtre-ouvert.png)
![Filtre actif](experiential-rea/reference/07-filtre-actif.png)

- Ancré sous la pastille (`position: absolute; top: 34px; z-index: 20`), **176 px** de large,
  288 px de haut avec défilement interne.
- Fond blanc, filet `#ededed`, rayon 8 px, padding vertical 4 px, ombre popover.
- Options de 31 px : case 14 px + libellé 12,5 px en encre 66 %, padding 6/12 px, 8 px
  d'écart. La valeur cochée a une case pleine accent et un texte encre.
- **Application immédiate** au clic, sans bouton Valider. **Échap ferme** le popover.
- Sémantique : `role=listbox` contenant des `button role=option` qui contiennent des cases.
  C'est un **composite incorrect** (§8), à ne pas reproduire.

### 5.6 Compteur [O]

12 px, `#8f8f8f`, `tabular-nums`, aligné à droite de la rangée 2.

### 5.7 Tableau [O]

![Survol de ligne](experiential-rea/reference/03-survol-ligne.png)

- **Cadre** : fond blanc, filet `#ededed`, rayon 8 px, `overflow: auto`,
  `scrollbar-gutter: stable` ; le tableau est en `min-w-max`, sans colonne figée.
- **En-tête** : `thead` collant (`z-index: 10`), fond blanc, 40 px. Cellules en **13 px
  graisse 500, couleur encre**, casse normale, padding 10/12 px, `scope=col`. Les colonnes
  numériques sont à droite et en `tabular-nums`.
- **Tri** : `button` dans le `th` avec un nom accessible (« Sort by context ») ; `aria-sort`
  vaut `none`, puis `descending` au 1er clic et `ascending` au 2e. Une flèche ↓ ou ↑ suit le
  libellé. Les groupes sont conservés après tri. L'URL ne change pas.
  [Capture](experiential-rea/reference/08-tri-actif.png).
- **Ligne de groupe** : 32,5 px, fond surface douce `#f5f5f5` à 60 %. Un bouton pleine largeur
  (padding 6/16 px, 6 px d'écart) contient chevron, icône, libellé 13 px semi-gras et
  nombre en gris pâle. Le groupe mis en avant a **son libellé et son icône en accent**,
  **sans fond vert**. Le repli met `aria-expanded=false`, masque les lignes et fait pivoter
  le chevron. [Capture](experiential-rea/reference/09-groupe-replie.png).
- **Ligne** : 45 px, filet bas `#ededed`. **Survol : fond `#efefef`**, curseur main. La
  ligne a `role=link` : elle est entièrement cliquable [O rôle ; D comportement, non cliqué].
- **Cellule nom** : case de comparaison 14 px dans une colonne à part, logo 16 px, nom
  **13 px graisse 600**, puis pastilles de statut.
- **Pastilles de statut** (19 px, pilule, 11 px graisse 500) :
  - accent : fond `#eafaf0`, texte `#168a49`, padding 1/6 px (« Free ») ;
  - neutre : fond `#f5f5f5`, texte `#737373`, padding 1/6 px (« zdr ») ;
  - pleine : fond `#168a49`, texte blanc, padding 1/8 px (« 10 % off »).
- **Tuiles** : 24×24 px, rayon 4 px, filet `#ededed` (logos de fournisseurs) ; variante mono
  15 px, fond `#f5f5f5`, filet `#e0e0e0`, glyphe 9 px.
- Prix barrés en `<del>` (rôle `deletion`, 22 occurrences). **Hors périmètre** : on ne
  reprend pas les prix.

---

## 6. Responsive

Points de rupture déclarés [O] : Tailwind standard (`40rem`, `48rem`, `64rem`, `80rem`,
`96rem`) plus des seuils propres `900px`/`901px` et `440px`, ainsi que
`(min-width: 640px) and (min-height: 720px)`, `(hover: hover)`,
`prefers-reduced-motion` et `prefers-color-scheme: dark`.

| Largeur | Rail | Barre d'outils | Tableau | Capture |
|---|---|---|---|---|
| ≥ 1280 | colonne de 240 px | 2 rangées | toutes colonnes ; défilement horizontal si nécessaire | [1440](experiential-rea/reference/01-desktop-1440.png), [1280](experiential-rea/reference/bp-1280.png) |
| 901–1279 | colonne de 208 px | 2 rangées | défilement horizontal (743 px visibles pour 1 193 à 1024 px) | [1024](experiential-rea/reference/bp-1024.png), [901](experiential-rea/reference/bp-901.png) |
| **900 pile** | **colonne de 208 px, mais `main` à 0 px de haut sous le pli : contenu invisible** | — | — | [900](experiential-rea/reference/bp-900.png) |
| 640–899 | **barre supérieure collante de 47 px**, icônes seules, compte à droite derrière un séparateur | 2 rangées, les pastilles restent visibles | défilement horizontal (720 px visibles pour 1 127) | [768](experiential-rea/reference/bp-768.png) |
| < 640 | barre de 47 px | recherche + bouton **« Filters »** (`aria-expanded`), les pastilles sont masquées jusqu'au clic | **3 colonnes sur 11** (nom, entrée, sortie), lignes de 41 px, défilement horizontal (356 px visibles pour 550) | [390](experiential-rea/reference/bp-390.png), [filtres ouverts](experiential-rea/reference/bp-390-filtres.png), [défilé](experiential-rea/reference/bp-390-defilement-h.png) |

Barre mobile [O] : marque 36×20 px, liens icônes de 35×32 px (rayon 6 px, actif en accent à
8 %), compte (87×34 px), et la barre défile horizontalement si elle déborde
(`max-[900px]:overflow-x-auto`).

---

## 7. Interactions et animations

| Interaction | Comportement | Statut |
|---|---|---|
| Premier chargement anonyme | La modale de connexion s'ouvre seule et prend le focus (`aria-modal`). Une clé `localStorage` horodate l'ouverture. Fermée, elle se réduit en pilule flottante en bas à droite. | [O] — **anti-modèle**, à exclure |
| Recherche | Filtre client instantané, URL inchangée | [O] |
| Pastille de filtre | Clic : popover. Clic sur une option : application immédiate, la pastille passe à l'accent avec un compteur, « × Clear » apparaît. Échap : fermeture. | [O] |
| Tri | `aria-sort` none → descending → ascending, flèche à côté du libellé, groupes conservés | [O] |
| Groupe | Bouton pleine largeur, `aria-expanded`, chevron qui pivote, lignes masquées (75 → 69 lignes) | [O] ; animation [D] (les keyframes `expand`/`collapse` existent) |
| Rail | Repli 240 → 64 px en 160 ms, info-bulles, cookie de mémorisation | [O] |
| Survol | Lignes et liens du rail `#efefef` ; pastilles : encre + filet fort ; boutons secondaires inchangés | [O] |
| Focus clavier | Ordre : recherche → segments → boutons → pastilles → boutons de tri. Contour natif `auto` partout sauf la recherche (bordure accent). | [O] |
| Mouvement réduit | Des règles `prefers-reduced-motion` existent (4), mais **la transition du rail reste à 160 ms** en mode réduit | [O] |
| Chargement | TTFB 185 ms, DOMContentLoaded 386 ms, `load` 637 ms depuis la VM (une seule mesure) | [O] |
| Paramètres d'URL `sort`, `dir`, `range`, `from`, `to`… | Lus par le bundle, mais non écrits par le tri ni la recherche sur `/models` | [O REA statique] ; [D] servent à d'autres vues (journaux, comparaison) |

Nous gardons **l'état dans l'URL** (`?q=`, filtres) : c'est mieux que la référence (lien
partageable, retour arrière, rendu serveur).

---

## 8. Accessibilité

### 8.1 Points positifs observés [O]

- Tableau avec `aria-label`, `th scope=col`, `aria-sort` sur les colonnes triables, boutons
  de tri nommés.
- Recherche étiquetée (`searchbox` « Search models »), segments en `aria-pressed`, pastilles
  et groupes en `aria-expanded`, bouton replier nommé.
- Région `alert` (`aria-live=assertive`, atomique) ; modale `dialog` + `aria-modal`.
- Cibles de 30 à 34 px au bureau et 32 px au mobile (au-dessus du minimum WCAG 2.5.8 de
  24 px).

### 8.2 Défauts observés [O] (à ne pas reproduire)

| Défaut | Preuve |
|---|---|
| **Aucun `h1`** (ni `h2`) sur la page | `document.querySelectorAll('h1,h2')` vide |
| **Pas de lien d'évitement** | aucun lien « skip » |
| `lang="en"` | attribut `html` |
| **Interactifs imbriqués** : `tr role=link` contenant un lien et une case | 14 lignes sur les 30 premières |
| `listbox` contenant des `button role=option` qui contiennent des cases | arbre d'accessibilité REA |
| Lien actif du rail **sans `aria-current`** | attributs relevés |
| Focus **laissé au navigateur** ; la recherche supprime le contour | styles calculés |
| Modale ouverte d'office, qui vole le focus | arbre REA (`focused=True`, `modal=True`) |
| Transition du rail non coupée en mouvement réduit | `transition-duration: 0.16s` sous `reducedMotion: reduce` |

### 8.3 Contrastes (WCAG 2.2, texte de 11 à 13 px, seuil AA 4,5:1)

| Paire | Référence | Nous |
|---|---|---|
| Gris pâle (compteur) sur fond | `#8f8f8f`/`#fafafa` **3,10** ✗ | `#8a8a8a`/`#fafafa` **3,31** ✗ |
| En-tête de colonne | encre ✓ | `#8a8a8a`/blanc **3,45** ✗ |
| Placeholder | — | `#a3a3a3` **2,52** ✗ |
| Tiret « — » des cellules vides | — | `#c4c4c4` **1,74** ✗ (décoratif, mais c'est la seule information visible) |
| Accent sur accent doux (pastille, groupe) | `#168a49`/`#eafaf0` **4,08** ✗ | identique **4,08** ✗ |
| Blanc sur accent (pastille pleine) | **4,41** ✗ | — |
| Gris `#737373`/`#fafafa` | **4,54** ✓ (de justesse) | `#737373`/blanc 4,74 ✓ |

Valeurs conformes proposées (calculées) : **`#6b6b6b`** pour le texte secondaire (5,11 sur
`#fafafa`, 4,89 sur `#f5f5f5`, 4,63 sur `#efefef`), et **`#13793f`** pour l'encre d'accent
(5,07 sur `#eafaf0` ; le blanc sur `#13793f` donne 5,48). `#168a49` reste utilisable pour
les bordures, icônes, filets et anneaux de focus (non-texte, ≥ 3:1).

---

## 9. Stack front observée

| Élément | Constat | Source |
|---|---|---|
| Framework | **Next.js** (haute confiance), App Router, segments `/_next/static/chunks/*`, `next-route-announcer` | [O] REA + DOM |
| Bundler | **Turbopack** (`turbopack-*.js`) | [O] REA (URL de chunk) |
| UI | **React** (confiance moyenne) | [O] REA |
| CSS | **Tailwind CSS v4** (classes utilitaires, variables `--tw-*`, variantes `max-[900px]:`, tokens `@theme`) compilé avec **Lightning CSS** (`--lightningcss-light/dark`) ; 2 feuilles, 143 Ko | [O] CSSOM ; [D] pour la chaîne de build |
| Polices | **Geist** et **Geist Mono** variables (100–900) via `next/font` (classes `geist_*-module__*__variable`, fichiers `*-s.p.*.woff2`) ; 2 woff2, 52 Ko | [O] |
| JS | 26 chunks de même origine, ≈ 1,36 Mo décodés ; **pas de source maps** | [O] REA |
| Tiers | Défi Cloudflare (iframe dans la modale), PostHog (cookie/stockage `ph_*`), Stripe (cookies `__stripe_*`) | [O] arbre REA + Playwright |
| Thème | `prefers-color-scheme` géré par tokens | [O] |

Nous sommes en **Next 16.3.6, React 19.2.4, Tailwind 4** (`apps/web/package.json`) : même famille.

---

## 10. Ce qu'on ne reprend pas

- Offres, prix, prix barrés, remises, sélecteur d'offre (Free/Pro/Max/Ultra), bouton flottant
  « Get an API key », comparaison de modèles, case « Compare ».
- La **modale de connexion ouverte d'office** et sa pilule flottante. Chez nous, la lecture ne
  demande pas de compte.
- Logo, icônes de fournisseurs, étoiles, textes, libellés anglais, fichiers de police.
- Les défauts de §8.2 et la zone morte à 900 px.
- Le tri et la recherche sans URL : nous gardons l'URL.

---

## 11. Notre front actuel

Captures du site live, 1440×900 et 390×844.

| Page | Bureau | Mobile |
|---|---|---|
| Accueil `/` | [accueil-desktop](experiential-rea/labellecopie/accueil-desktop.png) | [accueil-mobile](experiential-rea/labellecopie/accueil-mobile.png) |
| Catalogue `/?q=maths`, panneau Concours ouvert | [catalogue-desktop](experiential-rea/labellecopie/catalogue-desktop.png) | [catalogue-mobile](experiential-rea/labellecopie/catalogue-mobile.png) |
| Fiche `/epreuves/x-ens_mp_maths-a_2026?doc=sujet` | [fiche-desktop](experiential-rea/labellecopie/fiche-desktop.png) | [fiche-mobile](experiential-rea/labellecopie/fiche-mobile.png) |
| Copie `…?doc=corrige` | [copie-desktop](experiential-rea/labellecopie/copie-desktop.png) | [copie-mobile](experiential-rea/labellecopie/copie-mobile.png) |
| Compte `/compte` (anonyme) | [compte-desktop](experiential-rea/labellecopie/compte-desktop.png) | [compte-mobile](experiential-rea/labellecopie/compte-mobile.png) |
| Connexion | [compte-connexion-desktop](experiential-rea/labellecopie/compte-connexion-desktop.png) | [compte-connexion-mobile](experiential-rea/labellecopie/compte-connexion-mobile.png) |
| Inscription | [compte-inscription-desktop](experiential-rea/labellecopie/compte-inscription-desktop.png) | [compte-inscription-mobile](experiential-rea/labellecopie/compte-inscription-mobile.png) |

La vue `/compte` connectée n'a **pas été capturée** (il faudrait se connecter). Ses
recommandations sont déduites du code (`app/compte/page.tsx`).

![Accueil actuel, bureau](experiential-rea/labellecopie/accueil-desktop.png)

Mesures clés [O] (détail dans [`preuves/mesures-labellecopie.json`](experiential-rea/preuves/mesures-labellecopie.json)) :

- `body` en `system-ui` à **16,8 px** (1,05 rem), interligne 1,65, texte `#1a1a1a`, fond
  **blanc**. Sous Linux, `system-ui` donne Noto Sans : le rendu dépend de l'OS.
- Bandeau `header` de **69 px** (fond `#fafafa`) avec 3 boutons `.btn` **à angles droits**,
  de 44 px, filet `#d4d4d4`, 14,4 px. Il fait **105 px au mobile** (les boutons passent à la
  ligne).
- Aside d'accueil de **160 px** (`sm:w-40`), seulement sur `/`. Le lien actif est en
  `#eafaf0` (déjà proche de la référence). Au mobile, l'aside s'empile sous le bandeau (93 px).
- Recherche de 30 px, rayon 6 px, filet `#e0e0e0`, focus en bordure `#168a49`.
- Pastilles de filtre de 30 px, **rayon 6 px**, **graisse 600**, texte `#525252`, filet `#e0e0e0`.
- Cadre du tableau : blanc, filet `#ededed`, rayon 8 px (identique à la référence).
- En-tête de colonnes : **mono 10 px capitales, `letter-spacing` 1,2 px, `#8a8a8a`, 23 px**.
- Lignes et groupes de **27 px**, survol `#efefef` (identique à la référence).
- **Libellés de matière affichés en slug** : « chimie-a », « informatique-b », « maths-pc » à
  côté de « Maths A ».
- Fiche : pas de rail, fond blanc, `h1` de **15 px** (plus petit que le corps à 16,8 px).
  **Deux `h1`** : celui de la page et le titre `#` du Markdown.
- Copie : sommaire en carte fixe à gauche à partir de 1280 px, avec une position calculée sur
  le centrage de la fiche (`left: max(.75rem, calc((100% - 48rem)/2 - 14.75rem))`).
- Compte : titres en **serif** (`ui-serif`, 30 px et 20 px), champs à angles droits de 34 px,
  bouton « Se connecter » `.btn` de 44 px à angles droits.
- Aucune règle `prefers-color-scheme`, aucun `aria-sort`, une seule règle
  `prefers-reduced-motion` (le sommaire).

---

## 12. Tableau des écarts P0/P1/P2

**P0** : indispensable pour obtenir le style visé (coque, tokens, densité de lecture du
catalogue, ruptures introduites par la nouvelle coque).
**P1** : forte valeur, à faire dans la même série.
**P2** : finition, ou point à arbitrer.

Fichiers cités relativement à `apps/web/src/`. Les noms de tokens et de classes renvoient à §13.

### 12.1 Transversal (toutes les pages)

| ID | P | Constat chez nous [O] | Recommandation | Acceptation |
|---|---|---|---|---|
| T1 | **P0** | Bandeau `header` de 69 px (`components/NavBar.tsx`) ; rail seulement sur `/` (`app/page.tsx`) | Remplacer `NavBar` par un composant serveur **`components/Rail.tsx`** monté dans `app/layout.tsx`. Grille `h-dvh` : `grid-cols-[auto_minmax(0,1fr)]` à partir de 900 px, une colonne en dessous. Rail `.rail` : 240 px dès 1280 px, 208 px de 900 à 1279 px, `sticky top-0 h-dvh`, fond `fond`, `border-r` `filet`, padding 20/16 px. Haut : marque « La Belle Copie » (13 px graisse 600, lien `/`). Navigation principale : **Catalogue** (`/`), **S'entraîner**, **Méthode** ; avec session : **Mes dépôts**. Bas (`mt-auto`, filet haut + 12 px) : **Compte**, ou **Connexion** + **Inscription**. Supprimer `NavBar.tsx` et l'usage de `BoutonNavigation` dans l'en-tête. | Les 5 pages ont le même rail ; aucun bandeau en haut ; `main` seul défile |
| T2 | **P0** | Au mobile : bandeau 105 px + aside 93 px avant la recherche | Sous 900 px (`max-width: 899.98px`), le rail devient une **barre supérieure collante de 48 px** : marque à gauche, liens texte compacts (13 px, 32 px de haut, padding 0/10 px, rayon 6 px), compte à droite derrière un filet vertical, `overflow-x: auto` si la barre déborde. Pas d'icônes à dessiner : on garde du texte. **Un seul seuil de 900 px** (pas de paire 900/901). | À 390 px, chrome ≤ 48 px ; à 899 et 900 px, le contenu est visible (pas de zone morte) |
| T3 | **P0** | Fond blanc, encre `#1a1a1a`, alias de couleurs redondants (`craie`, `plume`, `menthe` = `#1a1a1a`) | Réécrire le bloc `@theme` de `app/globals.css` avec les tokens sémantiques de §13 (`fond`, `surface`, `filet`, `encre`, `gris`, `accent`, `accent-encre`, etc.). `body` en `bg-fond text-encre`, taille 16 px, interligne 1,5. Supprimer les alias inutilisés après recherche dans tout `src/`. Remplacer **toutes** les couleurs en dur `#…` des composants par des utilitaires de token. | `rg '#[0-9a-fA-F]{6}' src/components src/app` ne trouve plus que les exceptions documentées (KaTeX, sanguine) |
| T4 | P1 | `system-ui` (Noto Sans sous Linux, SF sous macOS, Segoe UI sous Windows) ; commentaire de `layout.tsx` : `next/font/google` casse Turbopack | Essayer le paquet npm officiel **`geist`** (licence SIL OFL, `next/font/local`, sans passer par Google). S'il compile sous `next build` (Turbopack), poser `--font-sans: var(--font-geist-sans), system-ui, …` et `--font-mono` sur Geist Mono. **Sinon, garder la pile système** et le noter. Ne jamais copier les woff2 de la référence. | Build vert ; rendu identique sous Linux et macOS, ou abandon documenté |
| T5 | P1 | `.btn` / `.btn-entete` à angles droits, 44 px, filet `#d4d4d4`, 14,4 px | Nouvelle classe **`.bouton`** : 30 px (36 px sous 640 px pour le doigt), rayon 6 px, fond `surface`, filet `filet-fort`, 13 px graisse 600, padding 0/12 px, survol fond `survol`. `.capsule` reste l'action primaire (pilule encre). Migrer `.btn` vers `.bouton` (`CopierBouton`, compte, dépôts) puis supprimer `.btn`. | Plus aucun bouton à angles droits |
| T6 | P1 | Contour natif partout, bordure verte sur la recherche, anneau vert sur `.capsule` et le sommaire seulement | Règle globale `:where(a, button, [role=tab], summary, input, select, textarea):focus-visible { outline: 2px solid var(--color-accent); outline-offset: 2px; }`. Les champs gardent en plus la bordure accent. Supprimer les règles de focus locales redondantes. | Le parcours au clavier montre le même anneau partout |
| T7 | P1 | Pas de lien d'évitement | Premier enfant de `body` : `<a href="#contenu" class="evitement">Aller au contenu</a>`, visible au focus seulement ; `main id="contenu" tabIndex={-1}` | Le 1er Tab affiche le lien, Entrée met le focus dans `main` |
| T8 | P1 | Textes sous AA : `#8a8a8a` (en-têtes, compteur, surtitres), `#a3a3a3` (placeholder), `#c4c4c4` (tiret), vert sur vert pâle à 4,08 | Texte secondaire en **`gris` `#6b6b6b`** ; texte sur `accent-doux` en **`accent-encre` `#13793f`** ; `gris-pale` `#8f8f8f` réservé au non-texte (chevrons, icônes, filets). Tiret des cellules vides : `gris` + texte masqué (« non disponible ») pour le lecteur d'écran. | Tous les textes ≥ 4,5:1 (contrôle avec l'audit axe de Chrome DevTools) |
| T9 | P2 | Une seule règle de mouvement réduit | Tokens `--duree-rapide: 150ms`, `--duree-rail: 160ms`, `--ease-standard: cubic-bezier(.4,0,.2,1)`, `--ease-sortie: cubic-bezier(0,0,.2,1)`. Transitions de couleur sur les liens, boutons et pastilles. Bloc global `@media (prefers-reduced-motion: reduce) { *, ::before, ::after { transition-duration: 0s !important; animation-duration: 0s !important; } }`. | Aucun mouvement en mode réduit |
| T10 | P2 | Pas de mode sombre (`color-scheme: light`) | Ne **pas** livrer de mode sombre maintenant (KaTeX, sélection sanguine et captures PDF à revoir). Écrire les tokens pour qu'une variante `prefers-color-scheme: dark` puisse s'ajouter dans un seul bloc plus tard. | Aucun composant n'utilise de couleur hors token (T3) |
| T11 | P2 | `viewport.themeColor` à `#ffffff` | Passer à `#fafafa` (`app/layout.tsx`) | La barre du navigateur mobile prend le gris du fond |

### 12.2 Accueil `/`

| ID | P | Constat chez nous [O] | Recommandation | Acceptation |
|---|---|---|---|---|
| A1 | **P0** | `app/page.tsx` dessine son propre `aside` (Catalogue, S'entraîner) et un `div bg-[#fafafa]` | Supprimer cet `aside`, devenu inutile avec T1. Le `h1` « Catalogue » devient un vrai titre visible en tête de contenu (20 px graisse 600, comme F2), ou reste `sr-only` si Kim préfère la sobriété de la référence ; mais **il en faut un**. Cadre de contenu : `padding-inline: clamp(1rem,3vw,1.75rem)`, `padding-block: clamp(1.25rem,4vh,1.875rem)`. | Un seul rail, un `h1` par page |
| A2 | **P0** | Recherche de 30 px à rayon 6 px, seule sur sa ligne (`max-w-72`), puis pastilles et compteur | Barre d'outils en 2 rangées, `gap` 12 px. **Rangée 1** : recherche `.recherche` (34 px, **pilule**, fond `surface`, filet `filet`, 13 px, padding gauche 36 px, loupe 16 px en `gris-pale`, `grow`, max 320 px, min 176 px ; focus : bordure `accent` + anneau T6), puis à droite le sélecteur A13. **Rangée 2** : pastilles `.filtre` (6 px d'écart), « × Effacer » si des filtres sont actifs, compteur à droite. | Mesures conformes à 1440 px ; la recherche garde son débounce de 300 ms et l'URL `?q=` |
| A3 | **P0** | En-têtes `.catalogue__entete` : mono 10 px, capitales, 1,2 px d'espacement, `#8a8a8a`, 23 px | En-têtes en **13 px graisse 500, couleur `encre`, casse normale**, padding 10/12 px, ≈ 40 px, `sticky`, fond `surface`, filet bas `filet`. Colonne Année : `text-align: right` + `tabular-nums`. Supprimer `font-family: mono`, `uppercase` et `letter-spacing` de `.catalogue__entete`. | Lecture « Filière Matière Année… » en casse normale |
| A4 | P1 | Lignes de 27 px (compactage #118) | Passer à **≈ 40 px** : `--cat-pad-y: 0.625rem`, `--cat-pad-x: 0.75rem`, interligne 19,5 px. La référence fait 45 px parce qu'elle a des tuiles de 24 px ; sans tuile, 40 px donne la même respiration. **Arbitrage Kim** : #118 voulait 27 px. À défaut, retenir 36 px (`--cat-pad-y: 0.5rem`). | Hauteur mesurée 40 px (ou 36) |
| A5 | P1 | Groupes de 27 px, fond `#fafafa` ; groupe mis en avant entièrement en `#eafaf0`, texte `#168a49` | Ligne de groupe de 32 px, fond `surface-douce` à 60 % (`bg-surface-douce/60`), bouton pleine largeur (padding 6/16 px, 6 px d'écart), chevron 12 px `gris-pale`, libellé 13 px graisse 600, nombre 12 px `gris` `tabular-nums`. Groupe mis en avant : **seulement le libellé et un glyphe** en `accent-encre`, **pas de fond vert**. Glyphe à dessiner nous-mêmes (SVG 12 px, ex. une petite plume ou un ✓), pas l'étoile de la référence. | Plus de bandeau vert plein ; libellé contrasté ≥ 4,5:1 |
| A6 | P1 | Colonne Corrigés : lien souligné « Corrigés » ; cellules vides « — » | Composant **`Pastille`** (`components/Pastille.tsx`, classes `.pastille--accent`, `--neutre`, `--pleine`). Corrigés : `accent` « Corrigé » si `avec_rapport_jury`, sinon `neutre` « Copie IA » ; « 3 corrigés » s'il y en a plusieurs. La pastille est un lien vers la fiche. Rapport absent : `neutre` « À paraître » quand l'année est l'année courante, sinon tiret `gris` + texte masqué. `pleine` réservée à un seul usage (ex. « Nouveau »), sinon non utilisée. | Pastilles de 19 px, 11 px graisse 500, rayon pilule, padding 1/6 px |
| A7 | P1 | Matières en slug (« chimie-a », « maths-pc ») | Fonction pure `libelleMatiere(slug)` dans `lib/` (tirets remplacés par des espaces, capitale initiale, lettres d'épreuve en capitales : « Chimie A », « Maths PC », « Informatique B »), appliquée quand l'API renvoie un slug. **Ajouter son test** à la liste explicite du script `test` de `package.json`. | Plus aucun slug visible dans le tableau |
| A8 | P1 | Au mobile, les 7 colonnes forcent un défilement (tableau de 694 px dans un cadre de 388 px) | Sous 640 px, ne garder que **Matière** (avec la filière en préfixe gris : « MP · Maths A »), **Année** et **Corrigé** (pastille). Masquer Filière, Sujet, Rapport et Discussions (`display: none` sur `col` et cellules) : ces pièces restent dans la fiche. | À 390 px, pas de défilement horizontal du tableau |
| A9 | P1 | Au mobile, les 4 pastilles occupent 2 lignes au-dessus du tableau | Sous 640 px : recherche + bouton `.filtre` « Filtres » (`aria-expanded`, `aria-controls`) sur une ligne ; la rangée de pastilles est masquée jusqu'au clic. Le bouton affiche le nombre de filtres actifs (« Filtres 2 »). | À 390 px, le tableau commence avant 160 px |
| A10 | P1 | Au mobile, le cadre du tableau perd ses bordures latérales et son rayon (`sm:rounded-lg`) | Garder le cadre à toutes les tailles : marge 16 px, filet `filet`, rayon 8 px | Cadre visible à 390 px |
| A11 | P2 | Compteur mono 11 px `#8a8a8a` | 12 px `font-sans`, `gris`, `tabular-nums` | — |
| A12 | P2 | Pas de tri | Tri sur **Année** et **Matière** à l'intérieur des groupes : `button` dans le `th`, `aria-sort` none → descending → ascending (descending d'abord pour Année), flèche ↓/↑ en `gris`. État dans l'URL (`?tri=annee&ordre=desc`) pour rester cohérent avec les filtres. | `aria-sort` correct, rendu serveur identique à l'URL |
| A13 | P2 | Case « Avec copie commentée » (`input type=checkbox`) | **Sélecteur segmenté** `.selecteur` « Toutes \| Avec corrigé » (`button aria-pressed`), à droite de la rangée 1, mêmes mesures que §5.2 (option active en encre/blanc). | Le paramètre `corrige=1` est conservé |

### 12.3 Catalogue (accueil filtré : recherche, panneau ouvert, filtres actifs)

| ID | P | Constat chez nous [O] | Recommandation | Acceptation |
|---|---|---|---|---|
| CAT1 | **P0** | Panneau pleine largeur sous les pastilles (`FiltresCatalogue.tsx`), 2 colonnes, « Tout sélectionner / désélectionner » + « Valider » ; il pousse le tableau de ≈ 170 px | **Popover ancré** sous la pastille (`.popover-filtre`) : `position: absolute; top: calc(100% + 4px)`, `min-width: 13rem`, `max-height: 20rem`, défilement interne, fond `surface`, filet `filet`, rayon 8 px, `--ombre-popover`, `z-index: 20`. Options de 32 px (case 14 px + libellé 12,5 px, padding 6/12 px). Sémantique : **`role="dialog"` non modal** étiqueté par la pastille, contenant un `fieldset` + `legend` masquée et des cases natives (pas de `listbox`). Échap et clic extérieur ferment (déjà codés), et le focus revient sur la pastille. Au mobile (< 640 px) : même popover en pleine largeur de la barre. | Le tableau ne bouge pas à l'ouverture |
| CAT2 | P1 | La pastille ouverte a une bordure noire ; aucun état « actif » (les valeurs vont dans une rangée de tags) | États de `.filtre` (§13.2). Repos : filet `filet`, texte `encre-douce`. Survol et ouverte : filet `filet-fort`, texte `encre`. **Active** : fond `accent-doux`, filet accent à 40 %, texte `accent-encre`, et **compteur** (« Concours 2 »). Lien « × Effacer » (12,5 px, `gris`) après la dernière pastille dès qu'un filtre est actif (remplace « Tout supprimer »). | État actif visible sans ouvrir le popover |
| CAT3 | P1 | Application au bouton « Valider » | **Application immédiate** à chaque case : `router.replace(hrefFiltres(…), { scroll: false })` avec un regroupement de 250 ms pour enchaîner plusieurs cases ; le popover reste ouvert. Garder « Tout sélectionner / désélectionner » en pied de popover (12,5 px, `gris`). | Une case cochée met à jour l'URL et le tableau sans fermer le popover |
| CAT4 | P2 | Rangée de tags (« Recherche : maths × ») sous les pastilles | La garder pour la recherche seulement (la référence n'en a pas, mais une recherche active doit rester visible et effaçable) ; les filtres sont visibles par CAT2. Tag : `.pastille--neutre` + bouton × de 24 px minimum. | — |
| CAT5 | P2 | État vide : paragraphe gris + lien « Tout supprimer » | Dans le cadre du tableau : texte 13 px `gris` centré, avec le lien « Effacer les filtres » en `.bouton` | — |

### 12.4 Fiche d'épreuve `/epreuves/[slug]`

| ID | P | Constat chez nous [O] | Recommandation | Acceptation |
|---|---|---|---|---|
| F1 | **P0** | Pas de rail, fond blanc, colonne `max-w-3xl` centrée dans la page | Dans la coque T1 : fond `fond`, colonne de lecture `max-width: 48rem`. En-tête de fiche sur le fond ; **document dans une carte** `.surface` (fond `surface`, filet `filet`, rayon 8 px, padding 24 px, 16 px sous 640 px). | La fiche a le rail et le fond gris ; le texte est sur blanc |
| F2 | **P0** | `h1` de 15 px graisse 500, plus petit que le corps ; **deux `h1`** (page + titre `#` du Markdown) | `h1` de page en **20 px graisse 600**, `tracking-tight`, interligne 1,3. Dans `CopieViewer` / le rendu Markdown, **rétrograder** `#` en `h2` (et décaler les niveaux suivants), ou le rendre en `p.document__titre`. | Un seul `h1` par page ; titre plus grand que le corps |
| F3 | P1 | Onglets Sujet / Corrigés / Discussions soulignés (`.segments`), 13 px, gris `#5f5f5f` | Sélecteur segmenté **`.selecteur`** (§13.2) : cadre 30 px, options 24 px, l'actif en encre/blanc. Sémantique `tablist`/`tab` inchangée (`aria-selected`), navigation aux flèches gauche/droite si ce n'est pas déjà le cas. `.segments` reste réservé aux usages qui n'ont pas migré, puis disparaît. | Onglets lisibles comme un sélecteur, `aria-selected` intact |
| F4 | P1 | Ligne « Markdown · Ouvrir le PDF » en liens soulignés, puis, à droite, Lecture/Source soulignés et « Copier le Markdown » `.btn` (`DocumentPanneau.tsx`, `EpreuveTabs.tsx`) | **Barre d'outils de document** sur une ligne, au-dessus de la carte : à gauche Lecture/Source en `.selecteur` (liens avec `aria-pressed`, comme aujourd'hui) ; à droite des `.bouton` : « Markdown », « PDF », « Copier ». Sous 640 px : passage à la ligne, sélecteur en premier. | Une seule rangée de 30 px au bureau |
| F5 | P1 | Lien « ← Catalogue », surtitre mono 10 px capitales `#8a8a8a` (« X-ENS · MP · 2026 ») | Fil d'Ariane `nav aria-label="Fil d'Ariane"` en 12,5 px `gris` (« Catalogue / X-ENS / MP »), puis le `h1`, puis des **pastilles neutres** pour le concours, la filière et l'année. | Surtitre lisible ≥ 4,5:1 |
| F6 | P1 | « Déposer ma copie » : lien gris souligné | `.capsule` (action primaire de la page) à droite du `h1` au bureau, sous le titre au mobile | — |
| F7 | P2 | Voisines « ← informatique-c 2026 / maths-pc 2026 → » en liens soulignés (`VoisinesEpreuve.tsx`) | Deux `.bouton` compacts (flèche + libellé) alignés à droite de la barre de titre au bureau, avec libellé de matière via A7 | — |

### 12.5 Copie (onglet Corrigé)

| ID | P | Constat chez nous [O] | Recommandation | Acceptation |
|---|---|---|---|---|
| CO1 | **P0** | Dès 1280 px, `.sommaire` est fixe à `top: 4.75rem` (hauteur du bandeau) et à une gauche calculée sur le centrage de la fiche dans **toute la fenêtre**. Avec le rail T1, il le chevauche. | Mettre le sommaire **dans la grille de la fiche** : à partir de 1280 px, `grid-template-columns: 14rem minmax(0, 48rem)` avec 24 px d'écart, et sommaire en `position: sticky; top: <padding du cadre>` dans `main` (plus de `fixed` ni de `left` calculé). Sous 1280 px : tiroir actuel, ancré **à droite du rail** sur 900–1279 px (`left: <largeur du rail>`), et à gauche sous 900 px. | À 1280 et 1440 px, sommaire et rail ne se chevauchent pas ; à 1024 px le tiroir s'ouvre à côté du rail |
| CO2 | **P0** | `.question-bloc` fixe sur `left: 0; right: 0` | À partir de 900 px, `left: var(--largeur-rail)` (variable posée par la coque, 240 ou 208 px, ou 64 px si le rail est replié) ; cadre centré sur la colonne de lecture. `--largeur-rail` doit être unique (§13.1). | La barre ne recouvre jamais le rail |
| CO3 | P1 | Sommaire : lien actif `#f7f4f4` + filet gauche sanguine, liens de 44 px | Aligner sur les liens du rail : 32 px, rayon 6 px, 13 px, actif en fond `presse` (`#f1f1f1`) + `encre` graisse 600 + `aria-current="location"` (déjà présent). Le **sanguine reste réservé à la sélection des blocs** de la copie. Titre « Sommaire » en 12 px graisse 600 `gris` (plus de mono capitales). | — |
| CO4 | P2 | Bouton « Sommaire » mobile : pilule de 44 px | `.bouton` de 36 px, garder `sticky` | — |
| CO5 | P2 | Retours à la ligne durs au milieu des phrases (« parution attendue / à l'automne », capture copie-desktop) | Hors périmètre visuel : vient du découpage « une ligne Markdown = un bloc » (#147). **Signaler à Kim** ; ne pas corriger dans ce chantier sans arbitrage. | — |

### 12.6 Compte `/compte`, `/compte/connexion`, `/compte/inscription`

| ID | P | Constat chez nous [O] | Recommandation | Acceptation |
|---|---|---|---|---|
| CP1 | **P0** | Pas de rail, fond blanc, formulaire libre sur la page | Dans la coque T1, fond `fond`. Connexion et inscription : **carte formulaire** centrée, `width: min(400px, 100%)`, fond `surface`, filet `filet`, rayon 8 px. En-tête de carte (padding 16/24 px, filet bas) avec le `h1` en 17 px graisse 600 ; corps en padding 24 px. **Pas de modale, rien d'ouvert d'office.** `/compte` connecté : une carte `.surface` par section (Mes dépôts, Rôle, Données, Mot de passe, Session, Suppression), 16 px d'écart, `h2` en 15 px graisse 600. | Les 3 pages ont le rail ; le formulaire est une carte |
| CP2 | P1 | Titres en serif (`font-serif`, `ui-serif`) sur le compte uniquement | `font-sans` partout hors de la prose de copie (`.copie-prose` garde `--font-display` si Kim le souhaite) | Plus de serif hors `.copie-prose` |
| CP3 | P1 | Champs à angles droits de 34 px, libellés 14 px | Classe **`.champ`** : 36 px, rayon 6 px, fond `surface`, filet `filet-fort`, 16 px de texte au mobile (évite le zoom iOS), 14 px au bureau ; focus : bordure `accent` + anneau T6. Libellé 12,5 px graisse 500 `encre` au-dessus, 6 px d'écart ; aide et erreur en 12 px (`gris`, `danger`). | — |
| CP4 | P1 | « Se connecter » `.btn` de 44 px ; bouton Google séparé sous un `h2` | Bouton de soumission `.capsule` **pleine largeur**, 40 px, 14 px graisse 600. Fournisseurs (`components/Fournisseurs.tsx`) en `.bouton` pleine largeur de 40 px, **au-dessus** du formulaire e-mail, séparés par un filet « ou » (11 px mono capitales `gris`, filets `filet` de chaque côté), comme le patron observé dans la modale de la référence, sans en reprendre les textes. | — |
| CP5 | P2 | Inscription : la longue mention RGPD précède le formulaire (au mobile, le formulaire est hors écran) | Formulaire d'abord, puis la mention en `<details>` (« Mention d'information sur vos données ») ouverte par défaut au bureau, avec un lien court juste au-dessus du bouton. **À valider par Kim** (obligation d'information au point de collecte). | — |
| CP6 | P2 | Vue connectée non capturée | Vérifier visuellement après CP1 avec un compte de test local (`make dev`) | Capture 1440 et 390 jointe à la PR de l'étape 2 |

### 12.7 Décompte

| Priorité | Transversal | Accueil | Catalogue | Fiche | Copie | Compte | Total |
|---|---|---|---|---|---|---|---|
| P0 | 3 | 3 | 1 | 2 | 2 | 1 | **12** |
| P1 | 5 | 7 | 2 | 4 | 1 | 3 | **22** |
| P2 | 3 | 3 | 2 | 1 | 2 | 2 | **13** |

---

## 13. Tokens cibles et classes à créer

Valeurs **mesurées** (§4), corrigées pour l'AA quand c'est nécessaire (§8.3). Les noms sont à
nous. Avec Tailwind v4, chaque `--color-x` de `@theme` génère `bg-x`, `text-x`, `border-x`.

### 13.1 Bloc `@theme` proposé pour `app/globals.css`

```css
@theme {
  --font-sans: system-ui, ui-sans-serif, "Segoe UI", Helvetica, Arial, sans-serif; /* ou Geist, cf. T4 */
  --font-mono: ui-monospace, "SFMono-Regular", Menlo, Consolas, monospace;
  --font-display: ui-serif, Georgia, "Times New Roman", serif; /* prose de copie seulement */

  /* Surfaces */
  --color-fond: #fafafa;           /* page, rail, barre mobile */
  --color-surface: #ffffff;        /* cartes, tableau, champs, popovers */
  --color-surface-douce: #f5f5f5;  /* pastille neutre, lignes de groupe (à 60 %) */
  --color-survol: #efefef;
  --color-presse: #f1f1f1;

  /* Filets */
  --color-filet: #ededed;
  --color-filet-fort: #e0e0e0;
  --color-filet-focus: #bdbdbd;

  /* Texte */
  --color-encre: #0a0a0a;
  --color-encre-douce: rgb(10 10 10 / 0.66);
  --color-gris: #6b6b6b;          /* texte secondaire, AA sur toutes les surfaces */
  --color-gris-pale: #8f8f8f;     /* non-texte uniquement */

  /* Accent */
  --color-accent: #168a49;        /* bordures, icônes, focus */
  --color-accent-encre: #13793f;  /* texte sur accent-doux, fond sous texte blanc */
  --color-accent-doux: #eafaf0;

  /* Propres à La Belle Copie */
  --color-sanguine: #6b2d2d;      /* sélection de blocs dans la copie */
  --color-danger: #b42318;

  /* Ombres */
  --shadow-popover: 0 6px 20px rgb(20 20 18 / 0.08);
  --shadow-overlay: 0 18px 50px rgb(20 20 18 / 0.14);

  /* Mouvement */
  --ease-standard: cubic-bezier(0.4, 0, 0.2, 1);
  --ease-sortie: cubic-bezier(0, 0, 0.2, 1);
}

:root {
  --largeur-rail: 0px;
  --duree-rapide: 150ms;
  --duree-rail: 160ms;
}
@media (min-width: 900px) { :root { --largeur-rail: 208px; } }
@media (min-width: 1280px) { :root { --largeur-rail: 240px; } }
/* Rail replié : la coque pose data-rail="replie" sur <body>, lu depuis un cookie côté serveur. */
```

Rayons : utiliser les défauts Tailwind, qui sont exactement ceux de la référence
(`rounded-sm` 4 px, `rounded-md` 6 px, `rounded-lg` 8 px, `rounded-full`). `--color-danger`
`#b42318` est une proposition (6,57:1 sur blanc), plus sûre que le `#dc3c3c` de la référence
(4,42:1, sous AA).

### 13.2 Classes à créer (dans `globals.css`, nommage BEM français comme `.catalogue__*`)

| Classe | Spécification |
|---|---|
| `.rail`, `.rail__marque`, `.rail__nav`, `.rail__lien`, `.rail__bas` | §3.2 et T1. `.rail__lien` : 34 px, padding 7/10 px, rayon 6 px, 13 px, `gris` ; survol `survol` + `encre` ; `[aria-current=page]` : fond `accent-doux`, texte `accent-encre`, graisse 500. Sous 900 px : barre de 48 px (T2). |
| `.evitement` | Lien d'évitement (T7) : hors écran, puis `position: fixed; top: 8px; left: 8px` au focus, `.capsule`. |
| `.recherche` | A2. |
| `.filtre` (+ `[aria-expanded=true]`, `.filtre--actif`, `.filtre__compte`) | §5.4 et CAT2 : 30 px, pilule, padding 0/12 px, 12,5 px graisse 500, chevron 12 px. |
| `.popover-filtre` | CAT1. |
| `.selecteur`, `.selecteur__option` | §5.2 : cadre `surface` + `filet`, rayon 8 px, padding 2 px, 30 px ; option 24 px, rayon 6 px, 12,5 px graisse 600, `gris` ; `[aria-pressed=true]`, `[aria-selected=true]` et `[aria-current=page]` en fond `encre`, texte blanc ; transition 200 ms. |
| `.bouton` | T5. |
| `.pastille`, `.pastille--accent`, `--neutre`, `--pleine` | §5.7 et A6 : 19 px, pilule, 11 px graisse 500, padding 1/6 px (1/8 px pour `--pleine`). Accent : fond `accent-doux`, texte `accent-encre`. Neutre : fond `surface-douce`, texte `gris`. Pleine : fond `accent-encre`, texte blanc. |
| `.surface` | Carte : fond `surface`, filet `filet`, rayon 8 px. |
| `.champ` | CP3. |
| `.catalogue__*` (existantes) | A3, A4, A5 et A8 : réécrire les en-têtes, les paddings et les groupes ; supprimer `.catalogue__groupe--vive` (fond vert). |

---

## 14. Plan d'implémentation et vérifications

Avant d'écrire du code Next, lire `apps/web/AGENTS.md` (cette version de Next.js diverge de
la documentation habituelle : consulter `node_modules/next/dist/docs/`).

Ordre conseillé, **un commit par lot** :

1. **Tokens** (T3, T8, T9, T11) : `globals.css`, remplacement des couleurs en dur.
   Aucun changement de mise en page.
2. **Coque** (T1, T2, T6, T7, A1, F1, CP1) : `layout.tsx`, `Rail.tsx`, suppression de
   `NavBar`, aside retiré de `page.tsx`. Recaler tout de suite **CO1 et CO2** dans le même lot,
   sinon la copie casse.
3. **Catalogue** (A2 à A13, CAT1 à CAT5) : `FiltresCatalogue.tsx`, `TableauCatalogue.tsx`,
   `.catalogue*`, `Pastille.tsx`, `lib/` pour A7 (avec son test ajouté au script `test`).
4. **Fiche et copie** (F2 à F7, CO3 à CO5) : `epreuves/[slug]/page.tsx`, `EpreuveTabs.tsx`,
   `DocumentPanneau.tsx`, `CopierBouton.tsx`, `VoisinesEpreuve.tsx`, `SommaireCopie.tsx`,
   `QuestionBlocs.tsx`.
5. **Compte** (CP2 à CP6) : `app/compte/**`, `Fournisseurs.tsx`.
6. **Police** (T4) : en dernier, isolée, réversible.

Vérifications à chaque lot (`cd apps/web`) :

- `npm run lint`, `npm test`, `npm run build` (CI `web.yml`) ;
- captures à **1440, 1280, 1024, 900, 899, 768 et 390 px** des 5 pages, comparées à
  `experiential-rea/labellecopie/` ;
- parcours au clavier : lien d'évitement, rail, recherche, pastilles, popover (Échap rend le
  focus), en-têtes triables, onglets ;
- à 390 px, `main` n'a pas de défilement horizontal (`main.scrollWidth === main.clientWidth`) ;
- contrastes : audit axe ou Lighthouse sans erreur de contraste ;
- mouvement réduit émulé : aucune transition.

Points à faire arbitrer par Kim (à remonter dans la PR de l'étape 2) : densité des lignes (A4),
visibilité du `h1` de l'accueil (A1), police Geist (T4), mention RGPD (CP5), retours à la ligne
de la prose (CO5).

---

## 15. Annexes : reproductibilité et fichiers

### 15.1 Commandes

```bash
# Node compatible REA (le Node de /exec-daemon est en 22.14)
export PATH="$HOME/.nvm/versions/node/v22.22.2/bin:$PATH"
npm install --global rea-agents@latest            # 5.0.0

# Navigateur dédié, débogage sur la boucle locale uniquement
google-chrome --headless=new --no-sandbox \
  --remote-debugging-address=127.0.0.1 --remote-debugging-port=9222 \
  --user-data-dir=/tmp/rea-profile --window-size=1440,900 \
  https://platform.experientiallabs.ai/models

rea list-browser-targets http://127.0.0.1:9222 --json
rea inspect-web-page http://127.0.0.1:9222 <TARGET> --observation-ms 3000 \
  --include-accessibility-text --include-script-sources --json > inspect.json
rea analyze-web-bundle http://127.0.0.1:9222 <TARGET> --observation-ms 2000 \
  --fetch-source-maps --json > bundle.json
rea capture-web-screenshot http://127.0.0.1:9222 <TARGET> --json > shot.json

# Repli Playwright (hors dépôt)
mkdir -p /tmp/pw && cd /tmp/pw && npm init -y && npm install playwright-core
node measure-ref.mjs   # et les autres scripts de experiential-rea/scripts/
```

Les scripts écrivent dans `/tmp/rea-out/` et utilisent `/usr/local/bin/google-chrome`.

### 15.2 Contenu du dossier

| Chemin | Contenu |
|---|---|
| `experiential-rea/reference/` | 20 captures de la référence : bureau, états (survol, focus, recherche, filtre ouvert ou actif, tri, groupe replié, rail replié), sombre, points de rupture 1280, 1024, 901, 900, 768 et 390 |
| `experiential-rea/labellecopie/` | 17 captures de notre site live : 7 pages en bureau et en mobile, plus focus et survol |
| `experiential-rea/preuves/rea-synthese.json` | Identifiants d'évidence REA, rôles d'accessibilité, ressources, empreintes, source maps (sans code) |
| `experiential-rea/preuves/mesures-reference.json` | Styles calculés, survols, ordre de focus, tri, groupes, responsive (Playwright) |
| `experiential-rea/preuves/mesures-labellecopie.json` | Mêmes mesures sur notre site |
| `experiential-rea/scripts/*.mjs` | Scripts Playwright de mesure et de capture |
