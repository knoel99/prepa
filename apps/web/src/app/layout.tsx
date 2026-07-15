import type { Metadata, Viewport } from "next";
import { Fraunces, Schibsted_Grotesk, Spline_Sans_Mono } from "next/font/google";
import "./globals.css";
import { NavBar } from "@/components/NavBar";
import { Footer } from "@/components/Footer";
import { Reflet } from "@/components/Reflet";

// Fraunces : le display — serif à fort caractère, italiques expressives.
const fraunces = Fraunces({
  variable: "--font-fraunces",
  subsets: ["latin"],
  weight: ["400", "500", "600", "700"],
  style: ["normal", "italic"],
});

// Schibsted Grotesk : l'interface — grotesque net, voix de la chrome de verre.
const schibsted = Schibsted_Grotesk({
  variable: "--font-schibsted",
  subsets: ["latin"],
  weight: ["400", "500", "600", "700"],
});

// Spline Sans Mono : l'appareil technique — eyebrows, méta, tableaux.
const splineMono = Spline_Sans_Mono({
  variable: "--font-spline-mono",
  subsets: ["latin"],
  weight: ["400", "500", "600"],
});

export const metadata: Metadata = {
  title: {
    default: "La Belle Copie — sujets, rapports de jury et corrigés IA",
    template: "%s — La Belle Copie",
  },
  description:
    "Pour chaque épreuve de concours : le rapport du jury et un corrigé complet rédigé " +
    "par IA au programme du bon millésime, relu à l'aune du rapport. Lecture libre, " +
    "sans compte — Markdown/LaTeX copiable en un clic.",
};

export const viewport: Viewport = {
  themeColor: "#070b18",
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html
      lang="fr"
      className={`${fraunces.variable} ${schibsted.variable} ${splineMono.variable} h-full`}
      suppressHydrationWarning
    >
      <body className="min-h-full flex flex-col">
        {/* La scène : nuit + voiles d'aurore, ce que le verre réfracte. */}
        <div className="scene" aria-hidden>
          <div className="scene__voile scene__voile--encre" />
          <div className="scene__voile scene__voile--sarcelle" />
          <div className="scene__voile scene__voile--sanguine" />
        </div>
        <Reflet />
        <NavBar />
        <main className="flex-1 pt-24">{children}</main>
        <Footer />
      </body>
    </html>
  );
}
