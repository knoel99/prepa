import { liensAffichage, type LienPdf } from "@/lib/affichageFiche";

/** Markdown à côté du PDF. L'un ou l'autre peut manquer : la rangée suit. */
export function OptionsAffichage({
  corps,
  pdf,
}: {
  corps: string | null;
  pdf: LienPdf | null;
}) {
  const liens = liensAffichage(corps, pdf);
  if (liens.length === 0) return null;
  return (
    <div
      className={liens.length > 1 ? "mt-8 flex flex-wrap gap-x-6 gap-y-2" : "mt-8"}
      role="group"
      aria-label="Affichage"
    >
      {liens.map((lien) => (
        <a
          key={lien.kind}
          href={lien.href}
          data-affichage={lien.kind}
          className="underline"
          {...(lien.externe
            ? { target: "_blank", rel: "noopener noreferrer" }
            : { "aria-current": "true" as const })}
        >
          {lien.label}
        </a>
      ))}
    </div>
  );
}
