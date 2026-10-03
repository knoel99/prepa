import Link from "next/link";
import { hrefDocument } from "@/lib/api";
import { ANCRE_MARKDOWN } from "@/lib/affichageFiche";
import { ongletDisponible, type Onglet, type StockDocuments } from "@/lib/onglets";
import type { CopieDetail } from "@/lib/types";
import { DocumentPanneau, type VueDocument } from "./DocumentPanneau";
import { OptionsAffichage } from "./OptionsAffichage";

export type { Onglet } from "@/lib/onglets";
export { ongletActif, ongletDisponible } from "@/lib/onglets";

function choisir(copies: CopieDetail[], corrige: boolean): CopieDetail | undefined {
  const dansCategorie = copies.filter((c) => c.avec_rapport_jury === corrige && c.contenu.trim());
  return dansCategorie.find((c) => c.published) ?? dansCategorie[0];
}

function LienDocument({ href, label }: { href: string; label: string }) {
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
  stock,
  texteStocke,
  actif,
  vue,
}: {
  slug: string;
  sujetUrl?: string | null;
  rapportUrl?: string | null;
  copies: CopieDetail[];
  stock: StockDocuments;
  texteStocke: string | null;
  actif: Onglet | null;
  vue: VueDocument;
}) {
  const corrige = choisir(copies, true);
  const copieIA = choisir(copies, false);
  const dispo = ongletDisponible(sujetUrl, rapportUrl, copies, stock);
  const onglets = (
    [
      ["sujet", "Sujet"],
      ["rapport", "Rapport"],
      ["corrige", "Corrigé"],
      ["copie", "Copie commentée"],
    ] as const
  ).filter(([id]) => dispo[id]);

  if (!actif || onglets.length === 0) {
    return <p className="mt-10 text-neutral-600">Aucun document pour cette épreuve.</p>;
  }

  const href = (id: Onglet) => `/epreuves/${slug}?doc=${id}`;
  const pdfCopie = Boolean(stock.copiePdf);
  const montrerPdfCopie = pdfCopie && !corrige;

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
        {actif === "sujet" && (
          <>
            <OptionsAffichage
              corps={texteStocke}
              pdf={
                stock.sujetPdf
                  ? {
                      href: hrefDocument(`annales/${slug}/sujet.pdf`),
                      label: "Ouvrir le PDF du sujet",
                    }
                  : null
              }
            />
            {texteStocke && (
              <div id={ANCRE_MARKDOWN}>
                <DocumentPanneau contenu={texteStocke} baseHref={href("sujet")} vue={vue} />
              </div>
            )}
            {sujetUrl && (
              <LienDocument href={sujetUrl} label="Ouvrir le sujet (banque d'origine)" />
            )}
          </>
        )}
        {actif === "rapport" && (
          <>
            <OptionsAffichage
              corps={texteStocke}
              pdf={
                stock.rapportPdf
                  ? {
                      href: hrefDocument(`annales/${slug}/rapport.pdf`),
                      label: "Ouvrir le PDF du rapport",
                    }
                  : null
              }
            />
            {texteStocke && (
              <div id={ANCRE_MARKDOWN}>
                <DocumentPanneau contenu={texteStocke} baseHref={href("rapport")} vue={vue} />
              </div>
            )}
            {rapportUrl && (
              <LienDocument
                href={rapportUrl}
                label="Ouvrir le rapport de jury (banque d'origine)"
              />
            )}
          </>
        )}
        {actif === "corrige" && corrige && (
          <DocumentPanneau
            key={corrige.id}
            contenu={corrige.contenu}
            baseHref={href("corrige")}
            vue={vue}
          />
        )}
        {actif === "corrige" && pdfCopie && (
          <LienDocument href={hrefDocument(`copies/${slug}.pdf`)} label="Ouvrir le PDF de la copie" />
        )}
        {actif === "copie" && (
          <OptionsAffichage
            corps={texteStocke}
            pdf={
              montrerPdfCopie
                ? {
                    href: hrefDocument(`copies/${slug}.pdf`),
                    label: "Ouvrir le PDF de la copie",
                  }
                : null
            }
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
        {actif === "copie" && !copieIA && texteStocke && (
          <div id={ANCRE_MARKDOWN}>
            <DocumentPanneau contenu={texteStocke} baseHref={href("copie")} vue={vue} />
          </div>
        )}
      </div>
    </div>
  );
}
