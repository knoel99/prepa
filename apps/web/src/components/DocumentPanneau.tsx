import Link from "next/link";

import { ANCRE_MARKDOWN, type LienPdf } from "@/lib/affichageFiche";
import { rendreTexte } from "@/lib/htmlCopie";
import { DEPOT_CORRIGES_URL } from "@/lib/marque";
import type { HistoriqueCorrige } from "@/lib/types";

import { CopieViewer } from "./CopieViewer";
import { CopierBouton } from "./CopierBouton";
import { MenuOutils } from "./MenuOutils";

export type VueDocument = "lecture" | "source";

/** En-tête d'un corrigé : révision publiée. */
export type EnteteCorrige = {
  historique?: HistoriqueCorrige | null;
};

const formatDate = new Intl.DateTimeFormat("fr-FR", { dateStyle: "long", timeZone: "UTC" });

function Entete({ entete }: { entete: EnteteCorrige }) {
  const historique = entete.historique;
  const date = historique?.signature ? historique.date_signature : historique?.date;
  return (
    <div className="entete-corrige">
      {historique ? (
        <p className="m-0 basis-full text-xs leading-relaxed wrap-anywhere text-gris">
          {historique.couverture === "partiel" ? <><strong>Corrigé partiel</strong>{" · "}</> : null}
          {historique.signature ? <strong>{historique.signature}</strong> :
            historique.modele ? <>Révisé par <strong>{historique.modele}</strong></> : null}
          {date ? (
            <>
              {historique.signature ? " · " : historique.modele ? " le " : "Révisé le "}
              <time dateTime={date}>{formatDate.format(new Date(date))}</time>
            </>
          ) : null}
          {historique.signature || historique.modele || date ? " · " : null}
          <a className="lien" href={`${DEPOT_CORRIGES_URL}/commits/master/${historique.dossier}`}>
            Historique sur GitHub
          </a>
        </p>
      ) : null}
      {historique?.interventions?.length ? (
        <details className="basis-full text-xs leading-relaxed wrap-anywhere text-gris">
          <summary className="cursor-pointer">Signatures par intervention</summary>
          <ol className="my-2 list-decimal space-y-1 pl-5">
            {historique.interventions.map((intervention, index) => (
              <li key={index}>
                {intervention.signature}{" · "}
                {intervention.session ? `session ${intervention.session}` : "session non renseignée"}{" · "}
                {intervention.date ? (
                  <time dateTime={intervention.date}>{formatDate.format(new Date(intervention.date))}</time>
                ) : "date non renseignée"}
              </li>
            ))}
          </ol>
          <a className="lien" href={`${DEPOT_CORRIGES_URL}/blob/master/${historique.dossier}/meta.json`}>
            Journal des interventions sur GitHub
          </a>
        </details>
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

/** Vue Lecture : le serveur sert le texte (formules en LaTeX), le navigateur ajoute KaTeX. */
function CopieRendue({ contenu, sommaire, guide }: { contenu: string; sommaire: boolean; guide: boolean }) {
  const rendu = rendreTexte(contenu, { guide });
  return <CopieViewer contenu={contenu} htmlServeur={rendu.html} sommaire={sommaire} guide={guide} />;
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
  /** Révision publiée. */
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
