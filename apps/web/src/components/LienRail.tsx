"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";

import { ariaCourant, type SectionRail } from "@/lib/sectionRail";

export function LienRail({
  href,
  section,
  children,
  miseEnAvant = false,
}: {
  href: string;
  section: SectionRail;
  children: React.ReactNode;
  /** Capsule noire : l'inscription, pour qu'elle se voie avant la connexion. */
  miseEnAvant?: boolean;
}) {
  const chemin = usePathname() ?? "";
  return (
    <Link
      href={href}
      className={miseEnAvant ? "capsule rail__inscription" : "rail__lien"}
      aria-current={ariaCourant(chemin, href, section)}
    >
      {children}
    </Link>
  );
}
