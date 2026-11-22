import type { Metadata, Viewport } from "next";
import "./globals.css";
import { BarreNavigation } from "@/components/BarreNavigation";
import { PiedDePage } from "@/components/PiedDePage";
import { FAMILLES } from "@/lib/banques";
import { lienDon } from "@/lib/don";
import { lireInstantane } from "@/lib/instantane";
import { MARQUE } from "@/lib/marque";
import { colonnesPied, effectifsFamilles } from "@/lib/recherche";
import { DESCRIPTION_SITE, SITE_URL } from "@/lib/seo";
import { CHOIX_THEME_DEFAUT, couleursTheme, schemaCouleurs, SCRIPT_THEME } from "@/lib/theme";

export const metadata: Metadata = {
  metadataBase: new URL(SITE_URL),
  title: {
    default: MARQUE,
    template: `%s — ${MARQUE}`,
  },
  description: DESCRIPTION_SITE,
  openGraph: {
    type: "website",
    siteName: MARQUE,
    locale: "fr_FR",
    title: MARQUE,
    description: DESCRIPTION_SITE,
    url: "/",
  },
  twitter: { card: "summary_large_image" },
  robots: { index: true, follow: true },
};

// Le serveur ne connaît pas le thème choisi (`localStorage`) : il sert celui du système.
export const viewport: Viewport = {
  themeColor: couleursTheme(CHOIX_THEME_DEFAUT),
  colorScheme: schemaCouleurs(CHOIX_THEME_DEFAUT),
};

export default async function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  // Lu au rendu de la page (build ou régénération), pas à chaque requête.
  const don = lienDon() !== null;
  // Familles du menu et colonnes du pied : l'instantané (cache 60 s, partagé avec la page).
  // Sans API (build), le menu garde toutes les familles et le pied ses seuls liens.
  const fiches = await lireInstantane();
  const familles = (fiches ? effectifsFamilles(fiches) : FAMILLES).map(({ id, libelle }) => ({ id, libelle }));
  const colonnes = fiches ? colonnesPied(fiches) : [];
  return (
    // `data-theme` est posé par le script avant l'hydratation : React garde le DOM.
    <html lang="fr" suppressHydrationWarning>
      <head>
        <script dangerouslySetInnerHTML={{ __html: SCRIPT_THEME }} />
      </head>
      <body>
        <a href="#contenu" className="evitement capsule">
          Aller au contenu
        </a>
        <BarreNavigation soutenir={don} familles={familles} />
        <main id="contenu" tabIndex={-1}>
          {children}
        </main>
        <PiedDePage soutenir={don} colonnes={colonnes} />
      </body>
    </html>
  );
}
