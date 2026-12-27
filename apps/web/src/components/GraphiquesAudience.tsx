// Graphiques de /statistiques, rendus côté serveur sans bibliothèque ni JavaScript.
// Le tracé SVG s'étire sur la largeur (preserveAspectRatio="none", traits non déformés) ;
// axes, légende et dates sont en HTML pour garder une taille de texte lisible partout.
// Survol : une infobulle native (<title>) par jour ou par segment. Un clic sur le graphique
// (case à cocher cachée dans un <label>, CSS seul) affiche les valeurs au-dessus des barres.
import { graduations, type Affichage, type JourAudience } from "@/lib/statistiques";

const nombre = new Intl.NumberFormat("fr-FR");
const dateCourte = new Intl.DateTimeFormat("fr-FR", { day: "numeric", month: "short", timeZone: "UTC" });
const date = (jour: string) => dateCourte.format(new Date(`${jour}T00:00:00Z`));

export type PointJour = { jour: string };
export type Serie<P extends PointJour = JourAudience> = {
  libelle: string; couleur: string; valeur: (j: P) => number | null;
};

/** Couleurs des séries, dans l'ordre (palette validée, `.viz` de globals.css). */
export const COULEURS = ["var(--serie-1)", "var(--serie-2)", "var(--serie-3)", "var(--serie-4)"];

const L = 1000; // largeur du repère
const H = 200; // hauteur du repère

function Legende({ series }: { series: { libelle: string; couleur: string }[] }) {
  return (
    <ul role="list" className="flex flex-wrap gap-x-4 gap-y-1 text-xs text-gris">
      {series.map((s) => (
        <li key={s.libelle} className="flex items-center gap-1.5">
          <span aria-hidden className="inline-block size-2.5 rounded-sm" style={{ background: s.couleur }} />
          {s.libelle}
        </li>
      ))}
    </ul>
  );
}

/** Valeur écrite au-dessus d'une barre ou d'un point, en % du repère. */
type Etiquette = { cle: string; gauche: number; bas: number; valeur: number };

/** Repère commun : graduations à gauche, tracé, dates aux extrémités et au milieu. */
function Repere({ titre, jours, haut, ticks, plafond, legende, etiquettes, children }: {
  titre: string; jours: PointJour[]; haut: number; ticks: number[];
  plafond?: number | null;
  legende?: { libelle: string; couleur: string }[]; etiquettes: Etiquette[]; children: React.ReactNode;
}) {
  const milieu = jours[Math.floor((jours.length - 1) / 2)];
  const yPlafond = plafond != null && haut > 0 ? H - (plafond / haut) * H : null;
  return (
    <section className="viz mt-8">
      <div className="flex flex-wrap items-baseline justify-between gap-2">
        <h2 className="titre-section">{titre}</h2>
        {legende && (legende.length > 1 || plafond != null) ? <Legende series={legende} /> : null}
      </div>
      <div className="mt-3 flex gap-2">
        <div className="relative w-12 shrink-0 text-right text-xs text-gris tabular-nums" aria-hidden>
          {ticks.map((t) => (
            <span key={t} className="absolute right-0 -translate-y-1/2" style={{ top: `${100 - (t / ticks[4]) * 100}%` }}>
              {nombre.format(t)}
            </span>
          ))}
        </div>
        <label className="viz__trace relative min-w-0 flex-1 cursor-pointer" title="Cliquer pour afficher ou masquer les valeurs">
          <input type="checkbox" className="viz__bascule sr-only" aria-label={`${titre} : afficher les valeurs`} />
          <svg viewBox={`0 0 ${L} ${H}`} preserveAspectRatio="none" className="block h-48 w-full overflow-visible"
            role="img" aria-label={`${titre}, du ${date(jours[0].jour)} au ${date(jours.at(-1)!.jour)}`}>
            {ticks.map((t) => (
              <line key={t} x1={0} x2={L} y1={H - (t / ticks[4]) * H} y2={H - (t / ticks[4]) * H}
                stroke="var(--color-filet)" vectorEffect="non-scaling-stroke" />
            ))}
            {yPlafond != null ? (
              <line x1={0} x2={L} y1={yPlafond} y2={yPlafond} stroke="var(--color-encre)"
                strokeDasharray="6 4" vectorEffect="non-scaling-stroke">
                <title>{`Limite du forfait : ${nombre.format(plafond!)}`}</title>
              </line>
            ) : null}
            {children}
          </svg>
          {/* En HTML : le SVG étiré déformerait le texte. */}
          <span className="viz__valeurs" aria-hidden>
            {etiquettes.map((e) => (
              <span key={e.cle} className="viz__valeur" style={{ left: `${e.gauche}%`, bottom: `${e.bas}%` }}>
                {nombre.format(e.valeur)}
              </span>
            ))}
          </span>
        </label>
      </div>
      <div className="ml-14 mt-1 flex justify-between text-xs text-gris" aria-hidden>
        <span>{date(jours[0].jour)}</span>
        {milieu ? <span>{date(milieu.jour)}</span> : null}
        <span>{date(jours.at(-1)!.jour)}</span>
      </div>
    </section>
  );
}

/**
 * Une ou plusieurs mesures par jour, même unité, un seul axe : en courbes, ou en barres
 * (simples pour une mesure, côte à côte pour plusieurs).
 */
export function Evolution<P extends PointJour>({ titre, jours, series, unite, affichage, plafond, fractionnaire }: {
  titre: string; jours: P[]; series: Serie<P>[]; unite?: string; affichage: Affichage;
  plafond?: number | null; fractionnaire?: boolean;
}) {
  if (jours.length === 0) return null;
  const mesure = Math.max(0, plafond ?? 0, ...jours.flatMap((j) => series.map((s) => s.valeur(j) ?? 0)));
  const ticks = graduations(mesure, fractionnaire);
  const haut = ticks[4];
  const barres = affichage === "barres";
  // En barres, chaque jour occupe une case ; en courbes, les points vont d'un bord à l'autre.
  const pas = barres ? L / jours.length : jours.length > 1 ? L / (jours.length - 1) : 0;
  const x = (i: number) => (barres ? (i + 0.5) * pas : jours.length > 1 ? i * pas : L / 2);
  const y = (v: number) => H - (v / haut) * H;
  const largeur = (pas * 0.7) / series.length;
  const etiquettes = jours.flatMap((j, i) => series.flatMap((s, k) => {
    const v = s.valeur(j);
    const centre = barres ? x(i) - pas * 0.35 + (k + 0.5) * largeur : x(i);
    return v == null ? [] : [{ cle: `${j.jour}-${k}`, gauche: (centre / L) * 100, bas: (v / haut) * 100, valeur: v }];
  }));
  return (
    <Repere titre={titre} jours={jours} haut={haut} ticks={ticks} plafond={plafond}
      legende={plafond != null ? [...series, { libelle: "Limite du forfait", couleur: "var(--color-encre)" }] : series}
      etiquettes={etiquettes}>
      {barres
        ? jours.flatMap((j, i) => series.map((s, k) => {
          const v = s.valeur(j);
          return v ? (
            <rect key={`${j.jour}-${k}`} x={x(i) - pas * 0.35 + k * largeur} y={y(v)} width={largeur} height={H - y(v)}
              fill={s.couleur} />
          ) : null;
        }))
        : series.map((s) => (
          <polyline key={s.libelle} fill="none" stroke={s.couleur} strokeWidth={2} strokeLinejoin="round"
            vectorEffect="non-scaling-stroke"
            points={jours.flatMap((j, i) => { const v = s.valeur(j); return v == null ? [] : [`${x(i)},${y(v)}`]; }).join(" ")} />
        ))}
      {jours.map((j, i) => (
        // Bande de survol d'un jour entier : plus large que le trait ou la barre.
        <rect key={j.jour} x={x(i) - pas / 2} y={0} width={Math.max(pas, 1)} height={H} fill="transparent">
          <title>{`${date(j.jour)} — ${series.map((s) => `${s.libelle} : ${s.valeur(j) == null ? "—" : nombre.format(s.valeur(j)!)}${unite ? ` ${unite}` : ""}`).join(" · ")}`}</title>
        </rect>
      ))}
    </Repere>
  );
}

/** Barres empilées par jour (segments dans l'ordre donné, du bas vers le haut). */
export function BarresEmpilees<P extends PointJour>({ titre, jours, segments }: {
  titre: string; jours: P[];
  segments: (j: P) => { libelle: string; valeur: number }[];
}) {
  if (jours.length === 0) return null;
  const ticks = graduations(Math.max(0, ...jours.map((j) => segments(j).reduce((s, x) => s + x.valeur, 0))));
  const haut = ticks[4];
  const largeur = L / jours.length;
  const legende = segments(jours[0]).map((s, i) => ({ libelle: s.libelle, couleur: COULEURS[i] }));
  // Une valeur par pile : le total du jour.
  const etiquettes = jours.map((j, i) => {
    const total = segments(j).reduce((t, x) => t + x.valeur, 0);
    return { cle: j.jour, gauche: ((i + 0.5) / jours.length) * 100, bas: (total / haut) * 100, valeur: total };
  });
  return (
    <Repere titre={titre} jours={jours} haut={haut} ticks={ticks} legende={legende} etiquettes={etiquettes}>
      {jours.map((j, i) => {
        let base = H;
        return segments(j).map((s, k) => {
          const h = (s.valeur / haut) * H;
          base -= h;
          return h > 0 ? (
            <rect key={`${j.jour}-${k}`} x={i * largeur + largeur * 0.15} y={base} width={largeur * 0.7}
              height={Math.max(0, h - 1)} fill={COULEURS[k]}>
              <title>{`${date(j.jour)} — ${s.libelle} : ${nombre.format(s.valeur)} requêtes`}</title>
            </rect>
          ) : null;
        });
      })}
    </Repere>
  );
}

/** Part de deux catégories sur la période (barre à 100 %, valeurs écrites). */
export function Partage({ titre, parts }: { titre: string; parts: { libelle: string; valeur: number }[] }) {
  const total = parts.reduce((s, p) => s + p.valeur, 0);
  if (total === 0) return null;
  const couleurs = ["var(--serie-1)", "var(--serie-2)"];
  return (
    <section className="viz mt-8">
      <h2 className="titre-section">{titre}</h2>
      <div className="mt-3 flex h-6 gap-0.5 overflow-hidden rounded" role="img"
        aria-label={parts.map((p) => `${p.libelle} ${Math.round((p.valeur / total) * 100)} %`).join(", ")}>
        {parts.map((p, i) => p.valeur > 0 ? (
          <div key={p.libelle} style={{ width: `${(p.valeur / total) * 100}%`, background: couleurs[i] }}
            title={`${p.libelle} : ${nombre.format(p.valeur)}`} />
        ) : null)}
      </div>
      <Legende series={parts.map((p, i) => ({
        libelle: `${p.libelle} : ${Math.round((p.valeur / total) * 100)} % (${nombre.format(p.valeur)})`,
        couleur: couleurs[i],
      }))} />
    </section>
  );
}
