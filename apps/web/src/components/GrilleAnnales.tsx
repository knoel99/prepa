import Link from "next/link";
import type { EpreuveList } from "@/lib/types";

const ORDRE_MATIERE = ["Maths A", "Maths B", "Physique", "Informatique A"];

function grouper(epreuves: EpreuveList[]): [string, EpreuveList[]][] {
  const groupes = new Map<string, EpreuveList[]>();
  for (const ep of epreuves) {
    const liste = groupes.get(ep.matiere) ?? [];
    liste.push(ep);
    groupes.set(ep.matiere, liste);
  }
  return [...groupes.entries()].sort((a, b) => {
    const ia = ORDRE_MATIERE.indexOf(a[0]);
    const ib = ORDRE_MATIERE.indexOf(b[0]);
    return (ia === -1 ? 99 : ia) - (ib === -1 ? 99 : ib);
  });
}

function LienOfficiel({
  href,
  label,
  disponible,
}: {
  href: string | null | undefined;
  label: string;
  disponible: boolean;
}) {
  if (!disponible || !href) {
    return <span className="grille__absent">—</span>;
  }
  return (
    <a
      href={href}
      target="_blank"
      rel="noopener noreferrer"
      className="grille__lien"
      aria-label={`${label} (source officielle)`}
    >
      {label}
      <span aria-hidden> ↗</span>
    </a>
  );
}

function LienCorrige({ ep }: { ep: EpreuveList }) {
  if (!ep.has_corrige && ep.nb_copies === 0) {
    return <span className="grille__absent">—</span>;
  }
  const label = ep.has_corrige ? "Corrigé" : "Copie IA";
  return (
    <Link href={`/epreuves/${ep.slug}`} className="grille__lien grille__lien--corrige">
      {label}
      <span aria-hidden> →</span>
    </Link>
  );
}

/** Une plaque de verre par matière ; colonnes = sessions, lignes = pièces du dossier. */
export function GrilleAnnales({ epreuves }: { epreuves: EpreuveList[] }) {
  const groupes = grouper(epreuves);

  return (
    <div className="flex flex-col gap-7">
      {groupes.map(([matiere, liste]) => {
        const triees = [...liste].sort((a, b) => b.annee - a.annee);
        const annees = [...new Set(triees.map((e) => e.annee))].sort((a, b) => b - a);

        return (
          <section key={matiere} className="verre p-5 sm:p-6">
            <header className="mb-4 flex items-baseline justify-between gap-4">
              <h2 className="grille__titre">{matiere}</h2>
              <span className="mono text-[0.68rem] uppercase tracking-[0.14em] text-brume/70">
                {annees.length} session{annees.length > 1 ? "s" : ""}
              </span>
            </header>

            <div className="grille__scroll">
              <table className="grille__table">
                <thead>
                  <tr>
                    <th scope="col" className="grille__th">
                      Session
                    </th>
                    {annees.map((annee) => (
                      <th key={annee} scope="col" className="grille__th grille__th--annee">
                        {annee}
                      </th>
                    ))}
                  </tr>
                </thead>
                <tbody>
                  {(["Sujet", "Rapport", "Corrigé"] as const).map((ligne) => (
                    <tr key={ligne}>
                      <th scope="row" className="grille__th">
                        {ligne}
                      </th>
                      {annees.map((annee) => {
                        const ep = triees.find((e) => e.annee === annee);
                        if (!ep) {
                          return (
                            <td key={annee} className="grille__cell">
                              <span className="grille__absent">—</span>
                            </td>
                          );
                        }
                        return (
                          <td key={annee} className="grille__cell">
                            {ligne === "Sujet" && (
                              <LienOfficiel
                                href={ep.sujet_url}
                                label="Sujet"
                                disponible={ep.has_sujet || Boolean(ep.sujet_url)}
                              />
                            )}
                            {ligne === "Rapport" && (
                              <LienOfficiel
                                href={ep.rapport_url}
                                label="Rapport"
                                disponible={ep.has_rapport || Boolean(ep.rapport_url)}
                              />
                            )}
                            {ligne === "Corrigé" && <LienCorrige ep={ep} />}
                          </td>
                        );
                      })}
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </section>
        );
      })}
    </div>
  );
}
