import Link from "next/link";

import { ANCRE_MARKDOWN, type LienPdf } from "@/lib/affichageFiche";
import { rendreCopieMemo } from "@/lib/htmlCopie";
import { DEPOT_CORRIGES_URL } from "@/lib/marque";
import type { HistoriqueCorrige } from "@/lib/types";

import { CopieViewer } from "./CopieViewer";
import { CopierBouton } from "./CopierBouton";
import { MenuOutils } from "./MenuOutils";

export type VueDocument = "lecture" | "source";

/** En-tête d'un corrigé : badge IA et révision publiée. */
export type EnteteCorrige = {
  badge: string | null;
  historique?: HistoriqueCorrige | null;
};

const formatDate = new Intl.DateTimeFormat("fr-FR", { dateStyle: "long", timeZone: "UTC" });

function Entete({ entete }: { entete: EnteteCorrige }) {
  const historique = entete.historique;
  return (
    <div className="entete-corrige">
      {entete.badge ? (
        <p className="badge-ia" data-badge="redige-ia">
          {entete.badge}
        </p>
      ) : null}
      {historique ? (
        <p className="m-0 basis-full text-xs leading-relaxed wrap-anywhere text-gris">
          {historique.modele ? <>Révisé par <strong>{historique.modele}</strong>{" "}</> : null}
          {historique.date ? (
            <>
              {historique.modele ? "le " : "Révisé le "}
              <time dateTime={historique.date}>{formatDate.format(new Date(historique.date))}</time>
            </>
          ) : null}
          {historique.modele || historique.date ? " · " : null}
          <a className="lien" href={`${DEPOT_CORRIGES_URL}/commits/master/${historique.dossier}`}>
            Historique sur GitHub
          </a>
        </p>
      ) : null}
    </div>
  );
}

/** PDF et source LaTeX, en boutons compacts ; le libellé long reste le nom accessible. */
function LiensFichiers({ pdf, latex }: { pdf: LienPdf | null; latex: LienPdf | null }) {
  if (!pdf && !latex) return null;
  return (
    <div className="barre-document__actions" role="group" aria-label="Fichiers">
      {pdf ? (
        <a href={pdf.href} className="bouton" target="_blank" rel="noopener noreferrer" aria-label={pdf.label}>
          PDF
        </a>
      ) : null}
      {latex ? (
        <a href={latex.href} className="bouton" target="_blank" rel="noopener noreferrer" aria-label={latex.label}>
          Source LaTeX
        </a>
      ) : null}
    </div>
  );
}

/** Rendu serveur de la vue Lecture : le HTML servi porte le texte et les formules. */
function CopieRendue({ contenu, sommaire, guide }: { contenu: string; sommaire: boolean; guide: boolean }) {
  const rendu = rendreCopieMemo(contenu, { guide });
  return <CopieViewer html={rendu.html} sommaire={sommaire ? rendu.sommaire : []} guide={guide} />;
}

function DocumentPanneau({
  contenu,
  baseHref,
  vue,
  pdf = null,
  latex = null,
  sommaire = false,
  entete = null,
  guide = false,
}: {
  contenu: string;
  baseHref: string;
  vue: VueDocument;
  pdf?: LienPdf | null;
  /** Source LaTeX (corrigé publié), à côté du PDF. */
  latex?: LienPdf | null;
  /** Corrigé : sommaire des titres. */
  sommaire?: boolean;
  /** Badge IA et révision publiée. */
  entete?: EnteteCorrige | null;
  /** Corrigé guidé : indications et solutions repliées en vue Lecture. */
  guide?: boolean;
}) {
  const lien = (v: VueDocument, label: string) => (
    <Link
      href={v === "source" ? `${baseHref}&vue=source` : baseHref}
      aria-current={vue === v ? "page" : undefined}
      className="selecteur__option"
    >
      {label}
    </Link>
  );

  const outils = (
    <>
      <div className="selecteur" role="group" aria-label="Vue du document">
        {lien("lecture", "Lecture")}
        {lien("source", "Markdown")}
      </div>
      <LiensFichiers pdf={pdf} latex={latex} />
      <CopierBouton texte={contenu} />
    </>
  );

  return (
    <div id={ANCRE_MARKDOWN} className={entete ? "document-corrige" : undefined}>
      {entete ? <Entete entete={entete} /> : null}
      <div className="barre-document">
        <MenuOutils libelle="Formats">{outils}</MenuOutils>
      </div>

      <div className="feuille">
        {vue === "lecture" ? (
          <CopieRendue contenu={contenu} sommaire={sommaire} guide={guide} />
        ) : (
          <pre dir="auto" className="text-[0.9rem] leading-relaxed whitespace-pre-wrap wrap-anywhere [unicode-bidi:plaintext]">
            {contenu}
          </pre>
        )}
      </div>
    </div>
  );
}

/**
 * Corps présent : la barre du document porte aussi le PDF. Sans corps,
 * le PDF reste seul, en bouton. L'en-tête du corrigé reste au-dessus.
 */
export function DocumentOuPdf({
  corps,
  pdf,
  latex = null,
  entete = null,
  ...panneau
}: {
  corps: string | null;
  pdf: LienPdf | null;
  latex?: LienPdf | null;
  baseHref: string;
  vue: VueDocument;
  sommaire?: boolean;
  entete?: EnteteCorrige | null;
  guide?: boolean;
}) {
  if (corps)
    return <DocumentPanneau contenu={corps} pdf={pdf} latex={latex} entete={entete} {...panneau} />;
  if (!pdf && !latex && !entete) return null;
  return (
    <div className={entete ? "document-corrige" : undefined}>
      {entete ? <Entete entete={entete} /> : null}
      <LiensFichiers pdf={pdf} latex={latex} />
    </div>
  );
}
