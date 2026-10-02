import Link from "next/link";
import { CopieViewer } from "./CopieViewer";
import { CopierBouton } from "./CopierBouton";

export type VueDocument = "lecture" | "source";

/**
 * Consultation d'un document déjà chargé : Lecture (Markdown + KaTeX) ou Source.
 * La bascule est un lien (`?vue=`) pour rester lisible sans état client.
 */
export function DocumentPanneau({
  contenu,
  baseHref,
  vue,
}: {
  contenu: string;
  baseHref: string;
  vue: VueDocument;
}) {
  const lien = (v: VueDocument, label: string) => (
    <Link
      href={v === "source" ? `${baseHref}&vue=source` : baseHref}
      aria-pressed={vue === v}
      className="segments__btn"
    >
      {label}
    </Link>
  );

  return (
    <div>
      <div className="mb-5 flex flex-wrap items-center justify-end gap-3">
        <div className="segments" role="group" aria-label="Vue du document">
          {lien("lecture", "Lecture")}
          {lien("source", "Source")}
        </div>
        <CopierBouton texte={contenu} />
      </div>

      <div className="feuille">
        {vue === "lecture" ? (
          <CopieViewer contenu={contenu} />
        ) : (
          <pre className="overflow-x-auto text-[0.9rem] leading-relaxed whitespace-pre-wrap">
            {contenu}
          </pre>
        )}
      </div>
    </div>
  );
}
