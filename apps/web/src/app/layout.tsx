import type { Metadata, Viewport } from "next";
import "./globals.css";
import { BarreNavigation } from "@/components/BarreNavigation";
import { PiedDePage } from "@/components/PiedDePage";
import { lienDon } from "@/lib/don";
import { MARQUE } from "@/lib/marque";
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

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  // Lu au rendu de la page (build ou régénération), pas à chaque requête.
  const don = lienDon() !== null;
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
        <BarreNavigation soutenir={don} />
        <main id="contenu" tabIndex={-1}>
          {children}
        </main>
        <PiedDePage soutenir={don} />
      </body>
    </html>
  );
}
