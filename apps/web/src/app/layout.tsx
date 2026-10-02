import type { Metadata, Viewport } from "next";
import "./globals.css";
import { NavBar } from "@/components/NavBar";

// Pile système : next/font/google (Schibsted, etc.) casse Turbopack
// (« Can't resolve @vercel/turbopack-next/internal/font/google/font »).
const pileSysteme =
  'system-ui, ui-sans-serif, "Segoe UI", Helvetica, Arial, sans-serif';

export const metadata: Metadata = {
  title: {
    default: "La Belle Copie",
    template: "%s — La Belle Copie",
  },
  description: "Consultation des sujets, rapports de jury, corrigés et copies.",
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
      <body className="min-h-full" style={{ fontFamily: pileSysteme }}>
        <NavBar />
        <main>{children}</main>
      </body>
    </html>
  );
}
