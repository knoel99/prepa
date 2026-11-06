import Link from "next/link";

import { ANCRE_MARKDOWN, type LienPdf } from "@/lib/affichageFiche";

import { CopieViewer } from "./CopieViewer";
import { CopierBouton } from "./CopierBouton";
import { MenuOutils } from "./MenuOutils";
import { OptionsAffichage } from "./OptionsAffichage";

export type VueDocument = "lecture" | "source";

/** En-tête d'un corrigé : badge déjà calculé, lien vers le fil existant. */
export type EnteteCorrige = {
  badge: string | null;
  signalement: string;
};

function Entete({ entete }: { entete: EnteteCorrige }) {
  return (
    <div className="entete-corrige">
      {entete.badge ? (
        <p className="badge-ia" data-badge="redige-ia">
          {entete.badge}
        </p>
      ) : null}
      <a className="lien entete-corrige__signaler" href={entete.signalement}>
        Signaler une erreur
      </a>
    </div>
  );
}

/**
 * Consultation d'un document déjà chargé : Lecture (Markdown + KaTeX) ou Source.
 * La bascule est un lien (`?vue=`) pour rester lisible sans état client.
 * Une seule barre d'outils : la vue à gauche ; Markdown, PDF et Copier à droite.
 * Sur un corrigé, cette barre se replie dans « … » au téléphone.
 */
export function DocumentPanneau({
  contenu,
  baseHref,
  vue,
  pdf = null,
  latex = null,
  slug,
  connecte = false,
  entete = null,
  guide = false,
}: {
  contenu: string;
  baseHref: string;
  vue: VueDocument;
  pdf?: LienPdf | null;
  /** Source LaTeX (corrigé publié), à côté du PDF. */
  latex?: LienPdf | null;
  /** Présent sur une copie : les titres portent un lien « Commenter ». */
  slug?: string;
  /** Compte ouvert : la question sur une sélection peut être publiée. */
  connecte?: boolean;
  /** Corrigé : badge, signalement, menu d'outils au téléphone. */
  entete?: EnteteCorrige | null;
  /** Corrigé guidé : indications et solutions repliées en vue Lecture. */
  guide?: boolean;
}) {
  const lien = (v: VueDocument, label: string) => (
    <Link
      href={v === "source" ? `${baseHref}&vue=source` : baseHref}
      aria-pressed={vue === v}
      className="selecteur__option"
    >
      {label}
    </Link>
  );

  const outils = (
    <>
      <div className="selecteur" role="group" aria-label="Vue du document">
        {lien("lecture", "Lecture")}
        {lien("source", "Source")}
      </div>
      <div className="barre-document__actions">
        <OptionsAffichage corps={contenu} pdf={pdf} latex={latex} />
        <CopierBouton texte={contenu} />
      </div>
    </>
  );

  return (
    <div id={ANCRE_MARKDOWN} className={entete ? "document-corrige" : undefined}>
      {entete ? <Entete entete={entete} /> : null}
      <div className="barre-document">
        {entete ? <MenuOutils>{outils}</MenuOutils> : outils}
      </div>

      <div className="surface feuille">
        {vue === "lecture" ? (
          <CopieViewer contenu={contenu} slug={slug} connecte={connecte} guide={guide} />
        ) : (
          <pre className="overflow-x-auto text-[0.9rem] leading-relaxed whitespace-pre-wrap">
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
  slug?: string;
  connecte?: boolean;
  entete?: EnteteCorrige | null;
  guide?: boolean;
}) {
  if (corps)
    return <DocumentPanneau contenu={corps} pdf={pdf} latex={latex} entete={entete} {...panneau} />;
  if (!pdf && !latex && !entete) return null;
  return (
    <div className={entete ? "document-corrige" : undefined}>
      {entete ? <Entete entete={entete} /> : null}
      <OptionsAffichage corps={null} pdf={pdf} latex={latex} />
    </div>
  );
}
