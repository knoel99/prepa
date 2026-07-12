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

/** Site officiel par banque — repli quand l'API n'expose pas encore sujet_url_officielle. */
const SOURCES: Record<string, { domain: string; url: string; nom: string }> = {
  "X-ENS": {
    domain: "polytechnique.edu",
    url: "https://www.polytechnique.edu/admission-cycle-ingenieur/sujets-et-rapports",
    nom: "École polytechnique",
  },
  X: {
    domain: "polytechnique.edu",
    url: "https://www.polytechnique.edu/admission-cycle-ingenieur/sujets-et-rapports",
    nom: "École polytechnique",
  },
  ENS: { domain: "ens.psl.eu", url: "https://www.ens.psl.eu", nom: "ENS — PSL" },
  // Banque BCE (prépa ECG) : énoncés officiels, librement consultables.
  HEC: { domain: "concours-bce.com", url: "https://www.concours-bce.com/annales", nom: "Concours BCE" },
  ESSEC: { domain: "concours-bce.com", url: "https://www.concours-bce.com/annales", nom: "Concours BCE" },
  ESCP: { domain: "concours-bce.com", url: "https://www.concours-bce.com/annales", nom: "Concours BCE" },
};

/**
 * Ligne légale (modèle Doc Solus) : l'énoncé n'est PAS rehébergé — ni PDF servi,
 * ni Markdown rendu. On renvoie au PDF officiel de la banque. Le corrigé, lui,
 * est notre œuvre : il répond à la numérotation du sujet sans le réénoncer.
 */
function SujetOfficiel({
  concours,
  annee,
  urlOfficielle,
}: {
  concours: string;
  annee: number;
  urlOfficielle?: string;
}) {
  const src = SOURCES[concours] ?? {
    domain: "site officiel de la banque",
    url: "#",
    nom: concours,
  };
  const href = urlOfficielle ?? src.url;
  return (
    <div className="max-w-2xl">
      <div className="paper seyes rounded-[3px] px-8 py-10 sm:px-12">
        <p className="mono text-[0.68rem] font-semibold uppercase tracking-[0.13em] text-ink-2">
          Énoncé — non rehébergé
        </p>
        <h2 className="mt-3 font-serif text-3xl font-semibold tracking-tight text-ink">
          L&apos;énoncé reste chez son éditeur.
        </h2>
        <p className="mt-4 max-w-lg leading-relaxed text-ink-2">
          Les corrigés sont notre œuvre ; les énoncés appartiennent aux banques.
          Plutôt que de reproduire le PDF, on vous emmène à la source officielle —
          le corrigé d&apos;en face répond à sa numérotation sans le réénoncer.
        </p>
        <a href={href} target="_blank" rel="noopener" className="btn btn--primary mt-7">
          Ouvrir le sujet — {src.domain} ↗
        </a>
        <p className="mono mt-4 text-[0.7rem] text-ink-2/80">
          PDF officiel · {concours} · session {annee} · gratuit
        </p>
      </div>
      <p className="mono mt-4 text-[0.7rem] text-ink-2/70">
        même modèle que les éditeurs d&apos;annales en ligne : le sujet à la source,
        le corrigé chez nous
      </p>
    </div>
  );
}

function PdfSeul({ href, libelle }: { href: string; libelle: string }) {
  return (
    <div>
      <p className="mb-4 text-sm text-ink-2">
        {libelle} disponible en PDF uniquement (la version texte n&apos;a pas encore été
        ingérée).
      </p>
      <iframe src={href} title={libelle} className="h-[75vh] w-full rounded-[3px] border border-rule" />
    </div>
  );
}

/**
 * Consultation d'une épreuve en onglets : Sujet ↗ / Rapport / Corrigé / Copie IA.
 * Tout le contenu est passé par le serveur (SSR) — la navigation entre onglets est
 * instantanée, sans requête ni rechargement.
 */
export function EpreuveTabs({
  slug,
  concours,
  annee,
  sujetUrlOfficiel,
  rapportMd,
  hasSujetPdf,
  hasRapportPdf,
  copies,
}: {
  slug: string;
  concours: string;
  annee: number;
  /** URL du PDF officiel (manifest) — à exposer via l'API ; repli : accueil de la banque. */
  sujetUrlOfficiel?: string;
  rapportMd: string | null;
  hasSujetPdf: boolean;
  hasRapportPdf: boolean;
  copies: CopieDetail[];
}) {
  const corrige = useMemo(() => choisir(copies, true), [copies]);
  const copieIA = useMemo(() => choisir(copies, false), [copies]);

  const onglets = useMemo(() => {
    const o: { id: Onglet; label: string }[] = [];
    if (hasSujetPdf || sujetUrlOfficiel) o.push({ id: "sujet", label: "Sujet ↗" });
    if (rapportMd || hasRapportPdf) o.push({ id: "rapport", label: "Rapport de jury" });
    if (corrige) o.push({ id: "corrige", label: "Corrigé ✓" });
    if (copieIA) o.push({ id: "copie-ia", label: "Copie IA" });
    return o;
  }, [sujetUrlOfficiel, rapportMd, hasSujetPdf, hasRapportPdf, corrige, copieIA]);

  const [actif, setActif] = useState<Onglet>(() =>
    corrige ? "corrige" : (onglets[0]?.id ?? "sujet"),
  );

  if (onglets.length === 0) {
    return (
      <div className="paper seyes rounded-[3px] p-10 text-center">
        <p className="font-serif text-lg text-ink">Rien à consulter pour cette épreuve</p>
        <p className="mt-2 text-sm text-ink-2">
          Ni document ni copie n&apos;a encore été ingéré (cf. docs/PIPELINE.md).
        </p>
      </div>
    );
  }

  const pdfRapport = `/api/catalog/epreuves/${slug}/rapport`;

  // Attribution CRPA : les rapports X/ENS sont des documents administratifs.
  const attribution = (
    <p className="mono mt-10 border-t border-rule pt-4 text-[0.7rem] leading-relaxed text-ink-2/80">
      Source : {SOURCES[concours]?.nom ?? concours}, rapport {annee} — document
      administratif, réutilisation au titre du CRPA (art. L321-1), avec attribution.
    </p>
  );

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
      {/* Barre d'onglets */}
      <div role="tablist" className="flex flex-wrap gap-1 border-b border-rule">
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

      <div className="pt-6" role="tabpanel">
        {actif === "sujet" && (
          <SujetOfficiel concours={concours} annee={annee} urlOfficielle={sujetUrlOfficiel} />
        )}

        {actif === "rapport" &&
          (rapportMd ? (
            <DocumentPanneau
              contenu={rapportMd}
              pdfHref={hasRapportPdf ? pdfRapport : undefined}
              enTete={<span className="chip chip--jury">Rapport de jury</span>}
              pied={attribution}
            />
          ) : (
            <div>
              <PdfSeul href={pdfRapport} libelle="Rapport de jury" />
              {attribution}
            </div>
          ))}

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
    </div>
  );
}
