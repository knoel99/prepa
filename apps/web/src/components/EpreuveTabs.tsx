import Link from "next/link";
import type { CopieDetail } from "@/lib/types";
import { DocumentPanneau, type VueDocument } from "./DocumentPanneau";

export type Onglet = "sujet" | "rapport" | "corrige" | "copie";

function choisir(copies: CopieDetail[], corrige: boolean): CopieDetail | undefined {
  const dansCategorie = copies.filter((c) => c.avec_rapport_jury === corrige);
  return dansCategorie.find((c) => c.published) ?? dansCategorie[0];
}

export function ongletDisponible(
  sujetUrl: string | null | undefined,
  rapportUrl: string | null | undefined,
  copies: CopieDetail[],
): Record<Onglet, boolean> {
  return {
    sujet: Boolean(sujetUrl),
    rapport: Boolean(rapportUrl),
    corrige: copies.some((c) => c.avec_rapport_jury),
    copie: copies.some((c) => !c.avec_rapport_jury),
  };
}

export function ongletActif(
  demande: string | undefined,
  dispo: Record<Onglet, boolean>,
): Onglet | null {
  const ordre: Onglet[] = ["corrige", "copie", "sujet", "rapport"];
  if (demande && dispo[demande as Onglet]) return demande as Onglet;
  return ordre.find((id) => dispo[id]) ?? null;
}

function LienOfficiel({ href, label }: { href: string; label: string }) {
  return (
    <p className="mt-8">
      <a href={href} target="_blank" rel="noopener noreferrer" className="underline">
        {label}
      </a>
    </p>
  );
}

export function EpreuveTabs({
  slug,
  sujetUrl,
  rapportUrl,
  copies,
  actif,
  vue,
}: {
  slug: string;
  sujetUrl?: string | null;
  rapportUrl?: string | null;
  copies: CopieDetail[];
  actif: Onglet | null;
  vue: VueDocument;
}) {
  const corrige = choisir(copies, true);
  const copieIA = choisir(copies, false);
  const dispo = ongletDisponible(sujetUrl, rapportUrl, copies);
  const onglets = (
    [
      ["sujet", "Sujet"],
      ["rapport", "Rapport"],
      ["corrige", "Corrigé"],
      ["copie", "Copie"],
    ] as const
  ).filter(([id]) => dispo[id]);

  if (!actif || onglets.length === 0) {
    return <p className="mt-10 text-neutral-600">Aucun document pour cette épreuve.</p>;
  }

  const href = (id: Onglet) => `/epreuves/${slug}?doc=${id}`;

  return (
    <div className="mt-8">
      <div role="tablist" aria-label="Documents" className="segments">
        {onglets.map(([id, label]) => (
          <Link
            key={id}
            href={href(id)}
            role="tab"
            aria-selected={actif === id}
            className="segments__btn"
          >
            {label}
          </Link>
        ))}
      </div>

      <div role="tabpanel" className="pt-2" data-doc={actif}>
        {actif === "sujet" && sujetUrl && (
          <LienOfficiel href={sujetUrl} label="Ouvrir le sujet (banque d'origine)" />
        )}
        {actif === "rapport" && rapportUrl && (
          <LienOfficiel href={rapportUrl} label="Ouvrir le rapport de jury (banque d'origine)" />
        )}
        {actif === "corrige" && corrige && (
          <DocumentPanneau
            key={corrige.id}
            contenu={corrige.contenu}
            baseHref={href("corrige")}
            vue={vue}
          />
        )}
        {actif === "copie" && copieIA && (
          <DocumentPanneau
            key={copieIA.id}
            contenu={copieIA.contenu}
            baseHref={href("copie")}
            vue={vue}
          />
        )}
      </div>
    </div>
  );
}
