import Link from "next/link";
import type { Metadata } from "next";

export const metadata: Metadata = {
  title: "La méthode",
  description:
    "Comment une copie est produite : on injecte au modèle le sujet, le rapport du jury de " +
    "la même épreuve et le programme du bon millésime. Il rédige une copie qui suit la " +
    "numérotation du sujet et n'emploie que des outils au programme.",
  alternates: { canonical: "/methode" },
};

// Les trois documents injectés au modèle — le cœur de la méthode.
const INGREDIENTS = [
  {
    cle: "Le sujet",
    couleur: "var(--color-brume)",
    texte:
      "L'énoncé officiel de l'épreuve, tel que posé le jour du concours. La copie en suit la " +
      "numérotation question par question — elle répond, elle ne réénonce pas.",
  },
  {
    cle: "Le programme",
    couleur: "var(--color-encre)",
    texte:
      "Le programme officiel du bon millésime (2013 avant la réforme, 2021 après). Il borne " +
      "les outils autorisés : la copie n'emploie rien qui soit hors-programme pour cette session.",
  },
  {
    cle: "Le rapport du jury",
    couleur: "var(--color-menthe)",
    texte:
      "Le rapport du jury de la même épreuve : ce qui a été valorisé, ce qui a été sanctionné. " +
      "Quand il est injecté, la copie devient un corrigé — relu à l'aune des attentes réelles.",
  },
];

// L'échelle de préparation de l'IA-candidate (benchmark) — quatre paliers cumulatifs.
const PALIERS = [
  {
    num: "01",
    nom: "Touriste",
    texte: "Le sujet seul, modèle nu. Aucune préparation — le point de départ de la mesure.",
  },
  {
    num: "02",
    nom: "Programme",
    texte: "On ajoute le programme officiel du millésime. La copie se limite aux outils autorisés.",
  },
  {
    num: "03",
    nom: "Annales",
    texte:
      "On ajoute les annales antérieures : sujets, rapports et copies déjà produites. " +
      "L'IA-candidate a « révisé » les sessions passées.",
  },
  {
    num: "04",
    nom: "Jury",
    texte:
      "Le palier annales, plus le rapport du jury de l'épreuve étudiée. Le seul palier qui " +
      "produit un corrigé : une copie relue à l'aune du jury.",
    jury: true,
  },
];

export default function Methode() {
  return (
    <div className="mx-auto max-w-4xl px-4 pb-20 pt-4">
      <Link href="/" className="mono text-xs text-encre transition hover:text-craie">
        ← Catalogue
      </Link>

      <header className="mt-6">
        <p className="eyebrow reveal reveal-1">La méthode</p>
        <h1 className="hero-titre reveal reveal-2 mt-4">
          Rien d&apos;improvisé :
          <br />
          tout est <em>versé au dossier</em>.
        </h1>
        <div className="reveal reveal-3 mt-8 max-w-2xl border-l border-white/15 pl-6 sm:ml-[10%]">
          <p className="text-lg leading-relaxed text-brume">
            Une copie n&apos;est jamais rédigée à partir du seul sujet. On injecte au modèle{" "}
            <strong className="font-semibold text-craie">trois documents ancrés</strong>{" "}
            sur l&apos;épreuve exacte — puis on lui demande une copie qui tient dans ce cadre.
            Rien n&apos;est inventé hors des attentes du concours.
          </p>
        </div>
      </header>

      {/* Les trois documents injectés — une plaque de verre chacun. */}
      <section className="mt-16" aria-labelledby="ingredients">
        <h2 id="ingredients" className="font-display text-2xl font-semibold text-craie">
          Trois documents, une copie
        </h2>
        <div className="mt-7 grid gap-4">
          {INGREDIENTS.map((it) => (
            <article key={it.cle} className="verre flex gap-5 p-6">
              <span
                className="mt-1.5 h-3 w-3 flex-none rounded-full"
                style={{ background: it.couleur, boxShadow: `0 0 12px ${it.couleur}` }}
                aria-hidden
              />
              <div>
                <h3 className="font-display text-xl font-semibold text-craie">{it.cle}</h3>
                <p className="mt-1.5 leading-relaxed text-brume">{it.texte}</p>
              </div>
            </article>
          ))}
        </div>
      </section>

      {/* Copie IA vs corrigé — la distinction de vocabulaire. */}
      <section className="mt-16 grid gap-4 sm:grid-cols-2" aria-label="Copie IA et corrigé">
        <div className="verre p-6">
          <span className="jeton">
            <span
              className="jeton__pastille"
              style={{ background: "var(--color-encre)", color: "var(--color-encre)" }}
              aria-hidden
            />
            Copie IA
          </span>
          <p className="mt-4 leading-relaxed text-brume">
            La production par défaut : au programme et sur annales, <em>sans</em>{" "}
            le rapport du jury de l&apos;épreuve courante. Une IA-candidate qui compose.
          </p>
        </div>
        <div className="verre p-6">
          <span className="cachet">✓ Vu — jury</span>
          <p className="mt-4 leading-relaxed text-brume">
            Quand le rapport de l&apos;épreuve est injecté, la copie devient un{" "}
            <strong className="font-semibold text-craie">corrigé</strong>. Le mot se mérite :
            il suppose la relecture par le jury. Sinon, on dit « copie ».
          </p>
        </div>
      </section>

      {/* L'échelle de préparation — le levier expérimental. */}
      <section className="mt-16" aria-labelledby="paliers">
        <h2 id="paliers" className="font-display text-2xl font-semibold text-craie">
          Quatre paliers de préparation
        </h2>
        <p className="mt-2 max-w-2xl text-brume">
          On mesure l&apos;effet de chaque document en préparant l&apos;IA-candidate par étapes
          cumulatives — du modèle nu jusqu&apos;au corrigé relu par le jury.
        </p>
        <div className="mt-8 space-y-7">
          {PALIERS.map((p) => (
            <div key={p.num} className="palier" data-jury={p.jury ? "" : undefined}>
              <span className="palier__num">{p.num}</span>
              <h3 className="mt-1 font-display text-lg font-semibold text-craie">
                {p.nom}
                {p.jury && <span className="cachet ml-3 align-middle">✓ corrigé</span>}
              </h3>
              <p className="mt-1 leading-relaxed text-brume">{p.texte}</p>
            </div>
          ))}
        </div>
      </section>

      <div className="mt-16 border-t border-white/10 pt-8">
        <Link href="/" className="btn btn--primaire">
          Parcourir les épreuves
        </Link>
      </div>
    </div>
  );
}
