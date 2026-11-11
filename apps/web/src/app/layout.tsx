import type { Metadata, Viewport } from "next";
import { cookies } from "next/headers";
import "./globals.css";
import { Barre } from "@/components/Barre";
import { PiedDePage } from "@/components/PiedDePage";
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

/** Le layout lit déjà la session (`Barre`) : lire ce cookie ne change pas le mode de rendu. */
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
  return (
    <html lang="fr" className="h-full" data-theme={attributTheme(choix)}>
      <body>
        <a href="#contenu" className="evitement capsule">
          Aller au contenu
        </a>
        <div className="coque">
          <Barre theme={choix} />
          <main id="contenu" tabIndex={-1} className="coque__contenu">
            {children}
            <PiedDePage theme={choix} />
          </main>
        </div>
      </body>
    </html>
  );
}
