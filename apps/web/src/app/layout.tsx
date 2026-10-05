import type { Metadata, Viewport } from "next";
import "./globals.css";
import { NavBar } from "@/components/NavBar";
import { DESCRIPTION_SITE, SITE_URL } from "@/lib/seo";

// Pile système : next/font/google (Schibsted, etc.) casse Turbopack
// (« Can't resolve @vercel/turbopack-next/internal/font/google/font »).
const pileSysteme =
  'system-ui, ui-sans-serif, "Segoe UI", Helvetica, Arial, sans-serif';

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
  themeColor: "#ffffff",
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="fr" className="h-full">
      <body className="flex h-dvh flex-col overflow-hidden" style={{ fontFamily: pileSysteme }}>
        <div className="shrink-0">
          <NavBar />
        </div>
        <main className="min-h-0 min-w-0 max-w-full flex-1 overflow-y-auto">{children}</main>
      </body>
    </html>
  );
}
