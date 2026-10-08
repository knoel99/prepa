"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";

import { ariaCourant, type SectionRail } from "@/lib/sectionRail";

export function LienRail({
  href,
  section,
  children,
}: {
  href: string;
  section: SectionRail;
  children: React.ReactNode;
}) {
  const chemin = usePathname() ?? "";
  return (
    <Link href={href} className="rail__lien" aria-current={ariaCourant(chemin, href, section)}>
      {children}
    </Link>
  );
}
