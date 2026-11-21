import type { Metadata, Viewport } from "next";
import { cookies } from "next/headers";
import "./globals.css";
import { BarreNavigation } from "@/components/BarreNavigation";
import { PiedDePage } from "@/components/PiedDePage";
import { lienDon } from "@/lib/don";
import { DESCRIPTION_SITE, SITE_URL } from "@/lib/seo";
import {
  attributTheme,
  couleursTheme,
  lireChoixTheme,
  NOM_COOKIE_THEME,
  schemaCouleurs,
  type ChoixTheme,
} from "@/lib/theme";
import { MARQUE } from "@/lib/marque";

/** Le thème choisi est relu à chaque requête : toutes les pages sont rendues à la demande. */
async function choixTheme(): Promise<ChoixTheme> {
  return lireChoixTheme((await cookies()).get(NOM_COOKIE_THEME)?.value);
}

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

export async function generateViewport(): Promise<Viewport> {
  const choix = await choixTheme();
  return { themeColor: couleursTheme(choix), colorScheme: schemaCouleurs(choix) };
}

export default async function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  const choix = await choixTheme();
  const don = lienDon() !== null;
  return (
    <html lang="fr" className="h-full" data-theme={attributTheme(choix)}>
      <body>
        <a href="#contenu" className="evitement capsule">
          Aller au contenu
        </a>
        <div className="coque">
          <BarreNavigation theme={choix} soutenir={don} />
          <main id="contenu" tabIndex={-1} className="coque__contenu">
            {children}
            <PiedDePage theme={choix} soutenir={don} />
          </main>
        </div>
      </body>
    </html>
  );
}
