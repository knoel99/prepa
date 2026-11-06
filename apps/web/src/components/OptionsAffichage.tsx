import { liensAffichage, type LienPdf } from "@/lib/affichageFiche";

/**
 * Markdown à côté du PDF, en boutons compacts. L'un ou l'autre peut manquer :
 * la rangée suit. Le libellé long du PDF reste le nom accessible.
 */
const COURT = { pdf: "PDF", latex: "Source LaTeX" } as const;

export function OptionsAffichage({
  corps,
  pdf,
  latex = null,
}: {
  corps: string | null;
  pdf: LienPdf | null;
  /** Source LaTeX d'un corrigé publié, à côté de son PDF. */
  latex?: LienPdf | null;
}) {
  const liens = liensAffichage(corps, pdf, latex);
  if (liens.length === 0) return null;
  return (
    <div className="barre-document__actions" role="group" aria-label="Affichage">
      {liens.map((lien) => (
        <a
          key={lien.kind}
          href={lien.href}
          data-affichage={lien.kind}
          className="bouton"
          {...(lien.externe
            ? { target: "_blank", rel: "noopener noreferrer", "aria-label": lien.label }
            : { "aria-current": "true" as const })}
        >
          {lien.kind === "markdown" ? lien.label : COURT[lien.kind]}
        </a>
      ))}
    </div>
  );
}
