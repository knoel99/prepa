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
    <div className="liens-officiels">
      <p className="liens-officiels__legende">
        Documents officiels sur <span className="mono">{src.domain}</span> — seul le corrigé
        est hébergé ici.
      </p>
      <div className="liens-officiels__boutons">
        {(hasSujet || sujetUrl) && sujetUrl ? (
          <a href={sujetUrl} target="_blank" rel="noopener noreferrer" className="btn btn--ghost">
            Sujet ↗
          </a>
        ) : (
          <span className="liens-officiels__indispo">Sujet indisponible</span>
        )}
        {(hasRapport || rapportUrl) && rapportUrl ? (
          <a
            href={rapportUrl}
            target="_blank"
            rel="noopener noreferrer"
            className="btn btn--ghost"
          >
            Rapport de jury ↗
          </a>
        ) : (
          <span className="liens-officiels__indispo">Rapport indisponible</span>
        )}
      </div>
      <p className="mono liens-officiels__source">
        Source : {src.nom} — document administratif (CRPA, art. L321-1)
      </p>
    </div>
  );
}

export function EpreuveTabs({
  concours,
  annee,
  sujetUrl,
  rapportUrl,
  hasSujet,
  hasRapport,
  copies,
}: {
  concours: string;
  annee: number;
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

  const analyseDe = (copie: CopieDetail) =>
    copie.analyse ? (
      <details className="mt-12 rounded-[3px] border border-rule bg-panel/60 p-5">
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
      <LiensOfficiels
        concours={concours}
        sujetUrl={sujetUrl}
        rapportUrl={rapportUrl}
        hasSujet={hasSujet}
        hasRapport={hasRapport}
      />

      {onglets.length === 0 ? (
        <div className="paper seyes mt-8 rounded-[3px] p-10 text-center">
          <p className="font-serif text-lg text-ink">Corrigé pas encore publié</p>
          <p className="mt-2 text-sm text-ink-2">
            Consultez le sujet et le rapport sur la banque ; revenez quand la copie IA sera
            ingérée.
          </p>
        </div>
      ) : (
        <>
          {onglets.length > 1 && (
            <div role="tablist" className="mt-8 flex flex-wrap gap-1 border-b border-rule">
              {onglets.map((o) => (
                <button
                  key={o.id}
                  role="tab"
                  aria-selected={actif === o.id}
                  onClick={() => setActif(o.id)}
                  className={`-mb-px border-b-[3px] px-4 py-2.5 font-serif text-[1.02rem] transition ${
                    actif === o.id
                      ? "border-encre font-bold text-ink"
                      : "border-transparent text-ink-2 hover:text-ink"
                  }`}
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
                    <span className="stamp">✓ Vu — jury</span>
                    <span className="text-sm text-ink-2">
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
        </>
      )}
    </div>
  );
}