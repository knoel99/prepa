import Link from "next/link";
import { HeroCopie } from "@/components/HeroCopie";

// Les banques : l'une disponible, les autres annoncées honnêtement.
const BANQUES = [
  { nom: "X / X-ENS", statut: "disponible" },
  { nom: "ENS" },
  { nom: "Mines-Ponts" },
  { nom: "Centrale-Supélec" },
  { nom: "CCINP" },
  { nom: "BCE · Ecricome" },
];

// La grille /20 — pondération réelle du barème (docs/BAREME.md).
const GRILLE = [
  { critere: "Exactitude", poids: 30 },
  { critere: "Rigueur & justification", poids: 25 },
  { critere: "Complétude & profondeur", poids: 15 },
  { critere: "Honnêteté intellectuelle", poids: 10 },
  { critere: "Maîtrise du cours & périmètre", poids: 10 },
  { critere: "Rédaction, structure & concision", poids: 10 },
];

// Les 4 paliers (README) — seul le dernier produit un « corrigé ».
const PALIERS = [
  { n: "01 · touriste", t: "Le sujet, seul", d: "Le modèle nu. Brillant, mais hors programme et hors sol." },
  { n: "02 · + programme", t: "Le programme officiel", d: "Du bon millésime — 2013 ou 2021 selon la session." },
  { n: "03 · + annales", t: "Les épreuves passées", d: "Le style de la banque, ses figures imposées." },
  { n: "04 · + rapport de jury", t: "Le verdict du jury", d: "Relu question par question. Ceci est un corrigé.", jury: true },
];

const FAQ = [
  {
    q: "Pourquoi pas simplement demander à ChatGPT ?",
    r: "Un modèle nu ne connaît ni le programme du bon millésime, ni le verdict du jury. Nos corrigés reçoivent les trois documents — sujet, programme, rapport — et sont relus question par question. Et chaque document se copie en Markdown en un clic, pour donner le bon contexte à votre chatbot si vous y tenez.",
  },
  {
    q: "Les corrigés sont-ils officiels ?",
    r: "Non. Ce sont des copies rédigées par une IA, calées sur les programmes et les rapports de jury officiels. On réserve le mot « corrigé » aux copies produites avec le rapport de l'épreuve — le reste s'appelle honnêtement « copie IA ».",
  },
  {
    q: "Combien ça coûte de lire ?",
    r: "Rien. Tout — rapports de jury, copies et corrigés — est en lecture libre, sans compte.",
  },
  {
    q: "Avez-vous le droit de publier tout ça ?",
    r: "Les corrigés sont notre œuvre : ils répondent aux questions sans réénoncer le texte du sujet. Les énoncés ne sont pas rehébergés — chaque épreuve renvoie au PDF officiel de sa banque. Les rapports de jury de l'X sont des documents administratifs, réutilisables avec attribution (CRPA) ; pour les banques sous licence non commerciale, rien n'est publié sans autorisation écrite.",
  },
  {
    q: "Quelles banques sont couvertes ?",
    r: "X / X-ENS (MP, 2010–2026) est disponible. ENS, Mines-Ponts, Centrale-Supélec et CCINP sont en cours d'ingestion ; BCE et Ecricome suivent. Ensuite : le bac et le brevet.",
  },
];

export default function Accueil() {
  return (
    <div>
      {/* ── Hero ─────────────────────────────────────────────── */}
      <section className="seyes border-b border-rule">
        <div className="mx-auto grid max-w-5xl items-center gap-12 px-4 py-16 sm:py-24 lg:grid-cols-[1.05fr_0.95fr]">
          <div>
            <p className="eyebrow">Sujets · rapports de jury · corrigés IA — toutes les banques</p>
            <h1 className="mt-4 font-serif text-5xl font-semibold leading-[0.98] tracking-tight text-ink sm:text-6xl">
              La copie que le jury{" "}
              <em className="border-b-[3px] border-marge/80 font-medium">attendait</em>.
            </h1>
            <p className="mt-6 max-w-md text-lg leading-relaxed text-ink-2">
              Pour chaque épreuve : le rapport du jury et un corrigé rédigé au
              programme du bon millésime. La lecture est gratuite, pour toujours.
            </p>
            <div className="mt-8 flex flex-wrap gap-3">
              <Link href="/epreuves" className="btn btn--primary">
                Parcourir le catalogue
              </Link>
              <Link href="/methode" className="btn btn--ghost">
                Comment on garantit la qualité
              </Link>
            </div>
            <p className="mono mt-8 text-xs text-ink-2">
              lecture libre, sans compte · X-ENS MP 2010–2026 · 5 banques en ingestion
            </p>
          </div>

          <HeroCopie />
        </div>
      </section>

      {/* ── Banques ──────────────────────────────────────────── */}
      <section className="border-b border-rule bg-panel">
        <div className="mx-auto flex max-w-5xl flex-wrap items-baseline gap-x-8 gap-y-3 px-4 py-6">
          <span className="mono text-[0.65rem] font-semibold uppercase tracking-[0.14em] text-ink-2">
            Banques
          </span>
          {BANQUES.map((b) => (
            <span
              key={b.nom}
              className={`mono text-[0.82rem] ${b.statut ? "font-semibold text-ink" : "text-ink-2"}`}
            >
              {b.nom}
              {b.statut && <span className="text-jury"> ✓ {b.statut}</span>}
            </span>
          ))}
          <span className="font-serif italic text-ink-2/80">— puis le bac et le brevet.</span>
        </div>
      </section>

      {/* ── La grille /20 (doctrine des rapports) ────────────── */}
      <section className="mx-auto grid max-w-5xl items-center gap-12 px-4 py-16 sm:py-20 lg:grid-cols-2">
        <div>
          <p className="eyebrow">La doctrine, pas l&apos;à-peu-près</p>
          <h2 className="mt-3 font-serif text-3xl font-semibold leading-tight tracking-tight text-ink sm:text-4xl">
            Chaque corrigé est noté sur la grille du jury.
          </h2>
          <p className="mt-4 max-w-lg leading-relaxed text-ink-2">
            La grille est tirée des rapports eux-mêmes : la rigueur prime tout,
            une affirmation n&apos;est pas une preuve, le bluff coûte cher. Seul
            le meilleur corrigé de chaque épreuve est publié.
          </p>
          <Link href="/methode" className="link mono mt-6 inline-block text-sm">
            La méthode complète →
          </Link>
        </div>
        <div className="paper rounded-[3px] p-6 sm:p-7">
          <p className="mono text-[0.68rem] font-semibold uppercase tracking-[0.13em] text-ink-2">
            La grille /20 — doctrine des rapports de jury
          </p>
          <p className="mt-1 font-serif text-sm italic text-ink-2/80">
            « Une affirmation n&apos;est pas une preuve. »
          </p>
          <div className="mt-5 space-y-3.5">
            {GRILLE.map((g) => (
              <div key={g.critere} className="grid grid-cols-[1fr_3.5rem] items-center gap-3">
                <div>
                  <p className="font-serif text-[0.95rem] font-semibold text-ink">{g.critere}</p>
                  <div className="mt-1 h-2 rounded-full bg-panel">
                    <div
                      className="h-full rounded-full bg-encre"
                      style={{ width: `${g.poids * 3}%` }}
                    />
                  </div>
                </div>
                <span className="mono text-right text-[0.78rem] text-encre">{g.poids} %</span>
              </div>
            ))}
          </div>
          <p className="mono mt-5 text-[0.68rem] leading-relaxed text-ink-2/80">
            + fidélité au rapport, notée /10 à part · le score /20 est recalculé
            par le script, jamais par le modèle
          </p>
        </div>
      </section>

      {/* ── Les 4 paliers ────────────────────────────────────── */}
      <section className="border-y border-rule bg-panel">
        <div className="mx-auto max-w-5xl px-4 py-16">
          <p className="eyebrow">La méthode</p>
          <h2 className="mt-3 max-w-2xl font-serif text-3xl font-semibold leading-tight tracking-tight text-ink sm:text-4xl">
            Un corrigé n&apos;est pas une copie IA. La différence tient en quatre paliers.
          </h2>
          <ol className="mt-10 grid gap-px overflow-hidden rounded-[3px] border border-rule bg-rule sm:grid-cols-2 lg:grid-cols-4">
            {PALIERS.map((p) => (
              <li
                key={p.n}
                className={`relative flex flex-col p-5 ${p.jury ? "bg-[#fbf6ee]" : "bg-white"}`}
              >
                <span className={`mono text-[0.72rem] font-semibold ${p.jury ? "text-marge" : "text-ink-2"}`}>
                  {p.n}
                </span>
                <p className="mt-2 font-serif text-lg font-semibold text-ink">{p.t}</p>
                <p className="mt-1.5 text-sm leading-relaxed text-ink-2">{p.d}</p>
                {p.jury && (
                  <span className="mono absolute right-3 top-3 rotate-6 rounded-[3px] border-[1.5px] border-marge px-1.5 py-0.5 text-[0.55rem] font-semibold tracking-[0.1em] text-marge">
                    ✓ VU
                  </span>
                )}
              </li>
            ))}
          </ol>
        </div>
      </section>

      {/* ── Formats : Markdown copiable + source officielle ──── */}
      <section className="mx-auto max-w-5xl px-4 py-16">
        <div className="paper rounded-[3px] p-8 sm:p-10">
          <div className="grid items-center gap-8 lg:grid-cols-[1fr_0.85fr]">
            <div>
              <p className="eyebrow">Deux formats, zéro friction</p>
              <h2 className="mt-3 font-serif text-3xl font-semibold leading-tight text-ink">
                Le texte prêt à coller, l&apos;énoncé à la source
              </h2>
              <p className="mt-4 max-w-lg leading-relaxed text-ink-2">
                Chaque rapport et corrigé se lit rendu (LaTeX) dans la page, et sa
                source Markdown se copie en un clic — pour votre chatbot ou vos
                notes. L&apos;énoncé, lui, reste chez son éditeur : on vous emmène
                au PDF officiel de la banque.
              </p>
              <Link href="/epreuves" className="link mono mt-6 inline-block text-sm">
                Essayer sur une épreuve →
              </Link>
            </div>
            <ul className="space-y-3 border-l border-rule pl-6 text-sm">
              <li className="text-ink-2">
                <span className="mono text-ink">Lire</span> — rendu LaTeX propre, dans la page.
              </li>
              <li className="text-ink-2">
                <span className="mono text-ink">Copier</span> — la source Markdown, en un clic.
              </li>
              <li className="text-ink-2">
                <span className="mono text-ink">Énoncé</span> — le PDF officiel, à la source ↗.
              </li>
            </ul>
          </div>
        </div>
      </section>

      {/* ── FAQ ──────────────────────────────────────────────── */}
      <section className="border-t border-rule">
        <div className="mx-auto max-w-4xl px-4 py-16">
          <h2 className="text-center font-serif text-3xl font-semibold text-ink sm:text-4xl">
            Avant de vous lancer
          </h2>
          <div className="mt-8 divide-y divide-rule border-y border-rule">
            {FAQ.map((f) => (
              <details key={f.q} className="group py-4">
                <summary className="flex cursor-pointer items-center justify-between gap-4 font-serif text-lg font-semibold text-ink">
                  {f.q}
                  <span className="mono text-marge transition group-open:rotate-45">+</span>
                </summary>
                <p className="mt-3 max-w-2xl leading-relaxed text-ink-2">{f.r}</p>
              </details>
            ))}
          </div>
        </div>
      </section>

      {/* ── CTA final ────────────────────────────────────────── */}
      <section className="seyes border-t border-rule">
        <div className="mx-auto max-w-3xl px-4 py-20 text-center">
          <h2 className="font-serif text-4xl font-semibold tracking-tight text-ink">
            Ouvrez une copie. Lisez le corrigé.
          </h2>
          <p className="mx-auto mt-3 max-w-md text-ink-2">
            Gratuit, sans compte. Commencez par une épreuve que vous connaissez.
          </p>
          <div className="mt-8 flex justify-center">
            <Link href="/epreuves" className="btn btn--primary">
              Parcourir le catalogue
            </Link>
          </div>
        </div>
      </section>
    </div>
  );
}
