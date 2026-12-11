import Link from "next/link";

import type { GroupeSession } from "@/lib/recherche";
import { COCHES_CORRIGE, emojiMatiere, etatCorrigeSession, type EtatCorrigeSession } from "@/lib/sessions";

import { LogoBanque } from "./LogoBanque";

function CocheCorrige({ etat }: { etat: EtatCorrigeSession }) {
  const { libelle, symbole } = COCHES_CORRIGE[etat];
  return (
    <span className={`coche-corrige${etat === "relu" ? " coche-corrige--double" : ""}`}
      aria-hidden="true" title={libelle}>
      {symbole}
    </span>
  );
}

/**
 * Vue Sessions du catalogue : une tuile par concours · filière · session (`regrouperSessions`),
 * logo de la banque, en-tête, ligne grise s'il y a lieu, puis les épreuves en puces-liens.
 * Une coche marque un corrigé IA disponible, deux signalent la relecture par une autre IA.
 * Le logo est omis quand la liste est filtrée sur un seul concours (`sansBanque`).
 */
export function ListeSessions({ groupes, sansBanque = false }: { groupes: readonly GroupeSession[]; sansBanque?: boolean }) {
  return (
    <>
      <ul className="legende-sessions" aria-label="Signification des coches" role="list">
        {(["disponible", "relu"] as const).map((etat) => (
          <li key={etat}><CocheCorrige etat={etat} /> {COCHES_CORRIGE[etat].libelle}</li>
        ))}
      </ul>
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
                  {groupe.fiches.map((fiche) => {
                    const etat = etatCorrigeSession(fiche);
                    return (
                      <li key={fiche.slug}>
                        <Link href={`/epreuves/${fiche.slug}`} prefetch={false} data-slug={fiche.slug}
                          className="puce-epreuve"
                          aria-label={etat ? `${fiche.matiere_libelle}, ${COCHES_CORRIGE[etat].libelle}` : undefined}>
                          <span className="puce-epreuve__icone" aria-hidden="true">{emojiMatiere(fiche)}</span>
                          <span className="puce-epreuve__nom">{fiche.matiere_libelle}</span>
                          {etat ? <CocheCorrige etat={etat} /> : null}
                          {!etat && fiche.copie_ia ? <span className="puce-epreuve__copie">Copie IA</span> : null}
                        </Link>
                      </li>
                    );
                  })}
                </ul>
              </section>
            </li>
          );
        })}
      </ul>
    </>
  );
}
