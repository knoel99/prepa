import Link from "next/link";

import type { GroupeSession } from "@/lib/recherche";

import { LogoBanque } from "./LogoBanque";

/**
 * Vue Sessions du catalogue : une tuile par concours · filière · session (`regrouperSessions`),
 * logo de la banque, en-tête, ligne grise s'il y a lieu, puis les épreuves en puces-liens.
 * Une coche marque les épreuves qui ont un corrigé guidé ; « Copie IA » discret sinon.
 * Le logo est omis quand la liste est filtrée sur un seul concours (`sansBanque`).
 */
export function ListeSessions({ groupes, sansBanque = false }: { groupes: readonly GroupeSession[]; sansBanque?: boolean }) {
  return (
    <ul className="tuiles-sessions" aria-label="Sessions" role="list">
      {groupes.map((groupe) => {
        const id = `session-${groupe.cle.replace(/[^a-z0-9]+/g, "-")}`;
        return (
          <li key={groupe.cle}>
            <section className="tuile-session" aria-labelledby={id}>
              <header className="tuile-session__entete">
                {sansBanque ? null : <LogoBanque concours={groupe.code} />}
                <h3 id={id} className="tuile-session__titre">
                  {groupe.concours}
                  {groupe.filiere ? ` · ${groupe.filiere}` : null} · <strong>{groupe.session}</strong>
                </h3>
              </header>
              {groupe.synthese ? <p className="tuile-session__synthese">{groupe.synthese}</p> : null}
              <ul className="tuile-session__epreuves" role="list">
                {groupe.fiches.map((fiche) => (
                  <li key={fiche.slug}>
                    <Link href={`/epreuves/${fiche.slug}`} prefetch={false} data-slug={fiche.slug}
                      className={`puce-epreuve${fiche.corrige_guide ? " puce-epreuve--guide" : ""}`}>
                      {fiche.corrige_guide ? <span aria-hidden="true">✓</span> : null}
                      <span className="puce-epreuve__nom">{fiche.matiere_libelle}</span>
                      {fiche.corrige_guide ? <span className="sr-only">, corrigé guidé</span> : null}
                      {!fiche.corrige_guide && fiche.copie_ia ? <span className="puce-epreuve__copie">Copie IA</span> : null}
                    </Link>
                  </li>
                ))}
              </ul>
            </section>
          </li>
        );
      })}
    </ul>
  );
}
