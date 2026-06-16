import type { Metadata } from "next";
import { DM_Sans, Source_Serif_4 } from "next/font/google";
import Link from "next/link";
import "./globals.css";
import { AuthProvider } from "@/components/AuthProvider";
import { NavBar } from "@/components/NavBar";

const dmSans = DM_Sans({
  variable: "--font-dm-sans",
  subsets: ["latin"],
});

const sourceSerif = Source_Serif_4({
  variable: "--font-source-serif",
  subsets: ["latin"],
});

export const metadata: Metadata = {
  title: {
    default: "prepa — Copies IA de concours",
    template: "%s — prepa",
  },
  description:
    "Copies IA et corrigés de sujets X / X-ENS, ancrés sur les rapports de jury et les programmes officiels.",
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html
      lang="fr"
      className={`${dmSans.variable} ${sourceSerif.variable} h-full antialiased`}
      suppressHydrationWarning
    >
      <body className="min-h-full flex flex-col font-sans">
        <AuthProvider>
          <NavBar />
          <main className="flex-1">{children}</main>
          <footer className="border-t border-stone-200 bg-white py-8 text-center text-sm text-stone-500">
            <p>
              Copies IA générées à partir des rapports de jury et programmes officiels.
            </p>
            <p className="mt-1">
              <Link href="/epreuves" className="underline hover:text-stone-700">
                Catalogue gratuit
              </Link>
            </p>
          </footer>
        </AuthProvider>
      </body>
    </html>
  );
}