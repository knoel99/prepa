"use client";

import { useMemo, useState } from "react";
import type { CopieDetail } from "@/lib/types";
import { DocumentPanneau } from "./DocumentPanneau";
import { CopieViewer } from "./CopieViewer";

type Onglet = "sujet" | "rapport" | "corrige" | "copie-ia";

/** Meilleure copie d'une catégorie : publiée d'abord, ordre stable ensuite. */
function choisir(copies: CopieDetail[], corrige: boolean): CopieDetail | undefined {
  const dansCategorie = copies.filter((c) => c.avec_rapport_jury === corrige);
  return dansCategorie.find((c) => c.published) ?? dansCategorie[0];
}

function PdfSeul({ href, libelle }: { href: string; libelle: string }) {
  return (
    <div>
      <p className="mb-4 text-sm text-ink-2">
        {libelle} disponible en PDF uniquement (la version texte n&apos;a pas encore été
        ingérée).
      </p>
      <iframe src={href} title={libelle} className="h-[75vh] w-full rounded-lg border border-rule" />
    </div>
  );
}

/**
 * Consultation d'une épreuve en onglets : Sujet / Rapport / Corrigé / Copie IA.
 * Tout le contenu est passé par le serveur (SSR) — la navigation entre onglets est
 * instantanée, sans requête ni rechargement.
 */
export function EpreuveTabs({
  slug,
  sujetMd,
  rapportMd,
  hasSujetPdf,
  hasRapportPdf,
  copies,
}: {
  slug: string;
  sujetMd: string | null;
  rapportMd: string | null;
  hasSujetPdf: boolean;
  hasRapportPdf: boolean;
  copies: CopieDetail[];
}) {
  const corrige = useMemo(() => choisir(copies, true), [copies]);
  const copieIA = useMemo(() => choisir(copies, false), [copies]);

  const onglets = useMemo(() => {
    const o: { id: Onglet; label: string }[] = [];
    if (sujetMd || hasSujetPdf) o.push({ id: "sujet", label: "Sujet" });
    if (rapportMd || hasRapportPdf) o.push({ id: "rapport", label: "Rapport de jury" });
    if (corrige) o.push({ id: "corrige", label: "Corrigé" });
    if (copieIA) o.push({ id: "copie-ia", label: "Copie IA" });
    return o;
  }, [sujetMd, rapportMd, hasSujetPdf, hasRapportPdf, corrige, copieIA]);

  const [actif, setActif] = useState<Onglet>(() =>
    corrige ? "corrige" : (onglets[0]?.id ?? "sujet"),
  );

  if (onglets.length === 0) {
    return (
      <div className="paper seyes rounded-lg p-10 text-center">
        <p className="font-serif text-lg text-ink">Rien à consulter pour cette épreuve</p>
        <p className="mt-2 text-sm text-ink-2">
          Ni document ni copie n&apos;a encore été ingéré (cf. docs/PIPELINE.md).
        </p>
      </div>
    );
  }

  const pdfSujet = `/api/catalog/epreuves/${slug}/sujet`;
  const pdfRapport = `/api/catalog/epreuves/${slug}/rapport`;

  const analyseDe = (copie: CopieDetail) =>
    copie.analyse ? (
      <details className="mt-12 rounded-lg border border-rule bg-panel/60 p-5">
        <summary className="mono cursor-pointer text-[0.8rem] uppercase tracking-wide text-ink">
          Audit question → rapport de jury
        </summary>
        <p className="mt-2 text-sm text-ink-2">
          Question par question : ce que le jury a valorisé ou sanctionné.
        </p>
        <div className="mt-4">
          <CopieViewer contenu={copie.analyse} />
        </div>
      </details>
    ) : undefined;

  return (
    <div>
      {/* Barre d'onglets */}
      <div role="tablist" className="flex flex-wrap gap-1 border-b border-rule">
        {onglets.map((o) => (
          <button
            key={o.id}
            role="tab"
            aria-selected={actif === o.id}
            onClick={() => setActif(o.id)}
            className={`mono -mb-px rounded-t-md border px-4 py-2.5 text-[0.8rem] transition ${
              actif === o.id
                ? "border-rule border-b-paper bg-paper text-ink"
                : "border-transparent text-ink-2 hover:text-ink"
            }`}
          >
            {o.label}
          </button>
        ))}
      </div>

      <div className="pt-6" role="tabpanel">
        {actif === "sujet" &&
          (sujetMd ? (
            <DocumentPanneau
              contenu={sujetMd}
              pdfHref={hasSujetPdf ? pdfSujet : undefined}
              enTete={<span className="chip">Sujet officiel</span>}
            />
          ) : (
            <PdfSeul href={pdfSujet} libelle="Sujet" />
          ))}

        {actif === "rapport" &&
          (rapportMd ? (
            <DocumentPanneau
              contenu={rapportMd}
              pdfHref={hasRapportPdf ? pdfRapport : undefined}
              enTete={<span className="chip chip--jury">Rapport de jury</span>}
            />
          ) : (
            <PdfSeul href={pdfRapport} libelle="Rapport de jury" />
          ))}

        {actif === "corrige" && corrige && (
          <DocumentPanneau
            contenu={corrige.contenu}
            enTete={
              <>
                <span className="stamp">✓ Vu — jury</span>
                <span className="text-sm text-ink-2">
                  Corrigé relu à l&apos;aune du rapport de jury de l&apos;épreuve.
                </span>
              </>
            }
            pied={analyseDe(corrige)}
          />
        )}

        {actif === "copie-ia" && copieIA && (
          <DocumentPanneau
            contenu={copieIA.contenu}
            enTete={
              <>
                <span className="chip">Copie IA</span>
                <span className="text-sm text-ink-2">
                  Copie au programme et sur annales — sans le rapport de cette épreuve.
                </span>
              </>
            }
            pied={analyseDe(copieIA)}
          />
        )}
      </div>
    </div>
  );
}
