import type { Metadata, Viewport } from "next";
import "./globals.css";
import { Barre } from "@/components/Barre";
import { PiedDePage } from "@/components/PiedDePage";
import { DESCRIPTION_SITE, SITE_URL } from "@/lib/seo";

export const metadata: Metadata = {
  metadataBase: new URL(SITE_URL),
  title: {
    default: "La Belle Copie",
    template: "%s — La Belle Copie",
  },
  description: DESCRIPTION_SITE,
  openGraph: {
    type: "website",
    siteName: "La Belle Copie",
    locale: "fr_FR",
    title: "La Belle Copie",
    description: DESCRIPTION_SITE,
    url: "/",
  },
  twitter: { card: "summary_large_image" },
  robots: { index: true, follow: true },
};

export const viewport: Viewport = {
  themeColor: "#fafafa",
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="fr" className="h-full">
      <body>
        <a href="#contenu" className="evitement capsule">
          Aller au contenu
        </a>
        <div className="coque">
          <Barre />
          <main id="contenu" tabIndex={-1} className="coque__contenu">
            {children}
            <PiedDePage />
          </main>
        </div>
      </body>
    </html>
  );
}
