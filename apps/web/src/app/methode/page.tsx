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
    couleur: "var(--color-ink-2)",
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
    couleur: "var(--color-jury)",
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
    <div className="mx-auto max-w-4xl px-4 pb-20 pt-10 sm:pt-14">
      <Link href="/" className="mono text-xs text-encre hover:text-encre-dark">
        ← Catalogue
      </Link>

      {/* Hero — même signature que l'accueil : la marge du correcteur. */}
      <header className="bc-hero seyes marge-trace mt-4">
        <span className="marge-note" aria-hidden>
          Vu.
        </span>
        <p className="eyebrow reveal reveal-1">La méthode</p>
        <h1 className="bc-titre reveal reveal-2 mt-4">
          On ne demande pas au modèle
          <br />
          <span className="corr">d&apos;improviser.</span>
        </h1>
        <p className="reveal reveal-3 mt-6 max-w-2xl text-lg leading-relaxed text-ink-2">
          Une copie n&apos;est jamais rédigée à partir du seul sujet. On injecte au modèle{" "}
          <strong className="font-semibold text-ink">trois documents ancrés</strong>{" "}
          sur l&apos;épreuve exacte — puis on lui demande une copie qui tient dans ce cadre. Rien n&apos;est inventé
          hors des attentes du concours.
        </p>
      </header>

      {/* Les trois documents injectés. */}
      <section className="mt-16" aria-labelledby="ingredients">
        <h2 id="ingredients" className="font-serif text-2xl font-semibold text-ink">
          Trois documents, une copie
        </h2>
        <div className="mt-8 space-y-8">
          {INGREDIENTS.map((it) => (
            <article key={it.cle} className="flex gap-5">
              <span
                className="mt-2 h-3 w-3 flex-none rounded-full"
                style={{ background: it.couleur }}
                aria-hidden
              />
              <div>
                <h3 className="font-serif text-xl font-semibold text-ink">{it.cle}</h3>
                <p className="mt-1.5 leading-relaxed text-ink-2">{it.texte}</p>
              </div>
            </article>
          ))}
        </div>
      </section>

      {/* Copie IA vs corrigé — la distinction de vocabulaire. */}
      <section className="mt-16 grid gap-4 sm:grid-cols-2" aria-label="Copie IA et corrigé">
        <div className="paper rounded-[3px] p-6">
          <span className="chip chip--encre">Copie IA</span>
          <p className="mt-4 leading-relaxed text-ink-2">
            La production par défaut : au programme et sur annales, <em>sans</em>{" "}
            le rapport du jury de l&apos;épreuve courante. Une IA-candidate qui compose.
          </p>
        </div>
        <div className="paper rounded-[3px] p-6">
          <span className="stamp">✓ Vu — jury</span>
          <p className="mt-4 leading-relaxed text-ink-2">
            Quand le rapport de l&apos;épreuve est injecté, la copie devient un{" "}
            <strong className="font-semibold text-ink">corrigé</strong>. Le mot se mérite : il suppose
            la relecture par le jury. Sinon, on dit « copie ».
          </p>
        </div>
      </section>

      {/* L'échelle de préparation — le levier expérimental. */}
      <section className="mt-16" aria-labelledby="paliers">
        <h2 id="paliers" className="font-serif text-2xl font-semibold text-ink">
          Quatre paliers de préparation
        </h2>
        <p className="mt-2 max-w-2xl text-ink-2">
          On mesure l&apos;effet de chaque document en préparant l&apos;IA-candidate par étapes
          cumulatives — du modèle nu jusqu&apos;au corrigé relu par le jury.
        </p>
        <div className="mt-8 space-y-7">
          {PALIERS.map((p) => (
            <div key={p.num} className="methode-etape" data-jury={p.jury ? "" : undefined}>
              <span className="methode-num">{p.num}</span>
              <h3 className="mt-1 font-serif text-lg font-semibold text-ink">
                {p.nom}
                {p.jury && <span className="stamp ml-3 align-middle">✓ corrigé</span>}
              </h3>
              <p className="mt-1 leading-relaxed text-ink-2">{p.texte}</p>
            </div>
          ))}
        </div>
      </section>

      <div className="mt-16 border-t border-rule pt-8">
        <Link href="/" className="btn btn--primary">
          Parcourir les épreuves
        </Link>
      </div>
    </div>
  );
}
