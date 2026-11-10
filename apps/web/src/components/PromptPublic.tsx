import Link from "next/link";

import { LIBELLES_MODE, MODES_CORRIGE, type ModeCorrige } from "@/lib/corriges";
import { SITE_URL } from "@/lib/marque";
import {
  CHAPO_PROMPT,
  TITRE_PROMPT,
  USAGE_MODE_PROMPT,
  etapesProduction,
  hrefPrompt,
  libelleModePrompt,
  texteDocuments,
  type PromptPublic as Donnees,
} from "@/lib/promptPublic";
import { CopierBouton } from "./CopierBouton";

/**
 * Onglet « Prompt » (rendu serveur, sans script inline) : documents à joindre,
 * prompt brut ou guidé à copier, et comment nous avons produit le corrigé.
 * La bascule Brut | Guidé suit celle de l'onglet Corrigé IA (`?mode=brut|guide`).
 */
export function PromptPublic({
  slug,
  donnees,
  mode,
}: {
  slug: string;
  donnees: Donnees | null;
  mode: ModeCorrige;
}) {
  if (!donnees) {
    return <p className="texte-aide mt-2">Le prompt de cette épreuve est momentanément indisponible.</p>;
  }
  const { etapes, notes } = etapesProduction(donnees.production);
  const prompt = donnees.prompts[mode];
  return (
    <div className="prompt-public">
      <section aria-labelledby="prompt-titre">
        <h2 id="prompt-titre" className="titre-section">
          {TITRE_PROMPT}
        </h2>
        <p className="prompt-public__chapo">{CHAPO_PROMPT}</p>
      </section>

      <section aria-labelledby="prompt-documents" className="surface prompt-public__bloc">
        <div className="prompt-public__entete">
          <h3 id="prompt-documents" className="prompt-public__titre">
            1. Documents à joindre
          </h3>
          <CopierBouton
            texte={texteDocuments(donnees.documents, SITE_URL)}
            label="Copier la liste"
            cible="des documents à joindre"
          />
        </div>
        <ul className="prompt-public__documents">
          {donnees.documents.map((doc) => (
            <li key={`${doc.type}-${doc.libelle}`}>
              {doc.url ? (
                <a href={doc.url} target="_blank" rel="noopener noreferrer" className="lien">
                  {doc.libelle}
                </a>
              ) : (
                <span>{doc.libelle}</span>
              )}
              {doc.note ? <span className="prompt-public__note"> — {doc.note}</span> : null}
            </li>
          ))}
        </ul>
      </section>

      <section aria-labelledby="prompt-texte" className="surface prompt-public__bloc">
        <div className="prompt-public__entete">
          <h3 id="prompt-texte" className="prompt-public__titre">
            2. {libelleModePrompt(mode)}
          </h3>
          <CopierBouton texte={prompt} label="Copier le prompt" cible={libelleModePrompt(mode).toLowerCase()} />
        </div>
        <div className="bascule-corrige">
          <div className="selecteur" role="group" aria-label="Type de corrigé visé">
            {MODES_CORRIGE.map((m) => (
              <Link
                key={m}
                href={hrefPrompt(slug, m)}
                aria-current={m === mode ? "page" : undefined}
                className="selecteur__option"
              >
                {LIBELLES_MODE[m]}
              </Link>
            ))}
          </div>
          <p className="bascule-corrige__usage">{USAGE_MODE_PROMPT[mode]}</p>
        </div>
        <pre className="prompt-public__prompt" tabIndex={0} aria-label={libelleModePrompt(mode)}>
          {prompt}
        </pre>
      </section>

      <section aria-labelledby="prompt-production" className="surface prompt-public__bloc">
        <h3 id="prompt-production" className="prompt-public__titre">
          Comment nous l&apos;avons produit
        </h3>
        {etapes.length ? (
          <ol className="prompt-public__liste">
            {etapes.map((etape) => (
              <li key={etape}>{etape}</li>
            ))}
          </ol>
        ) : null}
        {notes.map((note) => (
          <p key={note} className="prompt-public__note-bloc">
            {note}
          </p>
        ))}
        <h3 className="prompt-public__titre prompt-public__titre--suite">Conseils</h3>
        <ul className="prompt-public__liste">
          {donnees.conseils.map((conseil) => (
            <li key={conseil}>{conseil}</li>
          ))}
        </ul>
      </section>
    </div>
  );
}
