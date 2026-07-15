"use client";

import { useMemo, useState } from "react";
import type { CopieDetail } from "@/lib/types";
import { DocumentPanneau } from "./DocumentPanneau";
import { CopieViewer } from "./CopieViewer";

type Onglet = "corrige" | "copie-ia";

function choisir(copies: CopieDetail[], corrige: boolean): CopieDetail | undefined {
  const dansCategorie = copies.filter((c) => c.avec_rapport_jury === corrige);
  return dansCategorie.find((c) => c.published) ?? dansCategorie[0];
}

const SOURCES: Record<string, { domain: string; nom: string }> = {
  "X-ENS": { domain: "polytechnique.edu", nom: "École polytechnique" },
  X: { domain: "polytechnique.edu", nom: "École polytechnique" },
  ENS: { domain: "ens.psl.eu", nom: "ENS — PSL" },
  HEC: { domain: "concours-bce.com", nom: "Concours BCE" },
};

function LiensOfficiels({
  concours,
  sujetUrl,
  rapportUrl,
  hasSujet,
  hasRapport,
}: {
  concours: string;
  sujetUrl?: string | null;
  rapportUrl?: string | null;
  hasSujet: boolean;
  hasRapport: boolean;
}) {
  const src = SOURCES[concours] ?? { domain: "la banque", nom: concours };

  return (
    <div className="verre p-5">
      <p className="text-sm text-brume">
        Documents officiels sur <span className="mono text-craie">{src.domain}</span>{" "}
        — seul le corrigé est hébergé ici.
      </p>
      <div className="mt-3 flex flex-wrap items-center gap-3">
        {(hasSujet || sujetUrl) && sujetUrl ? (
          <a
            href={sujetUrl}
            target="_blank"
            rel="noopener noreferrer"
            className="btn btn--verre btn--mini"
          >
            Sujet ↗
          </a>
        ) : (
          <span className="mono text-xs text-brume/50">Sujet indisponible</span>
        )}
        {(hasRapport || rapportUrl) && rapportUrl ? (
          <a
            href={rapportUrl}
            target="_blank"
            rel="noopener noreferrer"
            className="btn btn--verre btn--mini"
          >
            Rapport de jury ↗
          </a>
        ) : (
          <span className="mono text-xs text-brume/50">Rapport indisponible</span>
        )}
      </div>
      <p className="mono mt-3 text-[0.65rem] text-brume/60">
        Source : {src.nom} — document administratif (CRPA, art. L321-1)
      </p>
    </div>
  );
}

export function EpreuveTabs({
  concours,
  sujetUrl,
  rapportUrl,
  hasSujet,
  hasRapport,
  copies,
}: {
  concours: string;
  sujetUrl?: string | null;
  rapportUrl?: string | null;
  hasSujet: boolean;
  hasRapport: boolean;
  copies: CopieDetail[];
}) {
  const corrige = useMemo(() => choisir(copies, true), [copies]);
  const copieIA = useMemo(() => choisir(copies, false), [copies]);

  const onglets = useMemo(() => {
    const o: { id: Onglet; label: string }[] = [];
    if (corrige) o.push({ id: "corrige", label: "Corrigé ✓" });
    if (copieIA) o.push({ id: "copie-ia", label: "Copie IA" });
    return o;
  }, [corrige, copieIA]);

  const [actif, setActif] = useState<Onglet>(() => (corrige ? "corrige" : "copie-ia"));

  // L'audit question → rapport, replié sous la copie, sur le même papier.
  const analyseDe = (copie: CopieDetail) =>
    copie.analyse ? (
      <details className="mt-12 rounded-2xl border border-plume/15 bg-plume/5 p-5">
        <summary className="mono cursor-pointer text-[0.78rem] uppercase tracking-wide text-plume">
          Audit question → rapport de jury
        </summary>
        <p className="mt-2 text-sm text-plume/70">
          Question par question : ce que le jury a valorisé ou sanctionné.
        </p>
        <div className="mt-4">
          <CopieViewer contenu={copie.analyse} />
        </div>
      </details>
    ) : undefined;

  return (
    <div>
      <LiensOfficiels
        concours={concours}
        sujetUrl={sujetUrl}
        rapportUrl={rapportUrl}
        hasSujet={hasSujet}
        hasRapport={hasRapport}
      />

      {onglets.length === 0 ? (
        <div className="verre mt-8 p-10 text-center">
          <p className="font-display text-xl text-craie">Corrigé pas encore publié</p>
          <p className="mx-auto mt-2 max-w-md text-sm text-brume">
            Consultez le sujet et le rapport sur la banque ; revenez quand la copie IA sera
            ingérée.
          </p>
        </div>
      ) : (
        <>
          {onglets.length > 1 && (
            <div role="tablist" aria-label="Documents" className="segments mt-8">
              {onglets.map((o) => (
                <button
                  key={o.id}
                  role="tab"
                  aria-selected={actif === o.id}
                  onClick={() => setActif(o.id)}
                  className="segments__btn"
                >
                  {o.label}
                </button>
              ))}
            </div>
          )}

          <div className="pt-6" role="tabpanel">
            {actif === "corrige" && corrige && (
              <DocumentPanneau
                contenu={corrige.contenu}
                enTete={
                  <>
                    <span className="cachet">✓ Vu — jury</span>
                    <span className="text-sm text-brume">
                      Répond au sujet sans le réénoncer — relu à l&apos;aune du rapport de
                      l&apos;épreuve.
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
                    <span className="jeton">
                      <span
                        className="jeton__pastille"
                        style={{ background: "var(--color-encre)", color: "var(--color-encre)" }}
                        aria-hidden
                      />
                      Copie IA
                    </span>
                    <span className="text-sm text-brume">
                      Copie au programme et sur annales — sans le rapport de cette épreuve.
                    </span>
                  </>
                }
                pied={analyseDe(copieIA)}
              />
            )}
          </div>
        </>
      )}
    </div>
  );
}
