/**
 * Gabarits HTML de base : échappement, métadonnées `<head>`, JSON-LD,
 * `BarreNavigation`, `PiedDePage` et squelette de document (`RootLayout`).
 */
import {
  HREF_CATALOGUE,
  HREF_CONTRIBUER,
  HREF_METHODE,
  HREF_SOUTENIR,
  HREF_STATISTIQUES,
  IDS_RECHERCHE_BANDEAU,
  LIBELLE_CONTRIBUER,
  LIBELLE_DON,
  LIBELLE_SOUTENIR,
  LIENS_NAV,
  PLACEHOLDER_RECHERCHE,
  TITRE_CATEGORIES,
} from "../lib/accueil.ts";
import type { Famille } from "../lib/banques.ts";
import { hrefFiltres, toutSupprimer } from "../lib/filtres.ts";
import { MARQUE } from "../lib/marque.ts";
import { LIENS_LEGAUX } from "../lib/pagesLegales.ts";
import type { ColonnePied } from "../lib/recherche.ts";
import { ariaCourant, type SectionRail } from "../lib/sectionRail.ts";
import {
  DESCRIPTION_SITE,
  IMAGE_ACCUEIL_META,
  urlAbsolue,
  type MetaPage,
} from "../lib/seo.ts";
import {
  CHOIX_THEME,
  CHOIX_THEME_DEFAUT,
  couleursTheme,
  LIBELLES_THEME,
  schemaCouleurs,
  SCRIPT_THEME,
} from "../lib/theme.ts";
import { echHtml } from "./markdownServeur.ts";
import {
  iconeAjout,
  iconeCoeur,
  iconeDon,
  iconeLivre,
  iconeLoupe,
  iconeMenu,
  iconeStatistiques,
  iconeTheme,
} from "./icones.ts";

export { echHtml };

export function jsonLd(data: unknown): string {
  const brut = JSON.stringify(data).replace(/</g, "\\u003c");
  return `<script type="application/ld+json">${brut}</script>`;
}

export type FamilleMenu = { id: Famille; libelle: string };

const COURTS: Partial<Record<Famille, string>> = {
  lettres: "Lettres",
  "post-bac": "Post-bac",
  "examens-scolaires": "Bac, brevet",
  "diplomes-professionnels": "Diplômes pro",
  "arts-culture": "Arts",
  "competitions-scolaires": "Compétitions",
};

function titreComplet(title: MetaPage["title"]): string {
  if (typeof title === "string") return `${title} — ${MARQUE}`;
  return title.absolute;
}

function rendreHead(meta: MetaPage, versionAssets: string, avecKatexCss: boolean): string {
  const titre = titreComplet(meta.title);
  const desc = meta.description ?? DESCRIPTION_SITE;
  const og = meta.openGraph;
  const tw = meta.twitter;
  const ogImage = og?.images?.[0] ?? IMAGE_ACCUEIL_META;
  const ogImageUrl = urlAbsolue(ogImage.url);
  const robots = meta.robots ?? { index: true, follow: true };
  const robotsVal = `${robots.index ? "index" : "noindex"}, ${robots.follow ? "follow" : "nofollow"}`;
  const v = versionAssets ? `?v=${echHtml(versionAssets)}` : "";

  const parties: string[] = [
    `<meta charset="utf-8">`,
    `<meta name="viewport" content="width=device-width, initial-scale=1">`,
    `<title>${echHtml(titre)}</title>`,
    `<meta name="description" content="${echHtml(desc)}">`,
    `<meta name="robots" content="${robotsVal}">`,
    `<meta name="color-scheme" content="${schemaCouleurs(CHOIX_THEME_DEFAUT)}">`,
  ];

  for (const c of couleursTheme(CHOIX_THEME_DEFAUT)) {
    const media = c.media ? ` media="${echHtml(c.media)}"` : "";
    parties.push(`<meta name="theme-color"${media} content="${echHtml(c.color)}">`);
  }

  if (meta.alternates?.canonical) {
    parties.push(`<link rel="canonical" href="${echHtml(meta.alternates.canonical)}">`);
  }
  if (meta.alternates?.types) {
    for (const [type, href] of Object.entries(meta.alternates.types)) {
      parties.push(`<link rel="alternate" type="${echHtml(type)}" href="${echHtml(href)}">`);
    }
  }

  parties.push(
    `<meta property="og:type" content="${echHtml(og?.type ?? "website")}">`,
    `<meta property="og:site_name" content="${echHtml(og?.siteName ?? MARQUE)}">`,
    `<meta property="og:locale" content="${echHtml(og?.locale ?? "fr_FR")}">`,
    `<meta property="og:title" content="${echHtml(og?.title ?? titre)}">`,
    `<meta property="og:description" content="${echHtml(og?.description ?? desc)}">`,
    `<meta property="og:url" content="${echHtml(og?.url ?? urlAbsolue("/"))}">`,
    `<meta property="og:image" content="${echHtml(ogImageUrl)}">`,
    `<meta property="og:image:width" content="${ogImage.width}">`,
    `<meta property="og:image:height" content="${ogImage.height}">`,
    `<meta property="og:image:alt" content="${echHtml(ogImage.alt)}">`,
    `<meta name="twitter:card" content="${echHtml(tw?.card ?? "summary_large_image")}">`,
    `<meta name="twitter:title" content="${echHtml(tw?.title ?? og?.title ?? titre)}">`,
    `<meta name="twitter:description" content="${echHtml(tw?.description ?? og?.description ?? desc)}">`,
    `<meta name="twitter:image" content="${echHtml(ogImageUrl)}">`,
    `<link rel="icon" href="/favicon.ico">`,
    `<link rel="stylesheet" href="/_next/static/app.css${v}">`,
  );
  if (avecKatexCss) {
    parties.push(`<link rel="stylesheet" href="/_next/static/katex/katex.min.css${v}">`);
  }
  parties.push(`<script>${SCRIPT_THEME}</script>`);
  return parties.join("\n");
}

function lienBarre(href: string, section: SectionRail, chemin: string, className: string, contenuHtml: string): string {
  const courant = ariaCourant(chemin, href, section);
  const attr = courant ? ` aria-current="${courant}"` : "";
  return `<a href="${echHtml(href)}" class="${className}"${attr}>${contenuHtml}</a>`;
}

function rendreSelecteurTheme(): string {
  const boutons = CHOIX_THEME.map(
    (option) =>
      `<button type="button" class="selecteur-theme__option" data-choix-theme="${option}" aria-pressed="${option === CHOIX_THEME_DEFAUT ? "true" : "false"}" title="Thème : ${LIBELLES_THEME[option]}">${iconeTheme(option)}<span class="sr-only">${LIBELLES_THEME[option]}</span></button>`,
  ).join("");
  return `<div role="group" aria-label="Thème d'affichage" class="selecteur-theme">${boutons}</div>`;
}

function rendreBarreNavigation(
  soutenir: boolean,
  familles: readonly FamilleMenu[],
  chemin: string,
  q: string,
): string {
  const menuId = "menu-lateral-principal";
  const rechercheId = "recherche-bandeau-champ";
  const liensNav = LIENS_NAV.map((lien) =>
    lienBarre(lien.href, lien.section, chemin, "entete__lien", echHtml(lien.libelle)),
  ).join("");
  const cta = lienBarre(HREF_SOUTENIR, "soutenir", chemin, "capsule entete__cta", `${echHtml(LIBELLE_DON)}${iconeCoeur()}`);
  const valeurQ = chemin === HREF_CATALOGUE ? q : "";

  const categoriesMenu =
    familles.length > 0
      ? `<nav aria-labelledby="${menuId}-categories" class="menu-lateral__categories"><h2 id="${menuId}-categories" class="menu-lateral__intertitre">${echHtml(TITRE_CATEGORIES)}</h2><ul role="list">${familles
          .map(
            (f) =>
              `<li><a href="${echHtml(hrefFiltres({ ...toutSupprimer(), famille: f.id }))}" class="menu-lateral__categorie">${echHtml(f.libelle)}</a></li>`,
          )
          .join("")}</ul></nav>`
      : "";

  const barreCategories =
    familles.length > 0
      ? `<nav class="entete__categories" aria-label="Catégories de concours"><ul role="list">${familles
          .map((f) => {
            const court = COURTS[f.id];
            const titreAttr = court ? ` title="${echHtml(f.libelle)}"` : "";
            return `<li><a href="${echHtml(hrefFiltres({ ...toutSupprimer(), famille: f.id }))}"${titreAttr}>${echHtml(court ?? f.libelle)}</a></li>`;
          })
          .join("")}</ul></nav>`
      : "";

  return `<header class="entete">
<div class="entete__ligne">
<div class="entete__haut">
<a href="/" class="entete__marque">${echHtml(MARQUE)}</a>
<nav class="entete__liens" aria-label="Navigation principale">${liensNav}</nav>
${cta}
</div>
<div class="entete__barre">
<a href="${HREF_CATALOGUE}" class="entete__icone" role="button" aria-haspopup="dialog" aria-controls="${menuId}" data-ouvrir-menu="${menuId}">${iconeMenu(false, 24)}<span class="sr-only">Ouvrir le menu</span></a>
<form id="${IDS_RECHERCHE_BANDEAU[0]}" role="search" aria-label="Rechercher une épreuve" action="${HREF_CATALOGUE}" method="get" class="entete__recherche">
<label for="${rechercheId}" class="sr-only">Rechercher une épreuve</label>
<input id="${rechercheId}" type="search" name="q" value="${echHtml(valeurQ)}" placeholder="${echHtml(PLACEHOLDER_RECHERCHE)}" class="entete__recherche-champ" autocomplete="off" enterkeyhint="search">
<button type="submit" class="entete__recherche-bouton">${iconeLoupe(18)}<span class="sr-only">Rechercher</span></button>
</form>
</div>
</div>
<dialog id="${menuId}" class="menu-lateral" aria-label="Menu">
<div class="menu-lateral__contenu">
<div class="menu-lateral__tete">
<a href="/" class="menu-lateral__marque">${echHtml(MARQUE)}</a>
<form method="dialog"><button type="submit" class="entete__icone">${iconeMenu(true, 22)}<span class="sr-only">Fermer le menu</span></button></form>
</div>
<nav aria-label="Menu" class="menu-lateral__nav">
<ul role="list">
<li>${lienBarre(HREF_CONTRIBUER, "contribuer", chemin, "menu-lateral__ligne", `${iconeAjout()}${echHtml(LIBELLE_CONTRIBUER)}`)}</li>
<li>${lienBarre(HREF_CATALOGUE, "catalogue", chemin, "menu-lateral__ligne", `${iconeLoupe(20)}Rechercher`)}</li>
</ul>
<hr>
<ul role="list">
<li>${lienBarre(HREF_METHODE, "methode", chemin, "menu-lateral__ligne", `${iconeLivre()}Méthode`)}</li>
<li>${lienBarre(HREF_STATISTIQUES, "statistiques", chemin, "menu-lateral__ligne", `${iconeStatistiques()}Statistiques`)}</li>
${soutenir ? `<li>${lienBarre(HREF_SOUTENIR, "soutenir", chemin, "menu-lateral__ligne", `${iconeDon()}${echHtml(LIBELLE_SOUTENIR)}`)}</li>` : ""}
</ul>
</nav>
<hr>
<div class="menu-lateral__reglage"><span>Thème</span>${rendreSelecteurTheme()}</div>
<hr>
${categoriesMenu}
</div>
</dialog>
</header>${barreCategories}`;
}

function rendrePiedDePage(soutenir: boolean, colonnes: readonly ColonnePied[]): string {
  const liens = [
    { href: HREF_CONTRIBUER, libelle: LIBELLE_CONTRIBUER },
    { href: HREF_METHODE, libelle: "Méthode" },
    { href: HREF_STATISTIQUES, libelle: "Statistiques" },
    ...LIENS_LEGAUX,
    ...(soutenir ? [{ href: HREF_SOUTENIR, libelle: LIBELLE_SOUTENIR }] : []),
  ];

  const navColonnes =
    colonnes.length > 0
      ? `<nav aria-label="Concours par catégorie" class="pied__colonnes">${colonnes
          .map(
            (col) =>
              `<section class="pied__colonne"><h2 class="pied__famille"><a href="${echHtml(hrefFiltres({ ...toutSupprimer(), famille: col.id }))}">${echHtml(col.libelle)}</a></h2><ul role="list">${col.concours
                .map(
                  (c) =>
                    `<li><a href="${echHtml(hrefFiltres({ ...toutSupprimer(), famille: col.id, concours: [c] }))}">${echHtml(c)}</a></li>`,
                )
                .join("")}</ul></section>`,
          )
          .join("")}</nav>`
      : "";

  const navBas = `<nav aria-label="Pied de page" class="pied__bas"><ul class="pied__liens" role="list">${liens
    .map((l) => `<li><a href="${echHtml(l.href)}">${echHtml(l.libelle)}</a></li>`)
    .join("")}</ul><p class="pied__marque">${echHtml(MARQUE)}</p></nav>`;

  return `<footer class="pied">${navColonnes}${navBas}</footer>`;
}

export function rendreDocument(opts: {
  meta: MetaPage;
  corps: string;
  chemin: string;
  q?: string;
  familles: readonly FamilleMenu[];
  colonnes: readonly ColonnePied[];
  soutenir: boolean;
  versionAssets: string;
  avecKatexCss?: boolean;
}): string {
  const v = opts.versionAssets ? `?v=${echHtml(opts.versionAssets)}` : "";
  return `<!DOCTYPE html>
<html lang="fr">
<head>
${rendreHead(opts.meta, opts.versionAssets, Boolean(opts.avecKatexCss))}
</head>
<body>
<a href="#contenu" class="evitement capsule">Aller au contenu</a>
${rendreBarreNavigation(opts.soutenir, opts.familles, opts.chemin, opts.q ?? "")}
<main id="contenu" tabindex="-1">${opts.corps}</main>
${rendrePiedDePage(opts.soutenir, opts.colonnes)}
<script type="module" src="/_next/static/app.js${v}"></script>
</body>
</html>`;
}
