import Link from "next/link";

import { ANCRE_MARKDOWN, type LienPdf } from "@/lib/affichageFiche";

import { CopieViewer } from "./CopieViewer";
import { CopierBouton } from "./CopierBouton";
import { OptionsAffichage } from "./OptionsAffichage";

export type VueDocument = "lecture" | "source";

/**
 * Consultation d'un document déjà chargé : Lecture (Markdown + KaTeX) ou Source.
 * La bascule est un lien (`?vue=`) pour rester lisible sans état client.
 * Une seule barre d'outils : la vue à gauche ; Markdown, PDF et Copier à droite.
 */
export function DocumentPanneau({
  contenu,
  baseHref,
  vue,
  pdf = null,
  slug,
  connecte = false,
}: {
  contenu: string;
  baseHref: string;
  vue: VueDocument;
  pdf?: LienPdf | null;
  /** Présent sur une copie : les titres portent un lien « Commenter ». */
  slug?: string;
  /** Compte ouvert : la question sur une sélection peut être publiée. */
  connecte?: boolean;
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

  return (
    <div id={ANCRE_MARKDOWN}>
      <div className="barre-document">
        <div className="selecteur" role="group" aria-label="Vue du document">
          {lien("lecture", "Lecture")}
          {lien("source", "Source")}
        </div>
        <div className="barre-document__actions">
          <OptionsAffichage corps={contenu} pdf={pdf} />
          <CopierBouton texte={contenu} />
        </div>
      </div>

      <div className="surface feuille">
        {vue === "lecture" ? (
          <CopieViewer contenu={contenu} slug={slug} connecte={connecte} />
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
 * le PDF reste seul, en bouton.
 */
export function DocumentOuPdf({
  corps,
  pdf,
  ...panneau
}: {
  corps: string | null;
  pdf: LienPdf | null;
  baseHref: string;
  vue: VueDocument;
  slug?: string;
  connecte?: boolean;
}) {
  if (corps) return <DocumentPanneau contenu={corps} pdf={pdf} {...panneau} />;
  return <OptionsAffichage corps={null} pdf={pdf} />;
}
